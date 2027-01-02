"""Historinha hist_029 — "Como nasceu o zíper?" — Curioso em 60s.

Uso (na raiz do repo): python3 scripts/historias/hist_029.py hist_029.mp4   (ou PREFIXO --preview)
Fatos (checados em 02/01/2027; Wikipedia "Zipper", Lemelson-MIT "Whitcomb Judson", Scientific American):
- 29/08/1893: Whitcomb L. Judson recebe patente do "clasp-locker", fecho para substituir os cadarços de botas e sapatos;
- exibido na Feira Mundial de Chicago de 1893, foi ignorado; travava com frequência e abria sob esforço;
- Gideon Sundback (Suécia -> EUA) trocou os ganchos por duas fileiras de dentes unidas por um cursor;
  passou de 4 para 10 ou 11 elementos por polegada; o fecho começou a ser vendido em 1913 (patente do "Separable Fastener" em 1917);
- 1923: uma fábrica de galochas (B.F. Goodrich) usa o fecho e cria o nome "zipper", onomatopeia do som "zip".
"""
import math, os, sys, random
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import historia as H0
from gerador_quiz_v2 import W, H, YEL, WHITE, GREEN, ease, back, texto, mascote, fundo, formas

RED = (245, 60, 70)
AZUL = (60, 130, 230)
METAL = (200, 205, 215)
TECIDO = (40, 90, 170)
COURO = (120, 75, 45)

CENAS = [
    ("gancho", "Você abre e fecha um todo dia. Mas sabe como nasceu o zíper?", "Como nasceu o zíper?"),
    ("botas", "No fim do século dezenove, fechar uma bota dava trabalho: era cadarço pra cruzar, gancho por gancho.", "Botas cheias de cadarço"),
    ("judson", "Em 1893, o americano Whitcomb Judson patenteou um fecho de ganchos para trocar os cadarços. Mostrou na Feira Mundial de Chicago.", "1893: o fecho de Judson"),
    ("travava", "Só que o fecho travava, abria sozinho com o esforço, e quase ninguém quis.", "Travava e abria sozinho"),
    ("sundback", "Aí o engenheiro Gideon Sundback trocou os ganchos por dentinhos. Passou de quatro para dez ou onze por polegada.", "Dentes no lugar de ganchos"),
    ("cursor", "Um cursor junta as duas fileiras, e os dentes se encaixam um no outro. Esse fecho começou a ser vendido em 1913.", "O cursor une os dentes"),
    ("nome", "Em 1923, uma fábrica de galochas usou o fecho e inventou o nome em inglês, zipper, pelo barulhinho: zip!", "1923: nasce o nome"),
    ("final", "E foi assim que o zíper conquistou as roupas do mundo! Mais histórias no YouTube: se inscreve no Curioso em 60s!", "Mais histórias no YouTube"),
]
TEMA = {"gancho": 0, "botas": 1, "judson": 2, "travava": 3, "sundback": 0, "cursor": 1, "nome": 2, "final": 0}


def ziper(d, cx, y0, y1, ys, passo=34, dente=26, abre=90, cor=METAL):
    """Zíper vertical de y0 a y1. Cursor em ys: acima dele os dentes estão abertos em V, abaixo fechados."""
    y = y0
    i = 0
    while y <= y1:
        if y < ys:
            k = (ys - y) / max(1, ys - y0)
            off = abre * min(1, k * 1.4) + 4
        else:
            off = 0
        lado = -1 if i % 2 == 0 else 1
        x = cx + lado * (off + dente / 2) - dente / 2 * (1 if lado > 0 else -1) * 0
        xa = cx + lado * off
        if lado < 0:
            d.rounded_rectangle([xa - dente, y, xa + dente * 0.35, y + passo * 0.62], radius=5, fill=cor + (255,), outline=(90, 90, 100, 255), width=2)
        else:
            d.rounded_rectangle([xa - dente * 0.35, y, xa + dente, y + passo * 0.62], radius=5, fill=cor + (255,), outline=(90, 90, 100, 255), width=2)
        y += passo / 2
        i += 1
    # cursor
    d.rounded_rectangle([cx - 46, ys - 40, cx + 46, ys + 40], radius=14, fill=(230, 180, 40, 255), outline=(80, 60, 10, 255), width=4)
    d.rounded_rectangle([cx - 18, ys + 30, cx + 18, ys + 120], radius=10, fill=(230, 180, 40, 255), outline=(80, 60, 10, 255), width=4)


