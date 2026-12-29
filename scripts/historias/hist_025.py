"""Historinha hist_025 — "Por que a garrafa térmica segura o calor?" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_025.py hist_025.mp4   (ou PREFIXO --preview)
Fatos (checados em 29/12/2026, Wikipedia "Vacuum flask"):
- inventada pelo escocês James Dewar em 1892, nas pesquisas de criogenia (gases muito frios);
- 1904: dois vidreiros alemães (Reinhold Burger e Albert Aschenbrenner) lançam o produto como "Thermos";
- dois recipientes, um dentro do outro, unidos no gargalo; vácuo parcial entre eles reduz condução e
  convecção; superfícies do vão prateadas reduzem a radiação;
- a maior parte da perda de calor é pelo gargalo/abertura, onde não há vácuo.
"""
import math, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, GREEN, ease, back, texto, mascote, fundo, formas

RED = (240, 70, 70)
LARANJA = (255, 150, 50)
AZUL = (90, 180, 255)
CAFE = (110, 62, 30)
CORPO = (60, 150, 210)
CORPO_E = (30, 90, 140)
PRATA = (215, 222, 235)

CENAS = [
    ("gancho", "Por que a garrafa térmica deixa o café quente por horas?", "Por que ela segura o calor?"),
    ("foge", "Todo calor quer fugir: do café quente pro ar mais frio em volta. Numa xícara comum, o café esfria rapidinho.", "O calor sempre foge"),
    ("rotas", "E ele foge de três jeitos: por contato, a condução; pelo ar que circula, a convecção; e por raios invisíveis, a radiação.", "3 rotas de fuga"),
    ("vacuo", "A garrafa tem duas paredes, uma dentro da outra. Entre elas, tiraram quase todo o ar: é o vácuo. Sem ar, condução e convecção quase param.", "Parede dupla + vácuo"),
    ("espelho", "E as paredes desse vão são prateadas, tipo espelho. Elas refletem a radiação de volta pro café.", "Espelho por dentro"),
    ("tampa", "O ponto fraco é o gargalo, onde não tem vácuo. Por isso a tampa bem fechada faz tanta diferença.", "A tampa importa"),
    ("dewar", "O escocês James Dewar inventou em mil oitocentos e noventa e dois, pra pesquisar gases gelados. Em mil novecentos e quatro, nasceu a marca Thermos.", "1892: James Dewar"),
    ("final", "E o gelado fica gelado. Mais histórias no YouTube: se inscreve no Curioso em 60s!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "foge": 1, "rotas": 2, "vacuo": 3, "espelho": 1, "tampa": 2, "dewar": 3, "final": 0}


def onda_calor(d, x, y, tg, alt=260, a=230, cor=LARANJA, w=6, fase=0.0, dx=0.0):
    """Linha ondulada subindo (calor escapando)."""
    q = (tg * 0.7 + fase) % 1.0
    pts = []
    for k in range(14):
        f = k / 13
        yy = y - alt * f - 80 * q
        xx = x + dx * f + 16 * math.sin(f * 9 + tg * 5 + fase * 6)
        pts.append((xx, yy))
    d.line(pts, fill=cor + (int(a * (1 - q)),), width=w)


def xicara(d, cx, by, nivel=1.0):
    d.polygon([(cx - 150, by - 230), (cx + 150, by - 230), (cx + 115, by), (cx - 115, by)], fill=(245, 245, 250, 255), outline=(170, 170, 190, 255))
    d.ellipse([cx + 120, by - 190, cx + 220, by - 80], outline=(245, 245, 250, 255), width=22)
    d.ellipse([cx - 150, by - 250, cx + 150, by - 210], fill=CAFE + (255,))
    d.ellipse([cx - 220, by - 10, cx + 220, by + 30], fill=(230, 230, 240, 255))


def garrafa(d, cx, by, w=300, h=720, corte=False, prata=False, tampa_dy=0.0, vac_a=255):
    """Garrafa com base em by. Devolve (topo do corpo, interno x0, x1)."""
    top = by - h
    if not corte:
        d.rounded_rectangle([cx - w / 2, top, cx + w / 2, by], radius=60, fill=CORPO + (255,), outline=CORPO_E + (255,), width=8)
        d.rectangle([cx - w / 2 + 30, top + 140, cx - w / 2 + 60, by - 120], fill=(140, 200, 240, 200))
    else:
        # parede externa
        d.rounded_rectangle([cx - w / 2, top, cx + w / 2, by], radius=60, fill=(40, 40, 60, vac_a), outline=CORPO_E + (255,), width=14)
        # vão (vácuo) entre as paredes
        g = 34
        if prata:
            d.rounded_rectangle([cx - w / 2 + 10, top + 10, cx + w / 2 - 10, by - 10], radius=52, outline=PRATA + (255,), width=10)
            d.rounded_rectangle([cx - w / 2 + g + 4, top + g + 30, cx + w / 2 - g - 4, by - g - 4], radius=40, outline=PRATA + (255,), width=10)
        # parede interna + café
        d.rounded_rectangle([cx - w / 2 + g, top + g + 26, cx + w / 2 - g, by - g], radius=40, fill=CAFE + (255,), outline=(200, 200, 215, 255), width=8)
    # gargalo + tampa
    d.rectangle([cx - 70, top - 50, cx + 70, top + 6], fill=CORPO_E + (255,))
    ty = top - 50 + tampa_dy
    d.rounded_rectangle([cx - 100, ty - 110, cx + 100, ty], radius=26, fill=(230, 80, 70, 255), outline=(150, 40, 40, 255), width=6)
    return top


def sub(ov, fala, lt, dur):
    """Como historia.sub, mas reduz a fonte se o bloco não couber na largura."""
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
        # garrafa balançando + relógio girando (horas passando) + vapor saindo da xícara servida
        ang = 3 * math.sin(tg * 2)
        top = garrafa(d, 360 + ang * 4, 1450)
        rx, ry, rr = 820, 820, 150
        d.ellipse([rx - rr, ry - rr, rx + rr, ry + rr], fill=(255, 255, 255, 240), outline=YEL + (255,), width=10)
        a = tg * 5
        d.line([(rx, ry), (rx + 110 * math.sin(a), ry - 110 * math.cos(a))], fill=(40, 40, 60, 255), width=10)
        d.line([(rx, ry), (rx + 70 * math.sin(a / 12), ry - 70 * math.cos(a / 12))], fill=(40, 40, 60, 255), width=14)
        texto(ov, "horas!", 60, rx, ry + 180, WHITE)
        for k in range(3):
            onda_calor(d, 300 + k * 60, top - 170, tg, alt=160, fase=k / 3, cor=(255, 255, 255))
        texto(ov, "?", 150 * back(min(1, max(0, (lt - 1.0) / 0.5))) + 1, 820, 520, YEL)
        mascote(ov, 870, 1560, 0.38, tg, "pensando", lt)
    elif cid == "foge":
        xicara(d, 400, 1350)
        e = ease(min(1, lt / max(1, dur * 0.8)))
        for k in range(5):
            onda_calor(d, 290 + k * 55, 1080, tg, alt=380, fase=k / 5, a=int(240 * (1 - 0.6 * e)))
        # termômetro do café caindo
        x, y, hh = 860, 1300, 520
        d.rounded_rectangle([x - 28, y - hh, x + 28, y], radius=28, fill=(250, 250, 255, 230), outline=(120, 130, 150, 255), width=5)
        d.ellipse([x - 52, y - 20, x + 52, y + 84], fill=RED + (255,))
        temp = 80 - 45 * e
        f = (temp - 20) / 70
        d.rectangle([x - 14, y - (hh - 30) * f - 10, x + 14, y + 20], fill=RED + (255,))
        texto(ov, f"{int(temp)}°C", 70, x, y + 100, YEL)
        texto(ov, "ar frio", 52, 400, 640, AZUL)
        mascote(ov, 150, 1640, 0.28, tg, "normal", lt)
    elif cid == "rotas":
        # três cartões aparecendo em sequência
        nomes = [("condução", "contato"), ("convecção", "ar circulando"), ("radiação", "raios invisíveis")]
        for i, (n1, n2) in enumerate(nomes):
            t0 = 0.12 + i * 0.25
            e = back(min(1, max(0, (p - t0) / 0.12)))
            if e <= 0:
                continue
            y = 560 + i * 300
            d.rounded_rectangle([110, y, 970, y + 250], radius=36, fill=(255, 255, 255, int(40 + 30 * e)), outline=YEL + (255,), width=6)
            ix = 240
            if i == 0:  # contato: duas barras encostando, calor passando
                d.rectangle([ix - 90, y + 90, ix, y + 160], fill=RED + (255,))
                d.rectangle([ix, y + 90, ix + 90, y + 160], fill=AZUL + (255,))
                q = (tg * 1.2) % 1
                d.ellipse([ix - 60 + 120 * q - 12, y + 113, ix - 60 + 120 * q + 12, y + 137], fill=YEL + (255,))
            elif i == 1:  # ar circulando
                a0 = tg * 3
                for k in range(3):
                    aa = a0 + k * 2.1
                    d.ellipse([ix + 70 * math.cos(aa) - 14, y + 125 + 70 * math.sin(aa) - 14, ix + 70 * math.cos(aa) + 14, y + 125 + 70 * math.sin(aa) + 14], fill=LARANJA + (255,))
                d.ellipse([ix - 70, y + 55, ix + 70, y + 195], outline=(255, 255, 255, 120), width=4)
            else:  # raios
                d.ellipse([ix - 40, y + 85, ix + 40, y + 165], fill=RED + (255,))
                for k in range(8):
                    aa = k * math.pi / 4 + tg
                    r1, r2 = 55, 85 + 10 * math.sin(tg * 6 + k)
                    d.line([(ix + r1 * math.cos(aa), y + 125 + r1 * math.sin(aa)), (ix + r2 * math.cos(aa), y + 125 + r2 * math.sin(aa))], fill=YEL + (255,), width=6)
            texto(ov, n1, 66, 640, y + 45, YEL)
            texto(ov, n2, 46, 640, y + 140, WHITE)
        mascote(ov, 900, 1560, 0.26, tg, "pensando", lt)
    elif cid == "vacuo":
        # corte da garrafa aparecendo; partículas de ar saindo do vão
        e = ease(min(1, lt / 1.2))
        top = garrafa(d, 400, 1450, w=360, corte=True, vac_a=int(255 * e))
        n_ar = int(18 * (1 - ease(min(1, max(0, (p - 0.25) / 0.4)))))
        for k in range(n_ar):
            lado = -1 if k % 2 else 1
            yy = top + 60 + (k * 37) % 600
            xx = 400 + lado * (180 - 17) + 4 * math.sin(tg * 8 + k)
            d.ellipse([xx - 9, yy - 9, xx + 9, yy + 9], fill=(255, 255, 255, 230))
        if p > 0.45:
            d.line([(600, 900), (760, 820)], fill=YEL + (255,), width=6)
            texto(ov, "vácuo", 70, 850, 750, YEL)
            texto(ov, "sem ar", 50, 850, 840, WHITE)
        if p > 0.65:
            # setas de calor batendo e voltando (bloqueadas)
            for k in range(3):
                yy = 1000 + k * 120
                q = (tg * 1.5 + k / 3) % 1
                xx = 470 + 80 * (1 - abs(1 - 2 * q))
                d.line([(470, yy), (xx, yy)], fill=LARANJA + (255,), width=8)
            texto(ov, "X", 90, 600, 1080, RED)
        mascote(ov, 880, 1560, 0.3, tg, "feliz" if p > 0.7 else "normal", lt)
    elif cid == "espelho":
        top = garrafa(d, 400, 1450, w=360, corte=True, prata=True)
        # raios saindo do café, batendo na parede prateada e voltando
        for k in range(4):
            yy = top + 180 + k * 130
            q = (tg * 1.1 + k / 4) % 1
            if q < 0.5:
                x0, x1 = 400, 400 + 300 * q
            else:
                x0, x1 = 550, 550 - 300 * (q - 0.5)
            d.line([(x0, yy), (x1, yy)], fill=YEL + (255,), width=8)
            d.ellipse([x1 - 10, yy - 10, x1 + 10, yy + 10], fill=YEL + (255,))
        brilho = int(200 + 55 * math.sin(tg * 6))
        texto(ov, "reflete!", 70, 830, 800, (brilho, brilho, 255))
        d.line([(590, 900), (760, 860)], fill=PRATA + (255,), width=6)
        texto(ov, "prata", 52, 830, 900, WHITE)
        mascote(ov, 880, 1560, 0.3, tg, "feliz", lt)
    elif cid == "tampa":
        # tampa sobe (calor escapa pelo gargalo) e depois desce e fecha
        if p < 0.5:
            dy = -160 * ease(min(1, p / 0.2))
        else:
            dy = -160 * (1 - ease(min(1, (p - 0.5) / 0.15)))
        top = garrafa(d, cx, 1450, w=340, tampa_dy=dy)
        if dy < -40:
            for k in range(4):
                onda_calor(d, cx - 45 + k * 30, top - 60, tg, alt=260, fase=k / 4, cor=LARANJA)
            texto(ov, "aqui escapa!", 60, cx, 1500, RED)
        else:
            if p > 0.6:
                texto(ov, "fechou!", 70 * back(min(1, (p - 0.6) / 0.12)) + 1, cx, 1490, GREEN)
        d.line([(cx + 80, top - 20), (cx + 260, top + 80)], fill=YEL + (255,), width=6)
        texto(ov, "gargalo", 50, cx + 320, top + 90, YEL)
        mascote(ov, 160, 1640, 0.28, tg, "pensando" if p < 0.6 else "feliz", lt)
    elif cid == "dewar":
        e = ease(min(1, lt / 1.8))
        ano = int(2026 - (2026 - 1892) * e)
        texto(ov, str(ano), 160, cx, 560, YEL)
        # frasco de laboratório com neblina gelada
        fx, fy = 360, 1380
        d.polygon([(fx - 60, fy - 420), (fx + 60, fy - 420), (fx + 60, fy - 250), (fx + 170, fy), (fx - 170, fy), (fx - 60, fy - 250)], fill=(200, 230, 255, 170), outline=(240, 250, 255, 255))
        for k in range(5):
            q = (tg * 0.5 + k / 5) % 1
            r = 20 + 30 * q
            xx = fx + 25 * math.sin(tg * 2 + k)
            yy = fy - 420 - 160 * q
            d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=(220, 240, 255, int(180 * (1 - q))))
        texto(ov, "gases gelados", 48, fx, 1430, AZUL)
        if p > 0.6:
            e2 = back(min(1, (p - 0.6) / 0.15))
            d.rounded_rectangle([600, 980, 980, 1180], radius=30, fill=(230, 80, 70, int(230 * min(1, e2))))
            texto(ov, "1904", 60, 790, 1000, WHITE)
            texto(ov, "Thermos", 60, 790, 1080, YEL)
        mascote(ov, 900, 1620, 0.26, tg, "feliz" if p > 0.6 else "pensando", lt)
    elif cid == "final":
        # cubo de gelo e café lado a lado, cada um com sua garrafa
        garrafa(d, 270, 1500, w=220, h=520)
        garrafa(d, 810, 1500, w=220, h=520)
        for k in range(3):
            onda_calor(d, 230 + k * 40, 1330, tg, alt=200, fase=k / 3, cor=LARANJA, w=8)
        texto(ov, "quente", 46, 270, 1380, WHITE)
        sz = 50 + 6 * math.sin(tg * 4)
        d.rounded_rectangle([810 - sz, 1230 - sz, 810 + sz, 1230 + sz], radius=14, fill=(200, 235, 255, 240), outline=WHITE + (255,), width=4)
        texto(ov, "gelado", 46, 810, 1380, WHITE)
        e2 = back(min(1, max(0, (lt - 0.3) / 0.5)))
        if e2 > 0:
            bw = 640 * max(0.01, e2)
            d.rounded_rectangle([cx - bw / 2, 520, cx + bw / 2, 670], radius=40, fill=(230, 30, 40, 255))
            if e2 > 0.6:
                d.polygon([(cx - 220, 560), (cx - 220, 630), (cx - 160, 595)], fill=WHITE + (255,))
                texto(ov, "Se inscreve!", 64, cx + 50, 550, WHITE)
            texto(ov, "Curioso em 60s", 64, cx, 695, WHITE)
        mascote(ov, 540, 1300, 0.5, tg, "feliz", lt)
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
