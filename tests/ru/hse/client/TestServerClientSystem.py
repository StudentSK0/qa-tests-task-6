import os
import shutil
import socket
import time
from pathlib import Path
from subprocess import Popen, TimeoutExpired
from uuid import uuid4

import pytest

from ru.hse.client.Client import Client


def _wait_port(host: str, port: int, process: Popen, timeout_s: float = 12) -> None:
    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError(f"Java server exited with code {process.returncode}")
        try:
            with socket.create_connection((host, port), timeout=0.3):
                return
        except OSError:
            time.sleep(0.1)
    raise RuntimeError(f"Server did not start on {host}:{port} within {timeout_s}s")


class TestServerClientSystem:
    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self, tmp_path_factory):
        if os.getenv("SERVER_URL"):
            yield "external-server"
            return

        server_dir = Path(__file__).resolve().parents[4] / "server"
        java = shutil.which("java")
        if java is None:
            raise RuntimeError("Java 17+ is required for system tests")
        log_path = tmp_path_factory.mktemp("java-server") / "server.log"
        with log_path.open("w+") as log:
            process = Popen(
                [java, "-jar", str(server_dir / "HomeTask04Java.jar")],
                cwd=server_dir,
                stdout=log,
                stderr=log,
                text=True,
            )
            try:
                _wait_port("127.0.0.1", 7000, process)
                yield "local-server"
            finally:
                process.terminate()
                try:
                    process.wait(timeout=5)
                except TimeoutExpired:
                    process.kill()
                    process.wait(timeout=5)
                log.seek(0)
                print(log.read())

    def setup_method(self):
        self.client = Client(os.getenv("SERVER_URL", "http://localhost:7000"), None)

    def test_client_register_success(self):
        login = f"register_{uuid4().hex}"
        account = self.client.register(login, "somePassword")
        assert account is not None
        assert account.active_session is not None
        assert self.client.logout(account)

    def test_client_login_success(self):
        login = f"relogin_{uuid4().hex}"
        account = self.client.register(login, "somePassword")
        assert self.client.logout(account)
        account = self.client.login(login, "somePassword")
        assert account is not None
        assert account.active_session is not None
        assert self.client.logout(account)
