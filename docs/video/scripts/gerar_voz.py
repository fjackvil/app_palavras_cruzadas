"""Gera a narração de cada cena (vozes do repo voz). Uso: python3 gerar_voz.py [ids...]"""
import json, os, sys
sys.path.insert(0, os.path.expanduser("~/git/voz"))
from falar import falar_varias
base = os.path.expanduser("~/video-palavras"); saida = f"{base}/voz"; os.makedirs(saida, exist_ok=True)
so = sys.argv[1:]
cenas = [c for c in json.load(open(f"{base}/roteiro.json")) if not so or c["id"] in so]
print(falar_varias([(c.get("voz_texto", c["fala"]), c["voz"], f"{saida}/{c['id']}.wav") for c in cenas]))
