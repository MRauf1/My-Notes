#!/usr/bin/env python3
"""Waybar module for Super Productivity's focus timer (replaces uair's `uairctl fetch`).

Prints one JSON line {"text", "class", "percentage"} from GET /focus of the local REST API.
Prints an empty text (hiding the module) when the app is closed or no timer is set.
Token: $SP_TOKEN or ~/.config/super-productivity/api-token (as in hub.py).

Since waybar polls this every second, it also watches for a work session ending (finished,
stopped early, or switched to a break) and then re-renders the Progress Hub in the background.
"""

import json
import os
import subprocess
import sys
import urllib.request
from pathlib import Path

SP_URL = os.environ.get("SP_URL", "http://127.0.0.1:3876")
TOKEN_FILE = Path.home() / ".config" / "super-productivity" / "api-token"
STATE_FILE = Path(os.environ.get("XDG_RUNTIME_DIR", "/tmp")) / "sp_waybar_working"
HUB = Path(__file__).resolve().parent / "hub.py"


def watch_session(working):
    """Re-render the hub when the previous poll saw a work session and this one doesn't."""
    was = STATE_FILE.exists()
    if working and not was:
        STATE_FILE.touch()
    elif was and not working:
        STATE_FILE.unlink(missing_ok=True)
        # a few seconds' delay lets the app save the session's time before the hub reads it
        subprocess.Popen(["sh", "-c", f'sleep 5; exec "{sys.executable}" "{HUB}"'], start_new_session=True,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def clock(ms):
    s = max(0, round(ms / 1000))
    h, rem = divmod(s, 3600)
    m, s = divmod(rem, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def main():
    out = {"text": "", "class": "idle", "percentage": 0}
    working = False
    try:
        token = os.environ.get("SP_TOKEN") or TOKEN_FILE.read_text().strip()
        req = urllib.request.Request(SP_URL + "/focus", headers={"Authorization": f"Bearer {token}"})
        with urllib.request.urlopen(req, timeout=1) as r:
            focus = json.load(r)["data"]
        t = focus.get("timer")
        if t:
            working = t["purpose"] == "work" and t["status"] in ("running", "paused")
            name = "Work" if t["purpose"] == "work" else ("Long Break" if t.get("isLongBreak") else "Break")
            dur = t.get("durationMs") or 0
            if t.get("isOvertime"):
                time = "+" + clock(t["elapsedMs"] - dur)
            elif dur:  # countdown (Pomodoro, Countdown)
                time = clock(t["remainingMs"])
            else:  # Flowtime counts up
                time = clock(t["elapsedMs"])
            pct = min(100, 100 * t["elapsedMs"] // dur) if dur else 0
            filled = min(10, t["elapsedMs"] * 10 // dur) if dur else 0  # one circle per full 10%
            dots = "●" * filled + "○" * (10 - filled)
            out = {"text": (f"{dots} " if dur else "") + f"{name} {time}" + (f" {pct}%" if dur else ""),
                   "class": [t["status"], t["purpose"]], "percentage": pct}
    except Exception:
        pass
    print(json.dumps(out))
    watch_session(working)


if __name__ == "__main__":
    main()
