"""Historinha hist_011 — "Por que o micro-ondas esquenta a comida?" (Percy Spencer) — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_011.py hist_011.mp4   (ou PREFIXO --preview)
Tudo desenhado por código. Reaproveita historia.py (legenda, sub, build) e gerador_quiz_v2.py.
Fatos (checados em 12/12/2026):
- History.com: em 1945 Spencer notou que uma barra de chocolate no bolso derreteu ao testar um magnetron ativo;
  testou pipoca (estourou) e um ovo (a casca estourou); em 1947 a Raytheon lançou o primeiro forno comercial,
  o Radarange, "nearly six feet tall and weighing 750 pounds" (~1,8 m, ~340 kg).
- Lemelson-MIT: magnetron = válvula que gera micro-ondas; Radarange de 1947, ~6 pés, ~750 libras.
- APS News: o ovo explodiu e sujou o rosto de um colega; patente pedida em 08/10/1945.
- Funcionamento (física básica): as micro-ondas fazem as moléculas de água girarem/agitarem; o atrito vira calor.
"""
import math, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, GREEN, font, ease, back, texto, mascote, fundo, formas

RED = (240, 70, 70)
CHOC, CHOC2 = (120, 70, 40), (90, 50, 28)
METAL, METAL2 = (190, 195, 210), (120, 125, 140)
ONDA = (120, 220, 255)

