"""Network member management commands"""

from typing import Optional

import typer
from rich.console import Console
from rich.json import JSON
from rich.panel import Panel
from rich.table import Table
from zero_tier_one_service_client.api.controller import (
    network_member_del_network_member,
    network_member_get_network_member,
    network_member_post_network_member,
    network_members_list_network_members,
)
from zero_tier_one_service_client.api.unstable import member_list_network_members_2
from zero_tier_one_service_client.models import ControllerNetworkMemberRequest

from .client import create_client

app = typer.Typer(help="Manage network members")
console = Console()


@app.command("list")
def list_members(
    network_id: str = typer.Argument(..., help="Network ID"),
    verbose: bool = typer.Option(
        False, "--verbose", "-v", help="Show detailed information"
    ),
    authorized_only: bool = typer.Option(
        False, "--authorized", "-a", help="Show only authorized members"
    ),
):
    """List all members in a network"""
    client = create_client()

    if verbose:
        # Use unstable endpoint for full member details
        response = member_list_network_members_2.sync_detailed(
            network_id=network_id, client=client
        )
        if response.status_code == 404:
            console.print(f"[red]Network {network_id} not found[/red]")
            raise typer.Exit(1)
        elif response.status_code != 200:
            console.print(f"[red]Error: {response.status_code}[/red]")
            raise typer.Exit(1)

        result = response.parsed
        if not result or not result.data:
            console.print("[yellow]No members found[/yellow]")
            return

        # Filter by authorization if requested
        members = result.data
        if authorized_only:
            members = [m for m in members if m.authorized]

        # Create summary table
        table = Table(
            title=f"Network Members ({len(members)} total, {result.meta.authorized_count} authorized)"
        )
        table.add_column("Node ID", style="cyan")
        table.add_column("Name")
        table.add_column("Authorized", style="green")
        table.add_column("IP Assignments")
        table.add_column("Last Seen")

        for member in members:
            table.add_row(
                member.id,
                member.name or "(unnamed)",
                "✓" if member.authorized else "✗",
                ", ".join(member.ip_assignments) if member.ip_assignments else "-",
                str(member.last_authorized_time)
                if member.last_authorized_time > 0
                else "Never",
            )

        console.print(table)
    else:
        # Just list member IDs with revision counters
        response = network_members_list_network_members.sync_detailed(
            network_id=network_id, client=client
        )
        if response.status_code == 404:
            console.print(f"[red]Network {network_id} not found[/red]")
            raise typer.Exit(1)
        elif response.status_code != 200:
            console.print(f"[red]Error: {response.status_code}[/red]")
            raise typer.Exit(1)

        members = response.parsed
        if not members:
            console.print("[yellow]No members found[/yellow]")
            return

        table = Table(title=f"Network Members ({len(members)} total)")
        table.add_column("Node ID", style="cyan")
        table.add_column("Revision")

        for node_id, revision in members.items():
            table.add_row(node_id, str(revision))

        console.print(table)


@app.command("show")
def show_member(
    network_id: str = typer.Argument(..., help="Network ID"),
    node_id: str = typer.Argument(..., help="Node/Member ID"),
    json_output: bool = typer.Option(False, "--json", help="Output as JSON"),
):
    """Show details of a specific network member"""
    client = create_client()

    response = network_member_get_network_member.sync_detailed(
        network_id=network_id, node_id=node_id, client=client
    )

    if response.status_code == 404:
        console.print(f"[red]Member {node_id} not found in network {network_id}[/red]")
        raise typer.Exit(1)
    elif response.status_code != 200:
        console.print(f"[red]Error: {response.status_code}[/red]")
        raise typer.Exit(1)

    member = response.parsed

    if json_output:
        import json

        console.print(JSON(json.dumps(member.to_dict())))
    else:
        table = Table(title=f"Member: {member.name or member.id}", show_header=False)
        table.add_column("Property", style="cyan", width=30)
        table.add_column("Value")

        table.add_row("Node ID", member.id)
        table.add_row("Address", member.address)
        table.add_row("Name", member.name or "(unnamed)")
        table.add_row("Authorized", "Yes" if member.authorized else "No")
        table.add_row("Active Bridge", "Yes" if member.active_bridge else "No")

        if member.ip_assignments:
            table.add_row("IP Assignments", "\n".join(member.ip_assignments))
        else:
            table.add_row("IP Assignments", "(none)")

        table.add_row(
            "No Auto-Assign IPs", "Yes" if member.no_auto_assign_ips else "No"
        )
        table.add_row("Creation Time", str(member.creation_time))
        table.add_row(
            "Last Authorized",
            str(member.last_authorized_time)
            if member.last_authorized_time > 0
            else "Never",
        )
        table.add_row("Revision", str(member.revision))

        if member.identity:
            table.add_row(
                "Identity",
                member.identity[:50] + "..."
                if len(member.identity) > 50
                else member.identity,
            )

        # Version info
        if member.v_major != -1:
            version = f"{member.v_major}.{member.v_minor}.{member.v_rev}"
            table.add_row("Version", version)

        console.print(table)


