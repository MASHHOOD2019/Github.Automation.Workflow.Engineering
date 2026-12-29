# Setup: install this automation on your own profile

Anyone can use this template. No account, token or personal data from the original author is included.

## 1. Create your repositories
1. Fork or copy this repository.
2. Create a public profile repository named exactly your GitHub username, for example `yourname/yourname`, if you do not have one.

## 2. Configure your username
```bash
python3 src/setup.py --owner YOUR_GITHUB_USERNAME --display-name "Your Name" --tagline "Your one-line tagline"
python3 src/automation_health.py --config config/automation.json
python3 src/daily_plan.py --config config/automation.json
```
Edit `config/automation.json` to change tracks and loop times. Never put a token in this file.

## 3. Add your evidence
Copy `config/evidence.example.json` to `config/evidence.json` and add only real stack items, merged/open PRs and projects. Then:
```bash
python3 src/profile_sections.py --config config/automation.json --evidence config/evidence.json
```
Paste the generated sections into your profile README, keeping your own design.

## 4. Enable GitHub Actions
Copy the workflow templates into `.github/workflows/` in your copy:
```bash
mkdir -p .github/workflows
cp templates/*.workflow.yml .github/workflows/
```
Rename each file to remove `.workflow` if you prefer, for example `daily-practice.yml`. Adjust cron times: GitHub cron is UTC.

## 5. Optional profile stats token
If your profile card needs private contribution data, create your own token in GitHub Settings, then add it in your repository under Settings > Secrets and variables > Actions with the name your workflow expects, for example `PROFILE_STATS_TOKEN`. Never commit the token value.

## 6. Daily loop
- Morning: build the A-day or B-day tracks from `daily_plan.py`, with tests and a report per repository.
- Afternoon: prepare open-source fixes; open PRs only after your own approval.
- Evening: verify every repository head, report, screenshot, licence and contributors.
- Nightly: refresh profile stack, projects, currently-building, contributor section, bio and topics from real evidence, with a new image cache key.

## Rules that keep it honest
Evidence only, no invented skills or merges, design preserved, secrets only in Actions secrets.
