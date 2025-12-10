from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.controller_network import ControllerNetwork
from ...models.network_read_network_response_401 import NetworkReadNetworkResponse401
from ...models.network_read_network_response_404 import NetworkReadNetworkResponse404
from ...types import Response


def _get_kwargs(
    network_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/controller/network/{network_id}".format(
            network_id=quote(str(network_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ControllerNetwork | NetworkReadNetworkResponse401 | NetworkReadNetworkResponse404 | None:
    if response.status_code == 200:
        response_200 = ControllerNetwork.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = NetworkReadNetworkResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = NetworkReadNetworkResponse404.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ControllerNetwork | NetworkReadNetworkResponse401 | NetworkReadNetworkResponse404]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    network_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ControllerNetwork | NetworkReadNetworkResponse401 | NetworkReadNetworkResponse404]:
    """Get Network by ID

     Get details for a network by its ID.

    Args:
        network_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ControllerNetwork | NetworkReadNetworkResponse401 | NetworkReadNetworkResponse404]
    """

    kwargs = _get_kwargs(
        network_id=network_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    network_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ControllerNetwork | NetworkReadNetworkResponse401 | NetworkReadNetworkResponse404 | None:
    """Get Network by ID

     Get details for a network by its ID.

    Args:
        network_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ControllerNetwork | NetworkReadNetworkResponse401 | NetworkReadNetworkResponse404
    """

    return sync_detailed(
        network_id=network_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    network_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ControllerNetwork | NetworkReadNetworkResponse401 | NetworkReadNetworkResponse404]:
    """Get Network by ID

     Get details for a network by its ID.

    Args:
        network_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ControllerNetwork | NetworkReadNetworkResponse401 | NetworkReadNetworkResponse404]
    """

    kwargs = _get_kwargs(
        network_id=network_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    network_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ControllerNetwork | NetworkReadNetworkResponse401 | NetworkReadNetworkResponse404 | None:
    """Get Network by ID

     Get details for a network by its ID.

    Args:
        network_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ControllerNetwork | NetworkReadNetworkResponse401 | NetworkReadNetworkResponse404
    """

    return (
        await asyncio_detailed(
            network_id=network_id,
            client=client,
        )
    ).parsed
