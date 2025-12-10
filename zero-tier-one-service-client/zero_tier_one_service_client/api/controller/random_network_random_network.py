from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.controller_network import ControllerNetwork
from ...models.controller_network_request import ControllerNetworkRequest
from ...models.random_network_random_network_response_401 import RandomNetworkRandomNetworkResponse401
from ...models.random_network_random_network_response_404 import RandomNetworkRandomNetworkResponse404
from ...types import Response


def _get_kwargs(
    *,
    body: ControllerNetworkRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/controller/network",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ControllerNetwork | RandomNetworkRandomNetworkResponse401 | RandomNetworkRandomNetworkResponse404 | None:
    if response.status_code == 200:
        response_200 = ControllerNetwork.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = RandomNetworkRandomNetworkResponse401.from_dict(response.json())

        return response_401

    if response.status_code == 404:
        response_404 = RandomNetworkRandomNetworkResponse404.from_dict(response.json())

        return response_404

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ControllerNetwork | RandomNetworkRandomNetworkResponse401 | RandomNetworkRandomNetworkResponse404]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ControllerNetworkRequest,
) -> Response[ControllerNetwork | RandomNetworkRandomNetworkResponse401 | RandomNetworkRandomNetworkResponse404]:
    """Generate Random Network ID

     Create a new network with a random ID.

    Args:
        body (ControllerNetworkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ControllerNetwork | RandomNetworkRandomNetworkResponse401 | RandomNetworkRandomNetworkResponse404]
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
    body: ControllerNetworkRequest,
) -> ControllerNetwork | RandomNetworkRandomNetworkResponse401 | RandomNetworkRandomNetworkResponse404 | None:
    """Generate Random Network ID

     Create a new network with a random ID.

    Args:
        body (ControllerNetworkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ControllerNetwork | RandomNetworkRandomNetworkResponse401 | RandomNetworkRandomNetworkResponse404
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ControllerNetworkRequest,
) -> Response[ControllerNetwork | RandomNetworkRandomNetworkResponse401 | RandomNetworkRandomNetworkResponse404]:
    """Generate Random Network ID

     Create a new network with a random ID.

    Args:
        body (ControllerNetworkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ControllerNetwork | RandomNetworkRandomNetworkResponse401 | RandomNetworkRandomNetworkResponse404]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ControllerNetworkRequest,
) -> ControllerNetwork | RandomNetworkRandomNetworkResponse401 | RandomNetworkRandomNetworkResponse404 | None:
    """Generate Random Network ID

     Create a new network with a random ID.

    Args:
        body (ControllerNetworkRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ControllerNetwork | RandomNetworkRandomNetworkResponse401 | RandomNetworkRandomNetworkResponse404
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
