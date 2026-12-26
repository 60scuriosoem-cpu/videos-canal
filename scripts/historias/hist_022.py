"""Historinha hist_022 — "Como nasceu o código de barras?" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_022.py hist_022.mp4   (ou PREFIXO --preview)
Fatos (checados em 26/12/2026, Smithsonian Magazine "A Brief History of the Bar Code" e CNN Brasil 08/04/2023):
- Joe Woodland (Drexel) conhecia o código Morse dos escoteiros; em jan/1949, em Miami Beach, desenhou na areia
  e esticou pontos e traços em linhas finas e grossas;
- com Bernard Silver, pediu a patente em 1949; concedida em 1952, em formato de alvo (círculos concêntricos);
- o formato retangular usado no comércio (UPC, George Laurer/IBM) foi aprovado em 3/4/1973;
- primeiro produto escaneado: 26/6/1974, supermercado Marsh em Troy, Ohio — um pacote de chicletes;
- hoje bilhões de itens são escaneados por dia (CNN Brasil).
"""
import math, os, random, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, GREEN, ease, back, texto, mascote, fundo, formas

PRETO = (25, 25, 30)
AREIA = (236, 205, 140)
AREIA2 = (205, 170, 105)
LASER = (255, 50, 60)
CAIXA = (250, 250, 245)
ROSA = (255, 120, 180)

CENAS = [
    ("gancho", "Sabe as listrinhas pretas em tudo que você compra? Elas nasceram de um desenho na areia!", "Nasceu na areia?"),
    ("caixa", "Nos anos quarenta, os mercados queriam registrar os produtos mais rápido no caixa.", "Caixa lento demais"),
    ("morse", "Joe Woodland conhecia o código Morse, de pontos e traços, que aprendeu nos escoteiros.", "Pontos e traços"),
    ("areia", "Em mil novecentos e quarenta e nove, numa praia de Miami, ele passou os dedos na areia e esticou os pontos e traços: viraram barras finas e grossas!", "A ideia na areia"),
    ("patente", "Com o colega Bernard Silver, ele pediu a patente. Ela saiu em mil novecentos e cinquenta e dois, num formato redondo, de alvo.", "Patente de 1952"),
    ("laser", "Mas faltava como ler as barras. Com laser e computador, veio o formato retangular de hoje, aprovado em mil novecentos e setenta e três.", "Faltava o leitor"),
    ("chiclete", "E em vinte e seis de junho de mil novecentos e setenta e quatro, num mercado de Ohio, o primeiro produto passou no leitor: um pacote de chiclete!", "1º bip: chiclete"),
    ("final", "Hoje, são bilhões de bips por dia. Se inscreve no Curioso em 60s, no YouTube!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "caixa": 1, "morse": 2, "areia": 3, "patente": 1, "laser": 2, "chiclete": 3, "final": 0}

LARG = [1, 3, 1, 2, 1, 1, 3, 2, 1, 2, 3, 1, 1, 2, 1, 3, 1, 2, 2, 1, 3, 1, 1, 2]


def barras(d, x0, y0, w, h, n=None, fundo_cor=CAIXA):
    d.rectangle([x0 - 14, y0 - 14, x0 + w + 14, y0 + h + 14], fill=fundo_cor + (255,))
    ls = LARG if n is None else LARG[:n]
    tot = sum(ls) * 2
    u = w / tot
    x = x0
    for k, l in enumerate(ls):
        d.rectangle([x, y0, max(x, x + l * u - 1), y0 + h], fill=PRETO + (255,))
        x += l * u * 2


def produto(d, cx, cy, s=1.0, cor=(70, 140, 230)):
    w, h = 300 * s, 380 * s
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], radius=24 * s, fill=cor + (255,))
    d.rounded_rectangle([cx - w / 2 + 30 * s, cy - h / 2 + 40 * s, cx + w / 2 - 30 * s, cy - h / 2 + 120 * s], radius=14 * s, fill=(255, 255, 255, 200))
    barras(d, cx - 100 * s, cy + 40 * s, 200 * s, 110 * s)


def pessoa(d, x, y, cor, s=1.0, bob=0.0):
    d.ellipse([x - 35 * s, y - 150 * s + bob, x + 35 * s, y - 80 * s + bob], fill=(245, 200, 160, 255))
    d.rounded_rectangle([x - 50 * s, y - 75 * s + bob, x + 50 * s, y + 60 * s], radius=30 * s, fill=cor + (255,))


