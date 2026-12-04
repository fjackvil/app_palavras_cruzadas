"""Monta o vídeo explicativo do Palavras Cruzadas (9:16): tela gravada do app no centro, título da etapa em cima,
narração (vozes do repo voz) e legendas embaixo. Mesmo molde do vídeo do Consumo em Cruzeiros.
Rodar no servidor-fernando com ~/git/cineflashhq/venv/bin/python (precisa do Pillow)."""
import json, re, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

B = Path.home() / "video-palavras"; T = B / "tmp"; T.mkdir(exist_ok=True)
W, H = 1080, 1920
PW, PH, PX, PY = 630, 1400, 225, 292
VERDE, ESCURO, AMARELO = (46, 125, 50), (12, 48, 20), (255, 202, 40)
ANTON = str(Path.home() / "git/cineflashhq/assets/fonts/Anton-Regular.ttf")
DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
DEJAVU_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
LEAD, CAUDA, VMAX = 0.45, 0.8, 1.8
PAUSA_MAX = 0.7          # pausas da gravação (tempo sem a tela mudar) ficam com no máximo isto
cenas = json.load(open(B / "roteiro.json"))
legendas = json.load(open(B / "legendas.json"))

# trechos gravados de cada cena: (arquivo em cenas/, início, fim) em segundos; None = até o fim
TRECHOS = {
    "01_abertura": [("01_abertura", 1.2, None)],             # pula a tela inicial do Android
    "06_desafio": [("06_desafio", 0, None), ("06b_desafio", 0, None)],
    "08_whatsapp": [("08_whatsapp", 0, 12.4), ("08b_whatsapp", 0, None)],  # sem WhatsApp no emulador: corta o Chrome
}


def dur(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)],
                       capture_output=True, text=True).stdout.strip()
    return float(r) if r not in ("", "N/A") else 0.0


def ff(*a): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *map(str, a)], check=True)


def quadros(f):
    """Tempos em que a tela muda de verdade. Ignora a faixa de cima (o cronômetro do jogo muda a cada segundo) e
    quadros quase iguais (mpdecimate), para as pausas em que eu conferia a tela poderem ser encurtadas."""
    r = subprocess.run(["ffmpeg", "-i", str(f), "-vf", "crop=1080:2000:0:300,scale=270:500,mpdecimate,showinfo",
                        "-f", "null", "-"], capture_output=True, text=True).stderr
    return sorted(float(x) for x in re.findall(r"pts_time:([0-9.]+)", r))


def trecho(nome, ini, fim, destino):
    """Recorta e encurta as pausas longas (o tempo em que eu conferia a tela), em 30 fps constantes."""
    f = B / "cenas" / f"{nome}.mp4"
    ts = [t for t in quadros(f) if t >= ini and (fim is None or t <= fim)] + [fim or dur(f)]  # o fim conta como mudança
    base = ts[0]
    termos = []
    for a, b in zip(ts, ts[1:]):
        if b - a > PAUSA_MAX:
            termos.append(f"gt(T,{a - base + 0.001:.3f})*{b - a - PAUSA_MAX:.3f}")
    corte = f"trim=start={ini}" + (f":end={fim}" if fim else "")
    expr = "(T-(" + ("+".join(termos) or "0") + "))/TB"
    ff("-i", f, "-vf", f"{corte},setpts=PTS-STARTPTS,setpts='{expr}',fps=30,scale=1080:2400",
       "-an", "-c:v", "libx264", "-crf", "16", "-preset", "fast", destino)
    return destino


def gradiente(d):
    for y in range(H):
        t = y / H; d.line([(0, y), (W, y)], fill=tuple(round(VERDE[i] * (1 - t) + ESCURO[i] * t) for i in range(3)))


def icone(tam):
    ic = Image.open(B / "marca/icone.png").convert("RGBA").resize((tam, tam), Image.LANCZOS)
    m = Image.new("L", (tam, tam), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, tam - 1, tam - 1), tam // 5, fill=255)
    return ic, m


