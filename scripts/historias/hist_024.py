"""Historinha hist_024 — "Por que a panela de pressão cozinha mais rápido?" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_024.py hist_024.mp4   (ou PREFIXO --preview)
Fatos (checados em 28/12/2026):
- ao nível do mar a água ferve a 100 °C (Lance 20/12/2026; PrePara Enem);
- a tampa veda e o vapor preso eleva a pressão; ~120 °C a ~198,7 kPa, "quase o dobro da pressão
  atmosférica ao nível do mar" (Lance 20/12/2026); Wikipedia: ~1 bar acima da atmosférica → ~120 °C;
- cozimento leva "entre metade e um quarto do tempo" da fervura comum (Wikipedia "Pressure cooker");
- válvula controladora libera o excesso de vapor; válvula de segurança é a saída de emergência se a
  principal entupir (Lance; PrePara Enem);
- Denis Papin, francês, criou o "digestor a vapor" em 1679 (Wikipedia; Correio Braziliense).
"""
import math, os, sys
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, GREEN, ease, back, texto, mascote, fundo, formas

AZUL = (90, 180, 255)
RED = (240, 70, 70)
METAL = (190, 200, 215)
METAL_E = (120, 130, 150)
FOGO = [(255, 90, 40), (255, 170, 40), (255, 230, 90)]

