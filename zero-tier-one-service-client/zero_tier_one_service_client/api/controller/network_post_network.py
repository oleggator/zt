from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.controller_network import ControllerNetwork
from ...models.controller_network_request import ControllerNetworkRequest
from ...models.network_post_network_response_401 import NetworkPostNetworkResponse401
from ...models.network_post_network_response_404 import NetworkPostNetworkResponse404
from ...types import Response


def _get_kwargs(
    network_id: str,
    *,
    body: ControllerNetworkRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/controller/network/{network_id}".format(
            network_id=quote(str(network_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ControllerNetwork | NetworkPostNetworkResponse401 | NetworkPostNetworkResponse404 | None:
    if response.status_code == 200:
        response_200 = ControllerNetwork.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = NetworkPostNetworkResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = NetworkPostNetworkResponse404.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ControllerNetwork | NetworkPostNetworkResponse401 | NetworkPostNetworkResponse404]:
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
    body: ControllerNetworkRequest,
) -> Response[ControllerNetwork | NetworkPostNetworkResponse401 | NetworkPostNetworkResponse404]:
    """Create or Update Network

    Args:
        network_id (str):
        body (ControllerNetworkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ControllerNetwork | NetworkPostNetworkResponse401 | NetworkPostNetworkResponse404]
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
    body: ControllerNetworkRequest,
) -> ControllerNetwork | NetworkPostNetworkResponse401 | NetworkPostNetworkResponse404 | None:
    """Create or Update Network

    Args:
        network_id (str):
        body (ControllerNetworkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ControllerNetwork | NetworkPostNetworkResponse401 | NetworkPostNetworkResponse404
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
    body: ControllerNetworkRequest,
) -> Response[ControllerNetwork | NetworkPostNetworkResponse401 | NetworkPostNetworkResponse404]:
    """Create or Update Network

    Args:
        network_id (str):
        body (ControllerNetworkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ControllerNetwork | NetworkPostNetworkResponse401 | NetworkPostNetworkResponse404]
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
    body: ControllerNetworkRequest,
) -> ControllerNetwork | NetworkPostNetworkResponse401 | NetworkPostNetworkResponse404 | None:
    """Create or Update Network

    Args:
        network_id (str):
        body (ControllerNetworkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ControllerNetwork | NetworkPostNetworkResponse401 | NetworkPostNetworkResponse404
    """

    return (
        await asyncio_detailed(
            network_id=network_id,
            client=client,
            body=body,
        )
    ).parsed
