# Technology Trends and How to Read Them

**Reviewed:** November 2026

This page records useful adoption signals for learning and evaluation. Survey results describe their respondents and methodology; they are not universal market share, product quality, or a recommendation to migrate.

## Signals from 2026

| Signal | What the source reports | How to use the signal |
|---|---|---|
| Languages | In Stack Overflow's 2026 survey, JavaScript was used by 62.0% of respondents, Python 58.0%, SQL 58.4%, HTML/CSS 58.2%, Bash/Shell 51.3%, and TypeScript 43.8%. | Start with broadly useful languages, but select by workload, ecosystem, support, and team capability. |
| Databases | PostgreSQL was used by 57.9% of respondents and SQLite by 42.1%. | PostgreSQL and SQLite are practical defaults to understand; workload, operations, data ownership, and recovery still decide the choice. |
| AI use | 71.8% of respondents reported using an LLM; the survey also reported security/privacy issues as a meaningful source of wasted team time. | Learn model integration and evaluation, but include privacy review, permission boundaries, and human verification. |
| What developers build | The survey reported small scripts/automations as the most common in-house build category (77.3%), followed by team tools (63.0%). | Small automation is a useful low-risk place to learn; avoid replacing critical systems without ownership and maintenance plans. |
| Agent-assisted work | GitHub reported that, as of September 2026, developers started more than 40% of pull requests with an agent. | Treat agents as part of the workflow, not as a substitute for tests, code review, or release controls. |

## Established, growing, and emerging

- **Established:** mature documentation, multiple supported releases, broad hiring pool, and clear upgrade paths. Examples include JavaScript/TypeScript, Python, Java, C#, Go, PostgreSQL, and mainstream CI/container tooling.
- **Growing or changing quickly:** substantial activity but shifting APIs, runtime choices, or product boundaries. Examples include AI coding agents, model gateways, local inference, and newer JavaScript runtimes.
- **Emerging or specialized:** promising for a defined use case, but with a smaller ecosystem, evolving APIs, or fewer production references. Prototype first and check support, portability, and hiring.

These are qualitative categories, not rankings. Check the linked project release notes and support policies before choosing versions or making a migration.

## How to evaluate a trend

1. Identify the source, collection date, respondent population, and question being measured.
2. Separate usage, interest, repository activity, downloads, and production adoption; they measure different things.
3. Look for independent evidence: maintained releases, security response, compatibility, community support, and real deployment references.
4. Test the tool against a representative task and compare maintenance cost, reliability, security, and total cost.
5. Record a review date. Re-check fast-moving tools before adopting or upgrading.

## Sources

- [Stack Overflow Developer Survey 2026: Technology](https://survey.stackoverflow.co/2026/technology/)
- [Stack Overflow Developer Survey 2026: full data and methodology](https://survey.stackoverflow.co/2026/technology/data)
- [GitHub Octoverse 2026](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/)
- [GitHub Octoverse archive](https://github.blog/news-insights/octoverse/)

## Architecture at a glance

This conceptual diagram shows how this guide topic fits into a typical development or operations workflow; it is not a deployment blueprint.

<!-- architecture diagram checked: short labels, unique ids, and valid flowchart syntax -->
```mermaid
flowchart LR
    Question["Learning question"]
    Topic["Technology Trends and How to Read Them"]
    Guide["Focused reference"]
    Choice["Technical decision"]
    Workflow["Implementation and validation"]
    Question -->|"finds"| Topic
    Topic -->|"organizes"| Guide
    Guide -->|"informs"| Choice
    Choice -->|"guides"| Workflow
```
