# TokenSave organization

TokenSave is an open-source code intelligence ecosystem for AI coding agents. Public product pages and technical docs are intentionally maintained as separate projects with independent builds and ownership.

## Ecosystem

| Repository | Responsibility |
|---|---|
| [tokensave-website](https://github.com/tokensave-dev/tokensave-website) | Astro product website at [tokensave.dev](https://tokensave.dev/) |
| [tokensave-docs](https://github.com/tokensave-dev/tokensave-docs) | Astro Starlight technical docs at [docs.tokensave.dev](https://docs.tokensave.dev/) |
| [tokensave-core](https://github.com/tokensave-dev/tokensave-core) | Shared Rust engine project; currently under development |
| [tokensave-plugins](https://github.com/tokensave-dev/tokensave-plugins) | Native agent plugin project; packages are planned per its current README |
| [tokensave](https://github.com/tokensave-dev/tokensave-cli) | Released CLI, MCP server and agent integrations |
| [tokensave-cloud](https://github.com/aovestdipaperino/tokensave-cloud) | Existing website source and telemetry Worker/API, including public counters |

The website and docs link to each other, use independent dependency trees and CI, and do not require a checkout of the other to build. Marketing/editorial material belongs only on the website; technical user guidance belongs only on docs. Repository-specific architecture and Rust API docs remain beside their implementation.

## Contributions and governance

Read [CONTRIBUTING.md](CONTRIBUTING.md), the repository's own `CONTRIBUTING.md`, `AGENTS.md` and issue acceptance criteria before making changes. Use focused branches and pull requests. Preserve upstream licenses and attribution; do not claim planned features as released.

Changes spanning the site and docs should be coordinated with separate PRs and builds. Version-sensitive documentation is updated against tagged CLI/core/plugin releases. Domain, DNS and production deployment changes require explicit maintainer authorization and staging/rollback verification. Do not remove the existing cloud backend or production site as part of the frontend migration.

This repository's `profile/README.md` supplies the organization profile. GitHub Wiki and organization settings are managed separately and are not changed by repository commits.
