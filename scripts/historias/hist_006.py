"""Historinha hist_006 — "Por que o mar é salgado?" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_006.py hist_006.mp4
Tudo desenhado por código. Reaproveita historia.py (legenda, sub, build) e gerador_quiz_v2.py.
Fatos (NOAA Ocean Service "Why is the ocean salty?", USGS FAQ "Why is the ocean salty?"):
a chuva dissolve um pouco de gás carbônico do ar e fica levemente ácida; ela desgasta as rochas,
que são a principal fonte dos sais; os íons vão pelos rios até o mar; erupções vulcânicas submarinas
e fontes hidrotermais também liberam minerais; salinidade média ~35 partes por mil (~3,5% do peso,
ou ~35 g de sal por litro/kg); cloreto e sódio são a maior parte dos íons; se o sal fosse espalhado
sobre os continentes, formaria uma camada de mais de 166 m (~prédio de 40 andares) — USGS.
A evaporação leva só a água e deixa o sal para trás (por isso ele se acumula ao longo do tempo).
"""
import math, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, font, ease, back, texto, mascote, fundo, formas

MAR, MAR2 = (60, 140, 225), (30, 90, 180)
ROCHA, ROCHA2 = (140, 125, 110), (95, 85, 75)
NUVEM = (235, 240, 250)
SAL = (255, 255, 255)
SOL = (255, 205, 60)
TERRA = (110, 160, 80)

