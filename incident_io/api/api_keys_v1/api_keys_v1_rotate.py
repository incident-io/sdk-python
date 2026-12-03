from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_keys_rotate_payload_v1 import APIKeysRotatePayloadV1
from ...models.api_keys_rotate_result_v1 import APIKeysRotateResultV1
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    id: str,
    *,
    body: APIKeysRotatePayloadV1,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/api_keys/{id}/actions/rotate".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> APIKeysRotateResultV1 | ErrorResponse | None:
    if response.status_code == 201:
        response_201 = APIKeysRotateResultV1.from_dict(response.json())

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
) -> Response[APIKeysRotateResultV1 | ErrorResponse]:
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
    body: APIKeysRotatePayloadV1,
) -> Response[APIKeysRotateResultV1 | ErrorResponse]:
    """Rotate API Keys V1

     Rotate the access token for an API key. This generates a new bearer token and optionally keeps the
    old token valid for a configurable grace period (up to 60 minutes), allowing a seamless rollover
    without downtime. The calling API key must have all the scopes of the key being rotated.

    This endpoint requires a valid API key with the `api_keys_manage` role at either the account level
    or team level.

    Args:
        id (str): Unique identifier of the API key to rotate Example: 01FCNDV6P870EA6S7TK1DSYDG0.
        body (APIKeysRotatePayloadV1):  Example: {'expires_at': '2022-08-17T13:28:57.801578Z',
            'grace_period_minutes': 30}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIKeysRotateResultV1 | ErrorResponse]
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
    body: APIKeysRotatePayloadV1,
) -> APIKeysRotateResultV1 | ErrorResponse | None:
    """Rotate API Keys V1

     Rotate the access token for an API key. This generates a new bearer token and optionally keeps the
    old token valid for a configurable grace period (up to 60 minutes), allowing a seamless rollover
    without downtime. The calling API key must have all the scopes of the key being rotated.

    This endpoint requires a valid API key with the `api_keys_manage` role at either the account level
    or team level.

    Args:
        id (str): Unique identifier of the API key to rotate Example: 01FCNDV6P870EA6S7TK1DSYDG0.
        body (APIKeysRotatePayloadV1):  Example: {'expires_at': '2022-08-17T13:28:57.801578Z',
            'grace_period_minutes': 30}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIKeysRotateResultV1 | ErrorResponse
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
    body: APIKeysRotatePayloadV1,
) -> Response[APIKeysRotateResultV1 | ErrorResponse]:
    """Rotate API Keys V1

     Rotate the access token for an API key. This generates a new bearer token and optionally keeps the
    old token valid for a configurable grace period (up to 60 minutes), allowing a seamless rollover
    without downtime. The calling API key must have all the scopes of the key being rotated.

    This endpoint requires a valid API key with the `api_keys_manage` role at either the account level
    or team level.

    Args:
        id (str): Unique identifier of the API key to rotate Example: 01FCNDV6P870EA6S7TK1DSYDG0.
        body (APIKeysRotatePayloadV1):  Example: {'expires_at': '2022-08-17T13:28:57.801578Z',
            'grace_period_minutes': 30}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[APIKeysRotateResultV1 | ErrorResponse]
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
    body: APIKeysRotatePayloadV1,
) -> APIKeysRotateResultV1 | ErrorResponse | None:
    """Rotate API Keys V1

     Rotate the access token for an API key. This generates a new bearer token and optionally keeps the
    old token valid for a configurable grace period (up to 60 minutes), allowing a seamless rollover
    without downtime. The calling API key must have all the scopes of the key being rotated.

    This endpoint requires a valid API key with the `api_keys_manage` role at either the account level
    or team level.

    Args:
        id (str): Unique identifier of the API key to rotate Example: 01FCNDV6P870EA6S7TK1DSYDG0.
        body (APIKeysRotatePayloadV1):  Example: {'expires_at': '2022-08-17T13:28:57.801578Z',
            'grace_period_minutes': 30}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        APIKeysRotateResultV1 | ErrorResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed
