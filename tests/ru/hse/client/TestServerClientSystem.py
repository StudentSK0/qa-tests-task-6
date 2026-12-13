import os
import shutil
import time
from pathlib import Path
from subprocess import Popen, TimeoutExpired
from uuid import uuid4

import pytest
import requests

from ru.hse.client.Client import Client


def _wait_server(host: str, port: int, process: Popen, timeout_s: float = 30) -> None:
    # The Java server opens its port before registering the API routes.
    # Balance is the last registered route; this probe does not change any data.
    url = f"http://{host}:{port}/account/balance"
    deadline = time.monotonic() + timeout_s
    last_error = "no HTTP response"
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError(f"Java server exited with code {process.returncode}")
        try:
            with requests.post(
                url,
                json={"login": "__readiness_probe__", "session": 0},
                timeout=0.5,
            ) as response:
                if response.status_code == 200:
                    return
                last_error = f"HTTP {response.status_code}"
        except requests.RequestException as exc:
            last_error = str(exc)
        time.sleep(0.1)
    raise RuntimeError(
        f"Server API did not become ready at {url} within {timeout_s}s: {last_error}"
    )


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
                _wait_server("127.0.0.1", 7000, process)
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
