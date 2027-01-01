"""Topologia completa dos endpoints (internos e externos) até as 25 tabelas SQLite (CHG-69)."""
from app.database import ALL_TABLES

CHANNELS = [
    {'id': 'APP_MOBILE', 'nome': 'App Banestes (Mobile)', 'descricao': 'Jornada do cliente PF no smartphone'},
    {'id': 'AGENCIA_WEB', 'nome': 'Agência Web (GECEL)', 'descricao': 'Portal 360º do técnico bancário'},
]

DB_GROUPS = [
    {
        'id': 'CORE_BANCARIO',
        'nome': 'Core Bancário',
        'cor': '#0052e0',
        'tabelas': [
            'clientes', 'enderecos', 'agencias', 'tipos_contas', 'contas',
            'chaves_pix', 'transacoes', 'cartoes_credito', 'emprestimos',
            'parcelas_emprestimo', 'modalidades_emprestimo', 'operacoes_pix_credito',
        ],
    },
    {
        'id': 'PERFIL_CONSENTIMENTO',
        'nome': 'Perfil & Consentimentos',
        'cor': '#008872',
        'tabelas': [
            'dados_profissionais', 'autorizacoes_servicos_externos', 'consentimentos_ofertas',
        ],
    },
    {
        'id': 'EXTERNO_SIMULADO',
        'nome': 'Bases Externas Simuladas',
        'cor': '#7c3aed',
        'tabelas': [
            'saldos_fgts', 'restituicoes_ir', 'obrigacoes_open_finance', 'carteira_scr',
        ],
    },
    {
        'id': 'MEDALLION_601',
        'nome': 'Data Lake Medallion (Res. 601)',
        'cor': '#0284c7',
        'tabelas': [
            'datalake_bronze_raw', 'datalake_silver_dividas', 'semantic_painel_dividas',
        ],
    },
    {
        'id': 'AUDITORIA_NOTIFICACOES',
        'nome': 'Auditoria 5 anos & Notificações',
        'cor': '#b45309',
        'tabelas': [
            'evidencias_painel_dividas', 'evidencias_ofertas_disparadas', 'notificacoes_ofertas',
        ],
    },
]

