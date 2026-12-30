"""Gera o notebook Google Colab do Simulador Completo Banestes em 6 FastAPIs (branch feat/microsservicos-squads)."""

from __future__ import annotations

import json
from pathlib import Path

cells = []


def add(kind: str, text: str) -> None:
    cell = dict(cell_type=kind, metadata={}, source=text.strip().splitlines(keepends=True))
    if kind == 'code':
        cell.update(execution_count=None, outputs=[])
    cells.append(cell)


add('markdown', '''
# Simulador Completo Banestes em Microsserviços — 6 Apps FastAPI + 5 SQLites por Squad
**Branch isolada `feat/microsservicos-squads`** · Dados 100% fictícios · Resoluções BCB nº 601, 602 e 603.

Este notebook sobe **toda a interface completa do Simulador Banestes** (**Smartphone Mobile + Agência Web 360º + Fluxo em tempo real + Raio-X da API + Chart.js + Log 5 anos + Relógio `+24h` + Reset**) rodando sobre **6 servidores FastAPI reais nas portas `8000..8005` com 5 bancos SQLite fisicamente separados** (*Database-per-Service*):

- **`:8000` Front / Gateway BFF** *(stateless)* — serve o Simulador completo, roteia via HTTP para os Squads e agrega o trace distribuído no **Fluxo em tempo real** e **Raio-X da API**
- **`:8001` Squad 1 (`squad1_consentimento.db`)** — Consentimentos de Ofertas (Res. 602/603) e Autorizações Externas
- **`:8002` Squad 2 (`squad2_suitability.db`)** — Suitability, vulnerabilidade e exceção de Renegociação sem dinheiro novo
- **`:8003` Squad 3 (`squad3_painel.db`)** — Painel de Dívidas (Res. 601), Open Finance, SCR e Medallion (`Bronze → Silver → Gold`)
- **`:8004` Squad 4 (`squad4_ofertas.db`)** — Orquestrador de Ofertas (`:8004 → :8001 + :8003 + :8002`), sino e log de 5 anos
- **`:8005` Squad 5 (`squad5_core_contratos.db`)** — Core Bancário, Pix/Pix-Crédito/SPI (Res. 603), Saque FGTS e Financiamento de Veículos/Bens

Clique em **Ambiente de execução → Executar tudo** e mantenha esta aba aberta durante a apresentação.
''')

add('code', '''
# CÉLULA 1 — Clonar a branch feat/microsservicos-squads, instalar dependências e preparar Chart.js inline
from pathlib import Path
import subprocess, sys, os

if any(name == 'app' or name.startswith('app.') for name in sys.modules):
    raise RuntimeError('Use Ambiente de execução → Reiniciar sessão, depois Executar tudo.')
if sys.version_info < (3, 11):
    raise RuntimeError('Use um runtime com Python 3.11 ou superior.')

def executar(*comando):
    subprocess.run(comando, check=True)

REPO = 'https://github.com/jorgyan-lab/desafio-72-hrs-v2.git'
BRANCH = 'feat/microsservicos-squads'
PROJECT = Path('/content/desafio-72-hrs-v2-microsservicos')

if not (PROJECT / '.git').exists():
    executar('git', 'clone', '--branch', BRANCH, REPO, str(PROJECT))
else:
    executar('git', '-C', str(PROJECT), 'fetch', 'origin', BRANCH)
    executar('git', '-C', str(PROJECT), 'checkout', BRANCH)
    executar('git', '-C', str(PROJECT), 'pull', '--ff-only', 'origin', BRANCH)

os.chdir(PROJECT)
executar(sys.executable, '-m', 'pip', 'install', '-q', '-r', 'requirements.txt')
executar(sys.executable, 'tools/check_colab_dependencies.py')
executar(sys.executable, 'tools/fetch_vendor.py')
print('Branch ativa:', BRANCH, '· Commit:', subprocess.check_output(['git', 'rev-parse', '--short', 'HEAD'], text=True).strip())
''')

add('code', '''
# CÉLULA 2 — Subir os 6 FastAPIs (:8000..:8005) + 5 bancos SQLite isolados e validar saúde
import json, os, time
from urllib.request import urlopen
from app.microservices.cluster import BanestesMicroservicesCluster

CONFLUENCE_URL = "" #@param {type:"string"}
_confluence = CONFLUENCE_URL.strip()
if not _confluence:
    try:
        from google.colab import userdata
        _confluence = (userdata.get('BANESTES_CONFLUENCE_URL') or '').strip()
    except Exception:
        _confluence = ''
if _confluence:
    os.environ['BANESTES_CONFLUENCE_URL'] = _confluence
else:
    os.environ.pop('BANESTES_CONFLUENCE_URL', None)

if globals().get('banestes_ms_cluster'):
    banestes_ms_cluster.stop()

banestes_ms_cluster = BanestesMicroservicesCluster('/content/microsservicos', base_port=8000)
nodes = banestes_ms_cluster.start(gateway_host='0.0.0.0')

for _ in range(40):
    try:
        with urlopen('http://127.0.0.1:8000/api/v1/saude', timeout=2) as r:
            health = json.loads(r.read().decode('utf-8'))
            if health['dados']['status'] == 'ok':
                break
    except Exception:
        time.sleep(0.15)

print('Cluster completo pronto (6 FastAPIs + 5 bancos SQLite):')
for svc in health['dados']['servicos']:
    db_txt = svc['banco_sqlite'] or 'stateless (Front / Gateway BFF)'
    print(f"  - {svc['squad']:28s} -> :{svc['porta']}  ({db_txt})  [{svc['status']}]")
''')

add('code', '''
# CÉLULA 3 — Abrir o Simulador Completo Banestes (porta 8000) diretamente no Google Colab
from google.colab import output
output.serve_kernel_port_as_window(8000)
print('Simulador Banestes (6 FastAPIs) aberto no Colab! Confira Opções → Cluster (6 FastAPIs) e os selos Squad · :porta no Fluxo.')
''')

add('code', '''
# CÉLULA 4 (COMPARTILHAMENTO) — Gerar URL pública temporária via Cloudflare Tunnel (HTTP/2)
from tools.colab_runtime import iniciar_tunel_cloudflare

TUNEL_PUBLICO = True #@param {type:"boolean"}
if TUNEL_PUBLICO:
    if not globals().get('banestes_ms_tunnel') or banestes_ms_tunnel.poll() is not None:
        banestes_ms_tunnel, banestes_ms_url = iniciar_tunel_cloudflare(porta=8000, timeout=30)
    print('=' * 72)
    print('URL PÚBLICA DO SIMULADOR (6 FASTAPIS):', banestes_ms_url)
    print('OpenAPI Unificado (/docs):            ', f'{banestes_ms_url}/docs')
    print('=' * 72)
    print('Somente dados 100% fictícios. Mantenha esta aba do Colab ativa durante a apresentação.')
''')

notebook = dict(
    cells=cells,
    metadata=dict(
        colab={'provenance': []},
        kernelspec={'display_name': 'Python 3', 'name': 'python3'},
        language_info={'name': 'python'},
    ),
    nbformat=4,
    nbformat_minor=5,
)
destination = Path(__file__).resolve().parents[1] / 'colab/simulador_banestes_microsservicos.ipynb'
destination.parent.mkdir(exist_ok=True)
destination.write_text(json.dumps(notebook, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print('Notebook gerado em:', destination)
