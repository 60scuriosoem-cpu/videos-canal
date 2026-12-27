"""Historinha hist_023 — "Por que a bolha de sabão é redonda?" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_023.py hist_023.mp4   (ou PREFIXO --preview)
Fatos (checados em 27/12/2026, Olhar Digital 23/11/2025 "Por que as bolhas de sabão são redondas?" e
Canal Rural 10/08/2026 sobre o filme negro da bolha):
- água pura não forma bolha estável porque a tensão superficial é alta demais; o sabão (tensoativo) a reduz;
- a película = duas camadas de sabão com uma lâmina fina de água no meio;
- a tensão superficial minimiza a área; a esfera é a forma de menor área para um dado volume;
- as cores vêm da interferência da luz refletida nas duas superfícies da película (película fina);
- a gravidade escorre a água e a evaporação afina a película; ela pode ficar preta com dezenas de nanômetros
  ou menos, muito menos que um fio de cabelo; o rompimento começa quando surge um furo.
"""
import math, os, random, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, GREEN, ease, back, texto, mascote, fundo, formas

AZUL = (90, 180, 255)
RED = (240, 70, 70)
ARCO = [(255, 90, 160), (255, 170, 60), (250, 240, 90), (110, 230, 140), (90, 190, 255), (170, 120, 255)]

