"""Imagens do artigo "Conhecendo o Word" (curso do SENAI).

Ilustrações da tela do Word, não prints: o desenho segue o Word do Microsoft 365 em português.
Mesmo estilo visual dos outros conjuntos (fundo cinza-claro, cartões brancos, fonte Inter),
mas desenhado direto em SVG e renderizado com cairosvg, sem navegador.

    pip install cairosvg pillow
    python3 fonte/senai-informatica-avancada/conhecendo-o-word/gerar.py            # todas
    python3 fonte/senai-informatica-avancada/conhecendo-o-word/gerar.py tela-do-word
"""
import pathlib
import sys
from xml.sax.saxutils import escape

import cairosvg
from PIL import Image, ImageFont

OUT = pathlib.Path(__file__).parent / "saida"
W = 1600
FUNDO = "#F3F5F8"
TXT = "#1F2937"
CINZA = "#6B7280"
AZUL = "#2563EB"
WORD = "#2B579A"
SEL = "#C9DBF5"
FONTES = pathlib.Path("/usr/share/fonts/opentype/inter")
PESOS = {400: "Regular", 500: "Medium", 600: "SemiBold", 700: "Bold", 800: "ExtraBold"}


def largura(texto, tam, peso=400):
    f = ImageFont.truetype(str(FONTES / f"Inter-{PESOS[peso]}.otf"), size=tam * 4)
    return f.getlength(texto) / 4


def t(x, y, texto, tam=18, peso=400, cor=TXT, anc="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="Inter" font-size="{tam}" font-weight="{peso}" '
            f'fill="{cor}" text-anchor="{anc}" {extra}>{escape(texto)}</text>')


def sombra(x, y, w, h, r=20):
    camadas = ""
    for i, a in enumerate((0.035, 0.03, 0.025, 0.02, 0.015)):
        d = 4 + i * 4
        camadas += (f'<rect x="{x - d / 2}" y="{y + d * 0.6}" width="{w + d}" height="{h + d / 2}" '
                    f'rx="{r + d / 2}" fill="#0F172A" fill-opacity="{a}"/>')
    return camadas


def cartao(x, y, w, h, r=20, cor="#fff"):
    return sombra(x, y, w, h, r) + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{cor}"/>'


def selo(x, y, n, r=17):
    return (f'<circle cx="{x}" cy="{y}" r="{r + 3}" fill="#fff"/><circle cx="{x}" cy="{y}" r="{r}" fill="{AZUL}"/>'
            + t(x, y + 6.5, str(n), 18, 800, "#fff", "middle"))


def svg(h, corpo):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}">'
            f'<rect width="{W}" height="{h}" fill="{FUNDO}"/>{corpo}</svg>')


def rotulo(cx, y, texto, sub=None):
    s = t(cx, y, texto, 26, 700, TXT, "middle")
    if sub:
        for i, linha in enumerate(sub if isinstance(sub, list) else [sub]):
            s += t(cx, y + 34 + i * 25, linha, 18, 400, CINZA, "middle")
    return s


