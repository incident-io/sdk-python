from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.alert_grouping_preferences_list_result_v3 import (
    AlertGroupingPreferencesListResultV3,
)
from ...models.alert_grouping_preferences_v3_list_kind import (
    AlertGroupingPreferencesV3ListKind,
)
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    page_size: int | Unset = 25,
    after: str | Unset = UNSET,
    kind: AlertGroupingPreferencesV3ListKind | Unset = UNSET,
    team_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["page_size"] = page_size

    params["after"] = after

    json_kind: str | Unset = UNSET
    if not isinstance(kind, Unset):
        json_kind = kind.value

    params["kind"] = json_kind

    params["team_id"] = team_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v3/alert_grouping_preferences",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AlertGroupingPreferencesListResultV3 | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AlertGroupingPreferencesListResultV3.from_dict(response.json())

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
) -> Response[AlertGroupingPreferencesListResultV3 | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    page_size: int | Unset = 25,
    after: str | Unset = UNSET,
    kind: AlertGroupingPreferencesV3ListKind | Unset = UNSET,
    team_id: str | Unset = UNSET,
) -> Response[AlertGroupingPreferencesListResultV3 | ErrorResponse]:
    """List Alert Grouping Preferences V3

     List the alert grouping preferences in your account.

    Args:
        page_size (int | Unset): Number of preferences to return per page Default: 25. Example: 2.
        after (str | Unset): The ID of the last preference on the previous page Example:
            01FCNDV6P870EA6S7TK1DSYDG0.
        kind (AlertGroupingPreferencesV3ListKind | Unset): Return only preferences of this kind
            Example: team.
        team_id (str | Unset): Return only this team's preference Example:
            01G0J1EXE7AXZ2C93K61WBPYEH.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AlertGroupingPreferencesListResultV3 | ErrorResponse]
    """

    kwargs = _get_kwargs(
        page_size=page_size,
        after=after,
        kind=kind,
        team_id=team_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    page_size: int | Unset = 25,
    after: str | Unset = UNSET,
    kind: AlertGroupingPreferencesV3ListKind | Unset = UNSET,
    team_id: str | Unset = UNSET,
) -> AlertGroupingPreferencesListResultV3 | ErrorResponse | None:
    """List Alert Grouping Preferences V3

     List the alert grouping preferences in your account.

    Args:
        page_size (int | Unset): Number of preferences to return per page Default: 25. Example: 2.
        after (str | Unset): The ID of the last preference on the previous page Example:
            01FCNDV6P870EA6S7TK1DSYDG0.
        kind (AlertGroupingPreferencesV3ListKind | Unset): Return only preferences of this kind
            Example: team.
        team_id (str | Unset): Return only this team's preference Example:
            01G0J1EXE7AXZ2C93K61WBPYEH.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AlertGroupingPreferencesListResultV3 | ErrorResponse
    """

    return sync_detailed(
        client=client,
        page_size=page_size,
        after=after,
        kind=kind,
        team_id=team_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    page_size: int | Unset = 25,
    after: str | Unset = UNSET,
    kind: AlertGroupingPreferencesV3ListKind | Unset = UNSET,
    team_id: str | Unset = UNSET,
) -> Response[AlertGroupingPreferencesListResultV3 | ErrorResponse]:
    """List Alert Grouping Preferences V3

     List the alert grouping preferences in your account.

    Args:
        page_size (int | Unset): Number of preferences to return per page Default: 25. Example: 2.
        after (str | Unset): The ID of the last preference on the previous page Example:
            01FCNDV6P870EA6S7TK1DSYDG0.
        kind (AlertGroupingPreferencesV3ListKind | Unset): Return only preferences of this kind
            Example: team.
        team_id (str | Unset): Return only this team's preference Example:
            01G0J1EXE7AXZ2C93K61WBPYEH.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AlertGroupingPreferencesListResultV3 | ErrorResponse]
    """

    kwargs = _get_kwargs(
        page_size=page_size,
        after=after,
        kind=kind,
        team_id=team_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    page_size: int | Unset = 25,
    after: str | Unset = UNSET,
    kind: AlertGroupingPreferencesV3ListKind | Unset = UNSET,
    team_id: str | Unset = UNSET,
) -> AlertGroupingPreferencesListResultV3 | ErrorResponse | None:
    """List Alert Grouping Preferences V3

     List the alert grouping preferences in your account.

    Args:
        page_size (int | Unset): Number of preferences to return per page Default: 25. Example: 2.
        after (str | Unset): The ID of the last preference on the previous page Example:
            01FCNDV6P870EA6S7TK1DSYDG0.
        kind (AlertGroupingPreferencesV3ListKind | Unset): Return only preferences of this kind
            Example: team.
        team_id (str | Unset): Return only this team's preference Example:
            01G0J1EXE7AXZ2C93K61WBPYEH.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AlertGroupingPreferencesListResultV3 | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            page_size=page_size,
            after=after,
            kind=kind,
            team_id=team_id,
        )
    ).parsed
