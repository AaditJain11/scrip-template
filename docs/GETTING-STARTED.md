# Getting Started (Guided 6-Step Setup)

This guide walks through every screen of the [Scrip Web Setup Wizard](https://AaditJain11.github.io/scrip-web/#start). You need a free personal GitHub account and a free Google account.

## Step 1: Make Your Private Copy
1. Click **Open GitHub** to copy `scrip-template` into your own GitHub account.
2. Keep yourself as the owner (organizations are not supported), name it `scrip`, and choose **Private** so nobody else can read your notes.
3. Click **Create repository**, type `example-user/scrip` (with your GitHub username), and click **I created it**.

*Note:* The website cannot check your repo yet because it does not have an access key until Step 3.

## Step 2: Add Your Free Gemini Key
A **secret** is a private setting that only your repo's workflows can read. This website never sees your Gemini key.
1. Click **Get a free key** to create a Google AI Studio key.
2. Click **Copy GEMINI_API_KEY**.
3. Click **Open the secrets page**, paste `GEMINI_API_KEY` as Name and your key as Secret, and click **Add secret**.
4. Return to the wizard and click **I added it**.

## Step 3: Connect This Website
An **access key** (a fine-grained Personal Access Token) lets Scrip Web read your private notes and post issue comments.
1. Choose how long the key lasts: **30, 90 (recommended), or 180 days**.
2. Click **Create access key** (permissions are pre-filled: Issues read/write, Contents read-only).
3. Under **Repository access**, choose **Only select repositories** and pick your Scrip repo.
4. Click **Generate token**, copy it, paste it in the wizard, and click **Save and check**.

The wizard verifies 5 things live: the key belongs to you, the repo exists under a personal account, **the repo is private**, and the key can read files and issues. Right after saving, you'll see a reminder that GitHub shows a key only once — use [Multi-Device Sign-In](MULTI-DEVICE.md) or a password manager to reuse it.

## Step 4: Check Everything
Click **Run self-check**. The wizard re-verifies your repo is private, opens a `[scrip-check]` issue, and polls every 4 seconds (up to 3 minutes) for all 10 checks:
- **Blocking:** private repo, personal user account, `GEMINI_API_KEY` set, both Gemini models responding, valid config, matching `WORKFLOW_API`.
- **Non-blocking:** matching `core_version`, quiet `schedule` (warns if minute is `:00` or `:30`), `sample_feed`, and all 15 `labels`.

## Step 5: What Are You Curious About?
Choose **AI and Machine Learning**, **Finance and Markets**, or **Both**. If you choose **Both**, pick a split (`50/50`, `70/30`, `30/70`, or slide in 10% steps) and check the weekly picks estimate.

## Step 6: Make It Yours
Customize each active track:
- Pick a starting preset (for AI/ML, `default` includes 8 live-verified blogs plus arXiv; most blogs post rarely, so AI/ML leans on arXiv papers).
- Select at least **3 topics** per active track.
- For Finance, choose your **Region mix** (India first, Balanced, or Global first).
- Optionally add short **interests** (up to 200 characters per track), set your **reading level** and **timezone**, and add up to **5 extra HTTPS RSS/Atom feeds**.

Click **Start my Scrip**. Initial setup and your first picks take **about 3 to 5 minutes**. After 60 seconds an **Open Actions tab** link appears; after 4 minutes a slow-run notice appears.

### The Three Setup Outcomes
- **Success:** Settings saved and your first picks are open — you're routed straight to **Today**.
- **Saved with no picks (`scrip-setup-nopicks`):** Your settings are saved, but the first daily run failed or opened 0 picks. You'll see the plain-text reason plus **Open Actions tab** and **Open Scrip** buttons.
- **Failed (`scrip-setup-failed`):** Nothing was changed in your repo. Fix the listed issues and press **Try again**.

## Common Errors & Fixes
See [Troubleshooting](TROUBLESHOOTING.md) for every error message and exact fix.
