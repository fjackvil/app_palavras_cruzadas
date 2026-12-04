"""Tempo de cada palavra pelo Whisper; o texto da legenda é o do roteiro (grafia certa), distribuído pelos tempos.
Rodar com ~/git/voz/venv-voz/bin/python."""
import json, whisper
from pathlib import Path
base = Path.home() / "video-palavras"
cenas = json.load(open(base / "roteiro.json"))
m = whisper.load_model("small")
saida = {}
for c in cenas:
    r = m.transcribe(str(base / "voz" / f"{c['id']}.wav"), language="pt", word_timestamps=True)
    ws = [w for s in r["segments"] for w in s["words"]]
    texto = c["fala"].split()
    n, k = len(texto), len(ws)
    def ini(i): return ws[min(k - 1, round(i * k / n))]["start"]
    def fim(i): return ws[min(k - 1, round((i + 1) * k / n) - 1)]["end"]
    trechos, comeco = [], 0
    for i, p in enumerate(texto):
        atual = " ".join(texto[comeco:i + 1])
        prox = len(atual) + 1 + len(texto[i + 1]) if i + 1 < n else 999
        if i == n - 1 or prox > 44 or (p.endswith((".", "?", "!", ",")) and len(atual) > 12):
            trechos.append({"ini": ini(comeco), "fim": fim(i), "texto": atual}); comeco = i + 1
    saida[c["id"]] = trechos
json.dump(saida, open(base / "legendas.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(saida["04_cruzada"], ensure_ascii=False))