INTERNAL_ENDPOINTS = [
    # Entrada & Clientes
    {
        'id': 'POST /api/v1/sessao/entrar', 'metodo': 'POST', 'path': '/api/v1/sessao/entrar',
        'dominio': 'Entrada & Clientes', 'servico': 'entrada', 'resumo': 'Abre sessão do cliente no app',
        'canais': ['APP_MOBILE'],
        'chama_endpoints': ['GET /api/v1/clientes/{id_cliente}', 'GET /api/v1/clientes/{id_cliente}/preferencias-ofertas'],
        'tabelas_leitura': ['contas', 'agencias', 'tipos_contas'], 'tabelas_escrita': [],
    },
    {
        'id': 'GET /api/v1/clientes', 'metodo': 'GET', 'path': '/api/v1/clientes',
        'dominio': 'Entrada & Clientes', 'servico': 'clientes', 'resumo': 'Lista perfis demonstrativos',
        'canais': ['APP_MOBILE', 'AGENCIA_WEB'], 'chama_endpoints': [],
        'tabelas_leitura': ['clientes'], 'tabelas_escrita': [],
    },
    {
        'id': 'GET /api/v1/clientes/{id_cliente}', 'metodo': 'GET', 'path': '/api/v1/clientes/{id_cliente}',
        'dominio': 'Entrada & Clientes', 'servico': 'clientes', 'resumo': 'Cadastro e endereço do cliente',
        'canais': ['APP_MOBILE', 'AGENCIA_WEB'], 'chama_endpoints': [],
        'tabelas_leitura': ['clientes', 'enderecos', 'dados_profissionais'], 'tabelas_escrita': [],
    },
    {
        'id': 'GET /api/v1/clientes/{id_cliente}/dados-profissionais', 'metodo': 'GET', 'path': '/api/v1/clientes/{id_cliente}/dados-profissionais',
        'dominio': 'Entrada & Clientes', 'servico': 'clientes', 'resumo': 'Renda, vínculo CLT/Servidor e banco salário',
        'canais': ['APP_MOBILE', 'AGENCIA_WEB'], 'chama_endpoints': [],
        'tabelas_leitura': ['clientes', 'dados_profissionais'], 'tabelas_escrita': [],
    },
    # Contas
    {
        'id': 'GET /api/v1/clientes/{id_cliente}/contas', 'metodo': 'GET', 'path': '/api/v1/clientes/{id_cliente}/contas',
        'dominio': 'Contas & Extrato', 'servico': 'contas', 'resumo': 'Lista contas correntes e poupança',
        'canais': ['APP_MOBILE', 'AGENCIA_WEB'], 'chama_endpoints': [],
        'tabelas_leitura': ['contas', 'agencias', 'tipos_contas'], 'tabelas_escrita': [],
    },
    {
        'id': 'GET /api/v1/contas/{id_conta}', 'metodo': 'GET', 'path': '/api/v1/contas/{id_conta}',
        'dominio': 'Contas & Extrato', 'servico': 'contas', 'resumo': 'Detalhes e saldo da conta selecionada',
        'canais': ['APP_MOBILE'], 'chama_endpoints': [],
        'tabelas_leitura': ['contas', 'agencias', 'tipos_contas'], 'tabelas_escrita': [],
    },
    {
        'id': 'GET /api/v1/contas/{id_conta}/extrato', 'metodo': 'GET', 'path': '/api/v1/contas/{id_conta}/extrato',
        'dominio': 'Contas & Extrato', 'servico': 'contas', 'resumo': 'Extrato de movimentações da conta',
        'canais': ['APP_MOBILE'], 'chama_endpoints': [],
        'tabelas_leitura': ['contas', 'transacoes'], 'tabelas_escrita': [],
    },
    # Pix (Res. 603)
    {
        'id': 'GET /api/v1/contas/{id_conta}/chaves-pix', 'metodo': 'GET', 'path': '/api/v1/contas/{id_conta}/chaves-pix',
        'dominio': 'Pix (Res. 603)', 'servico': 'pix', 'resumo': 'Chaves Pix cadastradas na conta',
        'canais': ['APP_MOBILE'], 'chama_endpoints': [],
        'tabelas_leitura': ['contas', 'chaves_pix'], 'tabelas_escrita': [],
    },
    {
        'id': 'POST /api/v1/pix/consultas', 'metodo': 'POST', 'path': '/api/v1/pix/consultas',
        'dominio': 'Pix (Res. 603)', 'servico': 'pix', 'resumo': 'Valida destinatário e elegibilidade Pix-Crédito (24h)',
        'canais': ['APP_MOBILE'], 'chama_endpoints': [],
        'tabelas_leitura': ['chaves_pix', 'contas', 'clientes', 'consentimentos_ofertas', 'cartoes_credito'], 'tabelas_escrita': [],
    },
    {
        'id': 'POST /api/v1/pix/transferencias', 'metodo': 'POST', 'path': '/api/v1/pix/transferencias',
        'dominio': 'Pix (Res. 603)', 'servico': 'pix', 'resumo': 'Efetiva Pix com saldo ou cartão de crédito',
        'canais': ['APP_MOBILE'], 'chama_endpoints': ['POST /api/v1/pix/consultas'],
        'tabelas_leitura': ['contas', 'cartoes_credito', 'consentimentos_ofertas'],
        'tabelas_escrita': ['contas', 'transacoes', 'cartoes_credito', 'operacoes_pix_credito'],
    },
    {
        'id': 'GET /api/v1/clientes/{id_cliente}/pix-credito', 'metodo': 'GET', 'path': '/api/v1/clientes/{id_cliente}/pix-credito',
        'dominio': 'Pix (Res. 603)', 'servico': 'pix', 'resumo': 'Lista operações Pix no cartão de crédito',
        'canais': ['APP_MOBILE', 'AGENCIA_WEB'], 'chama_endpoints': [],
        'tabelas_leitura': ['operacoes_pix_credito', 'cartoes_credito'], 'tabelas_escrita': [],
    },
    {
        'id': 'POST /api/v1/pix/devolucoes', 'metodo': 'POST', 'path': '/api/v1/pix/devolucoes',
        'dominio': 'Pix (Res. 603)', 'servico': 'pix', 'resumo': 'Estorna Pix-Crédito via SPI e recompõe limite',
        'canais': ['APP_MOBILE'], 'chama_endpoints': ['POST /external/spi/v1/pix/devolucoes'],
        'tabelas_leitura': ['operacoes_pix_credito', 'contas', 'cartoes_credito'],
        'tabelas_escrita': ['operacoes_pix_credito', 'contas', 'transacoes', 'cartoes_credito'],
    },
    # Cartões & Empréstimos
    {
        'id': 'GET /api/v1/clientes/{id_cliente}/cartoes', 'metodo': 'GET', 'path': '/api/v1/clientes/{id_cliente}/cartoes',
        'dominio': 'Cartões & Empréstimos', 'servico': 'cartoes', 'resumo': 'Cartões de crédito e limites',
        'canais': ['APP_MOBILE', 'AGENCIA_WEB'], 'chama_endpoints': [],
        'tabelas_leitura': ['cartoes_credito'], 'tabelas_escrita': [],
    },
    {
        'id': 'GET /api/v1/modalidades-emprestimo', 'metodo': 'GET', 'path': '/api/v1/modalidades-emprestimo',
        'dominio': 'Cartões & Empréstimos', 'servico': 'emprestimos', 'resumo': 'Catálogo de modalidades habilitadas',
        'canais': ['APP_MOBILE'], 'chama_endpoints': [],
        'tabelas_leitura': ['modalidades_emprestimo'], 'tabelas_escrita': [],
    },
    {
        'id': 'GET /api/v1/clientes/{id_cliente}/modalidades-emprestimo/{codigo}/elegibilidade',
        'metodo': 'GET', 'path': '/api/v1/clientes/{id_cliente}/modalidades-emprestimo/{codigo}/elegibilidade',
        'dominio': 'Cartões & Empréstimos', 'servico': 'emprestimos', 'resumo': 'Verifica elegibilidade sob demanda por modalidade',
        'canais': ['APP_MOBILE'],
        'chama_endpoints': [
            'GET /api/v1/clientes/{id_cliente}/fgts',
            'GET /api/v1/clientes/{id_cliente}/dados-profissionais',
            'GET /api/v1/clientes/{id_cliente}/restituicao-ir',
        ],
        'tabelas_leitura': ['modalidades_emprestimo', 'autorizacoes_servicos_externos'], 'tabelas_escrita': [],
    },
    {
        'id': 'GET /api/v1/clientes/{id_cliente}/emprestimos', 'metodo': 'GET', 'path': '/api/v1/clientes/{id_cliente}/emprestimos',
        'dominio': 'Cartões & Empréstimos', 'servico': 'emprestimos', 'resumo': 'Contratos de empréstimo do cliente',
        'canais': ['APP_MOBILE', 'AGENCIA_WEB'], 'chama_endpoints': [],
        'tabelas_leitura': ['emprestimos', 'parcelas_emprestimo'], 'tabelas_escrita': [],
    },
    {
        'id': 'GET /api/v1/emprestimos/{id_emprestimo}/parcelas', 'metodo': 'GET', 'path': '/api/v1/emprestimos/{id_emprestimo}/parcelas',
        'dominio': 'Cartões & Empréstimos', 'servico': 'emprestimos', 'resumo': 'Cronograma de parcelas do contrato',
        'canais': ['APP_MOBILE'], 'chama_endpoints': [],
        'tabelas_leitura': ['emprestimos', 'parcelas_emprestimo'], 'tabelas_escrita': [],
    },
    {
        'id': 'GET /api/v1/clientes/{id_cliente}/fgts', 'metodo': 'GET', 'path': '/api/v1/clientes/{id_cliente}/fgts',
        'dominio': 'Cartões & Empréstimos', 'servico': 'clientes', 'resumo': 'Proxy autorizado de saldo FGTS na Caixa',
        'canais': ['APP_MOBILE'], 'chama_endpoints': ['GET /external/caixa/v1/fgts/{id_cliente}'],
        'tabelas_leitura': ['autorizacoes_servicos_externos'], 'tabelas_escrita': [],
    },
    {
        'id': 'GET /api/v1/clientes/{id_cliente}/restituicao-ir', 'metodo': 'GET', 'path': '/api/v1/clientes/{id_cliente}/restituicao-ir',
        'dominio': 'Cartões & Empréstimos', 'servico': 'clientes', 'resumo': 'Proxy autorizado de restituição IR na Receita',
        'canais': ['APP_MOBILE'], 'chama_endpoints': ['GET /external/receita/v1/irpf/{id_cliente}'],
        'tabelas_leitura': ['autorizacoes_servicos_externos'], 'tabelas_escrita': [],
    },
    {
        'id': 'POST /api/v1/clientes/{id_cliente}/saque-fgts/simular', 'metodo': 'POST', 'path': '/api/v1/clientes/{id_cliente}/saque-fgts/simular',
        'dominio': 'Cartões & Empréstimos', 'servico': 'emprestimos', 'resumo': 'Simula Saque FGTS integrado à Caixa e Painel 601',
        'canais': ['APP_MOBILE'],
        'chama_endpoints': [
            'GET /api/v1/clientes/{id_cliente}/fgts',
            'GET /api/v1/capacidades/painel-dividas/{id_cliente}',
        ],
        'tabelas_leitura': ['autorizacoes_servicos_externos'], 'tabelas_escrita': [],
    },
    {
        'id': 'POST /api/v1/clientes/{id_cliente}/saque-fgts/contratar', 'metodo': 'POST', 'path': '/api/v1/clientes/{id_cliente}/saque-fgts/contratar',
        'dominio': 'Cartões & Empréstimos', 'servico': 'emprestimos', 'resumo': 'Bloqueia FGTS na Caixa e efetiva contrato atomicamente',
        'canais': ['APP_MOBILE'],
        'chama_endpoints': [
            'GET /api/v1/clientes/{id_cliente}/fgts',
            'GET /api/v1/capacidades/painel-dividas/{id_cliente}',
            'POST /external/caixa/v1/fgts/{id_cliente}/bloquear',
        ],
        'tabelas_leitura': ['contas', 'autorizacoes_servicos_externos'],
        'tabelas_escrita': ['emprestimos', 'parcelas_emprestimo', 'contas', 'transacoes'],
    },
    {
        'id': 'POST /api/v1/clientes/{id_cliente}/financiamento-veiculos/simular', 'metodo': 'POST', 'path': '/api/v1/clientes/{id_cliente}/financiamento-veiculos/simular',
        'dominio': 'Cartões & Empréstimos', 'servico': 'emprestimos', 'resumo': 'Simula Veículos/Bens (LTV 80%) com Painel 601',
        'canais': ['APP_MOBILE'],
        'chama_endpoints': ['GET /api/v1/capacidades/painel-dividas/{id_cliente}'],
        'tabelas_leitura': ['dados_profissionais'], 'tabelas_escrita': [],
    },
    {
        'id': 'POST /api/v1/clientes/{id_cliente}/financiamento-veiculos/contratar', 'metodo': 'POST', 'path': '/api/v1/clientes/{id_cliente}/financiamento-veiculos/contratar',
        'dominio': 'Cartões & Empréstimos', 'servico': 'emprestimos', 'resumo': 'Efetiva financiamento com trava prudencial 601',
        'canais': ['APP_MOBILE'],
        'chama_endpoints': ['GET /api/v1/capacidades/painel-dividas/{id_cliente}'],
        'tabelas_leitura': ['contas', 'dados_profissionais'],
        'tabelas_escrita': ['emprestimos', 'parcelas_emprestimo', 'contas', 'transacoes'],
    },
    # Painel de Dívidas (Res. 601)
    {
        'id': 'GET /api/v1/capacidades/painel-dividas/{id_cliente}', 'metodo': 'GET', 'path': '/api/v1/capacidades/painel-dividas/{id_cliente}',
        'dominio': 'Painel de Dívidas (Res. 601)', 'servico': 'painel_dividas', 'resumo': 'Pipeline Medallion Bronze → Silver → Gold + 5 anos',
        'canais': ['APP_MOBILE', 'AGENCIA_WEB'],
        'chama_endpoints': [
            'GET /external/open-finance/v1/obrigacoes/{id_cliente}',
            'GET /external/scr/v1/carteira/{id_cliente}',
        ],
        'tabelas_leitura': ['autorizacoes_servicos_externos', 'dados_profissionais', 'emprestimos', 'parcelas_emprestimo', 'cartoes_credito'],
        'tabelas_escrita': ['datalake_bronze_raw', 'datalake_silver_dividas', 'semantic_painel_dividas', 'evidencias_painel_dividas'],
    },
    {
        'id': 'GET /api/v1/capacidades/painel-dividas/{id_cliente}/evolucao', 'metodo': 'GET', 'path': '/api/v1/capacidades/painel-dividas/{id_cliente}/evolucao',
        'dominio': 'Painel de Dívidas (Res. 601)', 'servico': 'painel_dividas', 'resumo': 'Série histórica de evolução de dívidas e renda',
        'canais': ['APP_MOBILE'],
        'chama_endpoints': [
            'GET /external/open-finance/v1/obrigacoes/{id_cliente}',
            'GET /external/scr/v1/carteira/{id_cliente}',
        ],
        'tabelas_leitura': ['semantic_painel_dividas', 'datalake_silver_dividas', 'dados_profissionais'],
        'tabelas_escrita': ['evidencias_painel_dividas'],
    },
    {
        'id': 'POST /api/v1/capacidades/painel-dividas/{id_cliente}/simular', 'metodo': 'POST', 'path': '/api/v1/capacidades/painel-dividas/{id_cliente}/simular',
        'dominio': 'Painel de Dívidas (Res. 601)', 'servico': 'painel_dividas', 'resumo': 'Simulação prospectiva de comprometimento futuro',
        'canais': ['APP_MOBILE', 'AGENCIA_WEB'],
        'chama_endpoints': [
            'GET /external/open-finance/v1/obrigacoes/{id_cliente}',
            'GET /external/scr/v1/carteira/{id_cliente}',
        ],
        'tabelas_leitura': ['semantic_painel_dividas', 'datalake_silver_dividas', 'dados_profissionais'],
        'tabelas_escrita': ['evidencias_painel_dividas'],
    },
    # Preferências, Autorizações & Ofertas (Res. 602/603)
    {
        'id': 'GET /api/v1/clientes/{id_cliente}/preferencias-ofertas', 'metodo': 'GET', 'path': '/api/v1/clientes/{id_cliente}/preferencias-ofertas',
        'dominio': 'Consentimento & Ofertas (602/603)', 'servico': 'preferencias', 'resumo': 'Consulta opt-in individual (602 e Pix 603)',
        'canais': ['APP_MOBILE', 'AGENCIA_WEB'], 'chama_endpoints': [],
        'tabelas_leitura': ['consentimentos_ofertas'], 'tabelas_escrita': [],
    },
    {
        'id': 'POST /api/v1/clientes/{id_cliente}/preferencias-ofertas', 'metodo': 'POST', 'path': '/api/v1/clientes/{id_cliente}/preferencias-ofertas',
        'dominio': 'Consentimento & Ofertas (602/603)', 'servico': 'preferencias', 'resumo': 'Grava escolhas de ofertas (append-only 5 anos)',
        'canais': ['APP_MOBILE'], 'chama_endpoints': [],
        'tabelas_leitura': ['consentimentos_ofertas'], 'tabelas_escrita': ['consentimentos_ofertas'],
    },
    {
        'id': 'GET /api/v1/clientes/{id_cliente}/autorizacoes-externas', 'metodo': 'GET', 'path': '/api/v1/clientes/{id_cliente}/autorizacoes-externas',
        'dominio': 'Consentimento & Ofertas (602/603)', 'servico': 'autorizacoes', 'resumo': 'Lista autorizações externas ativas e histórico',
        'canais': ['APP_MOBILE', 'AGENCIA_WEB'], 'chama_endpoints': [],
        'tabelas_leitura': ['autorizacoes_servicos_externos'], 'tabelas_escrita': [],
    },
    {
        'id': 'POST /api/v1/clientes/{id_cliente}/autorizacoes-externas', 'metodo': 'POST', 'path': '/api/v1/clientes/{id_cliente}/autorizacoes-externas',
        'dominio': 'Consentimento & Ofertas (602/603)', 'servico': 'autorizacoes', 'resumo': 'Concede autorização externa (5 anos)',
        'canais': ['APP_MOBILE'], 'chama_endpoints': [],
        'tabelas_leitura': ['autorizacoes_servicos_externos'], 'tabelas_escrita': ['autorizacoes_servicos_externos'],
    },
    {
        'id': 'POST /api/v1/clientes/{id_cliente}/autorizacoes-externas/{servico_externo}/revogar',
        'metodo': 'POST', 'path': '/api/v1/clientes/{id_cliente}/autorizacoes-externas/{servico_externo}/revogar',
        'dominio': 'Consentimento & Ofertas (602/603)', 'servico': 'autorizacoes', 'resumo': 'Revoga autorização externa (append-only)',
        'canais': ['APP_MOBILE'], 'chama_endpoints': [],
        'tabelas_leitura': ['autorizacoes_servicos_externos'], 'tabelas_escrita': ['autorizacoes_servicos_externos'],
    },
    {
        'id': 'POST /api/v1/capacidades/suitability/{id_cliente}/avaliar', 'metodo': 'POST', 'path': '/api/v1/capacidades/suitability/{id_cliente}/avaliar',
        'dominio': 'Consentimento & Ofertas (602/603)', 'servico': 'suitability', 'resumo': 'Avalia aderência/fit do produto e vulnerabilidade',
        'canais': ['APP_MOBILE', 'AGENCIA_WEB'], 'chama_endpoints': [],
        'tabelas_leitura': ['clientes', 'dados_profissionais', 'contas'], 'tabelas_escrita': [],
    },
    {
        'id': 'POST /api/v1/ofertas/disparar', 'metodo': 'POST', 'path': '/api/v1/ofertas/disparar',
        'dominio': 'Consentimento & Ofertas (602/603)', 'servico': 'ofertas', 'resumo': 'Orquestra Opt-in + Painel 601 + Suitability e audita 5a',
        'canais': ['APP_MOBILE', 'AGENCIA_WEB'],
        'chama_endpoints': [
            'GET /api/v1/clientes/{id_cliente}/preferencias-ofertas',
            'GET /api/v1/capacidades/painel-dividas/{id_cliente}',
            'POST /api/v1/capacidades/suitability/{id_cliente}/avaliar',
        ],
        'tabelas_leitura': ['clientes'],
        'tabelas_escrita': ['evidencias_ofertas_disparadas', 'notificacoes_ofertas'],
    },
    {
        'id': 'GET /api/v1/clientes/{id_cliente}/notificacoes-ofertas', 'metodo': 'GET', 'path': '/api/v1/clientes/{id_cliente}/notificacoes-ofertas',
        'dominio': 'Consentimento & Ofertas (602/603)', 'servico': 'notificacoes', 'resumo': 'Lê sino de ofertas entregues no app',
        'canais': ['APP_MOBILE'], 'chama_endpoints': [],
        'tabelas_leitura': ['notificacoes_ofertas'], 'tabelas_escrita': ['notificacoes_ofertas'],
    },
    {
        'id': 'GET /api/v1/ofertas/auditoria', 'metodo': 'GET', 'path': '/api/v1/ofertas/auditoria',
        'dominio': 'Consentimento & Ofertas (602/603)', 'servico': 'ofertas', 'resumo': 'Log imutável de 5 anos de ofertas disparadas',
        'canais': ['APP_MOBILE', 'AGENCIA_WEB'], 'chama_endpoints': [],
        'tabelas_leitura': ['evidencias_ofertas_disparadas', 'clientes'], 'tabelas_escrita': [],
    },
]

