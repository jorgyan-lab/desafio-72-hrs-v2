"""Perfis demonstrativos, histórico e conciliação em banco temporário."""
from datetime import datetime, timezone
from decimal import Decimal

from app.database import Database


def read(demo, client, route):
    result = demo.client.get('/api/v1/' + route, headers={'X-Cliente-ID': str(client)})
    assert result.status_code == 200
    return result.json()['dados']['itens']


def test_ca90_01_overdue_loan(demo):
    today = datetime.now(timezone.utc).date().isoformat()
    loan, = read(demo, 1, 'clientes/1/emprestimos')
    assert loan['status_emprestimo'] == 'INADIMPLENTE'
    first, second, third = read(demo, 1, 'emprestimos/1/parcelas')
    assert loan['contratado_em'][:10] < first['data_vencimento'] < today
    assert today < second['data_vencimento'] < third['data_vencimento']
    assert first['status_parcela'] == 'ATRASADA'
    assert second['status_parcela'] == third['status_parcela'] == 'PENDENTE'
    for item in (first, second, third):
        assert item['valor_total'] == '100.00'
        assert item['valor_pago'] == '0.00' and item['pago_em'] is None


def test_ca90_02_settled_loan_and_statement(demo):
    loan, = read(demo, 2, 'clientes/2/emprestimos')
    assert loan['status_emprestimo'] == 'QUITADO'
    assert loan['valor_liberado'] == '300.00'
    installments = read(demo, 2, 'emprestimos/2/parcelas')
    entries = read(demo, 2, 'contas/3/extrato')
    payments = [row for row in reversed(entries) if row['tipo_operacao'] == 'PAGAMENTO_PARCELA']
    credit, = [row for row in entries if row['tipo_operacao'] == 'EMPRESTIMO_CREDITO']
    assert credit['valor'] == loan['valor_liberado']
    assert credit['ocorrida_em'] == loan['contratado_em']
    assert len(payments) == len(installments) == 3
    for item, debit in zip(installments, payments):
        assert item['status_parcela'] == 'PAGA' and debit['natureza'] == 'DEBITO'
        assert item['valor_total'] == item['valor_pago'] == debit['valor'] == '100.00'
        assert loan['contratado_em'] < item['pago_em'] == debit['ocorrida_em']
        assert item['pago_em'][:10] <= item['data_vencimento'] < datetime.now(timezone.utc).date().isoformat()


def test_ca90_03_saver_has_no_loans(demo):
    checking, = read(demo, 3, 'clientes/3/contas')
    assert checking['tipo_conta'] == 'CORRENTE' and checking['saldo_atual'] == '50000.00'
    assert read(demo, 3, 'clientes/3/emprestimos') == []
    for loan in (1, 2):
        result = demo.client.get(f'/api/v1/emprestimos/{loan}/parcelas', headers={'X-Cliente-ID': '3'})
        assert result.status_code == 403


def test_ca90_04_restart_preserves_movements_and_reset_reconciles(demo):
    pix = {
        'id_conta_origem': 1,
        'chave_pix_destino': 'mariana.demo@example.invalid',
        'id_conta_destino_confirmada': 3,
        'valor': '0.01',
        'confirmo_destinatario': True,
    }
    assert demo.client.post('/api/v1/pix/transferencias', json=pix).status_code == 201
    with Database(demo.database.path).connect() as db:
        assert db.execute('SELECT saldo_atual FROM contas WHERE id_conta=1').fetchone()[0] == 99999
        assert db.execute('SELECT saldo_atual FROM contas WHERE id_conta=3').fetchone()[0] == 200001
    for _ in range(2):
        assert demo.client.post('/api/v1/demo/reset', json={'confirmar':True}).status_code == 200
        with demo.database.connect() as db:
            assert not db.execute('PRAGMA foreign_key_check').fetchall()
            assert db.execute('SELECT COUNT(*) FROM parcelas_emprestimo').fetchone()[0] == 6
            assert db.execute('SELECT COUNT(*) FROM transacoes').fetchone()[0] == 8
        for account, client, expected in [(1,1,1000), (3,2,2000), (4,3,50000)]:
            total = Decimal(0)
            for row in reversed(read(demo, client, f'contas/{account}/extrato')):
                total += Decimal(row['valor']) * (1 if row['natureza']=='CREDITO' else -1)
                assert total == Decimal(row['saldo_apos_operacao'])
            assert total == expected
