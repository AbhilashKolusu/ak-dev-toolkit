# Cybersecurity Tooling Files

This folder contains installer scripts, configuration examples, and resource files for security tools. They are not a supported one-command environment setup; third-party tools and configuration may have broad system or network effects.

## Safe handling

- Inspect scripts and configuration before use; do not run them with elevated privileges by default.
- Use a disposable, isolated lab and only systems covered by written authorization.
- Check vendor signatures, package sources, licensing, and platform support.
- Do not place credentials, live target data, or sensitive logs in tracked files.
- For defensive development workflows, prefer the [Security](../../security/README.md) and [DevSecOps](../../tools/devsecops/README.md) guides.

No general installation procedure is provided here because the included tools are dual-use and environment-sensitive. Use the vendor's official documentation for an approved defensive or lab use case.
