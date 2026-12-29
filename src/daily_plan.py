"""Print today's practice tracks for the configured user (A/B day by date)."""
import argparse, json
from datetime import date
from pathlib import Path
def tracks_for(cfg, day):
    return cfg["tracks_a_day"] if day.day % 2 == 1 else cfg["tracks_b_day"]
def main():
    p = argparse.ArgumentParser(); p.add_argument("--config", default="config/automation.json")
    p.add_argument("--date", default="")
    a = p.parse_args()
    cfg = json.loads(Path(a.config).read_text())
    day = date.fromisoformat(a.date) if a.date else date.today()
    kind = "A" if day.day % 2 == 1 else "B"
    print(f"{cfg['owner']} {day.isoformat()} {kind}-day: " + ", ".join(tracks_for(cfg, day)))
if __name__ == "__main__":
    main()
