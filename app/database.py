"""Dez tabelas, conexão fechada por operação e transações financeiras curtas."""
import re
import sqlite3
import threading
from contextlib import contextmanager, closing
from contextvars import ContextVar
from datetime import datetime, timedelta, timezone
from pathlib import Path

TABLES = {'enderecos','agencias','clientes','contas','chaves_pix',
          'transacoes','cartoes_credito','emprestimos','parcelas_emprestimo'}
ALL_TABLES = TABLES | {
    'dados_profissionais','saldos_fgts','modalidades_emprestimo','restituicoes_ir',
    'autorizacoes_servicos_externos','consentimentos_ofertas',
    'obrigacoes_open_finance','carteira_scr','datalake_bronze_raw',
    'datalake_silver_dividas','semantic_painel_dividas','evidencias_painel_dividas',
    'evidencias_ofertas_disparadas','notificacoes_ofertas','operacoes_pix_credito',
}
OPEN_FINANCE_SEED = [
    (1, 1, 'SICOOB-FIN-001', 'SICOOB', 'OPERACAO_CREDITO', 'FINANCIAMENTO_VEICULOS_BENS', 1_200_000, 1_200_000, 0, 95_000, 14, '2027-07-01', 1),
    (2, 1, 'SICOOB-CC-002', 'SICOOB', 'CARTAO_POS_PAGO', 'CARTAO_CREDITO', 180_000, 120_000, 60_000, 45_000, 4, '2027-07-01', 1),
    (3, 1, 'SICOOB-CE-003', 'SICOOB', 'CHEQUE_ESPECIAL', 'CHEQUE_ESPECIAL', 80_000, 0, 80_000, 25_000, 0, '2027-07-01', 1),
    (4, 2, 'SICOOB-CARTAO-201', 'SICOOB', 'CARTAO_POS_PAGO', 'CARTAO_CREDITO', 120_000, 120_000, 0, 40_000, 3, '2027-07-01', 1),
    (5, 3, 'SICOOB-CARTAO-301', 'SICOOB', 'CARTAO_POS_PAGO', 'CARTAO_CREDITO', 32_000, 32_000, 0, 32_000, 1, '2027-07-01', 1),
]
SCR_SEED = [
    (1, 1, 'SICOOB-FIN-001', 'SICOOB', 'OPERACAO_CREDITO', 'FINANCIAMENTO_VEICULOS_BENS', 1_295_000, 1_295_000, 0, 0, 95_000, 15, '2027-06-30', 1),
    (2, 1, 'FINANCEIRA-CP-004', 'FINANCEIRA_ALPHA_DEMO', 'OPERACAO_CREDITO', 'CREDITO_PESSOAL', 150_000, 100_000, 50_000, 45, 25_000, 4, '2027-06-30', 1),
    (3, 2, 'SICOOB-CARTAO-201', 'SICOOB', 'CARTAO_POS_PAGO', 'CARTAO_CREDITO', 160_000, 160_000, 0, 0, 40_000, 4, '2027-06-30', 1),
    (4, 2, 'CONSORCIO-202', 'BANCO_PARCEIRO_DEMO', 'OUTROS_CREDITOS', 'FINANCIAMENTO_VEICULOS_BENS', 240_000, 240_000, 0, 0, 20_000, 12, '2027-06-30', 1),
    (5, 3, 'SICOOB-CARTAO-301', 'SICOOB', 'CARTAO_POS_PAGO', 'CARTAO_CREDITO', 32_000, 32_000, 0, 0, 32_000, 1, '2027-06-30', 1),
]
MODALITIES = [
    (1, 'CONSIGNADO', 'Consignado', 'Desconto em folha ou benefício previdenciário', 1, 1),
    (2, 'EMPRESTIMO_CLT', 'Empréstimo CLT', 'Crédito consignado para trabalhadores CLT', 2, 1),
    (3, 'CREDITO_PESSOAL', 'Crédito Pessoal', 'Crédito sem garantia com contratação rápida', 3, 1),
    (4, 'ANTECIPACAO_CREDITO', 'Antecipação de Crédito', 'Antecipação de recebíveis (13º / IR)', 4, 1),
    (5, 'CREDITO_IMOBILIARIO', 'Crédito Imobiliário', 'Financiamento com garantia de imóvel', 5, 1),
    (6, 'FINANCIAMENTO_VEICULOS_BENS', 'Financiamento de Veículos/Bens', 'Aquisição de veículos ou bens duráveis', 6, 1),
    (7, 'SAQUE_FGTS', 'Saque FGTS', 'Antecipação do Saque-Aniversário FGTS', 7, 1),
]


