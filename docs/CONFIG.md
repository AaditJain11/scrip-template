# Configuration Reference

`profile.yaml` and `sources.yaml` are machine-managed files with **no comments** so Scrip's automated commands (`/source`, onboarding, and schema migrations) can rewrite them safely. All documentation lives here.

## `SCRIP_VERSION`

A single-line file containing the pinned `scrip-core` release tag (for example `v0.4.0`). Every workflow validates this file against `^v[0-9]+\.[0-9]+\.[0-9]+$` before installing. Update it by replying `/update` on a `scrip-update` issue.

## `profile.yaml`

- `schema_version`: Integer schema version (`1`). Managed automatically by core migrations.
- `owner_github_username`: Set to `AUTO` so Scrip resolves your GitHub username automatically from `GITHUB_REPOSITORY_OWNER`.
- `timezone`: IANA timezone name (e.g. `Asia/Kolkata`, `America/New_York`, `Europe/London`).
- `interests`: Short plain-text description of your reading focus (at most 200 characters in onboarding).
- `level`: Reader level (`learning the basics`, `curious generalist`, or `experienced`).
- `region_mix`: Weights for `india` and `global` summing to `1.0`.
- `topics` & `topic_keywords`: Active topic IDs (subset of the 13 built-in topics; onboarding requires at least 3) and their keyword lists.
- `daily`: `deep_count`, `skim_count`, `deep_expiry_days`, `skim_expiry_days`.
- `lanes`: Weights for `fresh`, `thread`, `archive`, `research` summing to `1.0`.
- `llm`: Gemini provider, `model`, `lite_model`, `temperature`, `daily_call_budget`.
- `limits`: Tuning knobs for windows, deduplication, queue cap (`50`), source failure limit (`5`), and steering durations (`more_days`, `mute_days`).

## `sources.yaml`

A YAML list of feed sources (up to 40). Manage sources safely via issue comments:

- `/source add <https feed url> <india|global> <core|trusted|experimental>`
- `/source drop <source id>` (disables without deleting)
- `/source tier <source id> <core|trusted|experimental>`

## Steering & Queue Commands (comment on any `scrip` issue)

- `/more <topic>` / `/mute <topic>` — boost or mute a topic temporarily.
- `skip` / `later` / `no gaps` — shortcuts on open pick issues.
- `/promote <item_id> [deep]` / `/unqueue <item_id>` — manage your reading queue.
- `/resolve t_<n>` / `/drop t_<n>` / `/boost t_<n>` — manage curiosity threads.
- `/update` — on an open `scrip-update` issue, switch `SCRIP_VERSION` to the new release.
