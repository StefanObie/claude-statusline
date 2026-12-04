#!/usr/bin/env python3
import json, sys, time

YELLOW = "\033[1;33m"
RED = "\033[1;31m"
RESET = "\033[0m"
CTX_BUDGET = 150_000

d = json.load(sys.stdin)
model = (d.get("model") or {}).get("display_name", "?")
effort = (d.get("effort") or {}).get("level")
if effort:
    model += f" ({effort.capitalize()})"

# Context: tokens as a % of a fixed 150k budget (can exceed 100%)
cw = d.get("context_window") or {}
pct_win = cw.get("used_percentage")
cu = cw.get("current_usage") or {}

tokens = None
if cu:
    tokens = sum(cu.get(k) or 0 for k in
                 ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens"))
elif isinstance(pct_win, (int, float)) and cw.get("context_window_size"):
    tokens = pct_win / 100 * cw["context_window_size"]

if tokens is not None:
    pct = tokens / CTX_BUDGET * 100
    ctx = f"{tokens / 1000:.1f}k ({pct:.0f}%)"
    if tokens > CTX_BUDGET:
        ctx = f"{RED}{ctx}{RESET}"     # bold red above 150k (>100%)
    elif pct >= 90:
        ctx = f"{YELLOW}{ctx}{RESET}"  # bold yellow from 90%
else:
    ctx = "ctx –"

parts = [model, ctx]

# Subscription usage (only present for Pro/Max, after the first response)
rl = d.get("rate_limits") or {}


def usage_pct(window):
    p = (rl.get(window) or {}).get("used_percentage")
    if not isinstance(p, (int, float)):
        return None
    s = f"{p:.0f}%"
    if p >= 90:
        return f"{RED}{s}{RESET}"
    if p >= 75:
        return f"{YELLOW}{s}{RESET}"
    return s


week = usage_pct("seven_day")
if week:
    parts.append(f"Week {week}")

session = usage_pct("five_hour")
if session:
    seg = f"Session {session}"
    resets_at = (rl.get("five_hour") or {}).get("resets_at")
    if isinstance(resets_at, (int, float)):
        left = int(resets_at - time.time())
        if left > 0:
            h, m = divmod(left // 60, 60)
            seg += f" [Resets in {h}h{m:02d}]" if h else f" [Resets in {m}m]"
    parts.append(seg)

print(" | ".join(parts))
