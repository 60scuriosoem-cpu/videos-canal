"""Historinha hist_018 — "Por que o trilho do trem fica em cima de pedras?" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_018.py hist_018.mp4   (ou PREFIXO --preview)
Fatos (checados em 21/12/2026):
- Mental Floss (art. 85234) e Futura Sciences (07/07/2026): o lastro segura os dormentes, espalha a carga,
  drena a água, atrapalha o mato e ajuda a conter a dilatação do aço; pedra com arestas trava, redonda desliza;
  máquinas socadoras recompactam a pedra sob os dormentes.
"""
import math, os, random, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, GREEN, ease, back, texto, mascote, fundo, formas

RED = (240, 70, 70)
ACO = (190, 198, 210)
MAD = (120, 78, 45)
TERRA = (104, 72, 44)
AGUA = (90, 180, 255)
PEDRAS = [(150, 152, 160), (125, 128, 138), (172, 172, 178), (110, 112, 122)]

CENAS = [
    ("gancho", "Por que o trilho do trem fica em cima de pedras? Não é enfeite: sem elas, o trilho sai do lugar!", "Por que tem PEDRA no trilho?"),
    ("peso", "Um trem pesa centenas de toneladas. As pedras espalham esse peso pelo chão, pra via não afundar.", "Elas espalham o peso"),
    ("trava", "E não serve qualquer pedra. As redondas rolam. As quebradas, cheias de pontas, se encaixam e travam tudo.", "Tem que ter pontas"),
    ("calor", "No calor, o aço do trilho estica. As pedras seguram as travessas e ajudam a via a não entortar.", "O aço estica no calor"),
    ("chuva", "Quando chove, a água escorre entre as pedras, e o chão embaixo não vira lama.", "A chuva vai embora"),
    ("mato", "E ainda fica bem mais difícil o mato crescer no caminho do trem.", "Mato não tem vez"),
    ("maquina", "Só que o trem vai mexendo tudo. Aí uma máquina vibra e soca as pedras de volta pro lugar.", "A máquina que soca pedra"),
    ("final", "Agora você nunca mais olha pro trilho do mesmo jeito. Se inscreve no Curioso em 60s, no YouTube!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "peso": 1, "trava": 2, "calor": 2, "chuva": 1, "mato": 3, "maquina": 0, "final": 3}

rnd = random.Random(18)
def _pedra(r):
    n = rnd.randint(5, 7); a0 = rnd.uniform(0, 6.28)
    return [(r * rnd.uniform(0.72, 1.1) * math.cos(a0 + 6.283 * i / n), r * rnd.uniform(0.72, 1.1) * math.sin(a0 + 6.283 * i / n)) for i in range(n)]
LASTRO = []  # (dx, dy, poligono, cor)
for lin in range(5):
    for k in range(30):
        LASTRO.append((-40 + k * 40 + (lin % 2) * 20 + rnd.uniform(-6, 6), 22 + lin * 34 + rnd.uniform(-5, 5), _pedra(26), rnd.choice(PEDRAS)))


def poly(d, x, y, pts, cor, s=1.0, ang=0.0):
    c, sn = math.cos(ang), math.sin(ang)
    d.polygon([(x + s * (px * c - py * sn), y + s * (px * sn + py * c)) for px, py in pts], fill=cor + (255,), outline=(70, 72, 82, 255))


def via(d, y, onda=None, treme=0.0, tg=0.0):
    """y = topo do trilho. Vista de lado: trilho, travessas, pedras, terra."""
    d.rectangle([0, y + 215, W, H], fill=TERRA + (255,))
    for k in range(4):
        d.line([(0, y + 270 + k * 70), (W, y + 270 + k * 70)], fill=(84, 57, 34, 255), width=5)
    for i, (dx, dy, pts, cor) in enumerate(LASTRO):
        j = treme * math.sin(tg * 40 + i * 1.7)
        poly(d, dx + j, y + 48 + dy + treme * 0.6 * math.cos(tg * 37 + i), pts, cor)
    for k in range(8):
        x = 30 + k * 146
        d.rounded_rectangle([x - 40, y + 24, x + 40, y + 78], radius=8, fill=MAD + (255,), outline=(80, 50, 28, 255), width=4)
    pts = [(x, y + 12 + (onda(x) if onda else 0)) for x in range(0, W + 21, 20)]
    d.line(pts, fill=ACO + (255,), width=26, joint="curve")
    d.line([(a, b - 9) for a, b in pts], fill=(235, 240, 248, 255), width=6)


def roda(d, x, y, r, tg, v=6):
    d.ellipse([x - r, y - r, x + r, y + r], fill=(45, 48, 60, 255), outline=ACO + (255,), width=8)
    for k in range(3):
        a = tg * v + k * math.pi / 3
        d.line([(x - r * .75 * math.cos(a), y - r * .75 * math.sin(a)), (x + r * .75 * math.cos(a), y + r * .75 * math.sin(a))], fill=ACO + (255,), width=5)


def trem(ov, x, y, tg, cor=(225, 60, 60)):
    """Locomotiva + vagão; x = frente (direita), y = topo do trilho."""
    d = ImageDraw.Draw(ov)
    b = 3 * math.sin(tg * 18)
    # vagão
    d.rounded_rectangle([x - 960, y - 300 + b, x - 520, y - 50 + b], radius=20, fill=(60, 110, 190, 255), outline=(30, 60, 120, 255), width=6)
    for k in range(4):
        d.line([(x - 870 + k * 90, y - 285 + b), (x - 870 + k * 90, y - 65 + b)], fill=(35, 75, 145, 255), width=8)
    d.rectangle([x - 520, y - 100, x - 470, y - 80], fill=(60, 62, 75, 255))
    # locomotiva
    d.rounded_rectangle([x - 470, y - 260 + b, x, y - 50 + b], radius=34, fill=cor + (255,), outline=(130, 25, 30, 255), width=6)
    d.rounded_rectangle([x - 190, y - 370 + b, x - 30, y - 200 + b], radius=24, fill=cor + (255,), outline=(130, 25, 30, 255), width=6)
    d.rounded_rectangle([x - 150, y - 340 + b, x - 55, y - 245 + b], radius=12, fill=(190, 235, 255, 255))
    d.rectangle([x - 470, y - 130 + b, x - 3, y - 105 + b], fill=YEL + (255,))
    d.ellipse([x - 40, y - 190 + b, x - 6, y - 156 + b], fill=(255, 250, 190, 255))
    for wx in (-400, -290, -170, -70, -890, -790, -680, -590):
        roda(d, x + wx, y - 40, 42, tg)


def seta(d, x, y0, y1, cor, w=16):
    d.line([(x, y0), (x, y1 - 24)], fill=cor + (255,), width=w)
    d.polygon([(x - 30, y1 - 30), (x + 30, y1 - 30), (x, y1 + 8)], fill=cor + (255,))


def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    p = lt / dur
    cx = W / 2
    Y = 1180
    if cid == "gancho":
        via(d, Y, treme=4, tg=tg)
        trem(ov, 420 + 900 * p, Y, tg)
        texto(ov, "?", 200 * back(min(1, lt / 0.5)) + 1, 860, 440, YEL)
        mascote(ov, 200, 640, 0.75, tg, "pensando", lt)
    elif cid == "peso":
        via(d, Y, treme=2, tg=tg)
        trem(ov, 1010, Y, 0.0 if p > .15 else tg)
        n = int(300 * ease(min(1, p / 0.5)))
        texto(ov, f"{n} toneladas", 78, cx, 590, YEL)
        e = ease(max(0, (p - 0.35) / 0.35))
        if e > 0:
            for k in range(7):
                f = k - 3
                x0, x1 = cx + f * 60, cx + f * (60 + 85 * e)
                y0, y1 = Y + 60, Y + 60 + 230 * e
                d.line([(x0, y0), (x1, y1)], fill=YEL + (255,), width=12)
                d.ellipse([x1 - 17, y1 - 17, x1 + 17, y1 + 17], fill=YEL + (255,))
        mascote(ov, 150, 640, 0.6, tg, "normal", lt)
    elif cid == "trava":
        d.rounded_rectangle([60, 560, 510, 1420], radius=36, fill=(20, 18, 40, 200), outline=RED + (255,), width=6)
        d.rounded_rectangle([570, 560, 1020, 1420], radius=36, fill=(20, 18, 40, 200), outline=GREEN + (255,), width=6)
        texto(ov, "redondas", 56, 285, 590, RED); texto(ov, "com pontas", 56, 795, 590, GREEN)
        d.rectangle([90, 1290, 480, 1310], fill=ACO + (255,)); d.rectangle([600, 1290, 990, 1310], fill=ACO + (255,))
        # redondas: pilha que escorre
        ab = 0.5 + 0.5 * math.sin(tg * 2.2 - 1.5)
        rr = 40
        for lin, n in enumerate((4, 3, 2)):
            for k in range(n):
                off = (k - (n - 1) / 2)
                x = 285 + off * (82 + 10 * ab) + (14 * ab if off > 0 else -14 * ab) * lin * 0.6
                yy = 1250 - lin * (70 - 16 * ab)
                d.ellipse([x - rr, yy - rr, x + rr, yy + rr], fill=PEDRAS[(k + lin) % 4] + (255,), outline=(70, 72, 82, 255), width=4)
                a = tg * 3 * (1 if off >= 0 else -1)
                d.line([(x, yy), (x + 28 * math.cos(a), yy + 28 * math.sin(a))], fill=(70, 72, 82, 255), width=5)
        yt = 1050 + 45 * ab
        poly(d, 285, yt - 10, [(-130, -27), (130, -27), (130, 27), (-130, 27)], MAD, 1, 0.22 * math.sin(tg * 2.2))
        # com pontas: travadas
        rs = random.Random(5)
        for lin, n in enumerate((5, 4, 4)):
            for k in range(n):
                off = (k - (n - 1) / 2)
                pts = [(48 * rs.uniform(.8, 1.12) * math.cos(6.283 * i / 6 + lin), 44 * rs.uniform(.8, 1.12) * math.sin(6.283 * i / 6 + lin)) for i in range(6)]
                poly(d, 795 + off * 76, 1250 - lin * 66, pts, PEDRAS[(k + lin * 2) % 4])
        d.rounded_rectangle([665, 1022, 925, 1076], radius=8, fill=MAD + (255,), outline=(80, 50, 28, 255), width=4)
        for bx, lab, c in ((285, "rola!", RED), (795, "trava!", GREEN)):
            texto(ov, lab, 70, bx, 760 + 8 * math.sin(tg * 5), c)
        mascote(ov, cx, 1530, 0.45, tg, "feliz" if p > .5 else "pensando", lt)
    elif cid == "calor":
        a = 26 * ease(min(1, p / 0.4)) * (1 - ease(max(0, (p - 0.55) / 0.25)))
        via(d, Y, onda=lambda x: -a * (0.5 + 0.5 * math.sin(x / 85 + tg * 2)))
        d.ellipse([720, 520, 940, 740], fill=(255, 200, 40, 255))
        for k in range(12):
            an = k * math.pi / 6 + tg * 0.6
            d.line([(830 + 130 * math.cos(an), 630 + 130 * math.sin(an)), (830 + 180 * math.cos(an), 630 + 180 * math.sin(an))], fill=(255, 200, 40, 255), width=14)
        for k in range(5):
            x0 = 150 + k * 190
            d.line([(x0 + 14 * math.sin(yy / 18 + tg * 6), yy) for yy in range(960, 1130, 10)], fill=(255, 130, 60, 210), width=9)
        e = ease(max(0, (p - 0.55) / 0.2))
        if e > 0:
            texto(ov, "seguro!", 84 * e + 1, 300, 850, GREEN)
            for k in range(4):
                d.polygon([(149 + k * 240, Y + 270), (209 + k * 240, Y + 270), (179 + k * 240, Y + 215)], fill=GREEN + (255,))
        else:
            texto(ov, "estica...", 84, 300, 850, (255, 150, 80))
        mascote(ov, 270, 640, 0.65, tg, "feliz" if e > 0 else "pensando", lt)
    elif cid == "chuva":
        via(d, Y)
        for bx, by, s in ((330, 640, 1.1), (760, 590, 1.3)):
            bx += 25 * math.sin(tg * 0.9 + s)
            for ox, oy, r in ((-90, 20, 60), (0, -10, 85), (90, 20, 62)):
                d.ellipse([bx + (ox - r) * s, by + (oy - r) * s, bx + (ox + r) * s, by + (oy + r) * s], fill=(205, 212, 228, 255))
        for k in range(46):
            x = (k * 137) % W; yy = 760 + (tg * 900 + k * 211) % (Y - 770)
            d.line([(x, yy), (x - 6, yy + 38)], fill=AGUA + (230,), width=6)
        for k in range(26):  # água descendo entre as pedras e saindo pelos lados
            f = (tg * 0.8 + k * 0.137) % 1
            x0 = 60 + (k * 83) % 960
            if f < .6:
                x, yy = x0 + 14 * math.sin(f * 20 + k), Y + 50 + 165 * f / .6
            else:
                x, yy = x0 + (1 if x0 > cx else -1) * 700 * (f - .6), Y + 222
            d.ellipse([x - 11, yy - 14, x + 11, yy + 14], fill=AGUA + (255,))
        mascote(ov, 880, 940, 0.6, tg, "feliz", lt)
        texto(ov, "escorre pros lados", 54, cx, Y + 270, WHITE)
    elif cid == "mato":
        via(d, Y)
        for k in range(9):  # mato tenta subir da terra e murcha
            x = 90 + k * 112
            g = max(0, math.sin(tg * 1.8 + k * 0.9)) * 0.55
            yb = Y + 235
            h = 20 + 90 * g
            for s in (-1, 0, 1):
                d.line([(x, yb), (x + s * 26 + 6 * math.sin(tg * 4 + k), yb - h)], fill=(70, 200, 90, 255), width=10)
        for k in range(5):
            x = 130 + k * 205
            r = 26 * back(min(1, max(0, (p - .3 - k * .07) / .15)))
            if r > 2:
                d.line([(x - r, Y + 120 - r), (x + r, Y + 120 + r)], fill=RED + (255,), width=14)
                d.line([(x - r, Y + 120 + r), (x + r, Y + 120 - r)], fill=RED + (255,), width=14)
        trem(ov, -100 + 1500 * p, Y, tg, (60, 170, 110))
        mascote(ov, cx, 640, 0.75, tg, "feliz", lt)
    elif cid == "maquina":
        via(d, Y, treme=7, tg=tg)
        soca = 60 * abs(math.sin(tg * 5))
        mx = 120 + 90 * p
        d.rounded_rectangle([mx, Y - 330, mx + 700, Y - 130], radius=26, fill=(250, 180, 30, 255), outline=(150, 100, 10, 255), width=6)
        d.rounded_rectangle([mx + 520, Y - 470, mx + 690, Y - 300], radius=20, fill=(250, 180, 30, 255), outline=(150, 100, 10, 255), width=6)
        d.rounded_rectangle([mx + 550, Y - 440, mx + 660, Y - 350], radius=10, fill=(190, 235, 255, 255))
        for k in range(6):
            d.polygon([(mx + 30 + k * 80, Y - 150), (mx + 62 + k * 80, Y - 150), (mx + 92 + k * 80, Y - 190), (mx + 60 + k * 80, Y - 190)], fill=(40, 40, 50, 255))
        for wx in (90, 610):
            roda(d, mx + wx, Y - 60, 60, tg, 2)
        for wx in (250, 330, 410, 490):  # hastes que socam
            y1 = Y - 20 + soca + 60
            d.line([(mx + wx, Y - 130), (mx + wx, y1)], fill=(210, 215, 225, 255), width=20)
            d.polygon([(mx + wx - 20, y1 - 10), (mx + wx + 20, y1 - 10), (mx + wx, y1 + 45)], fill=(210, 215, 225, 255))
        for k in range(3):
            r = (tg * 200 + k * 60) % 180
            d.arc([mx + 370 - r - 60, Y + 90 - r, mx + 370 + r + 60, Y + 90 + r], 20, 160, fill=YEL + (int(230 * (1 - r / 180)),), width=8)
        texto(ov, "TRRRRR!", 90, cx + 6 * math.sin(tg * 50), 580, YEL)
        mascote(ov, 960, 640, 0.6, tg, "feliz", lt)
    elif cid == "final":
        via(d, 1330)
        trem(ov, 200 + 1100 * p, 1330, tg)
        e2 = back(min(1, max(0, (lt - 0.3) / 0.5)))
        if e2 > 0:
            bw = 640 * max(0.01, e2)
            d.rounded_rectangle([cx - bw / 2, 520, cx + bw / 2, 670], radius=40, fill=(230, 30, 40, 255))
            if e2 > 0.6:
                d.polygon([(cx - 220, 560), (cx - 220, 630), (cx - 160, 595)], fill=WHITE + (255,))
                texto(ov, "Se inscreve!", 64, cx + 50, 550, WHITE)
            texto(ov, "Curioso em 60s", 64, cx, 695, WHITE)
        mascote(ov, 910, 830, 0.65, tg, "feliz", lt)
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
