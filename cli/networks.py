"""Network management commands"""

from typing import Optional

import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.json import JSON

from zero_tier_one_service_client.api.controller import (
    network_read_networks,
    network_read_network,
    network_post_network,
    network_delete_network,
    random_network_random_network,
)
from zero_tier_one_service_client.api.unstable import network_read_networks_2
from zero_tier_one_service_client.models import (
    ControllerNetworkRequest,
    ControllerNetworkRequestV4AssignMode,
    ControllerNetworkRequestV6AssignMode,
)
from .client import create_client

app = typer.Typer(help="Manage controller networks")
console = Console()


@app.command("list")
def list_networks(
    verbose: bool = typer.Option(
        False, "--verbose", "-v", help="Show detailed information"
    ),
):
    """List all networks on this controller"""
    client = create_client()

    if verbose:
        # Use unstable endpoint for full details
        response = network_read_networks_2.sync_detailed(client=client)
        if response.status_code != 200:
            console.print(f"[red]Error: {response.status_code}[/red]")
            raise typer.Exit(1)

        result = response.parsed
        if not result or not result.data:
            console.print("[yellow]No networks found[/yellow]")
            return

        for network in result.data:
            table = Table(
                title=f"Network: {network.name or network.id}", show_header=False
            )
            table.add_column("Property", style="cyan")
            table.add_column("Value")

            table.add_row("ID", network.id)
            table.add_row("Name", network.name or "(unnamed)")
            table.add_row("Private", "Yes" if network.private else "No")
            table.add_row("MTU", str(network.mtu))
            table.add_row(
                "Broadcast", "Enabled" if network.enable_broadcast else "Disabled"
            )
            table.add_row("Multicast Limit", str(network.multicast_limit))

            # IP Assignment
            if network.ip_assignment_pools:
                pools = ", ".join(
                    [
                        f"{p.ip_range_start} - {p.ip_range_end}"
                        for p in network.ip_assignment_pools
                    ]
                )
                table.add_row("IP Pools", pools)

            # Routes
            if network.routes:
                routes = ", ".join(
                    [
                        f"{r.target}" + (f" via {r.via}" if r.via else "")
                        for r in network.routes
                    ]
                )
                table.add_row("Routes", routes)

            console.print(table)
            console.print()
    else:
        # Just list IDs
        response = network_read_networks.sync_detailed(client=client)
        if response.status_code != 200:
            console.print(f"[red]Error: {response.status_code}[/red]")
            raise typer.Exit(1)

        network_ids = response.parsed
        if not network_ids:
            console.print("[yellow]No networks found[/yellow]")
            return

        table = Table(title="Networks")
        table.add_column("Network ID", style="cyan")

        for network_id in network_ids:
            table.add_row(network_id)

        console.print(table)


@app.command("show")
def show_network(
    network_id: str = typer.Argument(..., help="Network ID"),
    json_output: bool = typer.Option(False, "--json", help="Output as JSON"),
):
    """Show details of a specific network"""
    client = create_client()

    response = network_read_network.sync_detailed(network_id=network_id, client=client)
    if response.status_code == 404:
        console.print(f"[red]Network {network_id} not found[/red]")
        raise typer.Exit(1)
    elif response.status_code != 200:
        console.print(f"[red]Error: {response.status_code}[/red]")
        raise typer.Exit(1)

    network = response.parsed

    if json_output:
        # Output raw JSON
        import json

        console.print(JSON(json.dumps(network.to_dict())))
    else:
        # Pretty table output
        table = Table(title=f"Network: {network.name or network.id}", show_header=False)
        table.add_column("Property", style="cyan", width=25)
        table.add_column("Value")

        table.add_row("ID", network.id)
        table.add_row("Network ID", network.nwid)
        table.add_row("Name", network.name or "(unnamed)")
        table.add_row("Private", "Yes" if network.private else "No")
        table.add_row("MTU", str(network.mtu))
        table.add_row(
            "Broadcast", "Enabled" if network.enable_broadcast else "Disabled"
        )
        table.add_row("Multicast Limit", str(network.multicast_limit))
        table.add_row("Revision", str(network.revision))
        table.add_row("Creation Time", str(network.creation_time))

        # IP Assignment Pools
        if network.ip_assignment_pools:
            pools = "\n".join(
                [
                    f"{p.ip_range_start} - {p.ip_range_end}"
                    for p in network.ip_assignment_pools
                ]
            )
            table.add_row("IP Assignment Pools", pools)

        # IPv4 Assignment Mode
        if network.v4_assign_mode:
            table.add_row(
                "IPv4 Auto-assign", "Yes" if network.v4_assign_mode.zt else "No"
            )

        # IPv6 Assignment Mode
        if network.v6_assign_mode:
            modes = []
            if network.v6_assign_mode.zt:
                modes.append("ZeroTier")
            if network.v6_assign_mode.rfc4193:
                modes.append("RFC4193")
            if network.v6_assign_mode.six_plane:
                modes.append("6PLANE")
            table.add_row("IPv6 Assignment", ", ".join(modes) if modes else "None")

        # Routes
        if network.routes:
            routes = "\n".join(
                [
                    f"{r.target}" + (f" via {r.via}" if r.via else "")
                    for r in network.routes
                ]
            )
            table.add_row("Routes", routes)

        # DNS
        if network.dns and not isinstance(network.dns, list):
            table.add_row("DNS Domain", network.dns.domain or "(none)")
            if network.dns.servers:
                table.add_row("DNS Servers", ", ".join(network.dns.servers))

        console.print(table)


