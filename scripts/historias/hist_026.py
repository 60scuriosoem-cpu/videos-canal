"""Historinha hist_026 — "Por que os fogos de artifício têm cores?" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_026.py hist_026.mp4   (ou PREFIXO --preview)
Fatos (checados em 30/12/2026):
- cor vem de compostos metálicos: estrôncio = vermelho, bário = verde, cobre = azul, sódio = amarelo
  (Lance! 20/12/2026, com infográfico do USGS e dados da American Physical Society);
- o azul é o mais difícil: o cobre só brilha bem numa faixa estreita de temperatura (quente demais,
  outras emissões encobrem a cor);
- o calor excita os elétrons dos átomos; ao voltarem, liberam a energia como luz de cor própria de cada
  elemento (mesmo princípio do teste de chama — Prepara Enem / InfoEscola);
- a pólvora (e os primeiros fogos) surgiu na China;
- Réveillon 2027 em Copacabana: 24 mil disparos de 19 balsas, 12 minutos de fogos (Diário do Rio, 22/12/2026).
"""
import math, os, sys, random
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, GREEN, ease, back, texto, mascote, fundo, formas

RED = (245, 60, 70)
VERDE = (70, 230, 110)
AZUL = (70, 140, 255)
AMARELO = (255, 220, 60)
LARANJA = (255, 150, 50)
CEU = (12, 14, 40)

