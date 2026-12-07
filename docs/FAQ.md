# Frequently Asked Questions

## Does Scrip cost anything?
No for normal personal use. GitHub's free personal plan includes 2,000 private GitHub Actions minutes per month (Scrip uses roughly 60–120 minutes/month), and Google AI Studio offers a free Gemini API tier. If you prefer Google not to use free-tier prompts to improve its products, you can enable paid Gemini billing on your own Google Cloud project.

## Why does the AI & ML track have more arXiv papers than blogs?
The `ai-ml/default` preset includes 8 live-verified blogs (`BAIR Blog`, `The Gradient`, `Lil'Log`, `Ahead of AI`, `Jay Alammar`, `Chip Huyen`, `Eugene Yan`, `Simon Willison`). Most of these publish infrequently, so on days without new blog posts AI/ML leans on arXiv papers scored locally with BM25. You can add more HTTPS RSS/Atom blogs anytime with `/source add`.

## Why must my repository be Private?
Your repo stores your personal reading notes and open questions. Scrip enforces privacy in three places: Wizard Step 3, Setup Check, and every core write command (`onboard`, `daily`, `notes`) — which refuses to write anything if your repo is public.

## Can I use a GitHub Organization repository?
No. Scrip supports personal GitHub accounts only (`owner.type == User`).

## How do I change my track split or add a second track later?
- **Change split (when both tracks are active):** Comment `/split ai-ml 70` (or any 10% step summing to 100) on any `scrip` issue.
- **Add a track you didn't pick during setup:** Edit `profile.yaml` and `sources.yaml` directly (see [Configuration Reference](CONFIG.md)), since onboarding only runs on brand-new repos.

## My daily run didn't arrive on time — why?
GitHub Actions cron schedules are busiest at `:00` and `:30` UTC and can be delayed by hours. Use **Setup → Change delivery time** in Scrip Web to pick a quieter minute such as `:27` or `:57`.
