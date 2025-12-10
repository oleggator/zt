"""Client configuration and initialization"""

import os
import sys
from pathlib import Path
from typing import Optional

from rich.console import Console

console = Console()


def get_auth_token() -> str:
    """Get ZeroTier auth token from environment or file"""
    # Try environment variable first
    token = os.environ.get("ZT_AUTH_TOKEN")
    if token:
        return token

    # Try default locations
    token_paths = []

    if sys.platform == "darwin":
        token_paths.append(
            Path.home() / "Library/Application Support/ZeroTier/authtoken.secret"
        )
    elif sys.platform == "win32":
        token_paths.append(Path("C:/ProgramData/ZeroTier/One/authtoken.secret"))
    else:  # Linux and others
        token_paths.append(Path("/var/lib/zerotier-one/authtoken.secret"))

    # Check each path
    for path in token_paths:
        if path.exists():
            try:
                return path.read_text().strip()
            except Exception as e:
                console.print(
                    f"[yellow]Warning: Could not read token from {path}: {e}[/yellow]"
                )

    console.print("[red]Error: No auth token found![/red]")
    console.print(
        "Set ZT_AUTH_TOKEN environment variable or ensure ZeroTier is installed."
    )
    sys.exit(1)


def get_api_url() -> str:
    """Get ZeroTier API URL from environment or use default"""
    return os.environ.get("ZT_API_URL", "http://localhost:9993")


def create_client():
    """Create an authenticated ZeroTier API client"""
    from zero_tier_one_service_client.client import AuthenticatedClient

    token = get_auth_token()
    api_url = get_api_url()

    # ZeroTier uses X-ZT1-Auth header, not Authorization
    client = AuthenticatedClient(
        base_url=api_url,
        token=token,
        auth_header_name="X-ZT1-Auth",
        prefix="",  # No prefix, just the token
    )

    return client