CENAS = [
    ("gancho", "Por que os fogos de artifício têm tantas cores?", "Por que os fogos têm cores?"),
    ("polvora", "Todo fogo de artifício tem pólvora, que surgiu na China. Sozinha, ela faz o estouro e só um brilho amarelado.", "Pólvora: só o estouro"),
    ("estrelas", "A cor vem de bolinhas dentro da bomba, as estrelas. Elas são feitas com pó de metais.", "O segredo: pó de metal"),
    ("atomo", "Com o calor, os elétrons dos átomos ganham energia e pulam. Quando voltam, soltam essa energia em forma de luz.", "O átomo acende"),
    ("tabela", "E cada metal solta uma cor própria. Estrôncio dá o vermelho. Bário, o verde. Sódio, o amarelo. E cobre, o azul.", "Cada metal, uma cor"),
    ("azul", "O azul é o mais difícil: o cobre só brilha bem numa faixa estreita de temperatura. Quente demais, a cor some.", "O azul é o mais difícil"),
    ("copa", "Na virada em Copacabana, são vinte e quatro mil disparos, saindo de dezenove balsas, em doze minutos de show.", "24 mil disparos!"),
    ("final", "Feliz ano novo! Mais histórias no YouTube: se inscreve no Curioso em 60s!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "polvora": 1, "estrelas": 2, "atomo": 3, "tabela": 0, "azul": 3, "copa": 1, "final": 0}

random.seed(26)
RAIOS = [(k * 2 * math.pi / 22 + random.uniform(-0.08, 0.08), random.uniform(0.75, 1.0)) for k in range(22)]


def explosao(d, x, y, r, cor, q, gross=9):
    """Explosão: q de 0 a 1 (abre, depois cai e apaga)."""
    if q <= 0 or q >= 1:
        return
    e = ease(min(1, q / 0.45))
    a = int(255 * (1 - max(0, (q - 0.55) / 0.45)))
    for ang, f in RAIOS:
        rr = r * e * f
        x1 = x + rr * math.cos(ang)
        y1 = y + rr * math.sin(ang) + 90 * q * q
        x0 = x + rr * 0.55 * math.cos(ang)
        y0 = y + rr * 0.55 * math.sin(ang) + 60 * q * q
        d.line([(x0, y0), (x1, y1)], fill=cor + (a,), width=gross)
        d.ellipse([x1 - gross, y1 - gross, x1 + gross, y1 + gross], fill=cor + (a,))
    if q < 0.25:
        rc = 40 * (1 - q / 0.25)
        d.ellipse([x - rc, y - rc, x + rc, y + rc], fill=(255, 255, 255, 230))


def foguete(d, x, y0, y1, q, cor=(255, 230, 180)):
    """Foguete subindo de y0 até y1 com q de 0 a 1."""
    y = y0 + (y1 - y0) * ease(q)
    d.line([(x, y), (x, y + 140)], fill=cor + (160,), width=6)
    d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=(255, 255, 255, 255))


def mar(d, y, tg):
    d.rectangle([0, y, W, H], fill=(20, 40, 90, 255))
    for k in range(6):
        yy = y + 30 + k * 45
        pts = [(x, yy + 8 * math.sin(x / 60 + tg * 2 + k)) for x in range(0, W + 20, 20)]
        d.line(pts, fill=(60, 100, 170, 255), width=4)


def ceu(d, a=200):
    d.rectangle([0, 0, W, H], fill=CEU + (a,))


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
        ceu(d, 150)
        mar(d, 1450, tg)
        cores = [RED, VERDE, AZUL, AMARELO, (200, 90, 255)]
        pos = [(260, 760), (800, 700), (540, 1000), (300, 1180), (820, 1150)]
        for k, ((x, y), c) in enumerate(zip(pos, cores)):
            q = ((tg * 0.55) + k * 0.21) % 1.0
            explosao(d, x, y, 190, c, q)
        texto(ov, "?", 150 * back(min(1, max(0, (lt - 1.0) / 0.5))) + 1, 880, 1330, YEL)
        mascote(ov, 170, 1560, 0.32, tg, "pensando", lt)
    elif cid == "polvora":
        ceu(d, 120)
        # pote de pólvora + foguete subindo e explodindo em amarelado
        bx, by = 300, 1450
        d.rounded_rectangle([bx - 130, by - 220, bx + 130, by], radius=30, fill=(90, 60, 40, 255), outline=(50, 30, 20, 255), width=6)
        d.ellipse([bx - 130, by - 250, bx + 130, by - 190], fill=(40, 40, 45, 255))
        texto(ov, "pólvora", 52, bx, by - 150, WHITE)
        q = (lt / 2.2) % 1.0
        if q < 0.4:
            foguete(d, 760, 1450, 760, q / 0.4)
        else:
            explosao(d, 760, 760, 230, (255, 200, 120), (q - 0.4) / 0.6, gross=8)
            if (q - 0.4) / 0.6 < 0.3:
                texto(ov, "BUM!", 110, 760, 560, WHITE)
        texto(ov, "China", 60, bx, 700, YEL)
        d.line([(bx, 790), (bx, 1150)], fill=YEL + (180,), width=5)
        mascote(ov, 900, 1570, 0.26, tg, "normal", lt)
    elif cid == "estrelas":
        # corte da bomba com bolinhas coloridas, depois elas saindo
        e = ease(min(1, lt / 1.0))
        bx, by, br = cx, 1000, 300 * e + 1
        d.ellipse([bx - br, by - br, bx + br, by + br], fill=(70, 50, 35, 255), outline=(200, 160, 110, 255), width=10)
        d.ellipse([bx - br * 0.35, by - br * 0.35, bx + br * 0.35, by + br * 0.35], fill=(40, 40, 45, 255))
        cores = [RED, VERDE, AZUL, AMARELO]
        for k in range(16):
            ang = k * 2 * math.pi / 16
            rr = br * 0.68
            x = bx + rr * math.cos(ang); y = by + rr * math.sin(ang)
            s = 32 + 4 * math.sin(tg * 5 + k)
            d.ellipse([x - s, y - s, x + s, y + s], fill=cores[k % 4] + (255,), outline=(255, 255, 255, 200), width=3)
        if p > 0.45:
            d.line([(bx + br * 0.75, by - br * 0.6), (880, 560)], fill=YEL + (255,), width=6)
            texto(ov, "estrelas", 62, 860, 480, YEL)
            texto(ov, "pó de metal", 48, cx, 1360, WHITE)
        mascote(ov, 170, 1580, 0.26, tg, "pensando" if p < 0.5 else "feliz", lt)
    elif cid == "atomo":
        # núcleo + órbitas; elétron pula pra órbita de fora e volta soltando luz
        nx, ny = cx, 980
        d.ellipse([nx - 60, ny - 60, nx + 60, ny + 60], fill=(255, 120, 80, 255))
        for r in (200, 340):
            d.ellipse([nx - r, ny - r, nx + r, ny + r], outline=(255, 255, 255, 160), width=5)
        ciclo = (lt / 2.4) % 1.0
        ang = tg * 2.5
        if ciclo < 0.35:
            r = 200
        elif ciclo < 0.5:
            r = 200 + 140 * ease((ciclo - 0.35) / 0.15)
        elif ciclo < 0.7:
            r = 340
        else:
            r = 340 - 140 * ease(min(1, (ciclo - 0.7) / 0.12))
        ex, ey = nx + r * math.cos(ang), ny + r * math.sin(ang)
        d.ellipse([ex - 26, ey - 26, ex + 26, ey + 26], fill=AZUL + (255,), outline=WHITE + (255,), width=4)
        if 0.2 < ciclo < 0.5:
            # calor (chamas) embaixo
            for k in range(5):
                fx = nx - 200 + k * 100
                hh = 70 + 25 * math.sin(tg * 9 + k)
                d.polygon([(fx - 35, 1500), (fx + 35, 1500), (fx, 1500 - hh)], fill=LARANJA + (230,))
            texto(ov, "calor!", 60, nx, 1520, LARANJA)
        if ciclo >= 0.75:
            # fóton saindo em onda
            q = (ciclo - 0.75) / 0.25
            pts = []
            for k in range(30):
                f = k / 29
                xx = ex + 320 * q * f
                yy = ey - 200 * q * f + 22 * math.sin(f * 20)
                pts.append((xx, yy))
            d.line(pts, fill=RED + (255,), width=8)
            texto(ov, "luz!", 70, min(W - 120, ex + 260 * q), max(480, ey - 260 * q), RED)
        texto(ov, "elétron", 44, nx - 330, 640, AZUL)
        mascote(ov, 900, 1600, 0.24, tg, "feliz" if ciclo > 0.75 else "pensando", lt)
    elif cid == "tabela":
        ceu(d, 100)
        itens = [("Estrôncio", RED), ("Bário", VERDE), ("Sódio", AMARELO), ("Cobre", AZUL)]
        for i, (nome, c) in enumerate(itens):
            t0 = 0.1 + i * 0.2
            e = back(min(1, max(0, (p - t0) / 0.1)))
            if e <= 0:
                continue
            col, lin = i % 2, i // 2
            x = 290 + col * 500
            y = 760 + lin * 480
            q = ((lt - t0 * dur) / 1.8) % 1.0
            explosao(d, x, y, 170, c, 0.15 + 0.5 * q, gross=8)
            d.rounded_rectangle([x - 190, y + 170, x + 190, y + 260], radius=26, fill=(0, 0, 0, 160), outline=c + (255,), width=5)
            texto(ov, nome, 54 * min(1.0, e), x, y + 182, c)
        mascote(ov, cx, 1590, 0.2, tg, "feliz", lt)
    elif cid == "azul":
        ceu(d, 100)
        # termômetro subindo; explosão azul forte no meio, desbotando quando passa do ponto
        x, y, hh = 200, 1450, 760
        e = min(1, lt / max(1, dur * 0.9))
        d.rounded_rectangle([x - 30, y - hh, x + 30, y], radius=30, fill=(250, 250, 255, 230), outline=(120, 130, 150, 255), width=5)
        d.ellipse([x - 55, y - 20, x + 55, y + 90], fill=RED + (255,))
        d.rectangle([x - 15, y - (hh - 40) * e, x + 15, y + 20], fill=RED + (255,))
        # faixa ideal
        fy0, fy1 = y - hh * 0.62, y - hh * 0.45
        d.rectangle([x + 40, fy0, x + 70, fy1], fill=AZUL + (255,))
        texto(ov, "ideal", 40, x + 130, (fy0 + fy1) / 2 - 20, AZUL)
        no_ponto = 0.45 <= e <= 0.62
        passou = e > 0.62
        if passou:
            cor = (int(70 + 160 * min(1, (e - 0.62) / 0.2)),) * 2 + (255,)
            cor = (cor[0], cor[1], 240)
        else:
            cor = AZUL if no_ponto else (60, 80, 140)
        q = 0.2 + 0.35 * ((tg * 0.6) % 1.0)
        explosao(d, 680, 900, 260, cor, q, gross=10)
        if passou:
            texto(ov, "quente demais!", 64, 680, 1300, RED)
        elif no_ponto:
            texto(ov, "azul perfeito!", 64, 680, 1300, AZUL)
        mascote(ov, 880, 1580, 0.24, tg, "pensando" if passou else "feliz", lt)
    elif cid == "copa":
        ceu(d, 150)
        mar(d, 1380, tg)
        # 19 balsas na linha do mar
        for k in range(19):
            bx = 40 + k * (W - 80) / 18
            d.polygon([(bx - 22, 1395), (bx + 22, 1395), (bx + 14, 1415), (bx - 14, 1415)], fill=(200, 200, 210, 255))
        cores = [RED, VERDE, AZUL, AMARELO, (255, 255, 255), (200, 90, 255)]
        for k in range(7):
            q = ((tg * 0.7) + k * 0.143) % 1.0
            x = 120 + (k * 137) % 860
            y = 620 + (k * 97) % 450
            explosao(d, x, y, 150, cores[k % 6], q, gross=7)
        n = int(24000 * ease(min(1, lt / max(1, dur * 0.7))))
        texto(ov, f"{n:,}".replace(",", "."), 120, cx, 1160, YEL)
        texto(ov, "disparos", 56, cx, 1290, WHITE)
        if p > 0.5:
            texto(ov, "19 balsas · 12 min", 48, cx, 1460, WHITE)
        mascote(ov, 900, 1620, 0.22, tg, "feliz", lt)
    elif cid == "final":
        ceu(d, 110)
        for k, c in enumerate([RED, VERDE, AZUL, AMARELO]):
            q = ((tg * 0.6) + k * 0.25) % 1.0
            explosao(d, 180 + k * 240, 860 + 60 * (k % 2), 130, c, q, gross=7)
        e2 = back(min(1, max(0, (lt - 0.3) / 0.5)))
        if e2 > 0:
            bw = 640 * max(0.01, e2)
            d.rounded_rectangle([cx - bw / 2, 520, cx + bw / 2, 670], radius=40, fill=(230, 30, 40, 255))
            if e2 > 0.6:
                d.polygon([(cx - 220, 560), (cx - 220, 630), (cx - 160, 595)], fill=WHITE + (255,))
                texto(ov, "Se inscreve!", 64, cx + 50, 550, WHITE)
            texto(ov, "Curioso em 60s", 64, cx, 695, WHITE)
        texto(ov, "Feliz 2027!", 80, cx, 1190, YEL)
        mascote(ov, 540, 1470, 0.42, tg, "feliz", lt)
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
