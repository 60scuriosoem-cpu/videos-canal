"""Historinha hist_004 — "Por que a pipoca estoura?" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_004.py hist_004.mp4
Tudo desenhado por código. Reaproveita historia.py (legenda, sub, build) e gerador_quiz_v2.py.
Fatos (Virot & Ponomarenko, J. R. Soc. Interface 2015; Scientific American): água dentro do grão
vira vapor; casca rompe perto de 180 °C (96% dos grãos estouram a 180 °C); pressão ~10 bar;
amido sai como espuma e endurece; o pulo vem de uma "perninha" de amido que bate na panela
como mola (salto em ~20 ms); o "pop" provavelmente vem do vapor de água escapando (hipótese).
"""
import math, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, font, ease, back, texto, mascote, fundo, formas

KERN, KERN2 = (245, 175, 40), (200, 120, 20)
POP = (255, 250, 235)
PAN, PAN2 = (70, 75, 90), (45, 48, 60)
RED, BLUE = (235, 70, 60), (90, 170, 245)
FIRE = [(255, 200, 40), (255, 130, 30), (240, 70, 40)]

CENAS = [
    ("gancho", "Como um grãozinho duro de milho vira pipoca branquinha? A resposta tá escondida lá dentro.", "Por que a pipoca estoura?"),
    ("dentro", "Dentro de cada grão tem amido e um pouquinho de água, presos por uma casca bem dura.", "Água escondida"),
    ("vapor", "Na panela, essa água esquenta e vira vapor. Ele quer sair, mas a casca não deixa.", "A água vira vapor"),
    ("pressao", "A pressão lá dentro sobe até umas dez vezes a do ar que a gente respira.", "Pressão: 10 vezes!"),
    ("crack", "Perto de 180 graus a casca não aguenta e racha. O amido sai inchado, feito espuma, e endurece na hora.", "180 °C: CRACK!"),
    ("pulo", "E o pulo? Uma perninha de amido bate no fundo da panela e funciona como mola. Tudo em dois centésimos de segundo.", "O pulo de mola"),
    ("som", "Já o barulho do pop, dizem os cientistas, deve vir do vapor escapando lá de dentro.", "E o barulho?"),
    ("final", "Quer mais histórias assim? Tão todas no YouTube. Se inscreve no Curioso em 60s!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 1, "dentro": 0, "vapor": 2, "pressao": 1, "crack": 0, "pulo": 2, "som": 1, "final": 0}


def grao(d, cx, cy, s=1.0, ang=0.0, inch=0.0, treme=0.0, t=0.0):
    """grão de milho em forma de gota; inch = inchaço (0..1), treme = tremida."""
    cx += treme * 8 * math.sin(t * 60); cy += treme * 6 * math.cos(t * 47)
    k = 1 + 0.18 * inch
    pts = []
    for i in range(48):
        a = 2 * math.pi * i / 48
        sb = max(0.0, math.sin(a))  # 0 em cima, 1 na ponta de baixo
        x = 95 * s * k * math.cos(a) * (1 - 0.55 * sb)
        y = 120 * s * k * math.sin(a) * (1.25 if sb > 0 else 0.85)
        ca, sa = math.cos(ang), math.sin(ang)
        pts.append((cx + x * ca - y * sa, cy + x * sa + y * ca))
    d.polygon(pts, fill=KERN + (255,), outline=KERN2 + (255,))
    d.ellipse([cx - 40 * s, cy - 80 * s, cx + 10 * s, cy - 40 * s], fill=(255, 220, 120, 200))  # brilho


def pipoca(d, cx, cy, s=1.0, t=0.0, ang=0.0):
    """pipoca estourada: nuvem de bolinhas brancas + pedacinho de casca."""
    blobs = [(0, 0, 70), (-60, -30, 55), (55, -40, 58), (-40, 45, 50), (50, 40, 52), (0, -70, 48), (-75, 20, 40), (80, 5, 42)]
    ca, sa = math.cos(ang), math.sin(ang)
    for bx, by, r in blobs:
        x = cx + (bx * ca - by * sa) * s; y = cy + (bx * sa + by * ca) * s
        d.ellipse([x - r * s, y - r * s, x + r * s, y + r * s], fill=POP + (255,), outline=(225, 215, 190, 255), width=max(1, int(3 * s)))
    x = cx + (10 * ca - 60 * sa) * s; y = cy + (10 * sa + 60 * ca) * s
    d.ellipse([x - 22 * s, y - 14 * s, x + 22 * s, y + 14 * s], fill=KERN + (255,))


def panela(d, y, t, fogo=1.0):
    d.rounded_rectangle([130, y, W - 130, y + 60], radius=20, fill=PAN + (255,))
    d.rectangle([W - 150, y + 10, W - 30, y + 36], fill=PAN2 + (255,))  # cabo
    for k in range(9):  # chamas
        fx = 200 + k * 85
        h = (50 + 25 * math.sin(t * 9 + k * 1.7)) * fogo
        for j, c in enumerate(FIRE):
            hh = h * (1 - j * 0.3); ww = 30 - j * 8
            d.polygon([(fx - ww, y + 140), (fx + ww, y + 140), (fx, y + 140 - hh - 30)], fill=c + (255,))


def seta(d, x0, y0, x1, y1, cor, w=10):
    d.line([(x0, y0), (x1, y1)], fill=cor + (255,), width=w)
    a = math.atan2(y1 - y0, x1 - x0)
    d.polygon([(x1, y1), (x1 - 34 * math.cos(a - 0.45), y1 - 34 * math.sin(a - 0.45)),
               (x1 - 34 * math.cos(a + 0.45), y1 - 34 * math.sin(a + 0.45))], fill=cor + (255,))


def termometro(ov, d, x, y0, y1, frac, val):
    d.rounded_rectangle([x - 26, y0, x + 26, y1], radius=26, fill=(240, 240, 250, 255))
    d.ellipse([x - 48, y1 - 40, x + 48, y1 + 56], fill=RED + (255,))
    top = y1 - (y1 - y0 - 30) * frac
    d.rectangle([x - 12, top, x + 12, y1], fill=RED + (255,))
    texto(ov, val, 54, x, y0 - 80, YEL)


def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    d.rectangle([0, 0, int(W * tg / total), 14], fill=YEL + (255,))
    p = lt / dur
    if cid == "gancho":
        # grão à esquerda vira pipoca à direita (antes/depois) com seta
        grao(d, 280, 900, 1.0 * back(lt / 0.5) + 0.01, ang=0.2 * math.sin(tg * 2))
        texto(ov, "antes", 46, 280, 1090, WHITE)
        e = ease((p - 0.25) / 0.3)
        if e > 0:
            seta(d, 420, 900, 420 + 200 * e, 900, YEL, 14)
        e2 = back((p - 0.45) / 0.3)
        if e2 > 0:
            pipoca(d, 800, 890, 1.1 * e2, tg, 0.1 * math.sin(tg * 3))
            texto(ov, "depois", 46, 800, 1090, WHITE, 255 * min(1, e2))
        mascote(ov, W / 2, 1380, 0.7, tg, "pensando", lt)
    elif cid == "dentro":
        # corte do grão: casca (contorno grosso), amido (bege), gotinhas de água piscando
        cx, cy = W / 2, 980
        e = ease(p / 0.3)
        sc = 0.2 + 0.8 * back(p / 0.3)
        d.ellipse([cx - 300 * sc, cy - 360 * sc, cx + 300 * sc, cy + 360 * sc], fill=KERN2 + (255,))
        d.ellipse([cx - 270 * sc, cy - 330 * sc, cx + 270 * sc, cy + 330 * sc], fill=(250, 235, 200, 255))
        for k in range(14):
            a = k * 2.4; r = 60 + (k * 37) % 220
            gx = cx + r * math.cos(a); gy = cy + r * 1.1 * math.sin(a)
            rr = 14 + 5 * math.sin(tg * 5 + k)
            al = int(255 * ease((p - 0.3 - k * 0.02) / 0.2))
            if al > 0:
                d.ellipse([gx - rr, gy - rr * 1.3, gx + rr, gy + rr], fill=BLUE + (al,))
        e3 = ease((p - 0.45) / 0.2)
        texto(ov, "casca dura", 44, 220, 560, YEL, 255 * e3)
        seta(d, 220, 620, 340, 700, YEL, 8) if e3 > 0.5 else None
        texto(ov, "amido", 44, cx, 1150, (120, 80, 30), 255 * e3)
        texto(ov, "água", 44, 860, 560, BLUE, 255 * e3)
        seta(d, 860, 620, 700, 760, BLUE, 8) if e3 > 0.5 else None
        mascote(ov, 880, 1470, 0.5, tg, "normal", lt)
    elif cid == "vapor":
        panela(d, 1250, tg)
        grao(d, W / 2, 1100, 1.1, treme=0.3 * ease(p / 0.6), t=tg)
        # setinhas de vapor batendo na casca por dentro (círculos que crescem e voltam)
        for k in range(6):
            a = k * math.pi / 3 + tg
            r = 40 + 30 * ((tg * 2 + k / 6) % 1)
            x = W / 2 + r * math.cos(a); y = 1090 + r * math.sin(a)
            d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=(230, 245, 255, 220))
        termometro(ov, d, 170, 620, 1100, ease(p / 0.9) * 0.6, f"{int(20 + 100 * ease(p / 0.9))} °C")
        texto(ov, "vapor quer sair!", 54, 680, 700, WHITE, 255 * ease((p - 0.35) / 0.2))
        mascote(ov, 900, 1500, 0.45, tg, "pensando", lt)
    elif cid == "pressao":
        panela(d, 1300, tg)
        inch = ease(p / 0.9)
        grao(d, 360, 1010, 1.15, inch=inch, treme=0.4 + 0.6 * inch, t=tg)
        # manômetro com ponteiro subindo de 1 a 10
        mx, my, R = 780, 800, 190
        d.ellipse([mx - R, my - R, mx + R, my + R], fill=(240, 240, 250, 255), outline=(60, 60, 70, 255), width=12)
        for i in range(11):
            a = math.radians(225 - 27 * i)
            d.line([(mx + (R - 30) * math.cos(a), my - (R - 30) * math.sin(a)), (mx + (R - 8) * math.cos(a), my - (R - 8) * math.sin(a))],
                   fill=(60, 60, 70, 255), width=6)
        v = 1 + 9 * inch
        a = math.radians(225 - 27 * v)
        d.line([(mx, my), (mx + (R - 45) * math.cos(a), my - (R - 45) * math.sin(a))], fill=RED + (255,), width=12)
        d.ellipse([mx - 18, my - 18, mx + 18, my + 18], fill=(60, 60, 70, 255))
        texto(ov, f"{v:.0f}x", 84, mx, my + R + 20, YEL)
        texto(ov, "o ar normal", 40, mx, my + R + 120, WHITE)
        mascote(ov, 900, 1530, 0.4, tg, "pensando", lt)
    elif cid == "crack":
        panela(d, 1350, tg)
        termometro(ov, d, 150, 600, 1080, 0.6 + 0.4 * ease(p / 0.3), f"{int(120 + 60 * ease(p / 0.3))} °C")
        e = ease((p - 0.3) / 0.3)
        cx, cy = 620, 1050
        if e <= 0:
            grao(d, cx, cy, 1.3, inch=1, treme=1, t=tg)
        else:
            # casca partida em 2 pedaços se afastando + espuma de amido crescendo
            pipoca(d, cx, cy - 20, 0.5 + 1.0 * e, tg)
            off = 120 * e
            d.pieslice([cx - 110 - off, cy + 40, cx + 10 - off, cy + 180], 0, 180, fill=KERN + (255,))
            d.pieslice([cx - 10 + off, cy + 40, cx + 110 + off, cy + 180], 0, 180, fill=KERN + (255,))
            for k in range(10):  # raios do estalo
                a = k * math.pi / 5
                r0 = 200 + 120 * e; r1 = r0 + 60
                d.line([(cx + r0 * math.cos(a), cy + r0 * math.sin(a)), (cx + r1 * math.cos(a), cy + r1 * math.sin(a))],
                       fill=YEL + (int(255 * (1 - e)) if e < 1 else 0,), width=10)
        texto(ov, "CRACK!", 120 * back((p - 0.3) / 0.3) + 1, 620, 560, YEL)
        mascote(ov, 900, 1560, 0.42, tg, "feliz" if e > 0.3 else "normal", lt)
    elif cid == "pulo":
        # câmera lenta: perninha comprime no chão e lança a pipoca girando
        chao_y = 1350
        d.rectangle([90, chao_y, W - 90, chao_y + 50], fill=PAN + (255,))
        q = (p * 1.4) % 1.0
        if q < 0.3:
            sq = ease(q / 0.3)
            cx, cy = 540, chao_y - 170 + 40 * sq
            pipoca(d, cx, cy, 1.0, tg)
            d.rounded_rectangle([cx - 25, cy + 60, cx + 25, chao_y], radius=12, fill=POP + (255,), outline=(220, 210, 180, 255), width=3)
            texto(ov, "comprime…", 50, 600, 1460, WHITE)
        else:
            f = (q - 0.3) / 0.7
            cx = 540 + 260 * f; cy = chao_y - 170 - 600 * (4 * f * (1 - f))
            pipoca(d, cx, cy, 1.0, tg, ang=f * 2 * math.pi)
            texto(ov, "…e PULA!", 60, 600, 1460, YEL)
        texto(ov, "0,02 s", 80, 260, 800, YEL, 255 * ease((p - 0.2) / 0.2))
        texto(ov, "câmera lenta", 36, 260, 900, WHITE, 200)
        mascote(ov, 200, 1560, 0.42, tg, "feliz", lt)
    elif cid == "som":
        cx, cy = W / 2, 1000
        pipoca(d, cx, cy, 1.0, tg)
        for k in range(4):  # ondas sonoras saindo
            r = 160 + ((tg * 260 + k * 110) % 440)
            al = int(255 * max(0, 1 - (r - 160) / 440))
            d.arc([cx - r, cy - r, cx + r, cy + r], 200, 340, fill=YEL + (al,), width=12)
            d.arc([cx - r, cy - r, cx + r, cy + r], 20, 160, fill=YEL + (al,), width=12)
        for k in range(6):  # nuvenzinhas de vapor subindo
            f = (tg * 0.7 + k / 6) % 1
            x = cx - 150 + k * 60 + 20 * math.sin(tg * 3 + k); y = cy - 120 - 300 * f
            r = 20 + 25 * f
            d.ellipse([x - r, y - r, x + r, y + r], fill=(235, 245, 255, int(200 * (1 - f))))
        texto(ov, "POP!", 110 * min(1, 0.8 + 0.2 * abs(math.sin(tg * 6))), cx, 560, WHITE)
        texto(ov, "vapor escapando", 46, cx, 1330, (200, 230, 255), 255 * ease((p - 0.3) / 0.2))
        mascote(ov, 880, 1520, 0.45, tg, "pensando", lt)
    elif cid == "final":
        for k in range(7):  # pipocas pulando ao fundo
            f = (tg * 0.6 + k / 7) % 1
            x = 140 + k * 135; y = 1500 - 500 * (4 * f * (1 - f))
            pipoca(d, x, y, 0.45, tg, ang=f * 6)
        e2 = back((lt - 0.3) / 0.5)
        if e2 > 0:
            cx = W / 2; bw = 560 * max(0.01, e2)
            d.rounded_rectangle([cx - bw / 2, 560, cx + bw / 2, 700], radius=36, fill=(230, 30, 40, 255))
            if e2 > 0.6:
                d.polygon([(cx - 220, 600), (cx - 220, 660), (cx - 170, 630)], fill=WHITE + (255,))
                texto(ov, "Se inscreve!", 60, cx + 30, 592, WHITE)
            texto(ov, "Curioso em 60s", 64, cx, 740, WHITE)
        mascote(ov, W / 2, 1000, 0.8, tg, "feliz", lt)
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
            for frac in (0.25, 0.85):
                frame(cid, fala, leg, 4.0 * frac, 4.0, 10 + i * 4 + frac, 40).save(f"{out}_{i}_{cid}_{int(frac*100)}.png")
    else:
        print(f"duração: {H0.build(sys.argv[1]):.1f}s")
