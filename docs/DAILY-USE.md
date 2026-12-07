# Daily Use

Every morning, Scrip opens up to 3 picks in your private repo: **1 deep read** (expires after 2 days) and **2 skims** (expire after 1 day).

## Recording What You Read
Open any pick in **Scrip Web → Today** (or directly on GitHub Issues) and reply in one of four ways:

1. **Write a short note (recommended):** Fill in **Understood** (what clicked in your own words) and **Gaps** (one open question per line). Scrip saves a Markdown note in `notes/`, closes the pick, and turns your gaps into **curiosity threads** that steer tomorrow's picks.
2. **`no gaps`:** Marks the item read and saves a quick note with no open questions.
3. **`skip`:** Closes the pick without saving a note (it won't be picked again).
4. **`later`:** Moves the pick back into your reading queue for another day.

## Steering Your Picks with Commands
Comment on any `scrip` issue to adjust what Scrip finds:
- `/split ai-ml 70` — change your track split (10% steps summing to 100).
- `/more <topic>` or `/mute <topic>` — boost or pause a topic for 14 days.
- `/boost t_1`, `/drop t_1`, `/resolve t_1` — prioritize, drop, or close a curiosity thread.
- `/source add <https feed url> <track> <core|trusted|experimental> [india|global]` — add a new RSS/Atom feed (omit region for `ai-ml`).

For the complete grammar and exact replies of every command, see the [Command Reference](https://github.com/AaditJain11/scrip-core/blob/main/docs/COMMANDS.md).

## Adding Your Own Links
In your repo's **Issues → New issue → Add a link**, paste any HTTPS article URL or a bare arXiv ID (for example `2401.00001`), choose the track, and submit to queue it or open it as a pick right away.
