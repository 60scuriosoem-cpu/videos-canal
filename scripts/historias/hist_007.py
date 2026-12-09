"""Historinha hist_007 — "Por que a cebola faz a gente chorar?" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_007.py hist_007.mp4
Tudo desenhado por código. Reaproveita historia.py (legenda, sub, build) e gerador_quiz_v2.py.
Fatos:
- Library of Congress, Everyday Mysteries "Why does chopping an onion make you cry?": ao cortar, a enzima
  lachrymatory-factor synthase converte os sulfóxidos de aminoácidos da cebola em ácido sulfênico, que vira
  syn-propanetial-S-óxido; ele vai para o ar, chega aos olhos e irrita as glândulas lacrimais -> lágrimas.
- Britannica "Why do onions make you cry?": a cebola é boa em absorver enxofre do solo e usa em aminoácidos;
  o composto é volátil e "sobe da tábua"; truques como fósforo aceso ou comer pão são bem menos eficazes (se é que funcionam).
- Live Science (estudo PNAS 2025): faca afiada e corte calmo espirram menos gotículas; óculos de proteção ajudam.
"""
import math, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, font, ease, back, texto, mascote, fundo, formas

CEB, CEB2, CEB3 = (215, 160, 85), (170, 110, 50), (250, 235, 205)
TABUA, TABUA2 = (190, 140, 90), (150, 105, 65)
GAS = (190, 245, 140)
LAG = (120, 200, 255)
ENX = (255, 220, 40)
LAMINA, CABO = (215, 225, 235), (60, 45, 40)

CENAS = [
    ("gancho", "Você nem tá triste, mas é só cortar uma cebola que as lágrimas aparecem. Por que isso acontece?", "Por que a cebola faz chorar?"),
    ("enxofre", "A cebola puxa enxofre do solo e guarda dentro das células umas substâncias feitas com ele.", "O segredo é o enxofre"),
    ("corte", "Quando a faca passa, as células se rompem e uma enzima se mistura com essas substâncias.", "A faca rompe as células"),
    ("gas", "Dessa mistura nasce um composto que evapora fácil. Ele sobe da tábua direto pro seu rosto.", "Nasce um gás irritante"),
    ("olho", "Quando ele encosta nos olhos, irrita as glândulas lacrimais. E aí vem o choro!", "O olho reage com lágrimas"),
    ("faca", "Um estudo de 2025 mostrou que faca bem afiada e corte com calma espirram menos gotinhas.", "Faca afiada ajuda"),
    ("mito", "E os truques de acender fósforo ou morder pão? Funcionam bem menos, se é que funcionam.", "Mito ou verdade?"),
    ("final", "Quer mais histórias assim? Tão todas no YouTube. Se inscreve no Curioso em 60s!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "enxofre": 3, "corte": 1, "gas": 3, "olho": 2, "faca": 1, "mito": 0, "final": 2}


def cebola(d, cx, cy, r, a=255, cortada=0.0):
    """Cebola inteira (bulbo com camadas e brotinho). cortada>0 abre uma fenda no meio."""
    d.polygon([(cx - 14, cy - r * 1.05), (cx, cy - r * 1.55), (cx + 14, cy - r * 1.05)], fill=(110, 170, 70, a))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=CEB + (a,), outline=CEB2 + (a,), width=6)
    for k in (0.35, 0.65):
        d.arc([cx - r * k, cy - r, cx + r * k, cy + r], 90, 270, fill=CEB2 + (a,), width=4)
        d.arc([cx - r * k, cy - r, cx + r * k, cy + r], 270, 90, fill=CEB2 + (a,), width=4)
    for k in range(5):  # raizinhas
        d.line([(cx - 30 + k * 15, cy + r - 4), (cx - 40 + k * 20, cy + r + 30)], fill=CEB2 + (a,), width=4)
    if cortada > 0:
        g = 40 * cortada
        d.rectangle([cx - g / 2, cy - r - 10, cx + g / 2, cy + r + 10], fill=(0, 0, 0, 0))


def meia_cebola(ov, cx, cy, r):
    """Corte transversal: anéis concêntricos (vista de cima)."""
    d = ImageDraw.Draw(ov)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=CEB3 + (255,), outline=CEB2 + (255,), width=8)
    for k in range(1, 6):
        rr = r * (1 - k * 0.16)
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=(225, 195, 140, 255), width=5)