_SQL_TRACE_BUCKET: ContextVar[list | None] = ContextVar('sql_trace_bucket', default=None)
_SQL_VERB_RE = re.compile(r'^\s*(SELECT|INSERT|UPDATE|DELETE)\b', re.IGNORECASE)
_SQL_WORD_RE = re.compile(r'\b([a-z_][a-z0-9_]*)\b', re.IGNORECASE)
_SQL_LITERAL_RE = re.compile(r"'(?:''|[^'])*'")


def begin_sql_capture():
    bucket = []
    return bucket, _SQL_TRACE_BUCKET.set(bucket)


def end_sql_capture(token):
    _SQL_TRACE_BUCKET.reset(token)


def _record_sql(bucket, raw_sql):
    if bucket is None or len(bucket) >= 60 or not raw_sql:
        return
    match = _SQL_VERB_RE.match(raw_sql)
    if not match:
        return
    op = match.group(1).upper()
    sanitized = _SQL_LITERAL_RE.sub("'?'", raw_sql)
    tables = []
    for word in _SQL_WORD_RE.findall(sanitized.lower()):
        if word in ALL_TABLES and word not in tables:
            tables.append(word)
    if not tables:
        return
    compact = ' '.join(sanitized.split())
    if len(compact) > 200:
        compact = compact[:197] + '...'
    bucket.append({
        'ordem': len(bucket) + 1,
        'operacao': op,
        'tabelas': tables,
        'sql_resumido': compact,
    })


def summarize_sql_tables(sql_ops):
    summary = {}
    for item in sql_ops or []:
        op = item.get('operacao', 'SELECT')
        tables = item.get('tabelas') or []
        for idx, table in enumerate(tables):
            entry = summary.setdefault(table, {'tabela': table, 'leituras': 0, 'escritas': 0, 'operacoes': []})
            is_write = op in ('INSERT', 'UPDATE', 'DELETE') and idx == 0
            if is_write:
                entry['escritas'] += 1
            else:
                entry['leituras'] += 1
            if op not in entry['operacoes']:
                entry['operacoes'].append(op)
    return list(summary.values())


def stamp():
    return datetime.now(timezone.utc).isoformat().replace('+00:00','Z')


def one(db, sql, args=()):
    result = db.execute(sql,args).fetchone()
    return dict(result) if result else None


def many(db, sql, args=()):
    return [dict(r) for r in db.execute(sql,args)]


def check_schema(db):
    tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    return TABLES.issubset(tables)