def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    p = lt / dur
    cx = W / 2
    if cid == "gancho":
        e = back(min(1, lt / 0.6))
        produto(d, cx, 1020, 1.25 * max(0.05, e))
        if e > 0.9:
            ly = 1010 + 120 * math.sin(tg * 4)
            d.line([(cx - 260, ly), (cx + 260, ly)], fill=LASER + (230,), width=8)
        texto(ov, "?", 160 * back(min(1, max(0, (lt - 0.5) / 0.5))) + 1, cx, 600, YEL)
        mascote(ov, 880, 1540, 0.45, tg, "pensando", lt)
    elif cid == "caixa":
        # balcão do caixa + fila que mal anda
        d.rounded_rectangle([90, 1180, 520, 1300], radius=20, fill=(120, 80, 60, 255))
        d.rounded_rectangle([140, 1060, 300, 1180], radius=14, fill=(60, 60, 70, 255))
        d.rectangle([160, 1080, 280, 1130], fill=(120, 255, 160, 255))
        texto(ov, "$ ...", 34, 220, 1088, PRETO)
        cores = [(230, 90, 90), (90, 170, 230), (240, 190, 60), (150, 110, 220), (90, 200, 140)]
        for k, c in enumerate(cores):
            pessoa(d, 600 + k * 95, 1290, c, 0.75, 6 * math.sin(tg * 3 + k))
        # relógio girando rápido
        rx, ry, rr = cx, 720, 120
        d.ellipse([rx - rr, ry - rr, rx + rr, ry + rr], fill=WHITE + (255,), outline=YEL + (255,), width=10)
        a = tg * 6
        d.line([(rx, ry), (rx + 90 * math.cos(a), ry + 90 * math.sin(a))], fill=PRETO + (255,), width=10)
        d.line([(rx, ry), (rx + 55 * math.cos(a / 12), ry + 55 * math.sin(a / 12))], fill=PRETO + (255,), width=14)
        texto(ov, "anos 1940", 56, cx, 880, YEL)
        mascote(ov, 900, 1560, 0.4, tg, "pensando", lt)
    elif cid == "morse":
        seq = [0, 1, 0, 0, 1, 1, 0, 1, 0]  # 0 = ponto, 1 = traço
        n = int(min(len(seq), 1 + p * 1.6 * len(seq)))
        x = 130
        for k in range(n):
            a = min(1, (p * 1.6 * len(seq) - k))
            if seq[k] == 0:
                d.ellipse([x, 1000 - 30, x + 60, 1000 + 30], fill=YEL + (int(255 * a),))
                x += 100
            else:
                d.rounded_rectangle([x, 1000 - 26, x + 150, 1000 + 26], radius=26, fill=YEL + (int(255 * a),))
                x += 190
            if x > 960:
                break
        texto(ov, "• —  código Morse  — •", 54, cx, 1120, WHITE)
        # lenço de escoteiro (triângulo) balançando
        sw = 15 * math.sin(tg * 3)
        d.polygon([(cx - 140, 600), (cx + 140, 600), (cx + sw, 800)], fill=(60, 170, 90, 255))
        d.ellipse([cx - 30 + sw * 0.3, 620, cx + 30 + sw * 0.3, 680], fill=YEL + (255,))
        texto(ov, "escoteiros", 50, cx, 840, (190, 255, 200))
        mascote(ov, 900, 1560, 0.4, tg, "normal", lt)
    elif cid == "areia":
        # praia: mar no alto, areia embaixo
        d.rectangle([0, 520, W, 760], fill=(60, 150, 220, 255))
        for k in range(6):
            yy = 740 + 8 * math.sin(tg * 2 + k)
            d.arc([k * 200 - 40, yy - 30, k * 200 + 180, yy + 30], 0, 180, fill=(230, 245, 255, 255), width=8)
        d.rectangle([0, 770, W, 1480], fill=AREIA + (255,))
        e = ease(min(1, max(0, (p - 0.25) / 0.45)))
        seq = [0, 1, 0, 1, 1, 0, 0, 1]
        x = 150
        for s_ in seq:
            wd = 34 if s_ == 0 else 80
            top = 980 - 6
            alt = 12 + e * 300
            if s_ == 0:
                wd2 = wd
            else:
                wd2 = wd
            d.rounded_rectangle([x, top, x + wd2, top + max(28, alt)], radius=10, fill=AREIA2 + (255,))
            x += wd2 + 50
        # dedo puxando
        fx = 150 + (x - 150) * min(1, p * 1.3)
        fy = 980 + e * 300
        d.rounded_rectangle([fx - 22, fy - 160, fx + 22, fy + 10], radius=22, fill=(245, 200, 160, 255))
        texto(ov, "Miami, 1949", 62, cx, 1360, (120, 70, 30))
        mascote(ov, 920, 1600, 0.38, tg, "feliz" if e > 0.9 else "normal", lt)
    elif cid == "patente":
        e = back(min(1, lt / 0.7))
        rx, ry = cx, 950
        ang = tg * 0.8
        for k in range(7, 0, -1):
            r = 45 * k * max(0.05, e)
            cor = PRETO if k % 2 else CAIXA
            d.ellipse([rx - r, ry - r, rx + r, ry + r], fill=cor + (255,))
        d.line([(rx - 340 * math.cos(ang), ry - 340 * math.sin(ang)), (rx + 340 * math.cos(ang), ry + 340 * math.sin(ang))], fill=LASER + (200,), width=6)
        t2 = min(1, max(0, (p - 0.35) / 0.4))
        texto(ov, "1949", 70, 260, 1380, WHITE)
        d.line([(370, 1420), (370 + 330 * t2, 1420)], fill=YEL + (255,), width=10)
        if t2 > 0.95:
            d.polygon([(700, 1395), (700, 1445), (740, 1420)], fill=YEL + (255,))
            texto(ov, "1952", 70, 840, 1380, YEL)
        texto(ov, "formato de alvo", 52, cx, 600, WHITE)
        mascote(ov, 930, 1600, 0.36, tg, "normal", lt)
    elif cid == "laser":
        f = ease(min(1, max(0, (p - 0.2) / 0.5)))
        # alvo encolhe e some, barras retangulares surgem
        if f < 1:
            for k in range(5, 0, -1):
                r = 40 * k * (1 - f)
                cor = PRETO if k % 2 else CAIXA
                if r > 1:
                    d.ellipse([280 - r, 950 - r, 280 + r, 950 + r], fill=cor + (255,))
        if f > 0:
            barras(d, 520, 800, 420 * f + 10, 300)
        lx = 520 + (420 * f + 10) * ((math.sin(tg * 5) + 1) / 2)
        if f > 0.5:
            d.line([(lx, 760), (lx, 1140)], fill=LASER + (240,), width=10)
            d.polygon([(lx - 70, 1300), (lx + 70, 1300), (lx, 1145)], fill=LASER + (70,))
        texto(ov, "laser + computador", 56, cx, 620, WHITE)
        if p > 0.65:
            texto(ov, "1973", 90 * back(min(1, (p - 0.65) / 0.2)) + 1, cx, 1330, YEL)
        mascote(ov, 150, 1600, 0.36, tg, "pensando", lt)
    elif cid == "chiclete":
        # leitor no balcão + pacotinho deslizando
        d.rounded_rectangle([80, 1200, 1000, 1310], radius=20, fill=(120, 80, 60, 255))
        d.rectangle([460, 1180, 620, 1205], fill=(40, 40, 45, 255))
        d.rectangle([480, 1185, 600, 1198], fill=LASER + (255,))
        e = ease(min(1, p / 0.55))
        gx = 160 + 380 * e
        d.rounded_rectangle([gx - 130, 1040, gx + 130, 1180], radius=18, fill=ROSA + (255,))
        for k in range(4):
            d.line([(gx - 100 + k * 60, 1050), (gx - 100 + k * 60, 1100)], fill=(255, 220, 240, 255), width=10)
        barras(d, gx - 70, 1120, 140, 44, 12)
        if e > 0.97:
            b = back(min(1, (p - 0.55) / 0.2))
            texto(ov, "BIP!", 130 * b + 1, cx, 780, YEL)
            for k in range(8):
                a = k * math.pi / 4 + tg
                d.line([(cx + 170 * math.cos(a), 860 + 120 * math.sin(a)), (cx + 230 * math.cos(a), 860 + 160 * math.sin(a))], fill=YEL + (255,), width=10)
        texto(ov, "26/06/1974 · Ohio", 52, cx, 1360, WHITE)
        mascote(ov, 900, 1580, 0.4, tg, "feliz" if e > 0.97 else "normal", lt)
    elif cid == "final":
        produto(d, 230, 1420, 0.55)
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
