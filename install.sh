#!/usr/bin/env bash
# Installs the Claude Code status line globally (~/.claude) for this user.
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CLAUDE_DIR="$HOME/.claude"
TARGET="$CLAUDE_DIR/statusline.py"
SETTINGS="$CLAUDE_DIR/settings.json"

if ! command -v python3 >/dev/null 2>&1; then
  echo "error: python3 is not on PATH; install it first." >&2
  exit 1
fi

mkdir -p "$CLAUDE_DIR"
chmod +x "$REPO_DIR/statusline.py"

# Symlink the script so 'git pull' updates it in place; back up any real file.
if [ -e "$TARGET" ] && [ ! -L "$TARGET" ]; then
  mv "$TARGET" "$TARGET.bak.$(date +%Y%m%d%H%M%S)"
  echo "backed up existing $TARGET"
fi
ln -sfn "$REPO_DIR/statusline.py" "$TARGET"
echo "linked $TARGET -> $REPO_DIR/statusline.py"

# Add/replace only the statusLine key; keep every other setting.
python3 - "$SETTINGS" <<'PY'
import json, os, sys
p = sys.argv[1]
s = {}
if os.path.exists(p) and os.path.getsize(p) > 0:
    with open(p) as f:
        s = json.load(f)
s["statusLine"] = {"type": "command", "command": "~/.claude/statusline.py", "padding": 0}
tmp = p + ".tmp"
with open(tmp, "w") as f:
    json.dump(s, f, indent=2)
    f.write("\n")
os.replace(tmp, p)
print(f"updated statusLine in {p}")
PY

echo "test:"
echo '{"model":{"display_name":"Opus 5.5"},"effort":{"level":"high"},"context_window":{"current_usage":{"input_tokens":200,"cache_creation_input_tokens":5000,"cache_read_input_tokens":75000}},"rate_limits":{"five_hour":{"used_percentage":42,"resets_at":'"$(( $(date +%s) + 7950 ))"'},"seven_day":{"used_percentage":18}}}' | "$TARGET"
