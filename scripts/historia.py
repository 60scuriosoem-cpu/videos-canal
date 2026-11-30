"""Historinha animada — Curioso em 60s. Teste: "Por que a Torre de Pisa não cai?"

Uso: python3 historia.py saida.mp4
Tudo desenhado por código (sem imagens de terceiros). Voz Piper + música gerada.
"""
import math, os, shutil, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gerador_quiz as v1
import gerador_quiz_v2 as v2
from gerador_quiz_v2 import W, H, FPS, SR, YEL, WHITE, GREEN, font, ease, back, texto, mascote, fundo, formas, wrap

RED = (240, 70, 70)
STONE = (236, 228, 210)
SOIL1, SOIL2 = (120, 84, 50), (92, 62, 36)

CENAS = [  # (id, fala, legenda grande)
    ("gancho", "Por que a Torre de Pisa não cai? A resposta é engenharia pura.", "Por que a Torre de Pisa NÃO CAI?"),
    ("obra", "A obra começou em mil cento e setenta e três, na Itália.", "1173: começa a obra"),
    ("inclina", "Cinco anos depois, ela já entortava. O solo era mole, e a fundação tinha só três metros.", "Solo mole + fundação de 3 m"),
    ("pausa", "Aí vieram as guerras, e a obra parou por quase cem anos. E foi isso que salvou a torre: o solo teve tempo de se firmar.", "A pausa salvou a torre"),
    ("perigo", "Em mil novecentos e noventa, a inclinação passou de cinco graus e meio. Ela estava quase caindo, e foi fechada.", "1990: quase caindo!"),
    ("conserto", "Os engenheiros tiraram terra por baixo do lado mais alto. A torre voltou quarenta e quatro centímetros.", "Tiraram terra do lado alto"),
    ("final", "Hoje ela está estável por pelo menos duzentos anos. Mais histórias assim no canal Curioso em 60s no YouTube. Se inscreve!", "Mais histórias no YouTube"),
]

