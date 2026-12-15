#!/data/data/com.termux/files/usr/bin/bash
set -euo pipefail
MOD_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
echo "=== Standalone Module: 22971520-65a0-4178-8759-4d187cbe12b0 (SHA256: 9e2206c06df6) ==="
cd "$MOD_DIR/src"
if [ -f "main.py" ]; then python3 main.py "$@"
elif [ -f "index.js" ]; then node index.js "$@"
elif [ -f "run.sh" ]; then bash run.sh "$@"
else
    echo "Module '22971520-65a0-4178-8759-4d187cbe12b0' ready. Entrypoints:"
    find . -maxdepth 2 \( -name "*.py" -o -name "*.sh" -o -name "*.js" \) | sort
fi
