"""Gerador de quiz v2 — Curioso em 60s (vídeo com movimento real).

Uso: python3 gerador_quiz_v2.py roteiro.json saida.mp4
Mesmo formato de roteiro do v1:
{"gancho","fala_gancho","perguntas":[{"pergunta","opcoes":[3],"correta":0-2,"fato","aberto"?}],"fala_final","contagem"?}

Diferenças para o v1 (políticas de monetização do Instagram):
- nada de "texto parado": fundo animado com câmera (zoom/pan), formas flutuando,
  textos entrando com animação, mascote animado (lupa 60s) que reage, confete na resposta;
- cada pergunta tem uma cor/tema próprio;
- sem pedir curtida/comentário (isca de engajamento); só "Se inscreve no YouTube" / "Segue pra mais".
"""
import json, math, os, random, shutil, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gerador_quiz as v1  # reaproveita voz, sons e música

W, H, FPS, SR = 1080, 1920, 30, 22050
POP = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
YEL, WHITE, GREEN = (255, 204, 0), (255, 255, 255), (60, 220, 120)
HANDLE = "@curiosoem60s.br"
TEMAS = [  # (topo, base, destaque das formas)
    ((14, 10, 40), (70, 22, 120), (150, 90, 255)),
    ((6, 20, 45), (10, 80, 130), (60, 200, 255)),
    ((30, 8, 30), (120, 25, 80), (255, 100, 170)),
    ((8, 28, 22), (15, 100, 70), (80, 240, 160)),
]
F = {}
def font(s):
    s = max(8, int(s))
    if s not in F:
        F[s] = ImageFont.truetype(POP, s)
    return F[s]

def ease(x):  # ease-out cúbico, 0..1
    x = min(1.0, max(0.0, x)); return 1 - (1 - x) ** 3

def back(x):  # leve "pulo" no fim
    x = min(1.0, max(0.0, x)); c = 1.7
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

def wrap(txt, width):
    import textwrap; return textwrap.wrap(txt, width)

# ---------- fundos com câmera ----------
_bg = {}
def fundo(tema, t):
    if tema not in _bg:
        top, bot, _ = TEMAS[tema]
        BW, BH = int(W * 1.25), int(H * 1.25)
        y = np.linspace(0, 1, BH)[:, None]; x = np.linspace(0, 1, BW)[None, :]
        g = 0.65 * y + 0.35 * (0.5 + 0.5 * np.sin(3 * x + 2 * y))
        arr = np.zeros((BH, BW, 3), np.float32)
        for c in range(3):
            arr[:, :, c] = top[c] + (bot[c] - top[c]) * g
        # vinheta
        r = np.sqrt((x - 0.5) ** 2 + (y - 0.5) ** 2)
        arr *= (1 - 0.45 * np.clip(r / 0.75, 0, 1) ** 2)[:, :, None]
        _bg[tema] = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    b = _bg[tema]
    z = 1.0 + 0.08 * (0.5 + 0.5 * math.sin(t * 0.35))          # zoom lento
    cw, ch = int(b.width / 1.25 / z * 1.0), int(b.height / 1.25 / z)
    cx = (b.width - cw) / 2 + 60 * math.sin(t * 0.21)            # pan
    cy = (b.height - ch) / 2 + 80 * math.cos(t * 0.17)
    return b.crop((int(cx), int(cy), int(cx) + cw, int(cy) + ch)).resize((W, H), Image.BILINEAR)

# ---------- formas flutuando ----------
random.seed(60)
FORMAS = [dict(x=random.uniform(0, W), y=random.uniform(0, H), r=random.uniform(18, 70),
               vy=random.uniform(-40, -12), fase=random.uniform(0, 6.28),
               tipo=random.choice(["o", "o", "?", "+"])) for _ in range(16)]

