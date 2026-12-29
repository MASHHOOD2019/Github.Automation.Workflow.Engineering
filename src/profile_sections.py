"""Generate profile written-info sections from config + evidence JSON.

Evidence example: {"stack": ["Python"], "merged_prs": [{"repo": "owner/repo", "url": "https://..."}],
"open_prs": [], "projects": [{"name": "Galaxy", "url": "https://..."}]}
Only evidence supplied here is printed. Nothing is invented.
"""
import argparse, json
from pathlib import Path
def render(cfg, ev):
    lines = [f"# {cfg['display_name']}", "", cfg["tagline"], "",
             f"Daily engineering practice across {len(set(cfg['tracks_a_day']+cfg['tracks_b_day']))} tracks.", "",
             "## Stack", ", ".join(ev.get("stack", [])) or "Add verified stack items to evidence.json", "",
             "## Open source"]
    for pr in ev.get("merged_prs", []):
        lines.append(f"- Merged contributor: [{pr['repo']}]({pr['url']})")
    for pr in ev.get("open_prs", []):
        lines.append(f"- Open, under review: [{pr['repo']}]({pr['url']})")
    lines += ["", "## Projects worth opening"]
    for pr in ev.get("projects", []):
        lines.append(f"- [{pr['name']}]({pr['url']})")
    return "\n".join(lines) + "\n"
def main():
    p = argparse.ArgumentParser(); p.add_argument("--config", default="config/automation.json")
    p.add_argument("--evidence", default="config/evidence.example.json"); p.add_argument("--out", default="PROFILE_SECTIONS.md")
    a = p.parse_args()
    cfg = json.loads(Path(a.config).read_text()); ev = json.loads(Path(a.evidence).read_text())
    Path(a.out).write_text(render(cfg, ev)); print(f"Wrote {a.out} for {cfg['owner']}")
if __name__ == "__main__":
    main()
