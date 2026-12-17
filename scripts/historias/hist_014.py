"""Historinha hist_014 — "Por que o pneu é preto?" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_014.py hist_014.mp4   (ou PREFIXO --preview)
Tudo desenhado por código. Reaproveita historia.py (legenda, sub, build) e gerador_quiz_v2.py.
Fatos (checados em 17/12/2026):
- Mental Floss: borracha natural é quase branca, assim como os primeiros pneus; sem negro de fumo rodavam ~5.000 milhas
  (~8 mil km); o negro de fumo bloqueia os raios UV que racham a borracha; para economizar, passou a ir só na banda
  de rodagem, criando o pneu de faixa branca.
- Jalopnik: Michelin (por volta de 1917) cita aumento de 10x na resistência ao desgaste; Goodyear: conduz o calor.
- ANSI Blog: primeiros pneus brancos; negro de fumo era caro, usado só na banda (whitewall).
- AutoPapo/Continental: negro de fumo parece fuligem e reforça a borracha.
"""
import math, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, GREEN, ease, back, texto, mascote, fundo, formas

RED = (240, 70, 70)
BRANCO, SUJO, PRETO = (245, 240, 225), (205, 198, 180), (32, 32, 38)
AZUL, AZUL2 = (50, 120, 200), (30, 85, 150)

CENAS = [
    ("gancho", "Sabia que os primeiros pneus de carro eram brancos?", "O pneu já foi branco!"),
    ("latex", "É que a borracha natural, que sai do tronco da seringueira, é bem clarinha, quase branca.", "A borracha é clara"),
    ("gasta", "Só que aqueles pneus gastavam rápido. Duravam uns oito mil quilômetros e já era.", "Gastavam rápido"),
    ("po", "Aí entrou na receita um pó preto bem fininho, parecido com fuligem: o negro de fumo.", "Entra o pó preto"),
    ("forte", "Misturado na borracha, ele deixou o pneu até dez vezes mais resistente ao desgaste.", "Até 10x mais resistente"),
    ("sol", "E ainda protege do sol, que racha a borracha, e ajuda a espalhar o calor.", "Protege do sol"),
    ("faixa", "Como o pó era caro, teve pneu que só ficou preto na parte que toca o chão. Nasceu a famosa faixa branca!", "A faixa branca"),
    ("final", "Quer mais histórias assim? Tão todas no YouTube. Se inscreve no Curioso em 60s!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "latex": 1, "gasta": 2, "po": 3, "forte": 1, "sol": 0, "faixa": 3, "final": 2}


def mix(a, b, q):
    q = max(0, min(1, q))
    return tuple(int(a[i] + (b[i] - a[i]) * q) for i in range(3))


def pneu(d, cx, cy, R, cor, ang, faixa=None, sulcos=True, banda=None):
    """Roda de lado: banda (borda que toca o chão), lateral, aro e raios girando."""
    banda = banda or cor
    borda = mix(banda, (120, 120, 120), 0.35)
    if sulcos:
        for k in range(24):
            a = ang + k * math.tau / 24
            x, y = cx + R * math.cos(a), cy + R * math.sin(a)
            r = R * 0.06
            d.ellipse([x - r, y - r, x + r, y + r], fill=borda + (255,))
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=banda + (255,), outline=borda + (255,), width=max(2, int(R * 0.03)))
    r = R * 0.86
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(faixa or cor) + (255,))
    r = R * 0.58
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 155, 165, 255), outline=(90, 95, 105, 255), width=max(2, int(R * 0.04)))
    for k in range(6):
        a = ang + k * math.tau / 6
        d.line([(cx, cy), (cx + r * 0.95 * math.cos(a), cy + r * 0.95 * math.sin(a))], fill=(225, 228, 235, 255), width=max(3, int(R * 0.07)))
    r = R * 0.14
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=YEL + (255,))


def carro(d, x, y, s, cor, ang, faixa=None, banda=None):
    """Calhambeque; y = linha do chão."""
    f = lambda a, b, c, e: [x + a * s, y + b * s, x + c * s, y + e * s]
    d.rectangle(f(-170, -330, 60, -315), fill=(45, 45, 55, 255))
    for px in (-160, -60, 45):
        d.line([(x + px * s, y - 320 * s), (x + px * s, y - 190 * s)], fill=(45, 45, 55, 255), width=int(9 * s))
    d.rounded_rectangle(f(-200, -200, 80, -80), radius=int(22 * s), fill=AZUL + (255,))
    d.rounded_rectangle(f(60, -180, 230, -80), radius=int(16 * s), fill=AZUL2 + (255,))
    d.rectangle(f(-230, -92, 250, -72), fill=(45, 45, 55, 255))
    d.ellipse(f(215, -170, 260, -125), fill=YEL + (255,))
    for wx in (-135, 155):
        pneu(d, x + wx * s, y - 70 * s, 70 * s, cor, ang, faixa, False, banda)


