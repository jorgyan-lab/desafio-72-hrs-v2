"""Cliente loopback e captura temporária das chamadas HTTP realmente iniciadas."""
import json
import re
from collections import OrderedDict
from time import perf_counter
from uuid import UUID, uuid4
import httpx2 as httpx
from fastapi.routing import iter_route_contexts
from starlette.exceptions import HTTPException
from starlette.responses import JSONResponse, Response
from app.database import begin_sql_capture, end_sql_capture, summarize_sql_tables
from app.operations import BusinessError

def identifier(value=None):
    try:return str(UUID(value))
    except (ValueError,TypeError,AttributeError):return str(uuid4())

def origin_info(path):
    if not path.startswith('/external/'):
        return 'INTERNA', None
    parts=[p for p in path.split('/') if p]
    provider=parts[1].lower() if len(parts)>1 else 'externa'
    if provider=='caixa':return 'EXTERNA_CAIXA','Caixa'
    if provider=='receita':return 'EXTERNA_RECEITA_FEDERAL','Receita Federal'
    if provider=='open-finance':return 'EXTERNA_BACEN_OPEN_FINANCE','Open Finance · Bacen'
    if provider=='scr':return 'EXTERNA_BACEN_SCR','SCR · Bacen'
    if provider=='spi':return 'EXTERNA_BACEN_SPI','SPI · Bacen'
    if provider=='bacen':return 'EXTERNA_BACEN','Bacen'
    clean=re.sub(r'[^a-z0-9]+','_',provider).strip('_').upper() or 'EXTERNA'
    label=provider.replace('-',' ').replace('_',' ').title()
    return f'EXTERNA_{clean}',label

def service(path):
    if path.startswith('/external/'):
        parts=[p for p in path.split('/') if p]
        provider=parts[1].lower() if len(parts)>1 else 'externa'
        if provider=='caixa':return 'externa_caixa'
        if provider=='receita':return 'externa_receita'
        if provider=='open-finance':return 'externa_open_finance'
        if provider=='scr':return 'externa_scr'
        if provider=='spi':return 'externa_spi'
        return 'externa_'+(re.sub(r'[^a-z0-9]+','_',provider).strip('_') or 'api')
    if path.endswith('/contas'):return 'contas'
    for fragment,name in [('/sessao/','entrada'),('/pix-credito','pix'),('/pix/','pix'),('/cartoes','cartoes'),('/capacidades/painel-dividas','painel_dividas'),('/capacidades/suitability','suitability'),('/ofertas/','ofertas'),('/notificacoes-ofertas','notificacoes'),('/preferencias-ofertas','preferencias'),('/autorizacoes-externas','autorizacoes'),('/saque-fgts','emprestimos'),('/financiamento-veiculos','emprestimos'),('/modalidades-emprestimo','emprestimos'),('/emprestimos','emprestimos'),('/clientes','clientes'),('/contas','contas')]:
        if fragment in path:return name
    return 'demo'

