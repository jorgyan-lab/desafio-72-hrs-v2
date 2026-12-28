-- Schema base do Simulador Banestes (extensivel por novos modulos).
-- Monetarios: INTEGER em centavos, mesmos nomes logicos do novo-modelo.md.
-- Taxa mensal: INTEGER / 10000 (300 = 0.0300 = 3% a.m.).
-- IDs INTEGER PRIMARY KEY sem AUTOINCREMENT: dez tabelas-base, sem sqlite_sequence.
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS enderecos (
  id_endereco INTEGER PRIMARY KEY CHECK (id_endereco > 0),
  logradouro TEXT NOT NULL,
  numero TEXT NOT NULL,
  complemento TEXT,
  bairro TEXT NOT NULL,
  cidade TEXT NOT NULL,
  uf TEXT NOT NULL CHECK (length(uf) = 2),
  cep TEXT NOT NULL CHECK (length(cep) = 8),
  criado_em TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS tipos_contas (
  id_tipo_conta INTEGER PRIMARY KEY CHECK (id_tipo_conta > 0),
  codigo TEXT NOT NULL UNIQUE,
  descricao TEXT NOT NULL,
  permite_cheque_especial INTEGER NOT NULL DEFAULT 0 CHECK (permite_cheque_especial IN (0,1)),
  permite_rendimento INTEGER NOT NULL DEFAULT 0 CHECK (permite_rendimento IN (0,1))
);
CREATE TABLE IF NOT EXISTS agencias (
  id_agencia INTEGER PRIMARY KEY CHECK (id_agencia > 0),
  id_endereco INTEGER NOT NULL REFERENCES enderecos(id_endereco),
  numero_agencia TEXT NOT NULL UNIQUE,
  nome_agencia TEXT NOT NULL,
  status_agencia TEXT NOT NULL CHECK (status_agencia IN ('ATIVA','INATIVA')),
  criada_em TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS clientes (
  id_cliente INTEGER PRIMARY KEY CHECK (id_cliente > 0),
  id_endereco INTEGER NOT NULL REFERENCES enderecos(id_endereco),
  nome_completo TEXT NOT NULL,
  cpf TEXT NOT NULL UNIQUE CHECK (length(cpf) = 11),
  email TEXT NOT NULL UNIQUE,
  telefone TEXT,
  data_nascimento TEXT NOT NULL,
  status_cadastro TEXT NOT NULL CHECK (status_cadastro IN ('ATIVO','BLOQUEADO','INATIVO')),
  criado_em TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS contas (
  id_conta INTEGER PRIMARY KEY CHECK (id_conta > 0),
  id_cliente INTEGER NOT NULL REFERENCES clientes(id_cliente),
  id_agencia INTEGER NOT NULL REFERENCES agencias(id_agencia),
  id_tipo_conta INTEGER NOT NULL REFERENCES tipos_contas(id_tipo_conta),
  numero_conta TEXT NOT NULL UNIQUE,
  saldo_atual INTEGER NOT NULL DEFAULT 0 CHECK (typeof(saldo_atual)='integer' AND saldo_atual BETWEEN 0 AND 999999999999999),
  limite_cheque_especial INTEGER NOT NULL DEFAULT 0 CHECK (typeof(limite_cheque_especial)='integer' AND limite_cheque_especial BETWEEN 0 AND 999999999999999),
  status_conta TEXT NOT NULL CHECK (status_conta IN ('ATIVA','ENCERRADA','BLOQUEADA')),
  aberta_em TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS chaves_pix (
  id_chave_pix INTEGER PRIMARY KEY CHECK (id_chave_pix > 0),
  id_conta INTEGER NOT NULL REFERENCES contas(id_conta),
  tipo_chave TEXT NOT NULL CHECK (tipo_chave IN ('CPF','EMAIL','TELEFONE','ALEATORIA')),
  valor_chave TEXT NOT NULL UNIQUE,
  ativa INTEGER NOT NULL DEFAULT 1 CHECK (ativa IN (0,1)),
  criada_em TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS transacoes (
  id_transacao INTEGER PRIMARY KEY CHECK (id_transacao > 0),
  id_conta INTEGER NOT NULL REFERENCES contas(id_conta),
  tipo_operacao TEXT NOT NULL CHECK (tipo_operacao IN ('PIX_ENVIADO','PIX_RECEBIDO','DEPOSITO','SAQUE','EMPRESTIMO_CREDITO','PAGAMENTO_PARCELA')),
  natureza TEXT NOT NULL CHECK (natureza IN ('CREDITO','DEBITO')),
  valor INTEGER NOT NULL CHECK (typeof(valor)='integer' AND valor BETWEEN 1 AND 999999999999999),
  saldo_apos_operacao INTEGER NOT NULL CHECK (typeof(saldo_apos_operacao)='integer' AND saldo_apos_operacao BETWEEN 0 AND 999999999999999),
  codigo_e2e_pix TEXT,
  chave_pix_contraparte TEXT,
  descricao TEXT,
  status_transacao TEXT NOT NULL CHECK (status_transacao IN ('PENDENTE','CONCLUIDA','ESTORNADA','FALHOU')),
  ocorrida_em TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS cartoes_credito (
  id_cartao INTEGER PRIMARY KEY CHECK (id_cartao > 0),
  id_cliente INTEGER NOT NULL REFERENCES clientes(id_cliente),
  ultimos_digitos TEXT NOT NULL CHECK (length(ultimos_digitos) = 4),
  bandeira TEXT NOT NULL CHECK (bandeira IN ('VISA','MASTERCARD','ELO')),
  limite_total INTEGER NOT NULL CHECK (typeof(limite_total)='integer' AND limite_total BETWEEN 0 AND 999999999999999),
  limite_disponivel INTEGER NOT NULL CHECK (typeof(limite_disponivel)='integer' AND limite_disponivel BETWEEN 0 AND limite_total),
  status_cartao TEXT NOT NULL CHECK (status_cartao IN ('ATIVO','BLOQUEADO','CANCELADO')),
  emitido_em TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS emprestimos (
  id_emprestimo INTEGER PRIMARY KEY CHECK (id_emprestimo > 0),
  id_cliente INTEGER NOT NULL REFERENCES clientes(id_cliente),
  id_conta_destino INTEGER REFERENCES contas(id_conta),
  codigo_modalidade TEXT NOT NULL DEFAULT 'CREDITO_PESSOAL',
  valor_solicitado INTEGER NOT NULL CHECK (typeof(valor_solicitado)='integer' AND valor_solicitado BETWEEN 1 AND 999999999999999),
  valor_liberado INTEGER NOT NULL CHECK (typeof(valor_liberado)='integer' AND valor_liberado BETWEEN 0 AND 999999999999999),
  taxa_juros_mensal INTEGER NOT NULL CHECK (typeof(taxa_juros_mensal)='integer' AND taxa_juros_mensal BETWEEN 0 AND 999999),
  quantidade_parcelas INTEGER NOT NULL CHECK (quantidade_parcelas > 0),
  valor_parcela INTEGER NOT NULL CHECK (typeof(valor_parcela)='integer' AND valor_parcela BETWEEN 1 AND 999999999999999),
  status_emprestimo TEXT NOT NULL CHECK (status_emprestimo IN ('SOLICITADO','APROVADO','QUITADO','INADIMPLENTE')),
  contratado_em TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS parcelas_emprestimo (
  id_parcela INTEGER PRIMARY KEY CHECK (id_parcela > 0),
  id_emprestimo INTEGER NOT NULL REFERENCES emprestimos(id_emprestimo),
  numero_parcela INTEGER NOT NULL CHECK (numero_parcela > 0),
  data_vencimento TEXT NOT NULL,
  valor_principal INTEGER NOT NULL CHECK (typeof(valor_principal)='integer' AND valor_principal BETWEEN 0 AND 999999999999999),
  valor_juros INTEGER NOT NULL CHECK (typeof(valor_juros)='integer' AND valor_juros BETWEEN 0 AND 999999999999999),
  valor_total INTEGER NOT NULL CHECK (typeof(valor_total)='integer' AND valor_total BETWEEN 1 AND 999999999999999 AND valor_total=valor_principal+valor_juros),
  valor_pago INTEGER NOT NULL DEFAULT 0 CHECK (typeof(valor_pago)='integer' AND valor_pago BETWEEN 0 AND valor_total),
  pago_em TEXT,
  status_parcela TEXT NOT NULL CHECK (status_parcela IN ('PENDENTE','PAGA','ATRASADA')),
  UNIQUE (id_emprestimo,numero_parcela)
);
CREATE TABLE IF NOT EXISTS dados_profissionais (
  id_dado_profissional INTEGER PRIMARY KEY CHECK (id_dado_profissional > 0),
  id_cliente INTEGER NOT NULL UNIQUE REFERENCES clientes(id_cliente),
  tipo_vinculo TEXT NOT NULL CHECK (tipo_vinculo IN ('CLT_PRIVADO','CLT_PUBLICO','SERVIDOR_ESTATUTARIO','APOSENTADO_INSS','AUTONOMO')),
  empresa_orgao TEXT NOT NULL,
  cargo_ocupacao TEXT NOT NULL,
  salario_mensal INTEGER NOT NULL CHECK (typeof(salario_mensal)='integer' AND salario_mensal BETWEEN 1 AND 999999999999999),
  banco_recebimento_salario TEXT NOT NULL DEFAULT 'BANESTES',
  data_admissao TEXT,
  atualizado_em TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS saldos_fgts (
  id_saldo_fgts INTEGER PRIMARY KEY CHECK (id_saldo_fgts > 0),
  id_cliente INTEGER NOT NULL UNIQUE REFERENCES clientes(id_cliente),
  saldo_total INTEGER NOT NULL CHECK (typeof(saldo_total)='integer' AND saldo_total BETWEEN 0 AND 999999999999999),
  saldo_disponivel INTEGER NOT NULL CHECK (typeof(saldo_disponivel)='integer' AND saldo_disponivel BETWEEN 0 AND saldo_total),
  saque_aniversario_ativo INTEGER NOT NULL DEFAULT 0 CHECK (saque_aniversario_ativo IN (0,1)),
  atualizado_em TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS modalidades_emprestimo (
  id_modalidade INTEGER PRIMARY KEY CHECK (id_modalidade > 0),
  codigo TEXT NOT NULL UNIQUE,
  nome TEXT NOT NULL,
  descricao TEXT NOT NULL,
  ordem_exibicao INTEGER NOT NULL CHECK (ordem_exibicao > 0),
  ativa INTEGER NOT NULL DEFAULT 1 CHECK (ativa IN (0,1))
);
CREATE TABLE IF NOT EXISTS restituicoes_ir (
  id_restituicao INTEGER PRIMARY KEY CHECK (id_restituicao > 0),
  id_cliente INTEGER NOT NULL UNIQUE REFERENCES clientes(id_cliente),
  ano_exercicio INTEGER NOT NULL CHECK (ano_exercicio >= 2020),
  valor_restituicao INTEGER NOT NULL CHECK (typeof(valor_restituicao)='integer' AND valor_restituicao BETWEEN 0 AND 999999999999999),
  banco_destino_restituicao TEXT NOT NULL,
  status_lote TEXT NOT NULL CHECK (status_lote IN ('A_RECEBER','PAGA','MALHA_FINA')),
  previsao_credito TEXT,
  atualizado_em TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS autorizacoes_servicos_externos (
  id_autorizacao INTEGER PRIMARY KEY CHECK (id_autorizacao > 0),
  evidencia_id TEXT NOT NULL UNIQUE,
  correlation_id TEXT NOT NULL,
  id_cliente INTEGER NOT NULL REFERENCES clientes(id_cliente),
  servico_externo TEXT NOT NULL CHECK (servico_externo IN ('CAIXA_FGTS','RECEITA_IRPF','OPEN_FINANCE','SCR')),
  acao TEXT NOT NULL CHECK (acao IN ('CONCEDIDA','REVOGADA')),
  versao_termo TEXT NOT NULL,
  finalidade TEXT NOT NULL,
  canal TEXT NOT NULL,
  metodo_autenticacao TEXT NOT NULL,
  ip_origem TEXT NOT NULL,
  user_agent TEXT NOT NULL,
  ocorrido_em TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  retencao_ate TEXT NOT NULL,
  hash_sha256 TEXT NOT NULL CHECK (length(hash_sha256) = 64)
);
CREATE INDEX IF NOT EXISTS idx_autorizacoes_cliente_servico ON autorizacoes_servicos_externos(id_cliente,servico_externo,id_autorizacao DESC);
CREATE TRIGGER IF NOT EXISTS trg_autorizacoes_no_update BEFORE UPDATE ON autorizacoes_servicos_externos BEGIN SELECT RAISE(ABORT,'Registro de autorizacao e imutavel (append-only).'); END;
CREATE TRIGGER IF NOT EXISTS trg_autorizacoes_no_delete BEFORE DELETE ON autorizacoes_servicos_externos BEGIN SELECT RAISE(ABORT,'Registro de autorizacao e imutavel (append-only).'); END;
CREATE TABLE IF NOT EXISTS consentimentos_ofertas (
  id_consentimento INTEGER PRIMARY KEY CHECK (id_consentimento > 0),
  evidencia_id TEXT NOT NULL UNIQUE,
  correlation_id TEXT NOT NULL,
  id_cliente INTEGER NOT NULL REFERENCES clientes(id_cliente),
  tipo_oferta TEXT NOT NULL CHECK (tipo_oferta IN ('CONSIGNADO','EMPRESTIMO_CLT','CREDITO_PESSOAL','ANTECIPACAO_CREDITO','CREDITO_IMOBILIARIO','FINANCIAMENTO_VEICULOS_BENS','SAQUE_FGTS','CREDITO_NO_PIX')),
  norma_referencia TEXT NOT NULL CHECK (norma_referencia IN ('BCB_602','BCB_603')),
  acao TEXT NOT NULL CHECK (acao IN ('AUTORIZADA','RECUSADA','REVOGADA')),
  carencia_ate TEXT,
  versao_termo TEXT NOT NULL,
  finalidade TEXT NOT NULL,
  canal TEXT NOT NULL,
  metodo_autenticacao TEXT NOT NULL,
  ip_origem TEXT NOT NULL,
  user_agent TEXT NOT NULL,
  ocorrido_em TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  retencao_ate TEXT NOT NULL,
  hash_sha256 TEXT NOT NULL CHECK (length(hash_sha256) = 64)
);
CREATE INDEX IF NOT EXISTS idx_consentimentos_ofertas_cliente_tipo ON consentimentos_ofertas(id_cliente,tipo_oferta,id_consentimento DESC);
CREATE TRIGGER IF NOT EXISTS trg_consentimentos_ofertas_no_update BEFORE UPDATE ON consentimentos_ofertas BEGIN SELECT RAISE(ABORT,'Registro de consentimento de oferta e imutavel (append-only).'); END;
CREATE TRIGGER IF NOT EXISTS trg_consentimentos_ofertas_no_delete BEFORE DELETE ON consentimentos_ofertas BEGIN SELECT RAISE(ABORT,'Registro de consentimento de oferta e imutavel (append-only).'); END;
CREATE TABLE IF NOT EXISTS obrigacoes_open_finance (
  id_obrigacao_of INTEGER PRIMARY KEY CHECK (id_obrigacao_of > 0),
  id_cliente INTEGER NOT NULL REFERENCES clientes(id_cliente),
  chave_contrato_canonica TEXT NOT NULL,
  instituicao TEXT NOT NULL,
  tipo_obrigacao TEXT NOT NULL CHECK (tipo_obrigacao IN ('OPERACAO_CREDITO','CARTAO_POS_PAGO','CHEQUE_ESPECIAL','OUTROS_CREDITOS')),
  codigo_modalidade TEXT NOT NULL,
  saldo_devedor_nominal INTEGER NOT NULL CHECK (typeof(saldo_devedor_nominal)='integer' AND saldo_devedor_nominal >= 0),
  valor_vincendo INTEGER NOT NULL CHECK (typeof(valor_vincendo)='integer' AND valor_vincendo >= 0),
  valor_vencido INTEGER NOT NULL CHECK (typeof(valor_vencido)='integer' AND valor_vencido >= 0),
  parcela_mensal INTEGER NOT NULL CHECK (typeof(parcela_mensal)='integer' AND parcela_mensal >= 0),
  parcelas_vincendas INTEGER NOT NULL CHECK (parcelas_vincendas >= 0),
  data_posicao TEXT NOT NULL,
  ativo INTEGER NOT NULL DEFAULT 1 CHECK (ativo IN (0,1))
);
CREATE TABLE IF NOT EXISTS carteira_scr (
  id_registro_scr INTEGER PRIMARY KEY CHECK (id_registro_scr > 0),
  id_cliente INTEGER NOT NULL REFERENCES clientes(id_cliente),
  chave_contrato_canonica TEXT NOT NULL,
  instituicao TEXT NOT NULL,
  tipo_obrigacao TEXT NOT NULL CHECK (tipo_obrigacao IN ('OPERACAO_CREDITO','CARTAO_POS_PAGO','CHEQUE_ESPECIAL','OUTROS_CREDITOS')),
  codigo_modalidade TEXT NOT NULL,
  saldo_devedor_nominal INTEGER NOT NULL CHECK (typeof(saldo_devedor_nominal)='integer' AND saldo_devedor_nominal >= 0),
  valor_vincendo INTEGER NOT NULL CHECK (typeof(valor_vincendo)='integer' AND valor_vincendo >= 0),
  valor_vencido INTEGER NOT NULL CHECK (typeof(valor_vencido)='integer' AND valor_vencido >= 0),
  dias_atraso INTEGER NOT NULL DEFAULT 0 CHECK (dias_atraso >= 0),
  parcela_mensal INTEGER NOT NULL CHECK (typeof(parcela_mensal)='integer' AND parcela_mensal >= 0),
  parcelas_vincendas INTEGER NOT NULL CHECK (parcelas_vincendas >= 0),
  data_base TEXT NOT NULL,
  ativo INTEGER NOT NULL DEFAULT 1 CHECK (ativo IN (0,1))
);
CREATE TABLE IF NOT EXISTS datalake_bronze_raw (
  id_bronze INTEGER PRIMARY KEY CHECK (id_bronze > 0),
  correlation_id TEXT NOT NULL,
  id_cliente INTEGER NOT NULL REFERENCES clientes(id_cliente),
  fonte TEXT NOT NULL CHECK (fonte IN ('CORE_BANESTES','OPEN_FINANCE','SCR_BACEN')),
  payload_json TEXT NOT NULL,
  quantidade_registros INTEGER NOT NULL CHECK (quantidade_registros >= 0),
  ingerido_em TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS datalake_silver_dividas (
  id_silver INTEGER PRIMARY KEY CHECK (id_silver > 0),
  correlation_id TEXT NOT NULL,
  id_cliente INTEGER NOT NULL REFERENCES clientes(id_cliente),
  chave_contrato_canonica TEXT NOT NULL,
  instituicao TEXT NOT NULL,
  tipo_obrigacao TEXT NOT NULL,
  codigo_modalidade TEXT NOT NULL,
  origem_principal TEXT NOT NULL CHECK (origem_principal IN ('CORE_BANESTES','OPEN_FINANCE','SCR_BACEN')),
  fontes_encontradas TEXT NOT NULL,
  duplicata_removida INTEGER NOT NULL DEFAULT 0 CHECK (duplicata_removida IN (0,1)),
  criterio_apuracao TEXT NOT NULL CHECK (criterio_apuracao IN ('ULTIMO_DIA_MES_ANTERIOR','OPEN_FINANCE_DATA_APRESENTACAO')),
  data_base TEXT NOT NULL,
  saldo_devedor_nominal INTEGER NOT NULL,
  valor_vincendo INTEGER NOT NULL,
  valor_vencido INTEGER NOT NULL,
  dias_atraso INTEGER NOT NULL DEFAULT 0,
  parcela_mensal INTEGER NOT NULL,
  parcelas_vincendas INTEGER NOT NULL,
  processado_em TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS semantic_painel_dividas (
  id_semantic INTEGER PRIMARY KEY CHECK (id_semantic > 0),
  correlation_id TEXT NOT NULL,
  id_cliente INTEGER NOT NULL REFERENCES clientes(id_cliente),
  consumidor TEXT NOT NULL,
  fontes_consultadas TEXT NOT NULL,
  salario_mensal INTEGER NOT NULL,
  divida_total_consolidada INTEGER NOT NULL,
  total_vincendo INTEGER NOT NULL,
  total_vencido INTEGER NOT NULL,
  parcela_mensal_consolidada INTEGER NOT NULL,
  comprometimento_renda_bps INTEGER NOT NULL,
  capacidade_mensal_residual INTEGER NOT NULL,
  alerta_40_pct INTEGER NOT NULL CHECK (alerta_40_pct IN (0,1)),
  possui_atraso INTEGER NOT NULL CHECK (possui_atraso IN (0,1)),
  maior_atraso_dias INTEGER NOT NULL DEFAULT 0,
  flag_vulnerabilidade TEXT NOT NULL CHECK (flag_vulnerabilidade IN ('BAIXA','MODERADA','ALTA')),
  duplicatas_removidas INTEGER NOT NULL DEFAULT 0,
  calculado_em TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE TABLE IF NOT EXISTS evidencias_painel_dividas (
  id_evidencia INTEGER PRIMARY KEY CHECK (id_evidencia > 0),
  evidencia_id TEXT NOT NULL UNIQUE,
  correlation_id TEXT NOT NULL,
  id_cliente INTEGER NOT NULL REFERENCES clientes(id_cliente),
  consumidor TEXT NOT NULL,
  acao TEXT NOT NULL CHECK (acao IN ('CONSULTA_PAINEL','EVOLUCAO_PAINEL','SIMULACAO_CREDITO')),
  resumo_json TEXT NOT NULL,
  alertas_json TEXT NOT NULL,
  ocorrido_em TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  retencao_ate TEXT NOT NULL,
  hash_sha256 TEXT NOT NULL CHECK (length(hash_sha256) = 64)
);
CREATE INDEX IF NOT EXISTS idx_bronze_cliente ON datalake_bronze_raw(id_cliente,id_bronze DESC);
CREATE INDEX IF NOT EXISTS idx_silver_cliente_corr ON datalake_silver_dividas(id_cliente,correlation_id);
CREATE INDEX IF NOT EXISTS idx_semantic_cliente ON semantic_painel_dividas(id_cliente,id_semantic DESC);
CREATE INDEX IF NOT EXISTS idx_evidencias_painel_cliente ON evidencias_painel_dividas(id_cliente,id_evidencia DESC);
CREATE TRIGGER IF NOT EXISTS trg_evidencias_painel_no_update BEFORE UPDATE ON evidencias_painel_dividas BEGIN SELECT RAISE(ABORT,'Evidencia do Painel de Dividas e imutavel (append-only).'); END;
CREATE TRIGGER IF NOT EXISTS trg_evidencias_painel_no_delete BEFORE DELETE ON evidencias_painel_dividas BEGIN SELECT RAISE(ABORT,'Evidencia do Painel de Dividas e imutavel (append-only).'); END;
CREATE TABLE IF NOT EXISTS evidencias_ofertas_disparadas (
  id_evidencia_oferta INTEGER PRIMARY KEY CHECK (id_evidencia_oferta > 0),
  evidencia_id TEXT NOT NULL UNIQUE,
  correlation_id TEXT NOT NULL,
  id_cliente INTEGER NOT NULL REFERENCES clientes(id_cliente),
  tipo_oferta TEXT NOT NULL CHECK (tipo_oferta IN ('CONSIGNADO','EMPRESTIMO_CLT','CREDITO_PESSOAL','ANTECIPACAO_CREDITO','CREDITO_IMOBILIARIO','FINANCIAMENTO_VEICULOS_BENS','SAQUE_FGTS','RENEGOCIACAO_SEM_DINHEIRO_NOVO')),
  valor_dinheiro_novo INTEGER NOT NULL CHECK (typeof(valor_dinheiro_novo)='integer' AND valor_dinheiro_novo >= 0),
  canal TEXT NOT NULL CHECK (canal IN ('APP_BANESTES','PUSH_APP','NOVO_IB','AGENCIA')),
  decisao TEXT NOT NULL CHECK (decisao IN ('PERMITIR','ALERTAR','SUPRIMIR')),
  codigo_motivo TEXT NOT NULL,
  motivo TEXT NOT NULL,
  flag_vulnerabilidade TEXT NOT NULL CHECK (flag_vulnerabilidade IN ('BAIXA','MODERADA','ALTA')),
  fit_produto TEXT NOT NULL CHECK (fit_produto IN ('ALTO_FIT','MEDIO_FIT','SEM_FIT')),
  comprometimento_pct TEXT NOT NULL,
  trilha_decisao_json TEXT NOT NULL,
  ocorrido_em TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  retencao_ate TEXT NOT NULL,
  hash_sha256 TEXT NOT NULL CHECK (length(hash_sha256) = 64)
);
CREATE TABLE IF NOT EXISTS notificacoes_ofertas (
  id_notificacao INTEGER PRIMARY KEY CHECK (id_notificacao > 0),
  id_cliente INTEGER NOT NULL REFERENCES clientes(id_cliente),
  evidencia_id TEXT NOT NULL REFERENCES evidencias_ofertas_disparadas(evidencia_id),
  tipo_oferta TEXT NOT NULL,
  titulo TEXT NOT NULL,
  mensagem TEXT NOT NULL,
  decisao TEXT NOT NULL CHECK (decisao IN ('PERMITIR','ALERTAR')),
  lida INTEGER NOT NULL DEFAULT 0 CHECK (lida IN (0,1)),
  criada_em TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now'))
);
CREATE INDEX IF NOT EXISTS idx_evidencias_ofertas_cliente ON evidencias_ofertas_disparadas(id_cliente,id_evidencia_oferta DESC);
CREATE INDEX IF NOT EXISTS idx_notificacoes_ofertas_cliente ON notificacoes_ofertas(id_cliente,id_notificacao DESC);
CREATE TRIGGER IF NOT EXISTS trg_evidencias_ofertas_no_update BEFORE UPDATE ON evidencias_ofertas_disparadas BEGIN SELECT RAISE(ABORT,'Evidencia de oferta ativa e imutavel (append-only).'); END;
CREATE TRIGGER IF NOT EXISTS trg_evidencias_ofertas_no_delete BEFORE DELETE ON evidencias_ofertas_disparadas BEGIN SELECT RAISE(ABORT,'Evidencia de oferta ativa e imutavel (append-only).'); END;
CREATE TABLE IF NOT EXISTS operacoes_pix_credito (
  id_operacao_pix_credito INTEGER PRIMARY KEY CHECK (id_operacao_pix_credito > 0),
  codigo_e2e_pix TEXT NOT NULL UNIQUE,
  id_cliente_pagador INTEGER NOT NULL REFERENCES clientes(id_cliente),
  id_conta_origem INTEGER NOT NULL REFERENCES contas(id_conta),
  id_cartao INTEGER NOT NULL REFERENCES cartoes_credito(id_cartao),
  id_cliente_recebedor INTEGER NOT NULL REFERENCES clientes(id_cliente),
  id_conta_destino INTEGER NOT NULL REFERENCES contas(id_conta),
  valor_original INTEGER NOT NULL CHECK (typeof(valor_original)='integer' AND valor_original > 0),
  valor_devolvido INTEGER NOT NULL DEFAULT 0 CHECK (typeof(valor_devolvido)='integer' AND valor_devolvido >= 0 AND valor_devolvido <= valor_original),
  status_credito TEXT NOT NULL CHECK (status_credito IN ('ATIVO','ESTORNADO_PARCIAL','ESTORNADO_TOTAL')),
  motivo_devolucao TEXT,
  codigo_e2e_devolucao TEXT,
  criado_em TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
  devolvido_em TEXT,
  evidencia_id TEXT NOT NULL UNIQUE,
  retencao_ate TEXT NOT NULL,
  hash_sha256 TEXT NOT NULL CHECK (length(hash_sha256) = 64)
);
CREATE INDEX IF NOT EXISTS idx_pix_credito_pagador ON operacoes_pix_credito(id_cliente_pagador,id_operacao_pix_credito DESC);
CREATE INDEX IF NOT EXISTS idx_extrato ON transacoes(id_conta,ocorrida_em DESC,id_transacao DESC);
CREATE INDEX IF NOT EXISTS idx_pix_e2e ON transacoes(codigo_e2e_pix);
CREATE INDEX IF NOT EXISTS idx_parcelas_status_vencimento ON parcelas_emprestimo(id_emprestimo,status_parcela,data_vencimento);
CREATE INDEX IF NOT EXISTS idx_contas_cliente ON contas(id_cliente);
CREATE INDEX IF NOT EXISTS idx_cartoes_cliente ON cartoes_credito(id_cliente);
CREATE INDEX IF NOT EXISTS idx_emprestimos_cliente ON emprestimos(id_cliente);
PRAGMA user_version = 1;
