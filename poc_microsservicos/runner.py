"""Orquestrador local/Colab que sobe os 6 FastAPIs em portas separadas + 5 SQLites próprios."""

from __future__ import annotations

import socket
import threading
import time
from dataclasses import dataclass
from pathlib import Path

import uvicorn

from poc_microsservicos import (
    front_gateway,
    squad1_consentimento,
    squad2_suitability,
    squad3_painel,
    squad4_ofertas,
    squad5_contratos,
)


@dataclass
class RunningService:
    name: str
    port: int
    url: str
    db_path: Path | None
    server: uvicorn.Server
    thread: threading.Thread
    sock: socket.socket


class MicroservicesCluster:
    """Sobe e encerra de forma limpa os 6 FastAPIs (Squads 1..5 + Front/Gateway)."""

    def __init__(self, db_dir: str | Path = 'runtime/poc', *, base_port: int | None = 8000):
        self.db_dir = Path(db_dir)
        self.base_port = base_port
        self.services: dict[str, RunningService] = {}

    def _bind(self, preferred_port: int | None) -> tuple[socket.socket, int]:
        sock = socket.socket()
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        sock.bind(('127.0.0.1', preferred_port or 0))
        return sock, sock.getsockname()[1]

    def _start_app(self, name: str, app, sock: socket.socket, port: int, db_path: Path | None) -> RunningService:
        server = uvicorn.Server(uvicorn.Config(app, host='127.0.0.1', port=port, log_level='error'))
        thread = threading.Thread(target=lambda: server.run(sockets=[sock]), daemon=True, name=f'poc-{name}')
        thread.start()
        for _ in range(150):
            if server.started:
                break
            time.sleep(0.02)
        if not server.started:
            sock.close()
            raise RuntimeError(f'Serviço {name} não iniciou na porta {port}.')
        svc = RunningService(name=name, port=port, url=f'http://127.0.0.1:{port}', db_path=db_path, server=server, thread=thread, sock=sock)
        self.services[name] = svc
        return svc

    def start(self) -> dict[str, RunningService]:
        self.db_dir.mkdir(parents=True, exist_ok=True)
        bp = self.base_port

        s1_sock, s1_port = self._bind(bp + 1 if bp else None)
        s2_sock, s2_port = self._bind(bp + 2 if bp else None)
        s3_sock, s3_port = self._bind(bp + 3 if bp else None)
        s4_sock, s4_port = self._bind(bp + 4 if bp else None)
        s5_sock, s5_port = self._bind(bp + 5 if bp else None)
        gw_sock, gw_port = self._bind(bp if bp else None)

        s1_url = f'http://127.0.0.1:{s1_port}'
        s2_url = f'http://127.0.0.1:{s2_port}'
        s3_url = f'http://127.0.0.1:{s3_port}'
        s4_url = f'http://127.0.0.1:{s4_port}'
        s5_url = f'http://127.0.0.1:{s5_port}'

        db1 = self.db_dir / 'squad1_consentimento.db'
        db2 = self.db_dir / 'squad2_suitability.db'
        db3 = self.db_dir / 'squad3_painel.db'
        db4 = self.db_dir / 'squad4_ofertas.db'
        db5 = self.db_dir / 'squad5_contratos.db'

        self._start_app('squad1', squad1_consentimento.create_app(db1, port=s1_port), s1_sock, s1_port, db1)
        self._start_app('squad2', squad2_suitability.create_app(db2, port=s2_port), s2_sock, s2_port, db2)
        self._start_app('squad3', squad3_painel.create_app(db3, port=s3_port), s3_sock, s3_port, db3)
        self._start_app('squad4', squad4_ofertas.create_app(db4, port=s4_port, squad1_url=s1_url, squad2_url=s2_url, squad3_url=s3_url), s4_sock, s4_port, db4)
        self._start_app('squad5', squad5_contratos.create_app(db5, port=s5_port, squad3_url=s3_url), s5_sock, s5_port, db5)
        self._start_app('gateway', front_gateway.create_app(port=gw_port, squad1_url=s1_url, squad2_url=s2_url, squad3_url=s3_url, squad4_url=s4_url, squad5_url=s5_url), gw_sock, gw_port, None)
        return self.services

    def stop(self) -> None:
        for svc in reversed(list(self.services.values())):
            svc.server.should_exit = True
        for svc in reversed(list(self.services.values())):
            svc.thread.join(5)
            svc.sock.close()
        self.services.clear()


if __name__ == '__main__':
    cluster = MicroservicesCluster('runtime/poc', base_port=8000)
    svcs = cluster.start()
    print('Cluster PoC Microsserviços ativo (6 FastAPIs + 5 bancos SQLite):')
    for key, svc in svcs.items():
        db_info = svc.db_path.name if svc.db_path else 'stateless (Front/Gateway)'
        print(f'  - {key:8s} -> {svc.url}  ({db_info})')
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        cluster.stop()
