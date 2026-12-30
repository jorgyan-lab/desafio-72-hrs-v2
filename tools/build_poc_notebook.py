"""Gera o notebook Google Colab da PoC de Microsserviços (6 FastAPIs nas portas 8000..8005 + 5 SQLites)."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_NB = ROOT / 'colab' / 'poc_microsservicos_squads.ipynb'
REPO_URL = 'https://github.com/jorgyan-lab/desafio-72-hrs-v2.git'


def _md(text: str) -> dict:
    return {'cell_type': 'markdown', 'metadata': {}, 'source': [line + '\n' for line in text.strip().splitlines()]}


def _code(text: str) -> dict:
    return {'cell_type': 'code', 'execution_count': None, 'metadata': {}, 'outputs': [], 'source': [line + '\n' for line in text.strip().splitlines()]}


def build_notebook(out_path: Path = OUT_NB) -> Path:
    cells = [
        _md("""
# PoC Arquitetural — 5 Microsserviços por Squad + Front/Gateway no Google Colab

Esta PoC **isolada** demonstra **1 App FastAPI por Squad**, cada um rodando em **sua própria porta** e com **seu próprio banco SQLite** (*Database-per-Service*), tudo na **mesma sessão do Google Colab**:

- **`:8000`** — Front + Gateway BFF (única porta exposta ao navegador / Cloudflare)
- **`:8001`** — Squad 1 · Consentimento (`squad1_consentimento.db`)
- **`:8002`** — Squad 2 · Suitability (`squad2_suitability.db`)
- **`:8003`** — Squad 3 · Painel de Dívidas 601 (`squad3_painel.db`)
- **`:8004`** — Squad 4 · Orquestrador de Ofertas 602 (`squad4_ofertas.db`) → chama `:8001`, `:8003` e `:8002` via HTTP real
- **`:8005`** — Squad 5 · Contratos e Devolução SPI (`squad5_contratos.db`) → chama `:8003` via HTTP real
"""),
        _code(f"""
# Célula 1 — Clonar repositório e instalar dependências do projeto
import os, subprocess, sys
from pathlib import Path

REPO_DIR = Path('/content/desafio-72-hrs-v2')
if REPO_DIR.exists():
    subprocess.run(['git', '-C', str(REPO_DIR), 'pull', '--ff-only'], check=True)
else:
    subprocess.run(['git', 'clone', '{REPO_URL}', str(REPO_DIR)], check=True)

os.chdir(REPO_DIR)
subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '-r', 'requirements.txt'], check=True)
print('Repositório pronto em:', REPO_DIR)
"""),
        _code("""
# Célula 2 — Subir os 6 FastAPIs nas portas 8000..8005 (com 5 bancos SQLite separados)
from pathlib import Path
from poc_microsservicos.runner import MicroservicesCluster

if 'POC_CLUSTER' in globals() and POC_CLUSTER is not None:
    POC_CLUSTER.stop()

POC_CLUSTER = MicroservicesCluster(db_dir=Path('/content/poc_dbs'), base_port=8000)
servicos = POC_CLUSTER.start()

print('6 servidores FastAPI prontos na mesma VM do Colab:')
for nome, svc in servicos.items():
    banco = svc.db_path.name if svc.db_path else 'stateless (Front/Gateway)'
    print(f'  - {nome:8s} -> {svc.url}  |  DB: {banco}')
"""),
        _code("""
# Célula 3 — Abrir o Front/Gateway (porta 8000) direto na janela do Colab
from google.colab import output
output.serve_kernel_port_as_window(8000)
print('Abra o link acima para testar a orquestração ao vivo entre as portas 8000..8005!')
"""),
        _code("""
# Célula 4 (Opcional) — Gerar URL pública temporária via Cloudflare Tunnel (somente porta 8000)
from tools.colab_runtime import iniciar_tunel_cloudflare

if 'POC_TUNNEL' in globals() and POC_TUNNEL is not None:
    POC_TUNNEL.terminate()

POC_TUNNEL, url_publica = iniciar_tunel_cloudflare(porta=8000)
print('URL PÚBLICA DA POC (Front + Gateway :8000):', url_publica)
print('Swagger do Gateway:', f'{url_publica}/docs')
"""),
    ]
    notebook = {
        'cells': cells,
        'metadata': {
            'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'},
            'language_info': {'name': 'python', 'version': '3.12'},
        },
        'nbformat': 4,
        'nbformat_minor': 5,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(notebook, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return out_path


if __name__ == '__main__':
    p = build_notebook()
    print('Notebook gerado:', p)
