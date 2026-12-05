# Website and documentation split implementation plan

> **Status: completed.** All tracking issues are closed. The website ([tokensave.dev](https://tokensave.dev/)) and docs ([docs.tokensave.dev](https://docs.tokensave.dev/)) are live on GitHub Pages. The website repository was later renamed from `tokensave-website` to [`tokensave-dev.github.io`](https://github.com/tokensave-dev/tokensave-dev.github.io). This document is kept as a historical record.

Tracked by [tokensave-dev/.github#1](https://github.com/tokensave-dev/.github/issues/1), with implementation in [tokensave-website#1](https://github.com/tokensave-dev/tokensave-dev.github.io/issues/1) and [tokensave-docs#1](https://github.com/tokensave-dev/tokensave-docs/issues/1).

## Repository-scoped work

1. **Website:** migrate the existing `tokensave-cloud` frontend at baseline `7d7d1880affe57b9f44702a406289279c6e4cf3a`; retain logo, comparisons, counter read integrations and attribution. Build a standalone Astro app, route/legacy redirect tests, accessibility/SEO metadata, CI and rollback instructions. Do not change Worker, Redis, POST telemetry, secrets, production deployment or DNS.
2. **Docs:** create a standalone Starlight project and migrate user guides/references from the maintained CLI docs; separate public instructions from repository-specific engineering docs. Verify release-specific claims and explicitly mark core/plugin plans. Enable search, CI, link checks, reciprocal site links and rollback instructions.
3. **Organization:** clarify repository ownership, public URLs, content boundaries, contribution flow and project statuses; update the org profile and shared contribution guidance.

## Cross-repository validation

- Build website and docs in isolation; each has its own lockfile and CI.
- Preserve `/vs` and all eight comparison paths; redirect legacy `/docs/*` to equivalent docs routes.
- Check reciprocal links, internal links/anchors, SEO/sitemap/robots, keyboard/mobile behavior and counter success/failure states.
- Keep cloud backend ownership and current production deployment intact until authorized staging and rollback verification.
- Update each repository's TokenSave index after edits; check status and architecture without sharing databases.
- Open separate PRs referencing the corresponding issues. Do not close issues until merged and acceptance criteria are satisfied.

## Remaining release gates

Maintainers must verify actual DNS/hosting ownership, staging previews, HTTPS/canonical hosts, preview `noindex`, production redirects, deployment secrets/least privilege, branch protection/CODEOWNERS and host-specific rollback before cutover. No DNS/deployment setting is changed by this plan.
