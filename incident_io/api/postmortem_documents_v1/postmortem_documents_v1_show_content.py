from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.postmortem_documents_show_content_result_v1 import (
    PostmortemDocumentsShowContentResultV1,
)
from ...types import Response


def _get_kwargs(
    id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/postmortem_documents/{id}/content".format(
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | PostmortemDocumentsShowContentResultV1 | None:
    if response.status_code == 200:
        response_200 = PostmortemDocumentsShowContentResultV1.from_dict(response.json())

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
) -> Response[ErrorResponse | PostmortemDocumentsShowContentResultV1]:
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
) -> Response[ErrorResponse | PostmortemDocumentsShowContentResultV1]:
    """ShowContent PostmortemDocuments V1

     Fetch the content of a post-mortem document, rendered as markdown.

    The response contains the full document content as a single markdown string. The markdown
    follows standard formatting and is structured to mirror the post-mortem as it appears in
    the incident.io dashboard:

    - **Headings** (`#`, `##`, `###`) for document title and sections
    - **Bold** and *italic* text formatting
    - Bullet lists and numbered lists
    - [Links](url) to external resources, Slack threads, and pull requests
    - Mentions of users, incidents, and catalog entries resolved to their display names
    - Custom field values rendered as labelled bullet lists
    - Timeline entries grouped by date with timestamps
    - Follow-ups with assignees and descriptions

    To preview what this markdown will look like for a given post-mortem, open the document
    in the incident.io dashboard and use the "Copy to clipboard" button. The copied content
    uses the same rendering pipeline as this endpoint.

    If you only need document metadata, use the Show or List endpoints instead.

    Args:
        id (str):  Example: 01FCNDV6P870EA6S7TK1DSYD5H.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PostmortemDocumentsShowContentResultV1]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponse | PostmortemDocumentsShowContentResultV1 | None:
    """ShowContent PostmortemDocuments V1

     Fetch the content of a post-mortem document, rendered as markdown.

    The response contains the full document content as a single markdown string. The markdown
    follows standard formatting and is structured to mirror the post-mortem as it appears in
    the incident.io dashboard:

    - **Headings** (`#`, `##`, `###`) for document title and sections
    - **Bold** and *italic* text formatting
    - Bullet lists and numbered lists
    - [Links](url) to external resources, Slack threads, and pull requests
    - Mentions of users, incidents, and catalog entries resolved to their display names
    - Custom field values rendered as labelled bullet lists
    - Timeline entries grouped by date with timestamps
    - Follow-ups with assignees and descriptions

    To preview what this markdown will look like for a given post-mortem, open the document
    in the incident.io dashboard and use the "Copy to clipboard" button. The copied content
    uses the same rendering pipeline as this endpoint.

    If you only need document metadata, use the Show or List endpoints instead.

    Args:
        id (str):  Example: 01FCNDV6P870EA6S7TK1DSYD5H.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PostmortemDocumentsShowContentResultV1
    """

    return sync_detailed(
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponse | PostmortemDocumentsShowContentResultV1]:
    """ShowContent PostmortemDocuments V1

     Fetch the content of a post-mortem document, rendered as markdown.

    The response contains the full document content as a single markdown string. The markdown
    follows standard formatting and is structured to mirror the post-mortem as it appears in
    the incident.io dashboard:

    - **Headings** (`#`, `##`, `###`) for document title and sections
    - **Bold** and *italic* text formatting
    - Bullet lists and numbered lists
    - [Links](url) to external resources, Slack threads, and pull requests
    - Mentions of users, incidents, and catalog entries resolved to their display names
    - Custom field values rendered as labelled bullet lists
    - Timeline entries grouped by date with timestamps
    - Follow-ups with assignees and descriptions

    To preview what this markdown will look like for a given post-mortem, open the document
    in the incident.io dashboard and use the "Copy to clipboard" button. The copied content
    uses the same rendering pipeline as this endpoint.

    If you only need document metadata, use the Show or List endpoints instead.

    Args:
        id (str):  Example: 01FCNDV6P870EA6S7TK1DSYD5H.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | PostmortemDocumentsShowContentResultV1]
    """

    kwargs = _get_kwargs(
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponse | PostmortemDocumentsShowContentResultV1 | None:
    """ShowContent PostmortemDocuments V1

     Fetch the content of a post-mortem document, rendered as markdown.

    The response contains the full document content as a single markdown string. The markdown
    follows standard formatting and is structured to mirror the post-mortem as it appears in
    the incident.io dashboard:

    - **Headings** (`#`, `##`, `###`) for document title and sections
    - **Bold** and *italic* text formatting
    - Bullet lists and numbered lists
    - [Links](url) to external resources, Slack threads, and pull requests
    - Mentions of users, incidents, and catalog entries resolved to their display names
    - Custom field values rendered as labelled bullet lists
    - Timeline entries grouped by date with timestamps
    - Follow-ups with assignees and descriptions

    To preview what this markdown will look like for a given post-mortem, open the document
    in the incident.io dashboard and use the "Copy to clipboard" button. The copied content
    uses the same rendering pipeline as this endpoint.

    If you only need document metadata, use the Show or List endpoints instead.

    Args:
        id (str):  Example: 01FCNDV6P870EA6S7TK1DSYD5H.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | PostmortemDocumentsShowContentResultV1
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
        )
    ).parsed