def tabua(d, y):
    d.rounded_rectangle([90, y, W - 90, y + 70], radius=20, fill=TABUA + (255,), outline=TABUA2 + (255,), width=5)


def faca(d, x, y, ang=0.0, s=1.0):
    """Faca com a lâmina para baixo; (x, y) é a ponta inferior do fio."""
    c, si = math.cos(ang), math.sin(ang)
    def P(px, py):
        return (x + (px * c - py * si) * s, y + (px * si + py * c) * s)
    d.polygon([P(-170, 0), P(150, 0), P(150, -90), P(-120, -70)], fill=LAMINA + (255,), outline=(150, 160, 175, 255))
    d.polygon([P(150, -20), P(330, -20), P(330, -80), P(150, -80)], fill=CABO + (255,))


def gotas_gas(d, n, x0, x1, ybase, ytop, tg, a=230):
    for k in range(n):
        f = (tg * 0.45 + k / n) % 1.0
        x = x0 + (k * 97 % 1000) / 1000 * (x1 - x0) + 30 * math.sin(tg * 2 + k)
        y = ybase - f * (ybase - ytop)
        rr = 10 + 14 * f
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=GAS + (int(a * (1 - 0.6 * f)),))


def olho(d, cx, cy, s=1.0, verm=0.0, a=255):
    rx, ry = 230 * s, 120 * s
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(255, int(255 - 70 * verm), int(255 - 70 * verm), a), outline=(60, 40, 40, a), width=8)
    d.ellipse([cx - 80 * s, cy - 80 * s, cx + 80 * s, cy + 80 * s], fill=(90, 150, 90, a))
    d.ellipse([cx - 38 * s, cy - 38 * s, cx + 38 * s, cy + 38 * s], fill=(20, 20, 20, a))
    d.ellipse([cx + 10 * s, cy - 40 * s, cx + 34 * s, cy - 16 * s], fill=(255, 255, 255, a))
    for k in range(7):  # cílios
        ang = math.pi + (k + 1) * math.pi / 8
        x0, y0 = cx + rx * 0.95 * math.cos(ang), cy + ry * 0.95 * math.sin(ang)
        d.line([(x0, y0), (x0 + 40 * s * math.cos(ang), y0 + 40 * s * math.sin(ang))], fill=(60, 40, 40, a), width=7)


def lagrima(d, x, y, r=22, a=255):
    d.polygon([(x, y - r * 2), (x - r * 0.9, y - r * 0.2), (x + r * 0.9, y - r * 0.2)], fill=LAG + (a,))
    d.ellipse([x - r, y - r, x + r, y + r], fill=LAG + (a,))


def check(d, cx, cy, s, cor=(60, 220, 120)):
    d.line([(cx - 40 * s, cy), (cx - 10 * s, cy + 30 * s), (cx + 45 * s, cy - 35 * s)], fill=cor + (255,), width=int(16 * s))


def xis(d, cx, cy, s, cor=(240, 70, 70)):
    d.line([(cx - 35 * s, cy - 35 * s), (cx + 35 * s, cy + 35 * s)], fill=cor + (255,), width=int(16 * s))
    d.line([(cx - 35 * s, cy + 35 * s), (cx + 35 * s, cy - 35 * s)], fill=cor + (255,), width=int(16 * s))