def formas(ov, tema, t):
    d = ImageDraw.Draw(ov); cor = TEMAS[tema][2]
    for f in FORMAS:
        y = (f["y"] + f["vy"] * t) % (H + 200) - 100
        x = f["x"] + 40 * math.sin(t * 0.8 + f["fase"])
        a = int(40 + 30 * math.sin(t * 1.3 + f["fase"]))
        if f["tipo"] == "o":
            d.ellipse([x - f["r"], y - f["r"], x + f["r"], y + f["r"]], outline=cor + (a,), width=6)
        elif f["tipo"] == "?":
            d.text((x, y), "?", font=font(f["r"] * 2), fill=cor + (a,), anchor="mm")
        else:
            d.text((x, y), "+", font=font(f["r"] * 1.6), fill=cor + (a,), anchor="mm")

# ---------- mascote: lupa 60s com olhos ----------
def mascote(ov, cx, cy, s, t, humor="normal", lt=0.0):
    d = ImageDraw.Draw(ov)
    pulo = 0
    if humor == "feliz":
        pulo = -abs(math.sin(lt * 9)) * 40 * max(0, 1 - lt / 1.2)
    bob = 10 * math.sin(t * 3)
    cy = cy + bob + pulo
    R = 95 * s
    ang = 0.15 * math.sin(t * 2)
    # cabo
    hx, hy = cx + R * 0.72, cy + R * 0.72
    ex, ey = hx + R * 0.75 * math.cos(math.pi / 4 + ang), hy + R * 0.75 * math.sin(math.pi / 4 + ang)
    d.line([hx, hy, ex, ey], fill=YEL + (255,), width=int(30 * s))
    d.ellipse([ex - 15 * s, ey - 15 * s, ex + 15 * s, ey + 15 * s], fill=YEL + (255,))
    # lente
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(40, 20, 90, 235), outline=YEL + (255,), width=int(18 * s))
    # olhos
    pisca = (t % 3.2) < 0.12
    olhar = 10 * s * math.sin(t * 1.5)
    for dx in (-0.36, 0.36):
        ox, oy = cx + dx * R, cy - 0.18 * R
        if pisca:
            d.line([ox - 18 * s, oy, ox + 18 * s, oy], fill=WHITE + (255,), width=int(6 * s))
        else:
            d.ellipse([ox - 22 * s, oy - 26 * s, ox + 22 * s, oy + 26 * s], fill=WHITE + (255,))
            d.ellipse([ox - 10 * s + olhar, oy - 8 * s, ox + 10 * s + olhar, oy + 12 * s], fill=(20, 10, 40, 255))
    # boca
    if humor == "feliz":
        d.chord([cx - 0.38 * R, cy + 0.05 * R, cx + 0.38 * R, cy + 0.55 * R], 0, 180, fill=WHITE + (255,))
    elif humor == "pensando":
        d.ellipse([cx - 0.1 * R, cy + 0.25 * R, cx + 0.1 * R, cy + 0.42 * R], fill=WHITE + (255,))
    else:
        d.arc([cx - 0.3 * R, cy + 0.05 * R, cx + 0.3 * R, cy + 0.45 * R], 20, 160, fill=WHITE + (255,), width=int(7 * s))
    d.text((cx - 0.25 * R, cy + 1.32 * R), "60s", font=font(44 * s), fill=YEL + (255,), anchor="mm")

# ---------- confete ----------
CONF = [dict(vx=random.uniform(-700, 700), vy=random.uniform(-1500, -600), c=random.choice(
    [(255, 204, 0), (60, 220, 120), (255, 100, 170), (60, 200, 255), (255, 255, 255)]),
    r=random.uniform(8, 16), rot=random.uniform(0, 6)) for _ in range(70)]

def confete(ov, lt, ox, oy):
    if lt > 1.6: return
    d = ImageDraw.Draw(ov)
    for p in CONF:
        x = ox + p["vx"] * lt; y = oy + p["vy"] * lt + 1400 * lt * lt
        a = int(255 * max(0, 1 - lt / 1.6)); r = p["r"]
        w = r * abs(math.cos(p["rot"] + lt * 10))
        d.rectangle([x - w, y - r / 2, x + w, y + r / 2], fill=p["c"] + (a,))

def texto(ov, txt, size, cx, y, fill, alpha=255, dx=0):
    d = ImageDraw.Draw(ov)
    d.text((cx + dx, y), txt, font=font(size), fill=fill + (int(alpha),), anchor="ma")