# ------------------------------------------------------------------ 1. a tela do Word
def tela_do_word():
    x0, y0, jw, jh = 60, 56, 1060, 790
    s = sombra(x0, y0, jw, jh, 14)
    s += f'<clipPath id="j"><rect x="{x0}" y="{y0}" width="{jw}" height="{jh}" rx="14"/></clipPath><g clip-path="url(#j)">'
    s += f'<rect x="{x0}" y="{y0}" width="{jw}" height="{jh}" fill="#fff"/>'
    # barra de título
    s += f'<rect x="{x0}" y="{y0}" width="{jw}" height="46" fill="{WORD}"/>'
    s += f'<rect x="{x0 + 18}" y="{y0 + 13}" width="20" height="20" rx="3" fill="none" stroke="#fff" stroke-width="2"/>'
    s += f'<rect x="{x0 + 23}" y="{y0 + 13}" width="10" height="7" fill="#fff"/>'
    s += f'<path d="M{x0 + 56} {y0 + 23} a8 8 0 1 1 4 7 M{x0 + 56} {y0 + 16} v8 h8" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round"/>'
    s += t(x0 + jw / 2, y0 + 29, "Documento1 - Word", 17, 600, "#fff", "middle")
    for i, d in enumerate(("M0 0 h14", "M0 -7 h14 v14 h-14 z", "M0 -7 l14 14 M14 -7 l-14 14")):
        s += f'<path transform="translate({x0 + jw - 140 + i * 46},{y0 + 23})" d="{d}" fill="none" stroke="#fff" stroke-width="2"/>'
    # guias
    gy = y0 + 46
    s += f'<rect x="{x0}" y="{gy}" width="{jw}" height="44" fill="#F3F3F3"/>'
    gx = x0 + 14
    for nome in ("Arquivo", "Página Inicial", "Inserir", "Design", "Layout", "Referências", "Revisão", "Exibir"):
        wn = largura(nome, 16, 500)
        if nome == "Arquivo":
            s += f'<rect x="{gx - 4}" y="{gy + 8}" width="{wn + 28}" height="30" rx="4" fill="{WORD}"/>'
            s += t(gx + 10, gy + 28, nome, 16, 600, "#fff")
        elif nome == "Página Inicial":
            s += t(gx + 10, gy + 28, nome, 16, 700, WORD)
            s += f'<rect x="{gx + 10}" y="{gy + 37}" width="{wn}" height="3" rx="1.5" fill="{WORD}"/>'
        else:
            s += t(gx + 10, gy + 28, nome, 16, 500, "#374151")
        gx += wn + 34
    # faixa de opções
    fy = gy + 44
    fh = 118
    s += f'<rect x="{x0}" y="{fy}" width="{jw}" height="{fh}" fill="#FAFAFA"/>'
    s += f'<line x1="{x0}" y1="{fy + fh}" x2="{x0 + jw}" y2="{fy + fh}" stroke="#D1D5DB"/>'

    def grupo(gx, gw, nome):
        return (t(gx + gw / 2, fy + fh - 12, nome, 13, 500, CINZA, "middle")
                + f'<line x1="{gx + gw}" y1="{fy + 12}" x2="{gx + gw}" y2="{fy + fh - 12}" stroke="#E5E7EB"/>')
    # Área de Transferência
    g1 = x0 + 10
    s += f'<rect x="{g1 + 22}" y="{fy + 14}" width="40" height="48" rx="5" fill="#E5E7EB"/><rect x="{g1 + 30}" y="{fy + 24}" width="24" height="30" rx="3" fill="#fff" stroke="#9CA3AF"/>'
    s += t(g1 + 42, fy + 80, "Colar", 14, 500, "#374151", "middle") + grupo(g1, 92, "Transferência")
    # Fonte
    g2 = g1 + 102
    s += f'<rect x="{g2 + 10}" y="{fy + 14}" width="170" height="30" rx="4" fill="#fff" stroke="#CBD5E1"/>' + t(g2 + 20, fy + 34, "Aptos (Corpo)", 15, 400)
    s += f'<rect x="{g2 + 188}" y="{fy + 14}" width="52" height="30" rx="4" fill="#fff" stroke="#CBD5E1"/>' + t(g2 + 203, fy + 34, "12", 15, 400)
    for i, (letra, deco) in enumerate((("N", 'font-weight="800"'), ("I", 'font-style="italic"'), ("S", 'text-decoration="underline"'))):
        bx = g2 + 12 + i * 40
        s += f'<rect x="{bx}" y="{fy + 52}" width="32" height="30" rx="4" fill="#fff" stroke="#E5E7EB"/>'
        s += f'<text x="{bx + 16}" y="{fy + 73}" font-family="Inter" font-size="17" fill="{TXT}" text-anchor="middle" {deco}>{letra}</text>'
    s += f'<line x1="{g2 + 32 + 14}" y1="{fy + 77}" x2="{g2 + 32 + 22}" y2="{fy + 77}" stroke="none"/>'
    s += t(g2 + 150, fy + 73, "A", 19, 700, TXT, "middle") + f'<rect x="{g2 + 140}" y="{fy + 77}" width="20" height="4" fill="#DC2626"/>'
    s += t(g2 + 196, fy + 73, "ab", 15, 700, TXT, "middle") + f'<rect x="{g2 + 182}" y="{fy + 77}" width="28" height="4" fill="#FACC15"/>'
    s += grupo(g2, 252, "Fonte")
    # Parágrafo
    g3 = g2 + 262
    for i in range(3):
        s += f'<circle cx="{g3 + 20}" cy="{fy + 22 + i * 8}" r="2.3" fill="#374151"/><line x1="{g3 + 27}" y1="{fy + 22 + i * 8}" x2="{g3 + 44}" y2="{fy + 22 + i * 8}" stroke="#374151" stroke-width="2"/>'
    alin = [(0, 0, 0, 0), (4, 0, 4, 0), (8, 0, 8, 0), (0, 0, 0, 0)]
    for i, nome in enumerate(("esq", "cen", "dir", "just")):
        bx = g3 + 12 + i * 38
        s += f'<rect x="{bx}" y="{fy + 52}" width="32" height="30" rx="4" fill="#fff" stroke="#E5E7EB"/>'
        for k, comp in enumerate((18, 12, 18, 12)):
            if nome == "just":
                comp = 18
            dx = {"esq": 0, "cen": (18 - comp) / 2, "dir": 18 - comp, "just": 0}[nome]
            s += f'<line x1="{bx + 7 + dx}" y1="{fy + 59 + k * 5}" x2="{bx + 7 + dx + comp}" y2="{fy + 59 + k * 5}" stroke="#374151" stroke-width="2"/>'
    s += grupo(g3, 172, "Parágrafo")
    # Estilos
    g4 = g3 + 182
    for i, (nome, tam, peso, cor) in enumerate((("Normal", 15, 400, TXT), ("Sem Espaço", 15, 400, TXT), ("Título 1", 17, 600, WORD), ("Título 2", 15, 600, WORD))):
        bx = g4 + 10 + i * 104
        borda = AZUL if i == 0 else "#E5E7EB"
        s += f'<rect x="{bx}" y="{fy + 16}" width="96" height="62" rx="5" fill="#fff" stroke="{borda}" stroke-width="{2 if i == 0 else 1}"/>'
        s += t(bx + 48, fy + 41, "AaBbCc", tam, peso, cor, "middle") + t(bx + 48, fy + 66, nome, 12, 500, CINZA, "middle")
    s += t(g4 + 214, fy + fh - 12, "Estilos", 13, 500, CINZA, "middle")
    # régua
    ry = fy + fh
    s += f'<rect x="{x0}" y="{ry}" width="{jw}" height="30" fill="#EDEDED"/>'
    px, pw = x0 + 250, 560
    s += f'<rect x="{px}" y="{ry + 7}" width="{pw}" height="16" fill="#fff" stroke="#D1D5DB"/>'
    s += f'<rect x="{px}" y="{ry + 7}" width="60" height="16" fill="#D9D9D9"/><rect x="{px + pw - 60}" y="{ry + 7}" width="60" height="16" fill="#D9D9D9"/>'
    for k in range(1, 22):
        xx = px + 60 + k * 20
        if xx < px + pw - 60:
            alto = 7 if k % 2 == 0 else 4
            s += f'<line x1="{xx}" y1="{ry + 15 - alto / 2}" x2="{xx}" y2="{ry + 15 + alto / 2}" stroke="#6B7280"/>'
    s += f'<path d="M{px + 54} {ry + 3} h12 l-6 7 z M{px + 54} {ry + 27} h12 l-6 -7 z" fill="#6B7280"/>'
    # área do documento
    ay = ry + 30
    sy = y0 + jh - 36
    s += f'<rect x="{x0}" y="{ay}" width="{jw}" height="{sy - ay}" fill="#E3E5E8"/>'
    s += f'<rect x="{px + 3}" y="{ay + 26}" width="{pw}" height="{sy - ay}" fill="#0F172A" fill-opacity=".08"/>'
    s += f'<rect x="{px}" y="{ay + 22}" width="{pw}" height="{sy - ay}" fill="#fff"/>'
    tx = px + 60
    s += t(tx, ay + 88, "Padaria Pão Quente", 26, 700, TXT)
    linhas = ["A padaria abre de segunda a sábado, das 6h às 20h.",
              "Aos domingos, abre das 7h às 12h. As encomendas de",
              "bolo podem ser feitas no balcão ou pelo telefone."]
    for i, linha in enumerate(linhas):
        s += t(tx, ay + 136 + i * 30, linha, 17, 400, "#374151")
    ultima = "Obrigada pela preferência!"
    s += t(tx, ay + 136 + 3 * 30 + 16, ultima, 17, 400, "#374151")
    cx = tx + largura(ultima, 17) + 9
    cy = ay + 136 + 3 * 30 + 16
    s += f'<rect x="{cx}" y="{cy - 17}" width="2.5" height="22" fill="{TXT}"/>'
    # barra de status
    s += f'<rect x="{x0}" y="{sy}" width="{jw}" height="36" fill="#F3F3F3"/><line x1="{x0}" y1="{sy}" x2="{x0 + jw}" y2="{sy}" stroke="#D1D5DB"/>'
    s += t(x0 + 18, sy + 23, "Página 1 de 1", 14, 500, "#4B5563") + t(x0 + 140, sy + 23, "35 palavras", 14, 500, "#4B5563")
    s += t(x0 + 250, sy + 23, "Português (Brasil)", 14, 500, "#4B5563")
    zx = x0 + jw - 250
    s += t(zx, sy + 24, "−", 18, 600, "#4B5563") + f'<line x1="{zx + 20}" y1="{sy + 18}" x2="{zx + 150}" y2="{sy + 18}" stroke="#9CA3AF" stroke-width="2"/>'
    s += f'<rect x="{zx + 82}" y="{sy + 10}" width="6" height="16" rx="2" fill="#4B5563"/>' + t(zx + 158, sy + 24, "+", 18, 600, "#4B5563")
    s += t(zx + 186, sy + 23, "100%", 14, 600, "#4B5563")
    s += '</g>'
    # selos
    s += selo(x0 + jw / 2 + largura("Documento1 - Word", 17, 600) / 2 + 30, y0 + 23, 1)
    s += selo(gx + 8, gy + 22, 2)
    s += selo(g4 + 430, fy + 48, 3)
    s += selo(px - 22, ry + 15, 4)
    s += selo(px + pw + 40, ay + 200, 5)
    s += selo(cx + 30, cy - 7, 6)
    s += selo(x0 + 410, sy + 18, 7)
    s += selo(zx - 26, sy + 18, 8)
    # legenda
    lx = x0 + jw + 50
    itens = [("Barra de título", "o nome do arquivo"), ("Guias", "Página Inicial, Inserir, Exibir..."),
             ("Faixa de opções", "os botões da guia aberta"), ("Régua", "as margens da folha"),
             ("Área do documento", "a folha onde você escreve"), ("Cursor", "a barrinha onde o texto entra"),
             ("Barra de status", "a página e o número de palavras"), ("Zoom", "aproxima ou afasta a folha")]
    lw = W - lx - 50
    s += cartao(lx, y0, lw, jh, 20)
    for i, (nome, desc) in enumerate(itens):
        yy = y0 + 60 + i * 92
        s += selo(lx + 44, yy, i + 1, 17)
        s += t(lx + 76, yy + 2, nome, 21, 700, TXT) + t(lx + 76, yy + 30, desc, 16.5, 400, CINZA)
    return svg(902, s)