# ---------- torre ----------
_torre = None
def torre_img(andares=8):
    """Torre com n andares visíveis (de baixo pra cima), em imagem RGBA com a base no centro de baixo."""
    tw, fh = 290, 98
    im = Image.new("RGBA", (tw + 60, fh * 8 + 70), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    base_y = im.height
    for i in range(andares):
        y1 = base_y - (i + 1) * fh; y0 = y1 + fh
        w = tw if i < 7 else tw * 0.72
        x0 = (im.width - w) / 2
        d.rectangle([x0, y1, x0 + w, y0], fill=STONE + (255,), outline=(170, 160, 140, 255), width=3)
        n = 5 if i < 7 else 4
        for k in range(n):  # arcos
            ax = x0 + 14 + k * (w - 28) / n; aw = (w - 28) / n - 10
            d.rounded_rectangle([ax, y1 + 16, ax + aw, y0 - 8], radius=int(aw / 2), fill=(150, 140, 125, 255))
        d.rectangle([x0 - 6, y1, x0 + w + 6, y1 + 8], fill=(200, 190, 170, 255))
    return im

def desenha_torre(base, cx, by, ang, andares=8):
    t = torre_img(andares)
    r = t.rotate(-ang, resample=Image.BICUBIC, expand=True, center=(t.width / 2, t.height))
    # depois do expand, achar onde ficou o ponto base: recalcula pela geometria
    a = math.radians(-ang)
    w, h = t.size
    # cantos relativos à base (w/2, h)
    pts = [(-w / 2, -h), (w / 2, -h), (-w / 2, 0), (w / 2, 0)]
    rx = [p[0] * math.cos(a) + p[1] * math.sin(a) for p in pts]
    ry = [-p[0] * math.sin(a) + p[1] * math.cos(a) for p in pts]
    ox, oy = -min(rx), -min(ry)
    base.alpha_composite(r, (int(cx - ox), int(by - oy)))

def chao(ov, y, mole=False, t=0.0, buraco=0.0):
    d = ImageDraw.Draw(ov)
    d.rectangle([0, y, W, y + 60], fill=(70, 140, 70, 255))
    d.rectangle([0, y + 60, W, H], fill=SOIL1 + (255,))
    for k in range(6):
        yy = y + 120 + k * 90 + (8 * math.sin(t * 3 + k) if mole else 0)
        d.line([(0, yy), (W, yy + (20 * math.sin(k) if mole else 0))], fill=SOIL2 + (255,), width=6)
    if mole:
        texto(ov, "argila e areia", 44, W / 2, y + 220, (255, 230, 190), 230)
    if buraco > 0:  # terra sendo retirada (lado alto = esquerda)
        bx = W / 2 - 230
        d.ellipse([bx - 120 * buraco, y + 40, bx + 120 * buraco, y + 40 + 120 * buraco], fill=(50, 32, 18, 255))

def legenda(ov, txt, lt):
    e = back(lt / 0.45)
    linhas = wrap(txt, 18)
    y = 170
    for i, ln in enumerate(linhas):
        texto(ov, ln, 86 * min(1, 0.6 + 0.4 * e), W / 2, y + 30 * (1 - ease(lt / 0.4)), YEL if i == len(linhas) - 1 else WHITE, 255 * ease(lt / 0.3))
        y += 104

def sub(ov, fala, lt, dur):
    """legenda da fala, por blocos de ~6 palavras sincronizados por tempo."""
    pal = fala.split(); n = max(1, math.ceil(len(pal) / 6))
    i = min(n - 1, int(lt / max(dur, 0.1) * n))
    bloco = " ".join(pal[i * 6:(i + 1) * 6])
    d = ImageDraw.Draw(ov)
    f = font(46); bb = d.textbbox((0, 0), bloco, font=f)
    w = bb[2] - bb[0]
    d.rounded_rectangle([W / 2 - w / 2 - 24, 1660, W / 2 + w / 2 + 24, 1740], radius=20, fill=(0, 0, 0, 150))
    d.text((W / 2, 1672), bloco, font=f, fill=WHITE + (255,), anchor="ma")

def angulo_grau(g, lt):
    return g

def frame(cid, fala, leg, lt, dur, tg, total):
    tema = {"gancho": 0, "obra": 1, "inclina": 1, "pausa": 3, "perigo": 2, "conserto": 1, "final": 0}[cid]
    im = fundo(tema, tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, tema, tg)
    d = ImageDraw.Draw(ov)
    d.rectangle([0, 0, int(W * tg / total), 14], fill=YEL + (255,))
    GY = 1380  # linha do chão
    p = lt / dur
    if cid == "gancho":
        chao(ov, GY)
        im.alpha_composite(ov); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        desenha_torre(im, W / 2, GY + 10, 4 + 1.5 * math.sin(tg * 2))
        texto(ov, "?", 160 * back(lt / 0.5) + 1, W / 2 + 260, 700, YEL)
        mascote(ov, 210, 1250, 0.8, tg, "pensando")
    elif cid == "obra":
        chao(ov, GY)
        im.alpha_composite(ov); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        n = max(1, min(8, int(1 + p * 9)))
        desenha_torre(im, W / 2, GY + 10, 0, n)
        # guindaste simples
        d2 = ImageDraw.Draw(ov)
        d2.line([(860, GY), (860, 560)], fill=YEL + (255,), width=14)
        d2.line([(860, 560), (600, 560)], fill=YEL + (255,), width=12)
        cy = 560 + 120 + 40 * math.sin(tg * 3)
        d2.line([(640, 560), (640, cy)], fill=(220, 220, 220, 255), width=4)
        d2.rectangle([610, cy, 670, cy + 40], fill=STONE + (255,))
        mascote(ov, 190, 1250, 0.75, tg, "normal")
    elif cid == "inclina":
        chao(ov, GY, mole=True, t=tg)
        im.alpha_composite(ov); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ang = 4 * ease(p * 1.3)
        desenha_torre(im, W / 2, GY + 10 + 30 * ease(p * 1.3), ang, 3)
        d2 = ImageDraw.Draw(ov)
        # fundação rasa
        d2.rectangle([W / 2 - 140, GY + 40, W / 2 + 140, GY + 110], outline=RED + (255,), width=6)
        texto(ov, "fundação: 3 m", 48, W / 2, GY + 130, RED)
        mascote(ov, 190, 1250, 0.75, tg, "pensando")
    elif cid == "pausa":
        chao(ov, GY, mole=False)
        im.alpha_composite(ov); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        desenha_torre(im, W / 2 + 120, GY + 30, 4, 3)
        # relógio de anos passando
        ano = int(1178 + (1272 - 1178) * ease(p))
        cx, cy = 290, 760
        d2 = ImageDraw.Draw(ov)
        d2.ellipse([cx - 150, cy - 150, cx + 150, cy + 150], outline=WHITE + (255,), width=10, fill=(30, 20, 60, 200))
        a = tg * 6
        d2.line([(cx, cy), (cx + 110 * math.sin(a), cy - 110 * math.cos(a))], fill=YEL + (255,), width=10)
        d2.line([(cx, cy), (cx + 70 * math.sin(a / 12), cy - 70 * math.cos(a / 12))], fill=WHITE + (255,), width=12)
        texto(ov, str(ano), 90, cx, cy + 180, YEL)
        texto(ov, "solo firmando", 46, W / 2 + 120, GY + 200, (200, 255, 200), 255 * ease((p - 0.4) / 0.3))
        mascote(ov, 880, 640, 0.7, tg, "feliz", lt)
    elif cid == "perigo":
        chao(ov, GY)
        im.alpha_composite(ov); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ang = 4 + 1.5 * ease(p * 1.4) + (0.4 * math.sin(tg * 25) if p > 0.5 else 0)
        desenha_torre(im, W / 2 + 60, GY + 10, ang)
        texto(ov, f"{ang:.1f}°".replace(".", ","), 110, 250, 640, RED)
        if p > 0.55:
            a = 255 if int(tg * 4) % 2 == 0 else 120
            d.rounded_rectangle([600, 1450, 1000, 1550], radius=24, fill=RED + (a,))
            texto(ov, "FECHADA", 64, 800, 1462, WHITE)
        mascote(ov, 190, 1250, 0.75, tg, "pensando")
    elif cid == "conserto":
        chao(ov, GY, buraco=ease(p * 1.2))
        im.alpha_composite(ov); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ang = 5.5 - 1.5 * ease((p - 0.25) / 0.6)
        desenha_torre(im, W / 2, GY + 10, ang)
        d2 = ImageDraw.Draw(ov)
        # seta mostrando a volta
        if p > 0.3:
            d2.arc([W / 2 - 200, 520, W / 2 + 300, 1020], 250, 300, fill=GREEN + (255,), width=14)
            texto(ov, "-44 cm", 80, W / 2 + 330, 470, GREEN, 255 * ease((p - 0.3) / 0.3))
        mascote(ov, 190, 1250, 0.75, tg, "feliz", lt)
    elif cid == "final":
        chao(ov, GY)
        im.alpha_composite(ov); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        desenha_torre(im, 210, GY + 10, 4)
        e2 = back((lt - 0.8) / 0.5)
        if e2 > 0:
            cx = 760; bw = 480 * max(0.01, e2)
            d2 = ImageDraw.Draw(ov)
            d2.rounded_rectangle([cx - bw / 2, 760, cx + bw / 2, 900], radius=36, fill=(230, 30, 40, 255))
            if e2 > 0.6:
                d2.polygon([(cx - 190, 800), (cx - 190, 860), (cx - 140, 830)], fill=WHITE + (255,))
                texto(ov, "Se inscreve!", 54, cx + 30, 796, WHITE)
            texto(ov, "Curioso em 60s", 58, cx, 930, WHITE)
        mascote(ov, 780, 1170, 0.95, tg, "feliz", lt)
    legenda(ov, leg, lt)
    sub(ov, fala, lt, dur)
    texto(ov, "@curiosoem60s.br", 40, W / 2, 1830, (190, 175, 230), 220)
    im.alpha_composite(ov)
    return im.convert("RGB")

def build(out):
    v1.TMP = TMP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_tmp3")
    shutil.rmtree(TMP, ignore_errors=True); os.makedirs(TMP)
    tl = []
    for i, (cid, fala, leg) in enumerate(CENAS):
        v = v1.tts(fala, f"c{i}")
        tl.append((cid, fala, leg, len(v) / SR + 0.45, v))
    total = sum(x[3] for x in tl)
    n = int(SR * total) + SR
    voice = np.zeros(n, np.float32); t0 = 0.0
    for cid, fala, leg, dur, v in tl:
        s = int((t0 + 0.15) * SR); voice[s:s + len(v)] += v[: n - s]
        w = v1.tone(520, 0.12, 0.12, 20)  # "whoosh" curto de transição
        s2 = int(t0 * SR); voice[s2:s2 + len(w)] += w[: n - s2]
        t0 += dur
    mus = v1.music(n / SR) * 0.8; mus = np.pad(mus, (0, max(0, n - len(mus))))[:n]
    mix = voice + mus; mix = np.clip(mix / max(1.0, np.abs(mix).max()), -1, 1)
    wav = os.path.join(TMP, "mix.wav")
    with wave.open(wav, "w") as wv:
        wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(SR)
        wv.writeframes((mix * 32767).astype(np.int16).tobytes())
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    i, t0 = 0, 0.0
    for cid, fala, leg, dur, _ in tl:
        nf = int(round((t0 + dur) * FPS)) - int(round(t0 * FPS))
        for k in range(nf):
            p.stdin.write(frame(cid, fala, leg, k / FPS, dur, i / FPS, total).tobytes()); i += 1
        t0 += dur
    p.stdin.close(); p.wait()
    shutil.rmtree(TMP, ignore_errors=True)
    return total

if __name__ == "__main__":
    print(f"duração: {build(sys.argv[1]):.1f}s")
