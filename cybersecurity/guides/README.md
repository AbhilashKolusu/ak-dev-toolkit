# Cybersecurity Guides

These pages document the former shell utilities at a high level. The executables have been removed; none of these pages is a runbook or a replacement for their functionality. Security testing belongs only in an explicitly authorized, isolated environment.

## Defensive administration and forensics

| Guide | Topic |
|---|---|
| [System audit](defensive/audit_system.md) | Host-security review concepts and change-control cautions. |
| [SSH hardening](defensive/harden_ssh.md) | Safe planning for SSH configuration changes. |
| [IDS setup](defensive/setup_ids.md) | Planning defensive monitoring without a repository installer. |
| [Log analysis](forensics/log_analyzer.md) | Handling authorized logs and protecting sensitive evidence. |

## Network, web, and discovery

| Guide | Topic |
|---|---|
| [ARP discovery](network/arp_scan.md) | Local network inventory boundaries. |
| [Packet capture](network/packet_capture.md) | Privacy and authorization considerations for traffic captures. |
| [Service identification](network/service_enum.md) | Defensive service inventory and exposure review. |
| [Web scan overview](web/web_scan.md) | Safe web-application assessment planning. |
| [HTTP headers](web/header_audit.md) | Review of browser-facing security headers. |
| [TLS configuration](web/ssl_audit.md) | Review of a service's TLS configuration. |
| [Content discovery](web/dir_fuzz.md) | Why automated path discovery requires explicit authorization. |
| [Subdomain inventory](recon/subdomain_enum.md) | Owned-domain asset inventory and scope control. |
| [Reconnaissance overview](recon/full_recon.md) | Why broad discovery pipelines are not provided here. |
| [Port inventory](recon/port_scan.md) | Exposure management without scanning instructions. |
| [Linux assessment](post-exploit/linux_enum.md) | High-level warning about post-compromise enumeration. |

## Isolated learning and password safety

| Guide | Topic |
|---|---|
| [CTF decoding](ctf/decode_all.md) | Work with challenge-provided data only. |
| [CTF steganography](ctf/steg_toolkit.md) | Work with challenge-provided files only. |
| [Wordlist generation](password/wordlist_gen.md) | Credential safety and privacy-preserving testing alternatives. |
| [Password hash recovery](password/hash_crack.md) | Authorized recovery planning; no cracking instructions. |

## Safe scope

For routine development work, start with [Security and Compliance](../../security/README.md), [DevSecOps](../../tools/devsecops/README.md), and the [networking reference](../../networking/README.md). These guides do not authorize testing, provide target-selection instructions, or replace a formal assessment.

## Documentation-only workflow

```mermaid
flowchart LR
    Scope["Written authorization"]
    Guide["Read scope and data risks"]
    Vendor["Use maintained vendor guidance"]
    Review["Review evidence and impact"]
    Scope --> Guide --> Vendor --> Review
```