def safe_body(body):
    if not isinstance(body,dict):return None
    allowed={'id_cliente','id_conta','id_conta_origem','id_conta_destino','id_conta_destino_confirmada','id_cartao','valor','valor_solicitado','valor_bloqueio','valor_dinheiro_novo','valor_bem','valor_entrada','quantidade_parcelas','horas','codigo_modalidade','tipo_oferta','canal','flag_vulnerabilidade','possui_atraso','comprometimento_pct','consumidor','chave_pix','chave_pix_destino','codigo_e2e_pix','motivo','confirmo_destinatario','ciente_condicoes','confirmar','servico_externo','forma_pagamento','escolhas'}
    offer_codes={'CONSIGNADO','EMPRESTIMO_CLT','CREDITO_PESSOAL','ANTECIPACAO_CREDITO','CREDITO_IMOBILIARIO','FINANCIAMENTO_VEICULOS_BENS','SAQUE_FGTS','CREDITO_NO_PIX'}
    dispatch_codes=(offer_codes-{'CREDITO_NO_PIX'})|{'RENEGOCIACAO_SEM_DINHEIRO_NOVO'}
    mod_codes=offer_codes-{'CREDITO_NO_PIX'}
    result={}
    for key,value in body.items():
        if key not in allowed:result['campos_extras_omitidos']=True
        elif key=='servico_externo':result[key]=value if value in ('CAIXA_FGTS','RECEITA_IRPF','OPEN_FINANCE','SCR') else '[SERVICO_INVALIDO]'
        elif key=='forma_pagamento':result[key]=value if value in ('SALDO_CONTA','CARTAO_CREDITO') else '[FORMA_INVALIDA]'
        elif key=='codigo_modalidade':result[key]=value if value in mod_codes else '[MODALIDADE_INVALIDA]'
        elif key=='tipo_oferta':result[key]=value if value in dispatch_codes else '[OFERTA_INVALIDA]'
        elif key=='canal':result[key]=value if value in ('APP_BANESTES','PUSH_APP','NOVO_IB','AGENCIA') else '[CANAL_INVALIDO]'
        elif key=='flag_vulnerabilidade':result[key]=value if value in ('BAIXA','MODERADA','ALTA') else '[FLAG_INVALIDA]'
        elif key=='motivo':result[key]=value if value in ('DEVOLUCAO_VOLUNTARIA','MED_FRAUDE','FALHA_OPERACIONAL') else '[MOTIVO_INVALIDO]'
        elif key=='codigo_e2e_pix':result[key]=value if isinstance(value,str) and 8<=len(value)<=80 else '[E2E_INVALIDO]'
        elif key=='comprometimento_pct':result[key]=value if isinstance(value,str) and re.fullmatch(r'(0|[1-9][0-9]{0,3})\.[0-9]{2}',value) else '[PCT_INVALIDO]'
        elif key=='quantidade_parcelas':result[key]=value if type(value) is int and 1<=value<=360 else '[PARCELAS_INVALIDAS]'
        elif key=='horas':result[key]=value if type(value) is int and 1<=value<=720 else '[HORAS_INVALIDAS]'
        elif key=='consumidor':result[key]=value if isinstance(value,str) and re.fullmatch(r'[A-Za-z0-9_-]{2,40}',value) else '[CONSUMIDOR_INVALIDO]'
        elif key=='escolhas':
            if isinstance(value,list):
                result[key]=[{'tipo_oferta':i.get('tipo_oferta') if isinstance(i,dict) and i.get('tipo_oferta') in offer_codes else '[OFERTA_INVALIDA]','autorizada':i.get('autorizada') if isinstance(i,dict) and type(i.get('autorizada')) is bool else '[VALOR_INVALIDO]'} for i in value[:8]]
            else:result[key]='[ESCOLHAS_INVALIDAS]'
        elif key.startswith('chave_pix'):result[key]=value if value in ('carlos.demo@example.invalid','mariana.demo@example.invalid','pedro.demo@example.invalid') else '[CHAVE_NAO_CADASTRADA]'
        elif key in ('valor','valor_solicitado','valor_bloqueio','valor_dinheiro_novo','valor_bem','valor_entrada'):result[key]=value if isinstance(value,str) and re.fullmatch(r'(0|[1-9][0-9]{0,12})\.[0-9]{2}',value) else '[VALOR_INVALIDO]'
        elif key.startswith('id_'):result[key]=value if type(value) is int and 0<value<=2147483647 else '[ID_INVALIDO]'
        else:result[key]=value if type(value) is bool else '[CONFIRMACAO_INVALIDA]'
    return result

class Trace:
    def __init__(self):
        self.interactions=OrderedDict();self.sequence=0
    def begin(self,request,body,path):
        interaction=request.state.interaction
        if interaction not in self.interactions:
            self.interactions[interaction]=[]
            if len(self.interactions)>200:self.interactions.popitem(last=False)
        self.sequence+=1
        origem,entidade=origin_info(path)
        event={'formato':'HTTP_CALL_V1','interacao_id':interaction,'call_id':request.state.call,
               'correlation_id':request.state.correlation,'parent_call_id':request.state.parent,
               'servico_origem':request.headers.get('X-Servico-Origem','app'),
               'servico_destino':service(path),'origem_api':origem,'entidade_externa':entidade,
               'ordem_inicio':self.sequence,'cursor':self.sequence,
               'metodo':request.method,'endpoint':path,'estado':'INICIADO','status_http':None,
               'duracao_ms':None,'request':body,'response':None,
               'operacoes_banco':[],'tabelas_tocadas':[]}
        self.interactions[interaction].append(event)
        return event
    def finish(self,event,status,payload,duration,sql_ops=None):
        self.sequence+=1
        ops=list(sql_ops or [])
        event.update(
            estado='CONCLUIDO' if status<400 else 'FALHOU',
            status_http=status,
            response=payload,
            duracao_ms=round(duration),
            cursor=self.sequence,
            operacoes_banco=ops,
            tabelas_tocadas=summarize_sql_tables(ops),
        )
    def read(self,interaction,cursor):
        if interaction not in self.interactions:raise BusinessError(404,'TRACE_AUSENTE','Histórico temporário inexistente ou expirado.')
        events=self.interactions[interaction]
        return {'itens':[e for e in events if e['cursor']>cursor],'proximo_cursor':max((e['cursor'] for e in events),default=cursor),'finalizada':all(e['estado']!='INICIADO' for e in events)}
    def clear(self):self.interactions.clear()

