"""Front + Gateway BFF da PoC de Microsserviços (Porta 8000).

Serve a interface web leve (100% inline, compatível com Google Colab e Cloudflare)
e orquestra chamadas HTTP reais para os 5 microsserviços independentes (:8001..:8005),
exibindo ao vivo qual porta e qual banco SQLite respondeu em cada salto.
"""

from __future__ import annotations

import os
from contextlib import asynccontextmanager
from time import perf_counter
from typing import Annotated
from uuid import uuid4

import httpx2 as httpx
from fastapi import FastAPI
from fastapi.responses import HTMLResponse, JSONResponse
from pydantic import BaseModel, ConfigDict, Field, StrictBool

from poc_microsservicos.common import CLIENTES_DEMO


class GatewayConsentInput(BaseModel):
    model_config = ConfigDict(extra='forbid')
    id_cliente: Annotated[int, Field(strict=True, gt=0)]
    tipo_oferta: str
    autorizada: StrictBool


class GatewayOfferInput(BaseModel):
    model_config = ConfigDict(extra='forbid')
    id_cliente: Annotated[int, Field(strict=True, gt=0)]
    tipo_oferta: str
    valor_dinheiro_novo: str = '0.00'
    canal: str = 'APP_BANESTES'


class GatewayContractInput(BaseModel):
    model_config = ConfigDict(extra='forbid')
    id_cliente: Annotated[int, Field(strict=True, gt=0)]
    modalidade: str
    valor_solicitado: str
    quantidade_parcelas: int
    ciente_condicoes: StrictBool = True