# ------------------------------------------------------------------ 2. selecionar texto
TEXTO_SEL = [["A", "Padaria", "Pão", "Quente", "abre"], ["de", "segunda", "a", "sábado,", "das"],
             ["6h", "às", "20h.", "Aos", "domingos,"], ["abre", "das", "7h", "às", "12h."]]


def mouse(x, y, esc=1.0):
    return (f'<g transform="translate({x},{y}) scale({esc})">'
            '<rect x="0" y="0" width="54" height="80" rx="27" fill="#fff" stroke="#374151" stroke-width="3"/>'
            '<line x1="27" y1="0" x2="27" y2="32" stroke="#374151" stroke-width="3"/>'
            '<path d="M3 32 h48" stroke="#374151" stroke-width="3"/>'
            '<path d="M27 2 h0 a25 25 0 0 0 -24 27 v3 h24 z" fill="#93C5FD"/></g>')


def ponteiro(x, y):
    return (f'<path transform="translate({x},{y})" d="M0 0 v30 l8 -7 l6 13 l5 -2 l-6 -13 l11 0 z" '
            'fill="#fff" stroke="#111827" stroke-width="2.2" stroke-linejoin="round"/>')


def paragrafo(x, y, modo):
    s = ""
    tam, alt = 21, 40
    esp = largura(" ", tam)
    for li, palavras in enumerate(TEXTO_SEL):
        yy = y + li * alt
        xx = x
        pos = []
        for p in palavras:
            w = largura(p, tam)
            pos.append((xx, w, p))
            xx += w + esp
        if modo == "paragrafo":
            s += f'<rect x="{x - 3}" y="{yy - 24}" width="{xx - esp - x + 6}" height="32" fill="{SEL}"/>'
        for idx, (px, w, p) in enumerate(pos):
            marca = (modo == "palavra" and li == 0 and idx == 1) or \
                    (modo == "trecho" and ((li == 1 and idx >= 1) or li >= 2))
            if marca:
                fim = w + (esp if (modo == "trecho" and idx < len(pos) - 1) else 0)
                s += f'<rect x="{px - (2 if modo == "palavra" else 0)}" y="{yy - 24}" width="{fim + (4 if modo == "palavra" else 0)}" height="32" fill="{SEL}"/>'
        for px, w, p in pos:
            s += t(px, yy, p, tam, 400, "#1F2937")
    return s


