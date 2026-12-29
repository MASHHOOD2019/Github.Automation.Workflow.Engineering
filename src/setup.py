"""Interactive-free setup: generate config/automation.json for any GitHub user."""
import argparse, json
from pathlib import Path
TEMPLATE = {
 "tracks_a_day": ["cpp","python","javascript","sql","ai-automation","typescript","cybersecurity"],
 "tracks_b_day": ["fastapi-react","embedded","linux","testing","rust","cybersecurity"],
 "loops": {"daily_practice":"09:42","open_source_prs":"15:55","evening_verify":"20:33","profile_update":"23:46"},
 "rules": {"cache_bust_images": True, "evidence_only": True, "preserve_design": True, "approval_before_pr": True},
}
def build(owner, display_name, tagline):
    if not owner or owner == "YOUR_GITHUB_USERNAME":
        raise ValueError("pass your real GitHub username with --owner")
    return {"owner": owner, "display_name": display_name or owner,
            "tagline": tagline or "I build software every day", **TEMPLATE}
def main():
    p = argparse.ArgumentParser()
    p.add_argument("--owner", required=True, help="your GitHub username")
    p.add_argument("--display-name", default="")
    p.add_argument("--tagline", default="")
    p.add_argument("--out", default="config/automation.json")
    a = p.parse_args()
    cfg = build(a.owner, a.display_name, a.tagline)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(cfg, indent=2) + "\n")
    print(f"Wrote {a.out} for {cfg['owner']}")
if __name__ == "__main__":
    main()
