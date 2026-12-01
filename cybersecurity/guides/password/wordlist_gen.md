# Password Testing and Wordlists

**Status:** Documentation only. The former custom wordlist generator has been removed; no wordlist-generation commands are provided.

Never build testing material from real people, leaked credentials, customer records, or public breach dumps. For an organization's password policy, use identity-provider controls and approved, privacy-preserving breached-password screening. Use synthetic test accounts and data in authorized training environments.

Before adopting any password-audit product, review its data handling, licensing, access controls, retention, and approved scope. Do not store generated lists or credential material in source control.

See [Security and Compliance](../../../security/README.md) for secret-handling practices.

## Credential-safety flow

```mermaid
flowchart LR
    Policy["Identity policy"]
    Provider["Approved provider controls"]
    Synthetic["Synthetic test accounts"]
    Review["Privacy and access review"]
    Protect["Protect or dispose of test data"]
    Policy --> Provider --> Synthetic --> Review --> Protect
```
