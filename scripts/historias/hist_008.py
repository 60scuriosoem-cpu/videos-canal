"""Historinha hist_008 — "Por que o avião deixa um rastro branco no céu?" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_008.py hist_008.mp4   (ou --preview PREFIXO)
Tudo desenhado por código. Reaproveita historia.py (legenda, sub, build) e gerador_quiz_v2.py.
Fatos (checados em 10/12/2026):
- Met Office (Contrails or condensation trails): o escapamento do motor tem vapor de água, subproduto da queima
  do combustível; acima de ~20.000 pés o ar é muito abaixo de zero, o vapor esfria, condensa e congela.
  Partículas minúsculas do motor servem de núcleos de condensação. Ar muito seco: os cristais somem;
  ar úmido: o rastro fica, se espalha e pode durar horas e se misturar a cirros.
- GLOBE (NASA) The Science of Contrails: rastros se formam normalmente acima de 8 km, onde o ar está abaixo
  de -40 °C; a água congela em volta de partículas (aerossóis), como fuligem; são sempre de gelo.
- Wikipedia (Contrail): "contrail" = trilha de condensação; feitos principalmente de cristais de gelo;
  rastros persistentes podem se parecer com nuvens cirrus naturais.
"""
import math, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, font, ease, back, texto, mascote, fundo, formas

AV, AV2 = (235, 240, 248), (150, 165, 185)
JANELA = (90, 170, 230)
VAP = (230, 240, 255)
GELO = (170, 230, 255)
FUL = (40, 40, 45)
QUENTE, FRIO = (255, 120, 60), (90, 170, 255)