EXTERNAL_ENDPOINTS = [
    {
        'id': 'GET /external/caixa/v1/fgts/{id_cliente}', 'metodo': 'GET', 'path': '/external/caixa/v1/fgts/{id_cliente}',
        'entidade': 'Caixa · FGTS', 'servico': 'externa_caixa', 'resumo': 'Consulta saldo e Saque-Aniversário FGTS',
        'tabelas_leitura': ['saldos_fgts'], 'tabelas_escrita': [],
    },
    {
        'id': 'POST /external/caixa/v1/fgts/{id_cliente}/bloquear', 'metodo': 'POST', 'path': '/external/caixa/v1/fgts/{id_cliente}/bloquear',
        'entidade': 'Caixa · FGTS', 'servico': 'externa_caixa', 'resumo': 'Bloqueia saldo FGTS como garantia do saque',
        'tabelas_leitura': ['saldos_fgts'], 'tabelas_escrita': ['saldos_fgts'],
    },
    {
        'id': 'GET /external/receita/v1/irpf/{id_cliente}', 'metodo': 'GET', 'path': '/external/receita/v1/irpf/{id_cliente}',
        'entidade': 'Receita Federal · IRPF', 'servico': 'externa_receita', 'resumo': 'Consulta lote e valor da restituição IR',
        'tabelas_leitura': ['restituicoes_ir'], 'tabelas_escrita': [],
    },
    {
        'id': 'GET /external/open-finance/v1/obrigacoes/{id_cliente}', 'metodo': 'GET', 'path': '/external/open-finance/v1/obrigacoes/{id_cliente}',
        'entidade': 'Open Finance · Bacen', 'servico': 'externa_open_finance', 'resumo': 'Obrigações financeiras externas posição hoje',
        'tabelas_leitura': ['obrigacoes_open_finance'], 'tabelas_escrita': [],
    },
    {
        'id': 'GET /external/scr/v1/carteira/{id_cliente}', 'metodo': 'GET', 'path': '/external/scr/v1/carteira/{id_cliente}',
        'entidade': 'SCR · Bacen', 'servico': 'externa_scr', 'resumo': 'Carteira de crédito SCR (fechamento mês anterior)',
        'tabelas_leitura': ['carteira_scr'], 'tabelas_escrita': [],
    },
    {
        'id': 'POST /external/spi/v1/pix/devolucoes', 'metodo': 'POST', 'path': '/external/spi/v1/pix/devolucoes',
        'entidade': 'SPI · Bacen', 'servico': 'externa_spi', 'resumo': 'Liquida devolução/estorno Pix no SPI',
        'tabelas_leitura': ['operacoes_pix_credito'], 'tabelas_escrita': [],
    },
]


def build_topology():
    grouped_tables = {t for g in DB_GROUPS for t in g['tabelas']}
    missing = sorted(ALL_TABLES - grouped_tables)
    groups = [dict(g) for g in DB_GROUPS]
    if missing:
        groups.append({'id': 'OUTRAS', 'nome': 'Outras Tabelas', 'cor': '#475569', 'tabelas': missing})
    return {
        'versao': 'TOPOLOGIA_V1',
        'canais': CHANNELS,
        'endpoints_internos': INTERNAL_ENDPOINTS,
        'endpoints_externos': EXTERNAL_ENDPOINTS,
        'camadas_banco': groups,
        'totais': {
            'endpoints_internos': len(INTERNAL_ENDPOINTS),
            'endpoints_externos': len(EXTERNAL_ENDPOINTS),
            'tabelas_banco': len(ALL_TABLES),
        },
    }
