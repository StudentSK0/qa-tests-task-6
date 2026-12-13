"""Behavioral regression tests for defects found by static analysis."""

import base64
import importlib
from unittest.mock import create_autospec, patch

import pytest
import requests

from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse as R
from ru.hse.client.AccountManager import AccountManager
from ru.hse.client.ApiClient import ApiClient


@pytest.mark.parametrize(
    "method,args,endpoint,payload",
    [
        (
            "withdraw",
            ("user", 1, 2.0),
            "/account/withdraw",
            {"login": "user", "session": 1, "amount": 2.0},
        ),
        (
            "deposit",
            ("user", 1, 2.0),
            "/account/deposit",
            {"login": "user", "session": 1, "amount": 2.0},
        ),
        (
            "get_balance",
            ("user", 1),
            "/account/balance",
            {"login": "user", "session": 1},
        ),
        (
            "register",
            ("user", "test-value"),
            "/register",
            {"login": "user", "password": "test-value"},
        ),
        (
            "login",
            ("user", "test-value"),
            "/login",
            {"login": "user", "password": "test-value"},
        ),
        ("logout", ("user", 1), "/account/logout", {"login": "user", "session": 1}),
    ],
)
def test_http_contract_and_security(method, args, endpoint, payload):
    with patch("ru.hse.client.ApiClient.requests.post") as post:
        post.return_value.text = "0|1|ok"
        result = getattr(ApiClient("https://example.test"), method)(*args)
    assert (result.code, result.body) == (R.SUCCEED, "ok")
    assert post.call_args.args == ("https://example.test" + endpoint,)
    assert post.call_args.kwargs["json"] == payload
    assert post.call_args.kwargs["timeout"] == (3.05, 10)
    assert post.call_args.kwargs.get("verify", True) is True
    post.return_value.raise_for_status.assert_called_once_with()


@pytest.mark.parametrize(
    "error,code",
    [
        (requests.ConnectionError("offline"), R.CONNECTION_ERROR),
        (requests.Timeout("timeout"), R.UNDEFINED_ERROR),
    ],
)
def test_http_transport_errors(error, code):
    with patch("ru.hse.client.ApiClient.requests.post", side_effect=error):
        result = ApiClient("https://example.test").get_balance("user", 1)
    assert result.code == code
    assert str(error) in result.body


def test_http_error_status():
    with patch("ru.hse.client.ApiClient.requests.post") as post:
        post.return_value.raise_for_status.side_effect = requests.HTTPError("503")
        result = ApiClient("https://example.test").get_balance("user", 1)
    assert result.code == R.UNDEFINED_ERROR
    assert "503" in result.body


@pytest.mark.parametrize(
    "host", ["host; touch /tmp/pwned", "$(id)", "-c", "a b", "a\nb", ""]
)
def test_ping_rejects_shell_and_option_input(host):
    with patch("ru.hse.client.ApiClient.subprocess.run") as run:
        assert ApiClient("https://example.test").ping(host, 1) is False
    run.assert_not_called()


@pytest.mark.parametrize("count", [0, -1, 11])
def test_ping_bounds_attempts(count):
    with patch("ru.hse.client.ApiClient.subprocess.run") as run:
        assert ApiClient("https://example.test").ping("localhost", count) is False
    run.assert_not_called()


def test_ping_uses_argument_vector_and_requested_count():
    with patch("ru.hse.client.ApiClient.shutil.which", return_value="/usr/bin/ping"):
        with patch("ru.hse.client.ApiClient.subprocess.run") as run:
            run.return_value.returncode = 0
            assert ApiClient("https://example.test").ping("localhost", 2)
    assert run.call_args.args[0] == ["/usr/bin/ping", "-c", "2", "-W", "1", "localhost"]
    assert run.call_args.kwargs["shell"] is False
    assert run.call_args.kwargs["timeout"] == 4


def test_ping_missing_executable():
    with patch("ru.hse.client.ApiClient.shutil.which", return_value=None):
        assert not ApiClient("https://example.test").ping("localhost", 1)


@pytest.mark.parametrize("result", [1, 2])
def test_ping_unsuccessful_exit(result):
    with patch("ru.hse.client.ApiClient.shutil.which", return_value="/usr/bin/ping"):
        with patch("ru.hse.client.ApiClient.subprocess.run") as run:
            run.return_value.returncode = result
            assert not ApiClient("https://example.test").ping("localhost", 1)


def test_ping_timeout():
    module = importlib.import_module("ru.hse.client.ApiClient")
    error = module.subprocess.TimeoutExpired("ping", 3)
    with patch.object(module.shutil, "which", return_value="/usr/bin/ping"):
        with patch.object(module.subprocess, "run", side_effect=error):
            assert not ApiClient("https://example.test").ping("localhost", 1)


@pytest.mark.parametrize("body", [None, "with|delimiter", R(R.NO_MONEY, "empty")])
def test_response_text_round_trip(body):
    original = R(R.SUCCEED, body)
    decoded = R.from_string(original.to_result_string())
    assert decoded.to_result_string() == original.to_result_string()


