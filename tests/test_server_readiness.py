"""System tests must wait for API routes, not only an open TCP port."""

import importlib.util
from io import BytesIO
from pathlib import Path
from unittest.mock import Mock, patch

import pytest
import requests

SPEC = importlib.util.spec_from_file_location(
    "task6_server_tests",
    Path(__file__).parent / "ru/hse/client/TestServerClientSystem.py",
)
server_tests = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(server_tests)


def _response(status):
    response = requests.Response()
    response.status_code = status
    response.raw = BytesIO()
    return response


def test_waits_for_api_after_connection_errors_and_http_errors():
    process = Mock()
    process.poll.return_value = None
    responses = [
        requests.ConnectionError("starting"),
        _response(404),
        _response(503),
        _response(200),
    ]
    with (
        patch.object(requests, "post", side_effect=responses) as post,
        patch.object(server_tests.time, "sleep"),
    ):
        server_tests._wait_server("127.0.0.1", 7000, process)

    assert post.call_count == 4
    assert all(
        call.args[0] == "http://127.0.0.1:7000/account/balance"
        for call in post.call_args_list
    )


def test_permanent_404_times_out_with_diagnostic():
    process = Mock()
    process.poll.return_value = None
    with (
        patch.object(requests, "post", return_value=_response(404)),
        patch.object(server_tests.time, "monotonic", side_effect=[0, 0, 31]),
        patch.object(server_tests.time, "sleep"),
        pytest.raises(RuntimeError, match="HTTP 404"),
    ):
        server_tests._wait_server("127.0.0.1", 7000, process)


def test_exited_process_fails_without_waiting_for_http():
    process = Mock()
    process.poll.return_value = 1
    process.returncode = 1
    with (
        patch.object(requests, "post") as post,
        pytest.raises(RuntimeError, match="Java server exited with code 1"),
    ):
        server_tests._wait_server("127.0.0.1", 7000, process)

    post.assert_not_called()
