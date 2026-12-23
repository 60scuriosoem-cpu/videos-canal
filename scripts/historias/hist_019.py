"""Historinha hist_019 — "Por que a gente vê o raio antes de ouvir o trovão?" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_019.py hist_019.mp4   (ou PREFIXO --preview)
Fatos (checados em 23/12/2026):
- Catraca Livre (06/12/2026): luz ~300 mil km/s; som ~343 m/s; "divida o número de segundos por 3 para obter
  a distância em km"; o raio aquece o ar a ~28 mil °C, a expansão violenta cria a onda de choque (trovão).
- Olhar Digital (04/06/2025): som ~343 m/s; 3 s ≈ 1 km; ar a mais de 30 mil °C. (Fala usa "quase 30 mil".)
- CNN Brasil / INPE (ELAT): Brasil é o país com maior incidência de raios do mundo.
- 300.000 km/s ÷ 343 m/s ≈ 875 mil → "quase um milhão de vezes".
"""
import math, os, random, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, GREEN, ease, back, texto, mascote, fundo, formas

RED = (240, 70, 70)
NUV = (150, 158, 185)
CEU = (40, 44, 70)
AZUL = (120, 200, 255)

CENAS = [
    ("gancho", "Por que a gente vê o raio antes de ouvir o trovão? Os dois nascem juntos, no mesmo instante!", "Por que o trovão ATRASA?"),
    ("calor", "O raio esquenta o ar em volta a quase 30 mil graus. O ar se expande de repente, e vem o estrondo.", "O ar explode de calor"),
    ("luz", "Aí começa uma corrida. A luz do clarão voa a uns 300 mil quilômetros por segundo.", "A luz é um foguete"),
    ("som", "Já o som do trovão anda só uns 343 metros por segundo. Quase um milhão de vezes mais devagar!", "O som vai a pé"),
    ("conta", "Por isso dá pra fazer uma conta: viu o clarão, conte os segundos até o trovão e divida por três.", "Conte os segundos"),
    ("dist", "Contou nove segundos? Nove dividido por três: a tempestade está a uns três quilômetros.", "9 ÷ 3 = 3 km"),
    ("brasil", "E o Brasil é o país com mais raios do mundo, segundo o INPE. Ouviu trovão, fique em lugar fechado!", "Brasil: campeão de raios"),
    ("final", "Agora você já sabe medir a tempestade. Se inscreve no Curioso em 60s, no YouTube!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "calor": 2, "luz": 1, "som": 3, "conta": 0, "dist": 1, "brasil": 3, "final": 0}

rnd = random.Random(19)
RAIO = [(0, 0)]
for k in range(9):
    RAIO.append((RAIO[-1][0] + rnd.uniform(-55, 55), RAIO[-1][1] + rnd.uniform(55, 80)))


def nuvem(d, cx, cy, s=1.0, cor=NUV):
    for ox, oy, r in ((-150, 30, 90), (-60, -20, 120), (60, -10, 110), (160, 35, 85), (0, 50, 100)):
        d.ellipse([cx + (ox - r) * s, cy + (oy - r) * s, cx + (ox + r) * s, cy + (oy + r) * s], fill=cor + (255,))


def raio(d, x, y, s=1.0, alpha=255, w=18):
    pts = [(x + px * s, y + py * s) for px, py in RAIO]
    d.line(pts, fill=(255, 250, 200, alpha), width=int(w * s) + 10, joint="curve")
    d.line(pts, fill=YEL + (alpha,), width=int(w * s), joint="curve")


def flash(ov, tg, per=1.6, fase=0.0):
    f = ((tg + fase) % per) / per
    return 1.0 if f < 0.12 else (0.5 if 0.16 < f < 0.22 else 0.0)


def ondas(d, x, y, r0, n, cor, alpha=220, w=10, a0=200, a1=340):
    for k in range(n):
        r = r0 + k * 70
        if r > 0:
            d.arc([x - r, y - r, x + r, y + r], a0, a1, fill=cor + (alpha,), width=w)


def casa(d, x, y, s=1.0):
    d.rectangle([x - 90 * s, y - 120 * s, x + 90 * s, y], fill=(235, 220, 190, 255), outline=(120, 90, 60, 255), width=5)
    d.polygon([(x - 115 * s, y - 115 * s), (x + 115 * s, y - 115 * s), (x, y - 220 * s)], fill=(200, 70, 60, 255))
    d.rectangle([x - 25 * s, y - 70 * s, x + 25 * s, y], fill=(120, 80, 50, 255))
    d.rectangle([x + 40 * s, y - 95 * s, x + 75 * s, y - 60 * s], fill=(255, 230, 120, 255))


def chao(d, y):
    d.rectangle([0, y, W, H], fill=(40, 90, 60, 255))
    for k in range(3):
        d.line([(0, y + 30 + k * 60), (W, y + 30 + k * 60)], fill=(32, 76, 50, 255), width=5)


def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    p = lt / dur
    cx = W / 2
    if cid == "gancho":
        fl = flash(ov, tg)
        if fl:
            d.rectangle([0, 0, W, H], fill=(255, 255, 230, int(70 * fl)))
        nuvem(d, cx, 620, 1.3)
        if fl:
            raio(d, cx - 20, 690, 1.0)
        chao(d, 1330)
        casa(d, 250, 1330, 1.0)
        texto(ov, "?", 200 * back(min(1, lt / 0.5)) + 1, 900, 900, YEL)
        mascote(ov, 700, 1220, 0.6, tg, "pensando", lt)
    elif cid == "calor":
        nuvem(d, cx, 560, 1.1)
        raio(d, cx - 40, 620, 1.0)
        # onda de choque se expandindo
        for k in range(4):
            r = ((tg * 260 + k * 120) % 480)
            a = int(230 * (1 - r / 480))
            d.ellipse([cx - r, 980 - r, cx + r, 980 + r], outline=(255, 160, 80, a), width=12)
        n = int(30000 * ease(min(1, p / 0.55)))
        texto(ov, f"{n:,} °C".replace(",", "."), 96, cx, 1180, (255, 140, 70))
        # termômetro
        tx, ty = 900, 900
        d.rounded_rectangle([tx - 26, ty - 260, tx + 26, ty + 40], radius=26, fill=(240, 240, 250, 255))
        hh = 280 * ease(min(1, p / 0.55))
        d.rounded_rectangle([tx - 14, ty + 30 - hh, tx + 14, ty + 30], radius=14, fill=RED + (255,))
        d.ellipse([tx - 46, ty + 10, tx + 46, ty + 100], fill=RED + (255,))
        e = ease(max(0, (p - 0.55) / 0.25))
        if e > 0:
            texto(ov, "BUM!", 130 * back(e) + 1, cx + 6 * math.sin(tg * 40), 1310, YEL)
        mascote(ov, 170, 1520, 0.5, tg, "feliz" if e > 0 else "pensando", lt)
    elif cid in ("luz", "som"):
        # duas pistas: luz em cima, som embaixo
        for yy, lab, cor in ((700, "LUZ", YEL), (1050, "SOM", AZUL)):
            d.rounded_rectangle([60, yy - 80, W - 60, yy + 80], radius=30, fill=(20, 18, 40, 200), outline=cor + (255,), width=5)
            texto(ov, lab, 46, 150, yy - 140, cor)
            d.line([(W - 120, yy - 70), (W - 120, yy + 70)], fill=WHITE + (255,), width=8)
        # luz chega quase na hora
        xl = 140 + (W - 290) * min(1, (p if cid == "luz" else 1) / 0.12)
        if cid == "luz":
            for k in range(6):
                d.line([(xl - 60 - k * 55, 700), (xl - 100 - k * 55, 700)], fill=YEL + (200 - k * 30,), width=10)
        raio(d, xl - 30, 640, 0.18, w=22)
        if xl >= W - 170:
            texto(ov, "chegou!", 48, W - 260, 540, GREEN)
        # som: ondinhas devagar
        xs = 160 + (W - 300) * (0.04 + 0.5 * p if cid == "som" else 0.02 * p)
        ondas(d, xs - 80, 1050, 20 + 15 * math.sin(tg * 6), 3, AZUL, a0=-60, a1=60)
        if cid == "luz":
            n = int(300000 * ease(min(1, p / 0.5)))
            texto(ov, f"{n:,} km/s".replace(",", "."), 84, cx, 1260, YEL)
            mascote(ov, cx, 1460, 0.55, tg, "feliz", lt)
        else:
            texto(ov, "343 m/s", 96, cx, 1210, AZUL)
            e = ease(max(0, (p - 0.4) / 0.3))
            if e > 0:
                texto(ov, "~1 milhão de", 64, cx, 1340, WHITE, 255 * e)
                texto(ov, "vezes mais lento", 64, cx, 1420, WHITE, 255 * e)
            mascote(ov, 900, 1260, 0.45, tg, "pensando", lt)
    elif cid == "conta":
        nuvem(d, 330, 560, 0.85)
        if flash(ov, lt, 9.0) or lt < 0.25:
            raio(d, 300, 610, 0.7)
        seg = min(9, int(lt / max(dur - 0.6, 0.1) * 9) + 1)
        pul = back(min(1, (lt * 9 / max(dur - 0.6, 0.1)) % 1 / 0.35))
        d.ellipse([cx + 60, 760, cx + 420, 1120], fill=(20, 18, 40, 220), outline=YEL + (255,), width=10)
        a1 = -90 + 360 * seg / 9
        d.arc([cx + 60, 760, cx + 420, 1120], -90, a1, fill=GREEN + (255,), width=18)
        texto(ov, str(seg), 150 * (0.85 + 0.15 * pul), cx + 240, 840, WHITE)
        texto(ov, "segundos", 46, cx + 240, 1140, WHITE)
        texto(ov, "÷ 3", 120, 300, 1000, YEL)
        mascote(ov, 300, 1420, 0.6, tg, "pensando", lt)
    elif cid == "dist":
        chao(d, 1300)
        nuvem(d, 860, 640, 0.8)
        if flash(ov, tg, 2.2):
            raio(d, 840, 700, 0.75)
        casa(d, 170, 1300, 0.9)
        e = ease(min(1, p / 0.6))
        x0, x1 = 260, 260 + (840 - 260) * e
        d.line([(x0, 1240), (x1, 1240)], fill=YEL + (255,), width=12)
        d.polygon([(x1, 1220), (x1, 1260), (x1 + 30, 1240)], fill=YEL + (255,))
        for k in range(4):
            xk = x0 + (840 - 260) * k / 3
            if xk <= x1 + 1:
                d.line([(xk, 1215), (xk, 1265)], fill=YEL + (255,), width=8)
                texto(ov, f"{k} km", 40, xk, 1150, WHITE)
        e2 = back(max(0, min(1, (p - 0.55) / 0.3)))
        if e2 > 0:
            texto(ov, "3 km", 140 * e2 + 1, cx, 880, YEL)
        mascote(ov, 520, 1500, 0.55, tg, "feliz" if e2 > 0 else "normal", lt)
    elif cid == "brasil":
        # contador de raios caindo pelo mapa estilizado (sem mapa real): vários raios piscando
        d.rounded_rectangle([110, 560, W - 110, 1300], radius=60, fill=(30, 110, 70, 230), outline=GREEN + (255,), width=6)
        texto(ov, "BRASIL", 70, cx, 600, YEL)
        for k in range(8):
            fx = 200 + (k * 173) % 680
            fy = 760 + (k * 97) % 300
            if flash(ov, tg, 1.1 + 0.13 * k, k * 0.37):
                raio(d, fx, fy, 0.35, w=24)
            else:
                d.ellipse([fx - 8, fy - 8, fx + 8, fy + 8], fill=YEL + (120,))
        e = back(max(0, min(1, (p - 0.1) / 0.3)))
        texto(ov, "nº 1", 150 * e + 1, cx, 1050, WHITE)
        e2 = ease(max(0, (p - 0.55) / 0.25))
        if e2 > 0:
            casa(d, 860, 1560, 0.8)
            texto(ov, "fique em", 50, 520, 1430, WHITE, 255 * e2)
            texto(ov, "lugar fechado", 50, 520, 1490, WHITE, 255 * e2)
        mascote(ov, 170, 1500, 0.45, tg, "feliz", lt)
    elif cid == "final":
        nuvem(d, 260, 1150, 0.6)
        if flash(ov, tg, 1.8):
            raio(d, 245, 1190, 0.45)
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
