# Networking Concepts and Defensive Operations

This guide is a platform-aware introduction to network concepts and safe troubleshooting. Use diagnostic and packet-analysis tools only on devices and networks you own or are explicitly authorized to administer. Do not collect traffic or probe third-party systems.

## How a request moves

```mermaid
flowchart LR
    Client[Client application] --> DNS[Name resolution]
    DNS --> Route[Local route and gateway]
    Route --> Policy[Firewall or network policy]
    Policy --> Service[Authorized service]
    Service --> Logs[Application and network telemetry]
```

## Concepts to learn

| Area | What it covers | Defensive use |
|---|---|---|
| IP addressing and routing | Interfaces, addresses, subnets, gateways, and routes | Diagnose connectivity on systems you administer. |
| DNS | Names, records, resolvers, and caching | Understand resolution failures and validate managed records. |
| Transport | TCP, UDP, ports, and connection state | Investigate service reachability and host-local listening state. |
| HTTP and TLS | Requests, responses, certificates, and encrypted sessions | Troubleshoot your own applications and validate certificate configuration. |
| Firewalls and network policy | Which connections are permitted | Apply least privilege and review intended application access. |
| Monitoring and capture | Interface counters, logs, metrics, and packet analysis | Use approved telemetry; minimize capture scope and retention. |
| VPNs and proxies | Managed network paths and application gateways | Follow organization-approved configuration and access controls. |

## Platform setup

| Platform | Start with | Notes |
|---|---|---|
| macOS | [macOS setup](../setup/macos/README.md) and Apple's network settings | Use supported system tools and review local privacy prompts. |
| Windows | [Windows setup](../setup/windows/README.md) and Windows network settings | Keep Windows and WSL2 configurations distinct when troubleshooting. |
| Linux | The distribution's network documentation and [Linux setup](../setup/linux/README.md) | Network tooling and service managers differ by distribution. |
| Containers | [Docker and OCI guide](../containers/docker/README.md) | Container networking is distinct from host networking; avoid exposing ports unnecessarily. |

For install layers and package relationships, see [Package Management and Toolchains](../docs/package-management-and-toolchains.md) and [Development Platforms](../docs/platforms-and-workflows.md). Prefer official installation pages for tools such as [Wireshark](https://www.wireshark.org/download.html), [curl](https://curl.se/download.html), and [tcpdump](https://www.tcpdump.org/).

## Local troubleshooting checklist

1. Identify the affected device, application, and expected destination; confirm you are authorized to administer them.
2. Check local interface status, address assignment, DNS configuration, and the device's route using the operating system's documented tools.
3. Compare application errors with service health, firewall policy, and approved logs or metrics.
4. Use packet capture only when needed, with a narrow approved scope. Captures can contain credentials, personal data, and other sensitive content.
5. Record what changed, protect collected evidence, and remove temporary data according to your organization's retention policy.

## Tool categories

| Category | Examples | Appropriate scope |
|---|---|---|
| Host diagnostics | OS network settings, `ip`, `ifconfig`, `ss` | Local devices and networks you administer. |
| Name and application checks | `dig`, `nslookup`, `curl`, browser developer tools | Services you operate or have permission to troubleshoot. |
| Packet analysis | Wireshark, tcpdump | Approved captures with minimized collection and controlled storage. |
| Service monitoring | System and application logs, metrics, tracing | Your services and managed infrastructure. |

Tool names are examples, not installation or execution instructions. Confirm current vendor documentation, organizational policy, and platform support before use.

## Related guides

- [Security and Compliance](../security/README.md)
- [Cybersecurity learning and defensive resources](../cybersecurity/README.md)
- [Platform workflows](../docs/platforms-and-workflows.md)
- [Package management](../docs/package-management-and-toolchains.md)
- [Setup index](../setup/README.md)
