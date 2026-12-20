"""Historinha hist_017 — "O papelzinho que gruda nasceu de uma cola que deu errado" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_017.py hist_017.mp4   (ou PREFIXO --preview)
Tudo desenhado por código. Reaproveita historia.py (legenda, sub, build) e gerador_quiz_v2.py.
Fatos (checados em 20/12/2026):
- Lemelson-MIT (Art Fry & Spencer Silver): 1968, Silver cria adesivo "low-tack" de microesferas de acrílico;
  Fry tinha marcadores que escorregavam do hinário do coral da igreja; lançamento nacional nos EUA em 1980.
- History.com (Post-it Notes debut): 1968; teste em 1977 como "Press 'n Peel" em quatro cidades; vendas a partir
  de 6/4/1980; blocos amarelo-canário.
- MinnPost/MNopedia: Silver passou cerca de cinco anos tentando achar um uso; chegou às lojas dos EUA em 1980.
"""
import math, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, GREEN, ease, back, texto, mascote, fundo, formas

RED = (240, 70, 70)
PAPEL = (255, 230, 90)
CINZA = (90, 95, 110)
LIVRO = (150, 50, 50)

CENAS = [
    ("gancho", "Sabe aquele papelzinho amarelo que gruda e desgruda? Ele nasceu de uma cola que deu errado.", "Uma cola que falhou?!"),
    ("cola", "Em 1968, o químico Spencer Silver, da 3M, queria uma cola bem forte. Saiu o contrário: uma cola fraquinha, que gruda e solta.", "1968: a cola fraca"),
    ("bolinhas", "O segredo eram bolinhas minúsculas de acrílico. Só um pedacinho delas encosta no papel, por isso ele solta sem rasgar.", "Bolinhas minúsculas"),
    ("gaveta", "Por uns cinco anos, ninguém soube pra que servia aquela cola.", "Pra que serve isso?"),
    ("coral", "Até que o colega Art Fry, que cantava no coral da igreja, se irritou: os marcadores viviam caindo do livro de hinos.", "O marcador que caía"),
    ("ideia", "Ele lembrou da cola do Spencer: um marcador que gruda e não estraga a página! Depois, viu que servia pra deixar recados.", "Gruda e não rasga!"),
    ("lancamento", "Testado em 1977 com o nome Press and Peel, o bloquinho amarelo chegou às lojas dos Estados Unidos em 1980.", "1980: nas lojas"),
    ("final", "Quer mais histórias assim? Tão todas no YouTube. Se inscreve no Curioso em 60s!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "cola": 1, "bolinhas": 2, "gaveta": 3, "coral": 0, "ideia": 1, "lancamento": 2, "final": 3}


def nota(d, x, y, s=1.0, ang=0.0, cor=PAPEL, linhas=True):
    """Bloquinho quadrado (com leve inclinação) — centro x,y."""
    r = 120 * s
    pts = []
    for dx, dy in ((-r, -r), (r, -r), (r, r), (-r, r)):
        pts.append((x + dx * math.cos(ang) - dy * math.sin(ang), y + dx * math.sin(ang) + dy * math.cos(ang)))
    sh = [(px + 10 * s, py + 12 * s) for px, py in pts]
    d.polygon(sh, fill=(0, 0, 0, 70))
    d.polygon(pts, fill=cor + (255,))
    # faixa de cola no topo (mais escura)
    t0, t1 = pts[0], pts[1]
    t3 = (pts[0][0] + (pts[3][0] - pts[0][0]) * 0.18, pts[0][1] + (pts[3][1] - pts[0][1]) * 0.18)
    t2 = (pts[1][0] + (pts[2][0] - pts[1][0]) * 0.18, pts[1][1] + (pts[2][1] - pts[1][1]) * 0.18)
    d.polygon([t0, t1, t2, t3], fill=(235, 205, 60, 255))
    if linhas:
        for k in range(3):
            f = 0.4 + k * 0.17
            a = (pts[0][0] + (pts[3][0] - pts[0][0]) * f + (pts[1][0] - pts[0][0]) * 0.15,
                 pts[0][1] + (pts[3][1] - pts[0][1]) * f + (pts[1][1] - pts[0][1]) * 0.15)
            b = (pts[0][0] + (pts[3][0] - pts[0][0]) * f + (pts[1][0] - pts[0][0]) * 0.8,
                 pts[0][1] + (pts[3][1] - pts[0][1]) * f + (pts[1][1] - pts[0][1]) * 0.8)
            d.line([a, b], fill=(120, 100, 40, 255), width=max(2, int(6 * s)))


def livro(d, x, y, s=1.0):
    d.rounded_rectangle([x - 260 * s, y - 180 * s, x + 260 * s, y + 180 * s], radius=int(20 * s), fill=LIVRO + (255,))
    d.rectangle([x - 240 * s, y - 165 * s, x - 5 * s, y + 165 * s], fill=(245, 240, 225, 255))
    d.rectangle([x + 5 * s, y - 165 * s, x + 240 * s, y + 165 * s], fill=(245, 240, 225, 255))
    d.line([(x, y - 170 * s), (x, y + 170 * s)], fill=(120, 40, 40, 255), width=int(8 * s))
    for k in range(6):
        yy = y - 120 * s + k * 45 * s
        d.line([(x - 210 * s, yy), (x - 40 * s, yy)], fill=(160, 150, 130, 255), width=4)
        d.line([(x + 40 * s, yy), (x + 210 * s, yy)], fill=(160, 150, 130, 255), width=4)
    # notas musicais simples
    for k in range(3):
        nx, ny = x + 70 * s + k * 55 * s, y + 130 * s - (k % 2) * 30 * s
        d.ellipse([nx - 14 * s, ny - 10 * s, nx + 14 * s, ny + 10 * s], fill=(60, 50, 40, 255))
        d.line([(nx + 12 * s, ny), (nx + 12 * s, ny - 60 * s)], fill=(60, 50, 40, 255), width=5)


def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    d.rectangle([0, 0, int(W * tg / total), 14], fill=YEL + (255,))
    p = lt / dur
    cx = W / 2
    if cid == "gancho":
        # parede (quadro) + bloquinho que sai e volta
        d.rounded_rectangle([140, 620, 940, 1240], radius=30, fill=(235, 238, 245, 255), outline=(150, 155, 170, 255), width=10)
        g = 0.5 + 0.5 * math.sin(tg * 2.6)
        nota(d, 380, 860, 0.8, -0.05)
        nota(d, 700 + 40 * g, 960 + 260 * g, 0.9, 0.35 * g)
        if g < 0.25:
            texto(ov, "gruda!", 70, 700, 1300, YEL)
        elif g > 0.75:
            texto(ov, "solta!", 70, 700, 1300, GREEN)
        mascote(ov, 860, 1480, 0.55, tg, "pensando", lt)
    elif cid == "cola":
        # frasco de cola + duas placas: esperado (forte) vs. real (papel cai e volta)
        d.rounded_rectangle([150, 760, 330, 1080], radius=30, fill=(240, 240, 250, 255))
        d.rectangle([200, 690, 280, 760], fill=(230, 120, 40, 255))
        texto(ov, "COLA", 44, 240, 880, (60, 60, 80))
        d.rounded_rectangle([cx - 130, 560, cx + 130, 680], radius=30, fill=(25, 25, 35, 235), outline=YEL + (255,), width=6)
        texto(ov, "1968", 84, cx, 572, YEL)
        d.rectangle([460, 760, 940, 790], fill=CINZA + (255,))  # prateleira
        fall = 0.5 + 0.5 * math.sin(tg * 3)
        cola_ok = p < 0.35
        yy = 900 if cola_ok else 900 + 280 * fall
        nota(d, 700, yy, 0.8, 0 if cola_ok else 0.4 * fall)
        if cola_ok:
            texto(ov, "forte?", 64, 700, 1150, WHITE)
        else:
            texto(ov, "fraquinha!", 64, 700, 1300, YEL)
        mascote(ov, 200, 1450, 0.5, tg, "pensando" if p < 0.5 else "feliz", lt)
    elif cid == "bolinhas":
        z = ease(min(1, p / 0.35))
        R = 380 * z + 1
        cxz, cyz = cx, 1000
        d.ellipse([cxz - R, cyz - R, cxz + R, cyz + R], fill=(250, 245, 225, 255), outline=YEL + (255,), width=10)
        if z > 0.6:
            # papel em cima, superfície embaixo, bolinhas no meio só tocando em pontos
            d.rectangle([cxz - 300, cyz - 200, cxz + 300, cyz - 120], fill=PAPEL + (255,))
            d.rectangle([cxz - 300, cyz + 120, cxz + 300, cyz + 200], fill=(140, 150, 170, 255))
            lift = 40 * max(0, math.sin(tg * 2.2)) * min(1, max(0, (p - 0.5) / 0.2))
            for k in range(7):
                bx = cxz - 255 + k * 85
                d.ellipse([bx - 40, cyz - 120 - lift, bx + 40, cyz - 40 - lift], fill=(120, 190, 255, 255), outline=(60, 120, 200, 255), width=4)
                d.ellipse([bx - 6, cyz - 46 - lift, bx + 6, cyz - 34 - lift], fill=RED + (255,))
            d.rectangle([cxz - 300, cyz - 200 - lift, cxz + 300, cyz - 120 - lift], fill=PAPEL + (255,))
        if p > 0.4:
            texto(ov, "só encosta um pouquinho", 50, cx, 580, YEL)
        mascote(ov, 900, 1500, 0.45, tg, "feliz", lt)
    elif cid == "gaveta":
        anos = 1 + int(4 * ease(min(1, p / 0.8)))
        d.rounded_rectangle([cx - 270, 560, cx + 270, 700], radius=30, fill=(25, 25, 35, 235), outline=YEL + (255,), width=6)
        texto(ov, f"{anos} {'ano' if anos == 1 else 'anos'}...", 70, cx, 580, YEL)
        # frasco no centro e pontos de interrogação girando ao redor
        d.rounded_rectangle([cx - 90, 930, cx + 90, 1200], radius=30, fill=(240, 240, 250, 255))
        d.rectangle([cx - 40, 870, cx + 40, 930], fill=(230, 120, 40, 255))
        texto(ov, "COLA", 40, cx, 1030, (60, 60, 80))
        for k in range(6):
            a = tg * 0.9 + k * math.pi / 3
            texto(ov, "?", 110, cx + 330 * math.cos(a), 1010 + 260 * math.sin(a), WHITE, 230)
        mascote(ov, 870, 1500, 0.5, tg, "pensando", lt)
    elif cid == "coral":
        livro(d, cx, 1000, 1.1)
        # marcadores caindo do livro
        for k in range(3):
            ph = (tg * 0.8 + k * 0.33) % 1.0
            mx = cx - 120 + k * 120
            my = 820 + 700 * ph
            d.rectangle([mx - 22, my - 90, mx + 22, my + 90], fill=(120, 200, 255, 255))
        if p > 0.4:
            texto(ov, "caiu de novo!", 64, cx, 600, RED)
        mascote(ov, 880, 1520, 0.45, tg, "pensando", lt)
    elif cid == "ideia":
        livro(d, cx, 1080, 1.1)
        e = ease(min(1, p / 0.4))
        # bloquinhos amarelos colando na borda do livro
        for k in range(3):
            ek = ease(min(1, max(0, p - k * 0.12) / 0.3))
            nota(d, cx - 160 + k * 160, 880 - 200 * (1 - ek), 0.38, 0.0, linhas=False)
        # lâmpada da ideia
        d.ellipse([cx - 70, 520, cx + 70, 660], fill=(255, 240, 120, int(255 * e)))
        d.rectangle([cx - 35, 655, cx + 35, 700], fill=(170, 170, 185, int(255 * e)))
        if p > 0.55:
            nota(d, 840, 1330, 0.5, 0.12)
            texto(ov, "recado!", 50, 840, 1430, YEL)
        mascote(ov, 200, 1450, 0.45, tg, "feliz", lt)
    elif cid == "lancamento":
        d.rounded_rectangle([170, 600, 910, 760], radius=30, fill=(25, 25, 35, 235), outline=(200, 200, 220, 255), width=5)
        texto(ov, "1977: Press 'n Peel", 58, cx, 640, WHITE)
        if p > 0.45:
            e = back(min(1, (p - 0.45) / 0.2))
            d.rounded_rectangle([cx - 230, 820, cx + 230, 980], radius=36, fill=(25, 25, 35, 235), outline=YEL + (255,), width=8)
            texto(ov, "1980", 110 * max(0.05, min(1.1, e)), cx, 830, YEL)
        # pilha de bloquinhos subindo numa prateleira
        n = int(6 * ease(min(1, p / 0.9)))
        d.rectangle([180, 1420, 900, 1450], fill=CINZA + (255,))
        for k in range(n):
            nota(d, 290 + (k % 3) * 250, 1300 - (k // 3) * 230, 0.5, 0.05 * math.sin(tg * 2 + k), linhas=False)
        mascote(ov, 900, 1580, 0.4, tg, "feliz", lt)
    elif cid == "final":
        nota(d, 230, 1300, 0.6, 0.15 * math.sin(tg * 2))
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