def selecionar_texto():
    s = ""
    cw, ch, gap = 450, 380, 40
    x0 = (W - (3 * cw + 2 * gap)) / 2
    y0 = 60
    casos = [
        ("palavra", "Dois cliques", ["seleciona uma palavra"], "2x"),
        ("paragrafo", "Três cliques", ["seleciona o parágrafo inteiro"], "3x"),
        ("trecho", "Clicar e arrastar", ["seleciona do ponto onde você", "clicou até onde soltou"], None),
    ]
    for i, (modo, nome, sub, vezes) in enumerate(casos):
        cx = x0 + i * (cw + gap)
        s += cartao(cx, y0, cw, ch)
        s += paragrafo(cx + 50, y0 + 90, modo)
        if vezes:
            s += mouse(cx + cw / 2 - 60, y0 + 255, 1)
            s += f'<rect x="{cx + cw / 2 + 12}" y="{y0 + 275}" width="62" height="40" rx="20" fill="#DBEAFE"/>'
            s += t(cx + cw / 2 + 43, y0 + 302, vezes, 21, 800, "#1D4ED8", "middle")
        else:
            ax1 = cx + 50 + largura("de ", 21)
            ax2 = cx + 50 + largura("abre das 7h às 12h.", 21)
            s += f'<rect x="{ax1 - 1.5}" y="{y0 + 104}" width="3" height="34" fill="{AZUL}"/>'
            s += f'<circle cx="{ax1}" cy="{y0 + 141}" r="5" fill="{AZUL}"/>'
            s += ponteiro(ax2 + 3, y0 + 204)
            s += t(cx + cw / 2, y0 + 320, "segure o botão enquanto arrasta", 17, 500, CINZA, "middle")
        s += rotulo(cx + cw / 2, y0 + ch + 54, nome, sub)
    return svg(y0 + ch + 54 + 90, s)