CENAS = [
    ("gancho", "Você olha pro céu e vê um avião deixando uma linha branca. Aquilo é fumaça? Não é!", "Que rastro é esse?"),
    ("nome", "Esse rastro tem nome: trilha de condensação. Na prática, é uma nuvem feita pelo próprio avião.", "É uma nuvem!"),
    ("vapor", "Quando o motor queima o combustível, sai muito vapor de água quente pelo escapamento.", "O motor solta vapor"),
    ("frio", "Só que lá em cima, normalmente acima de oito quilômetros, o ar fica abaixo de quarenta graus negativos.", "Lá em cima é muito frio"),
    ("gelo", "O vapor esfria na hora, gruda em partículas minúsculas, como a fuligem, e congela em cristais de gelo.", "Vira cristal de gelo"),
    ("umidade", "Se o ar tá seco, o gelo some em segundos. Se tá úmido, o rastro dura horas e se espalha.", "Some ou dura horas?"),
    ("cirros", "Às vezes ele se espalha tanto que fica parecido com os cirros, aquelas nuvens fininhas.", "Pode virar nuvem fininha"),
    ("final", "Quer mais histórias assim? Tão todas no YouTube. Se inscreve no Curioso em 60s!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "nome": 2, "vapor": 1, "frio": 0, "gelo": 3, "umidade": 2, "cirros": 0, "final": 2}


def aviao(d, x, y, s=1.0, a=255):
    """Avião visto de lado indo para a direita; (x, y) = centro da fuselagem."""
    L, R = 260 * s, 38 * s
    d.rounded_rectangle([x - L / 2, y - R, x + L / 2, y + R], radius=int(R), fill=AV + (a,), outline=AV2 + (a,), width=max(2, int(4 * s)))
    d.polygon([(x + L / 2 - 10 * s, y - R), (x + L / 2 + 50 * s, y), (x + L / 2 - 10 * s, y + R)], fill=AV + (a,))
    d.polygon([(x - L / 2 + 10 * s, y - R + 4 * s), (x - L / 2 - 10 * s, y - R - 80 * s), (x - L / 2 + 50 * s, y - R - 80 * s), (x - L / 2 + 80 * s, y - R + 4 * s)], fill=AV2 + (a,))
    d.polygon([(x - 30 * s, y + 6 * s), (x + 50 * s, y + 6 * s), (x - 40 * s, y + 95 * s), (x - 90 * s, y + 95 * s)], fill=AV2 + (a,))
    d.rounded_rectangle([x - 70 * s, y + 30 * s, x + 10 * s, y + 62 * s], radius=int(14 * s), fill=(120, 130, 150, a))  # motor
    for k in range(6):
        jx = x - 60 * s + k * 34 * s
        d.ellipse([jx - 8 * s, y - 14 * s, jx + 8 * s, y + 2 * s], fill=JANELA + (a,))
    return (x - 70 * s, y + 46 * s)  # saída do motor


def rastro(d, x0, y0, comp, larg=18, a=230, espalha=0.0, tg=0.0):
    """Rastro branco atrás do avião (para a esquerda de x0)."""
    n = 40
    for k in range(n):
        f = k / n
        x = x0 - f * comp
        rr = larg * (0.5 + 0.8 * f) + espalha * 70 * f
        yy = y0 + 4 * math.sin(tg * 2 + k * 0.6) * f
        d.ellipse([x - rr, yy - rr * 0.7, x + rr, yy + rr * 0.7], fill=(255, 255, 255, int(a * (1 - 0.55 * f))))


def termometro(d, cx, top, alt, nivel, cor):
    d.rounded_rectangle([cx - 30, top, cx + 30, top + alt], radius=30, fill=(255, 255, 255, 230), outline=(80, 80, 100, 255), width=5)
    d.ellipse([cx - 55, top + alt - 30, cx + 55, top + alt + 80], fill=cor + (255,), outline=(80, 80, 100, 255), width=5)
    h = alt * nivel
    d.rounded_rectangle([cx - 16, top + alt - h, cx + 16, top + alt + 20], radius=16, fill=cor + (255,))


def floco(d, x, y, r, a=255, rot=0.0):
    for k in range(3):
        ang = rot + k * math.pi / 3
        dx, dy = r * math.cos(ang), r * math.sin(ang)
        d.line([(x - dx, y - dy), (x + dx, y + dy)], fill=GELO + (a,), width=max(3, int(r / 5)))
    d.ellipse([x - r / 4, y - r / 4, x + r / 4, y + r / 4], fill=WHITE + (a,))


def nuvem(d, cx, cy, s, a=255):
    for dx, dy, r in ((-60, 10, 50), (0, -20, 65), (60, 10, 50), (0, 25, 55)):
        d.ellipse([cx + (dx - r) * s, cy + (dy - r) * s, cx + (dx + r) * s, cy + (dy + r) * s], fill=(255, 255, 255, a))


def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    d.rectangle([0, 0, int(W * tg / total), 14], fill=YEL + (255,))
    p = lt / dur
    if cid == "gancho":
        x = -150 + (W + 300) * ease(p / 0.9)
        y = 900 - 120 * p
        ex, ey = aviao(d, x, y, 1.0)
        rastro(d, ex - 10, ey, max(0, ex + 150), 16, tg=tg)
        q = back((p - 0.45) / 0.3)
        if q > 0:
            texto(ov, "fumaça?", 70 * q + 1, W / 2, 1180, WHITE)
        if p > 0.75:
            d = ImageDraw.Draw(ov)
            d.line([(W / 2 - 170, 1220), (W / 2 + 170, 1235)], fill=(240, 70, 70, 255), width=14)
        mascote(ov, 820, 1460, 0.5, tg, "pensando", lt)
    elif cid == "nome":
        ex, ey = aviao(d, 760, 760, 0.9)
        rastro(d, ex - 10, ey, 700, 18, tg=tg)
        e = back((p - 0.15) / 0.3)
        if e > 0:
            nuvem(d, W / 2, 1150, 1.6 * e)
            if e > 0.6:
                texto(ov, "condensação", 42, W / 2, 1130, (60, 90, 140))
        texto(ov, "= nuvem", 60, W / 2, 1330, YEL, 255 * ease((p - 0.5) / 0.2))
        mascote(ov, 880, 1520, 0.4, tg, "feliz" if p > 0.5 else "normal", lt)
    elif cid == "vapor":
        # motor grande em corte, gotinhas de vapor quente saindo pela traseira (esquerda)
        mx, my = 700, 1000
        d.rounded_rectangle([mx - 260, my - 120, mx + 200, my + 120], radius=110, fill=(130, 140, 160, 255), outline=(80, 85, 100, 255), width=8)
        d.ellipse([mx + 120, my - 120, mx + 280, my + 120], fill=(90, 95, 110, 255))
        for k in range(8):  # pás girando
            ang = tg * 9 + k * math.pi / 4
            d.line([(mx + 200, my), (mx + 200 + 95 * math.cos(ang) * 0.5, my + 95 * math.sin(ang))], fill=(200, 205, 215, 255), width=10)
        fl = 0.6 + 0.4 * math.sin(tg * 14)
        d.ellipse([mx - 300, my - 60 * fl, mx - 220, my + 60 * fl], fill=QUENTE + (255,))
        for k in range(16):
            f = (tg * 0.7 + k / 16) % 1.0
            x = mx - 280 - f * 520
            y = my + 70 * math.sin(k * 1.7) * f + 20 * math.sin(tg * 3 + k)
            rr = 12 + 26 * f
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=VAP + (int(230 * (1 - 0.5 * f)),))
        texto(ov, "combustível", 48, mx + 10, my - 30, WHITE, 255 * ease(p / 0.2))
        e = ease((p - 0.35) / 0.2)
        if e > 0:
            d.rounded_rectangle([140, 1250, 560, 1360], radius=30, fill=(255, 255, 255, int(235 * e)))
            texto(ov, "vapor de água", 46, 350, 1278, (40, 90, 160), 255 * e)
        mascote(ov, 870, 1480, 0.38, tg, "pensando", lt)
    elif cid == "frio":
        # régua de altitude subindo + termômetro caindo
        e = ease(p / 0.7)
        d.line([(230, 1500), (230, 620)], fill=WHITE + (255,), width=8)
        for km in range(0, 11, 2):
            yy = 1500 - km * 85
            d.line([(210, yy), (250, yy)], fill=WHITE + (255,), width=6)
            texto(ov, f"{km} km", 34, 320, yy - 18, WHITE, 230)
        d = ImageDraw.Draw(ov)
        alt = 10 * e
        ex, ey = aviao(d, 230, 1500 - alt * 85, 0.45)
        termometro(d, 780, 700, 600, 0.85 - 0.75 * e, (int(QUENTE[0] + (FRIO[0] - QUENTE[0]) * e), int(QUENTE[1] + (FRIO[1] - QUENTE[1]) * e), int(QUENTE[2] + (FRIO[2] - QUENTE[2]) * e)))
        graus = int(25 - 65 * e)
        texto(ov, f"{graus} °C", 70, 780, 1420, WHITE)
        if p > 0.55:
            d = ImageDraw.Draw(ov)
            d.rounded_rectangle([360, 600, 660, 680], radius=24, fill=YEL + (240,))
            texto(ov, "+ de 8 km", 50, 510, 612, (40, 30, 10))
        mascote(ov, 560, 1540, 0.34, tg, "pensando", lt)
    elif cid == "gelo":
        # pontinhos pretos (fuligem) + vapor indo até eles e virando flocos
        e = min(1.0, max(0.0, p / 0.8))
        for k in range(9):
            i, j = k % 3, k // 3
            cx, cy = 280 + i * 260, 820 + j * 240
            d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=FUL + (255,))
            for m in range(5):
                ang = m * 2 * math.pi / 5 + tg
                r0 = 110 * (1 - e) + 10
                d.ellipse([cx + r0 * math.cos(ang) - 8, cy + r0 * math.sin(ang) - 8, cx + r0 * math.cos(ang) + 8, cy + r0 * math.sin(ang) + 8], fill=VAP + (int(230 * (1 - e)),))
            if e > 0.6:
                floco(d, cx, cy, 55 * back((e - 0.6) / 0.4), 255, tg * 0.8 + k)
        texto(ov, "fuligem", 44, 280, 1370, (200, 200, 210), 255 * ease(p / 0.2) * (1 - ease((p - 0.6) / 0.2)))
        texto(ov, "cristais de gelo", 56, W / 2, 1500, GELO, 255 * ease((p - 0.6) / 0.2))
        mascote(ov, 920, 1560, 0.34, tg, "feliz" if p > 0.7 else "normal", lt)
    elif cid == "umidade":
        # dois céus lado a lado: seco (rastro curto) e úmido (rastro longo e largo)
        for lado, umido in ((-1, False), (1, True)):
            cx = W / 2 + lado * 260
            d.rounded_rectangle([cx - 230, 650, cx + 230, 1350], radius=30, outline=WHITE + (200,), width=5)
            ax = cx + 120
            ay = 820 + 20 * math.sin(tg * 2 + lado)
            if umido:
                rastro(d, ax - 60, ay + 20, 290 * ease(p / 0.6), 14, espalha=ease((p - 0.3) / 0.6), tg=tg)
            else:
                rastro(d, ax - 60, ay + 20, 70, 12, tg=tg)
            aviao(d, ax, ay, 0.35)
            texto(ov, "úmido" if umido else "seco", 50, cx, 1380, (140, 220, 255) if umido else (255, 200, 120), 255 * ease(p / 0.25))
            texto(ov, "horas" if umido else "segundos", 44, cx, 1200, WHITE, 255 * ease((p - 0.45) / 0.2))
        mascote(ov, W / 2, 1560, 0.34, tg, "pensando", lt)
    elif cid == "cirros":
        e = ease(p / 0.8)
        for k in range(3):  # rastros que alargam e se desfazem em fios
            y = 760 + k * 210
            for m in range(10):
                f = m / 10
                x0, x1 = 120 + 40 * k, W - 120 - 30 * k
                yy = y + (m - 5) * 6 * e + 10 * math.sin(tg + m + k)
                d.line([(x0, yy), (x1, yy - 30 * e * math.sin(m))], fill=(255, 255, 255, int(150 * (1 - 0.5 * e) + 40)), width=int(6 + 10 * (1 - e)))
        texto(ov, "cirros", 60, W / 2, 1420, YEL, 255 * ease((p - 0.4) / 0.2))
        mascote(ov, 880, 1560, 0.36, tg, "feliz", lt)
    elif cid == "final":
        ex, ey = aviao(d, 760 + 30 * math.sin(tg), 1350, 0.6)
        rastro(d, ex - 10, ey, 600, 12, tg=tg)
        e2 = back((lt - 0.3) / 0.5)
        if e2 > 0:
            cx = W / 2; bw = 560 * max(0.01, e2)
            d.rounded_rectangle([cx - bw / 2, 560, cx + bw / 2, 700], radius=36, fill=(230, 30, 40, 255))
            if e2 > 0.6:
                d.polygon([(cx - 220, 600), (cx - 220, 660), (cx - 170, 630)], fill=WHITE + (255,))
                texto(ov, "Se inscreve!", 60, cx + 30, 592, WHITE)
            texto(ov, "Curioso em 60s", 64, cx, 740, WHITE)
        mascote(ov, W / 2, 1020, 0.8, tg, "feliz", lt)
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
