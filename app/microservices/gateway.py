"""Front + API Gateway BFF + Coletor Central de Trace Distribuído (Porta 8000)."""

from __future__ import annotations

import asyncio
import os
from contextlib import asynccontextmanager
from typing import Annotated

import httpx2 as httpx
from fastapi import FastAPI, Query, Request
from fastapi.openapi.docs import get_swagger_ui_html
from starlette.middleware.gzip import GZipMiddleware
from starlette.responses import JSONResponse, Response

from app import models as m
from app.microservices.common import (
    DemoClock,
    DistributedTrace,
    ms_response,
    register_error_handlers,
)
from app.operations import require
from app.web.rendering import render_page


def route_target(path: str) -> str:
    """Resolve o Squad dono da rota para roteamento real via HTTP."""
    if '/preferencias-ofertas' in path or '/autorizacoes-externas' in path:
        return 'squad1'
    if path.startswith('/api/v1/capacidades/suitability/'):
        return 'squad2'
    if (
        path.startswith('/api/v1/capacidades/painel-dividas/')
        or path.startswith('/external/open-finance/')
        or path.startswith('/external/scr/')
    ):
        return 'squad3'
    if (
        path.startswith('/api/v1/ofertas/')
        or '/notificacoes-ofertas' in path
    ):
        return 'squad4'
    return 'squad5'


def _convert_openapi_303(value):
    if isinstance(value, list):
        return [_convert_openapi_303(v) for v in value]
    if not isinstance(value, dict):
        return value
    value = {k: _convert_openapi_303(v) for k, v in value.items()}
    for boundary, base in [('exclusiveMinimum', 'minimum'), ('exclusiveMaximum', 'maximum')]:
        if boundary in value and type(value[boundary]) is not bool:
            value[base] = value[boundary]
            value[boundary] = True
    if 'const' in value:
        value['enum'] = [value.pop('const')]
    if 'anyOf' in value:
        alternatives = [v for v in value['anyOf'] if v.get('type') != 'null']
        if len(alternatives) != len(value['anyOf']):
            value.pop('anyOf')
            value['nullable'] = True
            if len(alternatives) == 1:
                value.update(alternatives[0])
            else:
                value['anyOf'] = alternatives
    return value