# ------------------------------------------------------------------ 3. teclas para digitar e corrigir
def tecla(x, y, texto, w=None, tam=24):
    w = w or max(64, largura(texto, tam, 800) + 36)
    return (f'<rect x="{x}" y="{y}" width="{w}" height="64" rx="12" fill="#CBD5E1"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="58" rx="12" fill="#fff" stroke="#CBD5E1" stroke-width="2.5"/>'
            + t(x + w / 2, y + 38, texto, tam, 800, "#111827", "middle")), w


def digitar_e_corrigir():
    s = ""
    cw, ch, gap = 335, 330, 28
    x0 = (W - (4 * cw + 3 * gap)) / 2
    y0 = 60
    casos = [("Enter", ["Enter"], "Parágrafo novo", ["começa a linha de baixo"],
              ("Aviso aos clientes", "|")),
             ("Backspace", ["Backspace"], "Apaga para trás", ["a letra antes do cursor"], ("Padaria Pão Quent", "|e")),
             ("Delete", ["Delete"], "Apaga para a frente", ["a letra depois do cursor"], ("Padaria P", "|ão")),
             ("Ctrl+Z", ["Ctrl", "Z"], "Desfazer", ["volta a última coisa", "que você fez"], None)]
    for i, (_, teclas, nome, sub, ex) in enumerate(casos):
        cx = x0 + i * (cw + gap)
        s += cartao(cx, y0, cw, ch)
        # teclas
        partes, total = [], 0
        for k in teclas:
            svgk, wk = tecla(0, 0, k)
            partes.append(wk)
        total = sum(partes) + (len(partes) - 1) * 40
        kx = cx + (cw - total) / 2
        for j, k in enumerate(teclas):
            svgk, wk = tecla(kx, y0 + 60, k)
            s += svgk
            kx += wk
            if j < len(teclas) - 1:
                s += t(kx + 20, y0 + 100, "+", 24, 700, CINZA, "middle")
                kx += 40
        # mini exemplo
        ey = y0 + 175
        s += f'<rect x="{cx + 30}" y="{ey}" width="{cw - 60}" height="110" rx="10" fill="#F8FAFC" stroke="#E5E7EB"/>'
        if i == 0:
            s += t(cx + 50, ey + 42, "Padaria Pão Quente", 18, 700)
            s += f'<rect x="{cx + 50}" y="{ey + 64}" width="2.5" height="22" fill="{TXT}"/>'
            s += f'<path d="M{cx + 250} {ey + 34} v30 h-40 m10 -9 l-10 9 l10 9" fill="none" stroke="{AZUL}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
        elif i in (1, 2):
            antes, depois = ex
            base = cx + 50
            wa = largura(antes, 19)
            s += t(base, ey + 64, antes, 19, 400)
            s += f'<rect x="{base + wa + 2}" y="{ey + 45}" width="2.5" height="24" fill="{TXT}"/>'
            resto = depois[1:]
            if i == 1:
                ultima = antes[-1]
                wl = largura(ultima, 19)
                s += f'<rect x="{base + wa - wl - 1}" y="{ey + 44}" width="{wl + 2}" height="26" fill="#FEE2E2"/>'
                s += t(base + wa - wl, ey + 64, ultima, 19, 400, "#B91C1C")
                s += t(base + wa + 8, ey + 64, resto, 19, 400)
            else:
                wr = largura(resto[0], 19)
                s += f'<rect x="{base + wa + 6}" y="{ey + 44}" width="{wr + 2}" height="26" fill="#FEE2E2"/>'
                s += t(base + wa + 7, ey + 64, resto[0], 19, 400, "#B91C1C") + t(base + wa + 7 + wr, ey + 64, resto[1:], 19, 400)
        else:
            ux = cx + cw / 2 - 40
            s += f'<path d="M{ux} {ey + 34} h52 a22 22 0 0 1 0 44 h-30" fill="none" stroke="{AZUL}" stroke-width="4" stroke-linecap="round"/>'
            s += f'<path d="M{ux + 13} {ey + 21} l-13 13 l13 13" fill="none" stroke="{AZUL}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>'
        s += rotulo(cx + cw / 2, y0 + ch + 54, nome, sub)
    return svg(y0 + ch + 54 + 90, s)


