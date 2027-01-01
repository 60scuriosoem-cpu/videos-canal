"""Historinha hist_028 — "Por que um navio de aço não afunda?" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_028.py hist_028.mp4   (ou PREFIXO --preview)
Fatos (checados em 01/01/2027):
- aço tem densidade ~7,8 g/cm³ (7.850 kg/m³), quase 8 vezes a da água doce (1 g/cm³) (Correio Braziliense 30/11/2026; UAI 22/10/2026);
- princípio de Arquimedes: o empuxo é igual ao peso do volume de água deslocado (Correio Braziliense; UAI);
- casco oco cheio de ar: densidade média do navio ~0,5 g/cm³ (Correio) / 400–800 kg/m³ (UAI);
- água do mar ~1,025 g/cm³, empurra um pouco mais que a doce (Correio; UAI);
- marca pintada no casco indica o limite máximo de carga segura (linha de Plimsoll) (Correio; UAI).
"""
import math, os, sys, random
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, GREEN, ease, back, texto, mascote, fundo, formas

RED = (245, 60, 70)
AZUL = (60, 130, 230)
AGUA = (40, 120, 220)
ACO = (150, 160, 175)
LARANJA = (255, 150, 50)

CENAS = [
    ("gancho", "Um prego de aço afunda na hora. Então por que um navio gigante, feito de aço, não afunda?", "Por que o navio não afunda?"),
    ("densidade", "O aço é quase oito vezes mais pesado que a mesma quantidade de água. Sozinho, ele vai pro fundo.", "Aço: quase 8x a água"),
    ("arquimedes", "Há mais de dois mil anos, o grego Arquimedes percebeu: tudo que entra na água empurra água pro lado.", "A descoberta de Arquimedes"),
    ("empuxo", "E a água empurra de volta, pra cima, com força igual ao peso da água que saiu do lugar. Essa força é o empuxo.", "Empuxo: a água empurra"),
    ("casco", "O segredo do navio é ser oco. O casco é cheio de ar, então, na média, o navio fica mais leve que a água.", "O segredo é ser oco"),
    ("carga", "Quanto mais carga, mais fundo o navio entra na água, até o empuxo igualar o peso.", "Mais carga, mais fundo"),
    ("marca", "Por isso o navio tem uma marca pintada no casco. Ela mostra até onde ele pode afundar com carga, com segurança.", "A marca do limite"),
    ("final", "Agora você sabe por que o navio boia! Mais histórias no YouTube: se inscreve no Curioso em 60s!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "densidade": 1, "arquimedes": 2, "empuxo": 3, "casco": 0, "carga": 1, "marca": 2, "final": 0}


def agua(d, y, tg, x0=0, x1=W, a=200):
    """Superfície ondulada da água a partir de y até o fim da área útil."""
    pts = [(x0, 1560)]
    for x in range(int(x0), int(x1) + 1, 20):
        pts.append((x, y + 10 * math.sin(x / 60 + tg * 3)))
    pts.append((x1, 1560))
    d.polygon(pts, fill=AGUA + (a,))


def navio(d, cx, yl, esc=1.0, marca=False):
    """Navio de lado; yl = linha d'água no casco (o casco fica de yl-70*esc a yl+60*esc)."""
    w = 560 * esc
    top = yl - 80 * esc; bot = yl + 70 * esc
    d.polygon([(cx - w / 2, top), (cx + w / 2, top), (cx + w / 2 - 70 * esc, bot), (cx - w / 2 + 50 * esc, bot)], fill=(200, 40, 50, 255), outline=(60, 20, 20, 255))
    d.rectangle([cx - w / 2, top, cx + w / 2, top + 40 * esc], fill=(235, 235, 240, 255))
    d.rectangle([cx - 150 * esc, top - 110 * esc, cx + 90 * esc, top], fill=(240, 240, 245, 255))
    for k in range(4):
        d.rectangle([cx - 130 * esc + k * 55 * esc, top - 85 * esc, cx - 100 * esc + k * 55 * esc, top - 60 * esc], fill=(60, 140, 220, 255))
    d.rectangle([cx + 20 * esc, top - 190 * esc, cx + 70 * esc, top - 110 * esc], fill=(40, 40, 50, 255))
    if marca:
        mx, my = cx + 120 * esc, yl - 10 * esc
        d.ellipse([mx - 38, my - 38, mx + 38, my + 38], outline=WHITE + (255,), width=7)
        d.line([(mx - 60, my), (mx + 60, my)], fill=WHITE + (255,), width=7)


def caixa(d, x, y, s, cor):
    d.rounded_rectangle([x - s / 2, y - s, x + s / 2, y], radius=6, fill=cor + (255,), outline=(40, 40, 40, 255), width=3)


def sub(ov, fala, lt, dur):
    from gerador_quiz_v2 import font
    pal = fala.split(); n = max(1, math.ceil(len(pal) / 6))
    i = min(n - 1, int(lt / max(dur, 0.1) * n))
    bloco = " ".join(pal[i * 6:(i + 1) * 6])
    d = ImageDraw.Draw(ov)
    tam = 46
    while True:
        f = font(tam); bb = d.textbbox((0, 0), bloco, font=f); w = bb[2] - bb[0]
        if w <= W - 100 or tam <= 30:
            break
        tam -= 2
    d.rounded_rectangle([W / 2 - w / 2 - 24, 1660, W / 2 + w / 2 + 24, 1740], radius=20, fill=(0, 0, 0, 150))
    d.text((W / 2, 1672 + (46 - tam) / 2), bloco, font=f, fill=WHITE + (255,), anchor="ma")


def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    p = lt / dur
    cx = W / 2
    if cid == "gancho":
        agua(d, 1080, tg)
        # navio boiando à direita, prego afundando à esquerda
        navio(d, 650, 1080 + 6 * math.sin(tg * 2), 0.75)
        py = 820 + 520 * ease(min(1, max(0, (lt - 0.6) / 2.2)))
        d.rectangle([205, py - 110, 225, py + 40], fill=ACO + (255,))
        d.rectangle([180, py - 125, 250, py - 105], fill=ACO + (255,))
        d.polygon([(205, py + 40), (225, py + 40), (215, py + 75)], fill=ACO + (255,))
        texto(ov, "prego", 44, 215, 700, WHITE)
        if lt > 2.6:
            texto(ov, "?", 150 * back(min(1, (lt - 2.6) / 0.5)) + 1, 650, 640, YEL)
        mascote(ov, 900, 1530, 0.5, tg, "pensando", lt)
    elif cid == "densidade":
        # balança: cubo de água (leve) x cubo de aço (pesado)
        e = ease(min(1, lt / 1.5))
        inc = 0.22 * e
        bx, by = cx, 1000
        L = 380
        lx, ly = bx - L * math.cos(inc), by - L * math.sin(inc)
        rx, ry = bx + L * math.cos(inc), by + L * math.sin(inc)
        d.polygon([(bx - 60, 1330), (bx + 60, 1330), (bx, by)], fill=(120, 90, 60, 255))
        d.line([(lx, ly), (rx, ry)], fill=(230, 200, 120, 255), width=14)
        d.rectangle([lx - 90, ly - 180, lx + 90, ly], fill=AGUA + (255,), outline=WHITE + (255,), width=4)
        texto(ov, "água", 46, lx, ly - 120, WHITE)
        d.rectangle([rx - 90, ry - 180, rx + 90, ry], fill=ACO + (255,), outline=WHITE + (255,), width=4)
        texto(ov, "aço", 46, rx, ry - 120, (30, 30, 40))
        if lt > 1.4:
            texto(ov, "≈ 8x mais pesado", 70 * back(min(1, (lt - 1.4) / 0.5)) + 1, cx, 620, YEL)
        texto(ov, "mesmo tamanho", 44, cx, 1380, WHITE)
        mascote(ov, 170, 1530, 0.5, tg, "normal", lt)
    elif cid == "arquimedes":
        # banheira: bloco entra e o nível sobe / água transborda
        x0, x1, yb = 180, 900, 1300
        e = ease(min(1, max(0, (lt - 0.5) / 1.8)))
        nivel = 1120 - 90 * e
        d.rectangle([x0 + 10, nivel, x1 - 10, yb], fill=AGUA + (230,))
        by = 760 + 420 * e
        d.rounded_rectangle([cx - 110, by - 200, cx + 110, by], radius=12, fill=ACO + (255,), outline=WHITE + (255,), width=4)
        d.line([(x0, 940), (x0, yb), (x1, yb), (x1, 940)], fill=WHITE + (255,), width=12)
        d.line([(x0 - 40, 1120), (x0 - 10, 1120)], fill=YEL + (255,), width=6)
        if e > 0.6:
            for k in range(3):
                yy = 1040 - 40 * k
                d.line([(x1 + 20, yy), (x1 + 90, yy)], fill=YEL + (255,), width=8)
                d.polygon([(x1 + 90, yy - 16), (x1 + 90, yy + 16), (x1 + 118, yy)], fill=YEL + (255,))
            texto(ov, "Eureka!", 90 * back(min(1, (e - 0.6) / 0.3)) + 1, cx, 560, YEL)
        mascote(ov, 900, 1530, 0.5, tg, "feliz" if e > 0.9 else "pensando", lt)
    elif cid == "empuxo":
        agua(d, 900, tg)
        d.rounded_rectangle([cx - 160, 820, cx + 160, 1120], radius=14, fill=(180, 130, 80, 255), outline=WHITE + (255,), width=4)
        e = back(min(1, lt / 0.8))
        # seta pra baixo (peso) e seta pra cima (empuxo) crescendo
        d.line([(cx - 230, 860), (cx - 230, 860 + 220 * e)], fill=RED + (255,), width=18)
        d.polygon([(cx - 260, 860 + 220 * e), (cx - 200, 860 + 220 * e), (cx - 230, 900 + 220 * e)], fill=RED + (255,))
        texto(ov, "peso", 46, cx - 230, 800, RED)
        e2 = back(min(1, max(0, (p - 0.35) / 0.2)))
        if e2 > 0:
            d.line([(cx + 230, 1300), (cx + 230, 1300 - 300 * e2)], fill=GREEN + (255,), width=22)
            d.polygon([(cx + 195, 1300 - 300 * e2), (cx + 265, 1300 - 300 * e2), (cx + 230, 1250 - 300 * e2)], fill=GREEN + (255,))
            texto(ov, "empuxo", 52, cx + 230, 1340, GREEN)
        texto(ov, "força = peso da água que saiu", 44, cx, 600, YEL)
        mascote(ov, 160, 1530, 0.5, tg, "normal", lt)
    elif cid == "casco":
        # barras de densidade: aço 7,8 / água 1 / navio ~0,5
        itens = [("aço", 7.8, ACO), ("água", 1.0, AGUA), ("navio", 0.5, GREEN)]
        base = 1380
        for i, (nome, v, cor) in enumerate(itens):
            e = ease(min(1, max(0, (p - 0.1 - i * 0.2) / 0.2)))
            x = 240 + i * 300
            h = 90 * v * e
            d.rectangle([x - 80, base - h, x + 80, base], fill=cor + (255,))
            texto(ov, nome, 50, x, base + 20, WHITE)
            if e > 0.9:
                num = ("7,8" if v > 7 else "1" if v == 1 else "~0,5")
                texto(ov, num, 56, x, base - h - 80, YEL)
        texto(ov, "peso por tamanho", 48, cx, 520, WHITE)
        texto(ov, "casco cheio de ar", 52, cx, 1500, YEL) if p > 0.7 else None
        mascote(ov, 930, 1530, 0.5, tg, "feliz" if p > 0.7 else "pensando", lt)
    elif cid == "carga":
        q = ease(min(1, lt / max(1, dur * 0.8)))
        n = int(q * 6 + 0.001)
        yl = 1000 + 110 * q
        agua(d, 1000 + 110 * q + 0 * tg, tg, a=150)
        navio(d, cx, yl + 20, 0.9)
        for k in range(n):
            caixa(d, cx - 200 + (k % 3) * 100, yl + 20 - 72 - (k // 3) * 80, 80, [LARANJA, YEL, GREEN, RED, AZUL, LARANJA][k])
        texto(ov, f"carga: {n} caixas", 56, cx, 560, YEL)
        mascote(ov, 160, 1530, 0.5, tg, "normal", lt)
    elif cid == "marca":
        agua(d, 1120, tg, a=170)
        navio(d, cx, 1140, 1.2, marca=True)
        e = back(min(1, max(0, (lt - 0.8) / 0.6)))
        if e > 0:
            mx, my = cx + 144, 1128
            d.line([(mx + 50, my - 130), (mx + 10, my - 50)], fill=YEL + (255,), width=10)
            texto(ov, "limite de carga", 64 * e + 1, cx + 60, 500, YEL)
        mascote(ov, 160, 1530, 0.5, tg, "feliz", lt)
    elif cid == "final":
        e2 = back(min(1, max(0, (lt - 0.3) / 0.5)))
        if e2 > 0:
            bw = 640 * max(0.01, e2)
            d.rounded_rectangle([cx - bw / 2, 520, cx + bw / 2, 670], radius=40, fill=(230, 30, 40, 255))
            if e2 > 0.6:
                d.polygon([(cx - 220, 560), (cx - 220, 630), (cx - 160, 595)], fill=WHITE + (255,))
                texto(ov, "Se inscreve!", 64, cx + 50, 550, WHITE)
            texto(ov, "Curioso em 60s", 64, cx, 695, WHITE)
        agua(d, 1150, tg, a=170)
        navio(d, cx, 1150 + 8 * math.sin(tg * 2), 0.8)
        mascote(ov, 540, 1440, 0.6, tg, "feliz", lt)
    d.rectangle([0, 0, int(W * tg / total), 14], fill=YEL + (255,))
    H0.legenda(ov, leg, lt)
    sub(ov, fala, lt, dur)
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