def create_app(
    *,
    port: int = 8000,
    squad1_url: str | None = None,
    squad2_url: str | None = None,
    squad3_url: str | None = None,
    squad4_url: str | None = None,
    squad5_url: str | None = None,
    trace_collector: DistributedTrace | None = None,
) -> FastAPI:
    urls = {
        'squad1': (squad1_url or os.getenv('SQUAD1_URL', 'http://127.0.0.1:8001')).rstrip('/'),
        'squad2': (squad2_url or os.getenv('SQUAD2_URL', 'http://127.0.0.1:8002')).rstrip('/'),
        'squad3': (squad3_url or os.getenv('SQUAD3_URL', 'http://127.0.0.1:8003')).rstrip('/'),
        'squad4': (squad4_url or os.getenv('SQUAD4_URL', 'http://127.0.0.1:8004')).rstrip('/'),
        'squad5': (squad5_url or os.getenv('SQUAD5_URL', 'http://127.0.0.1:8005')).rstrip('/'),
    }
    trace = trace_collector or DistributedTrace()
    clock = DemoClock()
    client_holder: dict[str, httpx.AsyncClient] = {}
    openapi_cache: dict[str, dict | None] = {'schema': None}

    @asynccontextmanager
    async def lifespan(_app: FastAPI):
        async with httpx.AsyncClient(timeout=10.0, trust_env=False) as client:
            client_holder['client'] = client
            yield

    app = FastAPI(
        title='Banestes • Simulador Completo em Microsserviços (6 FastAPIs)',
        version='2.0.0',
        docs_url=None,
        redoc_url=None,
        openapi_url=None,
        lifespan=lifespan,
        max_body_size=1_048_576,
    )
    app.state.squad_label = 'Front / Gateway BFF'
    app.state.port = port
    app.state.db_name = None
    app.state.trace = trace
    app.state.clock = clock
    app.state.urls = urls
    app.add_middleware(GZipMiddleware, minimum_size=1000)

    @app.middleware('http')
    async def stamp_context(request: Request, call_next):
        from time import perf_counter
        from uuid import uuid4
        from app.http import identifier

        request.state.started = perf_counter()
        request.state.call = str(uuid4())
        request.state.correlation = identifier(request.headers.get('X-Correlation-ID'))
        request.state.interaction = identifier(request.headers.get('X-Interacao-ID'))
        parent = request.headers.get('X-Parent-Call-ID')
        request.state.parent = identifier(parent) if parent else None
        return await call_next(request)

    register_error_handlers(app)

    @app.get('/', include_in_schema=False)
    def index():
        return render_page()

    @app.get('/docs', include_in_schema=False)
    def docs():
        return get_swagger_ui_html(openapi_url='openapi.json', title=app.title)

    @app.get('/openapi.json', include_in_schema=False)
    async def unified_openapi():
        if openapi_cache['schema'] is not None:
            return JSONResponse(openapi_cache['schema'])
        client = client_holder['client']
        merged_paths: dict = {}
        merged_schemas: dict = {}
        for key in ('squad1', 'squad2', 'squad3', 'squad4', 'squad5'):
            try:
                res = await client.get(f"{urls[key]}/openapi.json")
                if res.status_code == 200:
                    doc = res.json()
                    for path, ops in doc.get('paths', {}).items():
                        if path.startswith('/api/v1/') or path.startswith('/external/'):
                            merged_paths[path] = ops
                    merged_schemas.update(doc.get('components', {}).get('schemas', {}))
            except Exception:
                continue
        for tech_path, method_name, summary in (
            ('/api/v1/saude', 'get', 'Saúde do gateway e dos 5 squads'),
            ('/api/v1/demo/relogio', 'get', 'Relógio demonstrativo sincronizado'),
            ('/api/v1/demo/relogio/avancar', 'post', 'Avança o relógio demonstrativo nos 5 squads'),
            ('/api/v1/demo/reset', 'post', 'Reinicia de forma sincronizada os 5 bancos SQLite'),
            ('/api/v1/observabilidade/interacoes/{interacao_id}/chamadas', 'get', 'Trace distribuído de chamadas entre portas'),
        ):
            merged_paths[tech_path] = {method_name: {'summary': summary, 'responses': {'200': {'description': 'OK'}}}}
        schema = _convert_openapi_303({
            'openapi': '3.0.3',
            'info': {'title': app.title, 'version': app.version},
            'paths': merged_paths,
            'components': {'schemas': merged_schemas},
        })
        openapi_cache['schema'] = schema
        return JSONResponse(schema)

    @app.post('/internal/trace/events', include_in_schema=False)
    async def ingest_trace_event(request: Request):
        body = await request.json()
        if body.get('fase') == 'begin':
            trace.ingest_begin(body['evento'])
        elif body.get('fase') == 'finish':
            trace.ingest_finish(body['call_id'], body['status_http'], body.get('payload'), body['duracao_ms'])
        return {'ok': True}

    @app.get('/api/v1/saude')
    async def health(request: Request):
        client = client_holder['client']
        servicos = [{'id': 'gateway', 'squad': 'Front / Gateway BFF', 'porta': port, 'banco_sqlite': None, 'tabelas': [], 'status': 'ok'}]
        for key in ('squad1', 'squad2', 'squad3', 'squad4', 'squad5'):
            try:
                res = await client.get(f"{urls[key]}/saude")
                servicos.append(res.json())
            except Exception as exc:
                servicos.append({'id': key, 'squad': key, 'porta': urls[key], 'banco_sqlite': None, 'tabelas': [], 'status': f'erro: {exc}'})
        all_ok = all(s.get('status') == 'ok' for s in servicos)
        return ms_response(
            request,
            {'status': 'ok' if all_ok else 'degradado', 'versao': '1.0', 'modo': 'MICROSSERVICOS', 'porta_gateway': port, 'servicos': servicos},
            200 if all_ok else 503,
        )

    @app.get('/api/v1/demo/relogio')
    def demo_clock(request: Request):
        return ms_response(request, clock.snapshot())

    @app.post('/api/v1/demo/relogio/avancar')
    async def advance_demo_clock(request: Request, body: m.AdvanceClockInput):
        client = client_holder['client']
        payload = body.model_dump()
        await asyncio.gather(*(client.post(f"{urls[k]}/internal/demo/relogio/avancar", json=payload) for k in ('squad1', 'squad2', 'squad3', 'squad4', 'squad5')))
        return ms_response(request, clock.advance(body.horas))

    @app.post('/api/v1/demo/reset')
    async def reset(request: Request, body: m.Reset):
        require(body.confirmar, 422, 'CONFIRMACAO_NECESSARIA', 'Confirme o reinício da demonstração.')
        client = client_holder['client']
        await asyncio.gather(*(client.post(f"{urls[k]}/internal/demo/reset") for k in ('squad1', 'squad2', 'squad3', 'squad4', 'squad5')))
        clock.reset()
        trace.clear()
        return ms_response(request, {'reiniciado': True, 'relogio': clock.snapshot()})

    @app.get('/api/v1/observabilidade/interacoes/{interacao_id}/chamadas')
    def read_trace(request: Request, interacao_id: str, apos_cursor: Annotated[int, Query(ge=0)] = 0):
        return ms_response(request, trace.read(interacao_id, apos_cursor))

    async def _proxy(request: Request):
        path = request.url.path.removeprefix(request.scope.get('root_path', ''))
        query = f'?{request.url.query}' if request.url.query else ''
        target = route_target(path)
        dest_url = f"{urls[target]}{path}{query}"
        forward_headers = {}
        for h in ('content-type', 'x-cliente-id', 'x-correlation-id', 'x-interacao-id', 'x-parent-call-id', 'x-servico-origem', 'x-demo-technical', 'x-forwarded-for', 'user-agent'):
            if h in request.headers:
                forward_headers[h] = request.headers[h]
        forward_headers.setdefault('x-correlation-id', request.state.correlation)
        forward_headers.setdefault('x-interacao-id', request.state.interaction)
        body_bytes = await request.body()
        try:
            res = await client_holder['client'].request(
                request.method,
                dest_url,
                headers=forward_headers,
                content=body_bytes if body_bytes else None,
            )
        except httpx.HTTPError:
            return ms_response(request, status=503, error={'codigo': 'DEPENDENCIA_INDISPONIVEL', 'mensagem': f'O serviço {target} não respondeu.'})
        out_headers = {}
        for h in ('cache-control', 'x-call-id', 'x-correlation-id'):
            if h in res.headers:
                out_headers[h] = res.headers[h]
        out_headers.setdefault('Cache-Control', 'no-store')
        return Response(
            content=res.content,
            status_code=res.status_code,
            headers=out_headers,
            media_type=res.headers.get('content-type', 'application/json'),
        )

    @app.api_route('/api/v1/{rest:path}', methods=['GET', 'POST', 'PUT', 'PATCH', 'DELETE'], include_in_schema=False)
    async def proxy_api(request: Request, rest: str):
        return await _proxy(request)

    @app.api_route('/external/{rest:path}', methods=['GET', 'POST', 'PUT', 'PATCH', 'DELETE'], include_in_schema=False)
    async def proxy_external(request: Request, rest: str):
        return await _proxy(request)

    return app
