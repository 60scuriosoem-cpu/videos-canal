"""Historinha hist_015 — "A bola gigante que segura o Taipei 101" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_015.py hist_015.mp4   (ou PREFIXO --preview)
Tudo desenhado por código. Reaproveita historia.py (legenda, sub, build) e gerador_quiz_v2.py.
Fatos (checados em 18/12/2026):
- Guinness World Records (Largest tuned mass damper): Taipei 101 tem 508 m; foi o mais alto do mundo de 2004 a 2010;
  esfera de 660 t (728 tons US) entre os andares 87 e 92; curso máximo 1,5 m; maior deslocamento já registrado
  1 m, em agosto de 2015, no tufão Soudelor.
- UAI (11/12/2026): 660 t, ~5,5 m de diâmetro, 92 cabos, amortecedores hidráulicos, andares 87–92.
"""
import math, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, GREEN, ease, back, texto, mascote, fundo, formas

RED = (240, 70, 70)
VIDRO, VIDRO2 = (120, 200, 190), (70, 150, 150)
ACO, ACO2 = (215, 175, 60), (170, 130, 40)
CEU = (150, 200, 240)

CENAS = [
    ("gancho", "Tem um arranha-céu em Taiwan que guarda uma bola de aço gigante lá no alto. Sabe pra quê?", "Uma bola no prédio?!"),
    ("alto", "É o Taipei 101, com 508 metros de altura. De 2004 a 2010, foi o prédio mais alto do mundo.", "508 metros!"),
    ("vento", "Só que lá em cima o vento dos tufões é forte, e empurra o prédio de um lado pro outro.", "O vento empurra"),
    ("bola", "A solução foi pendurar uma esfera de aço de 660 toneladas, entre os andares 87 e 92.", "660 toneladas de aço"),
    ("cabos", "Ela fica presa por 92 cabos grossos, como um pêndulo, com amortecedores hidráulicos embaixo.", "Um pêndulo gigante"),
    ("truque", "Quando o vento empurra o prédio pra um lado, a bola balança pro outro e ajuda a frear o balanço.", "Balança ao contrário"),
    ("tufao", "No tufão Soudelor, em 2015, ela se mexeu um metro inteiro. O maior movimento já registrado!", "Recorde: 1 metro"),
    ("final", "Quer mais histórias assim? Tão todas no YouTube. Se inscreve no Curioso em 60s!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "alto": 1, "vento": 2, "bola": 3, "cabos": 1, "truque": 0, "tufao": 2, "final": 3}


def predio(d, cx, by, h, sway=0.0, clip=1.0, bola=False, bx=0.0):
    """Torre estilo Taipei 101: base + 8 módulos que abrem pra cima + topo + antena.
    sway = deslocamento horizontal no topo (px); clip = fração da altura desenhada (cresce de baixo)."""
    sx = lambda y: cx + sway * ((by - y) / h) ** 1.6
    top_vis = by - h * clip
    w = h * 0.16
    segs = []
    base_h = h * 0.16
    segs.append((by, by - base_h, w * 1.0, w * 0.78, VIDRO2))
    y = by - base_h
    mh = h * 0.075
    for k in range(8):
        segs.append((y, y - mh, w * 0.62, w * 0.86, VIDRO if k % 2 == 0 else (110, 190, 180)))
        y -= mh
    segs.append((y, y - h * 0.06, w * 0.5, w * 0.34, VIDRO2))
    y -= h * 0.06
    for (y0, y1, w0, w1, cor) in segs:
        if y0 <= top_vis:
            continue
        yy1 = max(y1, top_vis)
        f = (y0 - yy1) / (y0 - y1)
        ww1 = w0 + (w1 - w0) * f
        x0, x1 = sx(y0), sx(yy1)
        d.polygon([(x0 - w0 / 2, y0), (x0 + w0 / 2, y0), (x1 + ww1 / 2, yy1), (x1 - ww1 / 2, yy1)], fill=cor + (255,), outline=(40, 90, 95, 255))
        for j in (-1, 0, 1):  # linhas de janela
            d.line([(x0 + j * w0 / 5, y0 - 4), (x1 + j * ww1 / 5, yy1 + 4)], fill=(200, 240, 235, 160), width=2)
    if y > top_vis:
        pass
    else:
        d.line([(sx(y), y), (sx(y - h * 0.1), y - h * 0.1)], fill=(220, 220, 230, 255), width=max(3, int(h * 0.008)))
    if bola and clip >= 1:
        yb = by - base_h - mh * 7.2
        r = w * 0.2
        x = sx(yb) + bx
        d.ellipse([x - r, yb - r, x + r, yb + r], fill=ACO + (255,), outline=ACO2 + (255,), width=3)
    return sx


def esfera(d, x, y, r):
    d.ellipse([x - r, y - r, x + r, y + r], fill=ACO + (255,), outline=ACO2 + (255,), width=max(3, int(r * 0.05)))
    for k in range(1, 6):  # camadas de chapa
        yy = y - r + k * 2 * r / 6
        hw = math.sqrt(max(0, r * r - (yy - y) ** 2))
        d.line([(x - hw + 4, yy), (x + hw - 4, yy)], fill=ACO2 + (200,), width=3)
    d.ellipse([x - r * 0.55, y - r * 0.6, x - r * 0.15, y - r * 0.3], fill=(255, 235, 160, 200))


def nuvem(d, x, y, s, cor=(240, 240, 250)):
    for (a, b, r) in ((0, 0, 60), (55, -25, 70), (120, 0, 60), (60, 20, 55)):
        d.ellipse([x + (a - r) * s, y + (b - r * 0.8) * s, x + (a + r) * s, y + (b + r * 0.8) * s], fill=cor + (255,))


def vento(d, tg, x0, x1, ys, cor=(230, 240, 255)):
    for k, y in enumerate(ys):
        q = (tg * 0.9 + k * 0.23) % 1
        xa = x0 + (x1 - x0) * q
        pts = [(xa + j * 22, y + 10 * math.sin(j * 0.8 + tg * 5)) for j in range(9)]
        d.line(pts, fill=cor + (int(230 * (1 - q * 0.6)),), width=8)


def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    d.rectangle([0, 0, int(W * tg / total), 14], fill=YEL + (255,))
    p = lt / dur
    cx = W / 2
    if cid == "gancho":
        d.rectangle([0, 1560, W, 1640], fill=(70, 72, 84, 255))
        z = 1 + 0.08 * ease(p)
        predio(d, 400, 1570, 1050 * z, 0, 1.0)
        # lupa/destaque na bola
        yb = 1570 - 1050 * z * (0.16 + 0.075 * 7.2)
        r = 36 + 10 * math.sin(tg * 6)
        d.ellipse([400 - r, yb - r, 400 + r, yb + r], fill=ACO + (255,), outline=YEL + (255,), width=6)
        if p > 0.3:
            q = ease((p - 0.3) / 0.2)
            d.line([(440, yb), (640, yb - 120 * q)], fill=YEL + (255,), width=8)
            texto(ov, "?", 150 * back((p - 0.3) / 0.2) + 1, 700, yb - 260, YEL)
        mascote(ov, 830, 1250, 0.8, tg, "pensando", lt)
    elif cid == "alto":
        d.rectangle([0, 1560, W, 1640], fill=(70, 72, 84, 255))
        g = ease(p / 0.7)
        predio(d, 330, 1570, 1080, 0, max(0.02, g))
        m = int(508 * g)
        d.rounded_rectangle([620, 600, 1010, 800], radius=30, fill=(25, 25, 35, 235), outline=YEL + (255,), width=6)
        texto(ov, f"{m} m", 100, 815, 625, YEL)
        # régua
        for k in range(6):
            y = 1570 - k * 1080 / 5 * g
            d.line([(510, y), (550, y)], fill=WHITE + (220,), width=5)
        d.line([(530, 1570), (530, 1570 - 1080 * g)], fill=WHITE + (220,), width=5)
        if p > 0.65:
            a = 255 * ease((p - 0.65) / 0.12)
            texto(ov, "mais alto do mundo", 50, 815, 850, WHITE, a)
            texto(ov, "de 2004 a 2010", 50, 815, 915, YEL, a)
        mascote(ov, 830, 1300, 0.65, tg, "feliz", lt)
    elif cid == "vento":
        d.rectangle([0, 1560, W, 1640], fill=(70, 72, 84, 255))
        nuvem(d, 80 + 40 * math.sin(tg), 560, 1.1, (200, 205, 220))
        nuvem(d, 700 + 30 * math.sin(tg * 0.7), 520, 0.9, (200, 205, 220))
        sw = 90 * math.sin(tg * 2.2) * ease(p / 0.3)
        predio(d, 560, 1570, 1000, sw, 1.0)
        vento(d, tg, -150, 380, [720, 820, 920, 1040, 1160])
        # setas de balanço no topo
        yt = 1570 - 1000 * 0.95
        for s in (-1, 1):
            xa = 560 + s * 170
            d.polygon([(xa + s * 50, yt), (xa, yt - 30), (xa, yt + 30)], fill=YEL + (255,))
        mascote(ov, 870, 1330, 0.6, tg, "pensando", lt)
    elif cid == "bola":
        # corte do prédio: andares 87..92
        d.rounded_rectangle([230, 520, 900, 1560], radius=20, fill=(30, 40, 60, 235), outline=VIDRO + (255,), width=8)
        for k in range(6):
            y = 560 + k * 190
            d.line([(230, y), (900, y)], fill=VIDRO2 + (255,), width=6)
            texto(ov, f"{92 - k}º", 44, 960, y - 10, WHITE, 230)
        e = ease(p / 0.6)
        yb = 600 + 560 * e
        for xx in (455, 565, 675):
            d.line([(xx, 560), (565 + (xx - 565) * 0.4, yb)], fill=(200, 200, 210, 255), width=8)
        esfera(d, 565, yb + 150, 190)
        if p > 0.55:
            q = back((p - 0.55) / 0.15)
            d.rounded_rectangle([cx - 210, 1580 - 30, cx + 210, 1650 - 30], radius=30, fill=(25, 25, 35, 230))
            texto(ov, "660 toneladas", 62 * min(1, q) + 1, cx, 1548, YEL)
        mascote(ov, 115, 1420, 0.4, tg, "feliz", lt)
    elif cid == "cabos":
        d.rectangle([140, 520, 940, 580], fill=(90, 95, 110, 255))
        ang = 0.22 * math.sin(tg * 2.0)
        L = 640
        px, py = cx, 580
        bx, by = px + L * math.sin(ang), py + L * math.cos(ang)
        for off in (-150, -75, 0, 75, 150):
            d.line([(px + off, py), (bx + off * 0.5, by - 150)], fill=(205, 205, 215, 255), width=9)
        esfera(d, bx, by, 180)
        # amortecedores (pistões) embaixo
        for k, off in enumerate((-260, -90, 90, 260)):
            x = cx + off
            top = by + 150
            d.rectangle([x - 22, 1480, x + 22, 1560], fill=(120, 125, 140, 255))
            d.line([(x, 1480), (x + (bx - cx) * 0.4, top + 20)], fill=(230, 230, 240, 255), width=12)
        d.rectangle([100, 1560, 980, 1600], fill=(70, 72, 84, 255))
        if p > 0.25:
            a = 255 * ease((p - 0.25) / 0.15)
            d.rounded_rectangle([660, 640, 1000, 740], radius=26, fill=(25, 25, 35, 230))
            texto(ov, "92 cabos", 56, 830, 655, YEL, a)
        if p > 0.6:
            a = 255 * ease((p - 0.6) / 0.15)
            d.rounded_rectangle([60, 1385, 460, 1465], radius=24, fill=(25, 25, 35, 230))
            texto(ov, "amortecedores", 44, 260, 1400, WHITE, a)
        mascote(ov, 170, 760, 0.5, tg, "feliz", lt)
    elif cid == "truque":
        d.rectangle([0, 1560, W, 1640], fill=(70, 72, 84, 255))
        s = math.sin(tg * 2.4)
        predio(d, 290, 1570, 860, 110 * s, 1.0)
        amort = max(0.3, 1 - 0.7 * ease(p / 0.7))
        predio(d, 790, 1570, 860, 110 * s * amort, 1.0, True, -16 * s)
        texto(ov, "sem a bola", 46, 290, 560, RED)
        texto(ov, "com a bola", 46, 790, 560, GREEN)
        # setas opostas no prédio da direita
        yb = 1570 - 860 * (0.16 + 0.075 * 7.2)
        if p > 0.15:
            d.line([(790 + 120, 640), (790 + 120 + 70 * s, 640)], fill=YEL + (255,), width=10)
            d.line([(790 - 16 * s - 60, yb), (790 - 16 * s - 60 - 70 * s, yb)], fill=YEL + (255,), width=10)
        mascote(ov, 540, 1390, 0.5, tg, "feliz", lt)
    elif cid == "tufao":
        nuvem(d, 60, 560, 1.3, (110, 115, 135))
        nuvem(d, 620, 540, 1.2, (110, 115, 135))
        for k in range(26):  # chuva
            q = (tg * 1.6 + k * 0.137) % 1
            x = (k * 97 + 300 * q) % W
            y = 680 + 820 * q
            d.line([(x, y), (x + 18, y + 40)], fill=(180, 210, 255, 200), width=4)
        vento(d, tg, -100, 900, [760, 1450])
        amp = 1.0
        off = 200 * amp * math.sin(tg * 2.0) * ease(p / 0.3)
        d.line([(cx, 800), (cx + off, 1180)], fill=(205, 205, 215, 255), width=10)
        esfera(d, cx + off, 1230, 130)
        # régua de 1 m
        d.line([(cx - 200, 1430), (cx + 200, 1430)], fill=YEL + (255,), width=8)
        for xx in (cx - 200, cx + 200):
            d.line([(xx, 1400), (xx, 1460)], fill=YEL + (255,), width=8)
        texto(ov, "1 metro", 60, cx, 1470, YEL)
        if p > 0.2:
            a = 255 * ease((p - 0.2) / 0.15)
            d.rounded_rectangle([cx - 270, 820 - 200, cx + 270, 820 - 110], radius=26, fill=(25, 25, 35, 230))
            texto(ov, "tufão Soudelor · 2015", 46, cx, 635, WHITE, a)
        mascote(ov, 920, 1300, 0.5, tg, "pensando" if p < 0.5 else "feliz", lt)
    elif cid == "final":
        d.rectangle([0, 1560, W, 1640], fill=(70, 72, 84, 255))
        predio(d, 210, 1570, 760, 25 * math.sin(tg * 2), 1.0, True, -12 * math.sin(tg * 2))
        e2 = back((lt - 0.3) / 0.5)
        if e2 > 0:
            bw = 560 * max(0.01, e2)
            d.rounded_rectangle([cx - bw / 2 + 60, 600, cx + bw / 2 + 60, 740], radius=36, fill=(230, 30, 40, 255))
            if e2 > 0.6:
                d.polygon([(cx - 160, 640), (cx - 160, 700), (cx - 110, 670)], fill=WHITE + (255,))
                texto(ov, "Se inscreve!", 60, cx + 90, 632, WHITE)
            texto(ov, "Curioso em 60s", 64, cx + 60, 780, WHITE)
        mascote(ov, 700, 1220, 1.0, tg, "feliz", lt)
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
            for frac in (0.4, 0.9):
                frame(cid, fala, leg, 5.0 * frac, 5.0, 10 + i * 5 + frac, 50).save(f"{out}_{i}_{cid}_{int(frac*100)}.png")
    else:
        print(f"duração: {H0.build(sys.argv[1]):.1f}s")