FRONT_HTML = """<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>PoC Microsserviços · 5 Squads + Front (Banestes BCB 601/602/603)</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:'Segoe UI',Arial,sans-serif;background:#f4f7fc;color:#0f214a}
header{background:linear-gradient(110deg,#0800ce,#0052e0);color:#fff;padding:16px 24px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px}
header h1{margin:0;font-size:20px}header small{opacity:.9}
main{max-width:1320px;margin:18px auto;padding:0 16px 40px;display:grid;gap:16px}
.cluster{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:10px}
.svc{background:#fff;border:1px solid #d4e0f7;border-radius:12px;padding:12px;box-shadow:0 2px 8px #081a4a0a}
.svc strong{display:block;font-size:13px;color:#0800ce}.svc small{display:block;font-size:11px;color:#4f6282;margin-top:4px}
.badge{display:inline-block;padding:2px 8px;border-radius:999px;font-size:11px;font-weight:700;background:#ddfaed;color:#066544;margin-top:6px}
.badge.err{background:#ffebe8;color:#9b2c24}.badge.warn{background:#fff3cd;color:#8a6000}
.grid{display:grid;grid-template-columns:1.1fr .9fr;gap:16px;align-items:start}
@media(max-width:960px){.grid{grid-template-columns:1fr}}
.card{background:#fff;border:1px solid #d4e0f7;border-radius:14px;padding:16px}
.card h2{margin:0 0 12px;font-size:16px;color:#0800ce}
.row{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:10px;align-items:center}
button{border:1px solid #b4c8f5;background:#fff;color:#0800ce;border-radius:9px;padding:8px 12px;font-size:12.5px;font-weight:700;cursor:pointer}
button:hover{background:#edf3ff}button.primary{background:#0052e0;color:#fff;border-color:#0052e0}button.primary:hover{background:#003fb0}
button.reneg{border-color:#00a86b;color:#006844;background:#effcf6}button.active{background:#0052e0;color:#fff;border-color:#0052e0}
.hop{border-left:4px solid #0052e0;background:#f7faff;border-radius:8px;padding:9px 11px;margin-bottom:8px;font-size:12px}
.hop strong{display:block;color:#0b1f54}.hop small{color:#4a5d7c}
pre{background:#091738;color:#eef4ff;padding:14px;border-radius:10px;overflow:auto;max-height:380px;font:12px/1.4 Consolas,monospace;margin:8px 0 0}
</style>
</head>
<body>
<header>
  <div><h1>PoC Microsserviços por Squad — 6 Apps FastAPI + 5 SQLites</h1><small>Front/Gateway (:8000) orquestrando Squad 1 (:8001) · Squad 2 (:8002) · Squad 3 (:8003) · Squad 4 (:8004) · Squad 5 (:8005)</small></div>
  <button onclick="loadStatus()">Atualizar saúde das portas</button>
</header>
<main>
  <section class="cluster" id="cluster"><div class="svc">Verificando portas 8001..8005…</div></section>
  <div class="grid">
    <section class="card">
      <h2>1. Escolha o cliente fictício e teste a orquestração entre portas</h2>
      <div class="row" id="clients">
        <button data-cid="1" class="active" onclick="pickClient(1)">Carlos Devedor (50% · Vulnerável)</button>
        <button data-cid="2" onclick="pickClient(2)">Mariana Boa Pagadora (10% · CLT Público)</button>
        <button data-cid="3" onclick="pickClient(3)">Pedro Poupador (4% · Reserva R$ 50k)</button>
      </div>
      <h3 style="font-size:13px;margin:12px 0 6px;color:#33486e">Squad 1 (:8001) — Gravar Consentimento em <code>squad1_consentimento.db</code></h3>
      <div class="row">
        <button onclick="sendConsent('CREDITO_PESSOAL',true)">Autorizar Crédito Pessoal</button>
        <button onclick="sendConsent('CREDITO_PESSOAL',false)">Revogar Crédito Pessoal</button>
        <button onclick="sendConsent('CONSIGNADO',true)">Autorizar Consignado</button>
      </div>
      <h3 style="font-size:13px;margin:12px 0 6px;color:#33486e">Squad 4 (:8004) — Orquestrador (:8004 → :8001 + :8003 + :8002)</h3>
      <div class="row">
        <button class="primary" onclick="sendOffer('CREDITO_PESSOAL','5000.00')">Disparar Crédito Pessoal</button>
        <button onclick="sendOffer('CONSIGNADO','5000.00')">Disparar Consignado</button>
        <button class="reneg" onclick="sendOffer('RENEGOCIACAO_SEM_DINHEIRO_NOVO','0.00')">Disparar Renegociação (sem dinheiro novo)</button>
      </div>
      <h3 style="font-size:13px;margin:12px 0 6px;color:#33486e">Squad 5 (:8005) — Contratar (:8005 → :8003 Painel 601)</h3>
      <div class="row">
        <button onclick="sendContract('FINANCIAMENTO_VEICULOS_BENS','24000.00',48)">Contratar Veículos/Bens (R$ 24 mil · 48x)</button>
        <button onclick="sendContract('SAQUE_FGTS','1000.00',2)">Contratar Saque FGTS (R$ 1 mil · 2x)</button>
      </div>
    </section>
    <section class="card">
      <h2>2. Rastro Real de Saltos HTTP entre Portas &amp; Bancos</h2>
      <div id="hops"><p style="font-size:12.5px;color:#52637d">Clique em qualquer ação à esquerda para ver as chamadas saltando entre as portas 8000..8005.</p></div>
      <pre id="json">{}</pre>
    </section>
  </div>
</main>
<script>
let cid=1;
function pickClient(id){cid=id;document.querySelectorAll('#clients button').forEach(b=>b.classList.toggle('active',Number(b.dataset.cid)===id));}
async function loadStatus(){
  const r=await fetch('api/gateway/status',{cache:'no-store'});const d=await r.json();
  document.getElementById('cluster').innerHTML=d.servicos.map(s=>`<div class="svc"><strong>${s.squad}</strong><small>Porta: <code>:${s.porta}</code> · Banco: <code>${s.banco||'stateless'}</code></small><span class="badge ${s.status==='ok'?'':'err'}">${s.status==='ok'?'ONLINE ✓':'OFFLINE'}</span></div>`).join('');
}
function renderResult(data){
  const hops=data.saltos_http||[];
  document.getElementById('hops').innerHTML=hops.map((h,i)=>`<div class="hop"><strong>#${i+1} ${h.origem} → ${h.destino}</strong><small>${h.metodo} ${h.url} · HTTP ${h.status_http} · ${h.duracao_ms} ms${h.banco_destino?' · DB: '+h.banco_destino:''}</small></div>`).join('')||'<p>Sem saltos.</p>';
  document.getElementById('json').textContent=JSON.stringify(data,null,2);
  loadStatus();
}
async function postGW(path,body){const r=await fetch(path,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});renderResult(await r.json());}
function sendConsent(tipo_oferta,autorizada){postGW('api/gateway/consentimento',{id_cliente:cid,tipo_oferta,autorizada});}
function sendOffer(tipo_oferta,valor_dinheiro_novo){postGW('api/gateway/oferta',{id_cliente:cid,tipo_oferta,valor_dinheiro_novo,canal:'APP_BANESTES'});}
function sendContract(modalidade,valor_solicitado,quantidade_parcelas){postGW('api/gateway/contrato',{id_cliente:cid,modalidade,valor_solicitado,quantidade_parcelas,ciente_condicoes:true});}
loadStatus();
</script>
</body>
</html>"""