@pytest.mark.parametrize(
    "text", ["", "broken", "-1", "0|9|unknown", "0|2|invalid", "0|1"]
)
def test_malformed_response_preserves_diagnostic_input(text):
    result = R.from_string(text)
    assert result.code == R.UNDEFINED_ERROR
    assert result.body == text


def test_response_str_and_exception_with_body():
    response = R(R.UNDEFINED_ERROR, "detail")
    assert str(response) == "UNDEFINED ERROR[detail]"
    assert str(OperationException(response)) == str(response)
    assert OperationException(response).to_result_string() == "5|1|detail"


def test_outbound_serialization_keeps_existing_format():
    # Protocol 4 integer pickle fixture; no unpickling of untrusted data.
    result = R(0, 42).to_result_string()
    assert result == "0|2|" + base64.b64encode(b"\x80\x04K*.").decode()


def test_java_numeric_response_decoding():
    # java.io.ObjectOutputStream serialization of java.lang.Long(1).
    data = bytes.fromhex(
        "aced00057372000e6a6176612e6c616e672e4c6f6e673b8be490cc8f23df"
        "0200014a000576616c7565787200106a6176612e6c616e672e4e756d626572"
        "86ac951d0b94e08b02000078700000000000000001"
    )
    result = R.from_string("0|2|" + base64.b64encode(data).decode())
    assert (result.code, result.body) == (R.SUCCEED, 1)


@pytest.mark.parametrize("operation", ["withdraw", "deposit", "get_balance"])
@pytest.mark.parametrize("body", [1, "1", None])
def test_account_rejects_non_float_balances(operation, body):
    storage = create_autospec(IAccountDataSource)
    remote = R(R.SUCCEED, body)
    getattr(storage, operation).return_value = remote
    account = Account("user")
    account.active_session = 1
    account.init_data_storage(storage)
    args = () if operation == "get_balance" else (1.0,)
    result = getattr(account, operation)(*args)
    assert result.code == R.INCORRECT_RESPONSE
    assert result.body is remote


@pytest.mark.parametrize("operation", ["withdraw", "deposit", "get_balance"])
def test_account_without_session_does_not_call_storage(operation):
    storage = create_autospec(IAccountDataSource)
    account = Account("user")
    account.init_data_storage(storage)
    args = () if operation == "get_balance" else (1.0,)
    assert getattr(account, operation)(*args).code == R.NOT_LOGGED
    getattr(storage, operation).assert_not_called()


@pytest.mark.parametrize("method", ["call_register", "call_login", "call_logout"])
def test_uninitialized_auth_source_uses_runtime_check(method):
    manager = AccountManager(
        create_autospec(IAuthorizationSource), create_autospec(IAccountDataSource)
    )
    manager.server_auth_data = None
    args = (Account("user"),) if method == "call_logout" else ("user", "test-value")
    assert getattr(manager, method)(*args).code == R.CONNECTION_ERROR


@pytest.mark.parametrize("method", ["register", "login", "logout"])
def test_unexpected_auth_code_becomes_operation_exception(method):
    manager = AccountManager(
        create_autospec(IAuthorizationSource), create_autospec(IAccountDataSource)
    )
    response = R(999, "unexpected")
    account = Account("user")
    account.active_session = 1
    manager.active_accounts["user"] = account
    if method != "logout":
        manager.active_accounts.clear()
    with patch.object(manager, "call_" + method, return_value=response):
        args = (account,) if method == "logout" else ("user", "test-value")
        assert not getattr(manager, method)(*args)
    error = manager.get_exceptions()[-1]
    assert error.response.code == R.INCORRECT_RESPONSE
    assert error.response.body is response


def test_exception_list_is_a_copy():
    manager = AccountManager(
        create_autospec(IAuthorizationSource), create_autospec(IAccountDataSource)
    )
    manager.register_exception(OperationException(R(R.NOT_LOGGED)))
    copy = manager.get_exceptions()
    copy.clear()
    assert len(manager.get_exceptions()) == 1


@pytest.mark.parametrize("method", ["register", "login"])
def test_encoding_failure_is_reported(method):
    manager = AccountManager(
        create_autospec(IAuthorizationSource), create_autospec(IAccountDataSource)
    )
    with patch.object(manager, "get_encoded_password", return_value=None):
        assert getattr(manager, method)("user", "test-value") is None
    assert manager.get_exceptions()[-1].response.code == R.ENCODING_ERROR


@pytest.mark.parametrize("method", ["register", "login"])
def test_zero_session_can_authenticate_and_logout(method):
    auth_source = create_autospec(IAuthorizationSource)
    data_source = create_autospec(IAccountDataSource)
    getattr(auth_source, method).return_value = R(R.SUCCEED, 0)
    auth_source.logout.return_value = R(R.SUCCEED)
    manager = AccountManager(auth_source, data_source)

    account = getattr(manager, method)("user", "test-value")

    assert account is not None
    assert account.active_session == 0
    assert manager.logout(account) is True
    auth_source.logout.assert_called_once_with("user", 0)
    assert "user" not in manager.active_accounts
    assert manager.get_exceptions() == []
