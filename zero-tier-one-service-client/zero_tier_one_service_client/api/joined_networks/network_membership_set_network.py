from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.joined_network import JoinedNetwork
from ...models.joined_network_request import JoinedNetworkRequest
from ...models.network_membership_set_network_response_401 import NetworkMembershipSetNetworkResponse401
from ...models.network_membership_set_network_response_404 import NetworkMembershipSetNetworkResponse404
from ...types import Response


def _get_kwargs(
    network_id: str,
    *,
    body: JoinedNetworkRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/network/{network_id}".format(
            network_id=quote(str(network_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> JoinedNetwork | NetworkMembershipSetNetworkResponse401 | NetworkMembershipSetNetworkResponse404 | None:
    if response.status_code == 200:
        response_200 = JoinedNetwork.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = NetworkMembershipSetNetworkResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = NetworkMembershipSetNetworkResponse404.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[JoinedNetwork | NetworkMembershipSetNetworkResponse401 | NetworkMembershipSetNetworkResponse404]:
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
    body: JoinedNetworkRequest,
) -> Response[JoinedNetwork | NetworkMembershipSetNetworkResponse401 | NetworkMembershipSetNetworkResponse404]:
    """Join or Update Network Settings

    Args:
        network_id (str):
        body (JoinedNetworkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[JoinedNetwork | NetworkMembershipSetNetworkResponse401 | NetworkMembershipSetNetworkResponse404]
    """

    kwargs = _get_kwargs(
        network_id=network_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    network_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: JoinedNetworkRequest,
) -> JoinedNetwork | NetworkMembershipSetNetworkResponse401 | NetworkMembershipSetNetworkResponse404 | None:
    """Join or Update Network Settings

    Args:
        network_id (str):
        body (JoinedNetworkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        JoinedNetwork | NetworkMembershipSetNetworkResponse401 | NetworkMembershipSetNetworkResponse404
    """

    return sync_detailed(
        network_id=network_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    network_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: JoinedNetworkRequest,
) -> Response[JoinedNetwork | NetworkMembershipSetNetworkResponse401 | NetworkMembershipSetNetworkResponse404]:
    """Join or Update Network Settings

    Args:
        network_id (str):
        body (JoinedNetworkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[JoinedNetwork | NetworkMembershipSetNetworkResponse401 | NetworkMembershipSetNetworkResponse404]
    """

    kwargs = _get_kwargs(
        network_id=network_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    network_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: JoinedNetworkRequest,
) -> JoinedNetwork | NetworkMembershipSetNetworkResponse401 | NetworkMembershipSetNetworkResponse404 | None:
    """Join or Update Network Settings

    Args:
        network_id (str):
        body (JoinedNetworkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        JoinedNetwork | NetworkMembershipSetNetworkResponse401 | NetworkMembershipSetNetworkResponse404
    """

    return (
        await asyncio_detailed(
            network_id=network_id,
            client=client,
            body=body,
        )
    ).parsed
