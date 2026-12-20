# Contributing to the TokenSave organization

## Choose the right repository

- Product marketing, homepage, comparisons, benchmarks, blog, changelog and community: `tokensave-dev/tokensave-dev.github.io`.
- Public installation, setup, CLI/MCP, agent, core/plugin user guidance and troubleshooting: `tokensave-docs`.
- CLI behavior, implementation docs and Rust API: `tokensave-dev/tokensave-cli`.
- MCP server, agent hooks and project registry: `tokensave-dev/tokensave-mcp`.
- Core or plugin implementation: the corresponding project repository.
- Tree-sitter grammars and runtime: `tokensave-lite-treesitters`, `tree-sitter-grammars-rs` or `tree-sitter-runtime-rs`.
- Worker/API, Redis, telemetry and secrets: `aovestdipaperino/tokensave-cloud`.

Avoid duplicate docs and cross-repository build dependencies. For coordinated changes, open separate pull requests and link them to each other and their issues.

## Pull requests

1. Read the issue and all acceptance criteria; inspect the target repository's contribution/agent instructions.
2. Use a focused feature branch and keep commits scoped to that repository.
3. Test the affected project using its own documented build, tests and links checks.
4. Verify links, accessibility and version-sensitive claims; identify anything that needs human staging or release verification.
5. Preserve project history, licenses and attribution. Do not update production DNS, domain claims or secrets.
6. Describe changes, validation, limitations and rollback considerations in the PR.

Do not close issues until acceptance criteria are met and the corresponding pull request is merged.

## Shared agent policy

[agent-policy.md](agent-policy.md) is the source for organization-wide agent
policy. The marked copies in each participating root `AGENTS.md` are available
directly in the checkout. Repository-specific guidance stays outside the marked
block. The canonical policy describes how to handle overlapping local rules.

Update the canonical file first and run the sync tool against the changed
checkouts. Review the diffs and submit linked pull requests. The check uses
local paths and requires no network calls.

```bash
python3 scripts/sync_agent_policy.py --write AGENTS.md \
  ../tokensave-cli/AGENTS.md ../tokensave-core/AGENTS.md \
  ../tokensave-mcp/AGENTS.md ../tokensave-plugins/AGENTS.md \
  ../tokensave-benchmarks/AGENTS.md
python3 scripts/sync_agent_policy.py AGENTS.md \
  ../tokensave-cli/AGENTS.md ../tokensave-core/AGENTS.md \
  ../tokensave-mcp/AGENTS.md ../tokensave-plugins/AGENTS.md \
  ../tokensave-benchmarks/AGENTS.md
python3 -m unittest discover -s scripts
```

Include the CLI beta checkout's `AGENTS.md` in the same check. Keep its
branch-specific instructions outside the shared block.

The CLI, Core and MCP use topic files where detailed guidance benefits from
task-specific loading. Plugins keeps its root policies and the existing
agent-directory guides. Benchmarks keeps its isolation and reproducibility
rules in one root guide. Workspace guidance and the website's contributor
guidance remain compact enough to load at the root. The docs site and grammar
repositories are outside this synchronization rollout.

## Rust coding style

For Rust changes, follow the [Rust style guide in AGENTS.md](AGENTS.md#rust-style-guide). It covers which sources are in scope, which rules take precedence, and what authors and reviewers check.
