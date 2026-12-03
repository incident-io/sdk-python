from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.status_pages_show_status_page_structure_result_v2 import (
    StatusPagesShowStatusPageStructureResultV2,
)
from ...types import Response


def _get_kwargs(
    status_page_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/status_page_structures/{status_page_id}".format(
            status_page_id=quote(str(status_page_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | StatusPagesShowStatusPageStructureResultV2 | None:
    if response.status_code == 200:
        response_200 = StatusPagesShowStatusPageStructureResultV2.from_dict(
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
) -> Response[ErrorResponse | StatusPagesShowStatusPageStructureResultV2]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    status_page_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponse | StatusPagesShowStatusPageStructureResultV2]:
    """ShowStatusPageStructure Status Pages V2

     Show the structure of a status page.

    This endpoint requires a valid API key but no specific scopes. Returns the components and component
    groups configured on a status page, with their display settings, and how the page shows uptime. Use
    this to find component IDs when specifying affected components for incidents or maintenance windows.

    Args:
        status_page_id (str): ID of the status page Example: abc123.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | StatusPagesShowStatusPageStructureResultV2]
    """

    kwargs = _get_kwargs(
        status_page_id=status_page_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    status_page_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponse | StatusPagesShowStatusPageStructureResultV2 | None:
    """ShowStatusPageStructure Status Pages V2

     Show the structure of a status page.

    This endpoint requires a valid API key but no specific scopes. Returns the components and component
    groups configured on a status page, with their display settings, and how the page shows uptime. Use
    this to find component IDs when specifying affected components for incidents or maintenance windows.

    Args:
        status_page_id (str): ID of the status page Example: abc123.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | StatusPagesShowStatusPageStructureResultV2
    """

    return sync_detailed(
        status_page_id=status_page_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    status_page_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponse | StatusPagesShowStatusPageStructureResultV2]:
    """ShowStatusPageStructure Status Pages V2

     Show the structure of a status page.

    This endpoint requires a valid API key but no specific scopes. Returns the components and component
    groups configured on a status page, with their display settings, and how the page shows uptime. Use
    this to find component IDs when specifying affected components for incidents or maintenance windows.

    Args:
        status_page_id (str): ID of the status page Example: abc123.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | StatusPagesShowStatusPageStructureResultV2]
    """

    kwargs = _get_kwargs(
        status_page_id=status_page_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    status_page_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponse | StatusPagesShowStatusPageStructureResultV2 | None:
    """ShowStatusPageStructure Status Pages V2

     Show the structure of a status page.

    This endpoint requires a valid API key but no specific scopes. Returns the components and component
    groups configured on a status page, with their display settings, and how the page shows uptime. Use
    this to find component IDs when specifying affected components for incidents or maintenance windows.

    Args:
        status_page_id (str): ID of the status page Example: abc123.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | StatusPagesShowStatusPageStructureResultV2
    """

    return (
        await asyncio_detailed(
            status_page_id=status_page_id,
            client=client,
        )
    ).parsed
