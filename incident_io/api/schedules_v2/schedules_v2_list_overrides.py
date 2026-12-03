from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.schedules_list_overrides_result_v2 import SchedulesListOverridesResultV2
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    schedule_id: str,
    rotation_id: str | Unset = UNSET,
    layer_id: str | Unset = UNSET,
    page_size: int | Unset = 25,
    after: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["schedule_id"] = schedule_id

    params["rotation_id"] = rotation_id

    params["layer_id"] = layer_id

    params["page_size"] = page_size

    params["after"] = after

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/schedule_overrides",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | SchedulesListOverridesResultV2 | None:
    if response.status_code == 200:
        response_200 = SchedulesListOverridesResultV2.from_dict(response.json())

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
) -> Response[ErrorResponse | SchedulesListOverridesResultV2]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    schedule_id: str,
    rotation_id: str | Unset = UNSET,
    layer_id: str | Unset = UNSET,
    page_size: int | Unset = 25,
    after: str | Unset = UNSET,
) -> Response[ErrorResponse | SchedulesListOverridesResultV2]:
    """ListOverrides Schedules V2

     List the overrides on a schedule.

    Overrides are one-off changes layered on top of the rotations, such as someone
    covering a colleague's shift. This returns the overrides themselves: to see the
    effective schedule with overrides already merged in, use the schedule entries
    endpoint instead.

    Overrides belong to a specific layer of a specific rotation, so you can narrow the
    results with `rotation_id` and `layer_id`.

    Archived overrides are not returned.

    Args:
        schedule_id (str): The ID of the schedule to get overrides for. Example:
            01FDAG4SAP5TYPT98WGR2N7W91.
        rotation_id (str | Unset): If set, only return overrides on this rotation. Example:
            01FDAG4SAP5TYPT98WGR2N7W91.
        layer_id (str | Unset): If set, only return overrides on this layer. Example:
            01FDAG4SAP5TYPT98WGR2N7W91.
        page_size (int | Unset): Integer number of records to return Default: 25. Example: 25.
        after (str | Unset): An override's ID. This endpoint will return a list of overrides after
            this ID in relation to the API response order. Example: 01FDAG4SAP5TYPT98WGR2N7W91.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SchedulesListOverridesResultV2]
    """

    kwargs = _get_kwargs(
        schedule_id=schedule_id,
        rotation_id=rotation_id,
        layer_id=layer_id,
        page_size=page_size,
        after=after,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    schedule_id: str,
    rotation_id: str | Unset = UNSET,
    layer_id: str | Unset = UNSET,
    page_size: int | Unset = 25,
    after: str | Unset = UNSET,
) -> ErrorResponse | SchedulesListOverridesResultV2 | None:
    """ListOverrides Schedules V2

     List the overrides on a schedule.

    Overrides are one-off changes layered on top of the rotations, such as someone
    covering a colleague's shift. This returns the overrides themselves: to see the
    effective schedule with overrides already merged in, use the schedule entries
    endpoint instead.

    Overrides belong to a specific layer of a specific rotation, so you can narrow the
    results with `rotation_id` and `layer_id`.

    Archived overrides are not returned.

    Args:
        schedule_id (str): The ID of the schedule to get overrides for. Example:
            01FDAG4SAP5TYPT98WGR2N7W91.
        rotation_id (str | Unset): If set, only return overrides on this rotation. Example:
            01FDAG4SAP5TYPT98WGR2N7W91.
        layer_id (str | Unset): If set, only return overrides on this layer. Example:
            01FDAG4SAP5TYPT98WGR2N7W91.
        page_size (int | Unset): Integer number of records to return Default: 25. Example: 25.
        after (str | Unset): An override's ID. This endpoint will return a list of overrides after
            this ID in relation to the API response order. Example: 01FDAG4SAP5TYPT98WGR2N7W91.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SchedulesListOverridesResultV2
    """

    return sync_detailed(
        client=client,
        schedule_id=schedule_id,
        rotation_id=rotation_id,
        layer_id=layer_id,
        page_size=page_size,
        after=after,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    schedule_id: str,
    rotation_id: str | Unset = UNSET,
    layer_id: str | Unset = UNSET,
    page_size: int | Unset = 25,
    after: str | Unset = UNSET,
) -> Response[ErrorResponse | SchedulesListOverridesResultV2]:
    """ListOverrides Schedules V2

     List the overrides on a schedule.

    Overrides are one-off changes layered on top of the rotations, such as someone
    covering a colleague's shift. This returns the overrides themselves: to see the
    effective schedule with overrides already merged in, use the schedule entries
    endpoint instead.

    Overrides belong to a specific layer of a specific rotation, so you can narrow the
    results with `rotation_id` and `layer_id`.

    Archived overrides are not returned.

    Args:
        schedule_id (str): The ID of the schedule to get overrides for. Example:
            01FDAG4SAP5TYPT98WGR2N7W91.
        rotation_id (str | Unset): If set, only return overrides on this rotation. Example:
            01FDAG4SAP5TYPT98WGR2N7W91.
        layer_id (str | Unset): If set, only return overrides on this layer. Example:
            01FDAG4SAP5TYPT98WGR2N7W91.
        page_size (int | Unset): Integer number of records to return Default: 25. Example: 25.
        after (str | Unset): An override's ID. This endpoint will return a list of overrides after
            this ID in relation to the API response order. Example: 01FDAG4SAP5TYPT98WGR2N7W91.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SchedulesListOverridesResultV2]
    """

    kwargs = _get_kwargs(
        schedule_id=schedule_id,
        rotation_id=rotation_id,
        layer_id=layer_id,
        page_size=page_size,
        after=after,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    schedule_id: str,
    rotation_id: str | Unset = UNSET,
    layer_id: str | Unset = UNSET,
    page_size: int | Unset = 25,
    after: str | Unset = UNSET,
) -> ErrorResponse | SchedulesListOverridesResultV2 | None:
    """ListOverrides Schedules V2

     List the overrides on a schedule.

    Overrides are one-off changes layered on top of the rotations, such as someone
    covering a colleague's shift. This returns the overrides themselves: to see the
    effective schedule with overrides already merged in, use the schedule entries
    endpoint instead.

    Overrides belong to a specific layer of a specific rotation, so you can narrow the
    results with `rotation_id` and `layer_id`.

    Archived overrides are not returned.

    Args:
        schedule_id (str): The ID of the schedule to get overrides for. Example:
            01FDAG4SAP5TYPT98WGR2N7W91.
        rotation_id (str | Unset): If set, only return overrides on this rotation. Example:
            01FDAG4SAP5TYPT98WGR2N7W91.
        layer_id (str | Unset): If set, only return overrides on this layer. Example:
            01FDAG4SAP5TYPT98WGR2N7W91.
        page_size (int | Unset): Integer number of records to return Default: 25. Example: 25.
        after (str | Unset): An override's ID. This endpoint will return a list of overrides after
            this ID in relation to the API response order. Example: 01FDAG4SAP5TYPT98WGR2N7W91.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SchedulesListOverridesResultV2
    """

    return (
        await asyncio_detailed(
            client=client,
            schedule_id=schedule_id,
            rotation_id=rotation_id,
            layer_id=layer_id,
            page_size=page_size,
            after=after,
        )
    ).parsed
