"""Operações do modelo básico; sem motor ou estruturas regulatórias antecipadas."""
import hashlib
import json
from datetime import date, datetime, timedelta, timezone
from uuid import uuid4
from decimal import Decimal
from app.database import one, many, stamp
from app.models import cents, reais, MAX_MONEY

EXTERNAL_TERMS = {
    'CAIXA_FGTS': {
        'entidade': 'Caixa',
        'titulo': 'Consulta de Saldo FGTS (Caixa)',
        'versao_termo': 'TERMO_CAIXA_FGTS_V1',
        'finalidade': 'Autorizo o Banestes a consultar meu saldo disponível do FGTS e adesão ao Saque-Aniversário junto à Caixa para avaliar elegibilidade ao Saque FGTS.',
    },
    'RECEITA_IRPF': {
        'entidade': 'Receita Federal',
        'titulo': 'Consulta de Restituição IRPF (Receita Federal)',
        'versao_termo': 'TERMO_RECEITA_IRPF_V1',
        'finalidade': 'Autorizo o Banestes a consultar a situação e o valor da minha restituição de Imposto de Renda junto à Receita Federal para avaliar elegibilidade à Antecipação de Crédito.',
    },
    'OPEN_FINANCE': {
        'entidade': 'Bacen',
        'titulo': 'Compartilhamento Open Finance',
        'versao_termo': 'TERMO_OPEN_FINANCE_V1',
        'finalidade': 'Autorizo o Banestes a consultar minhas obrigações financeiras via Open Finance para composição do Painel de Dívidas.',
    },
    'SCR': {
        'entidade': 'Bacen',
        'titulo': 'Consulta ao SCR (Banco Central)',
        'versao_termo': 'TERMO_SCR_BACEN_V1',
        'finalidade': 'Autorizo o Banestes a consultar minha carteira de crédito no Sistema de Informações de Crédito (SCR) do Banco Central.',
    },
}


OFFER_CATALOG = (
    ('CONSIGNADO', 'Consignado', 'BCB_602', 'TERMO_OFERTAS_602_V1', 'Manifestação individual sobre o recebimento de ofertas de Empréstimo Consignado (Res. BCB nº 602).'),
    ('EMPRESTIMO_CLT', 'Empréstimo CLT', 'BCB_602', 'TERMO_OFERTAS_602_V1', 'Manifestação individual sobre o recebimento de ofertas de Empréstimo CLT (Res. BCB nº 602).'),
    ('CREDITO_PESSOAL', 'Crédito Pessoal', 'BCB_602', 'TERMO_OFERTAS_602_V1', 'Manifestação individual sobre o recebimento de ofertas de Crédito Pessoal (Res. BCB nº 602).'),
    ('ANTECIPACAO_CREDITO', 'Antecipação de Crédito', 'BCB_602', 'TERMO_OFERTAS_602_V1', 'Manifestação individual sobre o recebimento de ofertas de Antecipação de Crédito (13º / IR) (Res. BCB nº 602).'),
    ('CREDITO_IMOBILIARIO', 'Crédito Imobiliário', 'BCB_602', 'TERMO_OFERTAS_602_V1', 'Manifestação individual sobre o recebimento de ofertas de Crédito Imobiliário (Res. BCB nº 602).'),
    ('FINANCIAMENTO_VEICULOS_BENS', 'Financiamento de Veículos/Bens', 'BCB_602', 'TERMO_OFERTAS_602_V1', 'Manifestação individual sobre o recebimento de ofertas de Financiamento de Veículos/Bens (Res. BCB nº 602).'),
    ('SAQUE_FGTS', 'Saque FGTS', 'BCB_602', 'TERMO_OFERTAS_602_V1', 'Manifestação individual sobre o recebimento de ofertas de Saque FGTS (Res. BCB nº 602).'),
    ('CREDITO_NO_PIX', 'Ofertas de crédito no Pix (Cartão de crédito)', 'BCB_603', 'TERMO_OFERTAS_603_PIX_V1', 'Manifestação específica e individual sobre ofertas de crédito na iniciação do Pix (Res. BCB nº 603).'),
)
OFFER_BY_CODE = {
    code: {'tipo_oferta': code, 'nome': name, 'norma_referencia': norm, 'versao_termo': term, 'finalidade': purpose}
    for code, name, norm, term, purpose in OFFER_CATALOG
}


def five_years_later(iso_utc):
    dt = datetime.fromisoformat(iso_utc.replace('Z', '+00:00'))
    try:
        future = dt.replace(year=dt.year + 5)
    except ValueError:
        future = dt.replace(year=dt.year + 5, day=28)
    return future.isoformat().replace('+00:00', 'Z')


def twenty_four_hours_later(iso_utc):
    dt = datetime.fromisoformat(iso_utc.replace('Z', '+00:00'))
    return (dt + timedelta(hours=24)).isoformat().replace('+00:00', 'Z')


def authorization_hash(payload):
    canonical = json.dumps(payload, sort_keys=True, ensure_ascii=False, separators=(',', ':'))
    return hashlib.sha256(canonical.encode('utf-8')).hexdigest()


class BusinessError(Exception):
    def __init__(self,status,code,message):
        self.status,self.code,self.message = status,code,message


def require(condition,status,code,message):
    if not condition:raise BusinessError(status,code,message)


def dto(record):
    fields={'saldo_atual','limite_cheque_especial','valor','saldo_apos_operacao','limite_total','limite_disponivel','valor_solicitado','valor_liberado','valor_parcela','valor_principal','valor_juros','valor_total','valor_pago','salario_mensal','saldo_total','saldo_disponivel','valor_restituicao','saldo_devedor_nominal','valor_vincendo','valor_vencido','parcela_mensal','divida_total_consolidada','total_vincendo','total_vencido','parcela_mensal_consolidada','capacidade_mensal_residual','valor_original','valor_devolvido'}
    bools={'saque_aniversario_ativo','duplicata_removida','alerta_40_pct','possui_atraso'}
    return {
        key:reais(value) if key in fields
        else bool(value) if key in bools
        else format(Decimal(value)/100,'.2f') if key=='comprometimento_renda_bps'
        else format(Decimal(value)/10000,'.4f') if key=='taxa_juros_mensal'
        else value
        for key,value in record.items()
    }


DEMO_BASE_TIME = datetime(2027, 7, 1, 9, 41, 0, tzinfo=timezone.utc)