class Database:
    def __init__(self, path, backup_path=None):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True,exist_ok=True)
        self.lock = threading.RLock()
        self.backup_path = Path(backup_path) if backup_path else None
        schema = Path(__file__).with_name('schema.sql').read_text(encoding='utf-8')
        with self.connect() as db:
            tables = db.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
            if not tables:
                db.executescript(schema)
                self.seed(db)
            elif not check_schema(db):
                raise RuntimeError('Banco legado incompatível com o simulador. Não foi apagado nem migrado. Use um caminho novo ou a reconstrução local autorizada.')
            else:
                db.executescript(schema)
                self.ensure_columns(db)
                self.seed_modalities(db)
                self.seed_external_debts(db)
        if self.backup_path and self.backup_path.exists():
            with closing(sqlite3.connect(f'{self.backup_path.resolve().as_uri()}?mode=ro',uri=True)) as db:
                if not check_schema(db):
                    raise RuntimeError('Backup legado incompatível com o simulador. Escolha outro destino.')

    @contextmanager
    def connect(self):
        db = sqlite3.connect(self.path,timeout=5)
        db.row_factory = sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        bucket = _SQL_TRACE_BUCKET.get()
        if bucket is not None:
            db.set_trace_callback(lambda sql, _b=bucket: _record_sql(_b, sql))
        try:
            yield db
            db.commit()
        except BaseException:
            db.rollback()
            raise
        finally:
            if bucket is not None:
                db.set_trace_callback(None)
            db.close()

    @contextmanager
    def transaction(self):
        with self.lock, self.connect() as db:
            db.execute('BEGIN IMMEDIATE')
            yield db

    def ensure_columns(self, db):
        cols = {r[1] for r in db.execute('PRAGMA table_info(dados_profissionais)')}
        if cols and 'banco_recebimento_salario' not in cols:
            db.execute("ALTER TABLE dados_profissionais ADD COLUMN banco_recebimento_salario TEXT NOT NULL DEFAULT 'BANESTES'")
        loan_cols = {r[1] for r in db.execute('PRAGMA table_info(emprestimos)')}
        if loan_cols and 'codigo_modalidade' not in loan_cols:
            db.execute("ALTER TABLE emprestimos ADD COLUMN codigo_modalidade TEXT NOT NULL DEFAULT 'CREDITO_PESSOAL'")

    def seed_modalities(self, db):
        db.executemany(
            'INSERT OR IGNORE INTO modalidades_emprestimo VALUES(?,?,?,?,?,?)',
            MODALITIES,
        )

    def seed_external_debts(self, db):
        existing_clients = {r[0] for r in db.execute('SELECT id_cliente FROM clientes')}
        if not existing_clients:
            return
        if db.execute('SELECT COUNT(*) FROM obrigacoes_open_finance').fetchone()[0] == 0:
            db.executemany(
                'INSERT OR IGNORE INTO obrigacoes_open_finance VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)',
                [row for row in OPEN_FINANCE_SEED if row[1] in existing_clients],
            )
        if db.execute('SELECT COUNT(*) FROM carteira_scr').fetchone()[0] == 0:
            db.executemany(
                'INSERT OR IGNORE INTO carteira_scr VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                [row for row in SCR_SEED if row[1] in existing_clients],
            )

    def seed(self, db):
        now = datetime.now(timezone.utc)
        self.seed_modalities(db)

        def days_ago(days):
            return (now - timedelta(days=days)).isoformat().replace('+00:00', 'Z')

        opened = days_ago(150)
        db.execute("INSERT INTO enderecos VALUES(1,'Rua da Demonstração','0',NULL,'Bairro Fictício','Cidade Demo','ES','00000000',?)",(opened,))
        db.execute("INSERT INTO agencias VALUES(1,1,'900','Agência demonstrativa','ATIVA',?)",(opened,))
        for i, name in [(1, 'Carlos Devedor'), (2, 'Mariana Boa Pagadora'), (3, 'Pedro Poupador')]:
            db.execute("INSERT INTO clientes VALUES(?,1,?,?,?,NULL,?,'ATIVO',?)",
                       (i,name,f'{i:011}',f'cliente{i}@example.invalid','2000-01-01',opened))

        db.executemany(
            "INSERT INTO dados_profissionais VALUES(?,?,?,?,?,?,?,?,?)",
            [
                (1, 1, 'CLT_PRIVADO', 'Transportadora Horizonte Demo Ltda', 'Analista de Logística', 400_000, 'BANESTES', '2022-03-10', opened),
                (2, 2, 'CLT_PUBLICO', 'Banestes Demo S.A.', 'Analista Bancária', 600_000, 'BANESTES', '2019-08-01', opened),
                (3, 3, 'SERVIDOR_ESTATUTARIO', 'Secretaria Estadual Demo', 'Auditor Fiscal Demo', 800_000, 'OUTRO_BANCO', '2016-05-15', opened),
            ],
        )
        db.executemany(
            "INSERT INTO saldos_fgts VALUES(?,?,?,?,?,?)",
            [
                (1, 1, 450_000, 450_000, 1, opened),
                (2, 2, 1_800_000, 1_800_000, 1, opened),
            ],
        )
        db.executemany(
            "INSERT INTO restituicoes_ir VALUES(?,?,?,?,?,?,?,?)",
            [
                (1, 1, 2026, 120_000, 'SICOOB', 'A_RECEBER', '2026-08-31', opened),
                (2, 2, 2026, 250_000, 'BANESTES', 'A_RECEBER', '2026-06-30', opened),
                (3, 3, 2026, 380_000, 'BANESTES', 'A_RECEBER', '2026-07-31', opened),
            ],
        )
        self.seed_external_debts(db)

        # O saldo parte do depósito e evolui pelos mesmos lançamentos do extrato (conta corrente padrão).
        for account, client, opening in [
            (1, 1, 70_000),
            (3, 2, 200_000), (4, 3, 5_000_000),
        ]:
            db.execute("INSERT INTO contas VALUES(?,?,1,?,?,0,'ATIVA',?)",
                       (account, client, f'90000{account}-0', opening, opened))
            self.ledger(db, account, 'DEPOSITO', 'CREDITO', opening, opening, occurred=opened)

        for i,account,email in [(1,1,'carlos.demo@example.invalid'),(2,3,'mariana.demo@example.invalid'),(3,4,'pedro.demo@example.invalid')]:
            db.execute("INSERT INTO chaves_pix VALUES(?,?,'EMAIL',?,1,?)",(i,account,email,stamp()))
        db.executemany("INSERT INTO cartoes_credito VALUES(?,?,?,'VISA',?,?,'ATIVO',?)",[(1,1,'1001',300000,300000,stamp()),(2,3,'3003',500000,500000,stamp()),(3,2,'2002',400000,400000,stamp())])

        # Parcelas a cada 30 dias. A primeira de Carlos venceu há 10 dias, Mariana quitou há 31.
        for loan, client, account, status, age in [
            (1, 1, 1, 'INADIMPLENTE', 40),
            (2, 2, 3, 'QUITADO', 120),
        ]:
            issued = days_ago(age)
            db.execute("INSERT INTO emprestimos(id_emprestimo,id_cliente,id_conta_destino,codigo_modalidade,valor_solicitado,valor_liberado,taxa_juros_mensal,quantidade_parcelas,valor_parcela,status_emprestimo,contratado_em) VALUES(?,?,?,'CREDITO_PESSOAL',30000,30000,0,3,10000,?,?)",
                       (loan, client, account, status, issued))
            balance = one(db, 'SELECT saldo_atual FROM contas WHERE id_conta=?', (account,))['saldo_atual'] + 30_000
            self.ledger(db, account, 'EMPRESTIMO_CREDITO', 'CREDITO', 30_000, balance, occurred=issued)
            for number in range(1, 4):
                days_overdue = age - 30 * number
                due = (now.date() - timedelta(days=days_overdue)).isoformat()
                paid_at = days_ago(days_overdue + 1) if status == 'QUITADO' else None
                situation = 'ATRASADA' if days_overdue > 0 else 'PENDENTE'
                if paid_at:
                    situation = 'PAGA'
                    balance -= 10_000
                    self.ledger(db, account, 'PAGAMENTO_PARCELA', 'DEBITO', 10_000, balance, occurred=paid_at)
                db.execute("""INSERT INTO parcelas_emprestimo
                    (id_emprestimo,numero_parcela,data_vencimento,valor_principal,valor_juros,
                     valor_total,valor_pago,pago_em,status_parcela)
                    VALUES(?,?,?,10000,0,10000,?,?,?)""",
                    (loan, number, due, 10_000 if paid_at else 0, paid_at, situation))
            db.execute('UPDATE contas SET saldo_atual=? WHERE id_conta=?', (balance, account))

    def ledger(self, db, account, operation, nature, value, balance, e2e=None, key=None, *, occurred=None, description=None):
        desc = description or (operation.replace('_',' ').capitalize()+' demonstrativo')
        cursor = db.execute("INSERT INTO transacoes(id_conta,tipo_operacao,natureza,valor,saldo_apos_operacao,codigo_e2e_pix,chave_pix_contraparte,descricao,status_transacao,ocorrida_em) VALUES(?,?,?,?,?,?,?,?, 'CONCLUIDA',?)",
                            (account,operation,nature,value,balance,e2e,key,desc,occurred or stamp()))
        return one(db,'SELECT * FROM transacoes WHERE id_transacao=?',(cursor.lastrowid,))

    def reset(self):
        schema = Path(__file__).with_name('schema.sql').read_text(encoding='utf-8')
        with self.transaction() as db:
            db.execute('DROP TRIGGER IF EXISTS trg_autorizacoes_no_delete')
            db.execute('DROP TRIGGER IF EXISTS trg_consentimentos_ofertas_no_delete')
            db.execute('DROP TRIGGER IF EXISTS trg_evidencias_painel_no_delete')
            db.execute('DROP TRIGGER IF EXISTS trg_evidencias_ofertas_no_delete')
            for table in ['operacoes_pix_credito','notificacoes_ofertas','evidencias_ofertas_disparadas','evidencias_painel_dividas','semantic_painel_dividas','datalake_silver_dividas','datalake_bronze_raw','carteira_scr','obrigacoes_open_finance','parcelas_emprestimo','emprestimos','cartoes_credito','transacoes','chaves_pix','contas','consentimentos_ofertas','autorizacoes_servicos_externos','restituicoes_ir','saldos_fgts','dados_profissionais','clientes','agencias','enderecos','modalidades_emprestimo']:
                db.execute(f'DELETE FROM {table}')
            cols = {r[1] for r in db.execute('PRAGMA table_info(contas)')}
            if 'id_tipo_conta' in cols:
                db.execute('PRAGMA foreign_keys=OFF')
                db.execute('DROP TABLE IF EXISTS contas')
                db.execute('DROP TABLE IF EXISTS tipos_contas')
                db.execute('PRAGMA foreign_keys=ON')
            else:
                db.execute('DROP TABLE IF EXISTS tipos_contas')
            db.executescript(schema)
            self.seed(db)

    def backup(self):
        if not self.backup_path:return
        self.backup_path.parent.mkdir(parents=True,exist_ok=True)
        temporary = self.backup_path.with_suffix('.tmp')
        with self.lock, self.connect() as source, closing(sqlite3.connect(temporary)) as target:
            source.backup(target)
        temporary.replace(self.backup_path)
