"""Simulador Banestes: vinte e sete operações internas, cinco externas simuladas e três técnicas, em uma porta."""
import os
import sqlite3
from contextlib import asynccontextmanager
from typing import Annotated
from fastapi import FastAPI, Request, Query
from fastapi.exceptions import RequestValidationError
from fastapi.openapi.docs import get_swagger_ui_html
from fastapi.openapi.utils import get_openapi
from starlette.exceptions import HTTPException
from starlette.middleware.gzip import GZipMiddleware
from app import models as m
from app.database import Database
from app.operations import Operations, BusinessError, require
from app.http import LocalHTTP, Trace, install_capture, response
from app.modalidades import register_modalidades
from app.topology import build_topology
from app.web.rendering import render_page

def create_app(db_path=None,backup_path=None,internal_base_url=None):
    database=Database(db_path or os.getenv('BANESTES_DB_PATH','runtime/simulador.db'),backup_path or os.getenv('BANESTES_BACKUP_PATH'))
    operations=Operations(database)
    transport=LocalHTTP(internal_base_url or os.getenv('BANESTES_INTERNAL_BASE_URL','http://127.0.0.1:8000'))
    @asynccontextmanager
    async def lifespan(app):
        await transport.open()
        try:yield
        finally:await transport.close()
    errors={status:{'model':m.Envelope,'description':'Erro do núcleo bancário simples'} for status in (403,404,405,409,422,500,503)}
    app=FastAPI(title='Banestes • Núcleo bancário simples',version='2.0.0',docs_url=None,redoc_url=None,lifespan=lifespan,responses=errors,max_body_size=1_048_576)
    app.state.database=database;app.state.operations=operations;app.state.trace=Trace();app.state.transport=transport
    install_capture(app)
    app.add_middleware(GZipMiddleware,minimum_size=1000)

    def client(request,target=None):
        raw=request.headers.get('X-Cliente-ID')
        require(raw and raw.isdigit() and 0<int(raw)<=2147483647,403,'CONTEXTO_AUSENTE','Selecione um cliente demonstrativo.')
        value=int(raw);require(target is None or target==value,403,'TITULAR_DIVERGENTE','O recurso não pertence ao cliente selecionado.')
        request.state.client=value
        return value

    def changed(request,data,status=201):
        try:database.backup()
        except (OSError,sqlite3.Error):request.app.state.backup_status='FALHOU'
        return response(request,data,status)

    def client_ip(request):
        forwarded=request.headers.get('X-Forwarded-For')
        if forwarded:return forwarded.split(',')[0].strip()
        return request.client.host if request.client else '127.0.0.1'

    @app.exception_handler(BusinessError)
    async def domain_error(request,exc):return response(request,status=exc.status,error={'codigo':exc.code,'mensagem':exc.message})
    @app.exception_handler(RequestValidationError)
    async def validation_error(request,exc):return response(request,status=422,error={'codigo':'VALIDACAO','mensagem':'Revise tipos, campos obrigatórios e valores. Use reais com duas casas decimais.'})
    @app.exception_handler(HTTPException)
    async def http_error(request,exc):return response(request,status=exc.status_code,error={'codigo':'HTTP','mensagem':'Recurso ausente ou método não disponível nesta base.'})
    @app.exception_handler(sqlite3.Error)
    async def persistence_error(request,exc):return response(request,status=503,error={'codigo':'PERSISTENCIA_INDISPONIVEL','mensagem':'Falha de persistência; nenhuma movimentação parcial foi confirmada.'})

    @app.get('/',include_in_schema=False)
    def index():return render_page()
    @app.get('/docs',include_in_schema=False)
    def docs():return get_swagger_ui_html(openapi_url='openapi.json',title=app.title)

    @app.get('/api/v1/clientes',response_model=m.Envelope,tags=['Clientes'])
    def clients(request:Request):return response(request,operations.clients())
    @app.get('/api/v1/clientes/{id_cliente}',response_model=m.Envelope,tags=['Clientes'])
    def client_details(request:Request,id_cliente:m.Id):
        client(request,id_cliente)
        return response(request,operations.client_details(id_cliente))
    @app.get('/api/v1/clientes/{id_cliente}/dados-profissionais',response_model=m.Envelope,tags=['Clientes'])
    def professional_data(request:Request,id_cliente:m.Id):
        client(request,id_cliente)
        return response(request,operations.professional_data(id_cliente))
    @app.get('/api/v1/clientes/{id_cliente}/preferencias-ofertas',response_model=m.Envelope,tags=['Preferências de Ofertas'])
    def get_offer_preferences(request:Request,id_cliente:m.Id):
        client(request,id_cliente)
        return response(request,operations.get_offer_preferences(id_cliente))
    @app.post('/api/v1/clientes/{id_cliente}/preferencias-ofertas',response_model=m.Envelope,tags=['Preferências de Ofertas'])
    def save_offer_preferences(request:Request,id_cliente:m.Id,body:m.OfferPreferencesInput):
        client(request,id_cliente)
        return changed(request,operations.record_offer_preferences(id_cliente,body.escolhas,request.state.correlation,client_ip(request),request.headers.get('User-Agent','')),200)
    @app.get('/api/v1/clientes/{id_cliente}/autorizacoes-externas',response_model=m.Envelope,tags=['Autorizações Externas'])
    def list_authorizations(request:Request,id_cliente:m.Id):
        client(request,id_cliente)
        return response(request,operations.list_external_authorizations(id_cliente))
    @app.post('/api/v1/clientes/{id_cliente}/autorizacoes-externas',response_model=m.Envelope,status_code=201,tags=['Autorizações Externas'])
    def grant_authorization(request:Request,id_cliente:m.Id,body:m.ExternalAuthorizationInput):
        client(request,id_cliente)
        return changed(request,operations.record_external_authorization(id_cliente,body.servico_externo,'CONCEDIDA',request.state.correlation,client_ip(request),request.headers.get('User-Agent','')),201)
    @app.post('/api/v1/clientes/{id_cliente}/autorizacoes-externas/{servico_externo}/revogar',response_model=m.Envelope,tags=['Autorizações Externas'])
    def revoke_authorization(request:Request,id_cliente:m.Id,servico_externo:str):
        client(request,id_cliente)
        return changed(request,operations.record_external_authorization(id_cliente,servico_externo,'REVOGADA',request.state.correlation,client_ip(request),request.headers.get('User-Agent','')),200)
    @app.get('/api/v1/clientes/{id_cliente}/fgts',response_model=m.Envelope,tags=['Clientes'])
    async def fgts(request:Request,id_cliente:m.Id):
        client(request,id_cliente)
        operations.require_external_authorization(id_cliente,'CAIXA_FGTS')
        return response(request,await transport.call(request,'GET',f'/external/caixa/v1/fgts/{id_cliente}'))
    @app.get('/external/caixa/v1/fgts/{id_cliente}',response_model=m.Envelope,tags=['Integrações Externas'])
    def external_caixa_fgts(request:Request,id_cliente:m.Id):
        client(request,id_cliente)
        return response(request,operations.fgts(id_cliente))
    @app.post('/external/caixa/v1/fgts/{id_cliente}/bloquear',response_model=m.Envelope,tags=['Integrações Externas'])
    def external_caixa_fgts_block(request:Request,id_cliente:m.Id,body:m.CaixaFgtsBlockInput):
        client(request,id_cliente)
        return changed(request,operations.block_caixa_fgts(id_cliente,body.valor_bloqueio),200)
    @app.get('/api/v1/clientes/{id_cliente}/restituicao-ir',response_model=m.Envelope,tags=['Clientes'])
    async def tax_refund(request:Request,id_cliente:m.Id):
        client(request,id_cliente)
        operations.require_external_authorization(id_cliente,'RECEITA_IRPF')
        return response(request,await transport.call(request,'GET',f'/external/receita/v1/irpf/{id_cliente}'))
    @app.get('/external/receita/v1/irpf/{id_cliente}',response_model=m.Envelope,tags=['Integrações Externas'])
    def external_receita_irpf(request:Request,id_cliente:m.Id):
        client(request,id_cliente)
        return response(request,operations.tax_refund(id_cliente))
    @app.get('/external/open-finance/v1/obrigacoes/{id_cliente}',response_model=m.Envelope,tags=['Integrações Externas'])
    def external_open_finance(request:Request,id_cliente:m.Id):
        client(request,id_cliente)
        return response(request,operations.external_open_finance(id_cliente))
    @app.get('/external/scr/v1/carteira/{id_cliente}',response_model=m.Envelope,tags=['Integrações Externas'])
    def external_scr(request:Request,id_cliente:m.Id):
        client(request,id_cliente)
        return response(request,operations.external_scr(id_cliente))
    @app.post('/external/spi/v1/pix/devolucoes',response_model=m.Envelope,tags=['Integrações Externas'])
    def external_spi_refund(request:Request,body:m.SpiPixRefundInput):
        client(request)
        return response(request,operations.external_spi_refund(body))
    @app.get('/api/v1/capacidades/painel-dividas/{id_cliente}',response_model=m.Envelope,tags=['Painel de Dívidas'])
    async def painel_dividas(
        request:Request,
        id_cliente:m.Id,
        consumidor:Annotated[str,Query(min_length=2,max_length=40)]='APP_PF_BANESTES',
        modalidade:Annotated[str|None,Query(max_length=40)]=None,
        instituicao:Annotated[str|None,Query(max_length=40)]=None,
    ):
        client(request,id_cliente)
        status=operations.painel_dividas_sources_status(id_cliente)
        of_payload=await transport.call(request,'GET',f'/external/open-finance/v1/obrigacoes/{id_cliente}') if status['open_finance_autorizado'] else None
        scr_payload=await transport.call(request,'GET',f'/external/scr/v1/carteira/{id_cliente}') if status['scr_autorizado'] else None
        return changed(request,operations.build_painel_dividas(id_cliente,request.state.correlation,consumidor,of_payload,scr_payload,modalidade,instituicao),200)
    @app.get('/api/v1/capacidades/painel-dividas/{id_cliente}/evolucao',response_model=m.Envelope,tags=['Painel de Dívidas'])
    async def painel_dividas_evolucao(
        request:Request,
        id_cliente:m.Id,
        consumidor:Annotated[str,Query(min_length=2,max_length=40)]='APP_PF_BANESTES',
    ):
        client(request,id_cliente)
        if operations.has_painel_gold_snapshot(id_cliente):
            of_payload=scr_payload=None
        else:
            status=operations.painel_dividas_sources_status(id_cliente)
            of_payload=await transport.call(request,'GET',f'/external/open-finance/v1/obrigacoes/{id_cliente}') if status['open_finance_autorizado'] else None
            scr_payload=await transport.call(request,'GET',f'/external/scr/v1/carteira/{id_cliente}') if status['scr_autorizado'] else None
        return changed(request,operations.painel_dividas_evolucao(id_cliente,request.state.correlation,consumidor,of_payload,scr_payload),200)
    @app.post('/api/v1/capacidades/painel-dividas/{id_cliente}/simular',response_model=m.Envelope,tags=['Painel de Dívidas'])
    async def painel_dividas_simular(request:Request,id_cliente:m.Id,body:m.PainelSimulationInput):
        client(request,id_cliente)
        if operations.has_painel_gold_snapshot(id_cliente):
            of_payload=scr_payload=None
        else:
            status=operations.painel_dividas_sources_status(id_cliente)
            of_payload=await transport.call(request,'GET',f'/external/open-finance/v1/obrigacoes/{id_cliente}') if status['open_finance_autorizado'] else None
            scr_payload=await transport.call(request,'GET',f'/external/scr/v1/carteira/{id_cliente}') if status['scr_autorizado'] else None
        return changed(request,operations.simulate_painel_dividas(id_cliente,body,request.state.correlation,of_payload,scr_payload),200)
    @app.post('/api/v1/capacidades/suitability/{id_cliente}/avaliar',response_model=m.Envelope,tags=['Ofertas Ativas (Res. 602)'])
    def evaluate_suitability(request:Request,id_cliente:m.Id,body:m.SuitabilityInput):
        client(request,id_cliente)
        return response(request,operations.evaluate_suitability(id_cliente,body))
    @app.post('/api/v1/ofertas/disparar',response_model=m.Envelope,tags=['Ofertas Ativas (Res. 602)'])
    async def dispatch_offer(request:Request,body:m.OfferDispatchInput):
        request.state.client=body.id_cliente
        prefs=await transport.call(request,'GET',f'/api/v1/clientes/{body.id_cliente}/preferencias-ofertas')
        painel=await transport.call(request,'GET',f'/api/v1/capacidades/painel-dividas/{body.id_cliente}?consumidor=ORQUESTRADOR_OFERTAS_602')
        gold=painel['resumo_gold']
        suitability=await transport.call(
            request,'POST',f'/api/v1/capacidades/suitability/{body.id_cliente}/avaliar',
            {
                'tipo_oferta':body.tipo_oferta,
                'valor_dinheiro_novo':body.valor_dinheiro_novo,
                'flag_vulnerabilidade':gold['flag_vulnerabilidade'],
                'possui_atraso':gold['possui_atraso'],
                'comprometimento_pct':gold['comprometimento_renda_pct'],
            },
        )
        status_code,payload,err=operations.orchestrate_offer_dispatch(body.id_cliente,body,request.state.correlation,prefs,painel,suitability)
        try:database.backup()
        except (OSError,sqlite3.Error):request.app.state.backup_status='FALHOU'
        return response(request,data=payload,status=status_code,error=err)
    @app.get('/api/v1/clientes/{id_cliente}/notificacoes-ofertas',response_model=m.Envelope,tags=['Ofertas Ativas (Res. 602)'])
    def offer_notifications(request:Request,id_cliente:m.Id,marcar_lidas:Annotated[bool,Query()]=False):
        client(request,id_cliente)
        return response(request,operations.list_offer_notifications(id_cliente,mark_read=marcar_lidas))
    @app.get('/api/v1/ofertas/auditoria',response_model=m.Envelope,tags=['Ofertas Ativas (Res. 602)'])
    def offer_audit_log(request:Request,limite:Annotated[int,Query(ge=1,le=200)]=50):
        return response(request,operations.list_offer_audit_log(limite))
    @app.get('/api/v1/clientes/{id_cliente}/contas',response_model=m.Envelope,tags=['Contas'])
    def accounts(request:Request,id_cliente:m.Id):
        client(request,id_cliente)
        return response(request,operations.accounts(id_cliente))
    @app.post('/api/v1/sessao/entrar',response_model=m.Envelope,tags=['Entrada'])
    async def enter(request:Request,body:m.Enter):
        request.state.client=body.id_cliente
        person=await transport.call(request,'GET',f'/api/v1/clientes/{body.id_cliente}')
        require(person['status_cadastro']=='ATIVO',409,'CLIENTE_INATIVO','O cadastro não está ativo.')
        prefs=await transport.call(request,'GET',f'/api/v1/clientes/{body.id_cliente}/preferencias-ofertas')
        selected=operations.default_account(body.id_cliente,body.id_conta)
        return response(request,{
            'cliente':person,
            'contas':[selected] if selected else [],
            'conta_selecionada':selected,
            'id_conta_selecionada':selected['id_conta'] if selected else None,
            'preferencias_ofertas_pendentes':prefs['pendente_configuracao_inicial'],
            'credito_no_pix_autorizado':prefs['credito_no_pix_autorizado'],
        })
    @app.get('/api/v1/contas/{id_conta}',response_model=m.Envelope,tags=['Contas'])
    def account_details(request:Request,id_conta:m.Id):return response(request,operations.account_details(id_conta,client(request)))
    @app.get('/api/v1/contas/{id_conta}/extrato',response_model=m.Envelope,tags=['Contas'])
    def statement(request:Request,id_conta:m.Id,limite:Annotated[int,Query(ge=1,le=100)]=50):return response(request,operations.statement(id_conta,client(request),limite))
    @app.get('/api/v1/contas/{id_conta}/chaves-pix',response_model=m.Envelope,tags=['Pix'])
    def keys(request:Request,id_conta:m.Id):return response(request,operations.keys(id_conta,client(request)))
    @app.post('/api/v1/pix/consultas',response_model=m.Envelope,tags=['Pix'])
    def lookup(request:Request,body:m.PixLookup):
        return response(request,operations.lookup(body.chave_pix,client(request)))
    @app.post('/api/v1/pix/transferencias',response_model=m.Envelope,status_code=201,tags=['Pix'])
    async def pix(request:Request,body:m.PixTransfer):
        who=client(request)
        identified=await transport.call(request,'POST','/api/v1/pix/consultas',{'chave_pix':body.chave_pix_destino})
        return changed(request,operations.transfer(who,body,identified))
    @app.get('/api/v1/clientes/{id_cliente}/pix-credito',response_model=m.Envelope,tags=['Pix'])
    def list_pix_credit(request:Request,id_cliente:m.Id):
        client(request,id_cliente)
        return response(request,operations.list_pix_credit_operations(id_cliente))
    @app.post('/api/v1/pix/devolucoes',response_model=m.Envelope,tags=['Pix'])
    async def refund_pix_credit(request:Request,body:m.PixCreditRefundInput):
        who=client(request)
        check=operations.validate_pix_credit_refund(who,body)
        spi=await transport.call(request,'POST','/external/spi/v1/pix/devolucoes',{'codigo_e2e_pix':body.codigo_e2e_pix,'valor':check['valor_devolucao'],'motivo':body.motivo})
        return changed(request,operations.execute_pix_credit_refund(who,body,spi),200)
    @app.get('/api/v1/clientes/{id_cliente}/cartoes',response_model=m.Envelope,tags=['Cartões'])
    def cards(request:Request,id_cliente:m.Id):
        client(request,id_cliente)
        return response(request,operations.products(id_cliente,'cartoes'))
    @app.get('/api/v1/modalidades-emprestimo',response_model=m.Envelope,tags=['Empréstimos'])
    def list_loan_modalities(request:Request):
        client(request)
        return response(request,operations.catalog_loan_modalities())
    @app.get('/api/v1/clientes/{id_cliente}/modalidades-emprestimo/{codigo}/elegibilidade',response_model=m.Envelope,tags=['Empréstimos'])
    async def loan_modality_eligibility(request:Request,id_cliente:m.Id,codigo:str):
        client(request,id_cliente)
        operations.get_modality(codigo)
        if codigo=='SAQUE_FGTS':
            operations.require_external_authorization(id_cliente,'CAIXA_FGTS')
            fgts_data=await transport.call(request,'GET',f'/api/v1/clientes/{id_cliente}/fgts')
            return response(request,operations.loan_modality_eligibility(codigo,fgts_data=fgts_data))
        if codigo=='ANTECIPACAO_CREDITO':
            operations.require_external_authorization(id_cliente,'RECEITA_IRPF')
            try:prof=await transport.call(request,'GET',f'/api/v1/clientes/{id_cliente}/dados-profissionais')
            except BusinessError as exc:
                if exc.code=='DADOS_PROFISSIONAIS_AUSENTES':prof=None
                else:raise
            ir_data=await transport.call(request,'GET',f'/api/v1/clientes/{id_cliente}/restituicao-ir')
            return response(request,operations.loan_modality_eligibility(codigo,prof=prof,ir_data=ir_data))
        try:prof=await transport.call(request,'GET',f'/api/v1/clientes/{id_cliente}/dados-profissionais')
        except BusinessError as exc:
            if exc.code=='DADOS_PROFISSIONAIS_AUSENTES':prof=None
            else:raise
        return response(request,operations.loan_modality_eligibility(codigo,prof=prof))
    @app.get('/api/v1/clientes/{id_cliente}/emprestimos',response_model=m.Envelope,tags=['Empréstimos'])
    def loans(request:Request,id_cliente:m.Id):
        client(request,id_cliente)
        return response(request,operations.products(id_cliente,'emprestimos'))
    register_modalidades(app,operations,transport,client,changed)
    @app.get('/api/v1/emprestimos/{id_emprestimo}/parcelas',response_model=m.Envelope,tags=['Empréstimos'])
    def installments(request:Request,id_emprestimo:m.Id):return response(request,operations.installments(id_emprestimo,client(request)))
    @app.get('/api/v1/saude',response_model=m.Envelope,tags=['Demo'])
    def health(request:Request):return response(request,{'status':'ok','versao':'1.0'})
    @app.get('/api/v1/demo/relogio',response_model=m.Envelope,tags=['Demo'])
    def demo_clock(request:Request):return response(request,operations.demo_clock())
    @app.post('/api/v1/demo/relogio/avancar',response_model=m.Envelope,tags=['Demo'])
    def advance_demo_clock(request:Request,body:m.AdvanceClockInput):return response(request,operations.advance_demo_clock(body.horas))
    @app.post('/api/v1/demo/reset',response_model=m.Envelope,tags=['Demo'])
    def reset(request:Request,body:m.Reset):
        require(body.confirmar,422,'CONFIRMACAO_NECESSARIA','Confirme o reinício da demonstração.')
        database.reset();operations.reset_demo_clock();app.state.trace.clear()
        try:database.backup()
        except (OSError,sqlite3.Error):app.state.backup_status='FALHOU'
        return response(request,{'reiniciado':True,'relogio':operations.demo_clock()})
    @app.get('/api/v1/observabilidade/interacoes/{interacao_id}/chamadas',response_model=m.Envelope,tags=['Observabilidade'])
    def trace(request:Request,interacao_id:str,apos_cursor:Annotated[int,Query(ge=0)]=0):return response(request,app.state.trace.read(interacao_id,apos_cursor))
    @app.get('/api/v1/observabilidade/topologia',response_model=m.Envelope,tags=['Observabilidade'])
    def topology(request:Request):return response(request,build_topology())

    def openapi():
        if app.openapi_schema:return app.openapi_schema
        schema=get_openapi(title=app.title,version=app.version,openapi_version='3.0.3',routes=app.routes)
        def convert(value):
            if isinstance(value,list):return [convert(v) for v in value]
            if not isinstance(value,dict):return value
            value={k:convert(v) for k,v in value.items()}
            for boundary,base in [('exclusiveMinimum','minimum'),('exclusiveMaximum','maximum')]:
                if boundary in value and type(value[boundary]) is not bool:value[base]=value[boundary];value[boundary]=True
            if 'const' in value:value['enum']=[value.pop('const')]
            if 'anyOf' in value:
                alternatives=[v for v in value['anyOf'] if v.get('type')!='null']
                if len(alternatives)!=len(value['anyOf']):
                    value.pop('anyOf');value['nullable']=True
                    if len(alternatives)==1:value.update(alternatives[0])
                    else:value['anyOf']=alternatives
            return value
        app.openapi_schema=convert(schema)
        return app.openapi_schema
    app.openapi=openapi
    return app