@app.command("authorize")
def authorize_member(
    network_id: str = typer.Argument(..., help="Network ID"),
    node_id: str = typer.Argument(..., help="Node/Member ID"),
    name: Optional[str] = typer.Option(None, "--name", "-n", help="Set member name"),
):
    """Authorize a member to join the network"""
    client = create_client()

    config = ControllerNetworkMemberRequest(
        authorized=True,
        name=name,
    )

    response = network_member_post_network_member.sync_detailed(
        network_id=network_id, node_id=node_id, client=client, body=config
    )

    if response.status_code == 404:
        console.print(f"[red]Network {network_id} or member {node_id} not found[/red]")
        raise typer.Exit(1)
    elif response.status_code != 200:
        console.print(f"[red]Error: {response.status_code}[/red]")
        raise typer.Exit(1)

    console.print(
        Panel(
            f"[green]Member authorized successfully![/green]\n\n"
            f"Node ID: [cyan]{node_id}[/cyan]\n"
            f"Network: {network_id}",
            title="✓ Success",
        )
    )


@app.command("deauthorize")
def deauthorize_member(
    network_id: str = typer.Argument(..., help="Network ID"),
    node_id: str = typer.Argument(..., help="Node/Member ID"),
):
    """Deauthorize a member from the network"""
    client = create_client()

    config = ControllerNetworkMemberRequest(
        authorized=False,
    )

    response = network_member_post_network_member.sync_detailed(
        network_id=network_id, node_id=node_id, client=client, body=config
    )

    if response.status_code == 404:
        console.print(f"[red]Network {network_id} or member {node_id} not found[/red]")
        raise typer.Exit(1)
    elif response.status_code != 200:
        console.print(f"[red]Error: {response.status_code}[/red]")
        raise typer.Exit(1)

    console.print(f"[green]Member {node_id} deauthorized successfully![/green]")


@app.command("set-ip")
def set_member_ip(
    network_id: str = typer.Argument(..., help="Network ID"),
    node_id: str = typer.Argument(..., help="Node/Member ID"),
    ip: str = typer.Argument(..., help="IP address to assign"),
    add: bool = typer.Option(
        False, "--add", help="Add to existing IPs instead of replacing"
    ),
):
    """Assign IP address(es) to a member"""
    client = create_client()

    # Get current member config if adding
    ip_assignments = [ip]
    if add:
        response = network_member_get_network_member.sync_detailed(
            network_id=network_id, node_id=node_id, client=client
        )
        if response.status_code == 200 and response.parsed.ip_assignments:
            ip_assignments = list(response.parsed.ip_assignments) + [ip]

    config = ControllerNetworkMemberRequest(
        ip_assignments=ip_assignments,
    )

    response = network_member_post_network_member.sync_detailed(
        network_id=network_id, node_id=node_id, client=client, body=config
    )

    if response.status_code == 404:
        console.print(f"[red]Network {network_id} or member {node_id} not found[/red]")
        raise typer.Exit(1)
    elif response.status_code != 200:
        console.print(f"[red]Error: {response.status_code}[/red]")
        raise typer.Exit(1)

    console.print(f"[green]IP address assigned successfully![/green]")
    console.print(f"Member {node_id} now has: {', '.join(ip_assignments)}")


@app.command("set-name")
def set_member_name(
    network_id: str = typer.Argument(..., help="Network ID"),
    node_id: str = typer.Argument(..., help="Node/Member ID"),
    name: str = typer.Argument(..., help="Name for the member"),
):
    """Set a friendly name for a member"""
    client = create_client()

    config = ControllerNetworkMemberRequest(
        name=name,
    )

    response = network_member_post_network_member.sync_detailed(
        network_id=network_id, node_id=node_id, client=client, body=config
    )

    if response.status_code == 404:
        console.print(f"[red]Network {network_id} or member {node_id} not found[/red]")
        raise typer.Exit(1)
    elif response.status_code != 200:
        console.print(f"[red]Error: {response.status_code}[/red]")
        raise typer.Exit(1)

    console.print(f"[green]Member name set to '{name}' successfully![/green]")


@app.command("delete")
def delete_member(
    network_id: str = typer.Argument(..., help="Network ID"),
    node_id: str = typer.Argument(..., help="Node/Member ID"),
    yes: bool = typer.Option(False, "--yes", "-y", help="Skip confirmation"),
):
    """Remove a member from the network"""
    client = create_client()

    if not yes:
        confirm = typer.confirm(
            f"Are you sure you want to remove member {node_id} from network {network_id}?"
        )
        if not confirm:
            console.print("[yellow]Cancelled[/yellow]")
            raise typer.Abort()

    response = network_member_del_network_member.sync_detailed(
        network_id=network_id, node_id=node_id, client=client
    )

    if response.status_code == 404:
        console.print(f"[red]Network {network_id} or member {node_id} not found[/red]")
        raise typer.Exit(1)
    elif response.status_code != 200:
        console.print(f"[red]Error: {response.status_code}[/red]")
        raise typer.Exit(1)

    console.print(f"[green]Member {node_id} removed successfully![/green]")


@app.command("bridge")
def set_bridge(
    network_id: str = typer.Argument(..., help="Network ID"),
    node_id: str = typer.Argument(..., help="Node/Member ID"),
    enable: bool = typer.Option(
        True, "--enable/--disable", help="Enable or disable bridge mode"
    ),
):
    """Enable or disable bridge mode for a member"""
    client = create_client()

    config = ControllerNetworkMemberRequest(
        active_bridge=enable,
    )

    response = network_member_post_network_member.sync_detailed(
        network_id=network_id, node_id=node_id, client=client, body=config
    )

    if response.status_code == 404:
        console.print(f"[red]Network {network_id} or member {node_id} not found[/red]")
        raise typer.Exit(1)
    elif response.status_code != 200:
        console.print(f"[red]Error: {response.status_code}[/red]")
        raise typer.Exit(1)

    action = "enabled" if enable else "disabled"
    console.print(f"[green]Bridge mode {action} for member {node_id}![/green]")
