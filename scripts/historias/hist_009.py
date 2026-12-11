"""Historinha hist_009 — "Por que o pão cresce?" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_009.py hist_009.mp4   (ou PREFIXO --preview)
Tudo desenhado por código. Reaproveita historia.py (legenda, sub, build) e gerador_quiz_v2.py.
Fatos (checados em 11/12/2026):
- Revista Oeste (out/2026, "Por que o pão cresce quando assa?"): fermento biológico = células vivas de
  Saccharomyces cerevisiae; as leveduras consomem glicose e produzem gás carbônico (CO2) e álcool etílico
  (fermentação alcoólica); o CO2 fica preso na rede de glúten, estrutura elástica formada pelas proteínas da
  farinha quando se sova a massa, criando milhares de pequenas bolhas; no forno o calor expande o gás e a água
  vira vapor; a partir de ~60 °C as leveduras começam a morrer; entre 70–80 °C o glúten coagula e o amido
  gelatiniza (a massa firma). Água muito quente (acima de 50 °C) mata o fermento.
- TudoGostoso: leveduras são fungos microscópicos de uma célula só que se alimentam do açúcar e do amido da
  farinha e liberam gás carbônico, que faz a massa crescer.
"""
import math, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, GREEN, font, ease, back, texto, mascote, fundo, formas

MASSA, MASSA2 = (245, 222, 170), (210, 175, 115)
CROSTA = (190, 120, 55)
TIGELA, TIGELA2 = (90, 150, 210), (60, 110, 170)
LEV = (250, 235, 150)
BOLHA = (255, 255, 255)
ACUCAR = (255, 255, 255)
FORNO = (70, 70, 80)
QUENTE = (255, 120, 50)

