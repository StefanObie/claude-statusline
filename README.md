# claude-statusline

Global Claude Code status line:

`Opus 5.5 (Medium) | 48.4k (32%) | Week 57% | Session 19% [Resets in 1h28]`

- **Effort** level after the model name (hidden if absent).
- **Context**: tokens as a % of a fixed 150k budget (can exceed 100%). Bold yellow from 90%, bold red above 150k.
- **Week / Session**: subscription 7-day and 5-hour usage. Bold yellow from 75%, bold red from 90%. Hidden without `rate_limits` (API-key login, or before the first response).
- **Resets in**: countdown to the 5-hour reset.

## Install (new machine)

```bash
git clone https://github.com/StefanObie/claude-statusline.git ~/claude-statusline
~/claude-statusline/install.sh
```

Requires `python3` on PATH. The installer symlinks `~/.claude/statusline.py` to this repo and sets only the `statusLine` key in `~/.claude/settings.json` (other settings are kept).

## Update

```bash
cd ~/claude-statusline && git pull
```

The symlink means changes take effect immediately.
