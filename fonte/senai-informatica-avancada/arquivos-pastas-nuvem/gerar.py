"""Imagens do artigo "Arquivos, pastas e a nuvem" (curso do SENAI).

Cenário: a Padaria Pão Quente, a mesma empresa fictícia das outras imagens do curso.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parents[2]))
from estilo import item, page, render  # noqa: E402

OUT = pathlib.Path(__file__).parent / "saida"

# ---------------------------------------------------------------- peças comuns
CORES = {"docx": "#2563EB", "xlsx": "#16A34A", "pptx": "#EA580C", "pdf": "#DC2626", "jpg": "#7C3AED"}
MONO = "font-family:'Liberation Mono',monospace"


def arq_miolo(ext):
    return ('<path d="M8 3 h29 l17 17 v49 a4 4 0 0 1 -4 4 h-42 a4 4 0 0 1 -4 -4 v-62 a4 4 0 0 1 4 -4 z" '
            'fill="#fff" stroke="#CBD5E1" stroke-width="2.5" stroke-linejoin="round"/>'
            '<path d="M37 3 v13 a4 4 0 0 0 4 4 h13" fill="#EEF2F6" stroke="#CBD5E1" stroke-width="2.5" '
            'stroke-linejoin="round"/>'
            f'<rect x="1" y="40" width="46" height="21" rx="5" fill="{CORES[ext]}"/>'
            f'<text x="24" y="55.5" font-family="Inter" font-size="13" font-weight="800" fill="#fff" '
            f'text-anchor="middle" letter-spacing=".3">{ext.upper()}</text>')


def arq(ext, w=60, estilo=""):
    h = round(w * 76 / 60)
    return f'<svg width="{w}" height="{h}" viewBox="0 0 60 76" style="flex:none;{estilo}">{arq_miolo(ext)}</svg>'


def arq_em(ext, x, y, w):
    """O ícone de arquivo dentro de outro SVG."""
    h = w * 76 / 60
    return f'<svg x="{x}" y="{y}" width="{w}" height="{h}" viewBox="0 0 60 76">{arq_miolo(ext)}</svg>'


def arq_fantasma(w=60):
    h = round(w * 76 / 60)
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 60 76" style="flex:none">'
            '<path d="M8 3 h29 l17 17 v49 a4 4 0 0 1 -4 4 h-42 a4 4 0 0 1 -4 -4 v-62 a4 4 0 0 1 4 -4 z" '
            'fill="none" stroke="#9CA3AF" stroke-width="2.5" stroke-dasharray="6 5" stroke-linejoin="round"/></svg>')


def pasta(w=64):
    h = round(w * 52 / 64)
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 64 52" style="flex:none">'
            '<path d="M3 9 a5 5 0 0 1 5 -5 h15 l6 7 h27 a5 5 0 0 1 5 5 v27 a5 5 0 0 1 -5 5 h-48 a5 5 0 0 1 -5 -5 z" '
            'fill="#F59E0B"/><path d="M3 19 h58 v24 a5 5 0 0 1 -5 5 h-48 a5 5 0 0 1 -5 -5 z" fill="#FCD34D"/></svg>')


def seta(w=64, cor="#9CA3AF"):
    return (f'<svg width="{w}" height="28" viewBox="0 0 {w} 28" style="flex:none">'
            f'<path d="M4 14 h{w - 12} M{w - 20} 5 l11 9 -11 9" fill="none" stroke="{cor}" stroke-width="3.5" '
            'stroke-linecap="round" stroke-linejoin="round"/></svg>')


COMUM_CSS = """
.duas{display:flex;gap:44px;justify-content:center;align-items:stretch}
.cartao{width:708px;padding:28px 28px 26px;display:flex;flex-direction:column}
.cab{display:flex;align-items:center;justify-content:space-between;min-height:44px}
.ct{font-size:28px;font-weight:800;color:#111827;letter-spacing:-.2px}
.teclas{display:flex;align-items:center;gap:7px}
.tecla{display:inline-flex;align-items:center;justify-content:center;min-width:46px;height:42px;padding:0 13px;
  border-radius:10px;background:#fff;border:2px solid #CBD5E1;border-bottom-width:5px;font-weight:800;font-size:19px;color:#111827}
.mais{color:#6B7280;font-weight:700;font-size:18px}
.entao{color:#6B7280;font-size:17px;margin:0 5px}
.leg{font-size:21px;color:#4B5563;text-align:center;line-height:1.4}
.leg b{color:#111827}
.fn{font-family:'Liberation Mono',monospace;font-size:16px;color:#1F2937;white-space:nowrap}
.tg{display:inline-block;font-size:15.5px;font-weight:700;padding:4px 12px;border-radius:999px;background:#EEF2F6;color:#4B5563;white-space:nowrap}
.tg.verde{background:#DCFCE7;color:#15803D}
.tg.verm{background:#FEE2E2;color:#B91C1C}
.tg.azul{background:#DBEAFE;color:#1D4ED8}
.tg.roxo{background:#EDE9FE;color:#6D28D9}
"""


def teclas(*grupos):
    """teclas(("Ctrl", "X"), ("Ctrl", "V")) -> Ctrl + X, depois Ctrl + V."""
    partes = []
    for g in grupos:
        partes.append('<span class="mais">+</span>'.join(f'<span class="tecla">{t}</span>' for t in g))
    return '<div class="teclas">' + '<span class="entao">depois</span>'.join(partes) + '</div>'


# ---------------------------------------------------------------- 1. tudo solto x organizado em pastas
PASTAS_CSS = """
.jan{width:708px;overflow:hidden}
.barra{display:flex;align-items:center;gap:9px;padding:17px 24px;border-bottom:1px solid #E5E7EB;font-size:19px;font-weight:700;color:#374151}
.barra i{width:13px;height:13px;border-radius:50%;background:#D1D5DB;display:block}
.barra span{margin-left:8px}
.solto{height:490px;background:#E8EEF5;display:grid;grid-template-columns:repeat(4,1fr);padding:18px 14px;align-content:space-around;justify-items:center}
.solto .f{display:flex;flex-direction:column;align-items:center;gap:7px;width:160px}
.solto .f span{font-size:16px;color:#1F2937;text-align:center;line-height:1.2}
.arv{height:490px;padding:18px 26px}
.no{display:flex;align-items:center;gap:12px;height:41px;font-size:20.5px;color:#111827;white-space:nowrap}
.no.raiz{font-weight:800}
.no.a{font-family:'Liberation Mono',monospace;font-size:17.5px;color:#374151}
"""

SOLTOS = [
    ("docx", "Documento1.docx", -4), ("pdf", "orçamento.pdf", 3), ("xlsx", "planilha nova.xlsx", -2),
    ("jpg", "IMG_0231.jpg", 5), ("pdf", "orçamento (2).pdf", 2), ("docx", "currículo Joana.docx", -5),
    ("pptx", "Slides1.pptx", 4), ("xlsx", "escala.xlsx", -3), ("pdf", "nota fiscal.pdf", -2),
    ("docx", "folheto.docx", 4), ("xlsx", "escala final.xlsx", -4), ("docx", "Documento2.docx", 3),
]

ARVORE = [
    (0, "p", "Padaria Pão Quente"),
    (1, "p", "Clientes"),
    (1, "p", "Divulgação"),
    (2, "docx", "folheto-de-natal.docx"),
    (1, "p", "Financeiro"),
    (2, "p", "Notas fiscais"),
    (3, "pdf", "nota-fiscal-farinha.pdf"),
    (2, "p", "Orçamentos"),
    (1, "p", "Funcionários"),
    (2, "p", "Currículos"),
    (2, "xlsx", "escala-de-dezembro.xlsx"),
]


def pastas_html():
    soltos = "".join(
        f'<div class="f" style="transform:rotate({g}deg) translateY({(i % 3 - 1) * 7}px)">{arq(e, 58)}<span>{n}</span></div>'
        for i, (e, n, g) in enumerate(SOLTOS))
    esquerda = (f'<div class="card shadow jan"><div class="barra"><i></i><i></i><i></i><span>Área de Trabalho</span></div>'
                f'<div class="solto">{soltos}</div></div>')
    nos = ""
    for nivel, tipo, nome in ARVORE:
        recuo = nivel * 42
        if tipo == "p":
            classe = "no raiz" if nivel == 0 else "no"
            nos += f'<div class="{classe}" style="margin-left:{recuo}px">{pasta(34)}{nome}</div>'
        else:
            nos += f'<div class="no a" style="margin-left:{recuo + 5}px">{arq(tipo, 25)}{nome}</div>'
    direita = (f'<div class="card shadow jan"><div class="barra"><i></i><i></i><i></i><span>Documentos</span></div>'
               f'<div class="arv">{nos}</div></div>')
    row = (item(esquerda, "Tudo solto", "Para achar um arquivo, é preciso olhar um por um", subw=600)
           + item(direita, "Organizado em pastas",
                  "Cada assunto tem a sua pasta, e uma pasta pode ter outras pastas dentro", subw=640))
    return page(PASTAS_CSS, f'<div class="row">{row}</div>')


# ---------------------------------------------------------------- 2. o tipo do arquivo
TIPOS_CSS = """
.anat{width:920px;margin:0 auto;padding:30px 40px 26px;display:flex;justify-content:center;gap:6px}
.parte{display:flex;flex-direction:column;align-items:stretch}
.parte .tx{font-family:'Liberation Mono',monospace;font-size:50px;font-weight:700;color:#111827;padding:4px 8px;border-radius:10px;text-align:center}
.parte.ext .tx{background:#DBEAFE;color:#1D4ED8}
.parte .chave{height:14px;border:3px solid #9CA3AF;border-top:none;border-radius:0 0 10px 10px;margin:12px 6px 10px}
.parte.ext .chave{border-color:#2563EB}
.parte .lg{font-size:21px;color:#4B5563;text-align:center;white-space:nowrap}
.parte.ext .lg{color:#1D4ED8;font-weight:700}
.tipos{display:flex;gap:40px;justify-content:center;margin-top:40px}
.tipo{width:335px;padding:30px 18px 26px;display:flex;flex-direction:column;align-items:center}
.tipo .fn{margin-top:16px;font-size:16.5px}
.tipo .t{margin-top:18px;font-size:24px;font-weight:800;color:#111827;text-align:center;line-height:1.2;min-height:58px;display:flex;align-items:center}
.tipo .s{margin-top:8px;font-size:19px;color:#4B5563;text-align:center;line-height:1.35}
"""

TIPOS = [
    ("docx", "contrato-de-aluguel.docx", "Documento de texto", "Abre no Word"),
    ("xlsx", "vendas-de-dezembro.xlsx", "Planilha", "Abre no Excel"),
    ("pptx", "resultados-de-2026.pptx", "Apresentação de slides", "Abre no PowerPoint"),
    ("pdf", "orcamento-assinado.pdf", "Documento pronto para ler ou imprimir", "Abre no navegador ou no leitor de PDF"),
]


def tipos_html():
    anat = ('<div class="card shadow anat">'
            '<div class="parte"><div class="tx">relatorio-de-vendas</div><div class="chave"></div>'
            '<div class="lg">nome do arquivo</div></div>'
            '<div class="parte ext"><div class="tx">.docx</div><div class="chave"></div>'
            '<div class="lg">extensão</div></div></div>')
    cards = "".join(
        f'<div class="card shadow tipo">{arq(e, 96)}<div class="fn">{n}</div><div class="t">{t}</div>'
        f'<div class="s">{s}</div></div>' for e, n, t, s in TIPOS)
    return page(COMUM_CSS + TIPOS_CSS, anat + f'<div class="tipos">{cards}</div>')


# ---------------------------------------------------------------- 3. criar, renomear, mover e copiar
EXPL_CSS = """
.grade{display:grid;grid-template-columns:708px 708px;gap:40px 44px;justify-content:center}
.op{height:372px}
.cena{flex:1;display:flex;align-items:center;justify-content:center;gap:20px}
.cx{width:266px;height:184px;border-radius:16px;background:#F3F5F8;border:2px solid #E2E8F0;padding:13px 14px;display:flex;flex-direction:column}
.cx .nome{display:flex;align-items:center;gap:9px;font-size:18.5px;font-weight:700;color:#111827;white-space:nowrap}
.cx .dentro{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:5px}
.cx .vz{font-size:16px;color:#9CA3AF;font-style:italic}
.menu{background:#fff;border-radius:12px;border:1.5px solid #E2E8F0;padding:7px;width:196px}
.menu.sub{width:150px;margin-left:-12px;margin-top:92px}
.mi{font-size:17.5px;color:#374151;padding:7px 12px;border-radius:8px;display:flex;align-items:center;justify-content:space-between;gap:8px}
.mi.on{background:#DBEAFE;color:#1D4ED8;font-weight:800}
.mi.on.p{justify-content:flex-start}
.nova{display:flex;flex-direction:column;align-items:center;gap:8px}
.sel{background:#2563EB;color:#fff;padding:3px 9px;border-radius:5px}
.nsel{padding:3px 9px}
.chips{display:flex;align-items:center;gap:8px}
.chip{background:#EEF2F6;border-radius:999px;padding:7px 15px;font-size:17.5px;font-weight:700;color:#374151}
.chips b{color:#9CA3AF;font-size:20px}
.ren{display:flex;flex-direction:column;align-items:center;gap:10px;width:250px}
"""


def explorador_html():
    criar = (
        '<div class="card shadow cartao op"><div class="cab"><div class="ct">Criar uma pasta</div>'
        '<div class="chips"><span class="chip">Botão direito</span><b>›</b><span class="chip">Novo</span><b>›</b>'
        '<span class="chip">Pasta</span></div></div>'
        '<div class="cena" style="gap:0"><div class="menu shadow"><div class="mi">Exibir</div><div class="mi">Classificar por</div>'
        '<div class="mi">Atualizar</div><div class="mi on">Novo<span>›</span></div></div>'
        f'<div class="menu shadow sub"><div class="mi on p">{pasta(24)}Pasta</div><div class="mi">Atalho</div></div>'
        f'<div style="margin:0 22px">{seta(60)}</div>'
        f'<div class="nova">{pasta(104)}<span class="fn sel" style="font-size:17px">Nova pasta</span></div></div>'
        '<div class="leg">Digite o nome da pasta e aperte <b>Enter</b>.</div></div>')
    renomear = (
        f'<div class="card shadow cartao op"><div class="cab"><div class="ct">Renomear</div>{teclas(("F2",))}</div>'
        f'<div class="cena"><div class="ren">{arq("docx", 84)}<span class="fn sel" style="font-size:17px">Documento1.docx</span></div>'
        f'{seta(64)}'
        f'<div class="ren">{arq("docx", 84)}<span class="fn nsel" style="font-size:17px">contrato-de-aluguel.docx</span></div></div>'
        '<div class="leg">Digite o nome novo e aperte <b>Enter</b>.</div></div>')
    mover = (
        f'<div class="card shadow cartao op"><div class="cab"><div class="ct">Mover</div>{teclas(("Ctrl", "X"), ("Ctrl", "V"))}</div>'
        f'<div class="cena"><div class="cx"><div class="nome">{pasta(30)}Downloads</div>'
        f'<div class="dentro">{arq_fantasma(54)}<span class="vz">saiu daqui</span></div></div>'
        f'{seta(64, "#2563EB")}'
        f'<div class="cx"><div class="nome">{pasta(30)}Notas fiscais</div>'
        f'<div class="dentro">{arq("pdf", 54)}<span class="fn">nota-fiscal.pdf</span></div></div></div>'
        '<div class="leg">O arquivo <b>sai</b> do lugar antigo.</div></div>')
    copiar = (
        f'<div class="card shadow cartao op"><div class="cab"><div class="ct">Copiar</div>{teclas(("Ctrl", "C"), ("Ctrl", "V"))}</div>'
        f'<div class="cena"><div class="cx"><div class="nome">{pasta(30)}Modelos</div>'
        f'<div class="dentro">{arq("docx", 54)}<span class="fn">recibo.docx</span></div></div>'
        f'{seta(64, "#2563EB")}'
        f'<div class="cx"><div class="nome">{pasta(30)}Recibos de dezembro</div>'
        f'<div class="dentro">{arq("docx", 54)}<span class="fn">recibo.docx</span></div></div></div>'
        '<div class="leg">O original <b>continua</b> onde estava.</div></div>')
    return page(COMUM_CSS + EXPL_CSS, f'<div class="grade">{criar}{renomear}{mover}{copiar}</div>')


# ---------------------------------------------------------------- 4. salvar e salvar como
SALVAR_CSS = """
.sv{height:440px}
.cena{flex:1;display:flex;align-items:center;justify-content:center;gap:16px}
.bl{display:flex;flex-direction:column;align-items:center;gap:10px;width:186px}
.bl .fn{font-size:15.5px}
.apagado{opacity:.38}
"""


def bloco(ext, nome, tag, classe_tag="", apagado=False):
    icone = arq(ext, 88, "opacity:.38" if apagado else "")
    return (f'<div class="bl">{icone}<span class="fn">{nome}</span>'
            f'<span class="tg {classe_tag}">{tag}</span></div>')


def salvar_html():
    salvar = (
        f'<div class="card shadow cartao sv"><div class="cab"><div class="ct">Salvar</div>{teclas(("Ctrl", "S"))}</div>'
        f'<div class="cena">{bloco("docx", "curriculo.docx", "versão anterior", "verm", apagado=True)}'
        f'{seta(64, "#2563EB")}'
        f'{bloco("docx", "curriculo.docx", "com as mudanças", "verde")}</div>'
        '<div class="leg">Continua <b>um arquivo só</b>.<br>A versão nova fica no lugar da anterior.</div></div>')
    como = (
        '<div class="card shadow cartao sv"><div class="cab"><div class="ct">Salvar como</div>'
        '<div class="chips"><span class="chip">Arquivo</span><b>›</b><span class="chip">Salvar como</span></div></div>'
        f'<div class="cena">{bloco("docx", "curriculo-2026.docx", "arquivo aberto")}'
        f'{seta(52, "#2563EB")}'
        f'{bloco("docx", "curriculo-2026.docx", "fica como estava")}'
        f'{bloco("docx", "curriculo-2027.docx", "arquivo novo", "verde")}</div>'
        '<div class="leg">Cria <b>um arquivo novo</b>: com outro nome,<br>em outra pasta ou em outro formato, como o PDF.</div></div>')
    css = COMUM_CSS + SALVAR_CSS + ".chips{display:flex;align-items:center;gap:8px}.chip{background:#EEF2F6;border-radius:999px;padding:7px 15px;font-size:17.5px;font-weight:700;color:#374151}.chips b{color:#9CA3AF;font-size:20px}"
    return page(css, f'<div class="duas">{salvar}{como}</div>')


# ---------------------------------------------------------------- 5. só no computador x na nuvem
TRACO = 'stroke="#334155" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"'


def monitor(x, y, w, h):
    cx = x + w / 2
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" {TRACO}/>'
            f'<path d="M{cx} {y + h} v20 M{cx - 46} {y + h + 22} h92" fill="none" {TRACO}/>')


def notebook(x, y, w, h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#fff" {TRACO}/>'
            f'<path d="M{x - 20} {y + h + 12} h{w + 40}" fill="none" stroke="#334155" stroke-width="8" stroke-linecap="round"/>')


def telefone(x, y, w, h):
    cx = x + w / 2
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="#fff" {TRACO}/>'
            f'<path d="M{cx - 9} {y + h - 11} h18" fill="none" stroke="#334155" stroke-width="4" stroke-linecap="round"/>')


def xis(cx, cy, r=19):
    d = r * 0.42
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#FEE2E2"/>'
            f'<path d="M{cx - d} {cy - d} L{cx + d} {cy + d} M{cx + d} {cy - d} L{cx - d} {cy + d}" '
            'stroke="#DC2626" stroke-width="4" stroke-linecap="round"/>')


def nuvem_forma(dx=0, dy=0):
    return (f'<g fill="#DBEAFE" transform="translate({dx} {dy})"><circle cx="272" cy="74" r="32"/><circle cx="314" cy="50" r="40"/>'
            '<circle cx="364" cy="62" r="34"/><circle cx="394" cy="82" r="24"/>'
            '<rect x="250" y="72" width="164" height="34" rx="17"/></g>')


def rot(x, y, texto, tam=18, peso=700, cor="#111827"):
    return (f'<text x="{x}" y="{y}" font-family="Inter" font-size="{tam}" font-weight="{peso}" fill="{cor}" '
            f'text-anchor="middle">{texto}</text>')


NUVEM_CSS = """
.nv{height:492px}
.nv svg.cena-svg{display:block;margin:14px auto 0}
.nv .leg{margin-top:auto}
"""


def nuvem_html():
    so_pc = (
        '<svg class="cena-svg" width="652" height="300" viewBox="0 0 652 300">'
        + monitor(42, 44, 196, 128) + arq_em("docx", 112, 72, 56)
        + rot(140, 236, "Computador do trabalho") + rot(140, 262, "o arquivo está aqui", 17, 500, "#15803D")
        + notebook(338, 78, 124, 82) + xis(400, 119)
        + rot(400, 236, "Notebook de casa") + rot(400, 262, "não tem o arquivo", 17, 500, "#B91C1C")
        + telefone(540, 58, 60, 108) + xis(570, 108)
        + rot(570, 236, "Celular") + rot(570, 262, "não tem o arquivo", 17, 500, "#B91C1C")
        + '</svg>')
    linha = 'stroke="#2563EB" stroke-width="3.5" stroke-dasharray="3 9" stroke-linecap="round" fill="none"'
    na_nuvem = (
        '<svg class="cena-svg" width="652" height="300" viewBox="0 0 652 300">'
        + nuvem_forma(0, -4) + arq_em("docx", 305, 30, 44)
        + f'<path d="M288 104 L126 138" {linha}/><path d="M330 106 L330 146" {linha}/><path d="M380 104 L536 136" {linha}/>'
        + monitor(40, 140, 150, 92) + arq_em("docx", 99, 162, 34)
        + notebook(270, 150, 120, 78) + arq_em("docx", 313, 166, 34)
        + telefone(520, 138, 58, 100) + arq_em("docx", 532, 160, 34)
        + rot(115, 286, "Computador do trabalho") + rot(330, 286, "Notebook de casa") + rot(549, 286, "Celular")
        + '</svg>')
    a = (f'<div class="card shadow cartao nv"><div class="cab"><div class="ct">Só no computador</div></div>{so_pc}'
         '<div class="leg">O arquivo fica <b>preso a um computador</b>.<br>Se ele quebrar ou for trocado, o arquivo se perde.</div></div>')
    b = (f'<div class="card shadow cartao nv"><div class="cab"><div class="ct">Na nuvem</div></div>{na_nuvem}'
         '<div class="leg">O arquivo fica <b>na internet, na sua conta</b>.<br>Você abre de qualquer aparelho, com e-mail e senha.</div></div>')
    nota = ('<div class="nota" style="font-size:21px">Nuvens conhecidas: <b>OneDrive</b>, da Microsoft; '
            '<b>Google Drive</b>, do Google; e <b>iCloud</b>, da Apple.</div>')
    return page(COMUM_CSS + NUVEM_CSS, f'<div class="duas">{a}{b}</div>{nota}')


# ---------------------------------------------------------------- 6. a nuvem no trabalho
TRAB_CSS = """
.tb{height:532px}
.sub2{font-size:19px;color:#6B7280;margin-top:4px}
.gente{display:grid;grid-template-columns:repeat(3,1fr);justify-items:center}
.pes{display:flex;flex-direction:column;align-items:center;gap:5px}
.av{width:58px;height:58px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:24px;font-weight:800}
.pn{font-size:20px;font-weight:800;color:#111827;margin-top:3px}
.pc{font-size:16.5px;color:#6B7280}
.copia{display:flex;flex-direction:column;align-items:center;gap:8px;margin-top:14px}
.tb .leg{margin-top:auto}
.tb svg.cena-svg{display:block;margin:6px auto 0}
"""

PESSOAS = [
    ("M", "Marina", "gerente", "#EDE9FE", "#6D28D9"),
    ("C", "Carlos", "encarregado", "#DCFCE7", "#15803D"),
    ("A", "Ana Paula", "atendente", "#DBEAFE", "#1D4ED8"),
]


def pessoa(inicial, nome, cargo, fundo, cor, extra=""):
    return (f'<div class="pes"><div class="av" style="background:{fundo};color:{cor}">{inicial}</div>'
            f'<div class="pn">{nome}</div><div class="pc">{cargo}</div>{extra}</div>')


def trabalho_html():
    copias = ["escala.xlsx", "escala (1).xlsx", "escala-final.xlsx"]
    gente_a = "".join(
        pessoa(*p, extra=f'<div class="copia">{arq("xlsx", 70)}<span class="fn">{c}</span></div>')
        for p, c in zip(PESSOAS, copias))
    a = ('<div class="card shadow cartao tb"><div class="cab"><div><div class="ct">Cópias por e-mail</div>'
         '<div class="sub2">A escala de trabalho vai e volta como anexo</div></div></div>'
         f'<div class="gente" style="margin-top:34px">{gente_a}</div>'
         '<div class="leg">Cada pessoa fica com <b>uma cópia diferente</b>.<br>Depois de algumas mudanças, ninguém sabe qual é a certa.</div></div>')
    linha = 'stroke="#2563EB" stroke-width="3.5" stroke-dasharray="3 9" stroke-linecap="round" fill="none"'
    topo = ('<svg class="cena-svg" width="652" height="150" viewBox="0 0 652 150">'
            + nuvem_forma(0, -4) + arq_em("xlsx", 305, 30, 44)
            + f'<path d="M286 104 L122 146" {linha}/><path d="M330 106 L330 146" {linha}/><path d="M382 104 L536 146" {linha}/>'
            + f'<text x="432" y="62" font-family="Liberation Mono" font-size="16" fill="#1F2937">escala-de-</text>'
            + f'<text x="432" y="83" font-family="Liberation Mono" font-size="16" fill="#1F2937">dezembro.xlsx</text>'
            + '</svg>')
    permissoes = [("dona do arquivo", "roxo"), ("pode editar", "verde"), ("pode ver", "azul")]
    gente_b = "".join(
        pessoa(*p, extra=f'<span class="tg {classe}" style="margin-top:8px;font-size:17px">{texto}</span>')
        for p, (texto, classe) in zip(PESSOAS, permissoes))
    b = ('<div class="card shadow cartao tb"><div class="cab"><div><div class="ct">Um arquivo só, compartilhado</div>'
         '<div class="sub2">A escala fica na nuvem, e cada pessoa recebe um acesso</div></div></div>'
         f'{topo}<div class="gente" style="margin-top:6px">{gente_b}</div>'
         '<div class="leg">Todos abrem <b>o mesmo arquivo</b>, sempre na versão mais nova.<br>Quem compartilha escolhe quem pode <b>ver</b> e quem pode <b>editar</b>.</div></div>')
    return page(COMUM_CSS + TRAB_CSS, f'<div class="duas">{a}{b}</div>')


PAGINAS = {
    "pastas": pastas_html,
    "tipos-de-arquivo": tipos_html,
    "criar-renomear-mover-copiar": explorador_html,
    "salvar-e-salvar-como": salvar_html,
    "nuvem": nuvem_html,
    "nuvem-no-trabalho": trabalho_html,
}

if __name__ == "__main__":
    render(PAGINAS, OUT, sys.argv[1:])