CENAS = [
    ("gancho", "Por que a panela de pressão cozinha tão rápido?", "Por que tão rápido?"),
    ("comum", "Numa panela comum, ao nível do mar, a água ferve a 100 graus. E dali não passa: o calor extra só vira vapor, que escapa.", "Panela comum: 100°C"),
    ("tampa", "A panela de pressão tem uma tampa que veda tudo. O vapor fica preso lá dentro e a pressão sobe: quase o dobro da pressão do ar.", "Tampa vedada"),
    ("ferve", "Com mais pressão, a água precisa de mais energia pra ferver. Lá dentro, ela chega a uns 120 graus!", "Ferve a 120°C"),
    ("rapido", "Água mais quente cozinha mais rápido. O cozimento leva de metade a um quarto do tempo da panela comum.", "Até 4x mais rápido"),
    ("valvula", "E o chiado? É a válvula soltando o excesso de vapor. Se ela entupir, a válvula de segurança vira a saída de emergência.", "A válvula"),
    ("papin", "A ideia é antiga: em 1679, o francês Denis Papin criou o digestor a vapor, o avô da panela de pressão.", "Desde 1679"),
    ("final", "Agora você sabe o segredo da panela de pressão. Mais histórias no YouTube: se inscreve no Curioso em 60s!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "comum": 1, "tampa": 2, "ferve": 3, "rapido": 1, "valvula": 2, "papin": 3, "final": 0}


def fogo(d, cx, y, tg, w=300):
    for k in range(7):
        x = cx - w / 2 + k * w / 6
        h = 60 + 30 * math.sin(tg * 9 + k * 1.7)
        c = FOGO[k % 3]
        d.polygon([(x - 26, y), (x + 26, y), (x, y - h)], fill=c + (240,))
    d.rectangle([cx - w / 2 - 40, y, cx + w / 2 + 40, y + 24], fill=(70, 70, 80, 255))


def panela(d, cx, by, w=420, h=260, tampa=False, tampa_dy=0):
    """Panela com base em by; devolve o topo (y)."""
    top = by - h
    d.rounded_rectangle([cx - w / 2, top, cx + w / 2, by], radius=30, fill=METAL + (255,), outline=METAL_E + (255,), width=6)
    d.rectangle([cx - w / 2 - 70, top + 40, cx - w / 2, top + 64], fill=(60, 60, 70, 255))
    d.rectangle([cx + w / 2, top + 40, cx + w / 2 + 70, top + 64], fill=(60, 60, 70, 255))
    if tampa:
        ty = top + tampa_dy
        d.rounded_rectangle([cx - w / 2 - 14, ty - 34, cx + w / 2 + 14, ty + 6], radius=16, fill=(160, 170, 190, 255), outline=METAL_E + (255,), width=6)
        d.rectangle([cx - 18, ty - 80, cx + 18, ty - 34], fill=(70, 70, 80, 255))
    return top


def vapor(d, x, y, tg, n=5, alt=300, a=170, esp=1.0):
    for k in range(n):
        q = ((tg * 0.8 + k / n) % 1.0)
        yy = y - alt * q
        xx = x + 30 * math.sin(tg * 3 + k) * esp
        r = 20 + 40 * q
        d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=(240, 245, 255, int(a * (1 - q))))


def termometro(ov, d, x, y, val, vmax=130, vmin=20, txt=True):
    h = 520
    d.rounded_rectangle([x - 28, y - h, x + 28, y], radius=28, fill=(250, 250, 255, 230), outline=METAL_E + (255,), width=5)
    d.ellipse([x - 52, y - 20, x + 52, y + 84], fill=RED + (255,))
    f = max(0, min(1, (val - vmin) / (vmax - vmin)))
    d.rectangle([x - 14, y - (h - 30) * f - 10, x + 14, y + 20], fill=RED + (255,))
    for g, lbl in ((100, "100"), (120, "120")):
        gy = y - (h - 30) * (g - vmin) / (vmax - vmin) - 10
        d.line([(x + 30, gy), (x + 60, gy)], fill=WHITE + (255,), width=5)
        texto(ov, lbl, 40, x + 110, gy - 24, WHITE)
    if txt:
        texto(ov, f"{int(round(val))}°C", 72, x, y + 100, YEL)


def frame(cid, fala, leg, lt, dur, tg, total):
    im = fundo(TEMA[cid], tg).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    formas(ov, TEMA[cid], tg)
    d = ImageDraw.Draw(ov)
    p = lt / dur
    cx = W / 2
    if cid == "gancho":
        # panela de pressão chiando + relógio girando rápido
        fogo(d, 400, 1420, tg)
        tremor = 4 * math.sin(tg * 40)
        top = panela(d, 400 + tremor, 1400, tampa=True)
        vapor(d, 400, top - 90, tg * 2.5, n=6, alt=280)
        rx, ry, rr = 830, 900, 150
        d.ellipse([rx - rr, ry - rr, rx + rr, ry + rr], fill=(255, 255, 255, 240), outline=YEL + (255,), width=10)
        a = tg * 6
        d.line([(rx, ry), (rx + 110 * math.sin(a), ry - 110 * math.cos(a))], fill=(40, 40, 60, 255), width=10)
        d.line([(rx, ry), (rx + 70 * math.sin(a / 12), ry - 70 * math.cos(a / 12))], fill=(40, 40, 60, 255), width=14)
        texto(ov, "?", 150 * back(min(1, max(0, (lt - 1.2) / 0.5))) + 1, 830, 560, YEL)
        mascote(ov, 870, 1560, 0.4, tg, "pensando", lt)
    elif cid == "comum":
        fogo(d, 420, 1420, tg)
        top = panela(d, 420, 1400)
        d.rectangle([420 - 196, top + 70, 420 + 196, 1394], fill=AZUL + (200,))
        for k in range(9):  # bolhas subindo
            q = (tg * 0.9 + k / 9) % 1
            bx = 260 + k * 38
            by = 1380 - (1380 - top - 80) * q
            d.ellipse([bx - 10, by - 10, bx + 10, by + 10], fill=(230, 240, 255, 220))
        vapor(d, 420, top - 20, tg, n=6, alt=420, esp=2)
        e = ease(min(1, lt / 2.0))
        termometro(ov, d, 860, 1250, 25 + 75 * e)
        if p > 0.55:
            texto(ov, "não passa disso", 54, cx, 560, WHITE)
        mascote(ov, 160, 1640, 0.3, tg, "normal", lt)
    elif cid == "tampa":
        fogo(d, cx, 1420, tg, w=360)
        e = ease(min(1, lt / 1.3))
        top = panela(d, cx, 1400, w=520, h=360, tampa=True, tampa_dy=-220 * (1 - e))
        if e > 0.98:
            # moléculas de vapor presas batendo nas paredes
            for k in range(16):
                sx = math.sin(tg * (1.3 + k * 0.11) + k * 2.1)
                sy = math.cos(tg * (1.7 + k * 0.07) + k * 1.3)
                mx = cx + 220 * sx
                my = top + 180 + 150 * sy
                d.ellipse([mx - 14, my - 14, mx + 14, my + 14], fill=(240, 245, 255, 230))
            # manômetro
            gx, gy, gr = 820, 780, 130
            d.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=(255, 255, 255, 240), outline=METAL_E + (255,), width=8)
            f = ease(min(1, max(0, (p - 0.3) / 0.5)))
            ang = math.radians(-220 + 200 * f)
            d.line([(gx, gy), (gx + 95 * math.cos(ang), gy + 95 * math.sin(ang))], fill=RED + (255,), width=10)
            texto(ov, "1x", 34, gx - 60, gy + 30, (60, 60, 80))
            texto(ov, "2x", 34, gx + 60, gy + 30, (60, 60, 80))
            if f > 0.9:
                texto(ov, "quase 2x!", 60, gx, gy + 140, YEL)
        texto(ov, "vapor preso", 56, 300, 600, WHITE)
        mascote(ov, 150, 1640, 0.3, tg, "pensando", lt)
    elif cid == "ferve":
        fogo(d, 400, 1420, tg)
        top = panela(d, 400, 1400, tampa=True)
        f = ease(min(1, max(0, (p - 0.2) / 0.55)))
        termometro(ov, d, 860, 1250, 100 + 20 * f)
        if f > 0.95:
            texto(ov, "+20 graus!", 64 * back(min(1, (p - 0.75) / 0.15)) + 1, 400, 700, YEL)
        texto(ov, "mais pressão", 52, 400, 560, WHITE)
        mascote(ov, 160, 1650, 0.28, tg, "feliz" if f > 0.95 else "normal", lt)
    elif cid == "rapido":
        texto(ov, "tempo de cozimento", 56, cx, 600, WHITE)
        e = ease(min(1, lt / 1.6))
        # barra comum (cheia) e barra pressão (1/2 a 1/4)
        x0, x1 = 160, 940
        texto(ov, "panela comum", 46, 360, 760, WHITE)
        d.rounded_rectangle([x0, 830, x0 + (x1 - x0) * e, 930], radius=24, fill=RED + (255,))
        texto(ov, "pressão", 46, 280, 1010, WHITE)
        g = ease(min(1, max(0, (p - 0.3) / 0.3)))
        frac = 0.5 - 0.25 * ease(min(1, max(0, (p - 0.6) / 0.25)))
        d.rounded_rectangle([x0, 1080, x0 + max(30, (x1 - x0) * frac * g), 1180], radius=24, fill=GREEN + (255,))
        if g > 0.95:
            lbl = "1/2" if p < 0.72 else "1/4"
            texto(ov, lbl, 70, x0 + (x1 - x0) * frac + 110, 1090, YEL)
        mascote(ov, 820, 1520, 0.38, tg, "feliz" if p > 0.7 else "normal", lt)
    elif cid == "valvula":
        fogo(d, 380, 1420, tg)
        top = panela(d, 380, 1400, tampa=True)
        # pino balançando + jatos de vapor
        pin_y = top - 80 - 14 * abs(math.sin(tg * 14))
        d.rectangle([380 - 26, pin_y - 50, 380 + 26, pin_y], fill=(40, 40, 50, 255))
        vapor(d, 380, pin_y - 50, tg * 3, n=7, alt=300)
        texto(ov, "tsss!", 64, 600, 820, WHITE)
        # válvula de segurança vermelha
        sx = 380 + 150
        d.ellipse([sx - 24, top - 64, sx + 24, top - 30], fill=RED + (255,))
        if p > 0.5:
            d.line([(sx + 30, top - 50), (840, 1000)], fill=RED + (230,), width=6)
            texto(ov, "segurança", 50, 860, 1020, RED)
            texto(ov, "emergência", 44, 860, 1090, WHITE)
        mascote(ov, 870, 1560, 0.34, tg, "normal", lt)
    elif cid == "papin":
        # contador de ano descendo até 1679 + digestor antigo
        e = ease(min(1, lt / 1.8))
        ano = int(2026 - (2026 - 1679) * e)
        texto(ov, str(ano), 160, cx, 560, YEL)
        bx, by = cx, 1400
        d.rectangle([bx - 180, by - 340, bx + 180, by], fill=(150, 110, 70, 255), outline=(90, 60, 30, 255), width=8)
        d.rectangle([bx - 220, by - 380, bx + 220, by - 330], fill=(110, 80, 50, 255))
        d.rectangle([bx - 30, by - 520, bx + 30, by - 380], fill=(90, 60, 30, 255))
        d.rectangle([bx - 240, by - 540, bx + 240, by - 500], fill=(90, 60, 30, 255))
        if e > 0.95:
            vapor(d, bx + 200, by - 380, tg, n=4, alt=200)
            texto(ov, "digestor a vapor", 56, cx, 1440, WHITE)
        mascote(ov, 900, 1660, 0.28, tg, "feliz" if e > 0.95 else "pensando", lt)
    elif cid == "final":
        vapor(d, 250, 1500, tg, n=5, alt=700, esp=2)
        vapor(d, 830, 1500, tg + 0.5, n=5, alt=700, esp=2)
        e2 = back(min(1, max(0, (lt - 0.3) / 0.5)))
        if e2 > 0:
            bw = 640 * max(0.01, e2)
            d.rounded_rectangle([cx - bw / 2, 520, cx + bw / 2, 670], radius=40, fill=(230, 30, 40, 255))
            if e2 > 0.6:
                d.polygon([(cx - 220, 560), (cx - 220, 630), (cx - 160, 595)], fill=WHITE + (255,))
                texto(ov, "Se inscreve!", 64, cx + 50, 550, WHITE)
            texto(ov, "Curioso em 60s", 64, cx, 695, WHITE)
        mascote(ov, 760, 1150, 0.7, tg, "feliz", lt)
    d.rectangle([0, 0, int(W * tg / total), 14], fill=YEL + (255,))
    H0.legenda(ov, leg, lt)
    H0.sub(ov, fala, lt, dur)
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
