"""Historinha hist_002 — "Por que o céu é azul?" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_002.py hist_002.mp4
Tudo desenhado por código. Reaproveita historia.py (legenda, sub, build) e gerador_quiz_v2.py.
"""
import math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, GREEN, font, ease, back, texto, mascote, fundo, formas

RAINBOW = [(230, 40, 40), (255, 140, 0), (255, 220, 0), (60, 200, 80), (40, 120, 255), (60, 60, 200), (150, 60, 220)]
BLUE, RED = (60, 140, 255), (240, 70, 70)

CENAS = [
    ("gancho", "Por que o céu é azul, se a luz do Sol é branca? A resposta é física pura.", "Por que o céu é AZUL?"),
    ("luz", "A luz do Sol parece branca, mas é a mistura de todas as cores do arco-íris.", "Luz branca = todas as cores"),
    ("espalha", "Quando essa luz entra no ar, bate nas moléculas da atmosfera. O azul, de onda mais curta, é espalhado muito mais que o vermelho, e chega aos nossos olhos de todas as direções.", "O ar espalha o AZUL"),
    ("violeta", "E o violeta, que espalha ainda mais? Nossos olhos são bem mais sensíveis ao azul. Por isso a gente vê o céu azul.", "E o violeta?"),
    ("sunset", "No fim da tarde, a luz atravessa muito mais ar. O azul se espalha pelo caminho, e sobram o laranja e o vermelho.", "Pôr do sol: sobra o vermelho"),
    ("lua", "Na Lua não tem atmosfera. Sem ar para espalhar a luz, o céu é preto, mesmo de dia.", "Na Lua: céu preto"),
    ("marte", "E em Marte é o contrário: a poeira deixa o céu amarelado de dia, e o pôr do sol fica azulado.", "Marte: pôr do sol AZUL"),
    ("final", "Mais histórias assim no canal Curioso em 60s, no YouTube. Se inscreve!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 1, "luz": 0, "espalha": 1, "violeta": 0, "sunset": 2, "lua": 0, "marte": 2, "final": 1}

_grad = {}
def ceu(c0, c1, y0=420, y1=1560, key=None):
    """retângulo arredondado com gradiente vertical (o 'quadro' do céu)."""
    k = key or (c0, c1, y0, y1)
    if k not in _grad:
        h = y1 - y0
        t = np.linspace(0, 1, h)[:, None, None]
        arr = (np.array(c0)[None, None, :] * (1 - t) + np.array(c1)[None, None, :] * t).repeat(W - 120, 1)
        im = Image.fromarray(arr.astype(np.uint8), "RGB").convert("RGBA")
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, h - 1], radius=50, fill=255)
        im.putalpha(m); _grad[k] = im
    return _grad[k]

def sol(d, cx, cy, r, t, cor=(255, 225, 90), raios=True):
    if raios:
        for k in range(12):
            a = t * 0.8 + k * math.pi / 6
            d.line([(cx + (r + 18) * math.cos(a), cy + (r + 18) * math.sin(a)),
                    (cx + (r + 60) * math.cos(a), cy + (r + 60) * math.sin(a))], fill=cor + (255,), width=10)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=cor + (255,))

def olho(d, cx, cy, s=1.0):
    d.ellipse([cx - 90 * s, cy - 45 * s, cx + 90 * s, cy + 45 * s], fill=WHITE + (255,), outline=(40, 40, 60, 255), width=5)
    d.ellipse([cx - 32 * s, cy - 32 * s, cx + 32 * s, cy + 32 * s], fill=(70, 130, 220, 255))
    d.ellipse([cx - 14 * s, cy - 14 * s, cx + 14 * s, cy + 14 * s], fill=(10, 10, 20, 255))

def seta(d, x0, y0, x1, y1, cor, w=10):
    d.line([(x0, y0), (x1, y1)], fill=cor + (255,), width=w)
    a = math.atan2(y1 - y0, x1 - x0)
    d.polygon([(x1, y1), (x1 - 34 * math.cos(a - 0.45), y1 - 34 * math.sin(a - 0.45)),
               (x1 - 34 * math.cos(a + 0.45), y1 - 34 * math.sin(a + 0.45))], fill=cor + (255,))

random.seed(7)
MOL = [(random.uniform(160, 920), random.uniform(560, 1150)) for _ in range(14)]
STARS = [(random.uniform(80, 1000), random.uniform(440, 1150), random.uniform(2, 5)) for _ in range(60)]