@app.command("create")
def create_network(
    name: str = typer.Option(..., "--name", "-n", help="Network name"),
    private: bool = typer.Option(
        True, "--private/--public", help="Make network private (requires authorization)"
    ),
    cidr: Optional[str] = typer.Option(
        None, "--cidr", help="IP range in CIDR notation (e.g., 10.0.0.0/24)"
    ),
    auto_assign: bool = typer.Option(
        True, "--auto-assign/--no-auto-assign", help="Auto-assign IPs to members"
    ),
):
    """Create a new network with a random ID"""
    client = create_client()

    # Get controller status to get node ID
    from zero_tier_one_service_client.api.controller import (
        controller_read_controller_status,
    )

    status_response = controller_read_controller_status.sync_detailed(client=client)
    if status_response.status_code != 200:
        console.print("[red]Error: This node is not configured as a controller[/red]")
        raise typer.Exit(1)

    # Prepare network configuration
    config = ControllerNetworkRequest(
        name=name,
        private=private,
        enable_broadcast=True,
        mtu=2800,
        multicast_limit=32,
        v4_assign_mode=ControllerNetworkRequestV4AssignMode(zt=auto_assign),
        v6_assign_mode=ControllerNetworkRequestV6AssignMode(
            zt=False, rfc4193=auto_assign, six_plane=False
        ),
        routes=[],
        ip_assignment_pools=[],
    )

    # Add IP pool if CIDR provided
    if cidr:
        from ipaddress import ip_network

        try:
            network = ip_network(cidr, strict=False)
            # Use first and last usable addresses (skip network and broadcast)
            hosts = list(network.hosts())
            if hosts:
                start_ip = str(hosts[0])
                end_ip = str(hosts[-1])
                config.ip_assignment_pools = [
                    {"ipRangeStart": start_ip, "ipRangeEnd": end_ip}
                ]
                # Add route for the network
                config.routes = [{"target": str(network), "via": None}]
        except Exception as e:
            console.print(f"[red]Invalid CIDR: {e}[/red]")
            raise typer.Exit(1)

    # Create network
    response = random_network_random_network.sync_detailed(client=client, body=config)

    if response.status_code != 200:
        console.print(f"[red]Error creating network: {response.status_code}[/red]")
        raise typer.Exit(1)

    network = response.parsed
    console.print(
        Panel(
            f"[green]Network created successfully![/green]\n\n"
            f"Network ID: [cyan]{network.id}[/cyan]\n"
            f"Name: {network.name}\n"
            f"Private: {'Yes' if network.private else 'No'}",
            title="✓ Success",
        )
    )


@app.command("update")
def update_network(
    network_id: str = typer.Argument(..., help="Network ID"),
    name: Optional[str] = typer.Option(None, "--name", "-n", help="Network name"),
    private: Optional[bool] = typer.Option(
        None, "--private/--public", help="Make network private"
    ),
    add_route: Optional[str] = typer.Option(
        None, "--add-route", help="Add route (format: target[,via])"
    ),
):
    """Update an existing network"""
    client = create_client()

    # First get current network config
    response = network_read_network.sync_detailed(network_id=network_id, client=client)
    if response.status_code == 404:
        console.print(f"[red]Network {network_id} not found[/red]")
        raise typer.Exit(1)
    elif response.status_code != 200:
        console.print(f"[red]Error: {response.status_code}[/red]")
        raise typer.Exit(1)

    current = response.parsed

    # Build update request with changes
    config = ControllerNetworkRequest(
        name=name if name is not None else current.name,
        private=private if private is not None else current.private,
        enable_broadcast=current.enable_broadcast,
        mtu=current.mtu,
        multicast_limit=current.multicast_limit,
        v4_assign_mode=current.v4_assign_mode,
        v6_assign_mode=current.v6_assign_mode,
        routes=[r.to_dict() for r in current.routes],
        ip_assignment_pools=[p.to_dict() for p in current.ip_assignment_pools],
    )

    # Add new route if specified
    if add_route:
        parts = add_route.split(",")
        target = parts[0].strip()
        via = parts[1].strip() if len(parts) > 1 else None
        config.routes.append({"target": target, "via": via})

    # Update network
    update_response = network_post_network.sync_detailed(
        network_id=network_id, client=client, body=config
    )

    if update_response.status_code != 200:
        console.print(
            f"[red]Error updating network: {update_response.status_code}[/red]"
        )
        raise typer.Exit(1)

    console.print(f"[green]Network {network_id} updated successfully![/green]")


@app.command("delete")
def delete_network(
    network_id: str = typer.Argument(..., help="Network ID"),
    yes: bool = typer.Option(False, "--yes", "-y", help="Skip confirmation"),
):
    """Delete a network"""
    client = create_client()

    if not yes:
        confirm = typer.confirm(
            f"Are you sure you want to delete network {network_id}?"
        )
        if not confirm:
            console.print("[yellow]Cancelled[/yellow]")
            raise typer.Abort()

    response = network_delete_network.sync_detailed(
        network_id=network_id, client=client
    )

    response = network_delete_network.sync_detailed(
        network_id=network_id, client=client
    )

    if response.status_code == 404:
        console.print(f"[red]Network {network_id} not found[/red]")
        raise typer.Exit(1)
    elif response.status_code != 200:
        console.print(f"[red]Error: {response.status_code}[/red]")
        raise typer.Exit(1)

    console.print(f"[green]Network {network_id} deleted successfully![/green]")
