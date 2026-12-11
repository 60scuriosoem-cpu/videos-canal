"""Historinha hist_010 — "Como o elevador ficou seguro?" (Elisha Otis) — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_010.py hist_010.mp4   (ou PREFIXO --preview)
Tudo desenhado por código. Reaproveita historia.py (legenda, sub, build) e gerador_quiz_v2.py.
Fatos (checados em 11/12/2026):
- Britannica (Elisha Otis): em 1852, em Yonkers (NY), projetou o "safety hoist", primeiro elevador com
  dispositivo automático que impede a queda se a corda/corrente romper; em maio de 1854, no Crystal Palace
  de Nova York, subiu na plataforma alta e mandou cortar a corda; em 23/03/1857 instalou o primeiro elevador
  de segurança para passageiros na loja E.V. Haughwout & Co., em Nova York.
- ASME (Elisha Graves Otis): o dispositivo era uma mola de carroça presa ao topo da plataforma e ao cabo;
  o peso mantém a mola fechada; se o cabo rompe, a mola abre e suas pontas engatam em barras dentadas
  (catraca) dos dois lados do poço; na demonstração a plataforma caiu só alguns centímetros ("a few inches").
- Guinness World Records (First safety elevator): trilho-guia dentado segurou a cabine mesmo com o cabo
  cortado; demonstração no Crystal Palace de Nova York em 1854.
"""
import math, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, GREEN, font, ease, back, texto, mascote, fundo, formas

RED = (240, 70, 70)
MADEIRA, MADEIRA2 = (180, 120, 70), (130, 85, 45)
TRILHO = (150, 155, 170)
CORDA = (225, 200, 150)
MOLA = (255, 204, 0)
PREDIO, JAN = (90, 110, 150), (255, 225, 120)

