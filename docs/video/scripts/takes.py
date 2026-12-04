"""Gera 3 tomadas de cada fala em takes/ (depois: escolher_take.py fica com a mais fiel ao roteiro).
A Qwen usa semente fixa, então cada tomada leva uma pontuação um pouco diferente para sair outra leitura."""
import json, os, sys
from pathlib import Path
sys.path.insert(0, os.path.expanduser("~/git/voz"))
from falar import falar_varias
base = Path.home() / "video-palavras"; tk = base / "takes"; tk.mkdir(exist_ok=True)
so = sys.argv[1:]
cenas = [c for c in json.load(open(base / "roteiro.json")) if not so or c["id"] in so]
def variantes(t):
    return [t, t.replace(", ", "... ", 1), t.replace(". ", "! ", 1).rstrip(".") + "!"]
falar_varias([(v, c["voz"], str(tk / f"{c['id']}_{n}.wav"))
              for c in cenas for n, v in enumerate(variantes(c.get("voz_texto", c["fala"])))])