def fundo(titulo, sub, destino):
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im); gradiente(d)
    ic, m = icone(150)
    d.rounded_rectangle((54, 64, 54 + 162, 64 + 162), 36, fill=AMARELO)
    im.paste(ic, (60, 70), m)
    f = ImageFont.truetype(ANTON, 78)
    while d.textlength(titulo, font=f) > W - 290: f = ImageFont.truetype(ANTON, f.size - 4)
    d.text((250, 100), titulo, font=f, fill=AMARELO)
    d.text((252, 196), sub, font=ImageFont.truetype(DEJAVU, 30), fill=(215, 235, 215))
    sombra = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sombra).rounded_rectangle((PX - 8, PY + 6, PX + PW + 8, PY + PH + 20), 52, fill=170)
    im.paste((0, 0, 0), (0, 0), sombra.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((PX - 7, PY - 7, PX + PW + 7, PY + PH + 7), 50, fill=AMARELO)
    im.save(destino)


def cartao_final(destino):
    """Encerramento: ícone grande, nome, 'Baixe na Play Store' e 'sem anúncios, sem login'."""
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im); gradiente(d)
    tam = 420; x0 = (W - tam) // 2; y0 = 250
    sombra = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sombra).rounded_rectangle((x0, y0 + 14, x0 + tam, y0 + tam + 14), tam // 5, fill=160)
    im.paste((0, 0, 0), (0, 0), sombra.filter(ImageFilter.GaussianBlur(22)))
    d = ImageDraw.Draw(im)
    ic, m = icone(tam); im.paste(ic, (x0, y0), m)

    def centro(y, texto, fonte, cor):
        d.text(((W - d.textlength(texto, font=fonte)) / 2, y), texto, font=fonte, fill=cor)
    centro(730, "Palavras Cruzadas", ImageFont.truetype(ANTON, 120), AMARELO)
    centro(890, "Cruzadas e caça-palavras em português", ImageFont.truetype(DEJAVU, 38), (225, 240, 225))
    # botão "Baixe na Play Store"
    fb = ImageFont.truetype(DEJAVU_B, 52); txt = "Baixe na Play Store"
    bw = d.textlength(txt, font=fb) + 120; bx = (W - bw) / 2; by = 1010
    d.rounded_rectangle((bx, by, bx + bw, by + 112), 56, fill=AMARELO)
    d.text((bx + 60, by + 26), txt, font=fb, fill=ESCURO)
    fs = ImageFont.truetype(DEJAVU_B, 40)
    centro(1190, "Sem anúncios  •  Sem login", fs, (255, 255, 255))
    centro(1250, "Do Pequenos (4 anos) ao Super difícil", ImageFont.truetype(DEJAVU, 34), (215, 235, 215))
    # marca da Vilela Digit
    v = Image.open(B / "marca/vilela.png").convert("RGBA"); v.thumbnail((80, 80))
    fv = ImageFont.truetype(DEJAVU_B, 36); tv = "Vilela Digit"
    lw = v.width + 18 + d.textlength(tv, font=fv); lx = int((W - lw) / 2); ly = 1400
    im.paste(v, (lx, ly), v)
    d.text((lx + v.width + 18, ly + (v.height - 44) / 2), tv, font=fv, fill=(255, 255, 255))
    im.save(destino)


mascara = T / "mascara.png"
mk = Image.new("L", (PW, PH), 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, PW - 1, PH - 1), 44, fill=255); mk.save(mascara)


def tempo_ass(t):
    h, r = divmod(max(t, 0), 3600); m, s = divmod(r, 60); return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def ass(trechos, destino):
    cab = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: L,DejaVu Sans,54,&H00FFFFFF,&H00FFFFFF,&H00143014,&H96000000,-1,0,0,0,100,100,0,0,1,4,2,2,60,60,62,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    linhas = [f"Dialogue: 0,{tempo_ass(t['ini'] + LEAD)},{tempo_ass(t['fim'] + LEAD + 0.15)},L,,0,0,0,,{t['texto']}"
              for t in trechos]
    destino.write_text(cab + "\n".join(linhas) + "\n")


