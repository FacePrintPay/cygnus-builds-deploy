#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
MOD_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
echo "=== Standalone Module: 2026-03-20_19.48 (SHA256: 19a824e58e0f) ==="
cd "$MOD_DIR/src"
if [ -f "main.py" ]; then python3 main.py "$@"
elif [ -f "index.js" ]; then node index.js "$@"
elif [ -f "run.sh" ]; then bash run.sh "$@"
else
    echo "Module '2026-03-20_19.48' ready. Entrypoints:"
    find . -maxdepth 2 \( -name "*.py" -o -name "*.sh" -o -name "*.js" \) | sort
fi
