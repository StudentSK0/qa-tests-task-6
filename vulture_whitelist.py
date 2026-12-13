"""Public API entry points; audited in REPORT.md. Not executed at runtime."""

from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.ApiClient import ApiClient
from ru.hse.client.Client import Client

# Client is constructed by library consumers and tests, outside the src scan.
Client
# Compatibility accessor used by external clients/tests.
Client.get_account_manager
# Public IAuthorizationSource contract, also exercised by regression tests.
ApiClient.ping

# Public predefined response objects retained for API compatibility.
OperationResponse.ACCOUNT_MANAGER_RESPONSE
OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE
OperationResponse.UNDEFINED_ERROR_RESPONSE
OperationResponse.INCORRECT_SESSION_RESPONSE
OperationResponse.SUCCEED_RESPONSE
OperationResponse.NO_MONEY_RESPONSE
OperationResponse.ALREADY_INITIATED_RESPONSE
OperationResponse.NULL_ARGUMENT_EXCEPTION
