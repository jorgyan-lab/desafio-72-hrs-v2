"""Infraestrutura compartilhada dos 6 serviços FastAPI: envelope, trace distribuído e HTTP entre portas."""

from __future__ import annotations

import json
import re
import sqlite3
import threading
from collections import OrderedDict
from datetime import timedelta
from time import perf_counter
from uuid import uuid4

import httpx2 as httpx
from fastapi.exceptions import RequestValidationError
from fastapi.routing import iter_route_contexts
from starlette.exceptions import HTTPException
from starlette.responses import JSONResponse, Response

from app.http import identifier, origin_info, safe_body, service
from app.operations import DEMO_BASE_TIME, BusinessError, require


class DemoClock:
    def __init__(self) -> None:
        self.offset_hours = 0

    def snapshot(self) -> dict:
        now = DEMO_BASE_TIME + timedelta(hours=self.offset_hours)
        return {
            'data_referencia': now.date().isoformat(),
            'agora_simulado': now.isoformat().replace('+00:00', 'Z'),
            'offset_horas': self.offset_hours,
        }

    def advance(self, horas: int = 24) -> dict:
        self.offset_hours += horas
        return self.snapshot()

    def reset(self) -> dict:
        self.offset_hours = 0
        return self.snapshot()


class DistributedTrace:
    """Coletor central thread-safe de eventos HTTP de todos os 5 Squads + APIs externas."""

    def __init__(self) -> None:
        self.lock = threading.RLock()
        self.interactions: OrderedDict[str, list[dict]] = OrderedDict()
        self.by_call: dict[str, dict] = {}
        self.sequence = 0

    def ingest_begin(self, event: dict) -> dict:
        with self.lock:
            interaction = event['interacao_id']
            if interaction not in self.interactions:
                self.interactions[interaction] = []
                if len(self.interactions) > 200:
                    _, dropped = self.interactions.popitem(last=False)
                    for item in dropped:
                        self.by_call.pop(item['call_id'], None)
            self.sequence += 1
            stored = {**event, 'ordem_inicio': self.sequence, 'cursor': self.sequence}
            self.interactions[interaction].append(stored)
            self.by_call[stored['call_id']] = stored
            return stored

    def ingest_finish(self, call_id: str, status: int, payload, duration_ms: float) -> None:
        with self.lock:
            stored = self.by_call.get(call_id)
            if not stored:
                return
            self.sequence += 1
            stored.update(
                estado='CONCLUIDO' if status < 400 else 'FALHOU',
                status_http=status,
                response=payload,
                duracao_ms=round(duration_ms),
                cursor=self.sequence,
            )

    def read(self, interaction: str, cursor: int) -> dict:
        with self.lock:
            if interaction not in self.interactions:
                raise BusinessError(404, 'TRACE_AUSENTE', 'Histórico temporário inexistente ou expirado.')
            events = [dict(e) for e in self.interactions[interaction]]
            return {
                'itens': [e for e in events if e['cursor'] > cursor],
                'proximo_cursor': max((e['cursor'] for e in events), default=cursor),
                'finalizada': all(e['estado'] != 'INICIADO' for e in events),
            }

    def clear(self) -> None:
        with self.lock:
            self.interactions.clear()
            self.by_call.clear()


def ms_response(request, data=None, status: int = 200, error=None) -> JSONResponse:
    path = request.url.path.removeprefix(request.scope.get('root_path', ''))
    origem, entidade = origin_info(path)
    meta = {
        'correlation_id': request.state.correlation,
        'call_id': request.state.call,
        'parent_call_id': request.state.parent,
        'duracao_ms': round((perf_counter() - request.state.started) * 1000),
        'origem_api': origem,
        'entidade_externa': entidade,
        'squad': getattr(request.app.state, 'squad_label', None),
        'porta': getattr(request.app.state, 'port', None),
        'banco_sqlite': getattr(request.app.state, 'db_name', None),
    }
    return JSONResponse(
        {'dados': data, 'erro': error, 'meta': meta},
        status_code=status,
        headers={
            'Cache-Control': 'no-store',
            'X-Call-ID': request.state.call,
            'X-Correlation-ID': request.state.correlation,
        },
    )