def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    d.rectangle([0, 0, int(W * tg / total), 14], fill=YEL + (255,))
    p = lt / dur
    if cid == "gancho":
        ov.alpha_composite(ceu((70, 150, 255), (170, 215, 255)), (60, 420)); d = ImageDraw.Draw(ov)
        sol(d, 300, 700, 110, tg)
        for k in range(3):  # nuvens passando
            x = (tg * 60 + k * 380) % 1300 - 200; y = 950 + k * 110
            for dx, r in [(0, 60), (60, 80), (130, 60)]:
                d.ellipse([x + dx - r, y - r, x + dx + r, y + r], fill=(255, 255, 255, 235))
        texto(ov, "?", 230 * back(lt / 0.5) + 1, 760, 560, YEL)
        mascote(ov, 790, 1330, 0.9, tg, "pensando")
    elif cid == "luz":
        sol(d, 190, 900, 95, tg)
        e = ease(p / 0.35)
        d.line([(290, 900), (290 + 230 * e, 900)], fill=WHITE + (255,), width=26)
        d.polygon([(520, 760), (420, 1040), (620, 1040)], fill=(200, 230, 255, 150), outline=WHITE + (255,))
        e2 = ease((p - 0.3) / 0.45)
        if e2 > 0:
            for k, c in enumerate(RAINBOW):
                ang = math.radians(-14 + k * 4.6)
                L = 470 * e2
                d.line([(560, 915 + k * 6), (560 + L * math.cos(ang), 915 + k * 6 + L * math.sin(ang))], fill=c + (255,), width=16)
        texto(ov, "luz branca", 50, 330, 1080, WHITE, 255 * e)
        texto(ov, "7 cores", 60, 860, 1150, YEL, 255 * ease((p - 0.6) / 0.25))
        mascote(ov, 250, 1380, 0.8, tg, "feliz", lt)
    elif cid == "espalha":
        ov.alpha_composite(ceu((40, 100, 220), (120, 180, 250)), (60, 420)); d = ImageDraw.Draw(ov)
        sol(d, 150, 520, 70, tg, raios=False)
        # raio vermelho passa direto
        e = ease(p / 0.4)
        d.line([(200, 560), (200 + 820 * e, 560 + 500 * e)], fill=RED + (230,), width=12)
        for (mx, my) in MOL:
            d.ellipse([mx - 12, my - 12, mx + 12, my + 12], fill=(235, 240, 255, 230))
        # bolinhas azuis espalhando em todas as direções a partir das moléculas
        for i, (mx, my) in enumerate(MOL):
            for k in range(4):
                fase = (tg * 0.9 + i * 0.13 + k * 0.25) % 1.0
                a = i * 1.7 + k * math.pi / 2
                rr = 20 + 140 * fase
                d.ellipse([mx + rr * math.cos(a) - 9, my + rr * math.sin(a) - 9, mx + rr * math.cos(a) + 9, my + rr * math.sin(a) + 9],
                          fill=(20, 60, 200, int(255 * (1 - fase))))
        texto(ov, "azul: espalha MUITO", 50, W / 2, 1170, WHITE, 255 * ease((p - 0.15) / 0.2))
        texto(ov, "vermelho: passa quase direto", 44, W / 2, 1235, (255, 190, 190), 255 * ease((p - 0.3) / 0.2))
        if p > 0.55:  # azul chegando ao olho de todos os lados
            e3 = ease((p - 0.55) / 0.3)
            olho(d, W / 2, 1450, 0.9)
            for k in range(5):
                a = math.radians(200 + k * 35)
                x0, y0 = W / 2 + 330 * math.cos(a), 1450 + 330 * math.sin(a) * 0.4
                x1, y1 = W / 2 + (330 - 220 * e3) * math.cos(a), 1450 + (330 - 220 * e3) * math.sin(a) * 0.4
                seta(d, x0, y0, x1, y1, BLUE, 9)
        else:
            mascote(ov, W / 2, 1440, 0.75, tg, "pensando")
    elif cid == "violeta":
        texto(ov, "o olho humano enxerga melhor:", 48, W / 2, 470, WHITE)
        base = 1330
        for k, (nome, c, alt) in enumerate([("violeta", (150, 60, 220), 0.35), ("azul", BLUE, 0.9)]):
            x = 230 + k * 250
            h = 620 * alt * ease((p - 0.1 - 0.15 * k) / 0.45)
            d.rounded_rectangle([x - 90, base - h, x + 90, base], radius=24, fill=c + (255,))
            texto(ov, nome, 54, x, base + 20, WHITE)
        olho(d, 830, 700, 0.9)
        if p > 0.65:
            texto(ov, "AZUL vence!", 70, 830, 800, YEL, 255 * ease((p - 0.65) / 0.2))
        mascote(ov, 860, 1240, 0.8, tg, "feliz" if p > 0.6 else "pensando", lt)
    elif cid == "sunset":
        e = ease(p / 0.85)
        top = tuple(int(a + (b - a) * e) for a, b in zip((70, 150, 255), (60, 30, 110)))
        bot = tuple(int(a + (b - a) * e) for a, b in zip((170, 215, 255), (255, 120, 40)))
        q = lambda c: tuple(v // 12 * 12 for v in c)  # quantiza p/ cache
        ov.alpha_composite(ceu(q(top), q(bot)), (60, 420)); d = ImageDraw.Draw(ov)
        sy = 640 + 560 * e
        sol(d, 700, sy, 95, tg, cor=(255, int(225 - 110 * e), int(90 - 60 * e)), raios=False)
        d.rectangle([60, 1260, W - 60, 1560], fill=(30, 40, 60, 255))
        # caminho longo da luz pela atmosfera
        if p > 0.35:
            e2 = ease((p - 0.35) / 0.4)
            seta(d, 1000, 1060, 1000 - 760 * e2, 1090, (255, 160, 60), 12)
            texto(ov, "caminho bem mais longo", 46, W / 2, 1300, WHITE, 255 * e2)
        mascote(ov, 200, 1450, 0.7, tg, "feliz", lt)
    elif cid == "lua":
        d.rounded_rectangle([60, 420, W - 60, 1560], radius=50, fill=(5, 5, 12, 255))
        for (x, y, r) in STARS:
            a = int(150 + 100 * math.sin(tg * 3 + x))
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, a))
        sol(d, 820, 560, 70, tg, raios=False, cor=(255, 250, 230))
        cx, cy = 260, 640 + 10 * math.sin(tg)  # Terra azul ao longe
        d.ellipse([cx - 60, cy - 60, cx + 60, cy + 60], fill=BLUE + (255,))
        d.ellipse([cx - 25, cy - 30, cx + 15, cy + 5], fill=(80, 190, 90, 255))
        d.pieslice([-200, 1250, W + 200, 1900], 180, 360, fill=(160, 160, 165, 255))
        for k, (x, r) in enumerate([(250, 50), (600, 35), (850, 60)]):
            d.ellipse([x - r, 1340 - r / 3, x + r, 1340 + r / 3], fill=(120, 120, 128, 255))
        texto(ov, "sem ar = sem azul", 58, W / 2, 1000, YEL, 255 * ease((p - 0.3) / 0.2))
        mascote(ov, 540, 1230, 0.7, tg, "pensando")
    elif cid == "marte":
        e = ease((p - 0.35) / 0.5)
        top = (int(200 - 150 * e), int(160 - 100 * e), int(110 - 30 * e))
        bot = (int(230 - 120 * e), int(190 - 30 * e), int(140 + 60 * e))
        q = lambda c: tuple(max(0, v) // 12 * 12 for v in c)
        ov.alpha_composite(ceu(q(top), q(bot)), (60, 420)); d = ImageDraw.Draw(ov)
        sy = 650 + 500 * ease(p / 0.9)
        if e > 0:
            hal = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dh = ImageDraw.Draw(hal)
            for r in range(220, 90, -26):  # halo azul do pôr do sol marciano
                hl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                ImageDraw.Draw(hl).ellipse([W / 2 - r, sy - r, W / 2 + r, sy + r], fill=(80, 150, 255, int(60 * e)))
                hal.alpha_composite(hl)
            ov.alpha_composite(hal); d = ImageDraw.Draw(ov)
        d.ellipse([W / 2 - 70, sy - 70, W / 2 + 70, sy + 70], fill=(250, 245, 230, 255))
        d.rectangle([60, 1250, W - 60, 1560], fill=(150, 70, 40, 255))
        for k in range(5):
            x = 120 + k * 200; d.ellipse([x, 1300 + (k % 2) * 60, x + 90, 1340 + (k % 2) * 60], fill=(110, 50, 30, 255))
        if e < 0.5:
            texto(ov, "de dia: amarelado", 52, W / 2, 470, (60, 30, 10), 255 * (1 - 2 * e))
        else:
            texto(ov, "pôr do sol: azulado", 52, W / 2, 470, WHITE, 255 * (2 * e - 1))
        mascote(ov, 870, 1410, 0.7, tg, "feliz", lt)
    elif cid == "final":
        ov.alpha_composite(ceu((70, 150, 255), (170, 215, 255)), (60, 420)); d = ImageDraw.Draw(ov)
        sol(d, 230, 620, 90, tg)
        e2 = back((lt - 0.3) / 0.5)
        if e2 > 0:
            cx = W / 2; bw = 560 * max(0.01, e2)
            d.rounded_rectangle([cx - bw / 2, 820, cx + bw / 2, 960], radius=36, fill=(230, 30, 40, 255))
            if e2 > 0.6:
                d.polygon([(cx - 220, 860), (cx - 220, 920), (cx - 170, 890)], fill=WHITE + (255,))
                texto(ov, "Se inscreve!", 60, cx + 30, 852, WHITE)
            texto(ov, "Curioso em 60s", 64, cx, 1000, WHITE)
        mascote(ov, W / 2, 1330, 1.0, tg, "feliz", lt)
    H0.legenda(ov, leg, lt)
    H0.sub(ov, fala, lt, dur)
    texto(ov, "@curiosoem60s.br", 40, W / 2, 1830, (190, 175, 230), 220)
    im.alpha_composite(ov)
    return im.convert("RGB")

if __name__ == "__main__":
    H0.CENAS = CENAS
    H0.frame = frame
    print(f"duração: {H0.build(sys.argv[1]):.1f}s")
