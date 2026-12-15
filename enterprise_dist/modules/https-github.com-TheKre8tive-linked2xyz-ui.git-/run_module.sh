#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
MOD_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
echo "=== Standalone Module: https-github.com-TheKre8tive-linked2xyz-ui.git- (SHA256: d4ed2ab2f030) ==="
cd "$MOD_DIR/src"
if [ -f "main.py" ]; then python3 main.py "$@"
elif [ -f "index.js" ]; then node index.js "$@"
elif [ -f "run.sh" ]; then bash run.sh "$@"
else
    echo "Module 'https-github.com-TheKre8tive-linked2xyz-ui.git-' ready. Entrypoints:"
    find . -maxdepth 2 \( -name "*.py" -o -name "*.sh" -o -name "*.js" \) | sort
fi