def validate_client_header(request, target: int | None = None) -> int:
    raw = request.headers.get('X-Cliente-ID')
    require(raw and raw.isdigit() and 0 < int(raw) <= 2147483647, 403, 'CONTEXTO_AUSENTE', 'Selecione um cliente demonstrativo.')
    value = int(raw)
    require(target is None or target == value, 403, 'TITULAR_DIVERGENTE', 'O recurso não pertence ao cliente selecionado.')
    request.state.client = value
    return value


def client_ip(request) -> str:
    forwarded = request.headers.get('X-Forwarded-For')
    if forwarded:
        return forwarded.split(',')[0].strip()
    return request.client.host if request.client else '127.0.0.1'


def register_error_handlers(app) -> None:
    @app.exception_handler(BusinessError)
    async def domain_error(request, exc):
        return ms_response(request, status=exc.status, error={'codigo': exc.code, 'mensagem': exc.message})

    @app.exception_handler(RequestValidationError)
    async def validation_error(request, exc):
        return ms_response(request, status=422, error={'codigo': 'VALIDACAO', 'mensagem': 'Revise tipos, campos obrigatórios e valores. Use reais com duas casas decimais.'})

    @app.exception_handler(HTTPException)
    async def http_error(request, exc):
        return ms_response(request, status=exc.status_code, error={'codigo': 'HTTP', 'mensagem': 'Recurso ausente ou método não disponível nesta base.'})

    @app.exception_handler(sqlite3.Error)
    async def persistence_error(request, exc):
        return ms_response(request, status=503, error={'codigo': 'PERSISTENCIA_INDISPONIVEL', 'mensagem': 'Falha de persistência; nenhuma movimentação parcial foi confirmada.'})


def install_squad_middleware(
    app,
    *,
    squad_label: str,
    port: int,
    db_name: str | None,
    trace_collector: DistributedTrace | None = None,
    gateway_url: str | None = None,
) -> None:
    app.state.squad_label = squad_label
    app.state.port = port
    app.state.db_name = db_name
    app.state.trace_collector = trace_collector
    app.state.gateway_url = gateway_url.rstrip('/') if gateway_url else None

    @app.middleware('http')
    async def capture(request, call_next):
        request.state.started = perf_counter()
        request.state.call = str(uuid4())
        request.state.correlation = identifier(request.headers.get('X-Correlation-ID'))
        request.state.interaction = identifier(request.headers.get('X-Interacao-ID'))
        parent = request.headers.get('X-Parent-Call-ID')
        request.state.parent = identifier(parent) if parent else None
        path = request.url.path.removeprefix(request.scope.get('root_path', ''))
        technical = (
            path in ('/saude', '/api/v1/saude', '/api/v1/demo/reset', '/api/v1/demo/relogio', '/api/v1/demo/relogio/avancar')
            or path.startswith('/api/v1/observabilidade/')
            or path.startswith('/internal/')
            or request.headers.get('X-Demo-Technical') == 'true'
        )
        captured_call_id = None
        if (path.startswith('/api/v1/') or path.startswith('/external/')) and not technical:
            known = any(
                re.fullmatch(re.sub(r'\{[^}]+\}', r'[A-Za-z0-9_-]{1,40}', ctx.path), path)
                for ctx in iter_route_contexts(app.routes)
            )
            raw = await request.body()
            try:
                body = safe_body(json.loads(raw)) if raw else None
            except (ValueError, UnicodeDecodeError):
                body = {'conteudo_omitido': True}
            origem, entidade = origin_info(path)
            event = {
                'formato': 'HTTP_CALL_V1',
                'interacao_id': request.state.interaction,
                'call_id': request.state.call,
                'correlation_id': request.state.correlation,
                'parent_call_id': request.state.parent,
                'servico_origem': request.headers.get('X-Servico-Origem', 'app'),
                'servico_destino': service(path),
                'origem_api': origem,
                'entidade_externa': entidade,
                'squad': squad_label,
                'porta': port,
                'banco_sqlite': db_name,
                'metodo': request.method,
                'endpoint': path if known else '[ROTA_NAO_CADASTRADA]',
                'estado': 'INICIADO',
                'status_http': None,
                'duracao_ms': None,
                'request': body,
                'response': None,
            }
            captured_call_id = request.state.call
            if trace_collector is not None:
                trace_collector.ingest_begin(event)
            elif app.state.gateway_url and getattr(app.state, 'http_client', None):
                try:
                    await app.state.http_client.post(f"{app.state.gateway_url}/internal/trace/events", json={'fase': 'begin', 'evento': event})
                except Exception:
                    pass
        try:
            result = await call_next(request)
        except HTTPException:
            raise
        except Exception:
            result = ms_response(request, status=500, error={'codigo': 'ERRO_INTERNO', 'mensagem': 'Falha inesperada na demonstração.'})
        if captured_call_id:
            raw = b''.join([chunk async for chunk in result.body_iterator]) if hasattr(result, 'body_iterator') else result.body
            try:
                payload = json.loads(raw)
            except (ValueError, UnicodeDecodeError):
                payload = None
            duration_ms = (perf_counter() - request.state.started) * 1000
            if trace_collector is not None:
                trace_collector.ingest_finish(captured_call_id, result.status_code, payload, duration_ms)
            elif app.state.gateway_url and getattr(app.state, 'http_client', None):
                try:
                    await app.state.http_client.post(
                        f"{app.state.gateway_url}/internal/trace/events",
                        json={'fase': 'finish', 'call_id': captured_call_id, 'status_http': result.status_code, 'payload': payload, 'duracao_ms': duration_ms},
                    )
                except Exception:
                    pass
            result = Response(raw, status_code=result.status_code, headers=dict(result.headers), media_type=result.media_type)
        return result