CENAS = [
    ("gancho", "Os primeiros elevadores eram só uma plataforma pendurada numa corda. Se ela arrebentasse, era queda livre!", "E se a corda arrebentar?"),
    ("otis", "Em mil oitocentos e cinquenta e dois, nos Estados Unidos, o mecânico Elisha Otis criou um freio automático.", "1852: Elisha Otis"),
    ("mola", "A ideia: uma mola em cima da plataforma, presa na corda. Enquanto a corda segura o peso, a mola fica fechada.", "Uma mola presa na corda"),
    ("dentes", "Dos lados, trilhos com dentes, tipo serra. Se a corda solta, a mola abre e trava nesses dentes.", "Trilhos com dentes"),
    ("demo", "Em mil oitocentos e cinquenta e quatro, em Nova York, ele subiu na plataforma e mandou cortar a corda na frente do público.", "1854: cortem a corda!"),
    ("para", "A plataforma caiu só alguns centímetros e parou. O freio funcionou!", "Caiu só uns centímetros"),
    ("predio", "Em mil oitocentos e cinquenta e sete, veio o primeiro elevador de passageiros com esse freio. E os prédios puderam subir cada vez mais.", "Os prédios subiram"),
    ("final", "Quer mais histórias assim? Tão todas no YouTube. Se inscreve no Curioso em 60s!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "otis": 3, "mola": 1, "dentes": 2, "demo": 0, "para": 3, "predio": 1, "final": 2}


def trilhos(d, xl, xr, y0, y1, dentes=True, a=255):
    for x, lado in ((xl, -1), (xr, 1)):
        d.rectangle([x - 18, y0, x + 18, y1], fill=TRILHO + (a,))
        if dentes:
            n = int((y1 - y0) / 44)
            for k in range(n):
                y = y0 + k * 44
                xi = x - 18 * lado
                d.polygon([(xi, y), (xi - 26 * lado, y + 22), (xi, y + 44)], fill=(185, 190, 205, a))


def plataforma(d, cx, y, larg=360, a=255):
    d.rectangle([cx - larg / 2, y, cx + larg / 2, y + 34], fill=MADEIRA + (a,), outline=MADEIRA2 + (a,), width=4)
    d.line([(cx - larg / 2 + 20, y), (cx, y - 150)], fill=MADEIRA2 + (a,), width=10)
    d.line([(cx + larg / 2 - 20, y), (cx, y - 150)], fill=MADEIRA2 + (a,), width=10)


def mola(d, cx, y, abre, larg=360):
    """Mola em arco no topo (y = topo do triângulo). abre 0 = fechada (curvada), 1 = esticada até os trilhos."""
    meia = 90 + (larg / 2 + 10 - 90) * abre
    curva = 50 * (1 - abre)
    pts = []
    for k in range(21):
        f = k / 20 * 2 - 1
        pts.append((cx + f * meia, y + curva * (1 - f * f) - 0 * f))
    d.line(pts, fill=MOLA + (255,), width=16)
    for sx in (-1, 1):
        d.ellipse([cx + sx * meia - 16, y - 16, cx + sx * meia + 16, y + 16], fill=MOLA + (255,))


def pessoa(d, x, y, s=1.0, a=255, cor=(40, 40, 60)):
    d.ellipse([x - 22 * s, y - 120 * s, x + 22 * s, y - 76 * s], fill=(240, 200, 160, a))
    d.rounded_rectangle([x - 26 * s, y - 76 * s, x + 26 * s, y - 20 * s], radius=int(12 * s), fill=cor + (a,))
    d.rectangle([x - 22 * s, y - 20 * s, x - 6 * s, y], fill=(30, 30, 40, a))
    d.rectangle([x + 6 * s, y - 20 * s, x + 22 * s, y], fill=(30, 30, 40, a))
    d.rectangle([x - 24 * s, y - 136 * s, x + 24 * s, y - 116 * s], fill=(20, 20, 25, a))  # cartola
    d.rectangle([x - 34 * s, y - 120 * s, x + 34 * s, y - 112 * s], fill=(20, 20, 25, a))


def tesoura(d, x, y, abre, s=1.0):
    ang = 0.5 * abre
    for sg in (-1, 1):
        a = sg * ang
        x2, y2 = x + 110 * s * math.cos(a), y + 110 * s * math.sin(a)
        d.line([(x, y), (x2, y2)], fill=(200, 205, 215, 255), width=int(12 * s))
        bx, by = x - 50 * s * math.cos(-a), y - 50 * s * math.sin(-a)
        d.ellipse([bx - 24 * s, by - 24 * s, bx + 24 * s, by + 24 * s], outline=RED + (255,), width=int(9 * s))


def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    d.rectangle([0, 0, int(W * tg / total), 14], fill=YEL + (255,))
    p = lt / dur
    cx = W / 2
    if cid == "gancho":
        # plataforma na corda; corda arrebenta e a plataforma cai
        topo = 560
        corte = p > 0.55
        yb = 900 if not corte else 900 + 900 * ((p - 0.55) / 0.45) ** 2
        d.rectangle([cx - 90, topo - 30, cx + 90, topo], fill=(110, 110, 120, 255))
        if not corte:
            d.line([(cx, topo), (cx, yb - 150)], fill=CORDA + (255,), width=10)
        else:
            d.line([(cx, topo), (cx + 10 * math.sin(tg * 9), topo + 140)], fill=CORDA + (255,), width=10)
        plataforma(d, cx, yb)
        for k in range(3):
            d.rectangle([cx - 120 + k * 90, yb - 70, cx - 60 + k * 90, yb], fill=(160, 110, 60, 255), outline=(110, 70, 40, 255), width=4)
        if corte:
            texto(ov, "!!", 120, 860, 700, RED)
        d.rectangle([0, 1480, W, 1500], fill=(255, 255, 255, 120))
        mascote(ov, 190, 1300, 0.42, tg, "pensando", lt)
    elif cid == "otis":
        # retrato de "inventor" + engrenagens girando + data aparecendo
        pessoa(d, 380, 1250, 3.2)
        for gx, gy, r, sgn in ((780, 820, 120, 1), (900, 1010, 80, -1)):
            ang0 = tg * 1.4 * sgn
            for k in range(10):
                a = ang0 + k * math.pi / 5
                d.line([(gx + r * 0.7 * math.cos(a), gy + r * 0.7 * math.sin(a)), (gx + (r + 24) * math.cos(a), gy + (r + 24) * math.sin(a))], fill=(200, 205, 215, 255), width=26)
            d.ellipse([gx - r, gy - r, gx + r, gy + r], fill=(170, 175, 190, 255))
            d.ellipse([gx - r * 0.3, gy - r * 0.3, gx + r * 0.3, gy + r * 0.3], fill=(90, 95, 110, 255))
        q = back((p - 0.2) / 0.3)
        if q > 0:
            d.rounded_rectangle([600, 1180, 1000, 1300], radius=30, fill=YEL + (240,))
            texto(ov, "1852", 80 * q + 1, 800, 1196, (40, 30, 10))
        texto(ov, "freio automático", 54, W / 2, 1400, WHITE, 255 * ease((p - 0.5) / 0.2))
        mascote(ov, 900, 1580, 0.32, tg, "feliz", lt)
    elif cid == "mola":
        # zoom no topo da plataforma: corda puxando, mola curvada (fechada) balançando
        y = 1050
        trilhos(d, 230, 850, 600, 1500, dentes=False, a=120)
        plataforma(d, cx + 10, y, 520)
        mola(d, cx + 10, y - 150, 0.0 + 0.05 * math.sin(tg * 3), 520)
        d.line([(cx + 10, 560), (cx + 10, y - 150)], fill=CORDA + (255,), width=12)
        e = ease((p - 0.2) / 0.2)
        if e > 0:
            d.line([(cx + 140, 780), (cx + 60, y - 120)], fill=WHITE + (int(255 * e),), width=6)
            texto(ov, "mola", 54, cx + 200, 720, MOLA, 255 * e)
        e2 = ease((p - 0.5) / 0.2)
        if e2 > 0:
            texto(ov, "fechada", 50, cx + 10, 1180, WHITE, 255 * e2)
        mascote(ov, 900, 1560, 0.34, tg, "pensando", lt)
    elif cid == "dentes":
        # trilhos dentados; corda some e a mola abre até engatar
        y = 1050
        xl, xr = 250, 830
        trilhos(d, xl, xr, 600, 1500)
        abre = ease((p - 0.4) / 0.25)
        plataforma(d, (xl + xr) / 2, y, 520)
        mola(d, (xl + xr) / 2, y - 150, abre, 560)
        if p < 0.4:
            d.line([((xl + xr) / 2, 560), ((xl + xr) / 2, y - 150)], fill=CORDA + (255,), width=12)
        texto(ov, "dentes", 50, xl, 1520, WHITE, 255 * ease(p / 0.25))
        texto(ov, "dentes", 50, xr, 1520, WHITE, 255 * ease(p / 0.25))
        if abre > 0.95:
            for sx in (xl, xr):
                rr = 40 + 20 * math.sin(tg * 10)
                d.ellipse([sx - rr, y - 150 - rr, sx + rr, y - 150 + rr], outline=GREEN + (255,), width=8)
            texto(ov, "TRAVOU!", 70, (xl + xr) / 2, 1250, GREEN)
    elif cid == "demo":
        # torre alta, Otis no alto da plataforma, público embaixo, tesoura chegando na corda
        xl, xr = 330, 750
        trilhos(d, xl, xr, 520, 1500)
        y = 820
        d.rectangle([xl - 40, 500, xr + 40, 530], fill=(110, 110, 120, 255))
        d.line([((xl + xr) / 2, 530), ((xl + xr) / 2, y - 150)], fill=CORDA + (255,), width=10)
        plataforma(d, (xl + xr) / 2, y, 380)
        mola(d, (xl + xr) / 2, y - 150, 0, 380)
        pessoa(d, (xl + xr) / 2 + 90, y, 1.0)
        q = ease((p - 0.35) / 0.35)
        tesoura(d, 1000 - 320 * q, 650, abs(math.sin(tg * 6)) if q > 0.9 else 0.6, 0.9)
        for k in range(7):  # público
            pessoa(d, 120 + k * 140, 1640 + 10 * math.sin(tg * 3 + k), 0.8, 255, ((60, 90, 160), (160, 60, 80), (60, 130, 90))[k % 3])
        texto(ov, "Nova York", 50, 900, 1050, WHITE, 255 * ease(p / 0.2))
    elif cid == "para":
        # corda cortada: cai alguns cm e trava (sacode), "uau" do público
        xl, xr = 330, 750
        trilhos(d, xl, xr, 520, 1500)
        d.rectangle([xl - 40, 500, xr + 40, 530], fill=(110, 110, 120, 255))
        d.line([((xl + xr) / 2, 530), ((xl + xr) / 2, 640)], fill=CORDA + (255,), width=10)
        q = ease(p / 0.15)
        y = 820 + 40 * q + (6 * math.sin(tg * 40) * (1 - ease((p - 0.15) / 0.2)) if p > 0.15 else 0)
        plataforma(d, (xl + xr) / 2, y, 380)
        mola(d, (xl + xr) / 2, y - 150, q, 380 + 60)
        pessoa(d, (xl + xr) / 2 + 90, y, 1.0)
        # régua mostrando a queda pequena
        d.line([(900, 820), (900, 860)], fill=GREEN + (255,), width=10)
        texto(ov, "poucos cm", 46, 900, 880, GREEN, 255 * ease((p - 0.2) / 0.2))
        for k in range(7):
            pessoa(d, 120 + k * 140, 1640 - 30 * abs(math.sin(tg * 5 + k)) * ease((p - 0.3) / 0.2), 0.8, 255, ((60, 90, 160), (160, 60, 80), (60, 130, 90))[k % 3])
        texto(ov, "UAU!", 80, W / 2, 1300, YEL, 255 * ease((p - 0.35) / 0.2))
    elif cid == "predio":
        # prédio ganhando andares, elevador subindo dentro
        e = ease(p / 0.9)
        andares = 3 + int(11 * e)
        bw, fh, base = 420, 62, 1500
        x0 = cx - bw / 2
        topo = base - andares * fh
        d.rectangle([x0, topo, x0 + bw, base], fill=PREDIO + (255,), outline=(60, 75, 110, 255), width=6)
        for a in range(andares):
            yy = base - (a + 1) * fh
            for k in range(4):
                if k == 2:
                    continue
                d.rectangle([x0 + 30 + k * 95, yy + 14, x0 + 85 + k * 95, yy + 48], fill=JAN + (255,))
        # poço do elevador
        d.rectangle([x0 + 210, topo + 6, x0 + 290, base], fill=(50, 60, 85, 255))
        ey = base - fh - (base - topo - fh) * (0.5 + 0.5 * math.sin(tg * 1.3))
        d.rectangle([x0 + 214, ey, x0 + 286, ey + fh - 6], fill=YEL + (255,))
        q = back((p - 0.1) / 0.3)
        if q > 0:
            d.rounded_rectangle([700, 640, 1000, 750], radius=30, fill=YEL + (240,))
            texto(ov, "1857", 70 * q + 1, 850, 658, (40, 30, 10))
        mascote(ov, 180, 1560, 0.34, tg, "feliz", lt)
    elif cid == "final":
        bw, fh, base = 300, 60, 1600
        x0 = 700 - bw / 2
        d.rectangle([x0, base - 10 * fh, x0 + bw, base], fill=PREDIO + (255,))
        for a in range(10):
            yy = base - (a + 1) * fh
            for k in range(3):
                d.rectangle([x0 + 25 + k * 95, yy + 14, x0 + 80 + k * 95, yy + 46], fill=JAN + (255,))
        e2 = back((lt - 0.3) / 0.5)
        if e2 > 0:
            bx = W / 2; bwid = 560 * max(0.01, e2)
            d.rounded_rectangle([bx - bwid / 2, 560, bx + bwid / 2, 700], radius=36, fill=(230, 30, 40, 255))
            if e2 > 0.6:
                d.polygon([(bx - 220, 600), (bx - 220, 660), (bx - 170, 630)], fill=WHITE + (255,))
                texto(ov, "Se inscreve!", 60, bx + 30, 592, WHITE)
            texto(ov, "Curioso em 60s", 64, bx, 740, WHITE)
        mascote(ov, 260, 1150, 0.7, tg, "feliz", lt)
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
