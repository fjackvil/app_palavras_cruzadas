"""Ouve as tomadas com o Whisper e copia para voz/ a mais parecida com o roteiro (empate: a mais curta)
e descarta a tomada cujo timbre escorregou para outra voz (semelhança < 0,97 com a gravação de referência). Rodar com ~/git/voz/venv-voz/bin/python."""
import json, re, shutil, sys, difflib, whisper
import soundfile as sf
import torch, torch.nn.functional as F
from qwen_tts import Qwen3TTSModel
from pathlib import Path
base = Path.home() / "video-palavras"; tk = base / "takes"
so = sys.argv[1:]
cenas = [c for c in json.load(open(base / "roteiro.json")) if not so or c["id"] in so]
norm = lambda t: re.sub(r"[^\wáéíóúâêôãõçà ]", " ", t.lower()).split()
m = whisper.load_model("small")
# a voz clonada às vezes escorrega para outro timbre: tomada parecida demais com outra voz fica de fora
qw = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-0.6B-Base", device_map="cuda:0" if torch.cuda.is_available() else "cpu")
def emb(f): return qw.create_voice_clone_prompt(ref_audio=str(f), x_vector_only_mode=True)[0].ref_spk_embedding.float().flatten()
refs = {n: emb(Path.home() / f"git/voz/vozes/{n}.wav") for n in ("fernando", "alice", "dora", "alex")}
def mesma_voz(f, voz):
    e = emb(f); s = {n: F.cosine_similarity(e, r, dim=0).item() for n, r in refs.items()}
    return s[voz] >= 0.97 and max(s, key=s.get) == voz
for c in cenas:
    cands = sorted(tk.glob(f"{c['id']}_*.wav")) + [f for f in [base / "voz" / f"{c['id']}.wav"] if f.exists()]
    notas = []
    for f in cands:
        if not mesma_voz(f, c["voz"]):
            print(f"  {f.name}: timbre fora da voz {c['voz']}, descartada", flush=True); continue
        txt = m.transcribe(str(f), language="pt")["text"].strip()
        notas.append((difflib.SequenceMatcher(None, norm(c["fala"]), norm(txt)).ratio(), f, txt))
    # entre as quase tão fiéis quanto a melhor, fica a mais curta (evita tomadas com pausas longas)
    topo = max(n[0] for n in notas)
    melhor = min((n for n in notas if n[0] >= topo - 0.06), key=lambda n: sf.info(str(n[1])).duration)
    print(f"{c['id']} {melhor[0]:.2f} {melhor[1].name} | {melhor[2]}", flush=True)
    if melhor[1].parent == tk: shutil.copy(melhor[1], base / "voz" / f"{c['id']}.wav")