class SquadHTTP:
    """Cliente HTTP assíncrono para comunicação real entre Squads (:8001..:8005)."""

    def __init__(self, urls: dict[str, str]):
        self.urls = {k: v.rstrip('/') for k, v in urls.items()}
        self.client: httpx.AsyncClient | None = None

    async def open(self) -> None:
        self.client = httpx.AsyncClient(timeout=8.0, trust_env=False)

    async def close(self) -> None:
        if self.client:
            await self.client.aclose()

    def _headers(self, request, *, client_id: int | None = None, technical: bool = False) -> dict[str, str]:
        cid = str(client_id if client_id is not None else getattr(request.state, 'client', request.headers.get('X-Cliente-ID', '')))
        headers = {
            'X-Correlation-ID': request.state.correlation,
            'X-Interacao-ID': request.state.interaction,
            'X-Parent-Call-ID': request.state.call,
            'X-Servico-Origem': service(request.url.path),
            'X-Cliente-ID': cid,
        }
        if request.headers.get('X-Forwarded-For'):
            headers['X-Forwarded-For'] = request.headers['X-Forwarded-For']
        if request.headers.get('User-Agent'):
            headers['User-Agent'] = request.headers['User-Agent']
        if technical:
            headers['X-Demo-Technical'] = 'true'
        return headers

    async def call(self, request, target: str, method: str, path: str, body=None, *, client_id: int | None = None, technical: bool = False):
        base = self.urls[target]
        url = f'{base}{path}'
        try:
            res = await self.client.request(method, url, headers=self._headers(request, client_id=client_id, technical=technical), json=body)
            payload = res.json()
        except (httpx.HTTPError, ValueError, AttributeError) as exc:
            raise BusinessError(503, 'DEPENDENCIA_INDISPONIVEL', f'O serviço {target} não respondeu.') from exc
        if res.status_code >= 400:
            err = payload.get('erro') or {}
            raise BusinessError(res.status_code, err.get('codigo', 'DEPENDENCIA_RECUSOU'), err.get('mensagem', 'A dependência recusou a operação.'))
        return payload['dados']
