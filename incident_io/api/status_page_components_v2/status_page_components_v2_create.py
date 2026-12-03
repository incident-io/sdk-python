from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.status_page_components_create_payload_v2 import (
    StatusPageComponentsCreatePayloadV2,
)
from ...models.status_page_components_create_result_v2 import (
    StatusPageComponentsCreateResultV2,
)
from ...types import Response


def _get_kwargs(
    *,
    body: StatusPageComponentsCreatePayloadV2,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/status_page_components",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | StatusPageComponentsCreateResultV2 | None:
    if response.status_code == 201:
        response_201 = StatusPageComponentsCreateResultV2.from_dict(response.json())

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
) -> Response[ErrorResponse | StatusPageComponentsCreateResultV2]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: StatusPageComponentsCreatePayloadV2,
) -> Response[ErrorResponse | StatusPageComponentsCreateResultV2]:
    """Create Status Page Components V2

     Create a status page component. Placement on a page is controlled separately via status page
    structures.

    This endpoint requires an API key with the "Manage organization settings (e.g. custom fields)"
    scope.

    Args:
        body (StatusPageComponentsCreatePayloadV2):  Example: {'description': 'Our iOS app',
            'name': 'App'}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | StatusPageComponentsCreateResultV2]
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
    body: StatusPageComponentsCreatePayloadV2,
) -> ErrorResponse | StatusPageComponentsCreateResultV2 | None:
    """Create Status Page Components V2

     Create a status page component. Placement on a page is controlled separately via status page
    structures.

    This endpoint requires an API key with the "Manage organization settings (e.g. custom fields)"
    scope.

    Args:
        body (StatusPageComponentsCreatePayloadV2):  Example: {'description': 'Our iOS app',
            'name': 'App'}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | StatusPageComponentsCreateResultV2
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: StatusPageComponentsCreatePayloadV2,
) -> Response[ErrorResponse | StatusPageComponentsCreateResultV2]:
    """Create Status Page Components V2

     Create a status page component. Placement on a page is controlled separately via status page
    structures.

    This endpoint requires an API key with the "Manage organization settings (e.g. custom fields)"
    scope.

    Args:
        body (StatusPageComponentsCreatePayloadV2):  Example: {'description': 'Our iOS app',
            'name': 'App'}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | StatusPageComponentsCreateResultV2]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: StatusPageComponentsCreatePayloadV2,
) -> ErrorResponse | StatusPageComponentsCreateResultV2 | None:
    """Create Status Page Components V2

     Create a status page component. Placement on a page is controlled separately via status page
    structures.

    This endpoint requires an API key with the "Manage organization settings (e.g. custom fields)"
    scope.

    Args:
        body (StatusPageComponentsCreatePayloadV2):  Example: {'description': 'Our iOS app',
            'name': 'App'}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | StatusPageComponentsCreateResultV2
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
