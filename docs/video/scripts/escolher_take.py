"""Ouve as tomadas com o Whisper e copia para voz/ a mais parecida com o roteiro (empate: a mais curta). Rodar com ~/git/voz/venv-voz/bin/python."""
import json, re, shutil, sys, difflib, whisper
import soundfile as sf
from pathlib import Path
base = Path.home() / "video-palavras"; tk = base / "takes"
so = sys.argv[1:]
cenas = [c for c in json.load(open(base / "roteiro.json")) if not so or c["id"] in so]
norm = lambda t: re.sub(r"[^\wáéíóúâêôãõçà ]", " ", t.lower()).split()
m = whisper.load_model("small")
for c in cenas:
    cands = sorted(tk.glob(f"{c['id']}_*.wav")) + [f for f in [base / "voz" / f"{c['id']}.wav"] if f.exists()]
    notas = []
    for f in cands:
        txt = m.transcribe(str(f), language="pt")["text"].strip()
        notas.append((difflib.SequenceMatcher(None, norm(c["fala"]), norm(txt)).ratio(), f, txt))
    # entre as quase tão fiéis quanto a melhor, fica a mais curta (evita tomadas com pausas longas)
    topo = max(n[0] for n in notas)
    melhor = min((n for n in notas if n[0] >= topo - 0.06), key=lambda n: sf.info(str(n[1])).duration)
    print(f"{c['id']} {melhor[0]:.2f} {melhor[1].name} | {melhor[2]}", flush=True)
    if melhor[1].parent == tk: shutil.copy(melhor[1], base / "voz" / f"{c['id']}.wav")
