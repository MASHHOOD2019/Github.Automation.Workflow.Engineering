"""Validate the automation configuration and report schedule health.

Sanitized by design: this module never reads tokens or secrets.
"""
import argparse, json, re, sys
from pathlib import Path

TIME = re.compile(r"^([01]\d|2[0-3]):[0-5]\d$")
SECRET_KEYS = {"token", "password", "secret", "api_key", "apikey"}

def find_secret_keys(obj, path=""):
    found = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k.lower() in SECRET_KEYS:
                found.append(f"{path}{k}")
            found += find_secret_keys(v, f"{path}{k}.")
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            found += find_secret_keys(v, f"{path}{i}.")
    return found

def validate(cfg):
    errors = []
    if not cfg.get("owner"):
        errors.append("owner is required")
    for name in ("tracks_a_day", "tracks_b_day"):
        tracks = cfg.get(name) or []
        if not tracks:
            errors.append(f"{name} must not be empty")
        if len(tracks) != len(set(tracks)):
            errors.append(f"{name} has duplicates")
    for loop, when in (cfg.get("loops") or {}).items():
        if not TIME.match(str(when)):
            errors.append(f"loop {loop} has invalid time {when!r}")
    secrets = find_secret_keys(cfg)
    if secrets:
        errors.append("secret-like keys are not allowed in config: " + ", ".join(secrets))
    return errors

def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--config", required=True)
    args = p.parse_args(argv)
    cfg = json.loads(Path(args.config).read_text())
    errors = validate(cfg)
    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        return 1
    total = len(cfg["tracks_a_day"]) + len(cfg["tracks_b_day"])
    print(f"OK: {cfg['owner']} automation healthy, {len(cfg['loops'])} loops, {total} scheduled track slots")
    return 0

if __name__ == "__main__":
    sys.exit(main())
