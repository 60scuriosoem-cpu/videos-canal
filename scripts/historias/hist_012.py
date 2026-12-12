"""Historinha hist_012 — "Como a Ponte Rio-Niterói atravessa o mar?" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_012.py hist_012.mp4   (ou PREFIXO --preview)
Tudo desenhado por código. Reaproveita historia.py (legenda, sub, build) e gerador_quiz_v2.py.
Fatos (checados em 12/12/2026):
- Olhar Digital (04/03/2024, "50 anos: como a Ponte Rio-Niterói foi erguida?"): inaugurada em 4 de março de 1974;
  "mais de 13 quilômetros sobre o mar"; "o maior vão em viga reta contínua do mundo, o Vão Central, com 300 metros
  de comprimento e 72 metros de altura"; vãos principais em estrutura de aço; "fincada nas rochas da Baía de
  Guanabara"; "um total de 1.152 vigas"; cerca de 150 mil carros por dia.
- Catraca Livre: a ponte de 13 km ligou o Rio a Niterói em 1974 e mudou a vida de quem só atravessava a
  Baía de Guanabara de barca.
"""
import math, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, GREEN, font, ease, back, texto, mascote, fundo, formas

RED = (240, 70, 70)
MAR, MAR2 = (40, 120, 190), (30, 95, 160)
CONC, CONC2 = (200, 200, 205), (150, 150, 160)
ACO = (90, 140, 210)
ROCHA = (110, 90, 70)
TERRA = (70, 140, 80)