CENAS = [
    ("gancho", "Você já reparou que a massa do pão dobra de tamanho? Quem faz isso é um ser vivo!", "Por que o pão cresce?"),
    ("fermento", "O fermento biológico é cheio de leveduras: fungos microscópicos, de uma célula só.", "O fermento é vivo!"),
    ("come", "Elas comem o açúcar da massa e soltam gás carbônico, e também um pouquinho de álcool.", "Comem açúcar, soltam gás"),
    ("gluten", "Quando você sova a massa, as proteínas da farinha formam o glúten, uma rede elástica que prende o gás.", "O glúten vira uma rede"),
    ("bolhas", "São milhares de bolhinhas inflando como balões. E a massa vai crescendo.", "Milhares de bolhas"),
    ("forno", "No forno, o calor faz o gás se expandir ainda mais, e a água da massa vira vapor.", "No forno, cresce mais"),
    ("miolo", "Com o calor, o fermento morre, a massa firma, e as bolhas viram os buraquinhos do miolo.", "Bolhas viram o miolo"),
    ("final", "Quer mais histórias assim? Tão todas no YouTube. Se inscreve no Curioso em 60s!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 3, "fermento": 1, "come": 2, "gluten": 0, "bolhas": 3, "forno": 2, "miolo": 1, "final": 2}


def tigela(d, cx, cy, s=1.0):
    d.chord([cx - 300 * s, cy - 200 * s, cx + 300 * s, cy + 200 * s], 0, 180, fill=TIGELA + (255,), outline=TIGELA2 + (255,), width=8)
    d.rounded_rectangle([cx - 310 * s, cy - 14 * s, cx + 310 * s, cy + 14 * s], radius=int(14 * s), fill=TIGELA2 + (255,))


def massa(d, cx, base, larg, alt, a=255, tg=0.0):
    """Montinho de massa apoiado em 'base' (y), largura e altura dadas."""
    wob = 1 + 0.015 * math.sin(tg * 3)
    d.ellipse([cx - larg / 2 * wob, base - alt, cx + larg / 2 * wob, base + alt * 0.25], fill=MASSA + (a,), outline=MASSA2 + (a,), width=6)
    d.arc([cx - larg * 0.3, base - alt * 0.75, cx + larg * 0.05, base - alt * 0.45], 200, 320, fill=(255, 245, 215, a), width=8)


def levedura(d, x, y, r, a=255, broto=0.0):
    d.ellipse([x - r, y - r * 0.85, x + r, y + r * 0.85], fill=LEV + (a,), outline=(200, 170, 60, a), width=4)
    d.ellipse([x - r * 0.3, y - r * 0.25, x + r * 0.1, y + r * 0.15], fill=(220, 190, 90, a))
    if broto > 0:
        br = r * 0.55 * broto
        d.ellipse([x + r * 0.75 - br, y - r * 0.6 - br, x + r * 0.75 + br, y - r * 0.6 + br], fill=LEV + (a,), outline=(200, 170, 60, a), width=3)


def bolha(d, x, y, r, a=230):
    d.ellipse([x - r, y - r, x + r, y + r], outline=BOLHA + (a,), width=max(3, int(r / 6)), fill=(255, 255, 255, int(a * 0.25)))
    d.ellipse([x - r * 0.5, y - r * 0.55, x - r * 0.2, y - r * 0.25], fill=(255, 255, 255, a))


def termometro(d, cx, top, alt, nivel, cor):
    d.rounded_rectangle([cx - 26, top, cx + 26, top + alt], radius=26, fill=(255, 255, 255, 230), outline=(80, 80, 100, 255), width=5)
    d.ellipse([cx - 48, top + alt - 26, cx + 48, top + alt + 70], fill=cor + (255,), outline=(80, 80, 100, 255), width=5)
    h = alt * nivel
    d.rounded_rectangle([cx - 14, top + alt - h, cx + 14, top + alt + 20], radius=14, fill=cor + (255,))


def pao_fatia(d, cx, cy, s, furos, tg):
    w, h = 380 * s, 330 * s
    d.rounded_rectangle([cx - w, cy - h * 0.55, cx + w, cy + h], radius=int(60 * s), fill=CROSTA + (255,))
    d.ellipse([cx - w, cy - h * 1.15, cx + w, cy + h * 0.1], fill=CROSTA + (255,))
    iw = 0.9
    d.rounded_rectangle([cx - w * iw, cy - h * 0.45, cx + w * iw, cy + h * 0.9], radius=int(50 * s), fill=(250, 235, 195, 255))
    d.ellipse([cx - w * iw, cy - h * 1.02, cx + w * iw, cy + h * 0.05], fill=(250, 235, 195, 255))
    for k in range(int(26 * furos)):
        a = k * 2.399
        rr = (k % 5 + 3) * 6 * s
        x = cx + math.cos(a) * (60 + (k * 37) % 280) * s
        y = cy - 80 * s + math.sin(a) * (40 + (k * 23) % 230) * s
        d.ellipse([x - rr, y - rr * 0.8, x + rr, y + rr * 0.8], fill=(225, 200, 150, 255))


def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    d.rectangle([0, 0, int(W * tg / total), 14], fill=YEL + (255,))
    p = lt / dur
    if cid == "gancho":
        # massa dobrando de tamanho na tigela, com "x2"
        cx, cy = W / 2, 1080
        e = ease(p / 0.85)
        massa(d, cx, cy + 10, 420 + 150 * e, 120 + 220 * e, tg=tg)
        tigela(d, cx, cy)
        q = back((p - 0.5) / 0.3)
        if q > 0:
            texto(ov, "x2", 120 * q + 1, 870, 640, YEL)
        mascote(ov, 200, 1450, 0.45, tg, "pensando" if p < 0.6 else "feliz", lt)
    elif cid == "fermento":
        # lupa revelando leveduras brotando
        e = ease(p / 0.4)
        cx, cy, R = W / 2, 980, 330
        d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(30, 50, 80, int(220 * e)), outline=YEL + (int(255 * e),), width=16)
        d.line([(cx + R * 0.7, cy + R * 0.7), (cx + R * 1.15, cy + R * 1.15)], fill=YEL + (int(255 * e),), width=40)
        for k in range(7):
            ang = k * 2 * math.pi / 7 + tg * 0.25
            rr = 200 if k else 0
            x, y = cx + rr * math.cos(ang), cy + rr * math.sin(ang)
            levedura(d, x, y + 6 * math.sin(tg * 2 + k), 52, int(255 * e), broto=ease((p - 0.35 - k * 0.04) / 0.3))
        texto(ov, "1 célula só", 54, cx, 1390, WHITE, 255 * ease((p - 0.45) / 0.2))
        mascote(ov, 900, 1530, 0.36, tg, "feliz", lt)
    elif cid == "come":
        # levedura grande puxando cubos de açúcar e soltando bolhas de CO2
        lx, ly = 460, 1000
        levedura(d, lx, ly, 150, 255)
        d.ellipse([lx - 30, ly - 50, lx - 5, ly - 20], fill=(40, 40, 40, 255))
        d.ellipse([lx + 25, ly - 50, lx + 50, ly - 20], fill=(40, 40, 40, 255))
        boca = 20 + 18 * abs(math.sin(tg * 6))
        d.ellipse([lx - 10, ly + 20, lx + 50, ly + 20 + boca], fill=(120, 60, 40, 255))
        for k in range(4):  # açúcar entrando pela direita
            f = (tg * 0.45 + k / 4) % 1.0
            x = 980 - f * 520
            y = 820 + k * 90 - f * (k * 90 - 60)
            if x > lx + 60:
                d.rounded_rectangle([x - 30, y - 30, x + 30, y + 30], radius=8, fill=ACUCAR + (255,), outline=(200, 200, 210, 255), width=3)
        texto(ov, "açúcar", 48, 850, 690, WHITE, 255 * ease(p / 0.2))
        for k in range(10):  # bolhas de gás saindo para cima/esquerda
            f = (tg * 0.6 + k / 10) % 1.0
            x = lx - 60 - f * 260 + 30 * math.sin(k + tg)
            y = ly - 160 - f * 420
            bolha(d, x, y, 14 + 26 * f, int(230 * (1 - 0.6 * f)))
        e = ease((p - 0.3) / 0.2)
        if e > 0:
            d.rounded_rectangle([110, 1280, 560, 1380], radius=30, fill=(255, 255, 255, int(235 * e)))
            texto(ov, "gás carbônico", 46, 335, 1306, (40, 90, 160), 255 * e)
        e2 = ease((p - 0.6) / 0.2)
        if e2 > 0:
            d.rounded_rectangle([600, 1280, 980, 1380], radius=30, fill=(255, 230, 150, int(235 * e2)))
            texto(ov, "+ álcool", 46, 790, 1306, (120, 70, 10), 255 * e2)
        mascote(ov, 880, 1560, 0.34, tg, "pensando", lt)
    elif cid == "gluten":
        # rede elástica se formando; bolhas presas esticando a rede
        e = ease(p / 0.6)
        x0, x1, y0, y1 = 150, 930, 640, 1360
        n = 7
        bub = [(400, 850), (680, 1000), (450, 1180), (760, 760)]
        def desloc(x, y):
            dx = dy = 0.0
            for bx, by in bub:
                r = math.hypot(x - bx, y - by) + 1
                k = 90 * ease((p - 0.45) / 0.4) * math.exp(-r / 120)
                dx += (x - bx) / r * k; dy += (y - by) / r * k
            return x + dx, y + dy
        for i in range(n + 1):
            pts = [desloc(x0 + (x1 - x0) * j / 20, y0 + (y1 - y0) * i / n) for j in range(21)]
            m = int(20 * e)
            if m > 1:
                d.line(pts[:m + 1], fill=(255, 230, 170, 255), width=7)
            pts = [desloc(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * j / 20) for j in range(21)]
            if m > 1:
                d.line(pts[:m + 1], fill=(255, 230, 170, 255), width=7)
        q = ease((p - 0.45) / 0.4)
        for bx, by in bub:
            if q > 0:
                bolha(d, bx, by, 20 + 60 * q, 240)
        texto(ov, "glúten", 64, W / 2, 1420, YEL, 255 * ease((p - 0.2) / 0.2))
        mascote(ov, 920, 1580, 0.32, tg, "feliz" if p > 0.5 else "normal", lt)
    elif cid == "bolhas":
        # corte da massa: bolhas inflando e o montinho subindo
        cx, base = W / 2, 1300
        e = ease(p / 0.9)
        larg, alt = 640 + 120 * e, 260 + 300 * e
        massa(d, cx, base, larg, alt, tg=tg)
        for k in range(22):
            a = k * 2.399
            rx = (k * 53) % 250
            x = cx + math.cos(a) * rx * (larg / 760)
            y = base - alt * 0.45 + math.sin(a) * rx * 0.6 * (alt / 560)
            r = (6 + (k % 4) * 5) * (0.4 + 1.2 * ease((p - k * 0.02) / 0.5))
            d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 232, 255), outline=(225, 195, 135, 255), width=3)
        d.line([(120, base + 70), (W - 120, base + 70)], fill=(255, 255, 255, 120), width=6)
        # seta de crescimento
        ya = base - alt - 30
        d.line([(170, base), (170, ya)], fill=GREEN + (255,), width=12)
        d.polygon([(140, ya + 10), (200, ya + 10), (170, ya - 40)], fill=GREEN + (255,))
        mascote(ov, 910, 1560, 0.34, tg, "feliz", lt)
    elif cid == "forno":
        # forno com janela, massa crescendo + vapor saindo + termômetro subindo
        ox0, oy0, ox1, oy1 = 120, 640, 760, 1380
        d.rounded_rectangle([ox0, oy0, ox1, oy1], radius=40, fill=FORNO + (255,))
        d.rounded_rectangle([ox0 + 50, oy0 + 130, ox1 - 50, oy1 - 60], radius=30, fill=(40, 25, 20, 255))
        glow = int(120 + 80 * math.sin(tg * 4))
        d.rectangle([ox0 + 70, oy1 - 110, ox1 - 70, oy1 - 90], fill=QUENTE + (glow,))
        for k in range(4):
            d.ellipse([ox0 + 60 + k * 150, oy0 + 40, ox0 + 120 + k * 150, oy0 + 100], fill=(150, 150, 160, 255))
        e = ease(p / 0.85)
        massa(d, (ox0 + ox1) / 2, oy1 - 130, 380 + 60 * e, 150 + 140 * e, tg=tg)
        for k in range(8):  # vapor
            f = (tg * 0.5 + k / 8) % 1.0
            x = (ox0 + ox1) / 2 - 120 + k * 35 + 20 * math.sin(tg * 2 + k)
            y = oy1 - 300 - 160 * e - f * 200
            r = 10 + 20 * f
            c = int(200 + 40 * f)
            d.ellipse([x - r, y - r, x + r, y + r], fill=(c, c, c, 255) if e > 0.15 else (0, 0, 0, 0))
        col = (int(90 + 165 * e), int(170 - 50 * e), int(255 - 205 * e))
        termometro(d, 900, 700, 520, 0.2 + 0.7 * e, col)
        texto(ov, "vapor", 46, (ox0 + ox1) / 2, oy0 - 70, WHITE, 255 * ease((p - 0.4) / 0.2))
        mascote(ov, 880, 1560, 0.34, tg, "pensando", lt)
    elif cid == "miolo":
        e = ease(p / 0.6)
        pao_fatia(d, W / 2, 1100, 1.0, e, tg)
        # lupa no miolo
        if p > 0.5:
            q = back((p - 0.5) / 0.3)
            lx, ly = 760, 900
            d.ellipse([lx - 110 * q, ly - 110 * q, lx + 110 * q, ly + 110 * q], outline=YEL + (255,), width=14)
            texto(ov, "bolhas", 44, lx, ly + 130 * q, WHITE)
        mascote(ov, 190, 1560, 0.34, tg, "feliz", lt)
    elif cid == "final":
        massa(d, 780, 1450, 420, 200, tg=tg)
        tigela(d, 780, 1440, 0.8)
        e2 = back((lt - 0.3) / 0.5)
        if e2 > 0:
            cx = W / 2; bw = 560 * max(0.01, e2)
            d.rounded_rectangle([cx - bw / 2, 560, cx + bw / 2, 700], radius=36, fill=(230, 30, 40, 255))
            if e2 > 0.6:
                d.polygon([(cx - 220, 600), (cx - 220, 660), (cx - 170, 630)], fill=WHITE + (255,))
                texto(ov, "Se inscreve!", 60, cx + 30, 592, WHITE)
            texto(ov, "Curioso em 60s", 64, cx, 740, WHITE)
        mascote(ov, 330, 1060, 0.7, tg, "feliz", lt)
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