# ---------- quadro ----------
def frame(st, tg, total, lt):
    tema = st.get("n", 0) % len(TEMAS) if st["kind"] not in ("gancho", "final") else 0
    im = fundo(tema, tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, tema, tg)
    d = ImageDraw.Draw(ov)
    d.rectangle([0, 0, int(W * tg / total), 14], fill=YEL + (255,))
    k = st["kind"]
    if k == "gancho":
        e = back(lt / 0.5)
        texto(ov, "?", 220 * e + 1, W / 2, 330, YEL)
        y = 760
        for i, line in enumerate(wrap(st["texto"], 14)):
            ee = ease((lt - 0.15 * i) / 0.4)
            texto(ov, line, 118, W / 2, y + 120 * (1 - ee), WHITE, 255 * ee); y += 150
        mascote(ov, W / 2, 1550, 1.3, tg, "normal")
    elif k == "final":
        e = ease(lt / 0.5)
        texto(ov, "Quiz completo", 96, W / 2, 470 - 80 * (1 - e), WHITE, 255 * e)
        texto(ov, "no YouTube!", 120, W / 2, 590 - 80 * (1 - e), YEL, 255 * e)
        e2 = back((lt - 0.3) / 0.5)
        bw = 760 * max(0.01, e2); cx = W / 2
        d.rounded_rectangle([cx - bw / 2, 820, cx + bw / 2, 980], radius=40, fill=(230, 30, 40, 255))
        if e2 > 0.6:
            d.polygon([(cx - 270, 860), (cx - 270, 940), (cx - 200, 900)], fill=WHITE + (255,))
            texto(ov, "Se inscreve!", 70, cx + 40, 855, WHITE)
        e3 = ease((lt - 0.6) / 0.5)
        texto(ov, "Canal: Curioso em 60s", 58, W / 2, 1040, WHITE, 255 * e3)
        texto(ov, "Segue pra mais quiz todo dia", 50, W / 2, 1130, (210, 195, 245), 255 * e3)
        mascote(ov, W / 2, 1480, 1.25, tg, "feliz", lt)
    else:
        q = st["q"]
        texto(ov, f"PERGUNTA {st['n']}/{st['tot']}", 58, W / 2, 150, YEL)
        y = 270
        for i, line in enumerate(wrap(q["pergunta"], 18)):
            ee = ease((lt - 0.08 * i) / 0.35) if k == "perg" else 1
            texto(ov, line, 84, W / 2, y + 60 * (1 - ee), WHITE, 255 * ee); y += 106
        y0 = max(y + 60, 720)
        aberto = q.get("aberto", False)
        for j, o in enumerate(q["opcoes"]):
            yy = y0 + j * 170
            ee = back((lt - 0.25 - 0.12 * j) / 0.4) if k == "perg" else 1
            dx = (1 - ee) * (W if j % 2 == 0 else -W) * 0.6
            ok = k == "resp" and j == q["correta"] and not aberto
            dim = k == "resp" and not ok and not aberto
            grow = 0
            if ok:
                grow = 14 * math.sin(min(lt, 0.5) / 0.5 * math.pi)
            fill = GREEN + (255,) if ok else ((40, 25, 80, 140) if dim else (40, 25, 80, 230))
            outline = YEL + (255,) if not dim else (110, 90, 150, 200)
            d.rounded_rectangle([130 - grow + dx, yy - grow, W - 130 + grow + dx, yy + 130 + grow],
                                radius=40, fill=fill, outline=outline, width=5)
            texto(ov, f"{'ABC'[j]}) {o}", 58, W / 2, yy + 32, WHITE if not dim else (160, 150, 190), 255, dx)
        yb = y0 + 3 * 170 + 40
        if k == "conta":
            frac = lt / 0.8
            sz = 170 * (1.25 - 0.35 * ease(frac))
            texto(ov, str(st["num"]), sz, W / 2 - 170, yb - 20 + (170 - sz) / 2, YEL)
            # anel de tempo
            a0 = -90; a1 = -90 + 360 * (1 - frac)
            d.arc([W / 2 - 290, yb - 10, W / 2 - 50, yb + 230], a0, a1, fill=YEL + (255,), width=12)
            mascote(ov, W / 2 + 230, yb + 110, 0.95, tg, "pensando")
            cta = {1: "Valendo!", 2: "Se inscreve no YouTube", 3: "Pensa rápido!"}.get(st["n"] % 3 + 1, "Valendo!")
            texto(ov, cta, 50, W / 2, yb + 270, WHITE, 230)
        elif k == "resp":
            for i, line in enumerate(wrap(q["fato"], 30)):
                ee = ease((lt - 0.4 - 0.1 * i) / 0.4)
                texto(ov, line, 50, W / 2, yb + i * 64 + 30 * (1 - ee), WHITE, 255 * ee)
            mascote(ov, W / 2, yb + 330, 0.85, tg, "feliz", lt)
            if not aberto:
                confete(ov, lt, W / 2, y0 + q["correta"] * 170 + 65)
        else:
            mascote(ov, W / 2, yb + 150, 0.9, tg, "normal")
    texto(ov, HANDLE, 42, W / 2, 1810, (190, 175, 230), 220)
    return Image.alpha_composite(im, ov).convert("RGB")

