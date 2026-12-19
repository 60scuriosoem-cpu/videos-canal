"""Historinha hist_016 — "O velcro nasceu de um passeio com cachorro" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_016.py hist_016.mp4   (ou PREFIXO --preview)
Tudo desenhado por código. Reaproveita historia.py (legenda, sub, build) e gerador_quiz_v2.py.
Fatos (checados em 19/12/2026):
- WIPO (The Velcro IP story): 1941, caçada nas montanhas do Jura com o cachorro; carrapicho (bardana) com
  centenas de ganchinhos; algodão no início, náilon funcionou melhor; quase 8 anos de P&D com um tecelão francês;
  patente suíça pedida em 1951 (concedida 1954); nome = velours (veludo) + crochet (gancho); Apollo 11 usou velcro.
- History.com: microscópio, ganchinhos; NASA nas missões Apollo. Lemelson-MIT: náilon foi o melhor material.
"""
import math, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, GREEN, ease, back, texto, mascote, fundo, formas

RED = (240, 70, 70)
VERDE_C = (120, 160, 60)
MARROM = (150, 105, 60)
CINZA = (90, 95, 110)

CENAS = [
    ("gancho", "Sabe aquele fecho que faz rrrec no tênis? Ele nasceu de um passeio com um cachorro.", "Ideia de um passeio?!"),
    ("passeio", "Em 1941, o engenheiro suíço George de Mestral voltou de uma caçada nas montanhas, ele e o cachorro cheios de carrapichos.", "1941: cheio de carrapicho"),
    ("micro", "Curioso, ele olhou um carrapicho no microscópio. E viu centenas de ganchinhos minúsculos.", "Centenas de ganchinhos"),
    ("encaixe", "Esses ganchinhos agarravam em qualquer laço: no pelo do cachorro e nos fios da roupa.", "Gancho + laço = grudou"),
    ("testes", "Ele quis copiar a ideia num tecido. O algodão gastava rápido, o náilon funcionou bem melhor. Foram quase oito anos de testes.", "Quase 8 anos de testes"),
    ("nome", "O nome veio do francês: velours, que é veludo, e crochet, que é gancho. Velcro!", "VELours + CROchet"),
    ("espaco", "Patenteado nos anos cinquenta, ele foi parar até no espaço, nas missões Apollo da NASA.", "Foi até pro espaço!"),
    ("final", "Quer mais histórias assim? Tão todas no YouTube. Se inscreve no Curioso em 60s!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "passeio": 1, "micro": 2, "encaixe": 3, "testes": 1, "nome": 0, "espaco": 2, "final": 3}


def carrapicho(d, x, y, r, rot=0.0, cor=VERDE_C):
    d.ellipse([x - r, y - r, x + r, y + r], fill=cor + (255,))
    for k in range(14):
        a = rot + k * 2 * math.pi / 14
        x1, y1 = x + r * 1.45 * math.cos(a), y + r * 1.45 * math.sin(a)
        d.line([(x + r * 0.8 * math.cos(a), y + r * 0.8 * math.sin(a)), (x1, y1)], fill=cor + (255,), width=max(2, int(r * 0.14)))
        # pontinha em gancho
        d.line([(x1, y1), (x1 + r * 0.25 * math.cos(a + 1.9), y1 + r * 0.25 * math.sin(a + 1.9))], fill=cor + (255,), width=max(2, int(r * 0.12)))


def gancho_px(d, x, y, s, cor=VERDE_C, w=6):
    """Um ganchinho: haste vertical subindo e curva no topo."""
    d.line([(x, y), (x, y - 60 * s)], fill=cor + (255,), width=w)
    d.arc([x - 30 * s, y - 90 * s, x + 30 * s, y - 30 * s], 180, 360, fill=cor + (255,), width=w)
    d.line([(x + 30 * s, y - 60 * s), (x + 26 * s, y - 45 * s)], fill=cor + (255,), width=w)


def laco(d, x, y, s, cor=(240, 240, 250), w=6):
    d.arc([x - 34 * s, y - 70 * s, x + 34 * s, y + 10 * s], 180, 360, fill=cor + (255,), width=w)
    d.line([(x - 34 * s, y - 30 * s), (x - 34 * s, y)], fill=cor + (255,), width=w)
    d.line([(x + 34 * s, y - 30 * s), (x + 34 * s, y)], fill=cor + (255,), width=w)


def cachorro(d, x, y, s, t, burrs=0):
    """Cachorro genérico de formas simples, andando."""
    cor, esc = (205, 150, 90), (160, 105, 55)
    for k, ph in enumerate((0, math.pi, math.pi / 2, 3 * math.pi / 2)):
        lx = x + (-110 + k * 70) * s
        sw = 18 * s * math.sin(t * 8 + ph)
        d.line([(lx, y + 30 * s), (lx + sw, y + 120 * s)], fill=esc + (255,), width=int(22 * s))
    d.ellipse([x - 150 * s, y - 50 * s, x + 130 * s, y + 70 * s], fill=cor + (255,))
    d.line([(x - 140 * s, y - 10 * s), (x - 210 * s, y - 70 * s + 15 * s * math.sin(t * 10))], fill=cor + (255,), width=int(20 * s))
    d.ellipse([x + 80 * s, y - 130 * s, x + 220 * s, y - 10 * s], fill=cor + (255,))
    d.ellipse([x + 180 * s, y - 80 * s, x + 245 * s, y - 35 * s], fill=cor + (255,))
    d.ellipse([x + 225 * s, y - 75 * s, x + 250 * s, y - 52 * s], fill=(40, 30, 30, 255))
    d.ellipse([x + 90 * s, y - 120 * s, x + 135 * s, y - 30 * s], fill=esc + (255,))
    d.ellipse([x + 160 * s, y - 105 * s, x + 180 * s, y - 85 * s], fill=(30, 30, 30, 255))
    pos = [(-90, -20), (-30, 20), (30, -30), (70, 30), (-120, 30), (0, -10), (100, -60), (-60, 50)]
    for i in range(min(burrs, len(pos))):
        carrapicho(d, x + pos[i][0] * s, y + pos[i][1] * s, 14 * s, t)


def montanhas(d, base):
    d.polygon([(-50, base), (250, base - 520), (560, base)], fill=(90, 110, 140, 255))
    d.polygon([(250, base - 520), (190, base - 430), (310, base - 430)], fill=(245, 245, 255, 255))
    d.polygon([(380, base), (760, base - 640), (1130, base)], fill=(70, 90, 125, 255))
    d.polygon([(760, base - 640), (690, base - 530), (830, base - 530)], fill=(245, 245, 255, 255))
    d.rectangle([0, base, W, base + 120], fill=(80, 140, 70, 255))


def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    d.rectangle([0, 0, int(W * tg / total), 14], fill=YEL + (255,))
    p = lt / dur
    cx = W / 2
    if cid == "gancho":
        # duas tiras se abrindo e fechando (tênis)
        g = 0.5 + 0.5 * math.sin(tg * 3)
        d.rounded_rectangle([180, 760, 900, 880], radius=30, fill=(60, 60, 75, 255))
        y2 = 900 + 220 * g
        d.rounded_rectangle([180, y2, 900, y2 + 120], radius=30, fill=(230, 80, 60, 255))
        for k in range(10):
            gancho_px(d, 220 + k * 72, y2 + 10, 0.35, (255, 210, 190), 4)
        if g > 0.6:
            texto(ov, "rrrec!", 110, cx, 1250 + 20 * math.sin(tg * 9), YEL)
        mascote(ov, 830, 1450, 0.6, tg, "pensando", lt)
    elif cid == "passeio":
        montanhas(d, 1420)
        x = -200 + 900 * ease(min(1, p / 0.8))
        n = int(8 * ease(min(1, p / 0.8)))
        cachorro(d, x, 1360, 1.0, tg, n)
        for k in range(5):  # arbustos de carrapicho
            bx = 120 + k * 210
            carrapicho(d, bx, 1470 + 10 * (k % 2), 18, tg * 0.3)
        d.rounded_rectangle([cx - 160, 560, cx + 160, 690], radius=30, fill=(25, 25, 35, 235), outline=YEL + (255,), width=6)
        texto(ov, "1941", 96, cx, 570, YEL)
        texto(ov, "montanhas da Suíça", 46, cx, 720, WHITE)
    elif cid == "micro":
        # microscópio simples à esquerda, zoom à direita
        d.rectangle([150, 1450, 420, 1490], fill=CINZA + (255,))
        d.line([(285, 1450), (285, 1200)], fill=CINZA + (255,), width=26)
        d.polygon([(230, 1000), (300, 980), (330, 1220), (260, 1240)], fill=(200, 200, 215, 255))
        d.rectangle([200, 1300, 370, 1320], fill=(170, 170, 185, 255))
        carrapicho(d, 285, 1290, 10)
        z = ease(min(1, p / 0.4))
        R = 300 * z + 1
        cxz, cyz = 700, 1050
        d.ellipse([cxz - R, cyz - R, cxz + R, cyz + R], fill=(235, 245, 230, 255), outline=YEL + (255,), width=10)
        if z > 0.5:
            carrapicho(d, cxz, cyz, 110 * z, tg * 0.4)
            # ganchos destacados na borda
            for k in range(14):
                a = tg * 0.4 + k * 2 * math.pi / 14
                hx, hy = cxz + 160 * z * math.cos(a), cyz + 160 * z * math.sin(a)
                d.ellipse([hx - 8, hy - 8, hx + 8, hy + 8], outline=RED + (255,), width=3)
        d.line([(340, 1100), (cxz - R, cyz)], fill=YEL + (180,), width=5)
        if p > 0.45:
            texto(ov, "ganchinhos!", 70 * min(1, back((p - 0.45) / 0.15)) + 1, 650, 600, YEL)
        mascote(ov, 150, 760, 0.45, tg, "feliz", lt)
    elif cid == "encaixe":
        # fileira de ganchos sobe, fileira de laços desce, se encontram
        e = ease(min(1, p / 0.5))
        yl = 640 + 380 * e
        yh = 1500 - 430 * e
        d.rectangle([120, yl - 90, 960, yl - 70], fill=(200, 200, 220, 255))
        d.rectangle([120, yh, 960, yh + 20], fill=VERDE_C + (255,))
        for k in range(8):
            x = 180 + k * 105
            laco(d, x, yl - 70 + 70, 1.0)  # laços pendurados (abertos p/ baixo)
            gancho_px(d, x + 10, yh, 1.0)
        texto(ov, "laços", 50, cx, yl - 160, WHITE)
        if p <= 0.55:
            texto(ov, "ganchos", 50, cx, yh + 40, VERDE_C)
        if p > 0.55:
            texto(ov, "GRUDOU!", 120 * min(1, back((p - 0.55) / 0.15)) + 1, cx, 1250, YEL)
        mascote(ov, 900, 470, 0.4, tg, "feliz", lt)
    elif cid == "testes":
        # dois tecidos: algodão desfiando (X) e náilon firme (✓); anos subindo
        d.rounded_rectangle([110, 640, 500, 1100], radius=24, fill=(240, 235, 220, 255))
        for k in range(8):
            yy = 680 + k * 52
            off = 20 * math.sin(tg * 4 + k) * ease(min(1, p / 0.4))
            d.line([(150, yy), (460 + off, yy + off)], fill=(190, 180, 160, 255), width=5)
        texto(ov, "algodão", 54, 305, 1130, WHITE)
        d.rounded_rectangle([580, 640, 970, 1100], radius=24, fill=(80, 130, 220, 255))
        for k in range(8):
            gancho_px(d, 620 + k * 45, 1060, 0.45, (230, 240, 255), 4)
        texto(ov, "náilon", 54, 775, 1130, WHITE)
        if p > 0.3:
            d.line([(150, 680), (460, 1060)], fill=RED + (255,), width=16)
            d.line([(460, 680), (150, 1060)], fill=RED + (255,), width=16)
        if p > 0.45:
            d.line([(660, 900), (740, 990), (900, 760)], fill=GREEN + (255,), width=22)
        anos = 1 + int(7 * ease(min(1, p / 0.85)))
        d.rounded_rectangle([cx - 290, 1260, cx + 290, 1400], radius=30, fill=(25, 25, 35, 235), outline=YEL + (255,), width=6)
        texto(ov, f"{anos} {'ano' if anos == 1 else 'anos'} de testes", 54, cx, 1295, YEL)
        mascote(ov, 900, 1530, 0.45, tg, "pensando" if p < 0.5 else "feliz", lt)
    elif cid == "nome":
        a1 = ease(min(1, p / 0.25))
        a2 = ease(min(1, max(0, p - 0.25) / 0.25))
        a3 = back(min(1, max(0, p - 0.55) / 0.2))
        texto(ov, "VELours", 110, cx, 640, WHITE, 255 * a1)
        texto(ov, "= veludo", 50, cx, 770, (200, 200, 230), 255 * a1)
        texto(ov, "CROchet", 110, cx, 880, WHITE, 255 * a2)
        texto(ov, "= gancho", 50, cx, 1010, (200, 200, 230), 255 * a2)
        if a3 > 0:
            d.rounded_rectangle([cx - 330, 1130, cx + 330, 1330], radius=40, fill=(25, 25, 35, 235), outline=YEL + (255,), width=8)
            texto(ov, "VELCRO", 140 * max(0.05, min(1.1, a3)), cx, 1150, YEL)
        mascote(ov, 880, 1500, 0.5, tg, "feliz", lt)
    elif cid == "espaco":
        for k in range(40):
            sx = (k * 137) % W
            sy = 480 + (k * 211) % 1100
            r = 2 + (k % 3)
            d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 255, 255, 180 + 70 * (k % 2)))
        # parede da cápsula com tiras e objetos presos/flutuando
        d.rounded_rectangle([140, 640, 940, 1400], radius=40, fill=(200, 205, 215, 255), outline=(120, 125, 140, 255), width=10)
        for k, (ox, oy, cor) in enumerate(((260, 760, (230, 80, 60)), (520, 900, (60, 160, 230)), (760, 1080, (240, 190, 60)), (360, 1180, (110, 200, 120)))):
            d.rectangle([ox - 50, oy - 14, ox + 50, oy + 14], fill=VERDE_C + (255,))
            stuck = p > 0.2 + k * 0.12
            fy = oy - 40 if stuck else oy - 40 - 120 + 30 * math.sin(tg * 2 + k)
            d.rounded_rectangle([ox - 60, fy - 90, ox + 60, fy], radius=16, fill=cor + (255,))
        texto(ov, "missões Apollo", 60, cx, 1440, YEL)
        texto(ov, "patente: anos 1950", 44, cx, 560, WHITE)
        mascote(ov, 900, 1560, 0.4, tg, "feliz", lt)
    elif cid == "final":
        carrapicho(d, 200, 1300, 60, tg)
        e2 = back((lt - 0.3) / 0.5)
        if e2 > 0:
            bw = 560 * max(0.01, e2)
            d.rounded_rectangle([cx - bw / 2 + 60, 600, cx + bw / 2 + 60, 740], radius=36, fill=(230, 30, 40, 255))
            if e2 > 0.6:
                d.polygon([(cx - 160, 640), (cx - 160, 700), (cx - 110, 670)], fill=WHITE + (255,))
                texto(ov, "Se inscreve!", 60, cx + 90, 632, WHITE)
            texto(ov, "Curioso em 60s", 64, cx + 60, 780, WHITE)
        mascote(ov, 700, 1220, 1.0, tg, "feliz", lt)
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
