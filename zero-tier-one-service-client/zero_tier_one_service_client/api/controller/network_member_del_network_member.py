from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.controller_network_member import ControllerNetworkMember
from ...models.network_member_del_network_member_response_401 import NetworkMemberDelNetworkMemberResponse401
from ...models.network_member_del_network_member_response_404 import NetworkMemberDelNetworkMemberResponse404
from ...types import Response


def _get_kwargs(
    network_id: str,
    node_id: str,
) -> dict[str, Any]:
    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/controller/network/{network_id}/member/{node_id}".format(
            network_id=quote(str(network_id), safe=""),
            node_id=quote(str(node_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> (
    ControllerNetworkMember | NetworkMemberDelNetworkMemberResponse401 | NetworkMemberDelNetworkMemberResponse404 | None
):
    if response.status_code == 200:
        response_200 = ControllerNetworkMember.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = NetworkMemberDelNetworkMemberResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = NetworkMemberDelNetworkMemberResponse404.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[
    ControllerNetworkMember | NetworkMemberDelNetworkMemberResponse401 | NetworkMemberDelNetworkMemberResponse404
]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    network_id: str,
    node_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    ControllerNetworkMember | NetworkMemberDelNetworkMemberResponse401 | NetworkMemberDelNetworkMemberResponse404
]:
    """Delete Network Member

    Args:
        network_id (str):
        node_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ControllerNetworkMember | NetworkMemberDelNetworkMemberResponse401 | NetworkMemberDelNetworkMemberResponse404]
    """

    kwargs = _get_kwargs(
        network_id=network_id,
        node_id=node_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    network_id: str,
    node_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> (
    ControllerNetworkMember | NetworkMemberDelNetworkMemberResponse401 | NetworkMemberDelNetworkMemberResponse404 | None
):
    """Delete Network Member

    Args:
        network_id (str):
        node_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ControllerNetworkMember | NetworkMemberDelNetworkMemberResponse401 | NetworkMemberDelNetworkMemberResponse404
    """

    return sync_detailed(
        network_id=network_id,
        node_id=node_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    network_id: str,
    node_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[
    ControllerNetworkMember | NetworkMemberDelNetworkMemberResponse401 | NetworkMemberDelNetworkMemberResponse404
]:
    """Delete Network Member

    Args:
        network_id (str):
        node_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ControllerNetworkMember | NetworkMemberDelNetworkMemberResponse401 | NetworkMemberDelNetworkMemberResponse404]
    """

    kwargs = _get_kwargs(
        network_id=network_id,
        node_id=node_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    network_id: str,
    node_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> (
    ControllerNetworkMember | NetworkMemberDelNetworkMemberResponse401 | NetworkMemberDelNetworkMemberResponse404 | None
):
    """Delete Network Member

    Args:
        network_id (str):
        node_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ControllerNetworkMember | NetworkMemberDelNetworkMemberResponse401 | NetworkMemberDelNetworkMemberResponse404
    """

    return (
        await asyncio_detailed(
            network_id=network_id,
            node_id=node_id,
            client=client,
        )
    ).parsed
