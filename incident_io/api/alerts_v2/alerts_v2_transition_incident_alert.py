from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.alerts_transition_incident_alert_payload_v2 import (
    AlertsTransitionIncidentAlertPayloadV2,
)
from ...models.alerts_transition_incident_alert_result_v2 import (
    AlertsTransitionIncidentAlertResultV2,
)
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    id: str,
    *,
    body: AlertsTransitionIncidentAlertPayloadV2,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/incident_alerts/{id}/actions/transition".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AlertsTransitionIncidentAlertResultV2 | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AlertsTransitionIncidentAlertResultV2.from_dict(response.json())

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
) -> Response[AlertsTransitionIncidentAlertResultV2 | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AlertsTransitionIncidentAlertPayloadV2,
) -> Response[AlertsTransitionIncidentAlertResultV2 | ErrorResponse]:
    """TransitionIncidentAlert Alerts V2

     Confirm or detach the connection between an alert and an incident.

    Set state to 'related' to confirm the connection, or 'unrelated' to detach the alert from
    the incident. The API key also needs the 'manage incident alerts' scope.

    A detached connection no longer appears in the list endpoint, which returns related
    connections only.

    Busy incidents can be locked by another operation, in which case this endpoint returns a
    409 and the request can be retried.

    Args:
        id (str): Unique identifier for the incident alert Example: 01FDAG4SAP5TYPT98WGR2N7W91.
        body (AlertsTransitionIncidentAlertPayloadV2):  Example: {'state': 'related'}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AlertsTransitionIncidentAlertResultV2 | ErrorResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AlertsTransitionIncidentAlertPayloadV2,
) -> AlertsTransitionIncidentAlertResultV2 | ErrorResponse | None:
    """TransitionIncidentAlert Alerts V2

     Confirm or detach the connection between an alert and an incident.

    Set state to 'related' to confirm the connection, or 'unrelated' to detach the alert from
    the incident. The API key also needs the 'manage incident alerts' scope.

    A detached connection no longer appears in the list endpoint, which returns related
    connections only.

    Busy incidents can be locked by another operation, in which case this endpoint returns a
    409 and the request can be retried.

    Args:
        id (str): Unique identifier for the incident alert Example: 01FDAG4SAP5TYPT98WGR2N7W91.
        body (AlertsTransitionIncidentAlertPayloadV2):  Example: {'state': 'related'}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AlertsTransitionIncidentAlertResultV2 | ErrorResponse
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AlertsTransitionIncidentAlertPayloadV2,
) -> Response[AlertsTransitionIncidentAlertResultV2 | ErrorResponse]:
    """TransitionIncidentAlert Alerts V2

     Confirm or detach the connection between an alert and an incident.

    Set state to 'related' to confirm the connection, or 'unrelated' to detach the alert from
    the incident. The API key also needs the 'manage incident alerts' scope.

    A detached connection no longer appears in the list endpoint, which returns related
    connections only.

    Busy incidents can be locked by another operation, in which case this endpoint returns a
    409 and the request can be retried.

    Args:
        id (str): Unique identifier for the incident alert Example: 01FDAG4SAP5TYPT98WGR2N7W91.
        body (AlertsTransitionIncidentAlertPayloadV2):  Example: {'state': 'related'}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AlertsTransitionIncidentAlertResultV2 | ErrorResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
    body: AlertsTransitionIncidentAlertPayloadV2,
) -> AlertsTransitionIncidentAlertResultV2 | ErrorResponse | None:
    """TransitionIncidentAlert Alerts V2

     Confirm or detach the connection between an alert and an incident.

    Set state to 'related' to confirm the connection, or 'unrelated' to detach the alert from
    the incident. The API key also needs the 'manage incident alerts' scope.

    A detached connection no longer appears in the list endpoint, which returns related
    connections only.

    Busy incidents can be locked by another operation, in which case this endpoint returns a
    409 and the request can be retried.

    Args:
        id (str): Unique identifier for the incident alert Example: 01FDAG4SAP5TYPT98WGR2N7W91.
        body (AlertsTransitionIncidentAlertPayloadV2):  Example: {'state': 'related'}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AlertsTransitionIncidentAlertResultV2 | ErrorResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
