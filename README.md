# Scrip

**Your private, curiosity-driven daily reading agent for AI & Machine Learning, Finance & Markets, or Both — running on your own GitHub account at zero cost.**

Every morning, Scrip fetches your feeds and arXiv research, ranks candidates with your own Google Gemini key, steers picks toward your chosen track split over 7 days, and opens 3 focused reading picks (1 deep read + 2 skims) as GitHub Issues in your **private** repository. When you reply with two lines on what you understood and what stayed fuzzy, Scrip saves a clean Markdown note and turns your open questions into curiosity threads that shape tomorrow's picks.

## Two Ways to Start

1. **Guided 6-step website wizard (recommended, ~10 minutes):** Open [Scrip Web Setup](https://AaditJain11.github.io/scrip-web/#start) and follow each screen. See [Getting Started](docs/GETTING-STARTED.md) for a screen-by-screen walkthrough and error fixes.
2. **Manual setup (no website):** Click **Use this template → Create a new repository**, choose **Private**, add your `GEMINI_API_KEY` secret under **Settings → Secrets and variables → Actions**, run **Actions → Scrip Setup Check**, and open a `[scrip-setup]` issue with a `v: 2` payload:
   ```markdown
   Setup submitted manually.

   <!-- scrip:setup {"v":2,"track_mix":{"ai-ml":0.7,"finance":0.3},"tracks":{"ai-ml":{"preset":"default","topics":["llm-foundations","agents-tool-use","ml-systems-efficiency"],"interests":"LLMs, agents, and ML systems"},"finance":{"preset":"india","topics":["macro-economy","central-banking-rates","equity-markets"],"interests":"Indian and global markets","region_mix":"india_heavy"}},"level":"curious generalist","timezone":"UTC","extra_sources":[]} -->
   ```

Initial setup and your first picks take **about 3 to 5 minutes**.

## Daily Use & Commands

Open a pick in Scrip Web (or on GitHub) and reply in two short boxes: **Understood** and **Gaps** — or reply `skip`, `later`, or `no gaps`. See [Daily Use](docs/DAILY-USE.md) for examples and the full [Command Reference](https://github.com/AaditJain11/scrip-core/blob/main/docs/COMMANDS.md).

## Tracks & Rolling Split

- **AI and Machine Learning (`ai-ml`):** 12 topics, 8 live-verified blogs in `default` (`BAIR Blog`, `The Gradient`, `Lil'Log`, `Ahead of AI`, `Jay Alammar`, `Chip Huyen`, `Eugene Yan`, `Simon Willison`) plus arXiv (`cs.LG`, `stat.ML`, `cs.AI`, `cs.CL`, `cs.CV`, `cs.NE`). Most of these blogs post rarely, so AI/ML leans on arXiv papers. A `research-only` preset is also included.
- **Finance and Markets (`finance`):** 13 topics, arXiv `q-fin`, optional region mix (`india_heavy`, `balanced`, `global_heavy`), and `india`, `global`, or `blank` presets.
- **Both:** Pick `50/50`, `70/30`, `30/70`, or any 10% step, and rebalance anytime by commenting `/split ai-ml 70` on any Scrip issue.

## Changing Delivery Time

Open **Setup** in Scrip Web to convert your preferred local time to a UTC cron line and edit `.github/workflows/daily.yml`. Avoid minutes `:00` and `:30` — GitHub Actions is busy at those times and picks can arrive hours late (Scrip defaults to `:27`).

## Updating & Using Several Devices

- **Updates:** Each week **Scrip Update Check** checks for new releases and opens one `scrip-update` issue. Comment `/update` (or tap **UPDATE** in Scrip Web) to switch versions.
- **Multiple devices:** Use **Use Scrip on another device** in Scrip Web's Setup screen to transfer your access key with an encrypted 30-minute link and 10-character code. See [Multi-Device Sign-In](docs/MULTI-DEVICE.md).

## Trust Note & Privacy

Every user runs `scrip-core` inside their own private repository with their own `GEMINI_API_KEY` and repository write access. To keep this safe, `scrip-core` is small, public, tag-protected, and pinned by exact tag in `SCRIP_VERSION` — nothing changes under you without your `/update`.

> Your notes stay in your private GitHub repo. This website does not store them. To find topics in your notes, Scrip sends them to Google's Gemini. On Google's free tier, Google may use that text to improve its products, and people may review it. If that is not OK, turn on billing for your Gemini key; paid use is not used that way. [Read Google's terms](https://ai.google.dev/gemini-api/terms)
>
> The access key you give this website can read your private notes and post to your issues. Keep it private and let it expire.

## Costs

- **Free for normal use:** GitHub free personal accounts include 2,000 private GitHub Actions minutes/month (Scrip uses ~60–120 minutes/month), and Google AI Studio offers a free Gemini tier.
- **What could cost money:** Turning on paid Gemini billing (if you prefer Google not to train on free-tier prompts) or exceeding GitHub's free monthly Actions minutes across all your private repos.

## More Docs & Help

- [Getting Started (Wizard Guide)](docs/GETTING-STARTED.md)
- [Daily Use](docs/DAILY-USE.md)
- [Multi-Device Sign-In](docs/MULTI-DEVICE.md)
- [Configuration Reference](docs/CONFIG.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)
- [FAQ](docs/FAQ.md)

## License

See the repository license settings (or `LICENSE` once chosen by the repository owner).