def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    d.rectangle([0, 0, int(W * tg / total), 14], fill=YEL + (255,))
    p = lt / dur
    if cid == "gancho":
        tabua(d, 1260)
        bob = 10 * math.sin(tg * 3)
        cebola(d, 360, 1100 + bob, 150)
        # mascote chorando ao lado
        mascote(ov, 760, 1060, 0.55, tg, "pensando", lt)
        d = ImageDraw.Draw(ov)
        for k in range(3):
            f = (tg * 0.8 + k / 3) % 1.0
            lagrima(d, 700 + k * 60, 1000 + f * 260, 16, int(255 * (1 - f)))
        q = back((p - 0.35) / 0.3)
        if q > 0:
            texto(ov, "?", 200 * q + 1, W / 2, 620, YEL)
    elif cid == "enxofre":
        # solo embaixo com pontinhos de enxofre subindo pelas raízes até a cebola
        d.rectangle([0, 1350, W, 1720], fill=(110, 80, 55, 255))
        cebola(d, W / 2, 1120, 190)
        for k in range(14):
            f = (tg * 0.5 + k / 14) % 1.0
            x = 220 + (k * 53) % 640
            y = 1680 - f * (1680 - 1330)
            x = x + (W / 2 - x) * f * 0.8
            d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=ENX + (255,))
        e = back((p - 0.35) / 0.3)
        if e > 0:
            d.rounded_rectangle([W / 2 - 230 * e, 760, W / 2 + 230 * e, 870], radius=30, fill=ENX + (240,))
            if e > 0.7:
                texto(ov, "enxofre (S)", 52, W / 2, 782, (60, 40, 10))
        mascote(ov, 900, 1560, 0.38, tg, "pensando", lt)
    elif cid == "corte":
        meia_cebola(ov, W / 2, 1060, 300)
        d = ImageDraw.Draw(ov)
        e = ease(p / 0.6)
        # células (quadradinhos) com bolinhas amarelas e azuis; rompem com o corte
        for i in range(5):
            for j in range(3):
                cx, cy = 300 + i * 120, 960 + j * 110
                aberto = e > (i / 5)
                if not aberto:
                    d.rectangle([cx - 45, cy - 40, cx + 45, cy + 40], outline=CEB2 + (255,), width=5)
                    d.ellipse([cx - 25, cy - 12, cx - 5, cy + 8], fill=ENX + (255,))
                    d.ellipse([cx + 5, cy - 12, cx + 25, cy + 8], fill=(80, 150, 255, 255))
                else:
                    d.line([(cx - 45, cy - 40), (cx - 10, cy - 40)], fill=CEB2 + (255,), width=5)
                    d.line([(cx + 15, cy + 40), (cx + 45, cy + 40)], fill=CEB2 + (255,), width=5)
                    d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=GAS + (255,))
        faca(d, 250 + 600 * e, 760 + 60 * math.sin(tg * 8), 0.0, 0.9)
        texto(ov, "enzima + enxofre", 48, W / 2, 1420, YEL, 255 * ease((p - 0.45) / 0.2))
        mascote(ov, 920, 1600, 0.38, tg, "normal", lt)
    elif cid == "gas":
        tabua(d, 1400)
        meia_cebola(ov, 400, 1340, 130)
        d = ImageDraw.Draw(ov)
        gotas_gas(d, 22, 260, 560, 1300, 620, tg)
        # rosto (círculo) no alto à direita, recebendo o gás
        fx, fy = 780, 700
        d.ellipse([fx - 170, fy - 170, fx + 170, fy + 170], fill=(250, 210, 170, 255))
        d.ellipse([fx - 80, fy - 50, fx - 40, fy - 10], fill=(40, 30, 30, 255))
        d.ellipse([fx + 40, fy - 50, fx + 80, fy - 10], fill=(40, 30, 30, 255))
        d.arc([fx - 60, fy + 40, fx + 60, fy + 100], 200, 340, fill=(120, 60, 50, 255), width=8)
        # seta do gás até o rosto
        e = ease((p - 0.2) / 0.4)
        if e > 0:
            x0, y0, x1, y1 = 520, 900, 520 + (620 - 520) * e, 900 - (900 - 780) * e
            d.line([(x0, y0), (x1, y1)], fill=WHITE + (255,), width=10)
        texto(ov, "evapora fácil", 50, 420, 1520, GAS, 255 * ease((p - 0.1) / 0.2))
        mascote(ov, 900, 1250, 0.34, tg, "pensando", lt)
    elif cid == "olho":
        e = ease(p / 0.7)
        olho(d, W / 2, 900, 1.3, verm=e)
        gotas_gas(d, 10, 200, 880, 1250, 820, tg, a=170)
        for k in range(4):
            if e > 0.3:
                f = (tg * 0.9 + k / 4) % 1.0
                lagrima(d, W / 2 + 200 + k * 25, 1010 + f * 420, 22, int(255 * (1 - f * 0.7)))
                lagrima(d, W / 2 - 220 - k * 20, 1010 + ((f + 0.5) % 1.0) * 420, 20, int(255 * (1 - f * 0.7)))
        texto(ov, "glândula lacrimal", 50, W / 2, 640, YEL, 255 * ease((p - 0.3) / 0.2))
        mascote(ov, 900, 1600, 0.36, tg, "normal", lt)
    elif cid == "faca":
        # duas facas: cega (esquerda, espirrando muitas gotinhas) e afiada (direita, poucas)
        tabua(d, 1250)
        for lado, n, ok in ((-1, 20, False), (1, 4, True)):
            cx = W / 2 + lado * 240
            cebola(d, cx, 1140, 100)
            faca(d, cx - 40, 1050 + 40 * math.sin(tg * (9 if not ok else 4)), 0.0, 0.55)
            for k in range(n):
                ang = -math.pi / 2 + (k / max(1, n - 1) - 0.5) * 2.2
                f = (tg * 0.9 + k * 0.13) % 1.0
                rr = 60 + 200 * f
                d.ellipse([cx + rr * math.cos(ang) - 9, 1080 + rr * math.sin(ang) - 9,
                           cx + rr * math.cos(ang) + 9, 1080 + rr * math.sin(ang) + 9], fill=GAS + (int(230 * (1 - f)),))
            if p > 0.35:
                (check if ok else xis)(d, cx, 1420, 1.3)
        texto(ov, "cega", 46, W / 2 - 240, 1500, (255, 140, 140), 255 * ease((p - 0.35) / 0.2))
        texto(ov, "afiada", 46, W / 2 + 240, 1500, (140, 255, 170), 255 * ease((p - 0.35) / 0.2))
        texto(ov, "estudo de 2025", 42, W / 2, 1590, WHITE, 255 * ease((p - 0.55) / 0.2))
    elif cid == "mito":
        # fósforo aceso (esquerda) e pão (direita), com "?" e depois um X fraco
        mx = 330
        d.rectangle([mx - 10, 900, mx + 10, 1200], fill=(235, 200, 150, 255))
        fl = 30 + 8 * math.sin(tg * 12)
        d.ellipse([mx - 22, 860 - fl, mx + 22, 905], fill=(255, 150, 40, 255))
        d.ellipse([mx - 11, 875 - fl * 0.6, mx + 11, 905], fill=(255, 230, 120, 255))
        bx = 760
        d.rounded_rectangle([bx - 150, 960, bx + 150, 1180], radius=60, fill=(225, 170, 100, 255), outline=(170, 115, 60, 255), width=6)
        d.rounded_rectangle([bx - 125, 990, bx + 125, 1160], radius=50, fill=(250, 230, 190, 255))
        q = back((p - 0.15) / 0.3)
        if q > 0:
            texto(ov, "?", 140 * q + 1, W / 2, 700, YEL)
        if p > 0.5:
            xis(d, mx, 1300, 1.0); xis(d, bx, 1300, 1.0)
            texto(ov, "quase não funcionam", 46, W / 2, 1400, WHITE, 255 * ease((p - 0.5) / 0.2))
        mascote(ov, W / 2, 1620, 0.36, tg, "pensando" if p < 0.5 else "feliz", lt)
    elif cid == "final":
        tabua(d, 1450)
        cebola(d, 300, 1340, 90)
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
