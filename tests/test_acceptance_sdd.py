"""Treze critérios CHG-30, exercitados em HTTP/TCP e SQLite reais."""
import json
import sqlite3
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal
from pathlib import Path
from uuid import uuid4
import pytest
from openapi_spec_validator import validate
from app.database import Database,TABLES,ALL_TABLES,one

def test_ca82_01_ten_tables_and_closed_routes(demo):
    with demo.database.connect() as db:
        assert {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'") }==ALL_TABLES
        assert db.execute('PRAGMA foreign_key_check').fetchall()==[]
    schema=demo.client.get('/openapi.json').json()
    assert len(schema['paths'])==44
    assert sum(len(methods) for methods in schema['paths'].values())==46
    assert schema['openapi']=='3.0.3';validate(schema)
    assert schema['paths']['/api/v1/pix/transferencias']['post']['responses']['422']['content']['application/json']['schema']['$ref'].endswith('/Envelope')
    assert '/api/v1/contas/{id_conta}/depositos' not in schema['paths']
    assert '/api/v1/contas/{id_conta}/saques' not in schema['paths']
    for path in ['/api/v1/contas','/api/v1/operacoes/contas/1/contexto','/api/v1/motor/regras','/api/v1/emprestimos/simular','/external/banco-externo/v1/emprestimos/contratar']:
        r=demo.client.get(path);assert r.status_code==404
        assert set(r.json())=={'dados','erro','meta'}
    for path in ['/api/v1/contas/1/depositos','/api/v1/contas/1/saques']:
        r=demo.client.post(path,json={'valor':'10.00'});assert r.status_code==404
        assert set(r.json())=={'dados','erro','meta'}

def test_ca82_02_incompatible_database_is_not_destroyed(tmp_path):
    path=tmp_path/'other.db'
    with sqlite3.connect(path) as db:db.execute('CREATE TABLE legacy(id INTEGER)');db.execute('INSERT INTO legacy VALUES(7)')
    before=path.read_bytes()
    with pytest.raises(RuntimeError,match='incompatível'):Database(path)
    assert path.read_bytes()==before
    # CA95-01: schema extensivel aceita tabela adicional sem quebrar bancos existentes
    ext=tmp_path/'extensible.db'
    Database(ext)
    with sqlite3.connect(ext) as db:
        db.execute('CREATE TABLE modulo_futuro_601(id INTEGER PRIMARY KEY, nota TEXT)')
        db.execute("INSERT INTO modulo_futuro_601 VALUES(1,'ok')")
    reopened=Database(ext)
    with reopened.connect() as db:
        assert db.execute('SELECT nota FROM modulo_futuro_601 WHERE id=1').fetchone()[0]=='ok'
    script=Path('tools/rebuild_local_database.py').read_text(encoding='utf-8')
    assert "ROOT/'runtime'" in script and "'-wal','-shm','-journal'" in script and 'rmtree' not in script

def test_ca83_01_client_without_account_and_two_accounts(demo, without_account):
    assert len(demo.client.get('/api/v1/clientes/1/contas').json()['dados']['itens'])==2
    for resource in ['contas','cartoes','emprestimos']:
        r=demo.client.get(f'/api/v1/clientes/3/{resource}',headers={'X-Cliente-ID':'3'})
        assert r.status_code==200
        assert len(r.json()['dados']['itens'])==(0 if resource=='contas' else 1)
    loan=demo.client.get('/api/v1/clientes/3/emprestimos',headers={'X-Cliente-ID':'3'}).json()['dados']['itens'][0]
    assert loan['id_conta_destino'] is None
    assert demo.client.post('/api/v1/sessao/entrar',json={'id_cliente':3}).json()['dados']['id_conta_selecionada'] is None
    with demo.database.connect() as db:
        with pytest.raises(sqlite3.IntegrityError):db.execute('UPDATE contas SET id_cliente=999 WHERE id_conta=1')

def test_ca83_02_entry_uses_only_client_and_accounts(demo):
    interaction=str(uuid4())
    r=demo.client.post('/api/v1/sessao/entrar',json={'id_cliente':1},headers={'X-Interacao-ID':interaction})
    assert r.status_code==200 and r.json()['dados']['id_conta_selecionada']==1 and r.json()['dados']['conta_selecionada']['saldo_atual']=='1000.00'
    calls=demo.client.get(f'/api/v1/observabilidade/interacoes/{interaction}/chamadas').json()['dados']['itens']
    assert [c['endpoint'] for c in calls]==['/api/v1/sessao/entrar','/api/v1/clientes/1','/api/v1/clientes/1/preferencias-ofertas']
    assert [c['servico_destino'] for c in calls]==['entrada','clientes','preferencias']
    root=calls[0]['call_id'];assert all(c['parent_call_id']==root for c in calls[1:])
    assert all(c['status_http']==200 for c in calls)
    assert demo.client.post('/api/v1/sessao/entrar',json={'id_cliente':99}).status_code==404
    with demo.database.transaction() as db:db.execute("UPDATE clientes SET status_cadastro='BLOQUEADO' WHERE id_cliente=1")
    blocked_inter=str(uuid4())
    assert demo.client.post('/api/v1/sessao/entrar',json={'id_cliente':1},headers={'X-Interacao-ID':blocked_inter}).status_code==409
    blocked_calls=demo.client.get(f'/api/v1/observabilidade/interacoes/{blocked_inter}/chamadas').json()['dados']['itens']
    assert [c['endpoint'] for c in blocked_calls]==['/api/v1/sessao/entrar','/api/v1/clientes/1']

def test_ca84_01_statement_and_seed_reconcile(demo):
    for account,client in [(1,1),(2,1),(3,2),(4,3)]:
        statement=demo.client.get(f'/api/v1/contas/{account}/extrato',headers={'X-Cliente-ID':str(client)}).json()['dados']
        total=sum((Decimal(t['valor'])*(1 if t['natureza']=='CREDITO' else -1) for t in statement['itens']),Decimal(0))
        assert total==Decimal(statement['saldo_atual'])
        assert statement['itens']==sorted(statement['itens'],key=lambda t:(t['ocorrida_em'],t['id_transacao']),reverse=True)

def test_ca92_removed_deposit_withdraw_and_exact_pix_refusal(demo):
    import app.main as main_mod, app.models as models_mod, app.operations as ops_mod
    assert not hasattr(models_mod,'Movement')
    assert not hasattr(ops_mod.Operations,'movement')
    assert 'depositos' not in Path(main_mod.__file__).read_text(encoding='utf-8')
    assert 'saques' not in Path(main_mod.__file__).read_text(encoding='utf-8')
    before=demo.client.get('/api/v1/contas/1/extrato').json()['dados']
    for path in ['/api/v1/contas/1/depositos','/api/v1/contas/1/saques']:
        assert demo.client.post(path,json={'valor':'1.00'}).status_code==404
    for value in ['0.00','-1.00','1.001','NaN',True,1.00,'10000000000000.00']:
        assert demo.client.post('/api/v1/pix/transferencias',json=transfer_body(valor=value)).status_code==422
    assert demo.client.post('/api/v1/pix/transferencias',json=transfer_body(valor='1000.01')).status_code==422
    assert demo.client.get('/api/v1/contas/1/extrato').json()['dados']==before
    assert demo.client.post('/api/v1/pix/transferencias',json=transfer_body(valor='0.01')).json()['dados']['saldo_origem']=='999.99'
    with demo.database.transaction() as db:db.execute("UPDATE contas SET status_conta='BLOQUEADA' WHERE id_conta=1")
    assert demo.client.post('/api/v1/pix/transferencias',json=transfer_body(valor='1.00')).status_code==409

def transfer_body(**changes):
    return {'id_conta_origem':1,'chave_pix_destino':'mariana.demo@example.invalid','id_conta_destino_confirmada':3,'valor':'25.00','confirmo_destinatario':True}|changes

def test_ca84_03_concurrency_and_pix_rollback(demo,monkeypatch):
    with ThreadPoolExecutor(max_workers=2) as pool:
        results=list(pool.map(lambda _:demo.client.post('/api/v1/pix/transferencias',json=transfer_body(valor='600.00')).status_code,range(2)))
    assert sorted(results)==[201,422]
    assert demo.client.get('/api/v1/contas/1').json()['dados']['saldo_atual']=='400.00'
    assert demo.client.get('/api/v1/contas/3',headers={'X-Cliente-ID':'2'}).json()['dados']['saldo_atual']=='2600.00'
    demo.database.reset()
    original=demo.database.ledger
    def fail_credit(db,account,operation,*args,**kwargs):
        if operation=='PIX_RECEBIDO':raise sqlite3.OperationalError('test failure')
        return original(db,account,operation,*args,**kwargs)
    monkeypatch.setattr(demo.database,'ledger',fail_credit)
    r=demo.client.post('/api/v1/pix/transferencias',json=transfer_body());assert r.status_code==503
    assert demo.client.get('/api/v1/contas/1').json()['dados']['saldo_atual']=='1000.00'
    assert demo.client.get('/api/v1/contas/3',headers={'X-Cliente-ID':'2'}).json()['dados']['saldo_atual']=='2000.00'
    with demo.database.connect() as db:assert db.execute("SELECT COUNT(*) FROM transacoes WHERE tipo_operacao LIKE 'PIX_%'").fetchone()[0]==0

def test_ca85_01_lookup_readonly_and_unknown_key_masked(demo):
    before=demo.client.get('/api/v1/contas/1/extrato').json()['dados']
    r=demo.client.post('/api/v1/pix/consultas',json={'chave_pix':'mariana.demo@example.invalid'})
    assert r.status_code==200 and r.json()['dados']['destinatario']['nome_completo']=='Mariana Boa Pagadora'
    interaction=str(uuid4());unknown='entrada-nao-cadastrada@example.invalid'
    assert demo.client.post('/api/v1/pix/consultas',json={'chave_pix':unknown},headers={'X-Interacao-ID':interaction}).status_code==404
    trace=demo.client.get(f'/api/v1/observabilidade/interacoes/{interaction}/chamadas').text
    assert unknown not in trace and 'CHAVE_NAO_CADASTRADA' in trace
    assert demo.client.get('/api/v1/contas/1/extrato').json()['dados']==before

def test_ca85_02_pix_pair_rechecks_and_does_not_use_credit(demo):
    for changes,status in [({'confirmo_destinatario':False},422),({'confirmo_destinatario':1},422),({'id_conta_destino_confirmada':2},409),({'chave_pix_destino':'carlos.demo@example.invalid','id_conta_destino_confirmada':1},422),({'valor':'1000.01'},422)]:
        assert demo.client.post('/api/v1/pix/transferencias',json=transfer_body(**changes)).status_code==status
    r=demo.client.post('/api/v1/pix/transferencias',json=transfer_body());assert r.status_code==201
    p=r.json()['dados'];assert p['debito']['valor']==p['credito']['valor']=='25.00'
    assert p['debito']['codigo_e2e_pix']==p['credito']['codigo_e2e_pix']==p['codigo_e2e_pix']
    assert p['saldo_origem']=='975.00'
    assert demo.client.get('/api/v1/contas/3',headers={'X-Cliente-ID':'2'}).json()['dados']['saldo_atual']=='2025.00'

def test_ca93_pix_blocks_self_transfer_and_self_lookup(demo):
    # CA93-02: consulta de chave do próprio titular retorna 422 MESMO_TITULAR
    r=demo.client.post('/api/v1/pix/consultas',json={'chave_pix':'carlos.demo@example.invalid'})
    assert r.status_code==422 and r.json()['erro']['codigo']=='MESMO_TITULAR'
    r_m=demo.client.post('/api/v1/pix/consultas',json={'chave_pix':'mariana.demo@example.invalid'},headers={'X-Cliente-ID':'2'})
    assert r_m.status_code==422 and r_m.json()['erro']['codigo']=='MESMO_TITULAR'
    # CA93-03: transferência da mesma conta (1->1) e entre contas próprias (poupança 2->corrente 1)
    for source_account in (1,2):
        res=demo.client.post('/api/v1/pix/transferencias',json=transfer_body(id_conta_origem=source_account,chave_pix_destino='carlos.demo@example.invalid',id_conta_destino_confirmada=1))
        assert res.status_code==422 and res.json()['erro']['codigo']=='MESMO_TITULAR'
    assert demo.client.get('/api/v1/contas/1').json()['dados']['saldo_atual']=='1000.00'
    assert demo.client.get('/api/v1/contas/2').json()['dados']['saldo_atual']=='500.00'
    # CA93-04: transferência entre titulares distintos continua permitida (Mariana -> Carlos)
    ok=demo.client.post('/api/v1/pix/transferencias',json={'id_conta_origem':3,'chave_pix_destino':'carlos.demo@example.invalid','id_conta_destino_confirmada':1,'valor':'10.00','confirmo_destinatario':True},headers={'X-Cliente-ID':'2'})
    assert ok.status_code==201 and ok.json()['dados']['saldo_origem']=='1990.00'
    assert demo.client.get('/api/v1/contas/1').json()['dados']['saldo_atual']=='1010.00'

def test_ca94_all_three_users_can_pix_each_other(demo):
    # CA94-03: bloqueio MESMO_TITULAR também para Pedro
    r_self=demo.client.post('/api/v1/pix/consultas',json={'chave_pix':'pedro.demo@example.invalid'},headers={'X-Cliente-ID':'3'})
    assert r_self.status_code==422 and r_self.json()['erro']['codigo']=='MESMO_TITULAR'
    r_tx=demo.client.post('/api/v1/pix/transferencias',json={'id_conta_origem':4,'chave_pix_destino':'pedro.demo@example.invalid','id_conta_destino_confirmada':4,'valor':'10.00','confirmo_destinatario':True},headers={'X-Cliente-ID':'3'})
    assert r_tx.status_code==422 and r_tx.json()['erro']['codigo']=='MESMO_TITULAR'
    # CA94-02: todas as 6 combinações ordenadas (3 clientes x 2 destinatários)
    users=[(1,1,'carlos.demo@example.invalid','Carlos Devedor'),(2,3,'mariana.demo@example.invalid','Mariana Boa Pagadora'),(3,4,'pedro.demo@example.invalid','Pedro Poupador')]
    for src_client,src_acc,_,_ in users:
        for dst_client,dst_acc,dst_key,dst_name in users:
            if src_client==dst_client:continue
            interaction=str(uuid4())
            lookup=demo.client.post('/api/v1/pix/consultas',json={'chave_pix':dst_key},headers={'X-Cliente-ID':str(src_client),'X-Interacao-ID':interaction})
            assert lookup.status_code==200 and lookup.json()['dados']['id_conta_destino']==dst_acc and lookup.json()['dados']['destinatario']['nome_completo']==dst_name
            trace=demo.client.get(f'/api/v1/observabilidade/interacoes/{interaction}/chamadas',headers={'X-Cliente-ID':str(src_client)}).text
            assert dst_key in trace and 'CHAVE_NAO_CADASTRADA' not in trace
            tx=demo.client.post('/api/v1/pix/transferencias',json={'id_conta_origem':src_acc,'chave_pix_destino':dst_key,'id_conta_destino_confirmada':dst_acc,'valor':'5.00','confirmo_destinatario':True},headers={'X-Cliente-ID':str(src_client)})
            assert tx.status_code==201
    # Cada usuário enviou 2x5 e recebeu 2x5: saldos líquidos voltam ao valor inicial
    for client_id,acc_id,expected in [(1,1,'1000.00'),(2,3,'2000.00'),(3,4,'50000.00')]:
        assert demo.client.get(f'/api/v1/contas/{acc_id}',headers={'X-Cliente-ID':str(client_id)}).json()['dados']['saldo_atual']==expected

def test_ca86_01_products_readonly_and_isolated(demo):
    assert demo.client.get('/api/v1/clientes/3/cartoes',headers={'X-Cliente-ID':'1'}).status_code==403
    cards=demo.client.get('/api/v1/clientes/3/cartoes',headers={'X-Cliente-ID':'3'}).json()['dados']['itens']
    assert cards[0]['limite_disponivel']=='5000.00'
    assert demo.client.get('/api/v1/emprestimos/2/parcelas',headers={'X-Cliente-ID':'1'}).status_code==403
    assert len(demo.client.get('/api/v1/emprestimos/2/parcelas',headers={'X-Cliente-ID':'2'}).json()['dados']['itens'])==3
    assert demo.client.post('/api/v1/clientes/3/cartoes',json={}).status_code==405

def test_ca87_01_http_parentage_inspection_and_polling(demo):
    interaction=str(uuid4())
    r=demo.client.post('/api/v1/pix/transferencias',json=transfer_body(),headers={'X-Interacao-ID':interaction});assert r.status_code==201
    path=f'/api/v1/observabilidade/interacoes/{interaction}/chamadas'
    events=demo.client.get(path).json()['dados']
    assert len(events['itens'])==2 and events['finalizada']
    parent,child=events['itens'];assert child['parent_call_id']==parent['call_id']
    assert child['servico_origem']==parent['servico_destino']=='pix'
    assert child['endpoint']=='/api/v1/pix/consultas' and child['status_http']==200
    assert demo.client.get(path).json()['dados']==events
    demo.client.post('/api/v1/demo/reset',json={'confirmar':True})
    assert demo.client.get(path).status_code==404

def test_ca88_01_inline_assets_and_notebook_contract(demo):
    r=demo.client.get('/');assert r.status_code==200 and r.headers['cache-control']=='no-store'
    assert 'data:font/ttf;base64,' in r.text and 'data:image/png;base64,' in r.text
    assert '{{' not in r.text and 'data-offer=' not in r.text and 'id="offer-notice"' not in r.text
    assert '/depositos' not in r.text and '/saques' not in r.text and 'data-form="movement"' not in r.text
    notebook=json.loads(Path('colab/simulador_banestes.ipynb').read_text(encoding='utf-8'))
    assert all(not c.get('outputs') for c in notebook['cells'])
    text=''.join(''.join(c['source']) for c in notebook['cells'])
    assert 'serve_kernel_port_as_window(8000)' in text and 'Simulador Banestes' in text and 'BASICO_1' not in text
    health=demo.client.get('/api/v1/saude')
    assert health.status_code==200 and health.json()['dados']=={'status':'ok','versao':'1.0'}

def test_ca88_02_approved_scope_and_thirteen_criteria():
    document=Path('sdd/changes/CHG-30-nucleo-bancario-simples.md').read_text(encoding='utf-8')
    assert 'Aprovado explicitamente' in document
    for prefix in ['CA82-01','CA82-02','CA83-01','CA83-02','CA84-01','CA84-02','CA84-03','CA85-01','CA85-02','CA86-01','CA87-01','CA88-01','CA88-02']:assert prefix in document


def test_ca96_ca97_professional_data_and_fgts_rules(demo, tmp_path):
    # CA96-01: vínculos diferenciados (CLT_PRIVADO, CLT_PUBLICO, SERVIDOR_ESTATUTARIO) e salários
    expected = [
        (1, 'CLT_PRIVADO', '4000.00', True, '4500.00'),
        (2, 'CLT_PUBLICO', '6000.00', True, '18000.00'),
        (3, 'SERVIDOR_ESTATUTARIO', '8000.00', False, None),
    ]
    for cid, vinculo, salario, has_fgts, fgts_val in expected:
        hdr = {'X-Cliente-ID': str(cid)}
        prof = demo.client.get(f'/api/v1/clientes/{cid}/dados-profissionais', headers=hdr)
        assert prof.status_code == 200
        assert prof.json()['dados']['tipo_vinculo'] == vinculo
        assert prof.json()['dados']['salario_mensal'] == salario
        # Sem autorização prévia, /fgts retorna 403
        assert demo.client.get(f'/api/v1/clientes/{cid}/fgts', headers=hdr).status_code == 403
        assert demo.client.post(f'/api/v1/clientes/{cid}/autorizacoes-externas', json={'servico_externo': 'CAIXA_FGTS'}, headers=hdr).status_code == 201
        fgts = demo.client.get(f'/api/v1/clientes/{cid}/fgts', headers=hdr)
        assert fgts.status_code == 200
        assert fgts.json()['dados']['possui_fgts'] is has_fgts
        if has_fgts:
            assert fgts.json()['dados']['fgts']['saldo_disponivel'] == fgts_val
            assert fgts.json()['dados']['fgts']['saque_aniversario_ativo'] is True
        else:
            assert fgts.json()['dados']['fgts'] is None
        detail = demo.client.get(f'/api/v1/clientes/{cid}', headers=hdr).json()['dados']
        assert detail['dados_profissionais']['tipo_vinculo'] == vinculo
        assert 'saldo_fgts' not in detail and 'restituicao_ir' not in detail
    # Isolamento por titular
    assert demo.client.get('/api/v1/clientes/2/dados-profissionais', headers={'X-Cliente-ID': '1'}).status_code == 403
    assert demo.client.get('/api/v1/clientes/2/fgts', headers={'X-Cliente-ID': '1'}).status_code == 403
    # CA96-02: constraints SQLite (vínculo inválido, salário <= 0, duplicidade e saldo_disponivel > saldo_total)
    with demo.database.connect() as db:
        with pytest.raises(sqlite3.IntegrityError):
            db.execute("UPDATE dados_profissionais SET tipo_vinculo='INVALIDO' WHERE id_cliente=1")
        with pytest.raises(sqlite3.IntegrityError):
            db.execute("UPDATE dados_profissionais SET salario_mensal=0 WHERE id_cliente=1")
        with pytest.raises(sqlite3.IntegrityError):
            db.execute("UPDATE saldos_fgts SET saldo_disponivel=saldo_total+1 WHERE id_cliente=1")
    # CA98-02: compatibilidade com banco legado de 10 tabelas (cria as novas sem apagar dados)
    old_db = tmp_path / 'ten_tables.db'
    Database(old_db)
    with sqlite3.connect(old_db) as db:
        db.execute('DROP TABLE autorizacoes_servicos_externos')
        db.execute('DROP TABLE saldos_fgts')
        db.execute('DROP TABLE dados_profissionais')
        db.execute("UPDATE clientes SET nome_completo='Carlos Preservado' WHERE id_cliente=1")
    reopened = Database(old_db)
    with reopened.connect() as db:
        assert ALL_TABLES.issubset({r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")})
        assert db.execute('SELECT nome_completo FROM clientes WHERE id_cliente=1').fetchone()[0] == 'Carlos Preservado'


def test_ca99_ca100_external_caixa_fgts_and_origin_classifier(demo):
    from app.http import origin_info
    # Sem autorização prévia: 403 sem disparar Caixa
    inter_blocked = str(uuid4())
    blocked = demo.client.get('/api/v1/clientes/1/fgts', headers={'X-Cliente-ID': '1', 'X-Interacao-ID': inter_blocked})
    assert blocked.status_code == 403 and blocked.json()['erro']['codigo'] == 'AUTORIZACAO_EXTERNA_NECESSARIA'
    calls_blocked = demo.client.get(f'/api/v1/observabilidade/interacoes/{inter_blocked}/chamadas').json()['dados']['itens']
    assert [c['endpoint'] for c in calls_blocked] == ['/api/v1/clientes/1/fgts']
    # Após autorizar: encadeamento HTTP real interno -> externo Caixa (FGTS)
    assert demo.client.post('/api/v1/clientes/1/autorizacoes-externas', json={'servico_externo': 'CAIXA_FGTS'}, headers={'X-Cliente-ID': '1'}).status_code == 201
    interaction = str(uuid4())
    r = demo.client.get('/api/v1/clientes/1/fgts', headers={'X-Cliente-ID': '1', 'X-Interacao-ID': interaction})
    assert r.status_code == 200
    assert r.json()['dados']['possui_fgts'] is True and r.json()['dados']['fgts']['saldo_disponivel'] == '4500.00'
    assert r.json()['meta']['origem_api'] == 'INTERNA' and r.json()['meta']['entidade_externa'] is None
    calls = demo.client.get(f'/api/v1/observabilidade/interacoes/{interaction}/chamadas').json()['dados']['itens']
    assert [c['endpoint'] for c in calls] == ['/api/v1/clientes/1/fgts', '/external/caixa/v1/fgts/1']
    parent, child = calls
    assert child['parent_call_id'] == parent['call_id']
    assert child['origem_api'] == 'EXTERNA_CAIXA' and child['entidade_externa'] == 'Caixa'
    # CA99-02: Pedro sem FGTS (após autorizar) e isolamento de titular no endpoint externo
    assert demo.client.post('/api/v1/clientes/3/autorizacoes-externas', json={'servico_externo': 'CAIXA_FGTS'}, headers={'X-Cliente-ID': '3'}).status_code == 201
    r_pedro = demo.client.get('/api/v1/clientes/3/fgts', headers={'X-Cliente-ID': '3'})
    assert r_pedro.status_code == 200 and r_pedro.json()['dados'] == {'possui_fgts': False, 'fgts': None}
    assert demo.client.get('/external/caixa/v1/fgts/2', headers={'X-Cliente-ID': '1'}).status_code == 403
    # CA100-03: classificador reutilizavel para futuras APIs externas (Bacen Open Finance / SCR)
    assert origin_info('/api/v1/clientes/1') == ('INTERNA', None)
    assert origin_info('/external/caixa/v1/fgts/1') == ('EXTERNA_CAIXA', 'Caixa')
    assert origin_info('/external/receita/v1/irpf/1') == ('EXTERNA_RECEITA_FEDERAL', 'Receita Federal')
    assert origin_info('/external/open-finance/v1/clientes/1/obrigacoes') == ('EXTERNA_BACEN_OPEN_FINANCE', 'Open Finance · Bacen')
    assert origin_info('/external/scr/v1/clientes/1/carteira') == ('EXTERNA_BACEN_SCR', 'SCR · Bacen')


def test_ca107_ca108_ca110_consent_append_only_and_on_demand_eligibility(demo, tmp_path):
    # Catálogo leve retorna somente as 2 modalidades implementadas (CHG-62) em uma única chamada
    cat_inter = str(uuid4())
    cat = demo.client.get('/api/v1/modalidades-emprestimo', headers={'X-Cliente-ID': '1', 'X-Interacao-ID': cat_inter})
    assert cat.status_code == 200
    assert [m['codigo'] for m in cat.json()['dados']['itens']] == ['FINANCIAMENTO_VEICULOS_BENS', 'SAQUE_FGTS']
    assert len(demo.client.get(f'/api/v1/observabilidade/interacoes/{cat_inter}/chamadas').json()['dados']['itens']) == 1

    # CA110-01: elegibilidade de modalidade interna (ex.: Consignado/CLT) não chama Caixa nem Receita
    inter_clt = str(uuid4())
    r_clt = demo.client.get('/api/v1/clientes/3/modalidades-emprestimo/EMPRESTIMO_CLT/elegibilidade', headers={'X-Cliente-ID': '3', 'X-Interacao-ID': inter_clt})
    assert r_clt.status_code == 200 and r_clt.json()['dados']['elegivel'] is False
    clt_calls = demo.client.get(f'/api/v1/observabilidade/interacoes/{inter_clt}/chamadas', headers={'X-Cliente-ID': '3'}).json()['dados']['itens']
    assert [c['endpoint'] for c in clt_calls] == ['/api/v1/clientes/3/modalidades-emprestimo/EMPRESTIMO_CLT/elegibilidade', '/api/v1/clientes/3/dados-profissionais']

    r_consig_m = demo.client.get('/api/v1/clientes/2/modalidades-emprestimo/CONSIGNADO/elegibilidade', headers={'X-Cliente-ID': '2'})
    assert r_consig_m.status_code == 200 and r_consig_m.json()['dados']['elegivel'] is True and r_consig_m.json()['dados']['condicao_diferenciada'] is True

    # CA107-01: SAQUE_FGTS bloqueado sem autorização -> autorizar -> ok -> imutabilidade SQLite -> revogar -> bloqueado novamente
    inter_fgts_no = str(uuid4())
    no_auth = demo.client.get('/api/v1/clientes/1/modalidades-emprestimo/SAQUE_FGTS/elegibilidade', headers={'X-Cliente-ID': '1', 'X-Interacao-ID': inter_fgts_no})
    assert no_auth.status_code == 403 and no_auth.json()['erro']['codigo'] == 'AUTORIZACAO_EXTERNA_NECESSARIA'
    assert [c['endpoint'] for c in demo.client.get(f'/api/v1/observabilidade/interacoes/{inter_fgts_no}/chamadas').json()['dados']['itens']] == ['/api/v1/clientes/1/modalidades-emprestimo/SAQUE_FGTS/elegibilidade']

    granted = demo.client.post('/api/v1/clientes/1/autorizacoes-externas', json={'servico_externo': 'CAIXA_FGTS'}, headers={'X-Cliente-ID': '1'})
    assert granted.status_code == 201
    proof = granted.json()['dados']
    assert proof['acao'] == 'CONCEDIDA' and len(proof['hash_sha256']) == 64 and proof['retencao_ate'] > proof['ocorrido_em'] and proof['correlation_id'] == granted.json()['meta']['correlation_id']

    # Triggers append-only impedem UPDATE e DELETE na prova
    with demo.database.connect() as db:
        with pytest.raises(sqlite3.IntegrityError):
            db.execute("UPDATE autorizacoes_servicos_externos SET acao='REVOGADA' WHERE id_autorizacao=?", (proof['id_autorizacao'],))
        with pytest.raises(sqlite3.IntegrityError):
            db.execute("DELETE FROM autorizacoes_servicos_externos WHERE id_autorizacao=?", (proof['id_autorizacao'],))

    inter_fgts_ok = str(uuid4())
    fgts_ok = demo.client.get('/api/v1/clientes/1/modalidades-emprestimo/SAQUE_FGTS/elegibilidade', headers={'X-Cliente-ID': '1', 'X-Interacao-ID': inter_fgts_ok})
    assert fgts_ok.status_code == 200 and fgts_ok.json()['dados']['elegivel'] is True
    assert fgts_ok.json()['dados']['dados_externos']['fgts']['fgts']['saldo_disponivel'] == '4500.00'
    fgts_calls = demo.client.get(f'/api/v1/observabilidade/interacoes/{inter_fgts_ok}/chamadas').json()['dados']['itens']
    assert [c['endpoint'] for c in fgts_calls] == ['/api/v1/clientes/1/modalidades-emprestimo/SAQUE_FGTS/elegibilidade', '/api/v1/clientes/1/fgts', '/external/caixa/v1/fgts/1']

    # Revogação grava nova linha append-only (não altera a anterior) e volta a exigir autorização
    revoked = demo.client.post('/api/v1/clientes/1/autorizacoes-externas/CAIXA_FGTS/revogar', headers={'X-Cliente-ID': '1'})
    assert revoked.status_code == 200 and revoked.json()['dados']['acao'] == 'REVOGADA'
    listed = demo.client.get('/api/v1/clientes/1/autorizacoes-externas', headers={'X-Cliente-ID': '1'}).json()['dados']
    assert listed['ativas'] == [] and len(listed['historico']) == 2
    assert demo.client.get('/api/v1/clientes/1/modalidades-emprestimo/SAQUE_FGTS/elegibilidade', headers={'X-Cliente-ID': '1'}).status_code == 403

    # CA108-01: ANTECIPACAO_CREDITO + Receita Federal com autorização e revogação
    assert demo.client.get('/api/v1/clientes/2/modalidades-emprestimo/ANTECIPACAO_CREDITO/elegibilidade', headers={'X-Cliente-ID': '2'}).status_code == 403
    assert demo.client.post('/api/v1/clientes/2/autorizacoes-externas', json={'servico_externo': 'RECEITA_IRPF'}, headers={'X-Cliente-ID': '2'}).status_code == 201
    inter_ir = str(uuid4())
    ant_m = demo.client.get('/api/v1/clientes/2/modalidades-emprestimo/ANTECIPACAO_CREDITO/elegibilidade', headers={'X-Cliente-ID': '2', 'X-Interacao-ID': inter_ir})
    assert ant_m.status_code == 200 and ant_m.json()['dados']['elegivel'] is True
    assert ant_m.json()['dados']['detalhes']['decimo_terceiro']['elegivel'] is True
    assert ant_m.json()['dados']['detalhes']['restituicao_ir']['elegivel'] is True
    assert ant_m.json()['dados']['dados_externos']['restituicao_ir']['restituicao']['valor_restituicao'] == '2500.00'
    ir_calls = demo.client.get(f'/api/v1/observabilidade/interacoes/{inter_ir}/chamadas', headers={'X-Cliente-ID': '2'}).json()['dados']['itens']
    assert [c['endpoint'] for c in ir_calls] == [
        '/api/v1/clientes/2/modalidades-emprestimo/ANTECIPACAO_CREDITO/elegibilidade',
        '/api/v1/clientes/2/dados-profissionais',
        '/api/v1/clientes/2/restituicao-ir',
        '/external/receita/v1/irpf/2',
    ]
    assert ir_calls[3]['origem_api'] == 'EXTERNA_RECEITA_FEDERAL' and ir_calls[3]['entidade_externa'] == 'Receita Federal'
    assert demo.client.post('/api/v1/clientes/2/autorizacoes-externas/RECEITA_IRPF/revogar', headers={'X-Cliente-ID': '2'}).status_code == 200
    assert demo.client.get('/api/v1/clientes/2/modalidades-emprestimo/ANTECIPACAO_CREDITO/elegibilidade', headers={'X-Cliente-ID': '2'}).status_code == 403

    # Migração aditiva segura de banco anterior sem banco_recebimento_salario, sem restituicoes_ir e sem autorizacoes
    legacy_path = tmp_path / 'pre_chg41.db'
    Database(legacy_path)
    with sqlite3.connect(legacy_path) as db:
        db.execute('DROP TABLE autorizacoes_servicos_externos')
        db.execute('DROP TABLE restituicoes_ir')
        db.execute('ALTER TABLE dados_profissionais DROP COLUMN banco_recebimento_salario')
        db.execute("UPDATE clientes SET nome_completo='Carlos Migrado' WHERE id_cliente=1")
    reopened = Database(legacy_path)
    with reopened.connect() as db:
        tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        assert {'restituicoes_ir', 'autorizacoes_servicos_externos', 'consentimentos_ofertas'}.issubset(tables)
        assert 'banco_recebimento_salario' in {r[1] for r in db.execute('PRAGMA table_info(dados_profissionais)')}
        assert db.execute('SELECT nome_completo FROM clientes WHERE id_cliente=1').fetchone()[0] == 'Carlos Migrado'


def test_ca111_ca114_offer_consents_append_only_and_conditional_pix_credit(demo):
    all_codes = [
        'CONSIGNADO', 'EMPRESTIMO_CLT', 'CREDITO_PESSOAL', 'ANTECIPACAO_CREDITO',
        'CREDITO_IMOBILIARIO', 'FINANCIAMENTO_VEICULOS_BENS', 'SAQUE_FGTS', 'CREDITO_NO_PIX',
    ]
    # Estado inicial: pendente, todas não autorizadas, login sinaliza pendente=True
    enter_r = demo.client.post('/api/v1/sessao/entrar', json={'id_cliente': 1})
    assert enter_r.status_code == 200
    assert enter_r.json()['dados']['preferencias_ofertas_pendentes'] is True
    assert enter_r.json()['dados']['credito_no_pix_autorizado'] is False

    # Isolamento por X-Cliente-ID
    assert demo.client.get('/api/v1/clientes/2/preferencias-ofertas', headers={'X-Cliente-ID': '1'}).status_code == 403

    prefs0 = demo.client.get('/api/v1/clientes/1/preferencias-ofertas', headers={'X-Cliente-ID': '1'})
    assert prefs0.status_code == 200
    d0 = prefs0.json()['dados']
    assert d0['data_referencia'] == '2027-07-01'
    assert d0['vigencia_resolucoes'] == {'bcb_602': '2027-03-31', 'bcb_603': '2027-07-01', 'em_vigor': True}
    assert d0['pendente_configuracao_inicial'] is True and d0['credito_no_pix_autorizado'] is False
    assert len(d0['itens']) == 8 and all(not i['autorizada'] and i['status_atual'] == 'NAO_CONFIGURADA' for i in d0['itens'])

    # Sem autorização Res. 603: consulta Pix não expõe cartão e transferência no cartão é bloqueada com 403
    lk0 = demo.client.post('/api/v1/pix/consultas', json={'chave_pix': 'mariana.demo@example.invalid'})
    assert lk0.status_code == 200
    assert lk0.json()['dados']['credito_no_pix_autorizado'] is False
    assert lk0.json()['dados']['cartao_credito_disponivel'] is None

    blocked_pix = demo.client.post('/api/v1/pix/transferencias', json=transfer_body(valor='50.00', forma_pagamento='CARTAO_CREDITO'))
    assert blocked_pix.status_code == 403 and blocked_pix.json()['erro']['codigo'] == 'CREDITO_NO_PIX_NAO_AUTORIZADO'

    # Salvar escolhas individuais: 2 autorizadas (CONSIGNADO e CREDITO_NO_PIX) e 6 recusadas
    escolhas = [{'tipo_oferta': c, 'autorizada': c in ('CONSIGNADO', 'CREDITO_NO_PIX')} for c in all_codes]
    saved = demo.client.post('/api/v1/clientes/1/preferencias-ofertas', json={'escolhas': escolhas}, headers={'X-Cliente-ID': '1'})
    assert saved.status_code == 200
    sd = saved.json()['dados']
    assert sd['pendente_configuracao_inicial'] is False and sd['credito_no_pix_autorizado'] is True
    assert len(sd['eventos_registrados']) == 8
    assert sum(1 for e in sd['eventos_registrados'] if e['acao'] == 'AUTORIZADA') == 2
    assert sum(1 for e in sd['eventos_registrados'] if e['acao'] == 'RECUSADA') == 6
    pix_ev = next(e for e in sd['eventos_registrados'] if e['tipo_oferta'] == 'CREDITO_NO_PIX')
    assert pix_ev['norma_referencia'] == 'BCB_603' and pix_ev['carencia_ate'] is not None and pix_ev['carencia_ate'] > pix_ev['ocorrido_em']
    assert len(pix_ev['hash_sha256']) == 64 and pix_ev['retencao_ate'] > pix_ev['ocorrido_em']

    # Imutabilidade append-only via triggers SQLite
    with demo.database.connect() as db:
        with pytest.raises(sqlite3.IntegrityError):
            db.execute("UPDATE consentimentos_ofertas SET acao='REVOGADA' WHERE id_consentimento=?", (pix_ev['id_consentimento'],))
        with pytest.raises(sqlite3.IntegrityError):
            db.execute("DELETE FROM consentimentos_ofertas WHERE id_consentimento=?", (pix_ev['id_consentimento'],))

    # Relógio simulado começa em 01/07/2027 (CA145-01)
    clk0 = demo.client.get('/api/v1/demo/relogio')
    assert clk0.status_code == 200 and clk0.json()['dados']['data_referencia'] == '2027-07-01' and clk0.json()['dados']['offset_horas'] == 0

    # Em 01/07/2027, consulta Pix indica carência de 24h ativa e transferência no cartão é bloqueada com 403 CARENCIA_24H_ATIVA (CA146-01)
    lk1 = demo.client.post('/api/v1/pix/consultas', json={'chave_pix': 'mariana.demo@example.invalid'})
    assert lk1.status_code == 200
    assert lk1.json()['dados']['credito_no_pix_autorizado'] is True
    assert lk1.json()['dados']['credito_no_pix_em_carencia'] is True
    assert lk1.json()['dados']['credito_no_pix_liberado'] is False
    assert lk1.json()['dados']['carencia_ate'] == '2027-07-02T09:41:00Z'
    assert lk1.json()['dados']['cartao_credito_disponivel']['ultimos_digitos'] == '1001'

    grace_blocked = demo.client.post('/api/v1/pix/transferencias', json=transfer_body(valor='50.00', forma_pagamento='CARTAO_CREDITO'))
    assert grace_blocked.status_code == 403 and grace_blocked.json()['erro']['codigo'] == 'CARENCIA_24H_ATIVA'
    assert demo.client.get('/api/v1/contas/3', headers={'X-Cliente-ID': '2'}).json()['dados']['saldo_atual'] == '2000.00'

    # Avançar +24h -> 02/07/2027 libera o cartão no Pix e debita limite sem mexer no saldo da conta
    clk1 = demo.client.post('/api/v1/demo/relogio/avancar', json={'horas': 24})
    assert clk1.status_code == 200 and clk1.json()['dados']['data_referencia'] == '2027-07-02' and clk1.json()['dados']['offset_horas'] == 24
    lk2 = demo.client.post('/api/v1/pix/consultas', json={'chave_pix': 'mariana.demo@example.invalid'})
    assert lk2.status_code == 200 and lk2.json()['dados']['credito_no_pix_em_carencia'] is False and lk2.json()['dados']['credito_no_pix_liberado'] is True

    ok_pix = demo.client.post('/api/v1/pix/transferencias', json=transfer_body(valor='50.00', forma_pagamento='CARTAO_CREDITO'))
    assert ok_pix.status_code == 201
    pd = ok_pix.json()['dados']
    assert pd['forma_pagamento'] == 'CARTAO_CREDITO' and pd['debito'] is None
    assert pd['saldo_origem'] == '1000.00' and pd['cartao']['limite_disponivel'] == '2950.00'
    assert demo.client.get('/api/v1/contas/3', headers={'X-Cliente-ID': '2'}).json()['dados']['saldo_atual'] == '2050.00'

    # Limite insuficiente no cartão é recusado com 422
    over = demo.client.post('/api/v1/pix/transferencias', json=transfer_body(valor='2950.01', forma_pagamento='CARTAO_CREDITO'))
    assert over.status_code == 422 and over.json()['erro']['codigo'] == 'LIMITE_CARTAO_INSUFICIENTE'

    # Revogar apenas CREDITO_NO_PIX grava 1 novo evento REVOGADA e volta a bloquear 403
    rev = demo.client.post('/api/v1/clientes/1/preferencias-ofertas', json={'escolhas': [{'tipo_oferta': 'CREDITO_NO_PIX', 'autorizada': False}]}, headers={'X-Cliente-ID': '1'})
    assert rev.status_code == 200
    rd = rev.json()['dados']
    assert len(rd['eventos_registrados']) == 1 and rd['eventos_registrados'][0]['acao'] == 'REVOGADA'
    assert rd['credito_no_pix_autorizado'] is False and len(rd['historico']) == 9
    assert demo.client.post('/api/v1/pix/transferencias', json=transfer_body(valor='10.00', forma_pagamento='CARTAO_CREDITO')).status_code == 403

    # Reset restaura o relógio simulado para 2027-07-01
    rst = demo.client.post('/api/v1/demo/reset', json={'confirmar': True})
    assert rst.status_code == 200 and rst.json()['dados']['relogio']['data_referencia'] == '2027-07-01'
    assert demo.client.get('/api/v1/demo/relogio').json()['dados']['offset_horas'] == 0

    # Mariana também possui cartão ativo no seed (final 2002, R$ 4.000,00)
    m_cards = demo.client.get('/api/v1/clientes/2/cartoes', headers={'X-Cliente-ID': '2'}).json()['dados']['itens']
    assert len(m_cards) == 1 and m_cards[0]['ultimos_digitos'] == '2002' and m_cards[0]['limite_disponivel'] == '4000.00'


def test_ca122_ca125_painel_dividas_medallion_dedup_filters_evolution_and_audit(demo):
    # Isolamento de titular nas novas rotas
    assert demo.client.get('/api/v1/capacidades/painel-dividas/2', headers={'X-Cliente-ID': '1'}).status_code == 403
    assert demo.client.get('/external/open-finance/v1/obrigacoes/2', headers={'X-Cliente-ID': '1'}).status_code == 403
    assert demo.client.get('/external/scr/v1/carteira/2', headers={'X-Cliente-ID': '1'}).status_code == 403

    # Catálogo de autorizações externas agora inclui OPEN_FINANCE e SCR
    auth_cat = demo.client.get('/api/v1/clientes/1/autorizacoes-externas', headers={'X-Cliente-ID': '1'}).json()['dados']['catalogo']
    assert {c['servico_externo'] for c in auth_cat} == {'CAIXA_FGTS', 'RECEITA_IRPF', 'OPEN_FINANCE', 'SCR'}

    # CA122-01: sem consentimento Open Finance/SCR -> somente 1 chamada interna (CORE_BANESTES)
    inter_int = str(uuid4())
    r0 = demo.client.get('/api/v1/capacidades/painel-dividas/1?consumidor=APP_PF_BANESTES', headers={'X-Cliente-ID': '1', 'X-Interacao-ID': inter_int})
    assert r0.status_code == 200
    d0 = r0.json()['dados']
    assert d0['fontes']['open_finance_autorizado'] is False and d0['fontes']['scr_autorizado'] is False
    assert d0['fontes']['consultadas'] == ['CORE_BANESTES']
    calls0 = demo.client.get(f'/api/v1/observabilidade/interacoes/{inter_int}/chamadas').json()['dados']['itens']
    assert [c['endpoint'] for c in calls0] == ['/api/v1/capacidades/painel-dividas/1']

    # Conceder OPEN_FINANCE e SCR -> encadeamento causal de 3 blocos com tags externas distintas
    assert demo.client.post('/api/v1/clientes/1/autorizacoes-externas', json={'servico_externo': 'OPEN_FINANCE'}, headers={'X-Cliente-ID': '1'}).status_code == 201
    assert demo.client.post('/api/v1/clientes/1/autorizacoes-externas', json={'servico_externo': 'SCR'}, headers={'X-Cliente-ID': '1'}).status_code == 201

    inter_ext = str(uuid4())
    r1 = demo.client.get('/api/v1/capacidades/painel-dividas/1?consumidor=MOTOR_CREDITO', headers={'X-Cliente-ID': '1', 'X-Interacao-ID': inter_ext})
    assert r1.status_code == 200
    d1 = r1.json()['dados']
    calls1 = demo.client.get(f'/api/v1/observabilidade/interacoes/{inter_ext}/chamadas').json()['dados']['itens']
    assert [c['endpoint'] for c in calls1] == [
        '/api/v1/capacidades/painel-dividas/1',
        '/external/open-finance/v1/obrigacoes/1',
        '/external/scr/v1/carteira/1',
    ]
    assert calls1[1]['origem_api'] == 'EXTERNA_BACEN_OPEN_FINANCE' and calls1[1]['entidade_externa'] == 'Open Finance · Bacen'
    assert calls1[2]['origem_api'] == 'EXTERNA_BACEN_SCR' and calls1[2]['entidade_externa'] == 'SCR · Bacen'

    # CA123-01: Bronze -> Silver (1 duplicata removida) -> Gold (50.00%, alerta 40%, ALTA)
    assert d1['arquitetura_dados']['bronze_registros_ingeridos'] == 6
    assert d1['arquitetura_dados']['silver_contratos_unicos'] == 5
    assert d1['arquitetura_dados']['duplicatas_removidas'] == 1
    g1 = d1['resumo_gold']
    assert g1['salario_mensal'] == '4000.00'
    assert g1['parcela_mensal_consolidada'] == '2000.00'
    assert g1['comprometimento_renda_pct'] == '50.00'
    assert g1['capacidade_mensal_residual'] == '2000.00'
    assert g1['divida_total_consolidada'] == '16400.00'
    assert g1['total_vincendo'] == '14400.00' and g1['total_vencido'] == '2000.00'
    assert g1['alerta_40_pct'] is True and g1['possui_atraso'] is True and g1['maior_atraso_dias'] == 45
    assert g1['flag_vulnerabilidade'] == 'ALTA'
    assert any(a['codigo'] == 'COMPROMETIMENTO_40_PCT' for a in d1['alertas_risco'])
    assert {'CHEQUE_ESPECIAL', 'CARTAO_POS_PAGO', 'OPERACAO_CREDITO'}.issubset({o['tipo_obrigacao'] for o in d1['obrigacoes']})
    dedup_contract = next(o for o in d1['obrigacoes'] if o['chave_contrato_canonica'] == 'SICOOB-FIN-001')
    assert dedup_contract['duplicata_removida'] is True and dedup_contract['saldo_devedor_nominal'] == '12000.00'

    # Filtros por instituição e modalidade
    rf_inst = demo.client.get('/api/v1/capacidades/painel-dividas/1?instituicao=SICOOB', headers={'X-Cliente-ID': '1'}).json()['dados']
    assert len(rf_inst['obrigacoes']) == 3 and all(o['instituicao'] == 'SICOOB' for o in rf_inst['obrigacoes'])
    rf_mod = demo.client.get('/api/v1/capacidades/painel-dividas/1?modalidade=CHEQUE_ESPECIAL', headers={'X-Cliente-ID': '1'}).json()['dados']
    assert len(rf_mod['obrigacoes']) == 1 and rf_mod['obrigacoes'][0]['tipo_obrigacao'] == 'CHEQUE_ESPECIAL'

    # CA124-01 e CA125-01: Evolução sob demanda (1 bloco quando Gold já existe) + imutabilidade de evidencias_painel_dividas
    inter_ev = str(uuid4())
    ev = demo.client.get('/api/v1/capacidades/painel-dividas/1/evolucao?consumidor=APP_PF_BANESTES', headers={'X-Cliente-ID': '1', 'X-Interacao-ID': inter_ev})
    assert ev.status_code == 200
    evd = ev.json()['dados']
    assert evd['limite_alerta_pct'] == '40.00' and len(evd['meses']) == 6 and evd['meses'][-1]['comprometimento_pct'] == '50.00'
    assert len(evd['auditoria']['hash_sha256']) == 64 and evd['auditoria']['retencao_ate'] > evd['auditoria']['ocorrido_em']
    ev_calls = demo.client.get(f'/api/v1/observabilidade/interacoes/{inter_ev}/chamadas').json()['dados']['itens']
    assert [c['endpoint'] for c in ev_calls] == ['/api/v1/capacidades/painel-dividas/1/evolucao']

    with demo.database.connect() as db:
        assert db.execute('SELECT COUNT(*) FROM datalake_bronze_raw WHERE id_cliente=1').fetchone()[0] >= 4
        assert db.execute('SELECT COUNT(*) FROM datalake_silver_dividas WHERE id_cliente=1').fetchone()[0] >= 5
        assert db.execute('SELECT COUNT(*) FROM semantic_painel_dividas WHERE id_cliente=1').fetchone()[0] >= 2
        ev_id = db.execute('SELECT id_evidencia FROM evidencias_painel_dividas WHERE id_cliente=1 LIMIT 1').fetchone()[0]
        with pytest.raises(sqlite3.IntegrityError):
            db.execute("UPDATE evidencias_painel_dividas SET acao='ALTERADA' WHERE id_evidencia=?", (ev_id,))
        with pytest.raises(sqlite3.IntegrityError):
            db.execute("DELETE FROM evidencias_painel_dividas WHERE id_evidencia=?", (ev_id,))

    # CA123-02: Mariana (10.00%, BAIXA) e Pedro (4.00%, BAIXA) com deduplicação
    for cid, expected_pct in [(2, '10.00'), (3, '4.00')]:
        for svc in ('OPEN_FINANCE', 'SCR'):
            assert demo.client.post(f'/api/v1/clientes/{cid}/autorizacoes-externas', json={'servico_externo': svc}, headers={'X-Cliente-ID': str(cid)}).status_code == 201
        res = demo.client.get(f'/api/v1/capacidades/painel-dividas/{cid}', headers={'X-Cliente-ID': str(cid)}).json()['dados']
        assert res['resumo_gold']['comprometimento_renda_pct'] == expected_pct
        assert res['resumo_gold']['alerta_40_pct'] is False and res['resumo_gold']['flag_vulnerabilidade'] == 'BAIXA'
        assert res['arquitetura_dados']['duplicatas_removidas'] == 1


def test_ca132_ca133_painel_simulator_costs_alerts_and_audit(demo):
    # Autorizar Open Finance + SCR para os 3 clientes e consolidar Painel
    for cid in (1, 2, 3):
        for svc in ('OPEN_FINANCE', 'SCR'):
            assert demo.client.post(f'/api/v1/clientes/{cid}/autorizacoes-externas', json={'servico_externo': svc}, headers={'X-Cliente-ID': str(cid)}).status_code == 201
        assert demo.client.get(f'/api/v1/capacidades/painel-dividas/{cid}', headers={'X-Cliente-ID': str(cid)}).status_code == 200

    # Isolamento de titular
    assert demo.client.post('/api/v1/capacidades/painel-dividas/2/simular', json={'codigo_modalidade': 'CONSIGNADO', 'valor_solicitado': '1000.00', 'quantidade_parcelas': 12}, headers={'X-Cliente-ID': '1'}).status_code == 403

    # CA132-01 (Mariana saudável 10%): Consignado 6.000 em 12x -> APROVAVEL, taxa diferenciada CLT_PUBLICO (0.0135), 1 bloco no trace
    inter_m_ok = str(uuid4())
    r_m_ok = demo.client.post(
        '/api/v1/capacidades/painel-dividas/2/simular',
        json={'codigo_modalidade': 'CONSIGNADO', 'valor_solicitado': '6000.00', 'quantidade_parcelas': 12},
        headers={'X-Cliente-ID': '2', 'X-Interacao-ID': inter_m_ok},
    )
    assert r_m_ok.status_code == 200
    dm_ok = r_m_ok.json()['dados']
    assert dm_ok['simulacao']['condicao_diferenciada'] is True and dm_ok['simulacao']['taxa_juros_mensal'] == '0.0135'
    assert dm_ok['simulacao']['comprometimento_atual_pct'] == '10.00'
    assert Decimal(dm_ok['simulacao']['comprometimento_projetado_pct']) < Decimal('25.00')
    assert dm_ok['simulacao']['alerta_40_pct_projetado'] is False and dm_ok['simulacao']['recomendacao'] == 'APROVAVEL'
    assert len(dm_ok['evolucao_futura']) == 6 and dm_ok['ciencia_formal_obrigatoria'] is True
    assert len(dm_ok['auditoria']['hash_sha256']) == 64
    assert [c['endpoint'] for c in demo.client.get(f'/api/v1/observabilidade/interacoes/{inter_m_ok}/chamadas', headers={'X-Cliente-ID': '2'}).json()['dados']['itens']] == ['/api/v1/capacidades/painel-dividas/2/simular']

    # CA132-01 (Mariana): Crédito Pessoal 25.000 em 12x -> ultrapassa 40% e dispara COMPROMETIMENTO_40_PCT + BLOQUEADO_RISCO
    r_m_40 = demo.client.post(
        '/api/v1/capacidades/painel-dividas/2/simular',
        json={'codigo_modalidade': 'CREDITO_PESSOAL', 'valor_solicitado': '25000.00', 'quantidade_parcelas': 12},
        headers={'X-Cliente-ID': '2'},
    )
    assert r_m_40.status_code == 200
    dm_40 = r_m_40.json()['dados']
    assert Decimal(dm_40['simulacao']['comprometimento_projetado_pct']) >= Decimal('40.00')
    assert dm_40['simulacao']['alerta_40_pct_projetado'] is True and dm_40['simulacao']['recomendacao'] == 'BLOQUEADO_RISCO'
    assert any(a['codigo'] == 'COMPROMETIMENTO_40_PCT' for a in dm_40['alertas_risco'])

    # CA133-01 (Pedro poupador R$ 50k): Crédito Pessoal moderado -> dispara SUITABILITY (Art. 7º, I)
    r_p = demo.client.post(
        '/api/v1/capacidades/painel-dividas/3/simular',
        json={'codigo_modalidade': 'CREDITO_PESSOAL', 'valor_solicitado': '2000.00', 'quantidade_parcelas': 12},
        headers={'X-Cliente-ID': '3'},
    )
    assert r_p.status_code == 200
    dp = r_p.json()['dados']
    assert dp['simulacao']['recomendacao'] == 'ALERTA_SUITABILITY'
    assert any(a['codigo'] == 'SUITABILITY' for a in dp['alertas_risco'])

    # CA133-01 (Carlos 50% + atraso 45d): qualquer simulação de Crédito Pessoal -> BLOQUEADO_RISCO com alertas 40% e endividamento
    r_c = demo.client.post(
        '/api/v1/capacidades/painel-dividas/1/simular',
        json={'codigo_modalidade': 'CREDITO_PESSOAL', 'valor_solicitado': '1000.00', 'quantidade_parcelas': 12},
        headers={'X-Cliente-ID': '1'},
    )
    assert r_c.status_code == 200
    dc = r_c.json()['dados']
    assert dc['simulacao']['recomendacao'] == 'BLOQUEADO_RISCO'
    codes_c = {a['codigo'] for a in dc['alertas_risco']}
    assert {'COMPROMETIMENTO_40_PCT', 'ENDIVIDAMENTO_DESPROPORCIONAL'}.issubset(codes_c)

    # Verifica registros SIMULACAO_CREDITO em evidencias_painel_dividas
    with demo.database.connect() as db:
        assert db.execute("SELECT COUNT(*) FROM evidencias_painel_dividas WHERE acao='SIMULACAO_CREDITO'").fetchone()[0] == 4


def test_ca136_ca137_saque_fgts_simulate_block_and_contract(demo):
    # Sem consentimento CAIXA_FGTS -> 403 sem chamar Caixa
    no_auth = demo.client.post('/api/v1/clientes/1/saque-fgts/simular', json={'valor_solicitado': '1000.00', 'quantidade_parcelas': 2})
    assert no_auth.status_code == 403 and no_auth.json()['erro']['codigo'] == 'AUTORIZACAO_EXTERNA_NECESSARIA'

    # Autorizar CAIXA_FGTS para Carlos e Pedro
    assert demo.client.post('/api/v1/clientes/1/autorizacoes-externas', json={'servico_externo': 'CAIXA_FGTS'}, headers={'X-Cliente-ID': '1'}).status_code == 201
    assert demo.client.post('/api/v1/clientes/3/autorizacoes-externas', json={'servico_externo': 'CAIXA_FGTS'}, headers={'X-Cliente-ID': '3'}).status_code == 201

    # Pedro (sem FGTS) -> 422 FGTS_INELEGIVEL
    pedro_sim = demo.client.post('/api/v1/clientes/3/saque-fgts/simular', json={'valor_solicitado': '500.00', 'quantidade_parcelas': 1}, headers={'X-Cliente-ID': '3'})
    assert pedro_sim.status_code == 422 and pedro_sim.json()['erro']['codigo'] == 'FGTS_INELEGIVEL'

    # CA136-01: Carlos simula 1.000 em 2 anos -> encadeamento real Caixa + Painel de Dívidas
    inter_sim = str(uuid4())
    sim = demo.client.post('/api/v1/clientes/1/saque-fgts/simular', json={'valor_solicitado': '1000.00', 'quantidade_parcelas': 2}, headers={'X-Cliente-ID': '1', 'X-Interacao-ID': inter_sim})
    assert sim.status_code == 200
    sd = sim.json()['dados']
    assert sd['pode_contratar'] is True and len(sd['simulacao_fgts']['cronograma_anual']) == 2
    assert Decimal(sd['simulacao_fgts']['valor_total_bloqueio_fgts']) > Decimal('1000.00')
    assert Decimal(sd['simulacao_fgts']['valor_total_bloqueio_fgts']) <= Decimal('4500.00')
    sim_calls = demo.client.get(f'/api/v1/observabilidade/interacoes/{inter_sim}/chamadas').json()['dados']['itens']
    assert [c['endpoint'] for c in sim_calls] == [
        '/api/v1/clientes/1/saque-fgts/simular',
        '/api/v1/clientes/1/fgts',
        '/external/caixa/v1/fgts/1',
        '/api/v1/capacidades/painel-dividas/1/simular',
    ]
    assert sim_calls[2]['origem_api'] == 'EXTERNA_CAIXA' and sim_calls[2]['entidade_externa'] == 'Caixa'

    # Saldo insuficiente (4.500 em 3 anos com juros excede 4.500 disponível) -> 422 SALDO_FGTS_INSUFICIENTE
    over = demo.client.post('/api/v1/clientes/1/saque-fgts/simular', json={'valor_solicitado': '4500.00', 'quantidade_parcelas': 3})
    assert over.status_code == 422 and over.json()['erro']['codigo'] == 'SALDO_FGTS_INSUFICIENTE'

    # CA137-01: Contratar sem ciência formal -> 422
    no_ack = demo.client.post('/api/v1/clientes/1/saque-fgts/contratar', json={'id_conta_destino': 1, 'valor_solicitado': '1000.00', 'quantidade_parcelas': 2, 'ciente_condicoes': False})
    assert no_ack.status_code == 422

    # Contratar com ciência formal -> bloqueia na Caixa, cria contrato SAQUE_FGTS + 2 parcelas e credita conta 1 (1000 -> 2000)
    inter_ct = str(uuid4())
    ct = demo.client.post('/api/v1/clientes/1/saque-fgts/contratar', json={'id_conta_destino': 1, 'valor_solicitado': '1000.00', 'quantidade_parcelas': 2, 'ciente_condicoes': True}, headers={'X-Cliente-ID': '1', 'X-Interacao-ID': inter_ct})
    assert ct.status_code == 201
    cd = ct.json()['dados']
    assert cd['emprestimo']['codigo_modalidade'] == 'SAQUE_FGTS' and cd['emprestimo']['status_emprestimo'] == 'APROVADO'
    assert len(cd['parcelas']) == 2 and cd['saldo_conta_atual'] == '2000.00'
    assert Decimal(cd['bloqueio_caixa']['saldo_disponivel_restante']) == Decimal('4500.00') - Decimal(cd['bloqueio_caixa']['valor_bloqueado'])
    ct_calls = demo.client.get(f'/api/v1/observabilidade/interacoes/{inter_ct}/chamadas').json()['dados']['itens']
    assert '/external/caixa/v1/fgts/1/bloquear' in [c['endpoint'] for c in ct_calls]
    block_call = next(c for c in ct_calls if c['endpoint'] == '/external/caixa/v1/fgts/1/bloquear')
    assert block_call['origem_api'] == 'EXTERNA_CAIXA' and block_call['entidade_externa'] == 'Caixa'

    # Confirma saldo da conta, extrato e saldo FGTS reduzido na Caixa
    assert demo.client.get('/api/v1/contas/1').json()['dados']['saldo_atual'] == '2000.00'
    ext = demo.client.get('/api/v1/contas/1/extrato').json()['dados']['itens']
    assert ext[0]['tipo_operacao'] == 'EMPRESTIMO_CREDITO' and ext[0]['valor'] == '1000.00'
    fgts_after = demo.client.get('/api/v1/clientes/1/fgts').json()['dados']['fgts']
    assert fgts_after['saldo_disponivel'] == cd['bloqueio_caixa']['saldo_disponivel_restante']
    loans = demo.client.get('/api/v1/clientes/1/emprestimos').json()['dados']['itens']
    assert any(l['codigo_modalidade'] == 'SAQUE_FGTS' and l['id_emprestimo'] == cd['emprestimo']['id_emprestimo'] for l in loans)


def test_ca151_ca152_offer_orchestrator_suitability_renegotiation_and_audit(demo):
    # 1. Autorizar CREDITO_PESSOAL para Carlos (vulnerável ALTA + atraso) e tentar oferta com dinheiro novo -> 403 SUPRIMIR
    assert demo.client.post('/api/v1/clientes/1/preferencias-ofertas', json={'escolhas': [{'tipo_oferta': 'CREDITO_PESSOAL', 'autorizada': True}]}, headers={'X-Cliente-ID': '1'}).status_code == 200
    inter1 = str(uuid4())
    sup = demo.client.post('/api/v1/ofertas/disparar', json={'id_cliente': 1, 'tipo_oferta': 'CREDITO_PESSOAL', 'valor_dinheiro_novo': '5000.00', 'canal': 'APP_BANESTES'}, headers={'X-Cliente-ID': '1', 'X-Interacao-ID': inter1})
    assert sup.status_code == 403
    assert sup.json()['erro']['codigo'] == 'VEDACAO_DINHEIRO_NOVO_VULNERAVEL'
    sd = sup.json()['dados']
    assert sd['decisao'] == 'SUPRIMIR' and sd['notificacao_entregue'] is False and len(sd['auditoria']['hash_sha256']) == 64
    calls1 = demo.client.get(f'/api/v1/observabilidade/interacoes/{inter1}/chamadas').json()['dados']['itens']
    assert [c['endpoint'] for c in calls1] == [
        '/api/v1/ofertas/disparar',
        '/api/v1/clientes/1/preferencias-ofertas',
        '/api/v1/capacidades/painel-dividas/1',
        '/api/v1/capacidades/suitability/1/avaliar',
    ]
    assert demo.client.get('/api/v1/clientes/1/notificacoes-ofertas', headers={'X-Cliente-ID': '1'}).json()['dados']['total'] == 0

    # 2. Exceção permitida: Renegociação SEM dinheiro novo para Carlos -> 200 PERMITIR + notificação entregue
    reneg = demo.client.post('/api/v1/ofertas/disparar', json={'id_cliente': 1, 'tipo_oferta': 'RENEGOCIACAO_SEM_DINHEIRO_NOVO', 'valor_dinheiro_novo': '0.00', 'canal': 'APP_BANESTES'}, headers={'X-Cliente-ID': '1'})
    assert reneg.status_code == 200
    rd = reneg.json()['dados']
    assert rd['decisao'] == 'PERMITIR' and rd['codigo_motivo'] == 'EXCECAO_RENEGOCIACAO_VULNERAVEL' and rd['notificacao_entregue'] is True
    n1 = demo.client.get('/api/v1/clientes/1/notificacoes-ofertas', headers={'X-Cliente-ID': '1'}).json()['dados']
    assert n1['total'] == 1 and n1['nao_lidas'] == 1

    # 3. Mariana sem opt-in de CONSIGNADO -> 403 OPT_OUT_OU_NAO_AUTORIZADO; após autorizar -> 200 PERMITIR
    m_block = demo.client.post('/api/v1/ofertas/disparar', json={'id_cliente': 2, 'tipo_oferta': 'CONSIGNADO', 'valor_dinheiro_novo': '5000.00'}, headers={'X-Cliente-ID': '2'})
    assert m_block.status_code == 403 and m_block.json()['erro']['codigo'] == 'OPT_OUT_OU_NAO_AUTORIZADO'
    assert demo.client.post('/api/v1/clientes/2/preferencias-ofertas', json={'escolhas': [{'tipo_oferta': 'CONSIGNADO', 'autorizada': True}]}, headers={'X-Cliente-ID': '2'}).status_code == 200
    m_ok = demo.client.post('/api/v1/ofertas/disparar', json={'id_cliente': 2, 'tipo_oferta': 'CONSIGNADO', 'valor_dinheiro_novo': '5000.00'}, headers={'X-Cliente-ID': '2'})
    assert m_ok.status_code == 200 and m_ok.json()['dados']['decisao'] == 'PERMITIR' and m_ok.json()['dados']['notificacao_entregue'] is True

    # 4. Pedro Poupador com CREDITO_PESSOAL autorizado -> 200 ALERTAR (MEDIO_FIT pela poupança de R$ 50 mil)
    assert demo.client.post('/api/v1/clientes/3/preferencias-ofertas', json={'escolhas': [{'tipo_oferta': 'CREDITO_PESSOAL', 'autorizada': True}]}, headers={'X-Cliente-ID': '3'}).status_code == 200
    p_alert = demo.client.post('/api/v1/ofertas/disparar', json={'id_cliente': 3, 'tipo_oferta': 'CREDITO_PESSOAL', 'valor_dinheiro_novo': '5000.00'}, headers={'X-Cliente-ID': '3'})
    assert p_alert.status_code == 200 and p_alert.json()['dados']['decisao'] == 'ALERTAR' and p_alert.json()['dados']['fit_produto'] == 'MEDIO_FIT'

    # 5. Log de auditoria de 5 anos lista todas as 5 decisões e triggers append-only bloqueiam UPDATE/DELETE
    audit = demo.client.get('/api/v1/ofertas/auditoria').json()['dados']
    assert audit['politica_retencao'] == 'BCB_5_ANOS_IMUTAVEL' and audit['total'] == 5
    ev_id = audit['itens'][0]['evidencia_id']
    with demo.database.connect() as db:
        with pytest.raises(sqlite3.IntegrityError):
            db.execute("UPDATE evidencias_ofertas_disparadas SET decisao='PERMITIR' WHERE evidencia_id=?", (ev_id,))
        with pytest.raises(sqlite3.IntegrityError):
            db.execute("DELETE FROM evidencias_ofertas_disparadas WHERE evidencia_id=?", (ev_id,))


def test_ca154_ca155_pix_credit_refund_spi_and_limit_restoration(demo):
    # Autorizar CREDITO_NO_PIX para Carlos e avançar +24h para liberar Pix no cartão
    assert demo.client.post('/api/v1/clientes/1/preferencias-ofertas', json={'escolhas': [{'tipo_oferta': 'CREDITO_NO_PIX', 'autorizada': True}]}, headers={'X-Cliente-ID': '1'}).status_code == 200
    assert demo.client.post('/api/v1/demo/relogio/avancar', json={'horas': 24}).status_code == 200

    # Fazer Pix no cartão de R$ 50,00 para Mariana (cartão 3000 -> 2950, conta Mariana 2000 -> 2050)
    pix = demo.client.post('/api/v1/pix/transferencias', json=transfer_body(valor='50.00', forma_pagamento='CARTAO_CREDITO'))
    assert pix.status_code == 201
    e2e = pix.json()['dados']['codigo_e2e_pix']
    assert pix.json()['dados']['cartao']['limite_disponivel'] == '2950.00'

    # Listar operações Pix-Crédito do Carlos -> 1 operação ATIVO
    ops = demo.client.get('/api/v1/clientes/1/pix-credito', headers={'X-Cliente-ID': '1'}).json()['dados']
    assert ops['total'] == 1 and ops['itens'][0]['codigo_e2e_pix'] == e2e and ops['itens'][0]['status_credito'] == 'ATIVO'

    # Isolamento: Pedro (cliente 3) não participa da operação -> 403
    assert demo.client.post('/api/v1/pix/devolucoes', json={'codigo_e2e_pix': e2e, 'motivo': 'DEVOLUCAO_VOLUNTARIA'}, headers={'X-Cliente-ID': '3'}).status_code == 403

    # Devolução total propaga evento ao SPI (EXTERNA_BACEN_SPI), estorna recebedor e recompõe limite do cartão
    inter_ref = str(uuid4())
    ref = demo.client.post('/api/v1/pix/devolucoes', json={'codigo_e2e_pix': e2e, 'motivo': 'DEVOLUCAO_VOLUNTARIA'}, headers={'X-Cliente-ID': '1', 'X-Interacao-ID': inter_ref})
    assert ref.status_code == 200
    rd = ref.json()['dados']
    assert rd['operacao_pix_credito']['status_credito'] == 'ESTORNADO_TOTAL'
    assert rd['valor_devolvido'] == '50.00' and rd['encargo_financeiro_cobrado'] == '0.00'
    assert rd['cartao']['limite_disponivel'] == '3000.00'
    assert rd['liquidacao_spi']['status_spi'] == 'LIQUIDADA_SPI'
    assert rd['auditoria']['politica_retencao'] == 'BCB_5_ANOS_IMUTAVEL'
    assert demo.client.get('/api/v1/contas/3', headers={'X-Cliente-ID': '2'}).json()['dados']['saldo_atual'] == '2000.00'

    calls = demo.client.get(f'/api/v1/observabilidade/interacoes/{inter_ref}/chamadas').json()['dados']['itens']
    assert [c['endpoint'] for c in calls] == ['/api/v1/pix/devolucoes', '/external/spi/v1/pix/devolucoes']
    assert calls[1]['origem_api'] == 'EXTERNA_BACEN_SPI' and calls[1]['entidade_externa'] == 'SPI · Bacen'

    # Repetir devolução -> 409 PIX_JA_DEVOLVIDO sem alterar saldo nem limite
    dup = demo.client.post('/api/v1/pix/devolucoes', json={'codigo_e2e_pix': e2e, 'motivo': 'DEVOLUCAO_VOLUNTARIA'}, headers={'X-Cliente-ID': '1'})
    assert dup.status_code == 409 and dup.json()['erro']['codigo'] == 'PIX_JA_DEVOLVIDO'


def test_ca158_ca159_financiamento_veiculos_ltv_risk_block_and_contract(demo):
    # 1. Entrada abaixo de 20% (LTV > 80%) -> 422 ENTRADA_MINIMA_INSUFICIENTE
    low_down = demo.client.post(
        '/api/v1/clientes/2/financiamento-veiculos/simular',
        json={'valor_bem': '30000.00', 'valor_entrada': '3000.00', 'quantidade_parcelas': 48},
        headers={'X-Cliente-ID': '2'},
    )
    assert low_down.status_code == 422 and low_down.json()['erro']['codigo'] == 'ENTRADA_MINIMA_INSUFICIENTE'

    # 2. Carlos Devedor (vulnerável ALTA) simula -> 200 com pode_contratar=False; tentar contratar -> 422 RISCO_COMPROMETIMENTO_EXCEDIDO
    c_sim = demo.client.post(
        '/api/v1/clientes/1/financiamento-veiculos/simular',
        json={'valor_bem': '30000.00', 'valor_entrada': '6000.00', 'quantidade_parcelas': 48},
        headers={'X-Cliente-ID': '1'},
    )
    assert c_sim.status_code == 200 and c_sim.json()['dados']['pode_contratar'] is False
    c_ct = demo.client.post(
        '/api/v1/clientes/1/financiamento-veiculos/contratar',
        json={'id_conta_destino': 1, 'valor_bem': '30000.00', 'valor_entrada': '6000.00', 'quantidade_parcelas': 48, 'ciente_condicoes': True},
        headers={'X-Cliente-ID': '1'},
    )
    assert c_ct.status_code == 422 and c_ct.json()['erro']['codigo'] == 'RISCO_COMPROMETIMENTO_EXCEDIDO'
    assert demo.client.get('/api/v1/contas/1', headers={'X-Cliente-ID': '1'}).json()['dados']['saldo_atual'] == '1000.00'

    # 3. Mariana Boa Pagadora simula 30.000 com entrada 6.000 (24.000 financiado, 48x) -> encadeia Painel de Dívidas e pode_contratar=True
    inter_sim = str(uuid4())
    m_sim = demo.client.post(
        '/api/v1/clientes/2/financiamento-veiculos/simular',
        json={'valor_bem': '30000.00', 'valor_entrada': '6000.00', 'quantidade_parcelas': 48},
        headers={'X-Cliente-ID': '2', 'X-Interacao-ID': inter_sim},
    )
    assert m_sim.status_code == 200
    ms = m_sim.json()['dados']
    assert ms['pode_contratar'] is True and ms['simulacao_veiculos']['valor_financiado'] == '24000.00'
    assert ms['simulacao_veiculos']['ltv_pct'] == '80.00'
    calls = demo.client.get(f'/api/v1/observabilidade/interacoes/{inter_sim}/chamadas').json()['dados']['itens']
    assert [c['endpoint'] for c in calls] == ['/api/v1/clientes/2/financiamento-veiculos/simular', '/api/v1/capacidades/painel-dividas/2/simular']

    # 4. Mariana contrata com ciência formal -> 201, cria contrato FINANCIAMENTO_VEICULOS_BENS + 48 parcelas + credita 24.000 (2.000 -> 26.000)
    m_ct = demo.client.post(
        '/api/v1/clientes/2/financiamento-veiculos/contratar',
        json={'id_conta_destino': 3, 'valor_bem': '30000.00', 'valor_entrada': '6000.00', 'quantidade_parcelas': 48, 'ciente_condicoes': True},
        headers={'X-Cliente-ID': '2'},
    )
    assert m_ct.status_code == 201
    cd = m_ct.json()['dados']
    assert cd['emprestimo']['codigo_modalidade'] == 'FINANCIAMENTO_VEICULOS_BENS'
    assert len(cd['parcelas']) == 48 and cd['saldo_conta_atual'] == '26000.00'
    assert demo.client.get('/api/v1/contas/3', headers={'X-Cliente-ID': '2'}).json()['dados']['saldo_atual'] == '26000.00'


def test_ca169_ca170_fastapi_guidelines_route_contexts_sync_routes_and_max_body_size(demo):
    import inspect
    from fastapi.routing import iter_route_contexts

    # CA169-01: iter_route_contexts enxerga rotas internas, externas e dos APIRouters modulares
    contexts = {ctx.path: ctx.route for ctx in iter_route_contexts(demo.app.routes)}
    for expected in (
        '/api/v1/clientes',
        '/api/v1/pix/consultas',
        '/api/v1/clientes/{id_cliente}/saque-fgts/simular',
        '/api/v1/clientes/{id_cliente}/financiamento-veiculos/simular',
    ):
        assert expected in contexts
    # Rotas puramente síncronas usam def (thread pool do FastAPI, sem bloquear o event loop)
    assert not inspect.iscoroutinefunction(contexts['/api/v1/clientes'].endpoint)
    assert not inspect.iscoroutinefunction(contexts['/api/v1/pix/consultas'].endpoint)
    # app/http.py não depende mais de atributo privado original_router
    assert 'original_router' not in Path('app/http.py').read_text(encoding='utf-8')

    # CA170-01: max_body_size (1 MB) rejeita corpo acima de 1 MiB com HTTP 413
    oversized = '{"chave_pix":"' + ('a' * 1_100_000) + '"}'
    resp = demo.client.post('/api/v1/pix/consultas', content=oversized, headers={'Content-Type': 'application/json'})
    assert resp.status_code == 413
    assert demo.client.get('/api/v1/saude').status_code == 200
