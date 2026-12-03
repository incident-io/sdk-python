from http import HTTPStatus
from typing import Any, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.catalog_bulk_archive_entries_payload_v3 import (
    CatalogBulkArchiveEntriesPayloadV3,
)
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    *,
    body: CatalogBulkArchiveEntriesPayloadV3,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v3/catalog_entries/actions/bulk_archive",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ErrorResponse | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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
) -> Response[Any | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CatalogBulkArchiveEntriesPayloadV3,
) -> Response[Any | ErrorResponse]:
    """BulkArchiveEntries Catalog V3

     Archive up to 250 entries of one catalog type in a single request. This has the same effect as
    deleting each entry individually. This operation is atomic: if the request fails, no entries are
    archived.

    Entries that don't exist, are already archived, or belong to a different catalog type are skipped
    and don't fail the request. If any of the entries set attributes that you don't have permission to
    clear, the request fails with a 403 that lists those entries, and no entries are archived. If alert
    rules depend on any of the entries, the request fails with a 422 that lists those rules, and no
    entries are archived.

    Args:
        body (CatalogBulkArchiveEntriesPayloadV3):  Example: {'catalog_type_id':
            '01GW2G3V0S59R238FAHPDS1R66', 'entry_ids': ['01GW2G3V0S59R238FAHPDS1R67',
            '01GW2G3V0S59R238FAHPDS1R68']}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorResponse]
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
    body: CatalogBulkArchiveEntriesPayloadV3,
) -> Any | ErrorResponse | None:
    """BulkArchiveEntries Catalog V3

     Archive up to 250 entries of one catalog type in a single request. This has the same effect as
    deleting each entry individually. This operation is atomic: if the request fails, no entries are
    archived.

    Entries that don't exist, are already archived, or belong to a different catalog type are skipped
    and don't fail the request. If any of the entries set attributes that you don't have permission to
    clear, the request fails with a 403 that lists those entries, and no entries are archived. If alert
    rules depend on any of the entries, the request fails with a 422 that lists those rules, and no
    entries are archived.

    Args:
        body (CatalogBulkArchiveEntriesPayloadV3):  Example: {'catalog_type_id':
            '01GW2G3V0S59R238FAHPDS1R66', 'entry_ids': ['01GW2G3V0S59R238FAHPDS1R67',
            '01GW2G3V0S59R238FAHPDS1R68']}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CatalogBulkArchiveEntriesPayloadV3,
) -> Response[Any | ErrorResponse]:
    """BulkArchiveEntries Catalog V3

     Archive up to 250 entries of one catalog type in a single request. This has the same effect as
    deleting each entry individually. This operation is atomic: if the request fails, no entries are
    archived.

    Entries that don't exist, are already archived, or belong to a different catalog type are skipped
    and don't fail the request. If any of the entries set attributes that you don't have permission to
    clear, the request fails with a 403 that lists those entries, and no entries are archived. If alert
    rules depend on any of the entries, the request fails with a 422 that lists those rules, and no
    entries are archived.

    Args:
        body (CatalogBulkArchiveEntriesPayloadV3):  Example: {'catalog_type_id':
            '01GW2G3V0S59R238FAHPDS1R66', 'entry_ids': ['01GW2G3V0S59R238FAHPDS1R67',
            '01GW2G3V0S59R238FAHPDS1R68']}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CatalogBulkArchiveEntriesPayloadV3,
) -> Any | ErrorResponse | None:
    """BulkArchiveEntries Catalog V3

     Archive up to 250 entries of one catalog type in a single request. This has the same effect as
    deleting each entry individually. This operation is atomic: if the request fails, no entries are
    archived.

    Entries that don't exist, are already archived, or belong to a different catalog type are skipped
    and don't fail the request. If any of the entries set attributes that you don't have permission to
    clear, the request fails with a 403 that lists those entries, and no entries are archived. If alert
    rules depend on any of the entries, the request fails with a 422 that lists those rules, and no
    entries are archived.

    Args:
        body (CatalogBulkArchiveEntriesPayloadV3):  Example: {'catalog_type_id':
            '01GW2G3V0S59R238FAHPDS1R66', 'entry_ids': ['01GW2G3V0S59R238FAHPDS1R67',
            '01GW2G3V0S59R238FAHPDS1R68']}.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
