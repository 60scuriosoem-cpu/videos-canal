"""Historinha hist_021 — "Por que a maçã cortada fica marrom?" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_021.py hist_021.mp4   (ou PREFIXO --preview)
Fatos (checados em 25/12/2026, Itatiaia/UAI/Revista Oeste/Correio Braziliense):
- ao cortar, as células se rompem; a enzima polifenol oxidase reage com o oxigênio do ar e com compostos fenólicos
  da fruta, formando pigmentos marrons (oxidação/escurecimento enzimático) — acontece também com banana e batata;
- maçã escurecida não significa que estragou;
- limão (ácido + vitamina C) retarda o escurecimento; diminuir o contato com o ar (pote fechado) também ajuda.
"""
import math, os, random, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, GREEN, ease, back, texto, mascote, fundo, formas

RED = (220, 40, 50)
CREME = (250, 236, 190)
MARROM = (150, 95, 45)
LIMAO = (200, 230, 60)
O2C = (120, 200, 255)

CENAS = [
    ("gancho", "Por que a maçã cortada fica marrom tão rápido? Em poucos minutos, a fatia muda de cor!", "Por que a maçã fica marrom?"),
    ("corte", "Quando a faca corta a maçã, ela rompe as células da fruta. O que estava separado lá dentro se mistura.", "A faca rompe as células"),
    ("oxigenio", "Aí entra o ar. Uma enzima da própria maçã encontra o oxigênio e reage com substâncias da fruta.", "Enzima + oxigênio"),
    ("marrom", "Essa reação forma pigmentos marrons. É a oxidação, que também escurece a banana e a batata.", "Oxidação!"),
    ("estragou", "Mas calma: maçã marrom não quer dizer maçã estragada. Muda a cor, e um pouco o sabor.", "Não estragou!"),
    ("limao", "O truque é o limão: o ácido e a vitamina C atrapalham a reação, e a fatia demora mais pra escurecer.", "Truque do limão"),
    ("pote", "Outro jeito é tirar o ar do caminho: guardar as fatias num pote bem fechado.", "Menos ar, menos marrom"),
    ("final", "Agora você sabe por que a maçã escurece. Se inscreve no Curioso em 60s, no YouTube!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "corte": 1, "oxigenio": 2, "marrom": 3, "estragou": 1, "limao": 2, "pote": 1, "final": 0}

rnd = random.Random(21)
O2 = [(rnd.uniform(0, 1), rnd.uniform(-1, 1), rnd.uniform(0.7, 1.3)) for _ in range(14)]


def mix(a, b, f):
    f = max(0.0, min(1.0, f))
    return tuple(int(a[i] + (b[i] - a[i]) * f) for i in range(3))


def maca_inteira(d, cx, cy, s=1.0):
    r = 150 * s
    d.ellipse([cx - r - 20 * s, cy - r, cx + 10 * s, cy + r], fill=RED + (255,))
    d.ellipse([cx - 10 * s, cy - r, cx + r + 20 * s, cy + r], fill=RED + (255,))
    d.ellipse([cx - r * 0.6, cy - r * 0.6, cx - r * 0.2, cy - r * 0.2], fill=(255, 140, 140, 160))
    d.line([(cx, cy - r + 10 * s), (cx + 10 * s, cy - r - 50 * s)], fill=(110, 70, 30, 255), width=int(12 * s))
    d.ellipse([cx + 15 * s, cy - r - 55 * s, cx + 95 * s, cy - r - 15 * s], fill=(70, 170, 70, 255))


def meia_maca(d, cx, cy, s=1.0, escuro=0.0, manchas=0.0):
    """meia maçã vista de frente (corte); escuro 0..1 escurece a polpa."""
    r = 170 * s
    d.ellipse([cx - r - 25 * s, cy - r, cx + 15 * s, cy + r], fill=RED + (255,))
    d.ellipse([cx - 15 * s, cy - r, cx + r + 25 * s, cy + r], fill=RED + (255,))
    pol = mix(CREME, MARROM, escuro)
    m = 16 * s
    d.ellipse([cx - r - 25 * s + m, cy - r + m, cx + 15 * s - m * 0.2, cy + r - m], fill=pol + (255,))
    d.ellipse([cx - 15 * s + m * 0.2, cy - r + m, cx + r + 25 * s - m, cy + r - m], fill=pol + (255,))
    if manchas > 0:
        for k in range(7):
            a = k * 0.9
            x = cx + math.cos(a) * r * 0.55
            y = cy + math.sin(a) * r * 0.55
            rr = 30 * s * manchas
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=mix(pol, MARROM, 0.7) + (200,))
    # miolo e sementes
    d.ellipse([cx - 45 * s, cy - 60 * s, cx + 45 * s, cy + 60 * s], outline=mix((230, 210, 150), MARROM, escuro) + (255,), width=int(6 * s))
    for dx, dy in ((-15, -20), (15, -20), (0, 25)):
        d.ellipse([cx + (dx - 9) * s, cy + (dy - 14) * s, cx + (dx + 9) * s, cy + (dy + 14) * s], fill=(70, 40, 20, 255))
    d.line([(cx, cy - r + 5 * s), (cx + 8 * s, cy - r - 45 * s)], fill=(110, 70, 30, 255), width=int(12 * s))


def o2(d, x, y, a=255, s=1.0):
    r = 22 * s
    d.ellipse([x - 2 * r, y - r, x, y + r], fill=O2C + (a,))
    d.ellipse([x, y - r, x + 2 * r, y + r], fill=O2C + (a,))


def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    p = lt / dur
    cx = W / 2
    if cid == "gancho":
        meia_maca(d, 330, 1050, 0.85, 0.0)
        meia_maca(d, 760, 1050, 0.85, 0.75 * ease(min(1, p / 0.8)))
        texto(ov, "agora", 52, 330, 1250, WHITE)
        texto(ov, "minutos depois", 52, 760, 1250, YEL)
        d.line([(500, 1050), (580, 1050)], fill=YEL + (255,), width=12)
        d.polygon([(580, 1025), (580, 1075), (615, 1050)], fill=YEL + (255,))
        texto(ov, "?", 170 * back(min(1, lt / 0.5)) + 1, cx, 640, YEL)
        mascote(ov, 880, 1520, 0.45, tg, "pensando", lt)
    elif cid == "corte":
        maca_inteira(d, cx, 1020, 1.25)
        e = ease(min(1, p / 0.55))
        fy = 700 + 520 * e
        # faca
        d.polygon([(cx - 30, fy - 260), (cx + 30, fy - 260), (cx + 18, fy), (cx - 6, fy + 30)], fill=(220, 225, 235, 255))
        d.rounded_rectangle([cx - 34, fy - 420, cx + 34, fy - 250], radius=14, fill=(90, 60, 40, 255))
        if p > 0.5:
            # células se rompendo (hexágonos que se abrem)
            f = ease(min(1, (p - 0.5) / 0.35))
            for k in range(6):
                x = 220 + k * 130
                y = 1330 + 18 * math.sin(k)
                rr = 42
                pts = [(x + rr * math.cos(a * math.pi / 3), y + rr * math.sin(a * math.pi / 3)) for a in range(6)]
                d.polygon(pts, outline=(255, 255, 255, 230), width=5)
                for j in range(3):
                    a = j * 2.1 + k
                    px, py = x + math.cos(a) * 60 * f, y + math.sin(a) * 60 * f
                    d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=(255, 220, 120, int(230 * f)))
            texto(ov, "células rompidas", 54, cx, 1420, YEL)
        mascote(ov, 900, 1560, 0.42, tg, "normal", lt)
    elif cid == "oxigenio":
        meia_maca(d, cx, 1120, 1.1, 0.15 * p)
        for k, (b0, bx, bs) in enumerate(O2):
            f = (b0 + tg * 0.35 * bs) % 1
            x = cx + bx * 420 * (1 - f * 0.6)
            y = 580 + f * 420
            o2(d, x, y, int(255 * min(1, (1 - f) * 4)), 0.8)
        texto(ov, "O2 do ar", 70, cx, 420, O2C)
        e = back(min(1, max(0, (p - 0.3) / 0.3)))
        if e > 0:
            # "enzima" como tesourinha/pacman reagindo
            ex, ey = cx + 250, 1380
            d.pieslice([ex - 60 * e, ey - 60 * e, ex + 60 * e, ey + 60 * e], 30 + 25 * math.sin(tg * 8), 330 - 25 * math.sin(tg * 8), fill=GREEN + (255,))
            texto(ov, "enzima", 50 * e + 1, ex, ey + 70, GREEN)
        mascote(ov, 190, 1560, 0.42, tg, "pensando", lt)
    elif cid == "marrom":
        esc = ease(min(1, p / 0.7))
        meia_maca(d, cx, 1000, 1.15, 0.8 * esc, esc)
        # barra de cor
        x0, x1, y = 160, 920, 1320
        for k in range(40):
            f = k / 39
            c = mix(CREME, MARROM, f)
            d.rectangle([x0 + (x1 - x0) * f, y, x0 + (x1 - x0) * (f + 1 / 39) + 1, y + 50], fill=c + (255,))
        xm = x0 + (x1 - x0) * esc
        d.polygon([(xm - 22, y - 34), (xm + 22, y - 34), (xm, y - 4)], fill=YEL + (255,))
        texto(ov, "também: banana e batata", 50, cx, 1400, WHITE)
        mascote(ov, 900, 1560, 0.42, tg, "pensando", lt)
    elif cid == "estragou":
        meia_maca(d, 380, 1050, 0.95, 0.7)
        e = back(min(1, max(0, (p - 0.2) / 0.3)))
        if e > 0:
            # selo verde de "ok"
            d.ellipse([720 - 130 * e, 1000 - 130 * e, 720 + 130 * e, 1000 + 130 * e], fill=GREEN + (255,))
            d.line([(660, 1000), (705, 1050), (790, 945)], fill=WHITE + (255,), width=int(22 * e) + 1)
            texto(ov, "pode comer", 56 * e + 1, 720, 1160, GREEN)
        texto(ov, "só muda a cor", 56, 380, 1290, YEL)
        mascote(ov, 870, 1540, 0.45, tg, "feliz", lt)
    elif cid == "limao":
        f = ease(min(1, p / 0.6))
        meia_maca(d, 330, 1130, 0.85, 0.0 + 0.1 * p)
        meia_maca(d, 780, 1130, 0.85, 0.65 * f)
        texto(ov, "com limão", 50, 330, 1320, LIMAO)
        texto(ov, "sem limão", 50, 780, 1320, (230, 170, 120))
        # limão espremendo gotas
        lx, ly = 330, 620
        d.ellipse([lx - 110, ly - 70, lx + 110, ly + 70], fill=LIMAO + (255,))
        d.ellipse([lx - 70, ly - 40, lx - 20, ly - 10], fill=(240, 255, 170, 200))
        for k in range(5):
            g = (tg * 1.2 + k / 5) % 1
            gy = ly + 80 + g * 300
            gx = lx - 40 + k * 20
            d.ellipse([gx - 10, gy - 14, gx + 10, gy + 14], fill=(240, 255, 150, int(240 * (1 - g))))
        texto(ov, "ácido + vitamina C", 48, 760, 600, WHITE)
        mascote(ov, 930, 1560, 0.4, tg, "feliz", lt)
    elif cid == "pote":
        e = ease(min(1, p / 0.5))
        # pote
        px, py = cx, 1120
        d.rounded_rectangle([px - 300, py - 200, px + 300, py + 230], radius=50, fill=(220, 240, 255, 90), outline=(220, 240, 255, 255), width=8)
        for k in range(3):
            meia_maca(d, px - 170 + k * 170, py + 40, 0.42, 0.05)
        # tampa descendo
        ty = py - 520 + 300 * e
        d.rounded_rectangle([px - 320, ty, px + 320, ty + 60], radius=20, fill=(80, 160, 230, 255))
        # O2 batendo na tampa e voltando
        for k in range(6):
            f = (tg * 0.5 + k / 6) % 1
            x = 180 + k * 150
            y = 520 + 200 * math.sin(f * math.pi) * (1 if e < 0.95 else 0.6)
            o2(d, x, y, 200, 0.6)
        if e > 0.95:
            texto(ov, "ar fica de fora", 54, cx, 1400, YEL)
        mascote(ov, 900, 1580, 0.4, tg, "feliz" if e > 0.95 else "normal", lt)
    elif cid == "final":
        meia_maca(d, 250, 1430, 0.6, 0.0)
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
