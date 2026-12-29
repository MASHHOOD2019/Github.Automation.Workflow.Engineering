# Github.Automation.Workflow.Engineering

![Automation architecture](docs/screenshots/architecture.svg)

A production-style automation system that keeps a GitHub engineering profile current every day: daily practice across 12 tracks, open-source contribution tracking, and profile written-info updates. Design stays stable; only verified written information changes.

## Problem
A static profile goes stale fast. Repositories, skills, merged pull requests and daily practice change daily, while manual profile edits are slow and error-prone. Cached images can also keep showing old content after an update.

## System
| Loop | Cadence | What it does | Verification |
|---|---|---|---|
| Daily practice | Morning | Builds one tested program per scheduled track (7 on A days, 6 on B days) | Tests pass, head commit read back |
| Evening verify | Evening | Re-checks every repository head, report, screenshot, licence and contributors | Missing work is repaired before midnight |
| Open-source PRs | Afternoon | Finds fresh AI projects in different genres, prepares solid fixes | Human approval before opening; merge state tracked honestly |
| Profile update | Nightly | Refreshes stack, projects, currently-building, contributor section, bio and topics from real repositories | Cache-busted images, live read-back |

## Architecture
```text
Repositories + PRs + daily practice
              |
              v
      Evidence collector  ->  sanitized state (no secrets)
              |
              v
      Report generator    ->  README / profile sections / topics
              |
              v
      Verification gate   ->  tests, head read-back, cache bust
              |
              v
      Published update    ->  only verified written information
```

## Safety rules
- No secrets in code, config or reports. Tokens live only in GitHub Actions secrets.
- No invented skills, numbers or merges. Every claim needs repository evidence.
- Open pull requests are labelled open; only merged work is called merged.
- Design and animations are preserved; written information is what changes.
- Every image update uses a new cache key so apps cannot show stale content.

## Run
```bash
python3 src/automation_health.py --config config/automation.example.json
python3 -m unittest discover -s tests -v
```

## Repository layout
- `src/setup.py` - generate your config from your GitHub username
- `src/daily_plan.py` - today's A/B-day practice tracks
- `src/profile_sections.py` - profile sections from your evidence file
- `src/automation_health.py` - config validation and schedule health checks
- `config/automation.example.json` - sanitized example configuration
- `templates/profile-update.workflow.yml` - GitHub Actions template (copy into `.github/workflows/`)
- `tests/` - unit tests
- `docs/screenshots/architecture.svg` - architecture diagram

## Use this template
See [SETUP.md](SETUP.md). Run `python3 src/setup.py --owner YOUR_GITHUB_USERNAME` and the same daily automation works on your profile. No personal data or secrets are included.

## Contributors
- **ENG. Mashhood Ali** ([@MASHHOOD2019](https://github.com/MASHHOOD2019)) - creator, maintainer and main contributor
- Fork it, configure your username, and you are the maintainer of your copy

## Licence
MIT. See [LICENSE](LICENSE).