def response(request,data=None,status=200,error=None):
    path=request.url.path.removeprefix(request.scope.get('root_path',''))
    origem,entidade=origin_info(path)
    document={'dados':data,'erro':error,'meta':{'correlation_id':request.state.correlation,'call_id':request.state.call,'parent_call_id':request.state.parent,'duracao_ms':round((perf_counter()-request.state.started)*1000),'origem_api':origem,'entidade_externa':entidade}}
    return JSONResponse(document,status_code=status,headers={'Cache-Control':'no-store','X-Call-ID':request.state.call,'X-Correlation-ID':request.state.correlation})

def install_capture(app):
    @app.middleware('http')
    async def capture(request,call_next):
        request.state.started=perf_counter();request.state.call=str(uuid4())
        request.state.correlation=identifier(request.headers.get('X-Correlation-ID'))
        request.state.interaction=identifier(request.headers.get('X-Interacao-ID'))
        parent=request.headers.get('X-Parent-Call-ID');request.state.parent=identifier(parent) if parent else None
        path=request.url.path.removeprefix(request.scope.get('root_path',''))
        technical=path in ('/api/v1/saude','/api/v1/demo/reset','/api/v1/demo/relogio','/api/v1/demo/relogio/avancar') or path.startswith('/api/v1/observabilidade/') or request.headers.get('X-Demo-Technical')=='true'
        event=None
        sql_bucket=None
        sql_token=None
        if (path.startswith('/api/v1/') or path.startswith('/external/')) and not technical:
            known=any(re.fullmatch(re.sub(r'\{[^}]+\}',r'[A-Za-z0-9_-]{1,40}',ctx.path),path) for ctx in iter_route_contexts(app.routes))
            raw=await request.body()
            try:body=safe_body(json.loads(raw)) if raw else None
            except (ValueError,UnicodeDecodeError):body={'conteudo_omitido':True}
            event=app.state.trace.begin(request,body,path if known else '[ROTA_NAO_CADASTRADA]')
            sql_bucket,sql_token=begin_sql_capture()
        try:result=await call_next(request)
        except HTTPException:raise
        except Exception:result=response(request,status=500,error={'codigo':'ERRO_INTERNO','mensagem':'Falha inesperada na demonstração.'})
        finally:
            if sql_token is not None:end_sql_capture(sql_token)
        if event:
            raw=b''.join([chunk async for chunk in result.body_iterator]) if hasattr(result,'body_iterator') else result.body
            try:payload=json.loads(raw)
            except (ValueError,UnicodeDecodeError):payload=None
            app.state.trace.finish(event,result.status_code,payload,(perf_counter()-request.state.started)*1000,sql_bucket)
            result=Response(raw,status_code=result.status_code,headers=dict(result.headers),media_type=result.media_type)
        return result

class LocalHTTP:
    def __init__(self,base_url):
        from urllib.parse import urlsplit
        address=urlsplit(base_url)
        if address.scheme!='http' or address.hostname not in ('127.0.0.1','localhost','::1') or not address.port or address.path not in ('','/') or address.query or address.fragment or address.username:
            raise ValueError('HTTP interno deve usar loopback e porta explícita.')
        self.base_url=base_url;self.client=None
    async def open(self):self.client=httpx.AsyncClient(base_url=self.base_url,timeout=5,trust_env=False)
    async def close(self):
        if self.client:await self.client.aclose()
    async def call(self,request,method,path,body=None):
        headers={'X-Correlation-ID':request.state.correlation,'X-Interacao-ID':request.state.interaction,'X-Parent-Call-ID':request.state.call,'X-Servico-Origem':service(request.url.path),'X-Cliente-ID':str(getattr(request.state,'client',request.headers.get('X-Cliente-ID','')))}
        try:
            result=await self.client.request(method,path,headers=headers,json=body);payload=result.json()
        except (httpx.HTTPError,ValueError,AttributeError) as exc:
            raise BusinessError(503,'DEPENDENCIA_INDISPONIVEL','A dependência local não respondeu. Confira o extrato antes de repetir uma operação.') from exc
        if result.status_code>=400:
            error=payload.get('erro') or {}
            raise BusinessError(result.status_code,error.get('codigo','DEPENDENCIA_RECUSOU'),error.get('mensagem','A dependência recusou a operação.'))
        return payload['dados']
