# ZeroTier Controller CLI (ztctl)

A powerful command-line interface for managing self-hosted ZeroTier network controllers. This tool provides an easy way to create, configure, and manage ZeroTier networks and their members without using the web UI.

## Features

- **Network Management**: Create, list, update, and delete networks
- **Member Management**: Authorize, deauthorize, and configure network members
- **IP Assignment**: Manage static IP assignments for members
- **Rich Output**: Beautiful formatted tables and colored output using Rich
- **Flexible Configuration**: Support for environment variables and auto-discovery of auth tokens

## Installation

### Prerequisites

- Python 3.13+
- ZeroTier One service running (for controller functionality)
- `uv` package manager (recommended) or `pip`

### Install with uv (Recommended)

```bash
# Clone and install dependencies
cd /path/to/zt
uv pip install -e .
uv pip install -e ./zero-tier-one-service-client

# Run with uv (no activation needed!)
uv run ztctl --help

# Or use directly from venv
.venv/bin/ztctl --help
```

### Install with pip

```bash
pip install -e .
pip install -e ./zero-tier-one-service-client
```

## Configuration

The CLI needs access to your ZeroTier controller API. Configure it using one of these methods:

### Option 1: Environment Variables (Recommended)

```bash
export ZT_AUTH_TOKEN="your-token-here"
export ZT_API_URL="http://localhost:9993"  # Optional, defaults to localhost:9993
```

### Option 2: Auto-discovery

The CLI will automatically try to read the auth token from the default ZeroTier installation paths:

- **macOS**: `~/Library/Application Support/ZeroTier/authtoken.secret`
- **Linux**: `/var/lib/zerotier-one/authtoken.secret`
- **Windows**: `C:\ProgramData\ZeroTier\One\authtoken.secret`

## Usage

All commands below can be run with `uv run ztctl` or `.venv/bin/ztctl`.

### Controller Status

Check if your controller is running and healthy:

```bash
uv run ztctl status
```

### Network Management

#### List all networks

```bash
# Simple list (just IDs)
ztctl network list

# Detailed list with full information
ztctl network list --verbose
```

#### Create a new network

```bash
# Create a private network with automatic IP assignment
ztctl network create --name "My Home Network" --cidr 10.147.20.0/24

# Create a public network
ztctl network create --name "Public Test" --public
```

#### Show network details

```bash
# Human-readable format
ztctl network show <network-id>

# JSON output
ztctl network show <network-id> --json
```

#### Update a network

```bash
# Change name
ztctl network update <network-id> --name "New Name"

# Make it public
ztctl network update <network-id> --public

# Add a route
ztctl network update <network-id> --add-route "192.168.1.0/24,10.147.20.1"
```

#### Delete a network

```bash
# With confirmation prompt
ztctl network delete <network-id>

# Skip confirmation
ztctl network delete <network-id> --yes
```

### Member Management

#### List network members

```bash
# Simple list (IDs and revision counters)
ztctl member list <network-id>

# Detailed list with all information
ztctl member list <network-id> --verbose

# Show only authorized members
ztctl member list <network-id> --verbose --authorized
```

#### Show member details

```bash
# Human-readable format
ztctl member show <network-id> <node-id>

# JSON output
ztctl member show <network-id> <node-id> --json
```

#### Authorize a member

```bash
# Simple authorization
ztctl member authorize <network-id> <node-id>

# Authorize with a friendly name
ztctl member authorize <network-id> <node-id> --name "John's Laptop"
```

#### Deauthorize a member

```bash
ztctl member deauthorize <network-id> <node-id>
```

#### Assign IP addresses

```bash
# Set a single IP (replaces existing assignments)
ztctl member set-ip <network-id> <node-id> 10.147.20.100

# Add an IP to existing assignments
ztctl member set-ip <network-id> <node-id> 10.147.20.101 --add
```

#### Set member name

```bash
ztctl member set-name <network-id> <node-id> "Production Server"
```

#### Enable bridge mode

```bash
# Enable bridging
ztctl member bridge <network-id> <node-id> --enable

# Disable bridging
ztctl member bridge <network-id> <node-id> --disable
```

#### Remove a member

```bash
# With confirmation prompt
ztctl member delete <network-id> <node-id>

# Skip confirmation
ztctl member delete <network-id> <node-id> --yes
```

## Examples

### Complete Network Setup

Here's a complete example of setting up a new network:

```bash
# 1. Check controller status
ztctl status

# 2. Create a new private network
ztctl network create --name "Office Network" --cidr 10.10.10.0/24

# Example output: Network ID: 1234567890abcdef

# 3. View network details
ztctl network show 1234567890abcdef

# 4. A device joins the network, list members to see it
ztctl member list 1234567890abcdef -v

# 5. Authorize the new member
ztctl member authorize 1234567890abcdef abc1234567 --name "Alice's Laptop"

# 6. Optionally assign a static IP
ztctl member set-ip 1234567890abcdef abc1234567 10.10.10.100

# 7. Verify the member configuration
ztctl member show 1234567890abcdef abc1234567
```

### Bulk Operations

```bash
# List all networks and their members
for network in $(ztctl network list | tail -n +4 | awk '{print $1}'); do
  echo "Network: $network"
  ztctl member list $network -v
  echo "---"
done

# Authorize all pending members in a network
ztctl member list <network-id> -v | grep "✗" | awk '{print $1}' | while read node; do
  ztctl member authorize <network-id> $node
done
```

## Architecture

The CLI is built with:

- **Typer**: For elegant CLI interface with automatic help generation
- **Rich**: For beautiful terminal output with tables and colors
- **httpx**: For HTTP client (via generated OpenAPI client)
- **OpenAPI Generator**: The `zero-tier-one-service-client` is auto-generated from `openapi.yaml`

### Project Structure

```
zt/
├── cli/
│   ├── __init__.py
│   ├── main.py          # Main CLI entry point
│   ├── client.py        # API client configuration
│   ├── networks.py      # Network management commands
│   └── members.py       # Member management commands
├── zero-tier-one-service-client/  # Generated API client
├── openapi.yaml         # ZeroTier API specification
├── pyproject.toml       # Project configuration
└── README.md
```

## Development

### Running from source

```bash
# Install in development mode
uv pip install -e .
uv pip install -e ./zero-tier-one-service-client

# Run the CLI with uv
uv run ztctl --help

# Or directly from venv
.venv/bin/ztctl --help
```

### Regenerating API Client

If the OpenAPI spec changes:

```bash
# Use openapi-generator or similar tool to regenerate the client
# The generated client should go in ./zero-tier-one-service-client/
```

## Troubleshooting

### "No auth token found"

Make sure:
1. ZeroTier is installed and running
2. You have permission to read the authtoken.secret file (may need sudo)
3. Or set the `ZT_AUTH_TOKEN` environment variable

### "This node is not configured as a controller"

Your ZeroTier node needs to be set up as a controller. Follow the [ZeroTier controller setup guide](https://docs.zerotier.com/self-hosting/network-controllers/).

### Connection refused

Ensure:
1. ZeroTier service is running: `sudo systemctl status zerotier-one` (Linux)
2. The API is listening on the expected port (default: 9993)
3. Check `ZT_API_URL` if using a non-standard configuration

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## License

This project follows the same license as ZeroTier One (Apache 2.0).

## Related Links

- [ZeroTier Website](https://www.zerotier.com/)
- [ZeroTier Documentation](https://docs.zerotier.com/)
- [ZeroTier API Spec](https://github.com/zerotier/zerotier-one-api-spec)
- [Self-Hosting Controllers](https://docs.zerotier.com/self-hosting/network-controllers/)