# ---------- montagem (áudio igual ao v1, vídeo direto pro ffmpeg) ----------
def build(roteiro, out):
    v1.TMP = TMP = os.environ.get("QUIZ_TMP") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "_tmp2")
    shutil.rmtree(TMP, ignore_errors=True); os.makedirs(TMP)
    tts = v1.tts
    tl = []
    if not roteiro.get("direto"):  # "direto": true = abre direto na 1ª pergunta (teste de gancho, 23/12)
        v = tts(roteiro["fala_gancho"], "g")
        tl.append(({"kind": "gancho", "texto": roteiro["gancho"]}, len(v) / SR + 0.3, [(0, v)]))
    P = roteiro["perguntas"]
    for n, q in enumerate(P, 1):
        st = {"q": q, "n": n, "tot": len(P)}
        vq = tts(q["pergunta"], f"q{n}")
        tl.append(({**st, "kind": "perg"}, max(len(vq) / SR + 0.3, 1.4), [(0, vq)]))
        cont = int(roteiro.get("contagem", 3))
        for num in range(cont, 0, -1):
            tl.append(({**st, "kind": "conta", "num": num}, 0.8 if cont <= 3 else 1.0, [(0, v1.tick())]))
        fala = q["fato"] if q.get("aberto") else f"Letra {'ABC'[q['correta']]}! {q['fato']}"
        vr = tts(fala, f"r{n}")
        tl.append(({**st, "kind": "resp"}, len(vr) / SR + 0.85, [(0, v1.ding()), (0.35, vr)]))
    vf = tts(roteiro["fala_final"], "f")
    tl.append(({"kind": "final"}, len(vf) / SR + 0.8, [(0, vf)]))

    total = sum(x[1] for x in tl)
    n = int(SR * total) + SR
    voice = np.zeros(n, np.float32); t0 = 0.0
    for st, dur, evs in tl:
        for off, a in evs:
            s = int((t0 + off) * SR); voice[s:s + len(a)] += a[: n - s]
        t0 += dur
    mus = v1.music(n / SR); mus = np.pad(mus, (0, max(0, n - len(mus))))[:n]
    mix = voice + mus; mix = np.clip(mix / max(1.0, np.abs(mix).max()), -1, 1)
    wav = os.path.join(TMP, "mix.wav")
    with wave.open(wav, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())

    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", out],
                         stdin=subprocess.PIPE)
    i, t0 = 0, 0.0
    for st, dur, _ in tl:
        nf = int(round((t0 + dur) * FPS)) - int(round(t0 * FPS))
        for kf in range(nf):
            p.stdin.write(frame(st, i / FPS, total, kf / FPS).tobytes()); i += 1
        t0 += dur
    p.stdin.close(); p.wait()
    shutil.rmtree(TMP, ignore_errors=True)
    return total

if __name__ == "__main__":
    r = json.load(open(sys.argv[1], encoding="utf-8"))
    print(f"duração: {build(r, sys.argv[2]):.1f}s")
