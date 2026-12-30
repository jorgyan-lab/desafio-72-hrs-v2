"""Orquestrador local/Colab que sobe o Simulador Completo em 6 FastAPIs (:8000..:8005) + 5 SQLites."""

from __future__ import annotations

import socket
import threading
import time
from dataclasses import dataclass
from pathlib import Path

import uvicorn

from app.microservices import gateway, squad1, squad2, squad3, squad4, squad5
from app.microservices.common import DistributedTrace


@dataclass
class RunningNode:
    name: str
    port: int
    url: str
    db_path: Path | None
    server: uvicorn.Server
    thread: threading.Thread
    sock: socket.socket


class BanestesMicroservicesCluster:
    """Sobe e encerra de forma limpa os 6 FastAPIs do Simulador Completo Banestes."""

    def __init__(self, db_dir: str | Path = 'runtime/microservices', *, base_port: int | None = 8000):
        self.db_dir = Path(db_dir)
        self.base_port = base_port
        self.trace = DistributedTrace()
        self.nodes: dict[str, RunningNode] = {}

    def _bind(self, preferred_port: int | None, host: str = '127.0.0.1') -> tuple[socket.socket, int]:
        sock = socket.socket()
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        sock.bind((host, preferred_port or 0))
        return sock, sock.getsockname()[1]

    def _start_node(self, name: str, app, sock: socket.socket, port: int, db_path: Path | None, host: str = '127.0.0.1') -> RunningNode:
        server = uvicorn.Server(uvicorn.Config(app, host=host, port=port, log_level='error'))
        thread = threading.Thread(target=lambda: server.run(sockets=[sock]), daemon=True, name=f'banestes-{name}')
        thread.start()
        for _ in range(200):
            if server.started:
                break
            time.sleep(0.02)
        if not server.started:
            sock.close()
            raise RuntimeError(f'Serviço {name} não iniciou na porta {port}.')
        node = RunningNode(name=name, port=port, url=f'http://127.0.0.1:{port}', db_path=db_path, server=server, thread=thread, sock=sock)
        self.nodes[name] = node
        return node

    def start(self, *, gateway_host: str = '127.0.0.1') -> dict[str, RunningNode]:
        self.db_dir.mkdir(parents=True, exist_ok=True)
        bp = self.base_port

        s1_sock, s1_port = self._bind(bp + 1 if bp else None)
        s2_sock, s2_port = self._bind(bp + 2 if bp else None)
        s3_sock, s3_port = self._bind(bp + 3 if bp else None)
        s4_sock, s4_port = self._bind(bp + 4 if bp else None)
        s5_sock, s5_port = self._bind(bp + 5 if bp else None)
        gw_sock, gw_port = self._bind(bp if bp else None, host=gateway_host)

        s1_url = f'http://127.0.0.1:{s1_port}'
        s2_url = f'http://127.0.0.1:{s2_port}'
        s3_url = f'http://127.0.0.1:{s3_port}'
        s4_url = f'http://127.0.0.1:{s4_port}'
        s5_url = f'http://127.0.0.1:{s5_port}'
        gw_url = f'http://127.0.0.1:{gw_port}'

        db1 = self.db_dir / 'squad1_consentimento.db'
        db2 = self.db_dir / 'squad2_suitability.db'
        db3 = self.db_dir / 'squad3_painel.db'
        db4 = self.db_dir / 'squad4_ofertas.db'
        db5 = self.db_dir / 'squad5_core_contratos.db'

        self._start_node('squad5', squad5.create_app(db5, port=s5_port, squad1_url=s1_url, squad3_url=s3_url, squad5_url=s5_url, gateway_url=gw_url, trace_collector=self.trace), s5_sock, s5_port, db5)
        self._start_node('squad1', squad1.create_app(db1, port=s1_port, squad5_url=s5_url, gateway_url=gw_url, trace_collector=self.trace), s1_sock, s1_port, db1)
        self._start_node('squad2', squad2.create_app(db2, port=s2_port, squad5_url=s5_url, gateway_url=gw_url, trace_collector=self.trace), s2_sock, s2_port, db2)
        self._start_node('squad3', squad3.create_app(db3, port=s3_port, squad1_url=s1_url, squad3_url=s3_url, squad5_url=s5_url, gateway_url=gw_url, trace_collector=self.trace), s3_sock, s3_port, db3)
        self._start_node('squad4', squad4.create_app(db4, port=s4_port, squad1_url=s1_url, squad2_url=s2_url, squad3_url=s3_url, squad5_url=s5_url, gateway_url=gw_url, trace_collector=self.trace), s4_sock, s4_port, db4)
        self._start_node('gateway', gateway.create_app(port=gw_port, squad1_url=s1_url, squad2_url=s2_url, squad3_url=s3_url, squad4_url=s4_url, squad5_url=s5_url, trace_collector=self.trace), gw_sock, gw_port, None, host=gateway_host)
        return self.nodes

    def stop(self) -> None:
        for node in reversed(list(self.nodes.values())):
            node.server.should_exit = True
        for node in reversed(list(self.nodes.values())):
            node.thread.join(5)
            node.sock.close()
        self.nodes.clear()


if __name__ == '__main__':
    cluster = BanestesMicroservicesCluster('runtime/microservices', base_port=8000)
    nodes = cluster.start(gateway_host='0.0.0.0')
    print('Simulador Banestes em Microsserviços ativo (6 FastAPIs + 5 SQLites):')
    for key in ('gateway', 'squad1', 'squad2', 'squad3', 'squad4', 'squad5'):
        node = nodes[key]
        db_info = node.db_path.name if node.db_path else 'stateless (Front/Gateway)'
        print(f'  - {key:8s} -> {node.url}  ({db_info})')
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        cluster.stop()
