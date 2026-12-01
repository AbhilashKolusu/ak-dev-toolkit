# Security Log Review

**Status:** Documentation only. The former log-analysis script has been removed; this page does not parse or export logs.

## Evidence handling

Review only logs you are authorized to access. Preserve the original source, record who collected it and when, and perform analysis on a controlled copy. Avoid uploading logs to public services: they can contain usernames, IP addresses, tokens, session identifiers, and personal data.

Use your organization's approved SIEM or platform-native logging tools. Define retention and access controls before centralizing data. Redact sensitive details before sharing an incident summary.

## Review flow

```mermaid
flowchart LR
    Source["Authorized log source"]
    Preserve["Preserve original"]
    Copy["Analyze controlled copy"]
    Findings["Document findings"]
    Protect["Restrict and retain"]
    Source --> Preserve --> Copy --> Findings --> Protect
```
