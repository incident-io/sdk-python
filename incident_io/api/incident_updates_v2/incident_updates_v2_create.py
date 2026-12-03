from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.incident_updates_create_payload_v2 import IncidentUpdatesCreatePayloadV2
from ...models.incident_updates_create_result_v2 import IncidentUpdatesCreateResultV2
from ...types import Response


def _get_kwargs(
    *,
    body: IncidentUpdatesCreatePayloadV2,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/incident_updates",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | IncidentUpdatesCreateResultV2 | None:
    if response.status_code == 201:
        response_201 = IncidentUpdatesCreateResultV2.from_dict(response.json())

        return response_201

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
) -> Response[ErrorResponse | IncidentUpdatesCreateResultV2]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: IncidentUpdatesCreatePayloadV2,
) -> Response[ErrorResponse | IncidentUpdatesCreateResultV2]:
    """Create Incident Updates V2

     Share an update against an incident.

    An update can carry a message, move the incident to a new status, change its severity,
    or any combination of the three. At least one of them must be provided.

    Which permissions you need depends on what the update does: changing status requires
    permission to update an incident's status, and changing severity permission to update
    its severity.

    Args:
        body (IncidentUpdatesCreatePayloadV2):  Example: {'idempotency_key': 'alert-uuid',
            'incident_id': '01G0J1EXE7AXZ2C93K61WBPYEH', 'message': "We're working on a fix, hoping to
            ship in the next 30 minutes", 'to_incident_status_id': '01G0J1EXE7AXZ2C93K61WBPYEH',
            'to_severity_id': '01FH5TZRWMNAFB0DZ23FD1TV96'}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | IncidentUpdatesCreateResultV2]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: IncidentUpdatesCreatePayloadV2,
) -> ErrorResponse | IncidentUpdatesCreateResultV2 | None:
    """Create Incident Updates V2

     Share an update against an incident.

    An update can carry a message, move the incident to a new status, change its severity,
    or any combination of the three. At least one of them must be provided.

    Which permissions you need depends on what the update does: changing status requires
    permission to update an incident's status, and changing severity permission to update
    its severity.

    Args:
        body (IncidentUpdatesCreatePayloadV2):  Example: {'idempotency_key': 'alert-uuid',
            'incident_id': '01G0J1EXE7AXZ2C93K61WBPYEH', 'message': "We're working on a fix, hoping to
            ship in the next 30 minutes", 'to_incident_status_id': '01G0J1EXE7AXZ2C93K61WBPYEH',
            'to_severity_id': '01FH5TZRWMNAFB0DZ23FD1TV96'}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | IncidentUpdatesCreateResultV2
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: IncidentUpdatesCreatePayloadV2,
) -> Response[ErrorResponse | IncidentUpdatesCreateResultV2]:
    """Create Incident Updates V2

     Share an update against an incident.

    An update can carry a message, move the incident to a new status, change its severity,
    or any combination of the three. At least one of them must be provided.

    Which permissions you need depends on what the update does: changing status requires
    permission to update an incident's status, and changing severity permission to update
    its severity.

    Args:
        body (IncidentUpdatesCreatePayloadV2):  Example: {'idempotency_key': 'alert-uuid',
            'incident_id': '01G0J1EXE7AXZ2C93K61WBPYEH', 'message': "We're working on a fix, hoping to
            ship in the next 30 minutes", 'to_incident_status_id': '01G0J1EXE7AXZ2C93K61WBPYEH',
            'to_severity_id': '01FH5TZRWMNAFB0DZ23FD1TV96'}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | IncidentUpdatesCreateResultV2]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: IncidentUpdatesCreatePayloadV2,
) -> ErrorResponse | IncidentUpdatesCreateResultV2 | None:
    """Create Incident Updates V2

     Share an update against an incident.

    An update can carry a message, move the incident to a new status, change its severity,
    or any combination of the three. At least one of them must be provided.

    Which permissions you need depends on what the update does: changing status requires
    permission to update an incident's status, and changing severity permission to update
    its severity.

    Args:
        body (IncidentUpdatesCreatePayloadV2):  Example: {'idempotency_key': 'alert-uuid',
            'incident_id': '01G0J1EXE7AXZ2C93K61WBPYEH', 'message': "We're working on a fix, hoping to
            ship in the next 30 minutes", 'to_incident_status_id': '01G0J1EXE7AXZ2C93K61WBPYEH',
            'to_severity_id': '01FH5TZRWMNAFB0DZ23FD1TV96'}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | IncidentUpdatesCreateResultV2
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
