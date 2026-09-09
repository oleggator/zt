# ztctl

Command-line interface for a self-hosted ZeroTier network controller.

## Walkthrough

This walkthrough creates a private network, joins one laptop, and gives the laptop a
fixed address. The IDs below are examples. Replace them with the IDs that your own
controller prints.

### 1. Install

Install the CLI and the generated API client. Both installs are necessary, because the
client is not on PyPI and the root project does not declare it as a dependency.

```bash
uv pip install -e . && uv pip install -e ./zero-tier-one-service-client
```

### 2. Point the CLI at the controller

Export the controller token:

```bash
export ZT_AUTH_TOKEN="your-token-here"
```

If `ZT_AUTH_TOKEN` is empty, the CLI reads `authtoken.secret` from the ZeroTier
directory for the platform: `/var/lib/zerotier-one` on Linux,
`~/Library/Application Support/ZeroTier` on macOS, `C:\ProgramData\ZeroTier\One` on
Windows. On Linux and macOS, that file often needs root permission. Set `ZT_API_URL` to
replace the default `http://localhost:9993`.

### 3. Confirm that the controller answers

```bash
uv run ztctl status
```

```
         ZeroTier Controller Status
┌───────────────────────────┬───────────────┐
│ Controller                │ ✓ Active      │
│ API Version               │ 4             │
│ Database Ready            │ ✓ Yes         │
│ Clock                     │ 1757400000000 │
│                           │               │
│ Node Information          │               │
│ Node ID                   │ a1b2c3d4e5    │
│ Version                   │ 1.14.2        │
│ Online                    │ ✓ Yes         │
│ TCP Fallback              │ Inactive      │
└───────────────────────────┴───────────────┘
╭─────────────── ✓ Healthy ────────────────╮
│ Controller is running and ready to       │
│ accept requests                          │
╰──────────────────────────────────────────╯
```

`Controller` and `Database Ready` must both show a check mark. A red error instead means
that the node does not run as a controller.

### 4. Create the network

```bash
uv run ztctl network create --name "Office" --cidr 10.10.10.0/24
```

```
╭─────────────── ✓ Success ────────────────╮
│ Network created successfully!            │
│                                          │
│ Network ID: a1b2c3d4e5f60718             │
│ Name: Office                             │
│ Private: Yes                             │
╰──────────────────────────────────────────╯
```

The controller allocates the 16-character network ID. Copy it. `--cidr` fills the
address pool with the usable hosts of the range and adds a matching route. The network
is private, so every device waits for authorization. Add `--public` for an open network,
or `--no-auto-assign` to hand out no addresses at all.

### 5. Join from the device

Run this command on the laptop, not on the controller:

```bash
zerotier-cli join a1b2c3d4e5f60718
```

The laptop now appears on the controller, and it stays blocked until step 6 finishes.

### 6. Find the new member

```bash
uv run ztctl member list a1b2c3d4e5f60718 -v
```

```
                Network Members (2 total, 1 authorized)
┏━━━━━━━━━━━━┳━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━┓
┃ Node ID    ┃ Name      ┃ Authorized ┃ IP Assignments ┃ Last Seen     ┃
┡━━━━━━━━━━━━╇━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━┩
│ 9f8e7d6c5b │ Laptop    │ ✓          │ 10.10.10.1     │ 1757399000000 │
│ 1a2b3c4d5e │ (unnamed) │ ✗          │ -              │ Never         │
└────────────┴───────────┴────────────┴────────────────┴───────────────┘
```

The new laptop is the row with the cross mark. Its node ID is the 10-character value in
the first column. `Last Seen` holds the last authorization time in milliseconds.
Without `-v`, the command prints only node IDs and revision counters. Add `-a` next to
`-v` to hide the members that wait for authorization.

### 7. Authorize the device

```bash
uv run ztctl member authorize a1b2c3d4e5f60718 1a2b3c4d5e --name "Laptop"
```

`--name` sets the label in the same request. The laptop reaches the network within a few
seconds.

### 8. Give the device a fixed address

```bash
uv run ztctl member set-ip a1b2c3d4e5f60718 1a2b3c4d5e 10.10.10.50
```

The address must fall inside the range from step 4. This command replaces every address
that the member holds. Add `--add` to keep the existing addresses.

### 9. Read the result

```bash
uv run ztctl member show a1b2c3d4e5f60718 1a2b3c4d5e
```

Add `--json` for machine-readable output. The same flag works on `network show`.

## Commands

Run every command with `uv run ztctl`. When the virtual environment is active, run
`ztctl` directly.

```
status
info
network list [-v]
network create --name NAME [--cidr CIDR] [--public] [--no-auto-assign]
network show <network-id> [--json]
network update <network-id> [--name NAME] [--public] [--add-route "target[,via]"]
network delete <network-id> [--yes]
member list <network-id> [-v] [-a]
member show <network-id> <node-id> [--json]
member authorize <network-id> <node-id> [--name NAME]
member deauthorize <network-id> <node-id>
member set-ip <network-id> <node-id> <ip> [--add]
member set-name <network-id> <node-id> <name>
member bridge <network-id> <node-id> --enable|--disable
member delete <network-id> <node-id> [--yes]
```

For the full options of one command, run `ztctl <command> --help`.

## Develop

The client in `zero-tier-one-service-client` is generated from `openapi.yaml`. After the
specification changes, generate it again and install it again:

```bash
make generate && uv pip install -e ./zero-tier-one-service-client
```

## License

This repository has no license file. Add one before you publish the code.