class Operations:
    def __init__(self, database):
        self.db = database
        self.clock_offset_hours = 0

    def demo_clock(self):
        now = DEMO_BASE_TIME + timedelta(hours=self.clock_offset_hours)
        return {
            'data_referencia': now.date().isoformat(),
            'agora_simulado': now.isoformat().replace('+00:00', 'Z'),
            'offset_horas': self.clock_offset_hours,
        }

    def advance_demo_clock(self, horas=24):
        self.clock_offset_hours += horas
        return self.demo_clock()

    def reset_demo_clock(self):
        self.clock_offset_hours = 0
        return self.demo_clock()

    def client(self, db, client):
        value = one(db,'SELECT * FROM clientes WHERE id_cliente=?',(client,))
        require(value,404,'CLIENTE_AUSENTE','Cliente fictício não encontrado.')
        return value

    def account(self, db, account, client, active=False):
        value = one(db,'SELECT c.*,a.numero_agencia,t.codigo AS tipo_conta FROM contas c JOIN agencias a USING(id_agencia) JOIN tipos_contas t USING(id_tipo_conta) WHERE id_conta=?',(account,))
        require(value,404,'CONTA_AUSENTE','Conta fictícia não encontrada.')
        require(value['id_cliente']==client,403,'TITULAR_DIVERGENTE','A conta não pertence ao cliente selecionado.')
        if active:
            require(self.client(db,client)['status_cadastro']=='ATIVO',409,'CLIENTE_INATIVO','O cadastro não está ativo.')
            require(value['status_conta']=='ATIVA',409,'CONTA_INATIVA','A conta não está ativa.')
        return value

    def clients(self):
        with self.db.connect() as db:return {'itens':many(db,'SELECT id_cliente,nome_completo,status_cadastro FROM clientes ORDER BY id_cliente')}

    def client_details(self,client):
        with self.db.connect() as db:
            value=self.client(db,client)
            value['endereco']=one(db,'SELECT * FROM enderecos WHERE id_endereco=?',(value['id_endereco'],))
            prof=one(db,'SELECT * FROM dados_profissionais WHERE id_cliente=?',(client,))
            value['dados_profissionais']=dto(prof) if prof else None
            return value

    def professional_data(self,client):
        with self.db.connect() as db:
            self.client(db,client)
            prof=one(db,'SELECT * FROM dados_profissionais WHERE id_cliente=?',(client,))
            require(prof,404,'DADOS_PROFISSIONAIS_AUSENTES','Dados profissionais não cadastrados para este cliente.')
            return dto(prof)

    def has_active_authorization(self,db,client,servico):
        latest=one(db,'SELECT acao FROM autorizacoes_servicos_externos WHERE id_cliente=? AND servico_externo=? ORDER BY id_autorizacao DESC LIMIT 1',(client,servico))
        return bool(latest and latest['acao']=='CONCEDIDA')

    def _offer_consent_state(self,db,client):
        rows=many(db,'SELECT * FROM consentimentos_ofertas WHERE id_cliente=? ORDER BY id_consentimento DESC',(client,))
        latest={}
        for row in rows:
            if row['tipo_oferta'] not in latest:
                latest[row['tipo_oferta']]=row
        return rows,latest

    def has_offer_authorization(self,db,client,tipo_oferta):
        latest=one(db,'SELECT acao FROM consentimentos_ofertas WHERE id_cliente=? AND tipo_oferta=? ORDER BY id_consentimento DESC LIMIT 1',(client,tipo_oferta))
        return bool(latest and latest['acao']=='AUTORIZADA')

    def pix_credit_consent_status(self,db,client):
        row=one(db,"SELECT acao,carencia_ate FROM consentimentos_ofertas WHERE id_cliente=? AND tipo_oferta='CREDITO_NO_PIX' ORDER BY id_consentimento DESC LIMIT 1",(client,))
        authorized=bool(row and row['acao']=='AUTORIZADA')
        carencia_ate=row['carencia_ate'] if authorized else None
        clock=self.demo_clock()
        in_grace=bool(authorized and carencia_ate and clock['agora_simulado']<carencia_ate)
        return {
            'autorizado':authorized,
            'em_carencia':in_grace,
            'liberado':bool(authorized and not in_grace),
            'carencia_ate':carencia_ate,
            'data_referencia':clock['data_referencia'],
            'agora_simulado':clock['agora_simulado'],
        }

    def offer_preferences_flags(self,client):
        with self.db.connect() as db:
            self.client(db,client)
            rows,_=self._offer_consent_state(db,client)
            pix_state=self.pix_credit_consent_status(db,client)
            return {
                'preferencias_ofertas_pendentes':len(rows)==0,
                'credito_no_pix_autorizado':pix_state['autorizado'],
                'credito_no_pix_em_carencia':pix_state['em_carencia'],
                'credito_no_pix_liberado':pix_state['liberado'],
            }

    def get_offer_preferences(self,client):
        with self.db.connect() as db:
            self.client(db,client)
            rows,latest=self._offer_consent_state(db,client)
            pix_state=self.pix_credit_consent_status(db,client)
        itens=[]
        for code,name,norm,term,purpose in OFFER_CATALOG:
            row=latest.get(code)
            status=row['acao'] if row else 'NAO_CONFIGURADA'
            itens.append({
                'tipo_oferta':code,'nome':name,'norma_referencia':norm,'versao_termo':term,'finalidade':purpose,
                'status_atual':status,'autorizada':status=='AUTORIZADA',
                'atualizado_em':row['ocorrido_em'] if row else None,
                'carencia_ate':row['carencia_ate'] if row and status=='AUTORIZADA' else None,
                'em_carencia':pix_state['em_carencia'] if code=='CREDITO_NO_PIX' else False,
                'evidencia_id':row['evidencia_id'] if row else None,
            })
        historico=[{**row,'nome':OFFER_BY_CODE[row['tipo_oferta']]['nome']} for row in rows]
        return {
            'data_referencia':pix_state['data_referencia'],
            'vigencia_resolucoes':{'bcb_602':'2027-03-31','bcb_603':'2027-07-01','em_vigor':True},
            'pendente_configuracao_inicial':len(rows)==0,
            'credito_no_pix_autorizado':pix_state['autorizado'],
            'credito_no_pix_em_carencia':pix_state['em_carencia'],
            'credito_no_pix_liberado':pix_state['liberado'],
            'carencia_ate':pix_state['carencia_ate'],
            'caminho_alteracao':'Menu → Preferências de Ofertas',
            'itens':itens,
            'historico':historico,
        }

    def record_offer_preferences(self,client,escolhas,correlation_id,ip_origem,user_agent):
        ip=(ip_origem or '127.0.0.1')[:64];ua=(user_agent or 'desconhecido')[:180]
        canal='APP_BANESTES';metodo='SESSAO_APP_DEMO'
        recorded=[]
        with self.db.transaction() as db:
            self.client(db,client)
            _,latest=self._offer_consent_state(db,client)
            for item in escolhas:
                code=item.tipo_oferta;meta=OFFER_BY_CODE.get(code)
                require(meta,422,'TIPO_OFERTA_INVALIDO','Modalidade de oferta inválida.')
                prev=latest.get(code)
                prev_action=prev['acao'] if prev else None
                if prev_action is None:
                    acao='AUTORIZADA' if item.autorizada else 'RECUSADA'
                elif prev_action=='AUTORIZADA' and not item.autorizada:
                    acao='REVOGADA'
                elif prev_action!='AUTORIZADA' and item.autorizada:
                    acao='AUTORIZADA'
                else:
                    continue
                evidencia_id=str(uuid4());ocorrido_em=stamp();retencao_ate=five_years_later(ocorrido_em)
                carencia_ate=twenty_four_hours_later(self.demo_clock()['agora_simulado']) if code=='CREDITO_NO_PIX' and acao=='AUTORIZADA' else None
                digest=authorization_hash({
                    'evidencia_id':evidencia_id,'correlation_id':correlation_id,'id_cliente':client,
                    'tipo_oferta':code,'norma_referencia':meta['norma_referencia'],'acao':acao,
                    'carencia_ate':carencia_ate,'versao_termo':meta['versao_termo'],'finalidade':meta['finalidade'],
                    'canal':canal,'metodo_autenticacao':metodo,'ip_origem':ip,'user_agent':ua,
                    'ocorrido_em':ocorrido_em,'retencao_ate':retencao_ate,
                })
                cursor=db.execute(
                    """INSERT INTO consentimentos_ofertas
                       (evidencia_id,correlation_id,id_cliente,tipo_oferta,norma_referencia,acao,carencia_ate,versao_termo,finalidade,canal,metodo_autenticacao,ip_origem,user_agent,ocorrido_em,retencao_ate,hash_sha256)
                       VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (evidencia_id,correlation_id,client,code,meta['norma_referencia'],acao,carencia_ate,meta['versao_termo'],meta['finalidade'],canal,metodo,ip,ua,ocorrido_em,retencao_ate,digest),
                )
                saved=one(db,'SELECT * FROM consentimentos_ofertas WHERE id_consentimento=?',(cursor.lastrowid,))
                recorded.append({**saved,'nome':meta['nome']})
        state_data=self.get_offer_preferences(client)
        state_data['eventos_registrados']=recorded
        return state_data

    def require_external_authorization(self,client,servico):
        term=EXTERNAL_TERMS.get(servico)
        require(term,422,'SERVICO_EXTERNO_INVALIDO','Serviço externo inválido.')
        with self.db.connect() as db:
            self.client(db,client)
            require(self.has_active_authorization(db,client,servico),403,'AUTORIZACAO_EXTERNA_NECESSARIA',f"É necessária sua autorização prévia para consultar {term['titulo']}.")

    def list_external_authorizations(self,client):
        with self.db.connect() as db:
            self.client(db,client)
            rows=many(db,'SELECT * FROM autorizacoes_servicos_externos WHERE id_cliente=? ORDER BY id_autorizacao DESC',(client,))
        latest_by_service={}
        for row in rows:
            if row['servico_externo'] not in latest_by_service:
                latest_by_service[row['servico_externo']]=row
        ativas=[]
        for servico,row in latest_by_service.items():
            if row['acao']=='CONCEDIDA':
                term=EXTERNAL_TERMS[servico]
                ativas.append({**row,'entidade':term['entidade'],'titulo':term['titulo']})
        historico=[{**row,'entidade':EXTERNAL_TERMS[row['servico_externo']]['entidade'],'titulo':EXTERNAL_TERMS[row['servico_externo']]['titulo']} for row in rows]
        catalogo=[{'servico_externo':k,'entidade':v['entidade'],'titulo':v['titulo'],'versao_termo':v['versao_termo'],'finalidade':v['finalidade'],'ativa':k in latest_by_service and latest_by_service[k]['acao']=='CONCEDIDA'} for k,v in EXTERNAL_TERMS.items()]
        return {'ativas':ativas,'historico':historico,'catalogo':catalogo}

    def record_external_authorization(self,client,servico,acao,correlation_id,ip_origem,user_agent):
        term=EXTERNAL_TERMS.get(servico)
        require(term,422,'SERVICO_EXTERNO_INVALIDO','Serviço externo inválido.')
        evidencia_id=str(uuid4());ocorrido_em=stamp();retencao_ate=five_years_later(ocorrido_em)
        ip=(ip_origem or '127.0.0.1')[:64];ua=(user_agent or 'desconhecido')[:180]
        canal='APP_BANESTES';metodo='SESSAO_APP_DEMO'
        digest=authorization_hash({
            'evidencia_id':evidencia_id,'correlation_id':correlation_id,'id_cliente':client,
            'servico_externo':servico,'acao':acao,'versao_termo':term['versao_termo'],
            'finalidade':term['finalidade'],'canal':canal,'metodo_autenticacao':metodo,
            'ip_origem':ip,'user_agent':ua,'ocorrido_em':ocorrido_em,'retencao_ate':retencao_ate,
        })
        with self.db.transaction() as db:
            self.client(db,client)
            active=self.has_active_authorization(db,client,servico)
            if acao=='CONCEDIDA':
                require(not active,409,'AUTORIZACAO_JA_ATIVA','Este serviço externo já está autorizado para o cliente.')
            else:
                require(active,409,'AUTORIZACAO_INATIVA','Não há autorização ativa deste serviço para revogar.')
            cursor=db.execute(
                """INSERT INTO autorizacoes_servicos_externos
                   (evidencia_id,correlation_id,id_cliente,servico_externo,acao,versao_termo,finalidade,canal,metodo_autenticacao,ip_origem,user_agent,ocorrido_em,retencao_ate,hash_sha256)
                   VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (evidencia_id,correlation_id,client,servico,acao,term['versao_termo'],term['finalidade'],canal,metodo,ip,ua,ocorrido_em,retencao_ate,digest),
            )
            saved=one(db,'SELECT * FROM autorizacoes_servicos_externos WHERE id_autorizacao=?',(cursor.lastrowid,))
        return {**saved,'entidade':term['entidade'],'titulo':term['titulo']}

    def fgts(self,client):
        with self.db.connect() as db:
            self.client(db,client)
            record=one(db,'SELECT * FROM saldos_fgts WHERE id_cliente=?',(client,))
            return {'possui_fgts':bool(record),'fgts':dto(record) if record else None}

    def block_caixa_fgts(self,client,valor_bloqueio_str):
        block_cents=cents(valor_bloqueio_str)
        require(0<block_cents<=MAX_MONEY,422,'VALOR_INVALIDO','Informe um valor de bloqueio válido.')
        with self.db.transaction() as db:
            self.client(db,client)
            record=one(db,'SELECT * FROM saldos_fgts WHERE id_cliente=?',(client,))
            require(record and record['saque_aniversario_ativo']==1,422,'FGTS_INELEGIVEL','Cliente sem adesão ativa ao Saque-Aniversário FGTS na Caixa.')
            require(record['saldo_disponivel']>=block_cents,422,'SALDO_FGTS_INSUFICIENTE','Saldo FGTS disponível na Caixa insuficiente para o bloqueio solicitado.')
            new_avail=record['saldo_disponivel']-block_cents
            db.execute('UPDATE saldos_fgts SET saldo_disponivel=?,atualizado_em=? WHERE id_cliente=?',(new_avail,stamp(),client))
        return {
            'id_cliente':client,
            'codigo_trava_caixa':'TRV-FGTS-'+str(uuid4())[:8].upper(),
            'valor_bloqueado':reais(block_cents),
            'saldo_disponivel_restante':reais(new_avail),
            'saldo_total':reais(record['saldo_total']),
        }

    def validate_active_account(self,client,account_id):
        with self.db.connect() as db:
            return dto(self.account(db,account_id,client,active=True))

    def calculate_saque_fgts(self,valor_solicitado_str,anos,fgts_data):
        from app.modalidades.saque_fgts import calculate_saque_fgts
        return calculate_saque_fgts(valor_solicitado_str,anos,fgts_data)

    def simulate_saque_fgts(self,body,fgts_data,painel_sim):
        from app.modalidades.saque_fgts import simulate_saque_fgts
        return simulate_saque_fgts(body,fgts_data,painel_sim)

    def contract_saque_fgts(self,client,body,calc,bloqueio_caixa,painel_sim):
        from app.modalidades.saque_fgts import contract_saque_fgts
        return contract_saque_fgts(self,client,body,calc,bloqueio_caixa,painel_sim)

    def tax_refund(self,client):
        with self.db.connect() as db:
            self.client(db,client)
            record=one(db,'SELECT * FROM restituicoes_ir WHERE id_cliente=?',(client,))
            return {'possui_restituicao':bool(record),'restituicao':dto(record) if record else None}

    def external_open_finance(self,client):
        with self.db.connect() as db:
            self.client(db,client)
            rows=many(db,'SELECT * FROM obrigacoes_open_finance WHERE id_cliente=? AND ativo=1 ORDER BY id_obrigacao_of',(client,))
            return {'fonte':'OPEN_FINANCE','criterio_apuracao':'OPEN_FINANCE_DATA_APRESENTACAO','data_posicao':'2027-07-01','itens':[dto(r) for r in rows]}

    def external_scr(self,client):
        with self.db.connect() as db:
            self.client(db,client)
            rows=many(db,'SELECT * FROM carteira_scr WHERE id_cliente=? AND ativo=1 ORDER BY id_registro_scr',(client,))
            return {'fonte':'SCR_BACEN','criterio_apuracao':'ULTIMO_DIA_MES_ANTERIOR','data_base':'2027-06-30','itens':[dto(r) for r in rows]}

    def painel_dividas_sources_status(self,client):
        with self.db.connect() as db:
            self.client(db,client)
            return {
                'open_finance_autorizado':self.has_active_authorization(db,client,'OPEN_FINANCE'),
                'scr_autorizado':self.has_active_authorization(db,client,'SCR'),
            }

    def has_painel_gold_snapshot(self,client):
        with self.db.connect() as db:
            self.client(db,client)
            return bool(one(db,'SELECT 1 FROM semantic_painel_dividas WHERE id_cliente=? LIMIT 1',(client,)))

    def _record_painel_evidence(self,db,client,correlation_id,consumidor,acao,resumo,alertas):
        evidencia_id=str(uuid4());ocorrido_em=stamp();retencao_ate=five_years_later(ocorrido_em)
        resumo_json=json.dumps(resumo,sort_keys=True,ensure_ascii=False,separators=(',',':'))
        alertas_json=json.dumps(alertas,sort_keys=True,ensure_ascii=False,separators=(',',':'))
        digest=authorization_hash({
            'evidencia_id':evidencia_id,'correlation_id':correlation_id,'id_cliente':client,
            'consumidor':consumidor,'acao':acao,'resumo_json':resumo_json,
            'alertas_json':alertas_json,'ocorrido_em':ocorrido_em,'retencao_ate':retencao_ate,
        })
        db.execute(
            """INSERT INTO evidencias_painel_dividas
               (evidencia_id,correlation_id,id_cliente,consumidor,acao,resumo_json,alertas_json,ocorrido_em,retencao_ate,hash_sha256)
               VALUES(?,?,?,?,?,?,?,?,?,?)""",
            (evidencia_id,correlation_id,client,consumidor,acao,resumo_json,alertas_json,ocorrido_em,retencao_ate,digest),
        )
        return {'evidencia_id':evidencia_id,'correlation_id':correlation_id,'ocorrido_em':ocorrido_em,'retencao_ate':retencao_ate,'politica_retencao':'BCB_5_ANOS_IMUTAVEL','hash_sha256':digest}

    def build_painel_dividas(self,client,correlation_id,consumidor='APP_PF_BANESTES',open_finance_payload=None,scr_payload=None,modalidade=None,instituicao=None):
        with self.db.transaction() as db:
            self.client(db,client)
            prof=one(db,'SELECT * FROM dados_profissionais WHERE id_cliente=?',(client,))
            salario_cents=prof['salario_mensal'] if prof else 0
            # 1. Core Banestes (dívidas internas ativas)
            loans=many(db,"SELECT * FROM emprestimos WHERE id_cliente=? AND status_emprestimo IN ('SOLICITADO','APROVADO','INADIMPLENTE') ORDER BY id_emprestimo",(client,))
            core_items=[]
            for loan in loans:
                parcels=many(db,"SELECT * FROM parcelas_emprestimo WHERE id_emprestimo=? AND status_parcela IN ('PENDENTE','ATRASADA') ORDER BY numero_parcela",(loan['id_emprestimo'],))
                vincendo=sum(p['valor_total']-p['valor_pago'] for p in parcels if p['status_parcela']=='PENDENTE')
                vencido=sum(p['valor_total']-p['valor_pago'] for p in parcels if p['status_parcela']=='ATRASADA')
                parcelas_vincendas=sum(1 for p in parcels if p['status_parcela']=='PENDENTE')
                if vincendo+vencido<=0:continue
                core_items.append({
                    'chave_contrato_canonica':f"BANESTES-EMP-{loan['id_emprestimo']}",
                    'instituicao':'BANESTES','tipo_obrigacao':'OPERACAO_CREDITO','codigo_modalidade':'CREDITO_PESSOAL',
                    'saldo_devedor_nominal':vincendo+vencido,'valor_vincendo':vincendo,'valor_vencido':vencido,
                    'dias_atraso':10 if vencido>0 else 0,'parcela_mensal':loan['valor_parcela'],
                    'parcelas_vincendas':parcelas_vincendas,'data_base':'2027-06-30',
                    'criterio_apuracao':'ULTIMO_DIA_MES_ANTERIOR',
                })
            # 2. Camada Bronze (ingestão bruta intacta das fontes acionadas)
            bronze_entries=[('CORE_BANESTES',{'fonte':'CORE_BANESTES','itens':[{**c,'saldo_devedor_nominal':reais(c['saldo_devedor_nominal']),'valor_vincendo':reais(c['valor_vincendo']),'valor_vencido':reais(c['valor_vencido']),'parcela_mensal':reais(c['parcela_mensal'])} for c in core_items]},len(core_items))]
            if open_finance_payload is not None:
                bronze_entries.append(('OPEN_FINANCE',open_finance_payload,len(open_finance_payload.get('itens',[]))))
            if scr_payload is not None:
                bronze_entries.append(('SCR_BACEN',scr_payload,len(scr_payload.get('itens',[]))))
            for fonte,payload_obj,qty in bronze_entries:
                db.execute(
                    'INSERT INTO datalake_bronze_raw(correlation_id,id_cliente,fonte,payload_json,quantidade_registros) VALUES(?,?,?,?,?)',
                    (correlation_id,client,fonte,json.dumps(payload_obj,ensure_ascii=False,separators=(',',':')),qty),
                )
            bronze_total=sum(qty for _,_,qty in bronze_entries)
            # 3. Camada Silver (normalização + deduplicação por chave_contrato_canonica priorizando Open Finance)
            merged={}
            duplicatas_removidas=0
            for item in core_items:
                merged[item['chave_contrato_canonica']]={**item,'origem_principal':'CORE_BANESTES','fontes':['CORE_BANESTES'],'duplicata_removida':0}
            for item in (open_finance_payload or {}).get('itens',[]):
                key=item['chave_contrato_canonica']
                merged[key]={
                    'chave_contrato_canonica':key,'instituicao':item['instituicao'],'tipo_obrigacao':item['tipo_obrigacao'],
                    'codigo_modalidade':item['codigo_modalidade'],'origem_principal':'OPEN_FINANCE','fontes':['OPEN_FINANCE'],
                    'duplicata_removida':0,'criterio_apuracao':'OPEN_FINANCE_DATA_APRESENTACAO',
                    'data_base':item['data_posicao'],'saldo_devedor_nominal':cents(item['saldo_devedor_nominal']),
                    'valor_vincendo':cents(item['valor_vincendo']),'valor_vencido':cents(item['valor_vencido']),
                    'dias_atraso':0,'parcela_mensal':cents(item['parcela_mensal']),'parcelas_vincendas':item['parcelas_vincendas'],
                }
            for item in (scr_payload or {}).get('itens',[]):
                key=item['chave_contrato_canonica']
                if key in merged:
                    duplicatas_removidas+=1
                    merged[key]['duplicata_removida']=1
                    if 'SCR_BACEN' not in merged[key]['fontes']:merged[key]['fontes'].append('SCR_BACEN')
                    merged[key]['dias_atraso']=max(merged[key]['dias_atraso'],int(item.get('dias_atraso',0)))
                else:
                    merged[key]={
                        'chave_contrato_canonica':key,'instituicao':item['instituicao'],'tipo_obrigacao':item['tipo_obrigacao'],
                        'codigo_modalidade':item['codigo_modalidade'],'origem_principal':'SCR_BACEN','fontes':['SCR_BACEN'],
                        'duplicata_removida':0,'criterio_apuracao':'ULTIMO_DIA_MES_ANTERIOR',
                        'data_base':item['data_base'],'saldo_devedor_nominal':cents(item['saldo_devedor_nominal']),
                        'valor_vincendo':cents(item['valor_vincendo']),'valor_vencido':cents(item['valor_vencido']),
                        'dias_atraso':int(item.get('dias_atraso',0)),'parcela_mensal':cents(item['parcela_mensal']),
                        'parcelas_vincendas':item['parcelas_vincendas'],
                    }
            silver_rows=[]
            for rec in merged.values():
                fontes_txt='+'.join(rec['fontes'])
                cursor=db.execute(
                    """INSERT INTO datalake_silver_dividas
                       (correlation_id,id_cliente,chave_contrato_canonica,instituicao,tipo_obrigacao,codigo_modalidade,origem_principal,fontes_encontradas,duplicata_removida,criterio_apuracao,data_base,saldo_devedor_nominal,valor_vincendo,valor_vencido,dias_atraso,parcela_mensal,parcelas_vincendas)
                       VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                    (correlation_id,client,rec['chave_contrato_canonica'],rec['instituicao'],rec['tipo_obrigacao'],rec['codigo_modalidade'],rec['origem_principal'],fontes_txt,rec['duplicata_removida'],rec['criterio_apuracao'],rec['data_base'],rec['saldo_devedor_nominal'],rec['valor_vincendo'],rec['valor_vencido'],rec['dias_atraso'],rec['parcela_mensal'],rec['parcelas_vincendas']),
                )
                silver_rows.append(one(db,'SELECT * FROM datalake_silver_dividas WHERE id_silver=?',(cursor.lastrowid,)))
            # 4. Camada Gold / Semântica
            divida_total=sum(r['saldo_devedor_nominal'] for r in silver_rows)
            total_vincendo=sum(r['valor_vincendo'] for r in silver_rows)
            total_vencido=sum(r['valor_vencido'] for r in silver_rows)
            parcela_total=sum(r['parcela_mensal'] for r in silver_rows)
            maior_atraso=max((r['dias_atraso'] for r in silver_rows),default=0)
            comprometimento_bps=int((Decimal(parcela_total)*Decimal(10000)/Decimal(salario_cents)).quantize(Decimal('1'))) if salario_cents>0 else 0
            capacidade_residual=salario_cents-parcela_total
            alerta_40=1 if comprometimento_bps>=4000 else 0
            possui_atraso=1 if (total_vencido>0 or maior_atraso>0) else 0
            if comprometimento_bps>=4000 or comprometimento_bps>3500 or (salario_cents>0 and capacidade_residual<60_000) or maior_atraso>30:
                flag_vuln='ALTA'
            elif comprometimento_bps>3000 or possui_atraso:
                flag_vuln='MODERADA'
            else:
                flag_vuln='BAIXA'
            fontes_consultadas=[f for f,_,_ in bronze_entries]
            cursor=db.execute(
                """INSERT INTO semantic_painel_dividas
                   (correlation_id,id_cliente,consumidor,fontes_consultadas,salario_mensal,divida_total_consolidada,total_vincendo,total_vencido,parcela_mensal_consolidada,comprometimento_renda_bps,capacidade_mensal_residual,alerta_40_pct,possui_atraso,maior_atraso_dias,flag_vulnerabilidade,duplicatas_removidas)
                   VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (correlation_id,client,consumidor,','.join(fontes_consultadas),salario_cents,divida_total,total_vincendo,total_vencido,parcela_total,comprometimento_bps,capacidade_residual,alerta_40,possui_atraso,maior_atraso,flag_vuln,duplicatas_removidas),
            )
            gold=one(db,'SELECT * FROM semantic_painel_dividas WHERE id_semantic=?',(cursor.lastrowid,))
            alertas=[]
            if alerta_40:
                alertas.append({'codigo':'COMPROMETIMENTO_40_PCT','artigo':'Res. BCB 601, Art. 7º, IV','severidade':'ALTA','mensagem':f"Comprometimento da capacidade mensal ({format(Decimal(comprometimento_bps)/100,'.2f')}%) atingiu ou superou 40%."})
            if possui_atraso:
                alertas.append({'codigo':'OBRIGACOES_VENCIDAS','artigo':'Res. BCB 601, Art. 7º, III','severidade':'ALTA' if maior_atraso>30 else 'MODERADA','mensagem':f"Existem valores vencidos em aberto (R$ {reais(total_vencido)}; maior atraso {maior_atraso} dias)."})
            if flag_vuln=='ALTA':
                alertas.append({'codigo':'ENDIVIDAMENTO_DESPROPORCIONAL','artigo':'Res. BCB 601, Art. 7º, II e III','severidade':'ALTA','mensagem':'Indício de endividamento elevado; novas ofertas/contratações sujeitas a proteção contra superendividamento.'})
            resumo_gold={
                'salario_mensal':reais(gold['salario_mensal']),
                'divida_total_consolidada':reais(gold['divida_total_consolidada']),
                'total_vincendo':reais(gold['total_vincendo']),
                'total_vencido':reais(gold['total_vencido']),
                'parcela_mensal_consolidada':reais(gold['parcela_mensal_consolidada']),
                'comprometimento_renda_pct':format(Decimal(gold['comprometimento_renda_bps'])/100,'.2f'),
                'capacidade_mensal_residual':reais(gold['capacidade_mensal_residual']),
                'alerta_40_pct':bool(gold['alerta_40_pct']),
                'possui_atraso':bool(gold['possui_atraso']),
                'maior_atraso_dias':gold['maior_atraso_dias'],
                'flag_vulnerabilidade':gold['flag_vulnerabilidade'],
            }
            auditoria=self._record_painel_evidence(db,client,correlation_id,consumidor,'CONSULTA_PAINEL',resumo_gold,alertas)
        all_obrigacoes=[dto(r) for r in silver_rows]
        inst_filter=instituicao.strip().upper() if instituicao else None
        mod_filter=modalidade.strip().upper() if modalidade else None
        filtered=[o for o in all_obrigacoes if (not inst_filter or o['instituicao'].upper()==inst_filter) and (not mod_filter or o['codigo_modalidade'].upper()==mod_filter or o['tipo_obrigacao'].upper()==mod_filter)]
        return {
            'consumidor':consumidor,
            'fontes':{
                'core_banestes':True,
                'open_finance_autorizado':open_finance_payload is not None,
                'scr_autorizado':scr_payload is not None,
                'consultadas':fontes_consultadas,
            },
            'resumo_gold':resumo_gold,
            'alertas_risco':alertas,
            'obrigacoes':filtered,
            'filtros_disponiveis':{
                'instituicoes':sorted({o['instituicao'] for o in all_obrigacoes}),
                'modalidades':sorted({o['codigo_modalidade'] for o in all_obrigacoes}),
            },
            'arquitetura_dados':{
                'camada_bronze':'datalake_bronze_raw',
                'bronze_registros_ingeridos':bronze_total,
                'camada_silver':'datalake_silver_dividas',
                'silver_contratos_unicos':len(all_obrigacoes),
                'duplicatas_removidas':duplicatas_removidas,
                'camada_gold':'semantic_painel_dividas',
            },
            'auditoria':auditoria,
        }

    def painel_dividas_evolucao(self,client,correlation_id,consumidor='APP_PF_BANESTES',open_finance_payload=None,scr_payload=None):
        with self.db.connect() as db:
            self.client(db,client)
            latest=one(db,'SELECT * FROM semantic_painel_dividas WHERE id_cliente=? ORDER BY id_semantic DESC LIMIT 1',(client,))
        if latest is None:
            self.build_painel_dividas(client,correlation_id,consumidor,open_finance_payload,scr_payload)
            with self.db.connect() as db:
                latest=one(db,'SELECT * FROM semantic_painel_dividas WHERE id_cliente=? ORDER BY id_semantic DESC LIMIT 1',(client,))
        competencias=['2027-02','2027-03','2027-04','2027-05','2027-06','2027-07']
        factors=[Decimal('0.76'),Decimal('0.82'),Decimal('0.88'),Decimal('0.93'),Decimal('0.97'),Decimal('1.00')] if latest['flag_vulnerabilidade']=='ALTA' else [Decimal('1.15'),Decimal('1.12'),Decimal('1.09'),Decimal('1.06'),Decimal('1.03'),Decimal('1.00')]
        salario=latest['salario_mensal']
        meses=[]
        for comp,factor in zip(competencias,factors):
            div_m=int((Decimal(latest['divida_total_consolidada'])*factor).quantize(Decimal('1')))
            parc_m=int((Decimal(latest['parcela_mensal_consolidada'])*factor).quantize(Decimal('1')))
            pct_bps=int((Decimal(parc_m)*Decimal(10000)/Decimal(salario)).quantize(Decimal('1'))) if salario>0 else 0
            meses.append({
                'competencia':comp,
                'divida_total':reais(div_m),
                'parcela_mensal':reais(parc_m),
                'comprometimento_pct':format(Decimal(pct_bps)/100,'.2f'),
            })
        with self.db.transaction() as db:
            auditoria=self._record_painel_evidence(db,client,correlation_id,consumidor,'EVOLUCAO_PAINEL',{'competencias':len(meses),'ultimo_comprometimento_pct':meses[-1]['comprometimento_pct']},[])
        return {
            'consumidor':consumidor,
            'limite_alerta_pct':'40.00',
            'meses':meses,
            'auditoria':auditoria,
        }

    def simulate_painel_dividas(self,client,body,correlation_id,open_finance_payload=None,scr_payload=None):
        valor_cents=cents(body.valor_solicitado)
        require(0<valor_cents<=MAX_MONEY,422,'VALOR_INVALIDO','Informe um valor positivo dentro do limite permitido.')
        n=body.quantidade_parcelas
        with self.db.connect() as db:
            self.client(db,client)
            latest=one(db,'SELECT * FROM semantic_painel_dividas WHERE id_cliente=? ORDER BY id_semantic DESC LIMIT 1',(client,))
            prof=one(db,'SELECT * FROM dados_profissionais WHERE id_cliente=?',(client,))
            mod=one(db,'SELECT * FROM modalidades_emprestimo WHERE codigo=? AND ativa=1',(body.codigo_modalidade,))
            savings_row=one(db,"SELECT COALESCE(SUM(c.saldo_atual),0) AS total FROM contas c JOIN tipos_contas t USING(id_tipo_conta) WHERE c.id_cliente=? AND c.status_conta='ATIVA' AND t.codigo='POUPANCA'",(client,))
        if latest is None:
            self.build_painel_dividas(client,correlation_id,body.consumidor,open_finance_payload,scr_payload)
            with self.db.connect() as db:
                latest=one(db,'SELECT * FROM semantic_painel_dividas WHERE id_cliente=? ORDER BY id_semantic DESC LIMIT 1',(client,))
        vinculo=prof['tipo_vinculo'] if prof else None
        poupanca_total=savings_row['total'] if savings_row else 0
        rates={
            'CONSIGNADO':Decimal('0.0135') if vinculo=='CLT_PUBLICO' else Decimal('0.0155'),
            'EMPRESTIMO_CLT':Decimal('0.0165') if vinculo=='CLT_PUBLICO' else Decimal('0.0195'),
            'SAQUE_FGTS':Decimal('0.0179'),
            'ANTECIPACAO_CREDITO':Decimal('0.0190'),
            'CREDITO_IMOBILIARIO':Decimal('0.0085'),
            'FINANCIAMENTO_VEICULOS_BENS':Decimal('0.0145'),
            'CREDITO_PESSOAL':Decimal('0.0390'),
        }
        rate=rates[body.codigo_modalidade]
        factor=(Decimal(1)+rate)**n
        pmt_cents=int((Decimal(valor_cents)*rate*factor/(factor-Decimal(1))).quantize(Decimal('1'))) if rate>0 else int((Decimal(valor_cents)/Decimal(n)).quantize(Decimal('1')))
        total_pagar=pmt_cents*n
        total_juros=max(0,total_pagar-valor_cents)
        cet_anual=format((((Decimal(1)+rate)**12)-Decimal(1))*Decimal(100),'.2f')
        salario=latest['salario_mensal']
        parcela_atual=latest['parcela_mensal_consolidada']
        impacto_mensal=0 if body.codigo_modalidade=='SAQUE_FGTS' else pmt_cents
        parcela_proj=parcela_atual+impacto_mensal
        peso_nova_bps=int((Decimal(impacto_mensal)*Decimal(10000)/Decimal(salario)).quantize(Decimal('1'))) if salario>0 else 0
        comp_atual_bps=latest['comprometimento_renda_bps']
        comp_proj_bps=int((Decimal(parcela_proj)*Decimal(10000)/Decimal(salario)).quantize(Decimal('1'))) if salario>0 else 0
        capacidade_residual=salario-parcela_proj
        alerta_40=comp_proj_bps>=4000
        max_40=max(0,int((Decimal(salario)*Decimal('0.3999')).quantize(Decimal('1')))-parcela_atual) if salario>0 else 0
        max_min_ex=max(0,salario-60_000-parcela_atual) if salario>0 else 0
        parcela_max_segura=min(max_40,max_min_ex)

        alertas=[]
        if body.codigo_modalidade=='EMPRESTIMO_CLT' and vinculo not in ('CLT_PRIVADO','CLT_PUBLICO'):
            alertas.append({'codigo':'SUITABILITY','artigo':'Res. BCB 601, Art. 7º, I','severidade':'MODERADA','mensagem':'Modalidade Empréstimo CLT inadequada ao seu vínculo profissional atual.'})
        elif body.codigo_modalidade=='CONSIGNADO' and vinculo not in ('CLT_PUBLICO','SERVIDOR_ESTATUTARIO','APOSENTADO_INSS'):
            alertas.append({'codigo':'SUITABILITY','artigo':'Res. BCB 601, Art. 7º, I','severidade':'MODERADA','mensagem':'Modalidade Consignado inadequada ao seu vínculo profissional atual.'})
        elif body.codigo_modalidade=='CREDITO_PESSOAL' and poupanca_total>=1_000_000:
            alertas.append({'codigo':'SUITABILITY','artigo':'Res. BCB 601, Art. 7º, I','severidade':'MODERADA','mensagem':'Você possui reserva em poupança relevante; o Crédito Pessoal tem juros mais altos que alternativas com garantia ou uso parcial da reserva.'})
        if salario>0 and capacidade_residual<60_000:
            alertas.append({'codigo':'AFFORDABILITY','artigo':'Res. BCB 601, Art. 7º, II','severidade':'ALTA','mensagem':f'A renda mensal livre após parcelas (R$ {reais(capacidade_residual)}) fica abaixo do mínimo existencial de R$ 600,00.'})
        if latest['possui_atraso'] or latest['flag_vulnerabilidade']=='ALTA':
            alertas.append({'codigo':'ENDIVIDAMENTO_DESPROPORCIONAL','artigo':'Res. BCB 601, Art. 7º, III','severidade':'ALTA','mensagem':'Há indícios de endividamento elevado ou parcelas em atraso na consolidação atual.'})
        if alerta_40:
            alertas.append({'codigo':'COMPROMETIMENTO_40_PCT','artigo':'Res. BCB 601, Art. 7º, IV','severidade':'ALTA','mensagem':f"O comprometimento mensal projetado ({format(Decimal(comp_proj_bps)/100,'.2f')}%) atinge ou supera o alerta de 40%."})

        if alerta_40 or (salario>0 and capacidade_residual<60_000) or latest['flag_vulnerabilidade']=='ALTA' or latest['maior_atraso_dias']>30:
            recomendacao='BLOQUEADO_RISCO'
        elif alertas:
            recomendacao='ALERTA_SUITABILITY'
        else:
            recomendacao='APROVAVEL'

        future_months=['2027-08','2027-09','2027-10','2027-11','2027-12','2028-01']
        evolucao_futura=[]
        for idx,comp in enumerate(future_months,start=1):
            div_sem=max(0,latest['divida_total_consolidada']-parcela_atual*idx)
            rem_new=max(0,total_pagar-pmt_cents*min(idx,n))
            div_com=div_sem+rem_new
            parc_m=parcela_atual+(impacto_mensal if idx<=n else 0)
            comp_m_bps=int((Decimal(parc_m)*Decimal(10000)/Decimal(salario)).quantize(Decimal('1'))) if salario>0 else 0
            evolucao_futura.append({
                'competencia':comp,
                'divida_sem_operacao':reais(div_sem),
                'divida_com_operacao':reais(div_com),
                'comprometimento_sem_operacao_pct':format(Decimal(comp_atual_bps)/100,'.2f'),
                'comprometimento_com_operacao_pct':format(Decimal(comp_m_bps)/100,'.2f'),
            })

        resumo={
            'codigo_modalidade':body.codigo_modalidade,
            'nome_modalidade':mod['nome'] if mod else body.codigo_modalidade,
            'condicao_diferenciada':vinculo=='CLT_PUBLICO' and body.codigo_modalidade in ('CONSIGNADO','EMPRESTIMO_CLT'),
            'valor_solicitado':reais(valor_cents),
            'quantidade_parcelas':n,
            'taxa_juros_mensal':format(rate,'.4f'),
            'cet_anual_estimado_pct':cet_anual,
            'valor_parcela':reais(pmt_cents),
            'total_juros':reais(total_juros),
            'valor_total_pagar':reais(total_pagar),
            'desconto_direto_fgts':body.codigo_modalidade=='SAQUE_FGTS',
            'percentual_nova_parcela_pct':format(Decimal(peso_nova_bps)/100,'.2f'),
            'comprometimento_atual_pct':format(Decimal(comp_atual_bps)/100,'.2f'),
            'comprometimento_projetado_pct':format(Decimal(comp_proj_bps)/100,'.2f'),
            'capacidade_mensal_residual':reais(capacidade_residual),
            'parcela_maxima_segura':reais(parcela_max_segura),
            'alerta_40_pct_projetado':alerta_40,
            'recomendacao':recomendacao,
        }
        with self.db.transaction() as db:
            auditoria=self._record_painel_evidence(db,client,correlation_id,body.consumidor,'SIMULACAO_CREDITO',resumo,alertas)
        return {
            'consumidor':body.consumidor,
            'simulacao':resumo,
            'alertas_risco':alertas,
            'limite_alerta_pct':'40.00',
            'evolucao_futura':evolucao_futura,
            'ciencia_formal_obrigatoria':True,
            'auditoria':auditoria,
        }

    def accounts(self,client):
        with self.db.connect() as db:
            self.client(db,client)
            ids=many(db,'SELECT id_conta FROM contas WHERE id_cliente=? ORDER BY id_conta',(client,))
            return {'itens':[dto(self.account(db,r['id_conta'],client)) for r in ids]}

    def default_account(self,client,preferred_id=None):
        with self.db.connect() as db:
            self.client(db,client)
            if preferred_id is not None:
                row=one(db,'SELECT id_conta FROM contas WHERE id_conta=? AND id_cliente=?',(preferred_id,client))
                require(row,403,'TITULAR_DIVERGENTE','Escolha uma conta do cliente selecionado.')
                return dto(self.account(db,row['id_conta'],client))
            row=one(db,"SELECT id_conta FROM contas WHERE id_cliente=? AND status_conta='ATIVA' ORDER BY id_conta LIMIT 1",(client,))
            return dto(self.account(db,row['id_conta'],client)) if row else None

    def account_details(self,account,client):
        with self.db.connect() as db:return dto(self.account(db,account,client))

    def statement(self,account,client,limit):
        with self.db.connect() as db:
            value=self.account(db,account,client)
            return {'id_conta':account,'saldo_atual':reais(value['saldo_atual']),'itens':[dto(r) for r in many(db,'SELECT * FROM transacoes WHERE id_conta=? ORDER BY ocorrida_em DESC,id_transacao DESC LIMIT ?',(account,limit))]}

    def keys(self,account,client):
        with self.db.connect() as db:
            self.account(db,account,client)
            return {'itens':many(db,'SELECT * FROM chaves_pix WHERE id_conta=? ORDER BY id_chave_pix',(account,))}

    def lookup(self,key,client):
        with self.db.connect() as db:
            record=one(db,'SELECT p.*,c.id_cliente,c.status_conta,l.nome_completo,l.status_cadastro FROM chaves_pix p JOIN contas c USING(id_conta) JOIN clientes l USING(id_cliente) WHERE p.valor_chave=? AND p.ativa=1',(key,))
            require(record,404,'CHAVE_AUSENTE','Chave fictícia inexistente ou inativa.')
            require(record['id_cliente']!=client,422,'MESMO_TITULAR','Não é permitido enviar Pix para o próprio titular.')
            require(record['status_conta']=='ATIVA' and record['status_cadastro']=='ATIVO',409,'DESTINO_INATIVO','O destino não está ativo.')
            pix_state=self.pix_credit_consent_status(db,client)
            card=one(db,"SELECT * FROM cartoes_credito WHERE id_cliente=? AND status_cartao='ATIVO' ORDER BY id_cartao LIMIT 1",(client,)) if pix_state['autorizado'] else None
            return {
                'id_chave_pix':record['id_chave_pix'],
                'id_conta_destino':record['id_conta'],
                'destinatario':{'id_cliente':record['id_cliente'],'nome_completo':record['nome_completo']},
                'ativa':True,
                'data_referencia':pix_state['data_referencia'],
                'credito_no_pix_autorizado':pix_state['autorizado'],
                'credito_no_pix_em_carencia':pix_state['em_carencia'],
                'credito_no_pix_liberado':pix_state['liberado'],
                'carencia_ate':pix_state['carencia_ate'],
                'cartao_credito_disponivel':dto(card) if card else None,
            }

    def transfer(self,client,body,identified):
        value=cents(body.valor)
        require(0<value<=MAX_MONEY,422,'VALOR_INVALIDO','Informe valor positivo, dentro do limite permitido.')
        require(identified['id_conta_destino']==body.id_conta_destino_confirmada,409,'DESTINO_ALTERADO','Confira novamente o destinatário.')
        require(identified['destinatario']['id_cliente']!=client,422,'MESMO_TITULAR','Não é permitido enviar Pix para o próprio titular.')
        require(body.id_conta_origem!=body.id_conta_destino_confirmada,422,'MESMA_CONTA','Escolha uma conta de destino diferente.')
        with self.db.transaction() as db:
            # Releitura dentro da transação evita troca de chave/estado após a consulta HTTP.
            key=one(db,'SELECT * FROM chaves_pix WHERE id_chave_pix=? AND ativa=1',(identified['id_chave_pix'],))
            require(key and key['id_conta']==body.id_conta_destino_confirmada and key['valor_chave']==body.chave_pix_destino,409,'DESTINO_ALTERADO','Confira novamente o destinatário.')
            source=self.account(db,body.id_conta_origem,client,True)
            destination=self.account(db,key['id_conta'],identified['destinatario']['id_cliente'],True)
            require(destination['id_cliente']!=client,422,'MESMO_TITULAR','Não é permitido enviar Pix para o próprio titular.')
            require(destination['saldo_atual']+value<=MAX_MONEY,422,'LIMITE_MONETARIO','O saldo de destino ultrapassaria o limite do modelo.')
            e2e=str(uuid4());destination_balance=destination['saldo_atual']+value
            own_key=one(db,'SELECT valor_chave FROM chaves_pix WHERE id_conta=? AND ativa=1 ORDER BY id_chave_pix LIMIT 1',(source['id_conta'],))
            if body.forma_pagamento=='CARTAO_CREDITO':
                pix_state=self.pix_credit_consent_status(db,client)
                require(pix_state['autorizado'],403,'CREDITO_NO_PIX_NAO_AUTORIZADO','Autorize ofertas de crédito no Pix (Res. BCB nº 603) em Preferências de Ofertas para usar o cartão no Pix.')
                if pix_state['em_carencia']:
                    release_br='/'.join(reversed(pix_state['carencia_ate'][:10].split('-')))
                    raise BusinessError(403,'CARENCIA_24H_ATIVA',f'Carência obrigatória de 24 horas ativa (Res. BCB nº 603). O cartão de crédito no Pix será liberado em {release_br}.')
                if body.id_cartao is not None:
                    card=one(db,'SELECT * FROM cartoes_credito WHERE id_cartao=?',(body.id_cartao,))
                    require(card,404,'CARTAO_AUSENTE','Cartão de crédito não encontrado.')
                    require(card['id_cliente']==client,403,'TITULAR_DIVERGENTE','O cartão não pertence ao cliente selecionado.')
                else:
                    card=one(db,"SELECT * FROM cartoes_credito WHERE id_cliente=? AND status_cartao='ATIVO' ORDER BY id_cartao LIMIT 1",(client,))
                    require(card,404,'CARTAO_AUSENTE','Nenhum cartão de crédito ativo encontrado para este cliente.')
                require(card['status_cartao']=='ATIVO',409,'CARTAO_INATIVO','O cartão de crédito não está ativo.')
                require(card['limite_disponivel']>=value,422,'LIMITE_CARTAO_INSUFICIENTE','Limite disponível no cartão insuficiente; nenhum Pix foi feito.')
                new_limit=card['limite_disponivel']-value
                db.execute('UPDATE cartoes_credito SET limite_disponivel=? WHERE id_cartao=?',(new_limit,card['id_cartao']))
                db.execute('UPDATE contas SET saldo_atual=? WHERE id_conta=?',(destination_balance,destination['id_conta']))
                credit=self.db.ledger(db,destination['id_conta'],'PIX_RECEBIDO','CREDITO',value,destination_balance,e2e,own_key['valor_chave'] if own_key else None)
                now_iso=stamp();ev_id=str(uuid4());ret_ate=five_years_later(now_iso)
                digest=authorization_hash({'evidencia_id':ev_id,'codigo_e2e_pix':e2e,'id_cliente_pagador':client,'id_cartao':card['id_cartao'],'valor_original':value,'criado_em':now_iso,'retencao_ate':ret_ate})
                db.execute(
                    """INSERT INTO operacoes_pix_credito
                       (codigo_e2e_pix,id_cliente_pagador,id_conta_origem,id_cartao,id_cliente_recebedor,id_conta_destino,valor_original,valor_devolvido,status_credito,criado_em,evidencia_id,retencao_ate,hash_sha256)
                       VALUES(?,?,?,?,?,?,?,0,'ATIVO',?,?,?,?)""",
                    (e2e,client,source['id_conta'],card['id_cartao'],destination['id_cliente'],destination['id_conta'],value,now_iso,ev_id,ret_ate,digest),
                )
                op_row=one(db,'SELECT * FROM operacoes_pix_credito WHERE codigo_e2e_pix=?',(e2e,))
                updated_card=one(db,'SELECT * FROM cartoes_credito WHERE id_cartao=?',(card['id_cartao'],))
                return {'codigo_e2e_pix':e2e,'forma_pagamento':'CARTAO_CREDITO','debito':None,'credito':dto(credit),'saldo_origem':reais(source['saldo_atual']),'cartao':dto(updated_card),'operacao_pix_credito':dto(op_row)}
            require(source['saldo_atual']>=value,422,'SALDO_INSUFICIENTE','Saldo insuficiente; nenhum Pix foi feito.')
            source_balance=source['saldo_atual']-value
            db.execute('UPDATE contas SET saldo_atual=? WHERE id_conta=?',(source_balance,source['id_conta']))
            db.execute('UPDATE contas SET saldo_atual=? WHERE id_conta=?',(destination_balance,destination['id_conta']))
            debit=self.db.ledger(db,source['id_conta'],'PIX_ENVIADO','DEBITO',value,source_balance,e2e,body.chave_pix_destino)
            credit=self.db.ledger(db,destination['id_conta'],'PIX_RECEBIDO','CREDITO',value,destination_balance,e2e,own_key['valor_chave'] if own_key else None)
        return {'codigo_e2e_pix':e2e,'forma_pagamento':'SALDO_CONTA','debito':dto(debit),'credito':dto(credit),'saldo_origem':reais(source_balance)}

    def products(self,client,kind):
        with self.db.connect() as db:
            self.client(db,client)
            table,order=('cartoes_credito','id_cartao') if kind=='cartoes' else ('emprestimos','id_emprestimo')
            return {'itens':[dto(r) for r in many(db,f'SELECT * FROM {table} WHERE id_cliente=? ORDER BY {order}',(client,))]}

    def installments(self,loan,client):
        with self.db.connect() as db:
            value=one(db,'SELECT * FROM emprestimos WHERE id_emprestimo=?',(loan,))
            require(value,404,'EMPRESTIMO_AUSENTE','Empréstimo fictício não encontrado.')
            require(value['id_cliente']==client,403,'TITULAR_DIVERGENTE','O empréstimo não pertence ao cliente selecionado.')
            return {'id_emprestimo':loan,'itens':[dto(r) for r in many(db,'SELECT * FROM parcelas_emprestimo WHERE id_emprestimo=? ORDER BY numero_parcela',(loan,))]}

    def _evaluate_anticipation(self,prof,ir_data):
        today=datetime.now(timezone.utc).date()
        vinculo=prof.get('tipo_vinculo') if prof else None
        banco_sal=prof.get('banco_recebimento_salario') if prof else None
        dec_ok=False;avos=0;dec_teto='0.00';dec_motivo=None
        if not prof or vinculo not in ('CLT_PRIVADO','CLT_PUBLICO','SERVIDOR_ESTATUTARIO','APOSENTADO_INSS'):
            dec_motivo='Vínculo sem direito a 13º salário'
        elif banco_sal!='BANESTES':
            dec_motivo='Salário recebido em outro banco'
        else:
            admissao_raw=prof.get('data_admissao')
            try:admissao=date.fromisoformat(admissao_raw) if admissao_raw else None
            except ValueError:admissao=None
            if not admissao or (today-admissao).days<90:
                dec_motivo='Requer mínimo de 90 dias de admissão'
            else:
                avos=12 if admissao.year<today.year else max(0,12-admissao.month+(1 if admissao.day<=15 else 0))
                if avos<=0:dec_motivo='Sem avos de 13º no ano corrente'
                else:
                    dec_ok=True
                    dec_teto=reais(int((Decimal(cents(prof['salario_mensal']))*Decimal(avos)/Decimal(12)*Decimal('0.70')).quantize(Decimal('1'))))
        decimo={'elegivel':dec_ok,'avos_13':avos,'teto_estimado':dec_teto,'motivo_indisponibilidade':dec_motivo}
        rest=(ir_data or {}).get('restituicao')
        ir_ok=False;ir_teto='0.00';ir_motivo=None
        if not (ir_data or {}).get('possui_restituicao') or not rest or cents(rest.get('valor_restituicao','0.00'))<=0:
            ir_motivo='Sem restituição de IR a receber'
        elif rest.get('status_lote')!='A_RECEBER':
            ir_motivo='Restituição já paga ou em malha fina'
        elif rest.get('banco_destino_restituicao')!='BANESTES':
            ir_motivo=f"Restituição direcionada para {rest.get('banco_destino_restituicao')}"
        else:
            ir_ok=True
            ir_teto=reais(int((Decimal(cents(rest['valor_restituicao']))*Decimal('0.70')).quantize(Decimal('1'))))
        ir={'elegivel':ir_ok,'teto_estimado':ir_teto,'motivo_indisponibilidade':ir_motivo}
        if dec_ok and ir_ok:resumo='13º Salário e Restituição IR disponíveis'
        elif dec_ok:resumo=f'13º Salário disponível · IR: {ir_motivo}'
        elif ir_ok:resumo=f'Restituição IR disponível · 13º: {dec_motivo}'
        else:resumo=None
        return {'decimo_terceiro':decimo,'restituicao_ir':ir,'resumo':resumo}

    def catalog_loan_modalities(self):
        with self.db.connect() as db:
            rows=many(db,"SELECT id_modalidade,codigo,nome,descricao,ordem_exibicao FROM modalidades_emprestimo WHERE ativa=1 AND codigo IN ('FINANCIAMENTO_VEICULOS_BENS','SAQUE_FGTS') ORDER BY ordem_exibicao,id_modalidade")
        return {'itens':rows}

    def get_modality(self,codigo):
        with self.db.connect() as db:
            row=one(db,'SELECT id_modalidade,codigo,nome,descricao,ordem_exibicao FROM modalidades_emprestimo WHERE codigo=? AND ativa=1',(codigo,))
        require(row,404,'MODALIDADE_AUSENTE','Modalidade de empréstimo não encontrada.')
        return row

    def loan_modality_eligibility(self,codigo,prof=None,fgts_data=None,ir_data=None):
        row=self.get_modality(codigo)
        vinculo=prof.get('tipo_vinculo') if prof else None
        elegivel=True;diferenciada=False;motivo=None;detalhes=None;dados_externos=None
        if codigo=='CONSIGNADO':
            elegivel=vinculo in ('CLT_PUBLICO','SERVIDOR_ESTATUTARIO','APOSENTADO_INSS')
            diferenciada=vinculo=='CLT_PUBLICO'
            if not elegivel:motivo='Requer vínculo elegível ao consignado'
        elif codigo=='EMPRESTIMO_CLT':
            elegivel=vinculo in ('CLT_PRIVADO','CLT_PUBLICO')
            diferenciada=vinculo=='CLT_PUBLICO'
            if not elegivel:motivo='Disponível apenas para vínculo CLT'
        elif codigo=='ANTECIPACAO_CREDITO':
            antecipacao=self._evaluate_anticipation(prof,ir_data)
            elegivel=antecipacao['decimo_terceiro']['elegivel'] or antecipacao['restituicao_ir']['elegivel']
            detalhes=antecipacao
            dados_externos={'restituicao_ir':ir_data}
            if not elegivel:motivo=f"13º: {antecipacao['decimo_terceiro']['motivo_indisponibilidade']} · IR: {antecipacao['restituicao_ir']['motivo_indisponibilidade']}"
        elif codigo=='SAQUE_FGTS':
            fgts_obj=(fgts_data or {}).get('fgts')
            has_fgts=bool((fgts_data or {}).get('possui_fgts') and fgts_obj and fgts_obj.get('saque_aniversario_ativo') and cents(fgts_obj.get('saldo_disponivel','0.00'))>0)
            elegivel=has_fgts
            dados_externos={'fgts':fgts_data}
            if not elegivel:motivo='Sem saldo FGTS elegível'
        result={
            'id_modalidade':row['id_modalidade'],'codigo':codigo,'nome':row['nome'],'descricao':row['descricao'],
            'elegivel':elegivel,'condicao_diferenciada':diferenciada,'motivo_indisponibilidade':motivo,
        }
        if detalhes is not None:result['detalhes']=detalhes
        if dados_externos is not None:result['dados_externos']=dados_externos
        return result

    def evaluate_suitability(self,client,body):
        with self.db.connect() as db:
            self.client(db,client)
            prof=one(db,'SELECT * FROM dados_profissionais WHERE id_cliente=?',(client,))
            fgts_row=one(db,'SELECT * FROM saldos_fgts WHERE id_cliente=?',(client,))
            savings_row=one(db,"SELECT COALESCE(SUM(c.saldo_atual),0) AS total FROM contas c JOIN tipos_contas t USING(id_tipo_conta) WHERE c.id_cliente=? AND c.status_conta='ATIVA' AND t.codigo='POUPANCA'",(client,))
        vinculo=prof['tipo_vinculo'] if prof else None
        poupanca_total=savings_row['total'] if savings_row else 0
        dinheiro_novo_cents=cents(body.valor_dinheiro_novo)
        vulneravel=body.flag_vulnerabilidade=='ALTA' or body.possui_atraso
        code=body.tipo_oferta

        if code=='RENEGOCIACAO_SEM_DINHEIRO_NOVO':
            if dinheiro_novo_cents>0:
                return {
                    'id_cliente':client,'tipo_oferta':code,'fit_produto':'SEM_FIT','vulneravel':vulneravel,
                    'permitido_vulneravel':False,'excecao_renegociacao':False,
                    'codigo_motivo':'VEDACAO_DINHEIRO_NOVO_VULNERAVEL',
                    'motivo':'Renegociação para alívio de dívida não pode incluir dinheiro novo (Res. BCB nº 602).',
                }
            return {
                'id_cliente':client,'tipo_oferta':code,'fit_produto':'ALTO_FIT','vulneravel':vulneravel,
                'permitido_vulneravel':True,'excecao_renegociacao':vulneravel,
                'codigo_motivo':'EXCECAO_RENEGOCIACAO_VULNERAVEL' if vulneravel else 'OFERTA_PERMITIDA',
                'motivo':'Exceção permitida pela Res. BCB nº 602: renegociação sem dinheiro novo focada em reduzir juros e parcela.' if vulneravel else 'Proposta de reorganização de parcelas sem dinheiro novo.',
            }

        if vulneravel:
            return {
                'id_cliente':client,'tipo_oferta':code,'fit_produto':'SEM_FIT','vulneravel':True,
                'permitido_vulneravel':False,'excecao_renegociacao':False,
                'codigo_motivo':'VEDACAO_DINHEIRO_NOVO_VULNERAVEL',
                'motivo':'Oferta de dinheiro novo vedada pela Res. BCB nº 602 para cliente vulnerável ou com atraso ativo. Redirecionar para Renegociação sem dinheiro novo ou Painel de Dívidas.',
            }

        fit='ALTO_FIT';codigo_motivo='OFERTA_PERMITIDA';motivo='Produto adequado ao perfil financeiro e profissional do cliente.'
        if code=='CONSIGNADO' and vinculo not in ('CLT_PUBLICO','SERVIDOR_ESTATUTARIO','APOSENTADO_INSS'):
            fit='SEM_FIT';codigo_motivo='SEM_FIT_PRODUTO';motivo='Consignado sem aderência ao vínculo profissional atual.'
        elif code=='EMPRESTIMO_CLT' and vinculo not in ('CLT_PRIVADO','CLT_PUBLICO'):
            fit='SEM_FIT';codigo_motivo='SEM_FIT_PRODUTO';motivo='Empréstimo CLT disponível apenas para vínculo CLT.'
        elif code=='SAQUE_FGTS' and not (fgts_row and fgts_row['saque_aniversario_ativo'] and fgts_row['saldo_disponivel']>0):
            fit='SEM_FIT';codigo_motivo='SEM_FIT_PRODUTO';motivo='Cliente sem conta FGTS elegível ao Saque-Aniversário.'
        elif code=='CREDITO_PESSOAL' and poupanca_total>=1_000_000:
            fit='MEDIO_FIT';codigo_motivo='OFERTA_PERMITIDA_COM_ALERTA';motivo='Cliente possui reserva em poupança relevante; exibir alerta educativo sobre juros do Crédito Pessoal (Res. 601/602).'
        elif body.flag_vulnerabilidade=='MODERADA' and code=='CREDITO_PESSOAL':
            fit='MEDIO_FIT';codigo_motivo='OFERTA_PERMITIDA_COM_ALERTA';motivo='Comprometimento moderado: recomendar linhas com garantia ou menor custo antes de Crédito Pessoal.'
        return {
            'id_cliente':client,'tipo_oferta':code,'fit_produto':fit,'vulneravel':False,
            'permitido_vulneravel':True,'excecao_renegociacao':False,
            'codigo_motivo':codigo_motivo,'motivo':motivo,
        }

    def orchestrate_offer_dispatch(self,client,body,correlation_id,prefs,painel,suitability):
        code=body.tipo_oferta
        resumo_gold=painel['resumo_gold']
        flag_vuln=resumo_gold['flag_vulnerabilidade']
        comp_pct=resumo_gold['comprometimento_renda_pct']
        dinheiro_novo_cents=cents(body.valor_dinheiro_novo)
        pref_map={item['tipo_oferta']:item for item in prefs.get('itens',[])}
        offer_pref=pref_map.get(code)
        opt_in_ok=True if code=='RENEGOCIACAO_SEM_DINHEIRO_NOVO' else bool(offer_pref and offer_pref['autorizada'])
        fit=suitability['fit_produto']

        if not opt_in_ok:
            decisao='SUPRIMIR';codigo_motivo='OPT_OUT_OU_NAO_AUTORIZADO'
            motivo='Oferta suprimida (Res. BCB nº 602): cliente não autorizou ou revogou o recebimento desta modalidade em Preferências de Ofertas.'
        elif not suitability['permitido_vulneravel']:
            decisao='SUPRIMIR';codigo_motivo=suitability['codigo_motivo'];motivo=suitability['motivo']
        elif fit=='SEM_FIT':
            decisao='SUPRIMIR';codigo_motivo=suitability['codigo_motivo'];motivo=suitability['motivo']
        elif fit=='MEDIO_FIT':
            decisao='ALERTAR';codigo_motivo=suitability['codigo_motivo'];motivo=suitability['motivo']
        else:
            decisao='PERMITIR';codigo_motivo=suitability['codigo_motivo'];motivo=suitability['motivo']

        trilha=[
            {'squad':'Squad 1 · Consentimento','status':'PASSOU' if opt_in_ok else 'BLOQUEADO','detalhe':'Exceção de renegociação sem dinheiro novo (Res. 602)' if code=='RENEGOCIACAO_SEM_DINHEIRO_NOVO' else ('Autorizado em Preferências de Ofertas' if opt_in_ok else 'Opt-out ou ainda não autorizado')},
            {'squad':'Squad 3 · Affordability (Painel de Dívidas)','status':'ALERTA' if flag_vuln!='BAIXA' else 'PASSOU','detalhe':f"Comprometimento {comp_pct}% · Vulnerabilidade {flag_vuln} · Atraso {'sim' if resumo_gold['possui_atraso'] else 'não'}"},
            {'squad':'Squad 2 · Suitability','status':'BLOQUEADO' if (not suitability['permitido_vulneravel'] or fit=='SEM_FIT') else ('ALERTA' if fit=='MEDIO_FIT' else 'PASSOU'),'detalhe':f"{fit} · {suitability['motivo']}"},
        ]

        titles={
            'CONSIGNADO':'Oferta de Empréstimo Consignado',
            'EMPRESTIMO_CLT':'Oferta de Empréstimo CLT',
            'CREDITO_PESSOAL':'Oferta de Crédito Pessoal',
            'ANTECIPACAO_CREDITO':'Oferta de Antecipação de Crédito',
            'CREDITO_IMOBILIARIO':'Oferta de Crédito Imobiliário',
            'FINANCIAMENTO_VEICULOS_BENS':'Oferta de Financiamento de Veículos/Bens',
            'SAQUE_FGTS':'Oferta de Saque FGTS',
            'RENEGOCIACAO_SEM_DINHEIRO_NOVO':'Proposta de Renegociação (sem dinheiro novo)',
        }
        client_messages={
            'RENEGOCIACAO_SEM_DINHEIRO_NOVO':'Unifique suas parcelas atuais com juros menores e alívio mensal, sem contratar dinheiro novo.',
            'CREDITO_PESSOAL':'Crédito Pessoal disponível. Atenção: compare taxas e avalie se usar parte da sua reserva é mais vantajoso.' if decisao=='ALERTAR' else 'Você tem oferta de Crédito Pessoal disponível para simulação no app.',
        }
        titulo=titles.get(code,code)
        mensagem_cliente=client_messages.get(code,f'{titulo} disponível para simulação transparente no Painel de Dívidas.')

        evidencia_id=str(uuid4());ocorrido_em=stamp();retencao_ate=five_years_later(ocorrido_em)
        trilha_json=json.dumps(trilha,ensure_ascii=False,separators=(',',':'))
        digest=authorization_hash({
            'evidencia_id':evidencia_id,'correlation_id':correlation_id,'id_cliente':client,
            'tipo_oferta':code,'valor_dinheiro_novo':dinheiro_novo_cents,'canal':body.canal,
            'decisao':decisao,'codigo_motivo':codigo_motivo,'flag_vulnerabilidade':flag_vuln,
            'fit_produto':fit,'comprometimento_pct':comp_pct,'ocorrido_em':ocorrido_em,'retencao_ate':retencao_ate,
        })
        notificacao=None
        with self.db.transaction() as db:
            self.client(db,client)
            db.execute(
                """INSERT INTO evidencias_ofertas_disparadas
                   (evidencia_id,correlation_id,id_cliente,tipo_oferta,valor_dinheiro_novo,canal,decisao,codigo_motivo,motivo,flag_vulnerabilidade,fit_produto,comprometimento_pct,trilha_decisao_json,ocorrido_em,retencao_ate,hash_sha256)
                   VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
                (evidencia_id,correlation_id,client,code,dinheiro_novo_cents,body.canal,decisao,codigo_motivo,motivo,flag_vuln,fit,comp_pct,trilha_json,ocorrido_em,retencao_ate,digest),
            )
            if decisao in ('PERMITIR','ALERTAR'):
                cur=db.execute(
                    """INSERT INTO notificacoes_ofertas
                       (id_cliente,evidencia_id,tipo_oferta,titulo,mensagem,decisao,lida,criada_em)
                       VALUES(?,?,?,?,?,?,0,?)""",
                    (client,evidencia_id,code,titulo,mensagem_cliente,decisao,ocorrido_em),
                )
                notificacao=one(db,'SELECT * FROM notificacoes_ofertas WHERE id_notificacao=?',(cur.lastrowid,))
                notificacao['lida']=bool(notificacao['lida'])
        auditoria={
            'evidencia_id':evidencia_id,'correlation_id':correlation_id,'ocorrido_em':ocorrido_em,
            'retencao_ate':retencao_ate,'politica_retencao':'BCB_5_ANOS_IMUTAVEL','hash_sha256':digest,
        }
        payload={
            'id_cliente':client,'tipo_oferta':code,'valor_dinheiro_novo':reais(dinheiro_novo_cents),
            'canal':body.canal,'decisao':decisao,'codigo_motivo':codigo_motivo,'motivo':motivo,
            'notificacao_entregue':notificacao is not None,'notificacao':notificacao,
            'flag_vulnerabilidade':flag_vuln,'fit_produto':fit,'comprometimento_pct':comp_pct,
            'trilha_orquestracao':trilha,'auditoria':auditoria,
        }
        status_code=403 if decisao=='SUPRIMIR' else 200
        err={'codigo':codigo_motivo,'mensagem':motivo} if decisao=='SUPRIMIR' else None
        return status_code,payload,err

    def list_offer_notifications(self,client,mark_read=False):
        with self.db.transaction() as db:
            self.client(db,client)
            rows=many(db,'SELECT * FROM notificacoes_ofertas WHERE id_cliente=? ORDER BY id_notificacao DESC',(client,))
            unread_before=sum(1 for r in rows if not r['lida'])
            if mark_read and unread_before>0:
                db.execute('UPDATE notificacoes_ofertas SET lida=1 WHERE id_cliente=? AND lida=0',(client,))
        itens=[{**r,'lida':True if mark_read else bool(r['lida'])} for r in rows]
        return {'id_cliente':client,'nao_lidas':0 if mark_read else unread_before,'total':len(itens),'itens':itens}

    def list_offer_audit_log(self,limit=50):
        with self.db.connect() as db:
            rows=many(db,"""SELECT e.*,c.nome_completo
                            FROM evidencias_ofertas_disparadas e
                            JOIN clientes c USING(id_cliente)
                            ORDER BY e.id_evidencia_oferta DESC LIMIT ?""",(limit,))
        itens=[]
        for r in rows:
            item={**r,'valor_dinheiro_novo':reais(r['valor_dinheiro_novo']),'trilha_orquestracao':json.loads(r.pop('trilha_decisao_json'))}
            itens.append(item)
        return {'politica_retencao':'BCB_5_ANOS_IMUTAVEL','total':len(itens),'itens':itens}

    def list_pix_credit_operations(self,client):
        with self.db.connect() as db:
            self.client(db,client)
            rows=many(db,"""SELECT o.*, c.bandeira, c.ultimos_digitos, r.nome_completo AS nome_recebedor
                            FROM operacoes_pix_credito o
                            JOIN cartoes_credito c ON c.id_cartao=o.id_cartao
                            JOIN clientes r ON r.id_cliente=o.id_cliente_recebedor
                            WHERE o.id_cliente_pagador=?
                            ORDER BY o.id_operacao_pix_credito DESC""",(client,))
        itens=[]
        for r in rows:
            rem=max(0,r['valor_original']-r['valor_devolvido'])
            itens.append({**dto(r),'valor_remanescente':reais(rem)})
        return {'id_cliente':client,'total':len(itens),'itens':itens}

    def external_spi_refund(self,body):
        return {
            'sistema_externo':'SPI_BACEN',
            'codigo_e2e_pix_original':body.codigo_e2e_pix,
            'codigo_e2e_devolucao':'D'+str(uuid4()).replace('-','').upper()[:24],
            'valor_devolvido':body.valor,
            'motivo':body.motivo,
            'status_spi':'LIQUIDADA_SPI',
            'liquidado_em':stamp(),
        }

    def validate_pix_credit_refund(self,client,body):
        with self.db.connect() as db:
            op=one(db,'SELECT * FROM operacoes_pix_credito WHERE codigo_e2e_pix=?',(body.codigo_e2e_pix,))
            require(op,404,'PIX_CREDITO_AUSENTE','Operação de Pix no cartão não encontrada para este código E2E.')
            require(client in (op['id_cliente_pagador'],op['id_cliente_recebedor']),403,'TITULAR_DIVERGENTE','Você não participa desta operação Pix-Crédito.')
            require(op['status_credito']!='ESTORNADO_TOTAL',409,'PIX_JA_DEVOLVIDO','Esta operação de Pix no cartão já foi totalmente devolvida.')
            rem=op['valor_original']-op['valor_devolvido']
            refund_cents=cents(body.valor) if body.valor is not None else rem
            require(0<refund_cents<=rem,422,'VALOR_DEVOLUCAO_INVALIDO',f'Informe um valor de devolução entre R$ 0,01 e R$ {reais(rem)}.')
            dest=one(db,'SELECT saldo_atual FROM contas WHERE id_conta=?',(op['id_conta_destino'],))
            require(dest and dest['saldo_atual']>=refund_cents,422,'SALDO_DESTINO_INSUFICIENTE_DEVOLUCAO','Saldo insuficiente na conta recebedora para concluir a devolução.')
            return {'valor_devolucao':reais(refund_cents),'valor_devolucao_cents':refund_cents}

    def execute_pix_credit_refund(self,client,body,spi_receipt):
        with self.db.transaction() as db:
            op=one(db,'SELECT * FROM operacoes_pix_credito WHERE codigo_e2e_pix=?',(body.codigo_e2e_pix,))
            require(op,404,'PIX_CREDITO_AUSENTE','Operação de Pix no cartão não encontrada.')
            require(client in (op['id_cliente_pagador'],op['id_cliente_recebedor']),403,'TITULAR_DIVERGENTE','Você não participa desta operação Pix-Crédito.')
            require(op['status_credito']!='ESTORNADO_TOTAL',409,'PIX_JA_DEVOLVIDO','Esta operação de Pix no cartão já foi totalmente devolvida.')
            rem=op['valor_original']-op['valor_devolvido']
            refund_cents=cents(spi_receipt['valor_devolvido'])
            require(0<refund_cents<=rem,422,'VALOR_DEVOLUCAO_INVALIDO',f'Valor de devolução excede o saldo remanescente (R$ {reais(rem)}).')
            dest=one(db,'SELECT * FROM contas WHERE id_conta=?',(op['id_conta_destino'],))
            require(dest and dest['saldo_atual']>=refund_cents,422,'SALDO_DESTINO_INSUFICIENTE_DEVOLUCAO','Saldo insuficiente na conta recebedora para concluir a devolução.')
            card=one(db,'SELECT * FROM cartoes_credito WHERE id_cartao=?',(op['id_cartao'],))
            require(card,404,'CARTAO_AUSENTE','Cartão da operação original não encontrado.')

            new_dest_balance=dest['saldo_atual']-refund_cents
            db.execute('UPDATE contas SET saldo_atual=? WHERE id_conta=?',(new_dest_balance,dest['id_conta']))
            now_iso=stamp()
            refund_tx=self.db.ledger(
                db,dest['id_conta'],'PIX_ENVIADO','DEBITO',refund_cents,new_dest_balance,
                spi_receipt['codigo_e2e_devolucao'],None,occurred=now_iso,
                description=f'Devolução Pix-Crédito ({body.motivo})',
            )
            new_limit=min(card['limite_total'],card['limite_disponivel']+refund_cents)
            db.execute('UPDATE cartoes_credito SET limite_disponivel=? WHERE id_cartao=?',(new_limit,card['id_cartao']))
            new_devolvido=op['valor_devolvido']+refund_cents
            new_status='ESTORNADO_TOTAL' if new_devolvido>=op['valor_original'] else 'ESTORNADO_PARCIAL'
            db.execute(
                """UPDATE operacoes_pix_credito
                   SET valor_devolvido=?,status_credito=?,motivo_devolucao=?,codigo_e2e_devolucao=?,devolvido_em=?
                   WHERE id_operacao_pix_credito=?""",
                (new_devolvido,new_status,body.motivo,spi_receipt['codigo_e2e_devolucao'],now_iso,op['id_operacao_pix_credito']),
            )
            updated_op=one(db,'SELECT * FROM operacoes_pix_credito WHERE id_operacao_pix_credito=?',(op['id_operacao_pix_credito'],))
            updated_card=one(db,'SELECT * FROM cartoes_credito WHERE id_cartao=?',(card['id_cartao'],))
        return {
            'operacao_pix_credito':{**dto(updated_op),'valor_remanescente':reais(max(0,updated_op['valor_original']-updated_op['valor_devolvido']))},
            'valor_devolvido':reais(refund_cents),
            'encargo_financeiro_cobrado':'0.00',
            'cartao':dto(updated_card),
            'estorno_recebedor':dto(refund_tx),
            'liquidacao_spi':spi_receipt,
            'auditoria':{
                'evidencia_id':updated_op['evidencia_id'],
                'retencao_ate':updated_op['retencao_ate'],
                'politica_retencao':'BCB_5_ANOS_IMUTAVEL',
                'hash_sha256':updated_op['hash_sha256'],
            },
        }
