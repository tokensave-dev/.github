# TokenSave organization

TokenSave is an open-source code intelligence ecosystem for AI coding agents. Public product pages and technical docs are intentionally maintained as separate projects with independent builds and ownership.

## Ecosystem

| Repository | Responsibility |
|---|---|
| [tokensave-dev.github.io](https://github.com/tokensave-dev/tokensave-dev.github.io) | Astro product website, served by GitHub Pages at [tokensave.dev](https://tokensave.dev/) |
| [tokensave-docs](https://github.com/tokensave-dev/tokensave-docs) | Astro Starlight technical docs, served by GitHub Pages at [docs.tokensave.dev](https://docs.tokensave.dev/) |
| [tokensave-core](https://github.com/tokensave-dev/tokensave-core) | Shared Rust engine extracted from the CLI; early releases on crates.io, public API not yet stable |
| [tokensave-mcp](https://github.com/tokensave-dev/tokensave-mcp) | MCP server, agent hooks and cross-project registry extracted from the CLI; under development, not yet on crates.io |
| [tokensave-plugins](https://github.com/tokensave-dev/tokensave-plugins) | Native agent plugins; Claude Code plugin in preview, other agents planned per its README |
| [tokensave-cli](https://github.com/tokensave-dev/tokensave-cli) | Released CLI, MCP server and agent integrations |
| [tokensave-tui](https://github.com/tokensave-dev/tokensave-tui) | Keyboard-driven Rust terminal UI for monitoring agent activity, exploring code and managing indexed projects |
| [tokensave-workspace](https://github.com/tokensave-dev/tokensave-workspace) | Shared development workspace for coordinating repositories, Git submodules and build tooling |
| [tokensave-benchmarks](https://github.com/tokensave-dev/tokensave-benchmarks) | Reproducible benchmarks for indexing performance, retrieval accuracy, token efficiency, resource use and MCP overhead |
| [tokensave-lite-treesitters](https://github.com/tokensave-dev/tokensave-lite-treesitters) | Lite tier of bundled Tree-sitter grammars used by the CLI |
| [tree-sitter-grammars-rs](https://github.com/tokensave-dev/tree-sitter-grammars-rs) | Pure-Rust Tree-sitter grammars selected by cargo features; consumed as a git dependency, not on crates.io |
| [tree-sitter-runtime-rs](https://github.com/tokensave-dev/tree-sitter-runtime-rs) | Rust port of the Tree-sitter C runtime; early release on crates.io |
| [tokensave-cloud](https://github.com/aovestdipaperino/tokensave-cloud) | Cloudflare Worker telemetry API backing the public token-saved counter (outside this organization) |

The website and docs link to each other, use independent dependency trees and CI, and do not require a checkout of the other to build. Marketing/editorial material belongs only on the website; technical user guidance belongs only on docs. Repository-specific architecture and Rust API docs remain beside their implementation.

## Contributions and governance

Read [CONTRIBUTING.md](CONTRIBUTING.md), the repository's own `CONTRIBUTING.md`, `AGENTS.md` and issue acceptance criteria before making changes. Use focused branches and pull requests. Preserve upstream licenses and attribution; do not claim planned features as released.

Changes spanning the site and docs should be coordinated with separate PRs and builds. Version-sensitive documentation is updated against tagged CLI/core/plugin releases. Domain, DNS and production deployment changes require explicit maintainer authorization and staging/rollback verification. Do not change the cloud telemetry backend as part of website or docs work.

This repository's `profile/README.md` supplies the organization profile. GitHub Wiki and organization settings are managed separately and are not changed by repository commits.
