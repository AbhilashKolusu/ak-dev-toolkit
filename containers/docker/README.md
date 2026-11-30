# Docker and OCI Containers

Docker is a toolchain for building images and running containers. OCI image formats and registries make images portable across many container runtimes; host integration still varies by operating system.

## Use cases

- Reproduce local development and CI environments.
- Run databases, queues, and other dependencies for development or tests.
- Package a service with its runtime dependencies for deployment.
- Share build artifacts through a container registry.

Avoid adding a container just for its own sake. A container does not replace application tests, runtime version pinning, secrets management, persistent storage, or host security controls.

## Install by host platform

| Host | Typical option | Notes |
|---|---|---|
| macOS | [Docker Desktop for Mac](https://docs.docker.com/desktop/setup/install/mac-install/) | Desktop runs the Linux container engine in a managed VM. Check Apple Silicon/Intel and license requirements. |
| Windows | [Docker Desktop for Windows](https://docs.docker.com/desktop/setup/install/windows-install/) | WSL2 is the usual Linux-container backend. Keep the project and tools in the same filesystem environment. |
| Linux | [Docker Engine installation](https://docs.docker.com/engine/install/) | Follow instructions for the exact distribution; evaluate rootless mode and group permissions. |
| Any supported host | [Podman](https://podman.io/docs/installation) | An alternative container tool; check compatibility with Compose files and the workflow you need. |

Use the vendor's current installation instructions rather than an old one-line install command. Confirm the Docker Engine and Compose versions with `docker --version` and `docker compose version`.

## How the pieces fit together

```mermaid
flowchart LR
    Source[Application source + project lockfile] --> Build[Dockerfile + BuildKit]
    Build --> Image[OCI image]
    Image --> Registry[Container registry]
    Registry --> Runtime[Docker · containerd · Podman]
    Runtime --> Container[Running container]
    Container --> Volume[Explicit persistent volume]
    Container --> Logs[Logs and telemetry]
```

### Package boundaries

- Homebrew, WinGet, APT, and similar tools install host applications or system packages.
- A language package manager installs application libraries from its registry and records them in the project manifest/lockfile.
- Docker build steps assemble those dependencies into an image. Pin base images and use reproducible package-install steps.
- A registry stores images; it is not the same thing as npm, PyPI, NuGet, or another language package registry.

See [Package Management and Toolchains](../../docs/package-management-and-toolchains.md) for how those layers connect.

## First local run

After installing a supported runtime, verify it with the vendor's `hello-world` example. For a project, start from its checked-in Dockerfile or Compose file and review ports, mounts, environment variables, and image sources before starting services.

Example commands (run from a project directory that contains a Dockerfile or Compose file):

```bash
docker build -t my-app:dev .
docker run --rm my-app:dev
docker compose up
docker compose down
```

`docker compose down -v` also removes named volumes; use it only when you intend to delete local service data.

## Platform and operational notes

- Linux containers use the host's Linux kernel; Docker Desktop supplies a managed Linux environment on macOS and Windows.
- Container networking and file-mount performance differ across hosts. Verify behavior on the deployment target.
- Store state in a managed database or explicit volume, not in a disposable container's writable layer.
- Do not bake credentials into Dockerfiles, image layers, build arguments, or source control. Use the platform's secret injection mechanism.
- Use non-root users where practical, minimal maintained base images, pinned versions, and image/dependency scanning.
- Containers are not a security boundary equivalent to a VM; apply least privilege and avoid unnecessary capabilities or host mounts.

## Current direction

Common engineering practice is moving toward reproducible multi-stage builds, BuildKit caching, multi-architecture images, SBOM/provenance generation, and signed artifacts. Check current Docker and OCI documentation rather than treating a trend as a required feature.

## Official documentation

- [Docker overview](https://docs.docker.com/get-started/)
- [Docker Engine installation](https://docs.docker.com/engine/install/)
- [Docker Desktop](https://docs.docker.com/desktop/)
- [Docker Compose](https://docs.docker.com/compose/)
- [BuildKit](https://docs.docker.com/build/buildkit/)
- [OCI specifications](https://opencontainers.org/)