def rua(d, y, tg, v=400):
    d.rectangle([0, y, W, 1640], fill=(70, 72, 84, 255))
    for k in range(7):
        x = (k * 200 - tg * v) % (W + 200) - 160
        d.rectangle([x, y + 90, x + 110, y + 106], fill=(230, 220, 150, 255))


def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    d.rectangle([0, 0, int(W * tg / total), 14], fill=YEL + (255,))
    p = lt / dur
    cx = W / 2
    if cid == "gancho":
        rua(d, 1300, tg)
        carro(d, 540 - 500 * (1 - ease(p / 0.35)), 1340 + 4 * math.sin(tg * 18), 1.75, BRANCO, tg * 5)
        mascote(ov, 880, 620, 0.7, tg, "pensando", lt)
    elif cid == "latex":
        d.rectangle([0, 1430, W, 1640], fill=(70, 140, 80, 255))
        d.rectangle([200, 560, 440, 1440], fill=(125, 85, 55, 255))
        for k in range(8):
            d.line([(215, 620 + k * 100), (250 + (k % 3) * 20, 660 + k * 100)], fill=(95, 62, 40, 255), width=8)
        for (a, b, r) in ((110, 560, 120), (320, 530, 150), (520, 570, 110)):
            d.ellipse([a - r, b - r * 0.55, a + r, b + r * 0.55], fill=(60, 150, 80, 255))
        e = ease(p / 0.25)
        d.line([(230, 860), (230 + 200 * e, 860 + 110 * e)], fill=BRANCO + (255,), width=16)  # corte no tronco
        d.polygon([(410, 1150), (580, 1150), (555, 1290), (435, 1290)], fill=(170, 120, 70, 255))
        n = ease((p - 0.2) / 0.8)
        d.rectangle([428, 1275 - 100 * n, 562, 1280], fill=BRANCO + (255,))
        for k in range(3):
            q = (tg * 0.9 + k / 3) % 1
            if p > 0.2:
                yy = 975 + 190 * q
                d.ellipse([440, yy - 16, 466, yy + 16], fill=BRANCO + (255,))
        texto(ov, "látex", 64, 800, 1170, BRANCO, 255 * ease((p - 0.3) / 0.2))
        if p > 0.5:
            pneu(d, 810, 870, 170 * back((p - 0.5) / 0.15) + 1, BRANCO, tg * 2)
    elif cid == "gasta":
        rua(d, 1330, tg, 700)
        e = ease(p / 0.8)
        R = 290 - 45 * e
        pneu(d, 420, 1330 - R, R, mix(BRANCO, SUJO, e), tg * 7)
        for k in range(10):  # farelo de borracha
            q = (tg * 1.5 + k / 10) % 1
            x = 400 - 380 * q; y = 1320 - 150 * math.sin(q * math.pi) * (0.4 + (k % 4) / 5)
            d.rectangle([x - 9, y - 6, x + 9, y + 6], fill=BRANCO + (int(255 * (1 - q)),))
        km = int(8000 * ease(p / 0.75))
        d.rounded_rectangle([690, 640, 1030, 830], radius=30, fill=(25, 25, 35, 240), outline=YEL + (255,), width=6)
        texto(ov, f"{km:,}".replace(",", "."), 92, 860, 650, YEL)
        texto(ov, "km", 50, 860, 755, WHITE)
        if p > 0.75:
            texto(ov, "gastou!", 70, 860, 900, RED, 255 * ease((p - 0.75) / 0.1))
        mascote(ov, 880, 1160, 0.6, tg, "pensando", lt)
    elif cid == "po":
        # tigela de borracha clara recebendo pó preto e escurecendo
        e = ease((p - 0.2) / 0.75)
        cor = mix(BRANCO, PRETO, e)
        jx = 650
        d.polygon([(jx, 640), (jx + 210, 560), (jx + 280, 740), (jx + 70, 820)], fill=(190, 195, 205, 255))
        d.polygon([(jx, 640), (jx + 70, 820), (jx + 110, 800), (jx + 45, 625)], fill=PRETO + (255,))
        if p > 0.12:
            for k in range(46):
                q = (tg * 1.1 + k * 0.137) % 1
                x = jx + 30 - 110 * q + 46 * math.sin(k * 2.3) * q
                y = 760 + 350 * q * q + 40 * q
                r = 5 + k % 5
                d.ellipse([x - r, y - r, x + r, y + r], fill=PRETO + (235,))
        d.ellipse([220, 1080, 860, 1240], fill=cor + (255,), outline=(215, 220, 228, 255), width=14)
        d.chord([220, 900, 860, 1480], 0, 180, fill=(215, 220, 228, 255))
        d.ellipse([234, 1094, 846, 1226], fill=cor + (255,))
        for k in range(3):
            a0 = (tg * 160 + k * 120) % 360
            d.arc([330 + k * 40, 1120 + k * 10, 750 - k * 40, 1200 - k * 10], a0, a0 + 80, fill=mix(cor, (150, 150, 150), 0.5) + (255,), width=8)
        texto(ov, "negro de fumo", 62, cx, 1510, WHITE, 255 * ease((p - 0.55) / 0.15))
        mascote(ov, 190, 830, 0.65, tg, "feliz", lt)
    elif cid == "forte":
        for i, (nm, cor, alvo) in enumerate((("sem o pó", BRANCO, 0.1), ("com o pó", PRETO, 1.0))):
            y = 760 + i * 370
            pneu(d, 210, y, 130, cor, tg * 4)
            d.rounded_rectangle([390, y - 20, 1010, y + 60], radius=40, fill=(20, 15, 40, 210))
            q = alvo * ease((p - 0.15) / 0.55)
            d.rounded_rectangle([390, y - 20, 390 + max(80, 620 * q), y + 60], radius=40, fill=(RED if i == 0 else GREEN) + (255,))
            texto(ov, nm, 56, 700, y - 110, WHITE)
        q = back((p - 0.55) / 0.15)
        if p > 0.55:
            texto(ov, "10x", 170 * q + 1, 400, 1330, YEL)
        mascote(ov, 800, 1400, 0.8, tg, "feliz", lt)
    elif cid == "sol":
        sx, sy = 830, 660
        for k in range(12):
            a = tg * 0.6 + k * math.tau / 12
            d.line([(sx + 125 * math.cos(a), sy + 125 * math.sin(a)), (sx + 175 * math.cos(a), sy + 175 * math.sin(a))], fill=YEL + (255,), width=14)
        d.ellipse([sx - 105, sy - 105, sx + 105, sy + 105], fill=YEL + (255,))
        d.rectangle([0, 1450, W, 1640], fill=(70, 72, 84, 255))
        px, py, R = 400, 1210, 240
        pneu(d, px, py, R, PRETO, tg * 1.2)
        ang = math.atan2(sy - py, sx - px)
        g = math.degrees(ang)
        d.arc([px - 300, py - 300, px + 300, py + 300], g - 60, g + 60, fill=(120, 220, 255, 255), width=16)  # escudo
        for k in range(5):
            b = ang + (k - 2) * 0.22
            q = (tg * 0.9 + k * 0.2) % 1
            x1, y1 = px + 315 * math.cos(b), py + 315 * math.sin(b)
            x0, y0 = sx + (k - 2) * 45 - 70, sy + 130 + (k - 2) * 20
            xa, ya = x0 + (x1 - x0) * q, y0 + (y1 - y0) * q
            xb, yb = x0 + (x1 - x0) * min(1, q + 0.25), y0 + (y1 - y0) * min(1, q + 0.25)
            d.line([(xa, ya), (xb, yb)], fill=(255, 150, 60, 255), width=10)
        if p > 0.6:  # calor saindo
            for k in range(3):
                q = (tg * 0.8 + k / 3) % 1
                xx = px - R - 30 - 80 * q
                pts = [(xx + 10 * math.sin(j + tg * 6), py - 70 + k * 10 + j * 18) for j in range(9)]
                d.line(pts, fill=RED + (int(255 * (1 - q)),), width=8)
        mascote(ov, 860, 1270, 0.75, tg, "feliz", lt)
    elif cid == "faixa":
        rua(d, 1330, tg, 350)
        e = ease((p - 0.1) / 0.4)
        pneu(d, 540, 800, 240, BRANCO, tg * 1.5, BRANCO, True, mix(BRANCO, PRETO, e))
        q = ease((p - 0.5) / 0.2)
        if q > 0:
            d.line([(860, 700), (725, 750)], fill=YEL + (int(255 * q),), width=10)
            texto(ov, "faixa", 54, 930, 580, YEL, 255 * q)
            texto(ov, "branca", 54, 930, 640, YEL, 255 * q)
        x = -300 + 840 * ease((p - 0.35) / 0.4)
        if p > 0.35:
            carro(d, x, 1370, 0.75, BRANCO, tg * 6, BRANCO, PRETO)
        mascote(ov, 160, 640, 0.6, tg, "feliz", lt)
    elif cid == "final":
        pneu(d, 230, 1250, 170, PRETO, tg * 2, BRANCO)
        e2 = back((lt - 0.3) / 0.5)
        if e2 > 0:
            bw = 560 * max(0.01, e2)
            d.rounded_rectangle([cx - bw / 2, 560, cx + bw / 2, 700], radius=36, fill=(230, 30, 40, 255))
            if e2 > 0.6:
                d.polygon([(cx - 220, 600), (cx - 220, 660), (cx - 170, 630)], fill=WHITE + (255,))
                texto(ov, "Se inscreve!", 60, cx + 30, 592, WHITE)
            texto(ov, "Curioso em 60s", 64, cx, 740, WHITE)
        mascote(ov, 720, 1180, 1.1, tg, "feliz", lt)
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
