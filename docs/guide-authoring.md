# Guide Authoring and Repository Organization

This repository is a curated reference library, not one application with a single production runtime. A useful guide should help a reader make a decision, complete a supported setup, verify the result, and understand the limitations without implying that every command is universally safe or current.

## What makes a guide trustworthy?

- Name the product or technology clearly and explain the problem it solves.
- State appropriate use cases, poor-fit cases, maturity, and meaningful alternatives.
- Separate vendor-supported compatibility from configurations actually tested for the guide.
- Label operating systems, shells, prerequisites, privilege requirements, and version-sensitive commands.
- Prefer official installation and support pages; link to them beside setup instructions.
- Provide a verification step and expected result, plus common recovery guidance.
- Explain relevant security, privacy, licensing, data handling, and cost considerations.
- Include a review date and primary sources; do not imply that a review date guarantees current compatibility.
- Keep examples minimal, scoped, and safe to inspect before running.

Use the [software guide template](software-guide-template.md) for a new product page. Do not copy a generic guide into multiple categories: keep one canonical product page and link to it from relevant indexes.

## Compatibility and setup claims

Use a compatibility table when a product's support varies by platform or runtime. Distinguish:

| Label | Meaning |
|---|---|
| Vendor-supported | The vendor currently lists the combination as supported; link to that policy. |
| Guide-verified | The author ran the documented verification steps on the named combination. |
| Community-reported | The combination may work, but the vendor does not promise support and this guide has not verified it. |

Never turn a successful command on one machine into a broad compatibility claim. When exact release status is uncertain, link to the vendor's current release or support page instead of guessing a version. Mark commands that require administrator privileges and describe their effects. Avoid piping remote content directly into a shell; link to the vendor's instructions and explain how to inspect installers where practical.

## Repository organization

- Put a technology or software product in the existing category that best matches its primary use.
- Keep one focused page per product when it has enough unique setup, compatibility, or operational detail to justify one.
- Keep category `README.md` files as short indexes with links, not duplicate product manuals.
- Cross-link shared topics such as package management, platform support, and security rather than repeating them.
- Avoid new top-level folders and deep nesting unless they make discovery materially clearer.
- If a product belongs in more than one area, retain one canonical guide and link to it from each relevant index.
- For a script-to-documentation migration, write and review the replacement guide and update inbound links before removing the executable. Clearly state when removal intentionally drops functionality; do not imply a Markdown page replaces executable behavior.
- Keep experimental, archived, or unsupported material clearly labeled and out of the primary “start here” path.

## Documentation checks

Run from the repository root:

```sh
make lint-docs
```

The local validator checks Mermaid diagram presence, relative Markdown links, and balanced fenced code blocks. It does not validate external links, verify product claims, execute commands, or certify security. Review those manually and use the smallest applicable test for any code or configuration changes.

## Review lifecycle

Update the page's review date when its compatibility, setup, source links, or product guidance is checked. Recheck fast-changing products when a relevant release or deprecation occurs; do not bulk-refresh dates without source review. Prefer small, reviewable changes to repository-wide moves, and keep indexes and canonical links consistent in each change.

## Documentation lifecycle

```mermaid
flowchart LR
    Need["Reader need"]
    Index["Category index"]
    Guide["Canonical product guide"]
    Verify["Setup and verification"]
    Review["Source and compatibility review"]
    Need -->|"finds"| Index
    Index -->|"links to"| Guide
    Guide -->|"describes"| Verify
    Verify -->|"is checked against"| Review
    Review -->|"updates"| Guide
```
