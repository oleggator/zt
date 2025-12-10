from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.node_peer_get_network_response_401 import NodePeerGetNetworkResponse401
from ...models.node_peer_get_network_response_404 import NodePeerGetNetworkResponse404
from ...models.peer import Peer
from ...types import Response


def _get_kwargs(
    network_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/peer/{network_id}".format(
            network_id=quote(str(network_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> NodePeerGetNetworkResponse401 | NodePeerGetNetworkResponse404 | Peer | None:
    if response.status_code == 200:
        response_200 = Peer.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = NodePeerGetNetworkResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = NodePeerGetNetworkResponse404.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[NodePeerGetNetworkResponse401 | NodePeerGetNetworkResponse404 | Peer]:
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
) -> Response[NodePeerGetNetworkResponse401 | NodePeerGetNetworkResponse404 | Peer]:
    """Get Joined Network by ID

     Get Peer by ID

    Args:
        network_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NodePeerGetNetworkResponse401 | NodePeerGetNetworkResponse404 | Peer]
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
) -> NodePeerGetNetworkResponse401 | NodePeerGetNetworkResponse404 | Peer | None:
    """Get Joined Network by ID

     Get Peer by ID

    Args:
        network_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NodePeerGetNetworkResponse401 | NodePeerGetNetworkResponse404 | Peer
    """

    return sync_detailed(
        network_id=network_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    network_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[NodePeerGetNetworkResponse401 | NodePeerGetNetworkResponse404 | Peer]:
    """Get Joined Network by ID

     Get Peer by ID

    Args:
        network_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NodePeerGetNetworkResponse401 | NodePeerGetNetworkResponse404 | Peer]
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
) -> NodePeerGetNetworkResponse401 | NodePeerGetNetworkResponse404 | Peer | None:
    """Get Joined Network by ID

     Get Peer by ID

    Args:
        network_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NodePeerGetNetworkResponse401 | NodePeerGetNetworkResponse404 | Peer
    """

    return (
        await asyncio_detailed(
            network_id=network_id,
            client=client,
        )
    ).parsed
