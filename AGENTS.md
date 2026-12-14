# Rules for coding agents

This repository is derived from nixlab. The rules of the private repository `tioan/nixlab` (`AGENTS.md`: language, XDG, division of work, handover by issue) apply here as well. Work for this repository is tracked in tioan/nixlab#1383.

- This repository is public. Everything in it, including every commit in its history, is public. Never commit real host names, domains, IP or MAC addresses, secrets or disk IDs. Use example values only (see `README.md`).
- Drafts are written in the private nixlab repository (`docs/blog-drafts/`) and checked there against the real values. Nothing is published here without the user's approval.
- Run `sh scripts/leak-check.sh` before every commit.
- Every post exists in English and German with the same slug, English first.
- Pin Zensical to an exact version (workflow and README).
- Code comments and commit messages in English: `type(scope): description`.
- The blog loads nothing from third parties (same rule as the docs site): no `<script>`, font or image from an external address in a post; the `privacy` plugin ships the theme's own assets.
- Keep the Markdown extensions, theme features and colors aligned with the docs site (tioan/nixlab-docs).
