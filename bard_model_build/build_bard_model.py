from pathlib import Path
import html
import re

build_dir = Path.home() / "bard_model_build"
src_list = build_dir / "bard_sources.list"
out_txt = build_dir / "bard_corpus.txt"
max_bytes = 250_000
written = 0
files_used = 0

with out_txt.open("w", encoding="utf-8") as out:
for line in src_list.read_text(encoding="utf-8").splitlines():
    p = Path(line.strip())
    if not p.is_file():
        continue
    raw = p.read_text(encoding="utf-8", errors="replace")
    if p.suffix.lower() in (".html", ".htm"):
        raw = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", raw, flags=re.S | re.I)
        raw = re.sub(r"<[^>]+>", " ", raw)
        raw = html.unescape(raw)
    clean = " ".join(raw.split())[:8000]
    if not clean:
        continue
    chunk = f"\n--- SOURCE: {p} ---\n{clean}\n"
    b = chunk.encode("utf-8")
    if written + len(b) > max_bytes:
        break
    out.write(chunk)
    written += len(b)
    files_used += 1

excerpts = out_txt.read_text(encoding="utf-8", errors="replace")[:12000].replace('"""', '"" "')
modelfile = (
'FROM llama3.2:1b\n'
'PARAMETER num_ctx 1024\n'
'PARAMETER temperature 0.3\n\n'
'SYSTEM """You are the Pathos and Planetary Agent sovereign assistant for CyGeL and VideoCourts.\n'
'Use the distilled Bard archive excerpts below as context when relevant, keep answers concise, '
'and note you are a drafting and navigation aid rather than a licensed attorney.\n\n'
'BARD ARCHIVE EXCERPTS:\n'
f'{excerpts}\n'
'"""\n'
)
(build_dir / "Modelfile").write_text(modelfile, encoding="utf-8")
print(f"FILES_USED={files_used} CORPUS_BYTES={written} MODELFILE_OK=1")
