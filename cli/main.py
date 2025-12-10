"""ZeroTier Controller CLI - Main entry point"""

import typer
from rich.console import Console

from . import networks, members

app = typer.Typer(
    name="ztctl",
    help="ZeroTier Self-Hosted Controller Management CLI",
    add_completion=False,
)
console = Console()

# Add subcommands
app.add_typer(networks.app, name="network", help="Manage controller networks")
app.add_typer(members.app, name="member", help="Manage network members")


@app.command()
def status():
    """Show controller status and health"""
    from zero_tier_one_service_client.api.controller import (
        controller_read_controller_status,
    )
    from zero_tier_one_service_client.api.node_status import node_status_read_status
    from .client import create_client
    from rich.table import Table
    from rich.panel import Panel

    client = create_client()

    # Check controller status
    controller_response = controller_read_controller_status.sync_detailed(client=client)

    if controller_response.status_code == 401:
        console.print("[red]Error: Authentication failed. Check your auth token.[/red]")
        raise typer.Exit(1)
    elif controller_response.status_code != 200:
        console.print("[red]Error: This node is not configured as a controller.[/red]")
        console.print(f"Status code: {controller_response.status_code}")
        raise typer.Exit(1)

    controller = controller_response.parsed

    # Get node status
    node_response = node_status_read_status.sync_detailed(client=client)
    node = node_response.parsed if node_response.status_code == 200 else None

    # Display controller info
    table = Table(title="ZeroTier Controller Status", show_header=False)
    table.add_column("Property", style="cyan", width=25)
    table.add_column("Value")

    table.add_row("Controller", "✓ Active" if controller.controller else "✗ Inactive")
    table.add_row("API Version", str(controller.api_version))
    table.add_row("Database Ready", "✓ Yes" if controller.database_ready else "✗ No")
    table.add_row("Clock", str(controller.clock))

    if node:
        table.add_row("", "")  # Spacer
        table.add_row("[bold]Node Information[/bold]", "")
        table.add_row("Node ID", node.address)
        table.add_row("Version", node.version)
        table.add_row("Online", "✓ Yes" if node.online else "✗ No")
        table.add_row(
            "TCP Fallback", "Active" if node.tcp_fallback_active else "Inactive"
        )

    console.print(table)

    # Summary panel
    if controller.controller and controller.database_ready:
        console.print(
            Panel(
                "[green]Controller is running and ready to accept requests[/green]",
                title="✓ Healthy",
            )
        )
    else:
        console.print(
            Panel("[red]Controller is not fully operational[/red]", title="✗ Warning")
        )


@app.command()
def info():
    """Show information about this CLI tool"""
    console.print("[bold cyan]ZeroTier Controller CLI (ztctl)[/bold cyan]")
    console.print()
    console.print(
        "A command-line tool for managing self-hosted ZeroTier network controllers."
    )
    console.print()
    console.print("[bold]Configuration:[/bold]")
    console.print(
        "  Set ZT_AUTH_TOKEN environment variable or ensure ZeroTier is installed."
    )
    console.print()
    console.print("[bold]Configuration:[/bold]")
    console.print(
        "  Set ZT_AUTH_TOKEN environment variable or ensure ZeroTier is installed."
    )
    console.print("  Set ZT_API_URL to override default (http://localhost:9993)")
    console.print()
    console.print("[bold]Commands:[/bold]")
    console.print("  ztctl status                    - Show controller health")
    console.print("  ztctl network list              - List all networks")
    console.print("  ztctl network create            - Create a new network")
    console.print("  ztctl network show <id>         - Show network details")
    console.print("  ztctl member list <network>     - List network members")
    console.print("  ztctl member authorize <net> <node> - Authorize a member")
    console.print()
    console.print("[bold]Examples:[/bold]")
    console.print("  # Create a private network with auto IP assignment")
    console.print("  ztctl network create --name 'My Network' --cidr 10.0.0.0/24")
    console.print()
    console.print("  # List members and authorize one")
    console.print("  ztctl member list abc123... -v")
    console.print("  ztctl member authorize abc123... node456...")
    console.print()
    console.print("For more help, use: ztctl <command> --help")


def main():
    """Main entry point for the CLI"""
    app()


if __name__ == "__main__":
    main()
