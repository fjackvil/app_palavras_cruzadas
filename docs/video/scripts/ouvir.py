"""Transcreve cada fala gerada, para conferir. Rodar com ~/git/voz/venv-voz/bin/python."""
import json, sys, whisper
from pathlib import Path
base = Path.home() / "video-palavras"
so = sys.argv[1:]
cenas = [c for c in json.load(open(base / "roteiro.json")) if not so or c["id"] in so]
m = whisper.load_model("small")
for c in cenas:
    print(c["id"], "|", m.transcribe(str(base / "voz" / f"{c['id']}.wav"), language="pt")["text"].strip(), flush=True)
