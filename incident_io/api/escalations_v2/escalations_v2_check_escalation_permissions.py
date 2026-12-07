from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.escalations_check_escalation_permissions_payload_v2 import (
    EscalationsCheckEscalationPermissionsPayloadV2,
)
from ...models.escalations_check_escalation_permissions_result_v2 import (
    EscalationsCheckEscalationPermissionsResultV2,
)
from ...types import Response


def _get_kwargs(
    escalation_id: str,
    *,
    body: EscalationsCheckEscalationPermissionsPayloadV2,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/escalations/{escalation_id}/actions/check_permissions".format(
            escalation_id=quote(str(escalation_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | EscalationsCheckEscalationPermissionsResultV2 | None:
    if response.status_code == 200:
        response_200 = EscalationsCheckEscalationPermissionsResultV2.from_dict(
            response.json()
        )

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = ErrorResponse.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 405:
        response_405 = ErrorResponse.from_dict(response.json())

        return response_405

    if response.status_code == 406:
        response_406 = ErrorResponse.from_dict(response.json())

        return response_406

    if response.status_code == 408:
        response_408 = ErrorResponse.from_dict(response.json())

        return response_408

    if response.status_code == 409:
        response_409 = ErrorResponse.from_dict(response.json())

        return response_409

    if response.status_code == 412:
        response_412 = ErrorResponse.from_dict(response.json())

        return response_412

    if response.status_code == 413:
        response_413 = ErrorResponse.from_dict(response.json())

        return response_413

    if response.status_code == 422:
        response_422 = ErrorResponse.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ErrorResponse.from_dict(response.json())

        return response_429

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | EscalationsCheckEscalationPermissionsResultV2]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    escalation_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: EscalationsCheckEscalationPermissionsPayloadV2,
) -> Response[ErrorResponse | EscalationsCheckEscalationPermissionsResultV2]:
    """CheckEscalationPermissions Escalations V2

     Deprecated: use <code>POST /v3/escalations/{escalation_id}/actions/check_permissions</code> instead.

    Check whether the given users can currently acknowledge, decline, or snooze an escalation.

    This is a read-only projection of the escalation's current state, intended for deciding
    which response actions to surface to each user in a custom integration.

    To use this API, you will need an API key that can view escalations and users.

    Args:
        escalation_id (str): The ID of the escalation Example: 01G0J1EXE7AXZ2C93K61WBPYEH.
        body (EscalationsCheckEscalationPermissionsPayloadV2):  Example: {'user_ids':
            ['01G0J1EXE7AXZ2C93K61WBPYEH']}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | EscalationsCheckEscalationPermissionsResultV2]
    """

    kwargs = _get_kwargs(
        escalation_id=escalation_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    escalation_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: EscalationsCheckEscalationPermissionsPayloadV2,
) -> ErrorResponse | EscalationsCheckEscalationPermissionsResultV2 | None:
    """CheckEscalationPermissions Escalations V2

     Deprecated: use <code>POST /v3/escalations/{escalation_id}/actions/check_permissions</code> instead.

    Check whether the given users can currently acknowledge, decline, or snooze an escalation.

    This is a read-only projection of the escalation's current state, intended for deciding
    which response actions to surface to each user in a custom integration.

    To use this API, you will need an API key that can view escalations and users.

    Args:
        escalation_id (str): The ID of the escalation Example: 01G0J1EXE7AXZ2C93K61WBPYEH.
        body (EscalationsCheckEscalationPermissionsPayloadV2):  Example: {'user_ids':
            ['01G0J1EXE7AXZ2C93K61WBPYEH']}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | EscalationsCheckEscalationPermissionsResultV2
    """

    return sync_detailed(
        escalation_id=escalation_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    escalation_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: EscalationsCheckEscalationPermissionsPayloadV2,
) -> Response[ErrorResponse | EscalationsCheckEscalationPermissionsResultV2]:
    """CheckEscalationPermissions Escalations V2

     Deprecated: use <code>POST /v3/escalations/{escalation_id}/actions/check_permissions</code> instead.

    Check whether the given users can currently acknowledge, decline, or snooze an escalation.

    This is a read-only projection of the escalation's current state, intended for deciding
    which response actions to surface to each user in a custom integration.

    To use this API, you will need an API key that can view escalations and users.

    Args:
        escalation_id (str): The ID of the escalation Example: 01G0J1EXE7AXZ2C93K61WBPYEH.
        body (EscalationsCheckEscalationPermissionsPayloadV2):  Example: {'user_ids':
            ['01G0J1EXE7AXZ2C93K61WBPYEH']}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | EscalationsCheckEscalationPermissionsResultV2]
    """

    kwargs = _get_kwargs(
        escalation_id=escalation_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    escalation_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: EscalationsCheckEscalationPermissionsPayloadV2,
) -> ErrorResponse | EscalationsCheckEscalationPermissionsResultV2 | None:
    """CheckEscalationPermissions Escalations V2

     Deprecated: use <code>POST /v3/escalations/{escalation_id}/actions/check_permissions</code> instead.

    Check whether the given users can currently acknowledge, decline, or snooze an escalation.

    This is a read-only projection of the escalation's current state, intended for deciding
    which response actions to surface to each user in a custom integration.

    To use this API, you will need an API key that can view escalations and users.

    Args:
        escalation_id (str): The ID of the escalation Example: 01G0J1EXE7AXZ2C93K61WBPYEH.
        body (EscalationsCheckEscalationPermissionsPayloadV2):  Example: {'user_ids':
            ['01G0J1EXE7AXZ2C93K61WBPYEH']}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | EscalationsCheckEscalationPermissionsResultV2
    """

    return (
        await asyncio_detailed(
            escalation_id=escalation_id,
            client=client,
            body=body,
        )
    ).parsed


# --- deprecation markers added by scripts/mark_deprecated.py ---
import functools as _functools  # noqa: E402
import warnings as _warnings  # noqa: E402

_DEPRECATION_MESSAGE = "POST /v2/escalations/{}/actions/check_permissions is deprecated and will be removed. See https://api-docs.incident.io/ for the replacement."

# sync() calls sync_detailed(), and both are wrapped, so a single user call
# would warn twice — the second time with a stacklevel pointing inside the SDK,
# which under -W error blames us for the user's call. This suppresses the inner
# warning. Module-level rather than thread-local because it is only ever set
# for the duration of one synchronous call frame.
_warning_in_progress = False


def _deprecated(_fn):
    @_functools.wraps(_fn)
    def _wrapper(*args, **kwargs):
        global _warning_in_progress
        if _warning_in_progress:
            return _fn(*args, **kwargs)
        _warnings.warn(_DEPRECATION_MESSAGE, DeprecationWarning, stacklevel=2)
        _warning_in_progress = True
        try:
            return _fn(*args, **kwargs)
        finally:
            _warning_in_progress = False

    return _wrapper


def _deprecated_async(_fn):
    # `async def`, so the result stays a coroutine function under
    # inspect.iscoroutinefunction. See this module's docstring.
    @_functools.wraps(_fn)
    async def _wrapper(*args, **kwargs):
        global _warning_in_progress
        if _warning_in_progress:
            return await _fn(*args, **kwargs)
        _warnings.warn(_DEPRECATION_MESSAGE, DeprecationWarning, stacklevel=2)
        _warning_in_progress = True
        try:
            return await _fn(*args, **kwargs)
        finally:
            _warning_in_progress = False

    return _wrapper


sync_detailed = _deprecated(sync_detailed)
sync = _deprecated(sync)
asyncio_detailed = _deprecated_async(asyncio_detailed)
asyncio = _deprecated_async(asyncio)
