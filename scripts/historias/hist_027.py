"""Historinha hist_027 — "Por que existe ano bissexto?" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_027.py hist_027.mp4   (ou PREFIXO --preview)
Fatos (checados em 31/12/2026):
- a Terra leva ~365,2422 dias (365 d 5 h 48 min ~46 s) pra dar a volta no Sol (Canaltech; Folha PE);
- Júlio César instituiu o calendário juliano em 46 a.C., com 1 dia a mais em fevereiro a cada 4 anos (Canaltech; Folha PE);
- 365,25 − 365,2422 ≈ 0,0078 dia ≈ 11 min por ano de diferença (conta);
- reforma gregoriana de 1582: tirou 10 dias (depois de 4/10 veio 15/10) e criou a regra dos séculos:
  divisível por 100 não é bissexto, a não ser que seja divisível por 400 (Folha PE; Canaltech);
- 1900 e 2100 não são bissextos; 2000 foi; o próximo bissexto é 2028.
"""
import math, os, sys, random
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, GREEN, ease, back, texto, mascote, fundo, formas

RED = (245, 60, 70)
AZUL = (70, 140, 255)
LARANJA = (255, 150, 50)
SOL = (255, 200, 60)

CENAS = [
    ("gancho", "Por que alguns anos têm um dia a mais, o vinte e nove de fevereiro?", "Por que existe ano bissexto?"),
    ("orbita", "A Terra leva trezentos e sessenta e cinco dias e quase seis horas pra dar uma volta completa no Sol.", "365 dias e quase 6 horas"),
    ("sobra", "Essas quase seis horas sobram todo ano. Em quatro anos, juntas, viram quase um dia inteiro.", "A sobra vira um dia"),
    ("cesar", "Em 46 antes de Cristo, Júlio César criou a regra: a cada quatro anos, fevereiro ganha um dia.", "A regra dos 4 anos"),
    ("erro", "Só que a sobra é um pouco menor que seis horas. Uns onze minutos por ano. Com os séculos, o calendário saiu do passo do Sol.", "11 minutos de erro"),
    ("pulo", "Em 1582, uma reforma tirou dez dias de uma vez. Depois do dia quatro de outubro, veio o dia quinze!", "Sumiram 10 dias!"),
    ("regra", "E criou a regra de hoje: ano que termina em zero zero só é bissexto se der pra dividir por quatrocentos. Dois mil foi. Dois mil e cem não vai ser.", "A regra dos séculos"),
    ("final", "O próximo bissexto é 2028. Feliz ano novo! Mais histórias no YouTube: se inscreve no Curioso em 60s!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "orbita": 1, "sobra": 2, "cesar": 3, "erro": 0, "pulo": 1, "regra": 2, "final": 0}


def folha(d, ov, x, y, w, h, mes, num, cor_num=(40, 40, 60), riscado=False, a=255):
    """Folha de calendário: faixa vermelha com o mês e número grande."""
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y + h / 2], radius=22, fill=(250, 250, 252, a), outline=(180, 180, 190, a), width=4)
    d.rounded_rectangle([x - w / 2, y - h / 2, x + w / 2, y - h / 2 + h * 0.28], radius=22, fill=RED + (a,))
    d.rectangle([x - w / 2, y - h / 2 + h * 0.18, x + w / 2, y - h / 2 + h * 0.28], fill=RED + (a,))
    texto(ov, mes, int(h * 0.14), x, y - h / 2 + h * 0.06, WHITE, a)
    texto(ov, str(num), int(h * 0.42), x, y - h * 0.12, cor_num, a)
    if riscado:
        d.line([(x - w / 2 + 15, y - h / 2 + 15), (x + w / 2 - 15, y + h / 2 - 15)], fill=RED + (a,), width=10)
        d.line([(x + w / 2 - 15, y - h / 2 + 15), (x - w / 2 + 15, y + h / 2 - 15)], fill=RED + (a,), width=10)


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
        # folha 28 vira e aparece o 29 pulando
        if lt < 1.4:
            folha(d, ov, cx, 1000, 460, 520, "FEVEREIRO", 28)
        else:
            e = back(min(1, (lt - 1.4) / 0.5))
            sc = max(0.05, e)
            folha(d, ov, cx, 1000 - 40 * math.sin(tg * 4), 460 * sc, 520 * sc, "FEVEREIRO", 29, RED)
            if e > 0.8:
                texto(ov, "?", 160, 880, 640, YEL)
        mascote(ov, 170, 1560, 0.32, tg, "pensando", lt)
    elif cid == "orbita":
        sx, sy = cx, 1000
        for k in range(12):
            a = k * math.pi / 6 + tg * 0.5
            d.line([(sx + 120 * math.cos(a), sy + 120 * math.sin(a)), (sx + 160 * math.cos(a), sy + 160 * math.sin(a))], fill=SOL + (255,), width=10)
        d.ellipse([sx - 100, sy - 100, sx + 100, sy + 100], fill=SOL + (255,))
        d.ellipse([sx - 380, sy - 260, sx + 380, sy + 260], outline=(255, 255, 255, 140), width=4)
        q = min(1, lt / max(1, dur * 0.85))
        ang = -math.pi / 2 + 2 * math.pi * ease(q)
        ex, ey = sx + 380 * math.cos(ang), sy + 260 * math.sin(ang)
        d.ellipse([ex - 50, ey - 50, ex + 50, ey + 50], fill=AZUL + (255,), outline=(120, 220, 140, 255), width=8)
        dias = int(365 * ease(q))
        texto(ov, f"{dias} dias", 96, cx, 1340, YEL)
        if q > 0.98:
            texto(ov, "+ 5 h 48 min", 64, cx, 1460, WHITE)
        mascote(ov, 900, 1600, 0.22, tg, "normal", lt)
    elif cid == "sobra":
        # 4 blocos de ~6 h enchendo uma barra de 24 h
        x0, x1, y = 130, 950, 1050
        d.rounded_rectangle([x0, y, x1, y + 140], radius=30, outline=WHITE + (255,), width=6)
        bw = (x1 - x0 - 20) / 4 * 0.97
        for k in range(4):
            e = ease(min(1, max(0, (p - 0.1 - k * 0.18) / 0.12)))
            if e <= 0:
                continue
            bx = x0 + 10 + k * (x1 - x0 - 20) / 4
            by = y + 10 - 420 * (1 - e)
            d.rounded_rectangle([bx, by, bx + bw - 8, by + 120], radius=20, fill=[RED, LARANJA, YEL, GREEN][k] + (255,))
            texto(ov, f"ano {k+1}", 40, bx + bw / 2 - 4, by + 32, (30, 30, 40))
            texto(ov, "~6 h", 40, bx + bw / 2 - 4, y - 70 if e >= 1 else by - 60, WHITE)
        if p > 0.82:
            texto(ov, "≈ 1 dia!", 100, cx, 1300, YEL)
        texto(ov, "24 horas", 52, cx, 820, WHITE)
        mascote(ov, 170, 1580, 0.26, tg, "feliz" if p > 0.8 else "pensando", lt)
    elif cid == "cesar":
        # coluna romana + 46 a.C. + folha 29 aparecendo a cada 4 anos
        px = 240
        d.rectangle([px - 90, 700, px + 90, 730], fill=(235, 225, 200, 255))
        for k in range(4):
            d.rectangle([px - 70 + k * 38, 730, px - 50 + k * 38, 1300], fill=(225, 215, 190, 255))
        d.rectangle([px - 100, 1300, px + 100, 1340], fill=(235, 225, 200, 255))
        texto(ov, "46 a.C.", 80 * back(min(1, lt / 0.6)) + 1, px, 560, YEL)
        anos = ["ano 1", "ano 2", "ano 3", "ano 4"]
        for k, an in enumerate(anos):
            e = back(min(1, max(0, (p - 0.2 - k * 0.15) / 0.12)))
            if e <= 0:
                continue
            x = 560 + (k % 2) * 270; y = 820 + (k // 2) * 380
            bis = k == 3
            folha(d, ov, x, y, 220 * e + 1, 260 * e + 1, "FEV", 29 if bis else 28, RED if bis else (40, 40, 60))
            texto(ov, an, 40, x, y + 150, YEL if bis else WHITE)
        mascote(ov, 900, 1600, 0.22, tg, "feliz", lt)
    elif cid == "erro":
        # duas setas: Sol e calendário, se afastando com os séculos
        q = min(1, lt / max(1, dur * 0.8))
        y1, y2 = 880, 1140
        L = 760 * ease(q)
        d.line([(140, y1), (140 + L, y1)], fill=SOL + (255,), width=16)
        d.polygon([(140 + L, y1 - 26), (140 + L, y1 + 26), (180 + L, y1)], fill=SOL + (255,))
        d.ellipse([60, y1 - 40, 140, y1 + 40], fill=SOL + (255,))
        L2 = L * 1.13
        d.line([(140, y2), (min(990, 140 + L2), y2)], fill=RED + (255,), width=16)
        d.polygon([(min(990, 140 + L2), y2 - 26), (min(990, 140 + L2), y2 + 26), (min(1030, 180 + L2), y2)], fill=RED + (255,))
        folha(d, ov, 100, y2, 80, 90, "", "")
        texto(ov, "Sol", 48, 300, y1 - 110, SOL)
        texto(ov, "calendário", 48, 340, y2 + 50, RED)
        sec = int(1500 * ease(q))
        texto(ov, f"{sec} anos", 72, cx, 1330, WHITE)
        texto(ov, "+11 min por ano", 64, cx, 650, YEL)
        mascote(ov, 900, 1600, 0.22, tg, "pensando", lt)
    elif cid == "pulo":
        # dias 5 a 14 voando pra fora; 4 e 15 ficam lado a lado
        texto(ov, "OUTUBRO 1582", 70, cx, 560, YEL)
        e = ease(min(1, max(0, (lt - 0.8) / 1.6)))
        for k, n in enumerate(range(5, 15)):
            col, lin = k % 5, k // 5
            x = 150 + col * 195; y = 820 + lin * 230
            x += (k - 4.5) * 120 * e; y -= 900 * e * (0.6 + 0.08 * k)
            if y > 330:
                folha(d, ov, x, y, 160, 190, "OUT", n, riscado=e > 0.02)
        if e > 0.6:
            a = int(255 * min(1, (e - 0.6) / 0.3))
            folha(d, ov, 360, 1200, 260, 300, "OUT", 4, a=a)
            folha(d, ov, 720, 1200, 260, 300, "OUT", 15, RED, a=a)
            if e > 0.9:
                d.line([(500, 1200), (580, 1200)], fill=YEL + (255,), width=10)
                d.polygon([(580, 1180), (580, 1220), (610, 1200)], fill=YEL + (255,))
        mascote(ov, 900, 1620, 0.2, tg, "feliz" if e > 0.9 else "normal", lt)
    elif cid == "regra":
        itens = [("1900", False), ("2000", True), ("2100", False)]
        for i, (ano, ok) in enumerate(itens):
            e = back(min(1, max(0, (p - 0.3 - i * 0.2) / 0.1)))
            if e <= 0:
                continue
            x = 200 + i * 340; y = 1020
            w = 290 * e + 1
            c = GREEN if ok else RED
            d.rounded_rectangle([x - w / 2, y - 150, x + w / 2, y + 150], radius=30, fill=(0, 0, 0, 150), outline=c + (255,), width=8)
            texto(ov, ano, int(76 * min(1, e)), x, y - 110, WHITE)
            texto(ov, "SIM" if ok else "NÃO", int(70 * min(1, e)), x, y + 10, c)
        texto(ov, "÷ 400 ?", 90 * back(min(1, lt / 0.6)) + 1, cx, 650, YEL)
        mascote(ov, cx, 1580, 0.22, tg, "feliz", lt)
    elif cid == "final":
        e2 = back(min(1, max(0, (lt - 0.3) / 0.5)))
        if e2 > 0:
            bw = 640 * max(0.01, e2)
            d.rounded_rectangle([cx - bw / 2, 520, cx + bw / 2, 670], radius=40, fill=(230, 30, 40, 255))
            if e2 > 0.6:
                d.polygon([(cx - 220, 560), (cx - 220, 630), (cx - 160, 595)], fill=WHITE + (255,))
                texto(ov, "Se inscreve!", 64, cx + 50, 550, WHITE)
            texto(ov, "Curioso em 60s", 64, cx, 695, WHITE)
        e3 = back(min(1, max(0, (lt - 1.0) / 0.5)))
        if e3 > 0:
            folha(d, ov, cx, 1000 - 25 * math.sin(tg * 4), 300 * e3 + 1, 340 * e3 + 1, "FEV 2028", 29, RED)
        texto(ov, "Feliz 2027!", 80, cx, 1230, YEL)
        mascote(ov, 540, 1480, 0.36, tg, "feliz", lt)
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