CENAS = [
    ("gancho", "O rio é doce, a chuva é doce... então por que o mar é salgado? A resposta começa lá no céu.", "Por que o mar é salgado?"),
    ("chuva", "A chuva pega um pouquinho de gás carbônico do ar e fica levemente ácida.", "Chuva levemente ácida"),
    ("rocha", "Caindo por milhões de anos, ela vai desgastando as rochas e soltando pedacinhos de sais minerais.", "A chuva gasta as rochas"),
    ("rio", "Os rios carregam esses sais até o mar. Vulcões no fundo do oceano também soltam minerais.", "Os rios levam o sal"),
    ("evapora", "Aí o sol esquenta o mar. A água evapora e vira nuvem, mas o sal não vai junto. Ele fica.", "A água sobe, o sal fica"),
    ("litro", "Resultado: cada litro de água do mar tem, em média, uns trinta e cinco gramas de sal.", "35 gramas por litro"),
    ("predio", "Se desse pra espalhar todo esse sal sobre os continentes, ia formar uma camada de mais de cento e sessenta metros. Um prédio de quarenta andares!", "Camada de 166 metros"),
    ("final", "Quer mais histórias assim? Tão todas no YouTube. Se inscreve no Curioso em 60s!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "chuva": 2, "rocha": 1, "rio": 0, "evapora": 2, "litro": 1, "predio": 0, "final": 2}


def nuvem(d, cx, cy, s=1.0, cor=NUVEM, a=255):
    for dx, dy, r in ((-90, 10, 70), (-20, -30, 90), (70, 0, 75), (130, 25, 55), (-150, 30, 50)):
        d.ellipse([cx + (dx - r) * s, cy + (dy - r) * s, cx + (dx + r) * s, cy + (dy + r) * s], fill=cor + (a,))


def ondas(d, y, tg, cor=MAR2, alt=1700):
    d.rectangle([0, y, W, alt], fill=cor + (235,))
    for k in range(9):
        x = (k * 140 + tg * 70) % (W + 140) - 70
        d.arc([x - 60, y - 18, x + 60, y + 18], 200, 340, fill=WHITE + (210,), width=6)


def graos(d, n, x0, y0, x1, y1, tg, seed=1, tam=9, cor=SAL, a=255):
    for k in range(n):
        gx = x0 + ((k * 137 + seed * 53) % 1000) / 1000 * (x1 - x0)
        gy = y0 + ((k * 251 + seed * 97) % 1000) / 1000 * (y1 - y0) + 6 * math.sin(tg * 3 + k)
        d.rectangle([gx - tam / 2, gy - tam / 2, gx + tam / 2, gy + tam / 2], fill=cor + (a,))


def sol(d, cx, cy, r, tg):
    for k in range(12):
        a = k * math.pi / 6 + tg * 0.6
        d.line([(cx + (r + 15) * math.cos(a), cy + (r + 15) * math.sin(a)),
                (cx + (r + 60) * math.cos(a), cy + (r + 60) * math.sin(a))], fill=SOL + (255,), width=10)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SOL + (255,))


def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    d.rectangle([0, 0, int(W * tg / total), 14], fill=YEL + (255,))
    p = lt / dur
    if cid == "gancho":
        # esquerda: rio doce (gota azul com "doce"); direita: mar com grãos de sal + "?"
        ondas(d, 1080, tg, alt=1330)
        graos(d, 40, 560, 1110, 1040, 1320, tg, seed=3, a=int(255 * ease((p - 0.25) / 0.2)))
        d.rectangle([40, 1080, 480, 1330], fill=(110, 190, 245, 255))  # rio
        for k in range(4):
            x = 60 + ((tg * 120 + k * 110) % 400)
            d.line([(x, 1150 + k * 40), (x + 50, 1150 + k * 40)], fill=WHITE + (200,), width=5)
        texto(ov, "rio: doce", 44, 260, 980, WHITE, 255 * ease((p - 0.05) / 0.2))
        texto(ov, "mar: salgado", 44, 800, 980, YEL, 255 * ease((p - 0.25) / 0.2))
        q = back((p - 0.45) / 0.3)
        if q > 0:
            texto(ov, "?", 200 * q + 1, W / 2, 640, YEL)
        mascote(ov, W / 2, 1500, 0.55, tg, "pensando", lt)
    elif cid == "chuva":
        nuvem(d, W / 2, 640, 1.5)
        # bolinhas de CO2 subindo para a nuvem e entrando nas gotas
        for k in range(6):
            fx = 200 + k * 140
            fy = 1050 - ((tg * 110 + k * 90) % 330)
            d.ellipse([fx - 26, fy - 26, fx + 26, fy + 26], outline=(200, 200, 210, 230), width=5)
            texto(ov, "CO2", 24, fx, fy - 14, (220, 220, 230), 230)
        for k in range(14):  # gotas caindo
            gx = 300 + (k * 61) % 480
            gy = 760 + ((tg * 380 + k * 97) % 700)
            d.ellipse([gx - 11, gy - 18, gx + 11, gy + 18], fill=(120, 190, 255, 255))
        e = back((p - 0.4) / 0.3)
        if e > 0:
            d.rounded_rectangle([W / 2 - 260 * e, 1180, W / 2 + 260 * e, 1300], radius=30, fill=(255, 255, 255, 235))
            if e > 0.7:
                texto(ov, "levemente ácida", 46, W / 2, 1212, (40, 90, 160))
        mascote(ov, 900, 1560, 0.42, tg, "normal", lt)
    elif cid == "rocha":
        base = 1300
        d.rectangle([0, base, W, H], fill=(90, 70, 50, 255))
        e = ease(p / 0.8)
        # rocha que vai encolhendo (desgaste)
        r = 300 - 70 * e
        pts = [(W / 2 - r, base), (W / 2 - r * 0.8, base - r * 0.9), (W / 2 - r * 0.2, base - r * 1.25),
               (W / 2 + r * 0.6, base - r * 1.0), (W / 2 + r, base)]
        d.polygon(pts, fill=ROCHA + (255,), outline=ROCHA2 + (255,))
        d.line([pts[1], (W / 2, base - r * 0.5)], fill=ROCHA2 + (255,), width=6)
        for k in range(10):  # gotas batendo
            gx = W / 2 - 250 + (k * 53) % 500
            gy = 520 + ((tg * 420 + k * 83) % (base - r * 1.1 - 520))
            d.ellipse([gx - 10, gy - 16, gx + 10, gy + 16], fill=(120, 190, 255, 255))
        # grãozinhos de sal escorrendo da rocha para os lados
        for k in range(int(18 * e) + 2):
            lado = 1 if k % 2 else -1
            fr = ((tg * 0.7 + k * 0.13) % 1.0)
            gx = W / 2 + lado * (r * 0.7 + 260 * fr)
            gy = base - 40 + 20 * fr
            d.rectangle([gx - 7, gy - 7, gx + 7, gy + 7], fill=SAL + (255,))
        texto(ov, "sais minerais", 46, W / 2, base + 40, YEL, 255 * ease((p - 0.35) / 0.2))
        texto(ov, "milhões de anos", 40, W / 2, base + 120, WHITE, 255 * ease((p - 0.5) / 0.2))
        mascote(ov, 920, 1600, 0.40, tg, "pensando", lt)
    elif cid == "rio":
        # montanha à esquerda, rio descendo em diagonal até o mar à direita
        d.polygon([(0, 1250), (0, 650), (230, 520), (430, 760), (560, 1250)], fill=ROCHA + (255,))
        d.rectangle([0, 1250, W, 1700], fill=TERRA + (255,))
        ondas(d, 1150, tg, alt=1700)
        d.rectangle([0, 1150, 600, 1700], fill=TERRA + (255,))
        rio = [(180, 700), (300, 860), (360, 1040), (520, 1180), (660, 1250)]
        d.line(rio, fill=(110, 190, 245, 255), width=46, joint="curve")
        for k in range(10):  # grãos viajando pelo rio
            f = ((tg * 0.35 + k * 0.1) % 1.0)
            seg = f * (len(rio) - 1); i = min(int(seg), len(rio) - 2); u = seg - i
            x = rio[i][0] + (rio[i + 1][0] - rio[i][0]) * u
            y = rio[i][1] + (rio[i + 1][1] - rio[i][1]) * u
            d.rectangle([x - 8, y - 8, x + 8, y + 8], fill=SAL + (255,))
        # vulcão submarino soltando bolhas (aparece depois)
        v = ease((p - 0.5) / 0.2)
        if v > 0:
            vx = 860
            d.polygon([(vx - 130, 1700), (vx - 30, 1520), (vx + 30, 1520), (vx + 130, 1700)], fill=(80, 60, 55, int(255 * v)))
            for k in range(5):
                by = 1500 - ((tg * 120 + k * 60) % 300)
                d.ellipse([vx - 14 + 10 * math.sin(tg * 3 + k), by - 14, vx + 14 + 10 * math.sin(tg * 3 + k), by + 14],
                          outline=(255, 170, 80, int(230 * v)), width=5)
            texto(ov, "vulcões", 40, vx - 200, 1440, (255, 200, 120), 255 * v)
        texto(ov, "rio leva ao mar", 50, 780, 560, YEL, 255 * ease((p - 0.1) / 0.2))
        mascote(ov, 150, 1500, 0.40, tg, "normal", lt)
    elif cid == "evapora":
        sol(d, 830, 560, 90, tg)
        ondas(d, 1150, tg, alt=1520)
        e = ease(p / 0.7)
        # setas/gotinhas azuis subindo do mar (só água)
        for k in range(5):
            x = 470 + k * 90
            y = 1110 - ((tg * 160 + k * 70) % 380)
            d.line([(x, y + 50), (x, y)], fill=(150, 210, 255, 255), width=8)
            d.polygon([(x - 18, y + 6), (x + 18, y + 6), (x, y - 22)], fill=(150, 210, 255, 255))
        nuvem(d, 330, 640, 0.9 * (0.4 + 0.6 * e), a=int(255 * e))
        # sal acumulando no mar (cada vez mais grãos)
        graos(d, int(15 + 45 * e), 60, 1180, 1020, 1500, tg, seed=7)
        texto(ov, "água sobe", 44, 330, 820, (180, 225, 255), 255 * ease((p - 0.2) / 0.2))
        texto(ov, "o sal fica!", 56, W / 2, 1540, YEL, 255 * ease((p - 0.45) / 0.2))
        mascote(ov, 920, 1050, 0.36, tg, "feliz" if p > 0.5 else "pensando", lt)
    elif cid == "litro":
        # jarra de 1 litro com sal se separando no fundo + contador de gramas
        x0, y0, x1, y1 = 300, 640, 780, 1340
        d.rectangle([x0, y0 + 80, x1, y1], fill=MAR + (210,))
        d.line([(x0, y0), (x0, y1), (x1, y1), (x1, y0)], fill=(210, 235, 250, 255), width=12)
        d.arc([x1 - 40, y0 + 120, x1 + 120, y0 + 380], 270, 90, fill=(210, 235, 250, 255), width=12)
        texto(ov, "1 litro", 40, (x0 + x1) / 2, y0 + 100, WHITE)
        e = ease((p - 0.1) / 0.6)
        g = int(round(35 * e))
        hh = 110 * e
        d.polygon([(x0 + 10, y1 - 6), (x1 - 10, y1 - 6), ((x0 + x1) / 2 + 120, y1 - 6 - hh), ((x0 + x1) / 2 - 120, y1 - 6 - hh)],
                  fill=SAL + (255,))
        texto(ov, f"{g} g", 120, (x0 + x1) / 2, 860, YEL)
        texto(ov, "de sal", 46, (x0 + x1) / 2, 1000, WHITE)
        texto(ov, "≈ 3,5%", 50, (x0 + x1) / 2, 1380, (200, 235, 255), 255 * ease((p - 0.55) / 0.2))
        mascote(ov, 910, 1560, 0.40, tg, "feliz" if e > 0.9 else "normal", lt)
    elif cid == "predio":
        base = 1440
        d.rectangle([0, base, W, H], fill=TERRA + (255,))
        e = ease((p - 0.1) / 0.6)
        alt = 760 * e
        # camada de sal crescendo à esquerda
        d.rectangle([60, base - alt, 460, base], fill=SAL + (255,), outline=(210, 210, 220, 255), width=4)
        graos(d, 30, 70, base - alt + 10, 450, base - 10, tg, seed=11, tam=7, cor=(225, 225, 235)) if alt > 30 else None
        # prédio de 40 andares à direita (mesma altura)
        px0, px1 = 600, 860
        d.rectangle([px0, base - 760, px1, base], fill=(90, 100, 130, 255))
        for k in range(20):
            yy = base - 760 + 20 + k * 37
            for j in range(4):
                d.rectangle([px0 + 22 + j * 60, yy, px0 + 52 + j * 60, yy + 20], fill=(255, 230, 140, 220))
        m = int(round(166 * e))
        texto(ov, f"{m} m", 90, 260, max(500, base - alt - 120), YEL)
        texto(ov, "40 andares", 42, (px0 + px1) / 2, base - 830, WHITE, 255 * ease((p - 0.5) / 0.2))
        mascote(ov, 960, 1580, 0.36, tg, "pensando" if p < 0.6 else "feliz", lt)
    elif cid == "final":
        ondas(d, 1380, tg, alt=1700)
        graos(d, 30, 60, 1420, 1020, 1680, tg, seed=5)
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
