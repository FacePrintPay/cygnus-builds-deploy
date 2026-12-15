import os, glob, subprocess
from flask import Flask, jsonify, request, render_template_string

app = Flask(__name__)
HOME = os.path.expanduser("~")

INDEX_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Constellation25 Monolith</title>
    <style>
        body { font-family: monospace; background: #05050d; color: #00ff88; padding: 20px; }
        h1 { color: #00ffff; }
        .box { background: #0a0a16; border: 1px solid #00ff88; padding: 15px; margin-top: 15px; border-radius: 5px; }
        input { width: 100%; padding: 8px; background: #000; border: 1px solid #00ff88; color: #00ff88; font-family: monospace; margin-top: 5px; }
        pre { background: #000; padding: 10px; border: 1px solid #333; max-height: 300px; overflow-y: auto; color: #a9b7c6; }
    </style>
</head>
<body>
    <h1>🌌 Constellation25 Monolith Online</h1>
    <p>107,255 Files Indexed | Flask Engine Active</p>
    
    <div class="box">
        <h3>📂 File Explorer</h3>
        <input type="text" id="q" placeholder="Search files..." oninput="searchFiles()">
        <pre id="files">Type to search...</pre>
    </div>

    <script>
        function searchFiles() {
            let q = document.getElementById('q').value;
            fetch('/api/files?q=' + encodeURIComponent(q))
                .then(r => r.json())
                .then(d => {
                    document.getElementById('files').textContent = d.files.join('\\n');
                });
        }
        searchFiles();
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(INDEX_HTML)

@app.route('/api/files')
def list_files():
    q = request.args.get('q', '').lower()
    matches = []
    for root, dirs, files in os.walk(HOME):
        dirs[:] = [d for d in dirs if d not in ['node_modules', '__pycache__', '.git']]
        for file in files:
            rel = os.path.relpath(os.path.join(root, file), HOME)
            if not q or q in rel.lower():
                matches.append(rel)
                if len(matches) >= 100: break
        if len(matches) >= 100: break
    return jsonify({"files": matches})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