CENAS = [
    ("gancho", "Você aperta um botão e, em poucos minutos, a comida tá quente. Mas de onde vem esse calor?", "Por que o micro-ondas esquenta?"),
    ("radar", "Em mil novecentos e quarenta e cinco, o engenheiro Percy Spencer trabalhava com radares nos Estados Unidos.", "1945: Percy Spencer"),
    ("choco", "Perto de um magnetron, a peça que cria as micro-ondas, ele viu que o chocolate no bolso tinha derretido!", "O chocolate derreteu!"),
    ("pipoca", "Curioso, ele colocou milho de pipoca perto do aparelho. E o milho começou a estourar!", "Teste 1: pipoca"),
    ("ovo", "Depois testou um ovo. Ele explodiu e sujou a cara de um colega!", "Teste 2: o ovo explodiu"),
    ("agua", "O segredo: as micro-ondas fazem as moléculas de água da comida girarem sem parar. Esse agito vira calor.", "A água se agita e esquenta"),
    ("radarange", "Em mil novecentos e quarenta e sete saiu o primeiro forno, o Radarange. Tinha quase um metro e oitenta e uns trezentos e quarenta quilos!", "O 1º forno: gigante!"),
    ("final", "Quer mais histórias assim? Tão todas no YouTube. Se inscreve no Curioso em 60s!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "radar": 3, "choco": 1, "pipoca": 2, "ovo": 0, "agua": 3, "radarange": 1, "final": 2}


def microondas(d, x0, y0, w, h, tg, luz=True, prato=True):
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=30, fill=METAL + (255,), outline=METAL2 + (255,), width=8)
    jw = w * 0.68
    d.rounded_rectangle([x0 + 30, y0 + 30, x0 + jw, y0 + h - 30], radius=20, fill=((255, 220, 120) if luz else (40, 40, 50)) + (255,))
    if prato:
        cx, cy = x0 + 30 + (jw - 30) / 2, y0 + h - 80
        d.ellipse([cx - 120, cy - 22, cx + 120, cy + 22], fill=(230, 230, 235, 255))
        dx = 60 * math.cos(tg * 2)
        d.rounded_rectangle([cx - 60 + dx * 0.3, cy - 80, cx + 60 + dx * 0.3, cy - 10], radius=18, fill=(230, 120, 60, 255))
    for k in range(3):
        d.ellipse([x0 + jw + 40, y0 + 50 + k * 70, x0 + jw + 90, y0 + 100 + k * 70], fill=METAL2 + (255,))
    d.rounded_rectangle([x0 + jw + 30, y0 + h - 110, x0 + w - 30, y0 + h - 50], radius=10, fill=(30, 30, 40, 255))


def ondas(d, x, y, tg, n=4, dirx=1, a=255, cor=ONDA):
    for k in range(n):
        r = ((tg * 160 + k * 70) % 280) + 20
        al = int(a * max(0, 1 - r / 300))
        d.arc([x - r, y - r, x + r, y + r], -40 if dirx > 0 else 140, 40 if dirx > 0 else 220, fill=cor + (al,), width=10)


def pessoa(d, x, y, s=1.0, a=255, cor=(40, 60, 120)):
    d.ellipse([x - 22 * s, y - 120 * s, x + 22 * s, y - 76 * s], fill=(240, 200, 160, a))
    d.rounded_rectangle([x - 26 * s, y - 76 * s, x + 26 * s, y - 20 * s], radius=int(12 * s), fill=cor + (a,))
    d.rectangle([x - 22 * s, y - 20 * s, x - 6 * s, y], fill=(30, 30, 40, a))
    d.rectangle([x + 6 * s, y - 20 * s, x + 22 * s, y], fill=(30, 30, 40, a))


def magnetron(d, x, y, s=1.0):
    d.rounded_rectangle([x - 90 * s, y - 70 * s, x + 90 * s, y + 70 * s], radius=int(16 * s), fill=(150, 90, 60, 255), outline=(90, 50, 30, 255), width=6)
    for k in range(5):
        d.line([(x - 70 * s + k * 35 * s, y - 70 * s), (x - 70 * s + k * 35 * s, y - 100 * s)], fill=(200, 140, 90, 255), width=int(12 * s))
    d.ellipse([x - 30 * s, y - 30 * s, x + 30 * s, y + 30 * s], fill=(255, 200, 80, 255))


def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    d.rectangle([0, 0, int(W * tg / total), 14], fill=YEL + (255,))
    p = lt / dur
    cx = W / 2
    if cid == "gancho":
        microondas(d, 140, 640, 800, 520, tg)
        # vapor subindo
        for k in range(4):
            yy = 600 - ((tg * 120 + k * 60) % 200)
            xx = 380 + k * 40 + 15 * math.sin(tg * 3 + k)
            d.ellipse([xx - 20, yy - 20, xx + 20, yy + 20], fill=(255, 255, 255, int(150 * ease(p / 0.3))))
        seg = max(0, 2 - int(p * 2.2))
        d.text((140 + 800 * 0.68 + 30 + 80, 640 + 520 - 105), f"0:{seg:02d}", font=font(40), fill=GREEN + (255,), anchor="ma")
        texto(ov, "?", 160 * back((p - 0.5) / 0.3) + 1, 860, 1240, YEL, 255 * ease((p - 0.5) / 0.2))
        mascote(ov, 220, 1420, 0.42, tg, "pensando", lt)
    elif cid == "radar":
        # antena de radar girando com ondas + engenheiro
        ax, ay = 700, 900
        d.rectangle([ax - 20, ay, ax + 20, 1400], fill=METAL2 + (255,))
        ang = math.sin(tg * 1.5) * 0.6
        pts = [(ax + 220 * math.cos(ang + a) * (1 if a == 0 else 1), ay - 40 + 140 * math.sin(a)) for a in (-1.1, 0, 1.1)]
        d.chord([ax - 220, ay - 200, ax + 220, ay + 120], 180 + 40 * math.sin(tg * 1.5), 360 + 40 * math.sin(tg * 1.5), fill=METAL + (255,), outline=METAL2 + (255,), width=6)
        ondas(d, ax, ay - 120, tg, 4, 1)
        d.rectangle([0, 1400, W, 1430], fill=(255, 255, 255, 120))
        pessoa(d, 300, 1400, 3.0)
        q = back((p - 0.2) / 0.3)
        if q > 0:
            d.rounded_rectangle([560, 1200, 940, 1320], radius=30, fill=YEL + (240,))
            texto(ov, "1945", 80 * q + 1, 750, 1216, (40, 30, 10))
        texto(ov, "radares", 54, W / 2, 1480, WHITE, 255 * ease((p - 0.5) / 0.2))
    elif cid == "choco":
        magnetron(d, 260, 900, 1.3)
        ondas(d, 380, 900, tg, 4, 1)
        texto(ov, "magnetron", 46, 260, 1030, (255, 220, 180), 255 * ease(p / 0.2))
        # bolso com chocolate derretendo
        bx, by = 760, 760
        d.rounded_rectangle([bx - 170, by, bx + 170, by + 380], radius=30, fill=(60, 80, 140, 255), outline=(40, 55, 100, 255), width=6)
        m = ease((p - 0.25) / 0.5)
        d.rounded_rectangle([bx - 90, by - 120 + 60 * m, bx + 90, by + 80], radius=14, fill=CHOC + (255,))
        for k in range(3):
            if m > 0:
                yy = by + 80 + 220 * m * (0.6 + 0.2 * k)
                xx = bx - 60 + k * 60
                d.line([(xx, by + 60), (xx, yy)], fill=CHOC2 + (255,), width=26)
                d.ellipse([xx - 18, yy - 18, xx + 18, yy + 18], fill=CHOC2 + (255,))
        texto(ov, "derretendo!", 56, bx, 1210, YEL, 255 * ease((p - 0.5) / 0.2))
        mascote(ov, 200, 1480, 0.36, tg, "feliz", lt)
    elif cid == "pipoca":
        magnetron(d, 220, 1250, 1.1)
        ondas(d, 330, 1250, tg, 4, 1)
        d.polygon([(560, 1100), (900, 1100), (860, 1480), (600, 1480)], fill=(240, 60, 60, 255))
        for k in range(4):
            d.rectangle([590 + k * 75, 1100, 620 + k * 75, 1480], fill=(255, 255, 255, 255))
        e = ease((p - 0.2) / 0.6)
        for k in range(14):
            st = (k * 0.07)
            q = max(0, min(1, (e - st) / 0.3))
            if q <= 0:
                continue
            ang = -math.pi / 2 + (k % 7 - 3) * 0.28
            r = 420 * q
            x = 730 + r * math.cos(ang) * 0.9
            y = 1100 + r * math.sin(ang) + 500 * q * q * 0.4
            d.ellipse([x - 34, y - 28, x + 34, y + 28], fill=(255, 245, 200, 255), outline=(240, 200, 120, 255), width=4)
        texto(ov, "POP! POP!", 70, 730, 520 + 600, YEL, 255 * ease((p - 0.35) / 0.2)) if False else texto(ov, "POP! POP!", 70, 300, 900, YEL, 255 * ease((p - 0.35) / 0.2))
    elif cid == "ovo":
        magnetron(d, 220, 1150, 1.1)
        ondas(d, 330, 1150, tg, 4, 1)
        ex, ey = 640, 1100
        boom = p > 0.5
        if not boom:
            tr = 8 * math.sin(tg * 30) * ease(p / 0.5)
            d.ellipse([ex - 90 + tr, ey - 120, ex + 90 + tr, ey + 110], fill=(250, 245, 235, 255), outline=(220, 210, 190, 255), width=4)
        else:
            q = ease((p - 0.5) / 0.25)
            for k in range(12):
                a = k * math.pi / 6
                r = 60 + 300 * q
                x, y = ex + r * math.cos(a), ey + r * math.sin(a) * 0.8
                cor = (255, 200, 40) if k % 2 else (250, 245, 235)
                d.ellipse([x - 26, y - 22, x + 26, y + 22], fill=cor + (255,))
            texto(ov, "BUM!", 110, ex, 700, RED)
        # colega espiando
        pessoa(d, 930, 1500, 2.2, 255, (120, 60, 90))
        if boom:
            for k in range(4):
                d.ellipse([890 + k * 20, 1240 + (k % 2) * 20, 920 + k * 20, 1268 + (k % 2) * 20], fill=(255, 200, 40, 255))
        mascote(ov, 200, 1560, 0.32, tg, "feliz", lt)
    elif cid == "agua":
        # moléculas de água girando + termômetro subindo
        for i in range(3):
            for j in range(3):
                mx, my = 230 + i * 230, 650 + j * 260
                ang = tg * (4 + i + j) * (1 if (i + j) % 2 else -1)
                d.ellipse([mx - 50, my - 50, mx + 50, my + 50], fill=(230, 60, 60, 255))
                for s in (-1, 1):
                    hx, hy = mx + 80 * math.cos(ang + s * 0.9), my + 80 * math.sin(ang + s * 0.9)
                    d.line([(mx, my), (hx, hy)], fill=WHITE + (255,), width=10)
                    d.ellipse([hx - 30, hy - 30, hx + 30, hy + 30], fill=WHITE + (255,))
        texto(ov, "H₂O" if False else "H2O", 50, 460, 1400, WHITE, 255 * ease(p / 0.2))
        tx = 940
        d.rounded_rectangle([tx - 30, 620, tx + 30, 1300], radius=30, fill=(255, 255, 255, 230))
        lv = 0.15 + 0.8 * ease((p - 0.2) / 0.7)
        d.rounded_rectangle([tx - 18, 1290 - 660 * lv, tx + 18, 1290], radius=18, fill=RED + (255,))
        d.ellipse([tx - 55, 1270, tx + 55, 1380], fill=RED + (255,))
        texto(ov, "calor!", 56, tx - 40, 1430, YEL, 255 * ease((p - 0.6) / 0.2))
        ondas(d, 80, 1000, tg, 3, 1, 180)
    elif cid == "radarange":
        e = ease(p / 0.4)
        hh = 900 * e + 10
        x0, base = 350, 1560
        d.rounded_rectangle([x0, base - hh, x0 + 420, base], radius=20, fill=METAL + (255,), outline=METAL2 + (255,), width=8)
        if e > 0.6:
            d.rounded_rectangle([x0 + 50, base - hh + 80, x0 + 370, base - hh + 300], radius=16, fill=(255, 220, 120, 255))
            for k in range(4):
                d.rectangle([x0 + 60, base - hh + 360 + k * 80, x0 + 360, base - hh + 400 + k * 80], fill=METAL2 + (255,))
        pessoa(d, 200, base, 4.2)
        # seta de altura
        d.line([(850, base), (850, base - hh)], fill=YEL + (255,), width=8)
        d.polygon([(830, base - hh + 30), (870, base - hh + 30), (850, base - hh)], fill=YEL + (255,))
        texto(ov, "~1,8 m", 52, 950, base - hh / 2, YEL, 255 * ease((p - 0.4) / 0.2))
        kg = round(340 * ease((p - 0.5) / 0.35))
        if p > 0.5:
            d.rounded_rectangle([560, 480, 980, 600], radius=30, fill=YEL + (240,))
            texto(ov, f"{kg} kg", 74, 770, 496, (40, 30, 10))
        mascote(ov, 200, 640, 0.3, tg, "feliz", lt)
    elif cid == "final":
        microondas(d, 380, 1180, 560, 360, tg)
        e2 = back((lt - 0.3) / 0.5)
        if e2 > 0:
            bx = W / 2; bwid = 560 * max(0.01, e2)
            d.rounded_rectangle([bx - bwid / 2, 560, bx + bwid / 2, 700], radius=36, fill=(230, 30, 40, 255))
            if e2 > 0.6:
                d.polygon([(bx - 220, 600), (bx - 220, 660), (bx - 170, 630)], fill=WHITE + (255,))
                texto(ov, "Se inscreve!", 60, bx + 30, 592, WHITE)
            texto(ov, "Curioso em 60s", 64, bx, 740, WHITE)
        mascote(ov, 220, 1100, 0.6, tg, "feliz", lt)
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