CENAS = [
    ("gancho", "Já reparou que a bolha de sabão sai sempre redondinha? Até com aro quadrado! Por quê?", "Sempre redonda?"),
    ("agua", "Primeiro: com água pura, não sai bolha. A tensão da superfície da água é alta demais. O sabão diminui essa tensão.", "Só água não dá"),
    ("pelicula", "A parede da bolha é um sanduíche: duas camadas de sabão, com uma lâmina fininha de água no meio.", "Um sanduíche fino"),
    ("redonda", "Essa película puxa pra dentro, como um elástico, e tenta ter a menor área possível. E, pro mesmo ar lá dentro, a forma de menor área é a esfera!", "Menor área = esfera"),
    ("cores", "E as cores? A luz reflete na face de fora e na de dentro da película. As duas ondas se misturam e formam o arco-íris.", "Cores da luz"),
    ("preta", "Com o tempo, a água escorre pra baixo e evapora. A película afina tanto que o topo pode ficar preto, muito mais fino que um fio de cabelo.", "Fina demais!"),
    ("estoura", "Até que aparece um furinho e... ploft! A bolha estoura.", "Ploft!"),
    ("final", "Agora você sabe por que ela é redonda. Mais histórias no YouTube: se inscreve no Curioso em 60s!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "agua": 1, "pelicula": 2, "redonda": 3, "cores": 1, "preta": 2, "estoura": 3, "final": 0}


def bolha(d, cx, cy, r, t, a=200, contorno=True, cheia=True):
    """Bolha com faixas de cor girando (interferência)."""
    if r < 2:
        return
    if cheia:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(200, 230, 255, 40))
    n = len(ARCO)
    for k in range(n):
        a0 = (t * 60 + k * 360 / n) % 360
        d.arc([cx - r, cy - r, cx + r, cy + r], a0, a0 + 360 / n, fill=ARCO[k] + (a,), width=max(3, int(r * 0.07)))
    d.ellipse([cx - r * 0.55, cy - r * 0.65, cx - r * 0.25, cy - r * 0.35], fill=(255, 255, 255, 200))


def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    p = lt / dur
    cx = W / 2
    if cid == "gancho":
        # aro quadrado à esquerda, bolha redonda subindo
        d.rectangle([140, 1050, 400, 1310], outline=YEL + (255,), width=14)
        d.line([(270, 1310), (270, 1500)], fill=YEL + (255,), width=14)
        e = ease(min(1, lt / 2.5))
        bx, by = 270 + 380 * e, 1180 - 420 * e + 20 * math.sin(tg * 2)
        bolha(d, bx, by, 60 + 140 * e, tg)
        texto(ov, "?", 150 * back(min(1, max(0, (lt - 1.2) / 0.5))) + 1, 820, 560, YEL)
        mascote(ov, 880, 1560, 0.42, tg, "pensando", lt)
    elif cid == "agua":
        # esquerda: água pura -> bolha se forma e estoura na hora; direita: com sabão fica
        texto(ov, "água pura", 54, 270, 640, WHITE)
        texto(ov, "água + sabão", 54, 810, 640, WHITE)
        ciclo = (lt % 1.6) / 1.6
        if ciclo < 0.6:
            bolha(d, 270, 1000, 30 + 120 * ciclo, tg, 140)
        else:
            for k in range(8):
                a = k * math.pi / 4
                rr = 60 + 200 * (ciclo - 0.6)
                d.ellipse([270 + rr * math.cos(a) - 10, 1000 + rr * math.sin(a) - 10, 270 + rr * math.cos(a) + 10, 1000 + rr * math.sin(a) + 10], fill=AZUL + (220,))
        d.line([(200, 1220), (340, 1340)], fill=RED + (255,), width=16)
        d.line([(340, 1220), (200, 1340)], fill=RED + (255,), width=16)
        e = ease(min(1, max(0, (p - 0.45) / 0.35)))
        if e > 0:
            bolha(d, 810, 1000 + 10 * math.sin(tg * 2), 30 + 120 * e, tg)
            if e > 0.9:
                d.line([(750, 1290), (790, 1330), (880, 1230)], fill=GREEN + (255,), width=18)
        mascote(ov, 540, 1560, 0.38, tg, "feliz" if e > 0.9 else "normal", lt)
    elif cid == "pelicula":
        # zoom na parede: sabão | água | sabão, com moléculas cabeça+cauda
        e = ease(min(1, lt / 1.0))
        x0, x1 = 120, 960
        yA, yB = 820, 1260
        d.rectangle([x0, yA + 80, x0 + (x1 - x0) * e, yB - 80], fill=AZUL + (170,))
        for k in range(10):
            x = x0 + 40 + k * 84
            if x > x0 + (x1 - x0) * e:
                break
            w = 6 * math.sin(tg * 4 + k)
            # camada de cima: cabeça embaixo (na água), cauda pra fora
            d.line([(x, yA + 70), (x + w, yA - 10)], fill=(255, 210, 120, 255), width=8)
            d.ellipse([x - 22, yA + 58, x + 22, yA + 102], fill=(255, 120, 80, 255))
            d.line([(x, yB - 70), (x - w, yB + 10)], fill=(255, 210, 120, 255), width=8)
            d.ellipse([x - 22, yB - 102, x + 22, yB - 58], fill=(255, 120, 80, 255))
        if p > 0.35:
            texto(ov, "sabão", 50, cx, yA - 90, (255, 210, 120))
            texto(ov, "água", 60, cx, (yA + yB) / 2 - 36, WHITE)
            texto(ov, "sabão", 50, cx, yB + 30, (255, 210, 120))
        bolha(d, 900, 600, 80, tg)
        d.line([(860, 660), (700, 800)], fill=WHITE + (180,), width=6)
        mascote(ov, 150, 1600, 0.36, tg, "pensando", lt)
    elif cid == "redonda":
        # quadrado vira círculo com setas pra dentro
        f = ease(min(1, max(0, (p - 0.15) / 0.5)))
        r = 260
        pts = []
        for k in range(72):
            a = k * 2 * math.pi / 72
            c, s = math.cos(a), math.sin(a)
            sq = 1 / max(abs(c), abs(s))  # raio do quadrado
            rr = r * ((1 - f) * sq * 0.85 + f)
            pts.append((cx + rr * c, 1000 + rr * s))
        d.polygon(pts, fill=(200, 230, 255, 60), outline=None)
        d.line(pts + [pts[0]], fill=ARCO[int(tg * 3) % 6] + (255,), width=12)
        for k in range(8):
            a = k * math.pi / 4 + tg * 0.3
            ox, oy = cx + 400 * math.cos(a), 1000 + 400 * math.sin(a)
            ix, iy = cx + 310 * math.cos(a), 1000 + 310 * math.sin(a)
            d.line([(ox, oy), (ix, iy)], fill=YEL + (230,), width=10)
            d.polygon([(ix, iy), (ix + 30 * math.cos(a + 2.6), iy + 30 * math.sin(a + 2.6)), (ix + 30 * math.cos(a - 2.6), iy + 30 * math.sin(a - 2.6))], fill=YEL + (230,))
        if p > 0.7:
            texto(ov, "esfera!", 90 * back(min(1, (p - 0.7) / 0.2)) + 1, cx, 1450, YEL)
        texto(ov, "puxa pra dentro", 54, cx, 560, WHITE)
        mascote(ov, 920, 1620, 0.34, tg, "feliz" if p > 0.7 else "normal", lt)
    elif cid == "cores":
        bolha(d, cx, 1000, 330, tg, 230)
        # raio de luz entrando e duas reflexões
        e = ease(min(1, lt / 1.2))
        sx, sy = 140, 560
        hx, hy = cx - 200, 1000 - 262
        d.line([(sx, sy), (sx + (hx - sx) * e, sy + (hy - sy) * e)], fill=(255, 250, 200, 255), width=10)
        if e > 0.95:
            g = ease(min(1, max(0, (p - 0.3) / 0.3)))
            d.line([(hx, hy), (hx + 300 * g, hy - 200 * g)], fill=ARCO[0] + (255,), width=8)
            d.line([(hx + 20, hy + 20), (hx + 20 + 300 * g, hy + 20 - 180 * g)], fill=ARCO[4] + (255,), width=8)
            if g > 0.9:
                texto(ov, "2 reflexos", 54, 760, 600, WHITE)
        texto(ov, "interferência", 60, cx, 1400, YEL)
        mascote(ov, 900, 1620, 0.34, tg, "normal", lt)
    elif cid == "preta":
        # bolha com água escorrendo e topo escurecendo
        r = 300
        bolha(d, cx, 1000, r, tg, 200)
        dk = ease(min(1, max(0, (p - 0.35) / 0.45)))
        if dk > 0.05:
            d.chord([cx - r, 1000 - r, cx + r, 1000 + r], 200, 340, fill=(10, 10, 20, int(60 + 180 * dk)))
            bolha(d, cx, 1000, r, tg, 200, cheia=False)
        for k in range(5):
            yy = 760 + ((lt * 260 + k * 110) % 520)
            xx = cx - 200 + k * 100
            d.ellipse([xx - 12, yy - 18, xx + 12, yy + 18], fill=AZUL + (230,))
        # fio de cabelo x película
        if p > 0.55:
            texto(ov, "fio de cabelo", 44, 300, 1380, WHITE)
            d.rectangle([150, 1450, 450, 1490], fill=(120, 80, 50, 255))
            texto(ov, "película", 44, 780, 1380, WHITE)
            d.line([(630, 1470), (930, 1470)], fill=(255, 255, 255, 255), width=2)
        texto(ov, "gravidade + evaporação", 50, cx, 560, WHITE)
        mascote(ov, 920, 1640, 0.32, tg, "pensando", lt)
    elif cid == "estoura":
        f = min(1, max(0, (p - 0.25) / 0.2))
        if f < 1:
            bolha(d, cx, 1000, 300, tg, 220)
            hx = cx + 200
            d.ellipse([hx - 30 * f - 4, 760 - 30 * f - 4, hx + 30 * f + 4, 760 + 30 * f + 4], fill=(20, 20, 30, 255))
        else:
            q = min(1, (p - 0.45) / 0.4)
            for k in range(24):
                a = k * 2 * math.pi / 24
                rr = 300 + 300 * q
                d.ellipse([cx + rr * math.cos(a) - 12, 1000 + rr * math.sin(a) + 300 * q * q - 12, cx + rr * math.cos(a) + 12, 1000 + rr * math.sin(a) + 300 * q * q + 12], fill=AZUL + (int(255 * (1 - q * 0.6)),))
            texto(ov, "PLOFT!", 150 * back(min(1, q / 0.4)) + 1, cx, 930, YEL)
        mascote(ov, 900, 1600, 0.38, tg, "feliz" if f >= 1 else "normal", lt)
    elif cid == "final":
        for k in range(5):
            bolha(d, 150 + k * 200, 1500 - ((lt * 120 + k * 170) % 600), 40 + 10 * k, tg + k)
        e2 = back(min(1, max(0, (lt - 0.3) / 0.5)))
        if e2 > 0:
            bw = 640 * max(0.01, e2)
            d.rounded_rectangle([cx - bw / 2, 520, cx + bw / 2, 670], radius=40, fill=(230, 30, 40, 255))
            if e2 > 0.6:
                d.polygon([(cx - 220, 560), (cx - 220, 630), (cx - 160, 595)], fill=WHITE + (255,))
                texto(ov, "Se inscreve!", 64, cx + 50, 550, WHITE)
            texto(ov, "Curioso em 60s", 64, cx, 695, WHITE)
        mascote(ov, 760, 1150, 0.7, tg, "feliz", lt)
    d.rectangle([0, 0, int(W * tg / total), 14], fill=YEL + (255,))
    H0.legenda(ov, leg, lt)
    H0.sub(ov, fala, lt, dur)
    texto(ov, "@curiosoem60s.br", 40, W / 2, 1830, (225, 215, 245), 230)
    im.alpha_composite(ov)
    return im.convert("RGB")


if __name__ == "__main__":
    H0.CENAS = CENAS
    H0.frame = frame
    if len(sys.argv) > 2 and sys.argv[2] == "--preview":
        out = sys.argv[1]
        for i, (cid, fala, leg) in enumerate(CENAS):
            for frac in (0.3, 0.85):
                frame(cid, fala, leg, 5.0 * frac, 5.0, 10 + i * 5 + frac, 50).save(f"{out}_{i}_{cid}_{int(frac*100)}.png")
    else:
        print(f"duração: {H0.build(sys.argv[1]):.1f}s")