def create_app(
    port: int = 8000,
    *,
    squad1_url: str | None = None,
    squad2_url: str | None = None,
    squad3_url: str | None = None,
    squad4_url: str | None = None,
    squad5_url: str | None = None,
) -> FastAPI:
    urls = {
        'squad1': (squad1_url or os.getenv('SQUAD1_URL', 'http://127.0.0.1:8001')).rstrip('/'),
        'squad2': (squad2_url or os.getenv('SQUAD2_URL', 'http://127.0.0.1:8002')).rstrip('/'),
        'squad3': (squad3_url or os.getenv('SQUAD3_URL', 'http://127.0.0.1:8003')).rstrip('/'),
        'squad4': (squad4_url or os.getenv('SQUAD4_URL', 'http://127.0.0.1:8004')).rstrip('/'),
        'squad5': (squad5_url or os.getenv('SQUAD5_URL', 'http://127.0.0.1:8005')).rstrip('/'),
    }
    http_client: dict[str, httpx.AsyncClient] = {}

    @asynccontextmanager
    async def lifespan(_app: FastAPI):
        async with httpx.AsyncClient(timeout=5.0, trust_env=False) as client:
            http_client['client'] = client
            yield

    app = FastAPI(title='Front + Gateway BFF · PoC Microsserviços (Porta 8000)', version='1.0.0', lifespan=lifespan, max_body_size=1_048_576)
    app.state.port = port
    app.state.urls = urls

    @app.get('/', include_in_schema=False)
    def index():
        return HTMLResponse(FRONT_HTML, headers={'Cache-Control': 'no-store'})

    @app.get('/api/gateway/status')
    async def gateway_status():
        client = http_client['client']
        servicos = [{'squad': 'Front / Gateway BFF', 'porta': port, 'banco': None, 'status': 'ok'}]
        for key in ('squad1', 'squad2', 'squad3', 'squad4', 'squad5'):
            try:
                r = await client.get(f"{urls[key]}/saude")
                servicos.append(r.json())
            except Exception as exc:
                servicos.append({'squad': key, 'porta': urls[key], 'banco': None, 'status': f'erro: {exc}'})
        return {'clientes': list(CLIENTES_DEMO.values()), 'servicos': servicos}

    @app.post('/api/gateway/consentimento')
    async def gateway_consent(body: GatewayConsentInput):
        corr = str(uuid4())
        url = f"{urls['squad1']}/api/v1/consentimentos/{body.id_cliente}"
        t0 = perf_counter()
        r = await http_client['client'].post(url, json={'tipo_oferta': body.tipo_oferta, 'autorizada': body.autorizada}, headers={'X-Correlation-ID': corr})
        ms = round((perf_counter() - t0) * 1000, 1)
        data = r.json()
        hop = {'origem': f'Front/Gateway (:{port})', 'destino': 'Squad 1 · Consentimento', 'metodo': 'POST', 'url': url, 'status_http': r.status_code, 'duracao_ms': ms, 'banco_destino': data.get('banco')}
        return JSONResponse({'correlation_id': corr, 'saltos_http': [hop], 'resultado': data}, status_code=r.status_code)

    @app.post('/api/gateway/oferta')
    async def gateway_offer(body: GatewayOfferInput):
        corr = str(uuid4())
        url = f"{urls['squad4']}/api/v1/ofertas/disparar"
        t0 = perf_counter()
        r = await http_client['client'].post(url, json=body.model_dump(), headers={'X-Correlation-ID': corr})
        ms = round((perf_counter() - t0) * 1000, 1)
        data = r.json()
        top_hop = {'origem': f'Front/Gateway (:{port})', 'destino': 'Squad 4 · Orquestrador 602', 'metodo': 'POST', 'url': url, 'status_http': r.status_code, 'duracao_ms': ms, 'banco_destino': data.get('banco')}
        all_hops = [top_hop, *data.get('saltos_http', [])]
        return JSONResponse({'correlation_id': corr, 'saltos_http': all_hops, 'resultado': data}, status_code=r.status_code)

    @app.post('/api/gateway/contrato')
    async def gateway_contract(body: GatewayContractInput):
        corr = str(uuid4())
        url = f"{urls['squad5']}/api/v1/contratos"
        t0 = perf_counter()
        r = await http_client['client'].post(url, json=body.model_dump(), headers={'X-Correlation-ID': corr})
        ms = round((perf_counter() - t0) * 1000, 1)
        data = r.json()
        top_hop = {'origem': f'Front/Gateway (:{port})', 'destino': 'Squad 5 · Contratos & SPI', 'metodo': 'POST', 'url': url, 'status_http': r.status_code, 'duracao_ms': ms, 'banco_destino': data.get('banco')}
        all_hops = [top_hop, *data.get('saltos_http', [])]
        return JSONResponse({'correlation_id': corr, 'saltos_http': all_hops, 'resultado': data}, status_code=r.status_code)

    return app
