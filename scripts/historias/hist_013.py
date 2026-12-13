"""Historinha hist_013 — "Como a geladeira gela?" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_013.py hist_013.mp4   (ou PREFIXO --preview)
Tudo desenhado por código. Reaproveita historia.py (legenda, sub, build) e gerador_quiz_v2.py.
Fatos (checados em 13/12/2026; sem números):
- Danfoss ("Como um refrigerador funciona") e Prepara Enem ("Física do funcionamento dos refrigeradores"):
  o fluido refrigerante evapora no evaporador (dentro) absorvendo calor; o compressor comprime o vapor,
  que esquenta; no condensador (grade atrás) ele libera calor para o ambiente e volta a líquido; o ciclo se repete.
- Catraca Livre: a geladeira precisa de espaço da parede porque o calor sai pela parte traseira.
- Evaporação resfria (por isso sair molhado da piscina dá frio) — física básica.
"""
import math, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, GREEN, font, ease, back, texto, mascote, fundo, formas

RED = (240, 70, 70)
BLUE = (90, 170, 255)
GEL, GEL2 = (235, 240, 245), (180, 190, 200)
CANO = (170, 120, 80)

CENAS = [
    ("gancho", "Sabia que a geladeira não cria frio? Ela tira o calor lá de dentro e joga pra fora.", "A geladeira não faz frio!"),
    ("piscina", "É como sair molhado da piscina: a água evapora da pele e leva o calor junto. Por isso dá frio.", "Evaporar rouba calor"),
    ("gas", "Nos canos da geladeira corre um fluido especial, que evapora com muita facilidade.", "Um fluido que evapora fácil"),
    ("dentro", "Lá dentro, ele evapora e puxa o calor dos alimentos. A temperatura cai.", "Dentro: puxa o calor"),
    ("compressor", "Aí o compressor, o motorzinho lá embaixo, aperta esse gás. Apertado, ele fica bem quente.", "O compressor aperta"),
    ("grade", "Na grade atrás da geladeira, ele solta esse calor na cozinha e volta a ser líquido.", "Atrás: solta o calor"),
    ("ciclo", "E o ciclo recomeça sem parar. Por isso a parte de trás fica morna e precisa de espaço da parede.", "Um ciclo sem fim"),
    ("final", "Quer mais histórias assim? Tão todas no YouTube. Se inscreve no Curioso em 60s!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "piscina": 3, "gas": 1, "dentro": 2, "compressor": 0, "grade": 3, "ciclo": 1, "final": 2}


def geladeira(d, x, y, w=360, h=620, aberta=0.0):
    """Geladeira de frente; x,y = canto superior esquerdo."""
    d.rounded_rectangle([x, y, x + w, y + h], radius=30, fill=GEL + (255,), outline=GEL2 + (255,), width=6)
    d.line([(x + 6, y + h * 0.33), (x + w - 6, y + h * 0.33)], fill=GEL2 + (255,), width=6)
    d.rounded_rectangle([x + w - 50, y + 40, x + w - 34, y + 140], radius=6, fill=GEL2 + (255,))
    d.rounded_rectangle([x + w - 50, y + h * 0.33 + 40, x + w - 34, y + h * 0.33 + 200], radius=6, fill=GEL2 + (255,))


def seta(d, x0, y0, x1, y1, cor, a=255, w=14):
    d.line([(x0, y0), (x1, y1)], fill=cor + (int(a),), width=w)
    ang = math.atan2(y1 - y0, x1 - x0)
    p = [(x1, y1), (x1 - 40 * math.cos(ang - 0.45), y1 - 40 * math.sin(ang - 0.45)),
         (x1 - 40 * math.cos(ang + 0.45), y1 - 40 * math.sin(ang + 0.45))]
    d.polygon(p, fill=cor + (int(a),))


def termometro(ov, d, x, y, nivel, cor):
    d.rounded_rectangle([x - 22, y, x + 22, y + 300], radius=22, fill=(255, 255, 255, 230))
    d.ellipse([x - 40, y + 270, x + 40, y + 350], fill=cor + (255,))
    top = y + 280 - 250 * max(0, min(1, nivel))
    d.rectangle([x - 10, top, x + 10, y + 290], fill=cor + (255,))


def onda(d, x, y, tg, cor, a=255, alt=120):
    pts = [(x + 14 * math.sin(k / 3 + tg * 6), y - k * alt / 12) for k in range(13)]
    d.line(pts, fill=cor + (int(a),), width=8)


def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    d.rectangle([0, 0, int(W * tg / total), 14], fill=YEL + (255,))
    p = lt / dur
    cx = W / 2
    if cid == "gancho":
        geladeira(d, 360, 620, 360, 700)
        # setas vermelhas saindo de dentro pra fora
        for k in range(3):
            q = ((tg * 0.8 + k / 3) % 1)
            x0 = 540; y0 = 800 + k * 170
            xe = x0 + (k - 1 + 0.001) * 40
            seta(d, x0 + 380 * q * (1 if k != 1 else -1), y0, x0 + (380 * q + 80) * (1 if k != 1 else -1), y0, RED, 255 * (1 - q))
        q = ease((p - 0.5) / 0.2)
        if q > 0:
            d.line([(300, 640), (780, 1300)], fill=RED + (int(220 * q),), width=16)
            texto(ov, "FRIO?", 70, 180, 700, BLUE, 255 * q)
        mascote(ov, 900, 1450, 0.57, tg, "pensando", lt)
    elif cid == "piscina":
        d.rectangle([0, 1250, W, 1620], fill=(40, 150, 210, 255))
        for k in range(5):
            yy = 1280 + k * 60
            d.line([(x, yy + 8 * math.sin(x / 50 + tg * 3 + k)) for x in range(0, W + 40, 40)], fill=(30, 120, 190, 255), width=5)
        # bonequinho saindo da água
        by = 1250 - 180 * ease(p / 0.3)
        d.ellipse([480, by - 330, 600, by - 210], fill=(240, 200, 160, 255))
        d.rounded_rectangle([470, by - 210, 610, by + 40], radius=40, fill=(240, 200, 160, 255))
        d.rectangle([470, by - 40, 610, by + 40], fill=(230, 80, 80, 255))
        # gotas evaporando com calor
        for k in range(6):
            q = (tg * 0.7 + k / 6) % 1
            x = 440 + k * 45 + 20 * math.sin(tg * 2 + k)
            y = by - 120 - 380 * q
            d.ellipse([x - 12, y - 16, x + 12, y + 16], fill=(170, 220, 255, int(255 * (1 - q))))
            if k % 2 == 0:
                onda(d, x + 30, y + 40, tg, RED, 200 * (1 - q), 80)
        texto(ov, "brrr!", 70, 800, 900 + 10 * math.sin(tg * 20), BLUE, 255 * ease((p - 0.45) / 0.15))
        mascote(ov, 190, 1000, 0.3, tg, "feliz", lt)
    elif cid == "gas":
        # cano em zigue-zague com bolinhas correndo
        pts = [(120, 700), (960, 700), (960, 900), (120, 900), (120, 1100), (960, 1100), (960, 1300), (120, 1300)]
        e = ease(p / 0.4)
        seg = [(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
        L = sum(math.dist(a, b) for a, b in seg)
        def ponto(s):
            for a, b in seg:
                l = math.dist(a, b)
                if s <= l:
                    return (a[0] + (b[0] - a[0]) * s / l, a[1] + (b[1] - a[1]) * s / l)
                s -= l
            return pts[-1]
        vis = []
        s = 0
        while s <= L * e:
            vis.append(ponto(s)); s += 20
        if len(vis) > 1:
            d.line(vis, fill=CANO + (255,), width=46, joint="curve")
            d.line(vis, fill=(205, 150, 100, 255), width=24, joint="curve")
        if e > 0.95:
            for k in range(14):
                x, y = ponto(((tg * 420) + k * L / 14) % L)
                d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=BLUE + (255,))
        texto(ov, "fluido refrigerante", 52, cx, 1420, (200, 230, 255), 255 * ease((p - 0.45) / 0.2))
        mascote(ov, 900, 560, 0.39, tg, "feliz", lt)
    elif cid == "dentro":
        # interior: prateleiras com comida, ar quente subindo para o cano azul no topo
        d.rounded_rectangle([170, 560, 910, 1480], radius=30, fill=(245, 248, 252, 255), outline=GEL2 + (255,), width=8)
        d.rectangle([210, 600, 870, 660], fill=(120, 190, 255, 255))  # evaporador
        texto(ov, "evaporador", 36, 540, 610, (20, 60, 120))
        for y in (950, 1250):
            d.rectangle([200, y, 880, y + 14], fill=GEL2 + (255,))
        d.ellipse([260, 860, 380, 950], fill=(230, 60, 60, 255))  # maçã
        d.rectangle([450, 820, 540, 950], fill=(250, 250, 250, 255), outline=(90, 160, 230, 255), width=6)  # leite
        d.ellipse([600, 1170, 760, 1250], fill=(250, 200, 60, 255))  # queijo
        for k in range(5):
            q = (tg * 0.6 + k / 5) % 1
            x = 300 + k * 120
            y0 = 1200 - 520 * q
            a = 255 * (1 - q)
            cor = (int(240 - 150 * q), int(70 + 100 * q), int(70 + 185 * q))
            onda(d, x, y0, tg + k, cor, a, 90)
        termometro(ov, d, 980, 900, 1 - 0.75 * ease((p - 0.2) / 0.6), (int(240 - 150 * ease(p)), 90, int(90 + 160 * ease(p))))
        mascote(ov, 540, 1560, 0.39, tg, "feliz", lt)
    elif cid == "compressor":
        # cilindro com pistão apertando bolinhas
        d.rounded_rectangle([290, 700, 790, 1300], radius=30, fill=(80, 80, 95, 255))
        d.rectangle([330, 740, 750, 1260], fill=(30, 30, 40, 255))
        e = ease(p / 0.6)
        py = 760 + 300 * e + 15 * math.sin(tg * 10) * (e > 0.99)
        d.rectangle([330, 740, 750, py], fill=(150, 150, 165, 255))
        d.rectangle([520, 600, 560, py], fill=(150, 150, 165, 255))
        espaco = 1260 - py
        quente = e
        cor = (int(90 + 150 * quente), int(170 - 100 * quente), int(255 - 185 * quente))
        for k in range(16):
            x = 370 + (k % 6) * 66 + 10 * math.sin(tg * (6 + 10 * quente) + k)
            y = py + 30 + ((k // 6) * espaco / 3.2) + 8 * math.cos(tg * (6 + 10 * quente) + k)
            if y < 1240:
                d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=cor + (255,))
        if quente > 0.6:
            for k in range(3):
                onda(d, 840 + k * 50, 1000, tg + k, RED, 255 * (quente - 0.6) / 0.4, 140)
        termometro(ov, d, 170, 850, 0.2 + 0.75 * e, (int(90 + 150 * e), 90, int(250 - 160 * e)))
        mascote(ov, 900, 1480, 0.48, tg, "pensando", lt)
    elif cid == "grade":
        # geladeira de costas com serpentina (condensador) soltando calor
        d.rounded_rectangle([290, 560, 790, 1460], radius=30, fill=(200, 205, 212, 255), outline=GEL2 + (255,), width=6)
        for k in range(12):
            y = 640 + k * 62
            d.line([(350, y), (730, y)], fill=(40, 40, 45, 255), width=12)
            if k < 11:
                xx = 730 if k % 2 == 0 else 350
                d.arc([xx - 31, y, xx + 31, y + 62], 270 if k % 2 == 0 else 90, 90 if k % 2 == 0 else 270, fill=(40, 40, 45, 255), width=12)
        e = ease(p / 0.5)
        # gotas: gás virando líquido ao descer pela grade
        for k in range(4):
            q = (tg * 0.5 + k / 4) % 1
            y = 640 + q * 700
            cor = (int(240 - 150 * q), int(90 + 80 * q), int(90 + 165 * q))
            d.ellipse([530 - 18, y - 18, 530 + 18, y + 18], fill=cor + (255,))
        for k in range(6):
            onda(d, 230 if k % 2 else 850, 1300 - k * 120, tg + k, RED, 230 * e, 110)
        texto(ov, "calor pra cozinha", 50, cx, 1530, (255, 200, 190), 255 * ease((p - 0.3) / 0.2))
    elif cid == "ciclo":
        R = 330
        cyy = 1050
        nomes = [("dentro", BLUE, -90), ("motor", (200, 200, 210), 0), ("grade", RED, 90), ("volta", GREEN, 180)]
        rot = tg * 50
        for i in range(4):
            a0 = math.radians(i * 90 - 90 + rot + 12)
            a1 = math.radians(i * 90 - 90 + rot + 78)
            arc_pts = [(cx + R * math.cos(a0 + (a1 - a0) * k / 20), cyy + R * math.sin(a0 + (a1 - a0) * k / 20)) for k in range(21)]
            d.line(arc_pts, fill=YEL + (255,), width=16)
            x1, y1 = arc_pts[-1]; x0, y0 = arc_pts[-3]
            seta(d, x0, y0, x1, y1, YEL, 255, 16)
        for i, (nm, cor, ang) in enumerate(nomes):
            a = math.radians(ang + rot)
            x = cx + R * math.cos(a); y = cyy + R * math.sin(a)
            d.ellipse([x - 75, y - 75, x + 75, y + 75], fill=cor + (255,))
            texto(ov, nm, 34, x, y - 20, (20, 20, 30))
        mascote(ov, cx, cyy - 60, 0.54, tg, "feliz", lt)
        q = ease((p - 0.55) / 0.2)
        if q > 0:
            d.rounded_rectangle([200, 1460, 880, 1560], radius=30, fill=YEL + (int(240 * q),))
            texto(ov, "deixe espaço da parede", 46, cx, 1482, (40, 30, 10), 255 * q)
    elif cid == "final":
        geladeira(d, 90, 1000, 260, 480)
        e2 = back((lt - 0.3) / 0.5)
        if e2 > 0:
            bx = W / 2; bwid = 560 * max(0.01, e2)
            d.rounded_rectangle([bx - bwid / 2, 560, bx + bwid / 2, 700], radius=36, fill=(230, 30, 40, 255))
            if e2 > 0.6:
                d.polygon([(bx - 220, 600), (bx - 220, 660), (bx - 170, 630)], fill=WHITE + (255,))
                texto(ov, "Se inscreve!", 60, bx + 30, 592, WHITE)
            texto(ov, "Curioso em 60s", 64, bx, 740, WHITE)
        mascote(ov, 600, 1100, 0.6, tg, "feliz", lt)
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