# ------------------------------------------------------------------ 4. salvar como, passo a passo
def seta(x, y, w=40):
    return (f'<path d="M{x} {y} h{w - 10} M{x + w - 20} {y - 10} l11 10 -11 10" fill="none" stroke="#9CA3AF" '
            'stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>')


def destaque(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="#DBEAFE" stroke="{AZUL}" stroke-width="2.5"/>'


def salvar_como():
    s = ""
    cw, ch, gap = 330, 380, 46
    x0 = (W - (4 * cw + 3 * gap)) / 2
    y0 = 60
    xs = [x0 + i * (cw + gap) for i in range(4)]
    for i, x in enumerate(xs):
        s += cartao(x, y0, cw, ch)
        if i < 3:
            s += seta(x + cw + 3, y0 + ch / 2)
    # 1. guia Arquivo
    x = xs[0]
    s += f'<rect x="{x + 24}" y="{y0 + 40}" width="{cw - 48}" height="34" rx="6" fill="{WORD}"/>' + t(x + cw / 2, y0 + 63, "Documento1 - Word", 14, 600, "#fff", "middle")
    s += f'<rect x="{x + 24}" y="{y0 + 74}" width="{cw - 48}" height="54" fill="#F3F3F3"/>'
    s += destaque(x + 32, y0 + 84, 84, 34) + t(x + 74, y0 + 107, "Arquivo", 16, 700, "#1D4ED8", "middle")
    s += t(x + 130, y0 + 107, "Página Inicial", 16, 500, "#374151")
    s += f'<rect x="{x + 24}" y="{y0 + 128}" width="{cw - 48}" height="190" fill="#FAFAFA" stroke="#E5E7EB"/>'
    for k in range(4):
        s += f'<rect x="{x + 50}" y="{y0 + 160 + k * 30}" width="{(cw - 100) * (0.9 if k % 2 == 0 else 0.7)}" height="10" rx="5" fill="#E5E7EB"/>'
    s += ponteiro(x + 110, y0 + 114)
    # 2. menu com Salvar como
    x = xs[1]
    s += f'<rect x="{x + 24}" y="{y0 + 40}" width="{cw - 48}" height="{ch - 80}" rx="8" fill="{WORD}"/>'
    for k, nome in enumerate(("Página Inicial", "Novo", "Abrir", "Informações", "Salvar", "Salvar como", "Imprimir", "Exportar")):
        yy = y0 + 76 + k * 34
        if nome == "Salvar como":
            s += f'<rect x="{x + 32}" y="{yy - 23}" width="{cw - 64}" height="34" rx="6" fill="#fff"/>'
            s += t(x + 48, yy, nome, 17, 700, WORD)
            s += ponteiro(x + 170, yy - 12)
        else:
            s += t(x + 48, yy, nome, 17, 500, "#fff")
    # 3. Procurar
    x = xs[2]
    s += t(x + 30, y0 + 64, "Salvar como", 22, 700, TXT)
    for k, (nome, icone) in enumerate((("Recente", "rel"), ("OneDrive", "nuv"), ("Este PC", "pc"), ("Procurar", "pasta"))):
        yy = y0 + 104 + k * 62
        if nome == "Procurar":
            s += destaque(x + 22, yy - 6, cw - 44, 52)
        ix, iy = x + 40, yy + 4
        if icone == "rel":
            s += f'<circle cx="{ix + 16}" cy="{iy + 16}" r="14" fill="none" stroke="#6B7280" stroke-width="2.5"/><path d="M{ix + 16} {iy + 7} v10 l7 4" fill="none" stroke="#6B7280" stroke-width="2.5" stroke-linecap="round"/>'
        elif icone == "nuv":
            s += f'<path d="M{ix + 6} {iy + 26} a8 8 0 0 1 2 -15 a11 11 0 0 1 21 2 a7 7 0 0 1 1 13 z" fill="#3B82F6"/>'
        elif icone == "pc":
            s += f'<rect x="{ix + 2}" y="{iy + 4}" width="30" height="20" rx="2" fill="none" stroke="#6B7280" stroke-width="2.5"/><path d="M{ix + 10} {iy + 30} h14" stroke="#6B7280" stroke-width="2.5"/>'
        else:
            s += (f'<path d="M{ix} {iy + 6} a3 3 0 0 1 3 -3 h9 l4 4 h15 a3 3 0 0 1 3 3 v16 a3 3 0 0 1 -3 3 h-28 a3 3 0 0 1 -3 -3 z" fill="#F59E0B"/>'
                  f'<path d="M{ix} {iy + 12} h34 v14 a3 3 0 0 1 -3 3 h-28 a3 3 0 0 1 -3 -3 z" fill="#FCD34D"/>')
        cor, peso = ("#1D4ED8", 700) if nome == "Procurar" else ("#374151", 500)
        s += t(x + 92, yy + 27, nome, 18, peso, cor)
    s += ponteiro(x + 200, y0 + 312)
    # 4. a janela Salvar como
    x = xs[3]
    s += f'<rect x="{x + 18}" y="{y0 + 30}" width="{cw - 36}" height="{ch - 60}" rx="8" fill="#F8FAFC" stroke="#CBD5E1"/>'
    s += t(x + 36, y0 + 60, "Salvar como", 16, 700, TXT)
    s += f'<rect x="{x + 36}" y="{y0 + 76}" width="{cw - 72}" height="32" rx="5" fill="#fff" stroke="#CBD5E1"/>'
    s += (f'<path d="M{x + 46} {y0 + 86} a2 2 0 0 1 2 -2 h6 l3 3 h9 a2 2 0 0 1 2 2 v9 a2 2 0 0 1 -2 2 h-18 a2 2 0 0 1 -2 -2 z" fill="#F59E0B"/>')
    s += t(x + 76, y0 + 98, "Documentos", 15, 500, "#374151")
    s += f'<rect x="{x + 36}" y="{y0 + 120}" width="{cw - 72}" height="78" rx="5" fill="#fff" stroke="#E5E7EB"/>'
    for k in range(3):
        s += f'<rect x="{x + 50}" y="{y0 + 134 + k * 20}" width="{(cw - 110) * (0.8, 0.6, 0.7)[k]}" height="8" rx="4" fill="#E5E7EB"/>'
    s += t(x + 36, y0 + 222, "Nome do arquivo:", 14, 600, "#4B5563")
    s += destaque(x + 34, y0 + 230, cw - 68, 36) + t(x + 46, y0 + 254, "aviso-padaria-ana", 16, 600, "#1D4ED8")
    s += t(x + 36, y0 + 288, "Tipo: Documento do Word (*.docx)", 13, 500, CINZA)
    s += f'<rect x="{x + cw - 140}" y="{y0 + 298}" width="104" height="36" rx="6" fill="{AZUL}"/>' + t(x + cw - 88, y0 + 322, "Salvar", 16, 700, "#fff", "middle")
    s += ponteiro(x + cw - 42, y0 + 326)
    nomes = [("1. Arquivo", ["a guia no canto de cima,", "à esquerda"]), ("2. Salvar como", ["no menu da esquerda"]),
             ("3. Procurar", ["para escolher a pasta"]), ("4. Nome e Salvar", ["um nome que diz", "o que tem dentro"])]
    for x, (nome, sub) in zip(xs, nomes):
        s += rotulo(x + cw / 2, y0 + ch + 54, nome, sub)
    return svg(y0 + ch + 54 + 90, s)


PAGINAS = {
    "tela-do-word": tela_do_word,
    "selecionar-texto": selecionar_texto,
    "digitar-e-corrigir": digitar_e_corrigir,
    "salvar-como": salvar_como,
}

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for nome in (sys.argv[1:] or list(PAGINAS)):
        conteudo = PAGINAS[nome]()
        (OUT / f"{nome}.svg").write_text(conteudo, encoding="utf-8")
        png = OUT / f"{nome}.png"
        cairosvg.svg2png(bytestring=conteudo.encode("utf-8"), write_to=str(png))
        Image.open(png).convert("RGB").save(OUT / f"{nome}.webp", "WEBP", quality=90, method=6)
        print(nome, "ok")
