"""Historinha hist_020 — "Por que o refri quente perde o gás?" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_020.py hist_020.mp4   (ou PREFIXO --preview)
Fatos (checados em 24/12/2026):
- UAI (14/12/2026), citando OpenStax Chemistry 2e: as bolhas são de gás carbônico (CO2), colocado sob alta pressão
  na fábrica; ao abrir a pressão cai e a bebida perde gás; o CO2 "se dissolve menos na água em temperaturas mais
  altas" (gás dissolve melhor em líquido frio); dicas: manter na geladeira até servir, fechar logo depois de servir,
  evitar agitar antes de abrir; o gás que escapou "não volta sozinho para dentro da garrafa".
"""
import math, os, random, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, GREEN, ease, back, texto, mascote, fundo, formas

RED = (240, 70, 70)
AZUL = (120, 200, 255)
REFRI = (120, 50, 25)
VIDRO = (200, 235, 220)

CENAS = [
    ("gancho", "Por que o refrigerante quente perde o gás tão rápido? E por que gelado ele continua borbulhando?", "Por que o refri perde o gás?"),
    ("co2", "As bolhas são de gás carbônico. Na fábrica, ele é colocado no refri com muita pressão, e a garrafa é fechada.", "Gás preso sob pressão"),
    ("abrir", "Quando você abre, a pressão cai de repente. Tsss! E o gás começa a fugir em bolhinhas.", "Tsss! A pressão cai"),
    ("frio", "Agora entra a temperatura: o gás se dissolve melhor em líquido frio. Gelado, o refri segura mais gás.", "Frio segura o gás"),
    ("quente", "Quente, o líquido segura menos gás. As bolhas escapam rapidinho e o refri fica sem graça.", "Quente solta o gás"),
    ("dicas", "Na ceia: guarde na geladeira até servir, feche a garrafa logo depois e não chacoalhe antes de abrir.", "3 dicas pra ceia"),
    ("volta", "E não adianta gelar de novo: o gás que escapou não volta sozinho pra dentro da garrafa!", "O gás não volta"),
    ("final", "Agora você já sabe salvar o refri da ceia. Se inscreve no Curioso em 60s, no YouTube!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "co2": 1, "abrir": 2, "frio": 1, "quente": 3, "dicas": 0, "volta": 2, "final": 0}

rnd = random.Random(20)
BOL = [(rnd.uniform(-1, 1), rnd.uniform(0, 1), rnd.uniform(0.6, 1.4)) for _ in range(40)]


def garrafa(d, cx, by, s=1.0, nivel=0.8, tampa=True, bolhas=0, tg=0.0, vel=1.0, cor=REFRI):
    """Garrafa PET estilizada; by = base. bolhas = quantidade de bolhas subindo."""
    w, h = 150 * s, 430 * s
    top = by - h
    # corpo
    d.rounded_rectangle([cx - w / 2, top + 130 * s, cx + w / 2, by], radius=int(40 * s), fill=VIDRO + (90,), outline=VIDRO + (255,), width=6)
    d.polygon([(cx - w / 2, top + 150 * s), (cx - 32 * s, top + 40 * s), (cx + 32 * s, top + 40 * s), (cx + w / 2, top + 150 * s)], fill=VIDRO + (90,), outline=VIDRO + (255,))
    d.rectangle([cx - 32 * s, top + 5 * s, cx + 32 * s, top + 45 * s], fill=VIDRO + (120,), outline=VIDRO + (255,), width=4)
    # líquido
    ly = by - (h - 140 * s) * nivel
    d.rounded_rectangle([cx - w / 2 + 8, ly, cx + w / 2 - 8, by - 8], radius=int(30 * s), fill=cor + (240,))
    # rótulo
    d.rectangle([cx - w / 2 + 4, by - 250 * s, cx + w / 2 - 4, by - 170 * s], fill=RED + (255,))
    texto_y = by - 245 * s
    # bolhas
    for k in range(bolhas):
        bx, b0, bs = BOL[k % len(BOL)]
        f = (b0 + tg * 0.5 * vel * bs) % 1
        yy = by - 20 - f * (by - 20 - ly)
        xx = cx + bx * (w / 2 - 25)
        r = 6 * s * bs
        d.ellipse([xx - r, yy - r, xx + r, yy + r], outline=(255, 255, 255, 230), width=3)
    if tampa:
        d.rounded_rectangle([cx - 40 * s, top - 30 * s, cx + 40 * s, top + 10 * s], radius=8, fill=RED + (255,))
    return top, texto_y


def termometro(d, x, y, frac, cor):
    d.rounded_rectangle([x - 26, y - 280, x + 26, y + 40], radius=26, fill=(240, 240, 250, 255))
    hh = 300 * frac
    d.rounded_rectangle([x - 14, y + 30 - hh, x + 14, y + 30], radius=14, fill=cor + (255,))
    d.ellipse([x - 46, y + 10, x + 46, y + 100], fill=cor + (255,))


def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    p = lt / dur
    cx = W / 2
    if cid == "gancho":
        # dois copos: gelado borbulhando x quente parado
        garrafa(d, 330, 1330, 1.0, 0.75, True, 22, tg, 1.0)
        garrafa(d, 750, 1330, 1.0, 0.75, False, 3, tg, 0.3)
        texto(ov, "gelado", 52, 330, 1360, AZUL)
        texto(ov, "quente", 52, 750, 1360, RED)
        texto(ov, "?", 180 * back(min(1, lt / 0.5)) + 1, cx, 760, YEL)
        mascote(ov, 900, 1560, 0.45, tg, "pensando", lt)
    elif cid == "co2":
        garrafa(d, 330, 1350, 1.05, 0.85, True, 0, tg)
        # moléculas CO2 sendo empurradas para dentro
        for k in range(6):
            f = ((tg * 0.6 + k / 6) % 1)
            x = 900 - 480 * f
            y = 760 + 90 * math.sin(k * 1.7)
            a = int(255 * min(1, (1 - f) * 3))
            d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=(60, 60, 70, a))
            d.ellipse([x - 62, y - 15, x - 32, y + 15], fill=(240, 80, 80, a))
            d.ellipse([x + 32, y - 15, x + 62, y + 15], fill=(240, 80, 80, a))
        texto(ov, "CO2", 90, 800, 560, WHITE)
        e = ease(max(0, (p - 0.35) / 0.3))
        if e > 0:
            # setas de pressão
            for k, (ax, ay) in enumerate(((150, 1050), (510, 1050))):
                sgn = 1 if k == 0 else -1
                d.line([(ax - sgn * 70 * e, ay), (ax, ay)], fill=YEL + (255,), width=14)
                d.polygon([(ax, ay - 26), (ax, ay + 26), (ax + sgn * 32, ay)], fill=YEL + (255,))
            texto(ov, "MUITA PRESSÃO", 60 * e + 1, 760, 1180, YEL)
        mascote(ov, 820, 1500, 0.5, tg, "pensando", lt)
    elif cid == "abrir":
        aberto = p > 0.25
        top, _ = garrafa(d, cx, 1400, 1.1, 0.8, not aberto, 30 if aberto else 0, tg, 2.0)
        if not aberto:
            # tampa girando
            ang = tg * 12
            d.line([(cx - 60 * math.cos(ang), top - 60), (cx + 60 * math.cos(ang), top - 60)], fill=WHITE + (255,), width=6)
        else:
            e = ease(min(1, (p - 0.25) / 0.2))
            d.rounded_rectangle([cx + 120, top - 160 * e, cx + 200, top - 120 * e], radius=8, fill=RED + (255,))
            for k in range(14):
                f = (tg * 0.9 + k / 14) % 1
                xx = cx + 40 * math.sin(k * 2.3 + tg * 3) * f * 3
                yy = top - 20 - f * 320
                r = 10 + 6 * math.sin(k)
                d.ellipse([xx - r, yy - r, xx + r, yy + r], outline=(255, 255, 255, int(230 * (1 - f))), width=4)
            texto(ov, "Tsss!", 130 * back(e) + 1, cx, 560, YEL)
        mascote(ov, 190, 1560, 0.5, tg, "feliz" if aberto else "normal", lt)
    elif cid in ("frio", "quente"):
        frio = cid == "frio"
        cor = AZUL if frio else RED
        garrafa(d, 420, 1380, 1.1, 0.8, False, 28 if frio else 8, tg, 0.35 if frio else 2.4)
        termometro(d, 860, 1100, (0.25 if frio else 0.9) * ease(min(1, p / 0.4)), cor)
        if frio:
            # gotinhas/gelo em volta
            for k in range(5):
                x = 200 + k * 110
                y = 640 + 20 * math.sin(tg * 2 + k)
                d.polygon([(x, y - 30), (x + 22, y), (x, y + 30), (x - 22, y)], fill=(210, 240, 255, 230))
            texto(ov, "gás fica", 60, 420, 1420, AZUL)
            texto(ov, "dentro", 60, 420, 1490, AZUL)
        else:
            # bolhas escapando por cima + ondas de calor
            for k in range(3):
                x = 300 + k * 120
                pts = [(x + 18 * math.sin(tg * 5 + j * 0.8), 700 - j * 25) for j in range(8)]
                d.line(pts, fill=(255, 160, 80, 200), width=8)
            for k in range(10):
                f = (tg * 0.8 + k / 10) % 1
                xx, yy = 420 + 60 * math.sin(k * 3), 850 - f * 300
                d.ellipse([xx - 10, yy - 10, xx + 10, yy + 10], outline=(255, 255, 255, int(220 * (1 - f))), width=3)
            texto(ov, "gás foge", 60, 420, 1420, RED)
        mascote(ov, 860, 1540, 0.45, tg, "feliz" if frio else "pensando", lt)
    elif cid == "dicas":
        itens = [("1", "Geladeira até servir"), ("2", "Fecha logo a garrafa"), ("3", "Não chacoalha!")]
        for k, (n, t) in enumerate(itens):
            e = back(max(0, min(1, (p - 0.1 - k * 0.22) / 0.2)))
            if e <= 0:
                continue
            y = 640 + k * 230
            x0 = 90 + (1 - e) * -600
            d.rounded_rectangle([x0, y, x0 + 900, y + 170], radius=40, fill=(20, 18, 40, 220), outline=GREEN + (255,), width=6)
            d.ellipse([x0 + 30, y + 30, x0 + 140, y + 140], fill=YEL + (255,))
            texto(ov, n, 70, x0 + 85, y + 38, (30, 20, 50))
            texto(ov, t, 54, x0 + 520, y + 55, WHITE)
        mascote(ov, 830, 1560, 0.45, tg, "feliz", lt)
    elif cid == "volta":
        garrafa(d, 330, 1380, 1.0, 0.75, False, 2, tg, 0.3)
        # bolhas lá em cima indo embora
        for k in range(8):
            f = (tg * 0.25 + k / 8) % 1
            xx, yy = 600 + 260 * f + 30 * math.sin(k), 820 - 260 * f
            d.ellipse([xx - 16, yy - 16, xx + 16, yy + 16], outline=(255, 255, 255, int(230 * (1 - f))), width=4)
        e = ease(max(0, (p - 0.3) / 0.3))
        if e > 0:
            d.line([(700, 980), (950, 1230)], fill=RED + (255,), width=20)
            d.line([(950, 980), (700, 1230)], fill=RED + (255,), width=20)
            texto(ov, "não volta!", 70 * e + 1, 820, 1290, RED)
        mascote(ov, 820, 1560, 0.45, tg, "pensando", lt)
    elif cid == "final":
        garrafa(d, 260, 1450, 0.8, 0.8, False, 20, tg, 0.6)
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
