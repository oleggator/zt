# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Python project for interacting with the ZeroTier One Service API. The project includes an OpenAPI 3.0 specification (openapi.yaml) that defines the complete ZeroTier service API, which controls the ZeroTier background service on a computer.

## Development Environment

- **Python Version**: 3.13 (specified in .python-version)
- **Package Manager**: Uses `uv` (based on pyproject.toml format)
- **Project Structure**: Minimal structure with a single main.py entry point

## Common Commands

### Running the Application
```bash
python main.py
```

### Package Management
```bash
# Install dependencies (when added to pyproject.toml)
uv pip install -e .

# Add a new dependency
uv add <package-name>
```

## API Architecture

The openapi.yaml file defines the ZeroTier One Service API with the following key components:

### Authentication
- Uses API key authentication via `X-ZT1-Auth` header
- Token located in authtoken.secret file in ZeroTier's working directory:
  - Mac: ~/Library/Application Support/ZeroTier/authtoken.secret
  - Windows: \ProgramData\ZeroTier\One
  - Linux: /var/lib/zerotier-one

### API Endpoints Structure
- **Node Status** (`/status`): Node information and configuration
- **Joined Networks** (`/network/*`): Networks this node has joined
- **Peers** (`/peer/*`): Other ZeroTier nodes this node knows about
- **Controller** (`/controller/*`): Network controller operations
  - Network management (CRUD operations)
  - Member management within networks
- **Unstable** (`/unstable/*`): Unstable/experimental endpoints

### Key Data Types
- **ZTAddress**: 10-character hex string (node identifier)
- **ZTNetworkID**: 16-character hex string (network identifier)
- **IP**: IPv4 or IPv6 address
- **ControllerNetwork**: Complete network configuration with routes, DNS, IP pools
- **ControllerNetworkMember**: Network member with authorization, IP assignments, capabilities
- **JoinedNetwork**: Networks joined by this node with status and configuration
- **Peer**: Information about other ZeroTier nodes (paths, latency, version)

### API Server
- Default base URL: http://localhost:9993
