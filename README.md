# UDP Multicast Chat

A small Python networking project exploring IPv4 multicast communication over UDP between a Windows computer and an Android device running Termux.

The project was built to practice socket programming and diagnose real-world network routing issues.

The one-way multicast communication was successfully tested between Windows and Android during development.

## Project Structure

```text
udp-multicast-chat/
├── sender.py
├── receiver.py
└── README.md
```

## Features

### Sender

- Creates an IPv4 UDP socket.
- Sends UTF-8 encoded messages to a multicast group.
- Accepts the sender interface address, multicast group and UDP port as required positional command-line arguments.
- Explicitly selects the outgoing IPv4 network interface.
- Sets the multicast TTL to 1.
- Accepts multiple messages through the terminal.
- Stops when the user enters `exit` or presses Ctrl+C.
- Handles socket errors and closes the socket when leaving the send loop.

### Receiver

- Creates an IPv4 UDP socket.
- Enables `SO_REUSEADDR`.
- Accepts an optional UDP port and multicast group as positional command-line arguments.
- Binds to all local IPv4 interfaces on the configured UDP port.
- Joins the multicast group using `IP_ADD_MEMBERSHIP`.
- Continuously receives datagrams using a 4096-byte buffer.
- Decodes UTF-8 text and displays the sender's IPv4 address and UDP port.
- Handles runtime socket errors and Ctrl+C, and closes the socket when leaving the receive loop.

## Requirements

- Python 3; the Windows development environment uses Python 3.11.
- Python on Termux for Android.
- A local network supporting IPv4 multicast.
- No third-party Python packages.

## Configuration

The current scripts use these settings:

| Setting | Value |
| --- | --- |
| Multicast group | `239.1.2.3` (receiver default) |
| UDP port | `5000` (receiver default) |
| Multicast TTL | `1` |
| Sender interface | Required argument, e.g. `192.168.2.34` (use your own local IPv4 address) |
| Receiver bind address | `0.0.0.0` |

To run the sender, identify the IPv4 address of its local network adapter and pass it as the first command-line argument. On Windows, use:

```powershell
ipconfig
```

Both scripts support positional command-line arguments. The sender requires all three arguments; the receiver uses the default group and port if no arguments are supplied. No source-code changes are needed to select a different interface, group or port. The group and port must match on both devices.

## Running the Project

Start the receiver before sending any messages.

### 1. Receiver (Android / Termux)

Install Python in Termux if needed:

```bash
pkg install python
```

Copy the receiver script to the device, navigate to its directory and run it with the default settings:

```bash
python receiver.py
```

The script also accepts optional positional arguments:

```text
python receiver.py [port] [multicast_group]
```

| Argument | Default | Description |
| --- | --- | --- |
| `port` | `5000` | Local UDP listening port |
| `multicast_group` | `239.1.2.3` | IPv4 multicast group to join |

Examples:

```bash
python receiver.py 5000
python receiver.py 5000 239.1.2.3
python receiver.py 6000 239.10.20.30
```

For the last example, pass the matching group and port to the sender.

The receiver waits for incoming datagrams. Press Ctrl+C to terminate it.

### 2. Sender (Windows)

Open a terminal in the project directory and supply the three required arguments in this order:

```text
python sender.py <ip_machine_sender> <multicast_group> <port>
```

| Argument | Description |
| --- | --- |
| `ip_machine_sender` | Local IPv4 address of the sending computer's outgoing network interface |
| `multicast_group` | IPv4 multicast destination |
| `port` | Destination UDP port |

Example using the default receiver settings:

```powershell
py -3.11 sender.py 192.168.2.34 239.1.2.3 5000
```

Replace `192.168.2.34` with the IPv4 address of your own computer's network adapter. For a receiver started with the custom settings shown above, use:

```powershell
py -3.11 sender.py 192.168.2.34 239.10.20.30 6000
```

Enter messages at the prompt:

```text
Enter the message to send: Hello World
Enter the message to send: exit
```

Example receiver output:

```text
Received message: Hello World from 192.168.1.10:54321
```

The source IPv4 address and port shown above are illustrative. Type `exit` or press Ctrl+C to stop the sender.

## Multicast Architecture

```mermaid
flowchart LR
    A["Windows sender"] -->|"UDP 239.1.2.3:5000"| B["Local network"]
    B --> C["Android receiver"]
    B --> D["Other subscribed receivers"]
```

Multicast allows one sender to address several subscribed receivers without sending a separate datagram to each device.

Each host keeps its individual IP and MAC addresses. The multicast address identifies the destination group.

## Network Troubleshooting

During the earlier end-to-end test, ICMP and UDP unicast worked, but multicast traffic did not reach the Android device.

The Windows routing table showed a VirtualBox virtual adapter with a lower metric for the multicast route than the local network adapter. To resolve the issue, the sender was configured to explicitly select the outgoing interface using `IP_MULTICAST_IF`.

Communication succeeded after that change, without disabling the firewall.

Useful diagnostic commands on Windows:

```powershell
ipconfig
route print -4
```

If multicast fails, check:

- Whether both devices are on the same local network.
- Basic unicast connectivity and UDP delivery.
- The sender's selected outgoing interface.
- The receiver's multicast group membership.
- Wi-Fi access point and Android multicast reception restrictions.

## Packet Analysis

Use Wireshark on the selected Windows network interface with this display filter:

```text
ip.dst == 239.1.2.3 && udp.port == 5000
```

Adjust the filter if you use a custom multicast group or port. Inspect the Ethernet source and destination MAC addresses, IPv4 addresses, TTL, UDP ports and message payload.

## Security and Limitations

- The sender transmits plaintext messages; encryption and authentication are not implemented.
- UDP does not guarantee delivery, ordering or duplicate protection.
- Multicast traffic may be received by other subscribed devices on the network.
- Communication is one-way: the sender transmits, and receivers listen.
- Both scripts expect valid positional arguments. The sender currently accesses its arguments before checking their count, so missing arguments can raise an `IndexError` instead of displaying usage help. Invalid input or socket setup failures can terminate either script before its runtime exception handlers are reached.
- This project is intended for educational use in authorized, trusted local networks.

## Learning Objectives

- Python socket programming
- UDP/IP networking
- IPv4 multicast and Ethernet addressing
- Network interface selection
- Exception handling and resource management
- Routing table analysis and practical network troubleshooting