def bota(d, x, y, esc=1.0):
    d.polygon([(x - 90 * esc, y - 420 * esc), (x + 70 * esc, y - 420 * esc), (x + 80 * esc, y - 90 * esc), (x + 230 * esc, y - 40 * esc),
               (x + 230 * esc, y), (x - 100 * esc, y)], fill=COURO + (255,), outline=(50, 30, 20, 255))
    d.rectangle([x - 110 * esc, y - 10 * esc, x + 240 * esc, y + 20 * esc], fill=(40, 30, 25, 255))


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
        # jaqueta com zíper subindo e descendo
        d.rounded_rectangle([cx - 300, 700, cx + 300, 1400], radius=60, fill=TECIDO + (255,))
        d.polygon([(cx - 300, 760), (cx - 460, 1200), (cx - 360, 1240), (cx - 260, 900)], fill=TECIDO + (255,))
        d.polygon([(cx + 300, 760), (cx + 460, 1200), (cx + 360, 1240), (cx + 260, 900)], fill=TECIDO + (255,))
        ys = 1330 - 560 * (0.5 + 0.5 * math.sin(lt * 2.2 - 1.5))
        ziper(d, cx, 720, 1380, ys, abre=70)
        if lt > 2.2:
            texto(ov, "?", 150 * back(min(1, (lt - 2.2) / 0.5)) + 1, cx + 330, 560, YEL)
        mascote(ov, 170, 1530, 0.5, tg, "pensando", lt)
    elif cid == "botas":
        bota(d, 420, 1380, 1.6)
        e = min(1, lt / (dur * 0.8))
        n = 7
        xs_l, xs_r = 420 - 60, 420 + 40
        for k in range(n):
            yy = 780 + k * 75
            d.ellipse([xs_l - 12, yy - 12, xs_l + 12, yy + 12], fill=METAL + (255,))
            d.ellipse([xs_r + 48, yy - 12, xs_r + 72, yy + 12], fill=METAL + (255,))
        tot = n - 1
        feitos = e * tot
        for k in range(int(feitos) + 1):
            if k >= tot:
                break
            fr = min(1, feitos - k)
            y1 = 1230 - k * 75; y2 = y1 - 75
            ax, ay, bx, by = xs_l, y1, xs_r + 60, y2
            d.line([(ax, ay), (ax + (bx - ax) * fr, ay + (by - ay) * fr)], fill=WHITE + (255,), width=8)
            ax, bx = xs_r + 60, xs_l
            d.line([(ax, ay), (ax + (bx - ax) * fr, ay + (by - ay) * fr)], fill=WHITE + (255,), width=8)
        texto(ov, "cruza... cruza...", 56, 800, 700, YEL) if lt > 0.8 else None
        mascote(ov, 900, 1530, 0.5, tg, "pensando", lt)
    elif cid == "judson":
        e = ease(min(1, lt / 1.4))
        ano = int(1850 + 43 * e)
        texto(ov, str(ano), 150, cx, 560, YEL)
        # fecho de ganchos: fileira de ganchos e olhais se fechando
        fech = ease(min(1, max(0, (lt - 1.2) / 2.0)))
        for k in range(6):
            yy = 860 + k * 90
            gap = 120 * (1 - fech)
            d.line([(cx - 160 - gap, yy), (cx - 20 - gap, yy)], fill=METAL + (255,), width=10)
            d.arc([cx - 50 - gap, yy - 30, cx + 10 - gap, yy + 30], 270, 90, fill=METAL + (255,), width=10)
            d.ellipse([cx + 10 + gap, yy - 25, cx + 60 + gap, yy + 25], outline=METAL + (255,), width=10)
            d.line([(cx + 60 + gap, yy), (cx + 180 + gap, yy)], fill=METAL + (255,), width=10)
        texto(ov, "Feira de Chicago", 54, cx, 1440, WHITE) if p > 0.6 else None
        mascote(ov, 920, 1530, 0.5, tg, "normal", lt)
    elif cid == "travava":
        sh = 14 * math.sin(lt * 30) if 0.6 < lt < 1.8 else 0
        abre = ease(min(1, max(0, (lt - 1.8) / 0.8)))
        for k in range(6):
            yy = 760 + k * 90
            gap = 160 * abre * (1 if k % 2 else 0.6)
            d.line([(cx - 160 - gap + sh, yy), (cx - 20 - gap + sh, yy)], fill=METAL + (255,), width=10)
            d.arc([cx - 50 - gap + sh, yy - 30, cx + 10 - gap + sh, yy + 30], 270, 90, fill=METAL + (255,), width=10)
            d.ellipse([cx + 10 + gap + sh, yy - 25, cx + 60 + gap + sh, yy + 25], outline=METAL + (255,), width=10)
            d.line([(cx + 60 + gap + sh, yy), (cx + 180 + gap + sh, yy)], fill=METAL + (255,), width=10)
        if 0.6 < lt < 1.8:
            texto(ov, "TRAVOU!", 80, cx, 560, RED)
        if lt > 2.6:
            e = back(min(1, (lt - 2.6) / 0.4))
            L = 180 * e
            d.line([(cx - L, 1000 - L), (cx + L, 1000 + L)], fill=RED + (255,), width=26)
            d.line([(cx - L, 1000 + L), (cx + L, 1000 - L)], fill=RED + (255,), width=26)
            texto(ov, "ninguém quis", 60, cx, 1340, WHITE)
        mascote(ov, 170, 1530, 0.5, tg, "triste" if lt > 2.6 else "pensando", lt)
    elif cid == "sundback":
        # régua de 1 polegada com 4 -> 10 dentes
        e = ease(min(1, max(0, (lt - 1.0) / 2.0)))
        n = int(4 + 6 * e + 0.001)
        x0, x1, yy = 190, 890, 1000
        d.rectangle([x0, yy + 70, x1, yy + 110], fill=(240, 220, 150, 255))
        for t in range(11):
            xt = x0 + (x1 - x0) * t / 10
            d.line([(xt, yy + 70), (xt, yy + 90 if t % 5 else yy + 105)], fill=(60, 40, 20, 255), width=3)
        texto(ov, "1 polegada (2,5 cm)", 42, cx, yy + 130, WHITE)
        larg = (x1 - x0) / n
        for k in range(n):
            xa = x0 + k * larg + larg * 0.15
            d.rounded_rectangle([xa, yy - 90, xa + larg * 0.7, yy + 50], radius=8, fill=METAL + (255,), outline=(90, 90, 100, 255), width=3)
        texto(ov, f"{n} dentes", 100, cx, 640, YEL)
        texto(ov, "antes: 4 ganchos", 48, cx, 1380, WHITE)
        mascote(ov, 920, 1530, 0.5, tg, "feliz" if n >= 10 else "normal", lt)
    elif cid == "cursor":
        ys = 760 + 560 * ease(min(1, lt / (dur * 0.7)))
        ziper(d, cx, 700, 1380, ys, passo=44, dente=34, abre=150)
        if p > 0.75:
            texto(ov, "1913", 120 * back(min(1, (p - 0.75) / 0.1)) + 1, 220, 1150, YEL)
        texto(ov, "encaixa!", 60, 820, 1100, GREEN) if ys > 1000 else None
        mascote(ov, 900, 1530, 0.5, tg, "feliz", lt)
    elif cid == "nome":
        # galocha com zíper fechando e "ZIP!" crescendo
        bota(d, 380, 1380, 1.5)
        ys = 800 + 520 * ease(min(1, lt / 1.6))
        ziper(d, 350, 770, 1320, ys, passo=30, dente=20, abre=40, cor=(230, 230, 235))
        if lt > 1.5:
            e = back(min(1, (lt - 1.5) / 0.5))
            texto(ov, "ZIP!", 170 * e + 1, 790, 820, YEL)
            texto(ov, "zipper", 80 * e + 1, 790, 1060, WHITE)
        texto(ov, "1923", 110, 790, 560, YEL)
        mascote(ov, 900, 1530, 0.5, tg, "feliz", lt)
    elif cid == "final":
        e2 = back(min(1, max(0, (lt - 0.3) / 0.5)))
        if e2 > 0:
            bw = 640 * max(0.01, e2)
            d.rounded_rectangle([cx - bw / 2, 520, cx + bw / 2, 670], radius=40, fill=(230, 30, 40, 255))
            if e2 > 0.6:
                d.polygon([(cx - 220, 560), (cx - 220, 630), (cx - 160, 595)], fill=WHITE + (255,))
                texto(ov, "Se inscreve!", 64, cx + 50, 550, WHITE)
            texto(ov, "Curioso em 60s", 64, cx, 695, WHITE)
        ys = 1250 - 330 * (0.5 + 0.5 * math.sin(lt * 2))
        ziper(d, 250, 880, 1300, ys, passo=36, dente=24, abre=60)
        mascote(ov, 640, 1440, 0.6, tg, "feliz", lt)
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
