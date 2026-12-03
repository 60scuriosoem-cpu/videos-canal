"""Historinha hist_003 — "Como o navio sobe a montanha no Canal do Panamá?" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_003.py hist_003.mp4
Tudo desenhado por código. Reaproveita historia.py (legenda, sub, build) e gerador_quiz_v2.py.
Fatos: 82 km, inaugurado em 1914, eclusas levam ao Lago Gatún (artificial) ~26 m acima do mar,
3 câmaras de ~8 m em Gatún, enchem só por gravidade (sem bombas), ~200 milhões de litros de água doce
por travessia, travessia de 8 a 10 horas.
"""
import math, os, random, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, GREEN, font, ease, back, texto, mascote, fundo, formas

WATER, WATER2 = (40, 130, 220), (25, 95, 180)
LAND, LAND2 = (90, 160, 80), (60, 120, 55)
CONC = (175, 175, 185)
RED = (230, 60, 60)

CENAS = [
    ("gancho", "Como um navio gigante atravessa um país cheio de morros? No Canal do Panamá, ele sobe 26 metros num elevador de água!", "Navio que SOBE morro?"),
    ("atalho", "Antes de 1914, ir do Atlântico ao Pacífico era dar a volta na América do Sul. O canal, de 82 quilômetros, faz isso em 8 a 10 horas.", "Um atalho de 82 km"),
    ("lago", "No caminho tinha morro. Então os engenheiros represaram um rio e criaram um lago artificial, o Gatún, 26 metros acima do mar.", "Um lago lá no alto"),
    ("eclusa", "O navio entra numa câmara, a eclusa. As comportas fecham, a água entra, e o navio sobe junto.", "Elevador de água"),
    ("degraus", "Em Gatún são três câmaras, cada uma sobe uns 8 metros. Depois do lago, ele desce do mesmo jeito.", "3 degraus até o lago"),
    ("gravidade", "E nenhuma bomba empurra a água: ela desce do lago para as câmaras só pela gravidade.", "Zero bombas: gravidade"),
    ("agua", "O preço? Cerca de 200 milhões de litros de água doce por navio, que vão parar no mar.", "200 milhões de litros"),
    ("final", "Mais histórias de engenharia no canal Curioso em 60s, no YouTube. Se inscreve!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 1, "atalho": 0, "lago": 2, "eclusa": 1, "degraus": 0, "gravidade": 2, "agua": 1, "final": 0}


def navio(d, cx, by, s=1.0, cor=(220, 70, 60)):
    """navio de perfil, quilha em (cx, by)."""
    L = 300 * s
    d.polygon([(cx - L / 2, by - 60 * s), (cx + L / 2 + 30 * s, by - 60 * s), (cx + L / 2 - 10 * s, by), (cx - L / 2 + 20 * s, by)],
              fill=(40, 45, 60, 255))
    d.rectangle([cx - L / 2, by - 66 * s, cx + L / 2 + 30 * s, by - 56 * s], fill=cor + (255,))
    cols = [(240, 170, 40), (60, 170, 90), (60, 120, 220), (230, 80, 80)]
    for k in range(5):
        x = cx - L / 2 + 20 * s + k * 46 * s
        d.rectangle([x, by - 106 * s, x + 42 * s, by - 68 * s], fill=cols[k % 4] + (255,))
    d.rectangle([cx + L / 2 - 40 * s, by - 150 * s, cx + L / 2 + 5 * s, by - 66 * s], fill=WHITE + (255,))
    d.rectangle([cx + L / 2 - 32 * s, by - 140 * s, cx + L / 2 - 3 * s, by - 126 * s], fill=(80, 150, 220, 255))


def onda(d, x0, x1, y, t, cor=WATER, fundo_y=None):
    pts = [(x, y + 6 * math.sin(x / 40 + t * 3)) for x in range(int(x0), int(x1) + 1, 20)]
    pts += [(x1, fundo_y or y + 400), (x0, fundo_y or y + 400)]
    d.polygon(pts, fill=cor + (255,))


def seta(d, x0, y0, x1, y1, cor, w=10):
    d.line([(x0, y0), (x1, y1)], fill=cor + (255,), width=w)
    a = math.atan2(y1 - y0, x1 - x0)
    d.polygon([(x1, y1), (x1 - 34 * math.cos(a - 0.45), y1 - 34 * math.sin(a - 0.45)),
               (x1 - 34 * math.cos(a + 0.45), y1 - 34 * math.sin(a + 0.45))], fill=cor + (255,))


def tracejado(d, pts, cor, w=8, on=26, off=18, prog=1.0):
    """polilinha tracejada desenhada até a fração prog do comprimento."""
    segs = list(zip(pts[:-1], pts[1:]))
    tot = sum(math.dist(a, b) for a, b in segs); lim = tot * prog; acc = 0.0
    for a, b in segs:
        L = math.dist(a, b); s = 0.0
        while s < L and acc + s < lim:
            e = min(L, s + on, lim - acc)
            p0 = (a[0] + (b[0] - a[0]) * s / L, a[1] + (b[1] - a[1]) * s / L)
            p1 = (a[0] + (b[0] - a[0]) * e / L, a[1] + (b[1] - a[1]) * e / L)
            d.line([p0, p1], fill=cor + (255,), width=w)
            s += on + off
        acc += L
    return None


# contorno simplificado (bem estilizado) das Américas para o "mapa" do atalho
AMS = [(330, 440), (470, 430), (520, 520), (470, 640), (520, 760), (560, 800),  # América do Norte/Central
       (600, 840), (740, 900), (800, 1010), (760, 1150), (660, 1300), (600, 1460), (560, 1520),
       (530, 1450), (540, 1260), (500, 1080), (470, 930), (520, 860), (470, 780), (420, 660), (330, 560)]
PANAMA = (560, 845)


def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    d.rectangle([0, 0, int(W * tg / total), 14], fill=YEL + (255,))
    p = lt / dur
    if cid == "gancho":
        # perfil: mar - morro - mar, navio subindo a encosta em degraus
        d.rounded_rectangle([60, 430, W - 60, 1560], radius=50, fill=(150, 200, 250, 255))
        d.polygon([(60, 1250), (300, 1250), (420, 980), (660, 980), (780, 1250), (W - 60, 1250), (W - 60, 1560), (60, 1560)],
                  fill=LAND + (255,))
        onda(d, 60, 300, 1250, tg, fundo_y=1560); onda(d, 780, W - 60, 1250, tg, fundo_y=1560)
        e = ease(p / 0.8)
        x = 160 + 400 * e
        by = 1250 if x < 300 else (1250 - 270 * (x - 300) / 140 if x < 440 else 980)
        navio(d, x, by, 0.6)
        texto(ov, "+26 m", 80 * back(lt / 0.6) + 1, 540, 740, YEL)
        texto(ov, "?", 200 * back((lt - 0.4) / 0.5) + 1, 860, 520, YEL)
        mascote(ov, 860, 1420, 0.65, tg, "pensando")
    elif cid == "atalho":
        d.rounded_rectangle([60, 420, W - 60, 1560], radius=50, fill=WATER2 + (255,))
        d.polygon(AMS, fill=LAND + (255,))
        texto(ov, "Atlântico", 40, 870, 640, WHITE)
        texto(ov, "Pacífico", 40, 230, 1120, WHITE)
        # rota longa: volta pela América do Sul (vermelha) — depois a curta pelo Panamá (amarela)
        longa = [(900, 760), (880, 1000), (820, 1300), (640, 1560 - 20), (480, 1540), (430, 1300), (300, 1000), (250, 900)]
        tracejado(d, longa, RED, 9, prog=ease(p / 0.45))
        if p > 0.15:
            texto(ov, "semanas", 46, 790, 1410, (255, 200, 200), 255 * ease((p - 0.25) / 0.2))
        e2 = ease((p - 0.5) / 0.3)
        if e2 > 0:
            d.line([(900, 760), (900 - 340 * min(1, e2 * 1.3), 760 + 85 * min(1, e2 * 1.3))], fill=YEL + (255,), width=14)
            d.line([(PANAMA[0], PANAMA[1]), (PANAMA[0] - 300 * max(0, e2 * 1.3 - 0.3), PANAMA[1] + 55 * max(0, e2 * 1.3 - 0.3))],
                   fill=YEL + (255,), width=14)
            d.ellipse([PANAMA[0] - 22, PANAMA[1] - 22, PANAMA[0] + 22, PANAMA[1] + 22], fill=YEL + (255,))
            texto(ov, "8 a 10 horas", 54, 330, 700, YEL, 255 * e2)
        texto(ov, "1914", 70, 230, 480, WHITE, 255 * ease(p / 0.2))
    elif cid == "lago":
        d.rounded_rectangle([60, 420, W - 60, 1560], radius=50, fill=(150, 200, 250, 255))
        # morro original (some) e lago aparecendo no alto entre represas
        sea = 1350
        onda(d, 60, 260, sea, tg, fundo_y=1560); onda(d, 820, W - 60, sea, tg, fundo_y=1560)
        d.polygon([(260, sea), (380, 1030), (700, 1030), (820, sea), (820, 1560), (260, 1560)], fill=LAND + (255,))
        e = ease((p - 0.2) / 0.5)
        lake = 1100 - 0 * e
        if e > 0:
            top = 1100 - 80 * e
            d.rectangle([380, top, 700, 1100], fill=WATER + (255,))
            d.rectangle([360, top - 20, 392, 1110], fill=CONC + (255,))  # represas
            d.rectangle([688, top - 20, 720, 1110], fill=CONC + (255,))
            texto(ov, "Lago Gatún", 46, 540, top + 6, WHITE, 255 * e)
        # régua de 26 m
        e3 = ease((p - 0.55) / 0.3)
        if e3 > 0:
            seta(d, 940, sea, 940, sea - 330 * e3, YEL, 10)
            texto(ov, "26 m", 60, 940, sea - 420 * e3 if e3 > 0.3 else sea - 120, YEL, 255 * e3)
        texto(ov, "nível do mar", 40, 160, sea + 60, WHITE)
        mascote(ov, 200, 760, 0.6, tg, "feliz" if p > 0.5 else "pensando", lt)
    elif cid == "eclusa":
        # câmara em corte: navio entra, comporta fecha, água sobe
        x0, x1, y0, y1 = 140, 940, 600, 1450
        lvl0, lvl1 = 1320, 900
        e_in = ease(p / 0.3); e_g = ease((p - 0.28) / 0.1); e_up = ease((p - 0.4) / 0.5)
        lvl = lvl0 - (lvl0 - lvl1) * e_up
        d.rectangle([x0 - 40, y0, x0, y1 + 40], fill=CONC + (255,))
        d.rectangle([x1, y0, x1 + 40, y1 + 40], fill=CONC + (255,))
        d.rectangle([x0 - 40, y1, x1 + 40, y1 + 40], fill=CONC + (255,))
        d.rectangle([x0, lvl, x1, y1], fill=WATER + (255,))
        for k in range(5):
            yy = lvl + 30 + k * 60
            if yy < y1 - 10:
                d.line([(x0 + 20, yy), (x1 - 20, yy + 6 * math.sin(tg * 4 + k))], fill=(90, 170, 240, 255), width=4)
        bx = -200 + 740 * e_in
        navio(d, bx, lvl + 30, 0.9)
        # comporta (desce da direita da tela à esquerda da câmara)
        gh = (y1 - y0) * e_g
        d.rectangle([x0 - 10, y1 - gh, x0 + 22, y1], fill=(120, 80, 50, 255))
        if e_up > 0:
            for k in range(3):  # bolhas de água entrando pelo fundo
                fx = 300 + k * 220; fy = y1 - ((tg * 200 + k * 80) % max(10, y1 - lvl))
                d.ellipse([fx - 12, fy - 12, fx + 12, fy + 12], fill=(200, 230, 255, 200))
            seta(d, 1000, lvl0, 1000, lvl0 - (lvl0 - lvl1) * e_up, YEL, 10)
        if e_up <= 0:
            texto(ov, "comporta fecha", 44, W / 2, 470, WHITE, 255 * e_g)
        else:
            texto(ov, "a água sobe!", 56, W / 2, 470, YEL, 255 * min(1, e_up * 3))
        mascote(ov, 900, 1560, 0.55, tg, "feliz" if e_up > 0.5 else "normal", lt)
    elif cid == "degraus":
        # 3 câmaras em escada (8 m cada) + lago; navio sobe degrau a degrau
        base = 1400; step = 140; cw = 230
        xs = [100 + k * cw for k in range(4)]
        for k in range(3):
            top = base - step * (k + 1)
            d.rectangle([xs[k], top, xs[k] + cw, base + 80], fill=CONC + (255,))
            d.rectangle([xs[k] + 8, top - 0, xs[k] + cw - 8, base + 80], fill=(150, 150, 160, 255))
            d.rectangle([xs[k] + 8, top - 60, xs[k] + cw - 8, top], fill=WATER + (255,))
            texto(ov, "+8 m", 40, xs[k] + cw / 2, top + 20, WHITE)
        d.rectangle([xs[3], base - step * 3 - 60, W - 60, base + 80], fill=WATER2 + (255,))
        texto(ov, "lago", 48, (xs[3] + W - 60) / 2, base - step * 3 + 30, WHITE)
        onda(d, 60, xs[0], base, tg, fundo_y=base + 200)
        # posição do navio ao longo dos degraus
        q = min(3.999, ease(p / 0.9) * 4)
        k = int(q); f = q - k
        cx = xs[0] - cw / 2 + cw * (k + ease(min(1, f * 1.6)))
        lv = base - step * min(3, k + ease(max(0, f * 1.6 - 0.6))) - (60 if k > 0 or f > 0.6 else 0)
        navio(d, cx + 40, lv, 0.42)
        texto(ov, f"{int(round(8 * min(3, q)))} m", 70, 280, 520, YEL)
        mascote(ov, 880, 640, 0.55, tg, "feliz", lt)
    elif cid == "gravidade":
        # lago no alto, tubulação descendo até a câmara; setas animadas
        d.rectangle([600, 560, W - 60, 820], fill=WATER + (255,))
        texto(ov, "lago (alto)", 44, 810, 600, WHITE)
        d.rectangle([120, 1180, 560, 1460], fill=CONC + (255,))
        e = ease((p - 0.1) / 0.6)
        d.rectangle([140, 1440 - 220 * e, 540, 1440], fill=WATER + (255,))
        texto(ov, "câmara", 44, 340, 1480, WHITE)
        pipe = [(640, 820), (640, 1050), (330, 1050), (330, 1180)]
        d.line(pipe, fill=(90, 90, 100, 255), width=48, joint="curve")
        d.line(pipe, fill=(60, 140, 230, 255), width=30, joint="curve")
        for k in range(5):  # gotas descendo pela tubulação
            f = (tg * 0.6 + k / 5) % 1.0
            segL = [math.dist(a, b) for a, b in zip(pipe[:-1], pipe[1:])]; L = sum(segL) * f
            for (a, b), sl in zip(zip(pipe[:-1], pipe[1:]), segL):
                if L <= sl:
                    x = a[0] + (b[0] - a[0]) * L / sl; y = a[1] + (b[1] - a[1]) * L / sl
                    d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=(220, 240, 255, 255)); break
                L -= sl
        # bomba riscada
        bx, by = 830, 1250
        d.rounded_rectangle([bx - 110, by - 80, bx + 110, by + 80], radius=24, fill=(120, 120, 130, 255))
        texto(ov, "bomba", 40, bx, by - 22, WHITE)
        if p > 0.45:
            r = ease((p - 0.45) / 0.2)
            d.line([(bx - 140, by - 110), (bx - 140 + 280 * r, by - 110 + 220 * r)], fill=RED + (255,), width=16)
            d.line([(bx + 140, by - 110), (bx + 140 - 280 * r, by - 110 + 220 * r)], fill=RED + (255,), width=16)
        texto(ov, "só gravidade", 56, 300, 470, YEL, 255 * ease((p - 0.6) / 0.2))
        mascote(ov, 830, 1470, 0.5, tg, "feliz", lt)
    elif cid == "agua":
        # contador subindo + piscinas olímpicas enchendo (comparação visual, sem número extra)
        n = int(200 * ease(p / 0.7))
        texto(ov, f"{n} milhões", 110 * min(1, 0.7 + 0.3 * back(lt / 0.5)), W / 2, 520, YEL)
        texto(ov, "de litros por navio", 52, W / 2, 660, WHITE)
        # grande tanque escoando para o mar
        d.rectangle([180, 800, 520, 1200], fill=CONC + (255,))
        lvl = 820 + 360 * ease(p / 0.9)
        d.rectangle([196, lvl, 504, 1184], fill=WATER + (255,))
        texto(ov, "água doce", 40, 350, 1215, WHITE)
        onda(d, 600, W - 60, 1300, tg, cor=WATER2, fundo_y=1560)
        texto(ov, "mar", 50, 830, 1420, WHITE)
        for k in range(6):
            f = (tg * 0.8 + k / 6) % 1.0
            x = 520 + 220 * f; y = 1150 + 150 * f * f
            d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=(120, 190, 255, 255))
        mascote(ov, 830, 1050, 0.55, tg, "pensando")
    elif cid == "final":
        d.rounded_rectangle([60, 430, W - 60, 1560], radius=50, fill=(150, 200, 250, 255))
        onda(d, 60, W - 60, 1200, tg, fundo_y=1560)
        navio(d, 200 + (tg * 80) % 900, 1215, 0.6)
        e2 = back((lt - 0.3) / 0.5)
        if e2 > 0:
            cx = W / 2; bw = 560 * max(0.01, e2)
            d.rounded_rectangle([cx - bw / 2, 560, cx + bw / 2, 700], radius=36, fill=(230, 30, 40, 255))
            if e2 > 0.6:
                d.polygon([(cx - 220, 600), (cx - 220, 660), (cx - 170, 630)], fill=WHITE + (255,))
                texto(ov, "Se inscreve!", 60, cx + 30, 592, WHITE)
            texto(ov, "Curioso em 60s", 64, cx, 740, WHITE)
        mascote(ov, W / 2, 960, 0.8, tg, "feliz", lt)
    H0.legenda(ov, leg, lt)
    H0.sub(ov, fala, lt, dur)
    texto(ov, "@curiosoem60s.br", 40, W / 2, 1830, (190, 175, 230), 220)
    im.alpha_composite(ov)
    return im.convert("RGB")


if __name__ == "__main__":
    H0.CENAS = CENAS
    H0.frame = frame
    if len(sys.argv) > 2 and sys.argv[2] == "--preview":
        # renderiza 1 quadro por cena (meio da cena) para conferência rápida
        out = sys.argv[1]
        for i, (cid, fala, leg) in enumerate(CENAS):
            for frac in (0.25, 0.85):
                frame(cid, fala, leg, 4.0 * frac, 4.0, 10 + i * 4 + frac, 40).save(f"{out}_{i}_{cid}_{int(frac*100)}.png")
    else:
        print(f"duração: {H0.build(sys.argv[1]):.1f}s")
