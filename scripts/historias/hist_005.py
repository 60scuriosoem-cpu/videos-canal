"""Historinha hist_005 — "Por que o gelo boia?" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_005.py hist_005.mp4
Tudo desenhado por código. Reaproveita historia.py (legenda, sub, build) e gerador_quiz_v2.py.
Fatos (USGS, TecMundo, Olhar Digital, LibreTexts Oceanography): ao congelar, as moléculas de água
formam uma rede hexagonal com espaços vazios; o gelo ocupa ~9% mais volume (densidade ~0,92 g/cm³);
~90% de um iceberg fica submerso; a água é mais densa perto de 4 °C, por isso lagos congelam de cima
para baixo e a vida continua embaixo do gelo; água que congela em garrafa fechada pode rachá-la.
"""
import math, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, font, ease, back, texto, mascote, fundo, formas

AGUA, AGUA2 = (70, 150, 235), (40, 100, 190)
GELO, GELO2 = (215, 240, 255), (150, 200, 235)
OXI, HID = (235, 70, 60), (250, 250, 250)
PEDRA = (130, 120, 110)
VIDRO = (200, 230, 245)

CENAS = [
    ("gancho", "Quase toda substância, quando vira sólido, afunda no próprio líquido. Mas o gelo boia. Por quê?", "Por que o gelo boia?"),
    ("liquida", "Na água líquida, as moléculas ficam se esbarrando, bem juntinhas e bagunçadas.", "Água: bagunça apertada"),
    ("cristal", "Quando congela, elas se prendem num desenho de hexágonos, cheio de espaços vazios.", "Gelo: hexágonos ocos"),
    ("volume", "Por isso o gelo ocupa uns nove por cento a mais de espaço que a mesma quantidade de água.", "+9% de espaço"),
    ("iceberg", "Mais leve que a água, ele boia. Mas só a pontinha aparece: cerca de noventa por cento de um iceberg fica escondido.", "A ponta do iceberg"),
    ("garrafa", "É por isso que uma garrafa cheinha de água pode rachar no congelador.", "Cuidado no congelador!"),
    ("lago", "E na natureza isso salva vidas: o lago congela por cima, o gelo vira uma tampa, e os peixes seguem nadando embaixo.", "Peixes a salvo"),
    ("final", "Quer mais histórias assim? Tão todas no YouTube. Se inscreve no Curioso em 60s!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "liquida": 2, "cristal": 1, "volume": 0, "iceberg": 2, "garrafa": 1, "lago": 0, "final": 2}


def molecula(d, x, y, s=1.0, ang=0.0):
    """H2O: oxigênio vermelho + 2 hidrogênios brancos a ~105°."""
    for da in (-0.92, 0.92):
        a = ang + da
        hx, hy = x + 30 * s * math.cos(a), y + 30 * s * math.sin(a)
        d.ellipse([hx - 13 * s, hy - 13 * s, hx + 13 * s, hy + 13 * s], fill=HID + (255,), outline=(180, 180, 190, 255))
    d.ellipse([x - 22 * s, y - 22 * s, x + 22 * s, y + 22 * s], fill=OXI + (255,), outline=(170, 40, 40, 255), width=2)


def copo(d, x0, y0, x1, y1, nivel):
    """copo de vidro com água até 'nivel' (y)."""
    d.rectangle([x0, nivel, x1, y1], fill=AGUA + (200,))
    d.line([(x0, y0), (x0, y1), (x1, y1), (x1, y0)], fill=VIDRO + (255,), width=10)


def cubo(d, cx, cy, l, cor, cor2, ang=0.0):
    ca, sa = math.cos(ang), math.sin(ang)
    pts = [(cx + (px * ca - py * sa), cy + (px * sa + py * ca)) for px, py in
           [(-l / 2, -l / 2), (l / 2, -l / 2), (l / 2, l / 2), (-l / 2, l / 2)]]
    d.polygon(pts, fill=cor + (255,), outline=cor2 + (255,))
    d.line([pts[0], pts[1]], fill=(255, 255, 255, 200), width=6)


def peixe(d, x, y, s, t, dirx=1):
    y += 10 * math.sin(t * 4 + x * 0.01)
    d.ellipse([x - 50 * s, y - 24 * s, x + 50 * s, y + 24 * s], fill=(255, 160, 50, 255))
    cauda = x - dirx * 50 * s
    d.polygon([(cauda, y), (cauda - dirx * 34 * s, y - 24 * s), (cauda - dirx * 34 * s, y + 24 * s)], fill=(255, 120, 40, 255))
    d.ellipse([x + dirx * 26 * s - 6 * s, y - 10 * s, x + dirx * 26 * s + 6 * s, y + 2 * s], fill=(20, 20, 30, 255))


def hexagono_pts(cx, cy, r):
    return [(cx + r * math.cos(math.pi / 6 + k * math.pi / 3), cy + r * math.sin(math.pi / 6 + k * math.pi / 3)) for k in range(6)]


def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    d.rectangle([0, 0, int(W * tg / total), 14], fill=YEL + (255,))
    p = lt / dur
    if cid == "gancho":
        # copo da esquerda: bloco sólido afunda; copo da direita: cubo de gelo boiando
        copo(d, 110, 640, 490, 1200, 760)
        copo(d, 590, 640, 970, 1200, 760)
        f = ease(p / 0.6)
        cubo(d, 300, 700 + 400 * f, 130, PEDRA, (90, 80, 70), 0.3 * f)
        bob = 10 * math.sin(tg * 3)
        cubo(d, 780, 760 + bob - 25 * back(p / 0.4), 150, GELO, GELO2, 0.08 * math.sin(tg * 2))
        texto(ov, "a maioria: afunda", 40, 300, 1230, WHITE, 255 * ease((p - 0.2) / 0.2))
        texto(ov, "gelo: boia!", 46, 780, 1230, YEL, 255 * ease((p - 0.4) / 0.2))
        mascote(ov, W / 2, 1450, 0.6, tg, "pensando", lt)
    elif cid == "liquida":
        # caixa com moléculas apertadas tremendo
        x0, y0, x1, y1 = 140, 600, 940, 1300
        d.rounded_rectangle([x0, y0, x1, y1], radius=30, fill=AGUA2 + (140,), outline=VIDRO + (255,), width=8)
        n = 0
        for i in range(7):
            for j in range(6):
                bx = x0 + 70 + i * 110 + (j % 2) * 40
                by = y0 + 70 + j * 110
                jx = 22 * math.sin(tg * 7 + i * 1.3 + j * 2.1)
                jy = 22 * math.cos(tg * 6 + i * 2.7 + j * 0.9)
                if bx + jx < x1 - 40 and by < y1 - 40 and ease((p - n * 0.008) / 0.1) > 0:
                    molecula(d, bx + jx, by + jy, 0.9, tg * 3 + i + j * 1.7)
                n += 1
        texto(ov, "juntinhas e bagunçadas", 44, W / 2, 1340, WHITE, 255 * ease((p - 0.3) / 0.2))
        mascote(ov, 900, 1560, 0.42, tg, "normal", lt)
    elif cid == "cristal":
        # moléculas indo para os vértices de uma rede de hexágonos (com buracos no meio)
        e = ease(p / 0.55)
        r = 120
        cxs = []
        for row in range(4):
            for col in range(4):
                cx = 220 + col * r * math.sqrt(3) + (row % 2) * r * math.sqrt(3) / 2
                cy = 700 + row * r * 1.5
                if cx < 960:
                    cxs.append((cx, cy))
        vert = set()
        for cx, cy in cxs:
            for (vx, vy) in hexagono_pts(cx, cy, r):
                vert.add((round(vx), round(vy)))
        vert = sorted(vert)
        if e > 0.6:
            al = int(255 * ease((e - 0.6) / 0.4))
            for cx, cy in cxs:
                d.polygon(hexagono_pts(cx, cy, r), outline=GELO + (al,), width=6)
        for k, (vx, vy) in enumerate(vert):
            if not (90 < vx < 990 and 520 < vy < 1360):
                continue
            sx = W / 2 + 300 * math.cos(k * 2.3) * (1 - e)
            sy = 950 + 250 * math.sin(k * 1.7) * (1 - e)
            x = sx + (vx - sx) * e if e < 1 else vx
            y = sy + (vy - sy) * e if e < 1 else vy
            molecula(d, x, y, 0.7, k * 1.1 + (1 - e) * tg * 4)
        if p > 0.6:
            ccx, ccy = cxs[5]
            texto(ov, "vazio!", 40, ccx, ccy - 22, YEL, 255 * ease((p - 0.6) / 0.15))
        mascote(ov, 900, 1540, 0.42, tg, "pensando", lt)
    elif cid == "volume":
        # mesma quantidade: cubo de água vs cubo de gelo crescendo 9%
        e = ease((p - 0.15) / 0.6)
        la = 300
        lg = la * (1 + 0.09 * e) ** (1 / 3) * 1.0 + 40 * e  # exagerado pra ficar visível
        base = 1220
        d.rectangle([180, base - la, 180 + la, base], fill=AGUA + (255,), outline=AGUA2 + (255,), width=6)
        d.rectangle([600, base - lg, 600 + lg, base], fill=GELO + (255,), outline=GELO2 + (255,), width=6)
        d.line([(600, base - lg), (600 + lg, base - lg)], fill=WHITE + (255,), width=6)
        texto(ov, "água", 46, 180 + la / 2, base + 20, WHITE)
        texto(ov, "gelo", 46, 600 + lg / 2, base + 20, YEL)
        texto(ov, f"+{int(round(9 * e))}%", 110, 600 + lg / 2, 680, YEL)
        texto(ov, "mesma quantidade", 40, W / 2, 1360, WHITE, 255 * ease((p - 0.4) / 0.2))
        mascote(ov, 160, 1560, 0.42, tg, "feliz" if e > 0.9 else "normal", lt)
    elif cid == "iceberg":
        mar = 900
        d.rectangle([0, mar, W, 1700], fill=AGUA2 + (230,))
        for k in range(8):  # ondinhas
            x = (k * 160 + tg * 60) % (W + 160) - 80
            d.arc([x - 60, mar - 20, x + 60, mar + 20], 200, 340, fill=WHITE + (200,), width=6)
        sobe = 220 * (1 - back(p / 0.4))
        cx = W / 2
        top = mar - 160 + sobe
        corpo = [(cx - 90, mar + sobe), (cx - 40, top), (cx + 30, top + 30), (cx + 100, mar + sobe),
                 (cx + 260, mar + 380 + sobe), (cx + 180, mar + 640 + sobe), (cx - 200, mar + 660 + sobe),
                 (cx - 300, mar + 360 + sobe)]
        d.polygon(corpo, fill=GELO2 + (255,))
        d.polygon(corpo[:4], fill=GELO + (255,))
        d.line([(0, mar), (W, mar)], fill=WHITE + (255,), width=6)
        v = int(90 * ease((p - 0.35) / 0.4))
        texto(ov, "10%", 56, cx + 240, mar - 120, WHITE, 255 * ease((p - 0.35) / 0.2))
        texto(ov, f"{v}%", 110, cx, mar + 260 + sobe, (20, 60, 120), 255 * ease((p - 0.35) / 0.2))
        texto(ov, "escondido", 44, cx, mar + 390 + sobe, (20, 60, 120), 255 * ease((p - 0.45) / 0.2))
        mascote(ov, 170, 760, 0.42, tg, "pensando", lt)
    elif cid == "garrafa":
        # congelador com garrafa que estufa e racha
        d.rounded_rectangle([200, 560, 880, 1380], radius=30, fill=(230, 240, 250, 255), outline=(150, 170, 190, 255), width=10)
        for k in range(10):  # flocos caindo
            fx = 260 + (k * 97) % 560; fy = 600 + ((tg * 90 + k * 70) % 740)
            d.text((fx, fy), "*", font=font(40), fill=(150, 200, 235, 255))
        e = ease((p - 0.1) / 0.55)
        bx, by = W / 2, 1300
        larg = 110 + 40 * e
        d.rounded_rectangle([bx - 36, by - 600, bx + 36, by - 470], radius=10, fill=VIDRO + (255,), outline=(90, 140, 170, 255), width=5)
        d.ellipse([bx - larg, by - 520, bx + larg, by], fill=GELO + (255,), outline=(90, 140, 170, 255), width=8)
        if p > 0.65:  # rachaduras
            c = ease((p - 0.65) / 0.15)
            for k, a in enumerate((-0.6, 0.4, 1.9, 2.7)):
                x0 = bx + 0.5 * larg * math.cos(a); y0 = by - 260 + 120 * math.sin(a)
                pts = [(x0, y0)]
                for j in range(1, 4):
                    pts.append((x0 + 40 * j * c * math.cos(a) + (12 if j % 2 else -12), y0 + 40 * j * c * math.sin(a)))
                d.line(pts, fill=(40, 60, 80, 255), width=6)
            texto(ov, "CRACK!", 100 * back((p - 0.65) / 0.2) + 1, W / 2, 1400, YEL)
        texto(ov, "-18 °C", 54, 300, 610, (60, 110, 160))
        mascote(ov, 920, 1560, 0.42, tg, "pensando" if p < 0.65 else "feliz", lt)
    elif cid == "lago":
        top = 760
        d.rectangle([60, top, W - 60, 1420], fill=AGUA2 + (240,))
        e = ease(p / 0.45)
        esp = 90 * e
        d.rectangle([60, top, W - 60, top + esp], fill=GELO + (255,))
        if esp > 10:
            for k in range(6):
                x = 120 + k * 160
                d.line([(x, top + 10), (x + 50, top + esp - 10)], fill=GELO2 + (255,), width=4)
        d.rectangle([60, top - 18, W - 60, top], fill=(240, 248, 255, 255))  # neve em cima
        for k in range(4):
            x = 120 + ((tg * 120 * (1 if k % 2 == 0 else -1) + k * 250) % 840)
            peixe(d, x, 1000 + k * 95, 1.0, tg, 1 if k % 2 == 0 else -1)
        texto(ov, "tampa de gelo", 44, W / 2, top - 90, WHITE, 255 * ease((p - 0.35) / 0.2))
        texto(ov, "água ~4 °C", 46, W / 2, 1330, (200, 235, 255), 255 * ease((p - 0.5) / 0.2))
        mascote(ov, 900, 1580, 0.42, tg, "feliz" if p > 0.5 else "normal", lt)
    elif cid == "final":
        for k in range(6):  # cubinhos de gelo balançando
            x = 150 + k * 155; y = 1450 + 20 * math.sin(tg * 3 + k)
            cubo(d, x, y, 90, GELO, GELO2, 0.2 * math.sin(tg * 2 + k))
        e2 = back((lt - 0.3) / 0.5)
        if e2 > 0:
            cx = W / 2; bw = 560 * max(0.01, e2)
            d.rounded_rectangle([cx - bw / 2, 560, cx + bw / 2, 700], radius=36, fill=(230, 30, 40, 255))
            if e2 > 0.6:
                d.polygon([(cx - 220, 600), (cx - 220, 660), (cx - 170, 630)], fill=WHITE + (255,))
                texto(ov, "Se inscreve!", 60, cx + 30, 592, WHITE)
            texto(ov, "Curioso em 60s", 64, cx, 740, WHITE)
        mascote(ov, W / 2, 1050, 0.8, tg, "feliz", lt)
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