CENAS = [
    ("gancho", "Antes de mil novecentos e setenta e quatro, pra ir do Rio a Niterói, muita gente atravessava a Baía de Guanabara de barca.", "Do Rio a Niterói de barca"),
    ("ponte", "A solução foi uma ponte com mais de treze quilômetros, quase toda sobre o mar.", "+13 km sobre o mar"),
    ("pilares", "Os pilares foram fincados nas rochas do fundo da baía. E, por cima deles, vieram mais de mil vigas.", "Pilares fincados na rocha"),
    ("navio", "Mas tinha um problema: navios grandes precisam passar por baixo da ponte.", "E os navios?"),
    ("vao", "Por isso, no meio, a ponte sobe. O vão central tem trezentos metros de comprimento e setenta e dois de altura.", "Vão central: 300 m"),
    ("aco", "Esse trecho do meio é de aço, pra vencer um vão tão grande sem nenhum pilar no caminho dos navios.", "O meio é de aço"),
    ("hoje", "Inaugurada em mil novecentos e setenta e quatro, hoje ela recebe cerca de cento e cinquenta mil carros por dia.", "150 mil carros por dia"),
    ("final", "Quer mais histórias assim? Tão todas no YouTube. Se inscreve no Curioso em 60s!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "ponte": 3, "pilares": 1, "navio": 2, "vao": 0, "aco": 3, "hoje": 1, "final": 2}


def mar(d, y, tg, a=255):
    d.rectangle([0, y, W, 1620], fill=MAR + (a,))
    for k in range(6):
        yy = y + 30 + k * 60
        pts = [(x, yy + 8 * math.sin(x / 60 + tg * 3 + k)) for x in range(0, W + 40, 40)]
        d.line(pts, fill=MAR2 + (a,), width=6)


def barca(d, x, y, s=1.0):
    d.polygon([(x - 120 * s, y), (x + 120 * s, y), (x + 90 * s, y + 50 * s), (x - 90 * s, y + 50 * s)], fill=(240, 240, 245, 255))
    d.rectangle([x - 70 * s, y - 60 * s, x + 70 * s, y], fill=(250, 200, 60, 255))
    for k in range(4):
        d.rectangle([x - 60 * s + k * 34 * s, y - 48 * s, x - 38 * s + k * 34 * s, y - 24 * s], fill=(60, 90, 140, 255))


def navio(d, x, y, s=1.0):
    d.polygon([(x - 200 * s, y), (x + 230 * s, y), (x + 190 * s, y + 80 * s), (x - 180 * s, y + 80 * s)], fill=(200, 60, 60, 255))
    d.rectangle([x - 150 * s, y - 70 * s, x + 120 * s, y], fill=(240, 240, 245, 255))
    d.rectangle([x + 40 * s, y - 180 * s, x + 110 * s, y - 70 * s], fill=(240, 240, 245, 255))
    d.rectangle([x + 60 * s, y - 250 * s, x + 90 * s, y - 180 * s], fill=(40, 40, 50, 255))
    for k in range(3):
        d.rectangle([x - 130 * s + k * 60 * s, y - 120 * s, x - 80 * s + k * 60 * s, y - 70 * s], fill=((60, 140, 220), (240, 180, 40), (60, 180, 100))[k] + (255,))


def carro(d, x, y, cor, s=1.0):
    d.rounded_rectangle([x - 40 * s, y - 26 * s, x + 40 * s, y], radius=int(8 * s), fill=cor + (255,))
    d.rounded_rectangle([x - 22 * s, y - 44 * s, x + 22 * s, y - 24 * s], radius=int(6 * s), fill=cor + (255,))
    for sx in (-24, 24):
        d.ellipse([x + sx * s - 10 * s, y - 8 * s, x + sx * s + 10 * s, y + 12 * s], fill=(30, 30, 35, 255))


def perfil_ponte(d, x0, x1, yb, alto, frac=1.0, cor_meio=CONC):
    """Ponte vista de lado: tabuleiro baixo nas pontas e subindo no meio (vão central)."""
    xm = (x0 + x1) / 2
    xe = x0 + (x1 - x0) * frac
    pts = []
    for k in range(81):
        x = x0 + (x1 - x0) * k / 80
        if x > xe:
            break
        u = abs(x - xm) / ((x1 - x0) / 2)
        y = yb - alto * (0.5 + 0.5 * math.cos(math.pi * u / 0.46)) if u < 0.46 else yb
        pts.append((x, y))
    if len(pts) > 1:
        d.line(pts, fill=CONC + (255,), width=26)
        for (x, y) in pts[::6]:
            if abs(x - xm) > 120:
                d.rectangle([x - 8, y, x + 8, 1620], fill=CONC2 + (255,))
    return pts


def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    d.rectangle([0, 0, int(W * tg / total), 14], fill=YEL + (255,))
    p = lt / dur
    cx = W / 2
    if cid == "gancho":
        mar(d, 1000, tg)
        d.polygon([(0, 1000), (0, 760), (120, 700), (200, 1000)], fill=TERRA + (255,))
        d.polygon([(W, 1000), (W, 800), (960, 740), (880, 1000)], fill=TERRA + (255,))
        texto(ov, "Rio", 50, 100, 640, WHITE)
        texto(ov, "Niterói", 50, 960, 680, WHITE)
        bx = 260 + 560 * (0.5 - 0.5 * math.cos(tg * 0.9))
        barca(d, bx, 1010 + 6 * math.sin(tg * 3), 1.1)
        mascote(ov, 540, 1400, 0.4, tg, "pensando", lt)
    elif cid == "ponte":
        mar(d, 1150, tg)
        d.polygon([(0, 1150), (0, 940), (90, 1150)], fill=TERRA + (255,))
        d.polygon([(W, 1150), (W, 960), (990, 1150)], fill=TERRA + (255,))
        e = ease((p - 0.1) / 0.7)
        perfil_ponte(d, 60, W - 60, 1100, 220, e)
        km = 13 * e
        d.rounded_rectangle([340, 560, 740, 690], radius=30, fill=YEL + (240,))
        texto(ov, f"{km:.0f} km", 84, 540, 574, (40, 30, 10))
        mascote(ov, 900, 1480, 0.32, tg, "feliz", lt)
    elif cid == "pilares":
        # corte: água, fundo de rocha, pilares descendo e vigas sendo colocadas
        d.rectangle([0, 760, W, 1300], fill=MAR + (200,))
        d.rectangle([0, 1300, W, 1620], fill=ROCHA + (255,))
        for k in range(5):
            d.ellipse([60 + k * 220, 1330 + (k % 2) * 60, 160 + k * 220, 1390 + (k % 2) * 60], fill=(90, 72, 55, 255))
        e = ease(p / 0.45)
        xs = [180, 450, 720, 990]
        for i, x in enumerate(xs):
            q = max(0, min(1, (e - i * 0.12) / 0.6))
            top = 700
            bot = top + (1360 - top) * q
            d.rectangle([x - 34, top, x + 34, bot], fill=CONC2 + (255,))
        v = ease((p - 0.45) / 0.45)
        for i in range(3):
            q = max(0, min(1, (v - i * 0.2) / 0.5))
            if q > 0:
                y = 500 + 200 * q
                d.rectangle([xs[i] - 10, y - 26, xs[i + 1] + 10, y], fill=CONC + (255,), outline=CONC2 + (255,), width=4)
        texto(ov, "rocha", 50, 860, 1500, (255, 225, 190), 255 * ease(p / 0.2))
        if p > 0.5:
            d.rounded_rectangle([300, 1060, 780, 1170], radius=30, fill=YEL + (240,))
            texto(ov, f"{int(1152 * ease((p - 0.5) / 0.4))} vigas", 64, 540, 1078, (40, 30, 10))
    elif cid == "navio":
        mar(d, 1200, tg)
        d.rectangle([0, 1080, W, 1110], fill=CONC + (255,))
        for x in (150, 400, 680, 930):
            d.rectangle([x - 14, 1110, x + 14, 1620], fill=CONC2 + (255,))
        nx = 1300 - 600 * ease(p / 0.6)
        navio(d, nx, 1160, 1.5)
        if p > 0.6:
            d.line([(600, 860), (800, 1060)], fill=RED + (255,), width=18)
            d.line([(800, 860), (600, 1060)], fill=RED + (255,), width=18)
        mascote(ov, 200, 700, 0.36, tg, "pensando", lt)
    elif cid == "vao":
        mar(d, 1250, tg)
        e = ease(p / 0.35)
        pts = perfil_ponte(d, 0, W, 1200, 380 * e + 1)
        xm = W / 2
        q = ease((p - 0.35) / 0.2)
        if q > 0:
            d.line([(xm - 270, 700), (xm + 270, 700)], fill=YEL + (int(255 * q),), width=8)
            for sx in (-1, 1):
                d.polygon([(xm + sx * 270, 700), (xm + sx * 240, 684), (xm + sx * 240, 716)], fill=YEL + (int(255 * q),))
            texto(ov, "300 m", 60, xm, 610, YEL, 255 * q)
        q2 = ease((p - 0.55) / 0.2)
        if q2 > 0:
            d.line([(xm + 330, 800), (xm + 330, 1250)], fill=GREEN + (int(255 * q2),), width=8)
            texto(ov, "72 m", 56, xm + 330, 1000, GREEN, 255 * q2, dx=110)
        nx = 1300 - 1500 * ease((p - 0.5) / 0.5)
        navio(d, nx, 1230, 0.9)
    elif cid == "aco":
        mar(d, 1300, tg)
        xm = W / 2
        d.rectangle([0, 1100, 260, 1130], fill=CONC + (255,))
        d.rectangle([W - 260, 1100, W, 1130], fill=CONC + (255,))
        for x in (120, 240, W - 240, W - 120):
            d.rectangle([x - 16, 1130, x + 16, 1620], fill=CONC2 + (255,))
        e = ease((p - 0.1) / 0.4)
        y = 1300 - 200 * e
        d.rectangle([260, y - 60, W - 260, y + 10], fill=ACO + (255,), outline=(50, 90, 160, 255), width=6)
        for k in range(10):
            x = 280 + k * 54
            d.line([(x, y - 60), (x + 27, y + 10)], fill=(60, 100, 170, 255), width=5)
        brilho = (tg * 300) % 800
        d.line([(260 + brilho, y - 55), (300 + brilho, y + 5)], fill=(255, 255, 255, 200), width=10) if 260 + brilho < W - 300 else None
        texto(ov, "AÇO", 74, xm, y - 160, (170, 210, 255), 255 * ease((p - 0.4) / 0.2))
        texto(ov, "sem pilar no meio", 50, xm, 1420, WHITE, 255 * ease((p - 0.55) / 0.2))
        mascote(ov, 900, 620, 0.3, tg, "feliz", lt)
    elif cid == "hoje":
        mar(d, 1200, tg)
        d.rectangle([0, 1060, W, 1100], fill=CONC + (255,))
        for x in (150, 400, 680, 930):
            d.rectangle([x - 14, 1100, x + 14, 1620], fill=CONC2 + (255,))
        cores = [(240, 70, 70), (255, 204, 0), (60, 160, 240), (240, 240, 240), (60, 200, 120)]
        for k in range(9):
            x = (k * 150 + tg * 260) % (W + 160) - 80
            carro(d, x, 1058, cores[k % 5], 1.1)
        n = int(150000 * ease((p - 0.15) / 0.6))
        d.rounded_rectangle([190, 640, 890, 790], radius=36, fill=YEL + (240,))
        texto(ov, f"{n:,}".replace(",", "."), 90, 540, 660, (40, 30, 10))
        texto(ov, "carros por dia", 54, 540, 830, WHITE, 255 * ease((p - 0.3) / 0.2))
        texto(ov, "desde 1974", 46, 540, 1300, (200, 230, 255), 255 * ease((p - 0.5) / 0.2))
    elif cid == "final":
        mar(d, 1350, tg)
        perfil_ponte(d, 0, W, 1320, 200)
        e2 = back((lt - 0.3) / 0.5)
        if e2 > 0:
            bx = W / 2; bwid = 560 * max(0.01, e2)
            d.rounded_rectangle([bx - bwid / 2, 560, bx + bwid / 2, 700], radius=36, fill=(230, 30, 40, 255))
            if e2 > 0.6:
                d.polygon([(bx - 220, 600), (bx - 220, 660), (bx - 170, 630)], fill=WHITE + (255,))
                texto(ov, "Se inscreve!", 60, bx + 30, 592, WHITE)
            texto(ov, "Curioso em 60s", 64, bx, 740, WHITE)
        mascote(ov, 540, 960, 0.6, tg, "feliz", lt)
    H0.legenda(ov, leg, lt)
    H0.sub(ov, fala, lt, dur)
    texto(ov, "@curiosoem60s.br", 40, W / 2, 1830, (190, 175, 230), 220)
    im.alpha_composite(ov)
    return im.convert("RGB")


if __name__ == "__main__":
    H0.CENAS = CENAS
    H0.frame = frame
    if len(sys.argv) > 2 and sys.argv[2] == "--preview":
        out = sys.argv[1]
        for i, (cid, fala, leg) in enumerate(CENAS):
            for frac in (0.3, 0.85):
                frame(cid, fala, leg, 4.0 * frac, 4.0, 10 + i * 4 + frac, 40).save(f"{out}_{i}_{cid}_{int(frac*100)}.png")
    else:
        print(f"duração: {H0.build(sys.argv[1]):.1f}s")