def clipe(i):
    partes = [trecho(n, a, b, T / f"{i}_p{k}.mp4") for k, (n, a, b) in enumerate(TRECHOS.get(i, [(i, 0, None)]))]
    if len(partes) == 1: return partes[0]
    junto = T / f"{i}_junto.mp4"
    ent = [x for p in partes for x in ("-i", p)]
    filtro = "".join(f"[{k}:v]setpts=PTS-STARTPTS[v{k}];" for k in range(len(partes)))
    filtro += "".join(f"[v{k}]" for k in range(len(partes))) + f"concat=n={len(partes)}:v=1[v]"
    ff(*ent, "-filter_complex", filtro, "-map", "[v]", "-c:v", "libx264", "-crf", "16", "-preset", "fast", junto)
    return junto


saidas = []
for c in cenas:
    i = c["id"]
    voz = B / "voz" / f"{i}.wav"; dv = dur(voz); alvo = LEAD + dv + CAUDA
    ass(legendas[i], T / f"{i}.ass")
    saida = T / f"{i}.mp4"
    if i == "10_final":
        cartao_final(T / "final.png"); total = alvo + 1.2
        filtro = (f"[0:v]ass={T / f'{i}.ass'},fade=in:st=0:d=0.3,fade=out:st={total - 0.4:.2f}:d=0.4,format=yuv420p[v];"
                  f"[1:a]aresample=48000,adelay={int(LEAD*1000)}:all=1,apad,atrim=0:{total:.2f}[a]")
        ff("-loop", "1", "-framerate", "30", "-i", T / "final.png", "-i", voz, "-filter_complex", filtro,
           "-map", "[v]", "-map", "[a]", "-t", f"{total:.2f}", "-r", "30", "-c:v", "libx264", "-preset", "medium",
           "-crf", "19", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", saida)
        print(f"{i}: voz {dv:.1f}s, cena {total:.1f}s", flush=True)
        saidas.append(saida); continue
    sub = "Cruzadas e caça-palavras"
    fundo(c["titulo"], sub, T / f"{i}_fundo.png")
    clip = clipe(i); dvid = dur(clip)
    vel = 1.0 if dvid <= alvo else min(dvid / alvo, VMAX)
    total = max(alvo, dvid / vel)
    filtro = (f"[1:v]fps=30,setpts=(PTS-STARTPTS)/{vel:.4f},scale={PW}:{PH},format=yuva420p,"
              f"tpad=stop_mode=clone:stop_duration={total:.2f},trim=duration={total:.2f}[ph];"
              f"[3:v]format=gray,loop=-1:1,trim=duration={total:.2f}[mk];[ph][mk]alphamerge[phr];"
              f"[0:v][phr]overlay={PX}:{PY}:shortest=1,ass={T / f'{i}.ass'},"
              f"fade=in:st=0:d=0.25,fade=out:st={total - 0.25:.2f}:d=0.25,format=yuv420p[v];"
              f"[2:a]aresample=48000,adelay={int(LEAD*1000)}:all=1,apad,atrim=0:{total:.2f}[a]")
    ff("-loop", "1", "-framerate", "30", "-i", T / f"{i}_fundo.png", "-i", clip, "-i", voz,
       "-loop", "1", "-i", mascara, "-filter_complex", filtro, "-map", "[v]", "-map", "[a]",
       "-t", f"{total:.2f}", "-r", "30", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
       "-c:a", "aac", "-b:a", "160k", "-ar", "48000", saida)
    print(f"{i}: voz {dv:.1f}s, gravação {dvid:.1f}s, velocidade {vel:.2f}x, cena {total:.1f}s", flush=True)
    saidas.append(saida)

lista = T / "lista.txt"; lista.write_text("".join(f"file '{p}'\n" for p in saidas))
final = B / "palavras-cruzadas-explicativo.mp4"
ff("-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", "-movflags", "+faststart", final)
print("ok", final, f"{dur(final):.1f}s")
