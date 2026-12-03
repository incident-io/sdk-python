from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_keys_update_payload_v1 import APIKeysUpdatePayloadV1
from ...models.api_keys_update_result_v1 import APIKeysUpdateResultV1
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    id: str,
    *,
    body: APIKeysUpdatePayloadV1,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/api_keys/{id}".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> APIKeysUpdateResultV1 | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = APIKeysUpdateResultV1.from_dict(response.json())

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
) -> Response[APIKeysUpdateResultV1 | ErrorResponse]:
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
    body: APIKeysUpdatePayloadV1,
) -> Response[APIKeysUpdateResultV1 | ErrorResponse]:
    """Update API Keys V1

     Update an existing API key's name, roles, or team assignments. All fields must be provided (PUT
    semantics). The calling API key can only assign roles whose scopes are a subset of its own. An API
    key cannot edit itself, and the `api_keys_manage` role cannot be assigned via the API.

    This endpoint requires a valid API key with the `api_keys_manage` role at either the account level
    or team level.

    Args:
        id (str): Unique identifier of the API key to update Example: 01FCNDV6P870EA6S7TK1DSYDG0.
        body (APIKeysUpdatePayloadV1):  Example: {'comments': 'Requested in
            https://example.slack.com/archives/C123/p456', 'name': 'My test API key', 'role_names':
            ['viewer', 'incident_creator'], 'team_ids': ['01FCNDV6P870EA6S7TK1DSYDG0'],
            'team_role_names': ['schedules_editor']}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIKeysUpdateResultV1 | ErrorResponse]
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
    body: APIKeysUpdatePayloadV1,
) -> APIKeysUpdateResultV1 | ErrorResponse | None:
    """Update API Keys V1

     Update an existing API key's name, roles, or team assignments. All fields must be provided (PUT
    semantics). The calling API key can only assign roles whose scopes are a subset of its own. An API
    key cannot edit itself, and the `api_keys_manage` role cannot be assigned via the API.

    This endpoint requires a valid API key with the `api_keys_manage` role at either the account level
    or team level.

    Args:
        id (str): Unique identifier of the API key to update Example: 01FCNDV6P870EA6S7TK1DSYDG0.
        body (APIKeysUpdatePayloadV1):  Example: {'comments': 'Requested in
            https://example.slack.com/archives/C123/p456', 'name': 'My test API key', 'role_names':
            ['viewer', 'incident_creator'], 'team_ids': ['01FCNDV6P870EA6S7TK1DSYDG0'],
            'team_role_names': ['schedules_editor']}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIKeysUpdateResultV1 | ErrorResponse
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
    body: APIKeysUpdatePayloadV1,
) -> Response[APIKeysUpdateResultV1 | ErrorResponse]:
    """Update API Keys V1

     Update an existing API key's name, roles, or team assignments. All fields must be provided (PUT
    semantics). The calling API key can only assign roles whose scopes are a subset of its own. An API
    key cannot edit itself, and the `api_keys_manage` role cannot be assigned via the API.

    This endpoint requires a valid API key with the `api_keys_manage` role at either the account level
    or team level.

    Args:
        id (str): Unique identifier of the API key to update Example: 01FCNDV6P870EA6S7TK1DSYDG0.
        body (APIKeysUpdatePayloadV1):  Example: {'comments': 'Requested in
            https://example.slack.com/archives/C123/p456', 'name': 'My test API key', 'role_names':
            ['viewer', 'incident_creator'], 'team_ids': ['01FCNDV6P870EA6S7TK1DSYDG0'],
            'team_role_names': ['schedules_editor']}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIKeysUpdateResultV1 | ErrorResponse]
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
    body: APIKeysUpdatePayloadV1,
) -> APIKeysUpdateResultV1 | ErrorResponse | None:
    """Update API Keys V1

     Update an existing API key's name, roles, or team assignments. All fields must be provided (PUT
    semantics). The calling API key can only assign roles whose scopes are a subset of its own. An API
    key cannot edit itself, and the `api_keys_manage` role cannot be assigned via the API.

    This endpoint requires a valid API key with the `api_keys_manage` role at either the account level
    or team level.

    Args:
        id (str): Unique identifier of the API key to update Example: 01FCNDV6P870EA6S7TK1DSYDG0.
        body (APIKeysUpdatePayloadV1):  Example: {'comments': 'Requested in
            https://example.slack.com/archives/C123/p456', 'name': 'My test API key', 'role_names':
            ['viewer', 'incident_creator'], 'team_ids': ['01FCNDV6P870EA6S7TK1DSYDG0'],
            'team_role_names': ['schedules_editor']}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIKeysUpdateResultV1 | ErrorResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
