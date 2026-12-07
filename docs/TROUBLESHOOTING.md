# Troubleshooting

## Setup Check failed on `private_repo`
Your repository is public. Open **Settings → General → Danger Zone → Change visibility**, choose **Private**, and re-run **Scrip Setup Check**.

## Setup Check failed on `user_account`
Scrip supports personal GitHub accounts only, not organizations. Create a new private copy of `scrip-template` under your personal GitHub username.

## Setup Check failed on `gemini_secret` or `gemini_models`
- **Secret missing:** Open **Settings → Secrets and variables → Actions → New repository secret**, name it `GEMINI_API_KEY`, paste your Google AI Studio key, and re-run Setup Check.
- **Key rejected:** Generate a fresh key at Google AI Studio and update the `GEMINI_API_KEY` secret.
- **Rate limited (429):** Wait one minute and re-run Setup Check.

## Setup Check failed on `workflow_api`
Your workflow files under `.github/workflows/` are out of date for the pinned `scrip-core` release. Copy the latest workflow files from `AaditJain11/scrip-template`.

## Onboarding refused ("brand-new Scrip" error)
`on-setup.yml` only runs on a fresh repository (`notes/` has no notes, `seen.json` is `{}`, and `threads.json` is `[]`). To adjust an active Scrip, use issue comments such as `/more`, `/mute`, and `/source`.

## Changing daily delivery time
Edit `.github/workflows/daily.yml` and update the `cron` expression (UTC). Note that daylight-saving time zones shift by one hour relative to UTC.

## "This repo is public, so Scrip will not save anything."
Scrip refuses to write notes, threads, or config in a public repository. On GitHub open **Settings → General → Danger Zone → Change visibility → Change to private**, then re-run **Scrip Setup Check**.

## Busy cron minute warning (`:00` or `:30`)
GitHub Actions is busy at `:00` and `:30` UTC and scheduled runs can arrive hours late. Edit `.github/workflows/daily.yml` to use a quieter minute such as `27` or `57` (for example `cron: '27 1 * * *'`).
