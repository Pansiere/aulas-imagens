"""Imagens do artigo "Tabelas no Word" e da prática da tabela de preços da padaria (curso do SENAI).

Usa o mesmo jeito de desenhar a tela do Word dos conjuntos estilos-e-sumario e cabecalho-e-rodape.
A tabela de preços da Padaria Pão Quente (fictícia) é a mesma da prática.
"""
import importlib.util
import pathlib
import sys

AQUI = pathlib.Path(__file__).parent
sys.path.insert(0, str(AQUI.parents[1]))
from estilo import item, page, render  # noqa: E402

_spec = importlib.util.spec_from_file_location("es", AQUI.parent / "estilos-e-sumario" / "gerar.py")
es = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(es)

OUT = AQUI / "saida"
bd = es.bd

TITULO = "Tabela de preços da Padaria Pão Quente"
INICIO = [("Produto", "Preço"), ("Pão francês (kg)", "R$ 16,90"), ("Pão de queijo (kg)", "R$ 39,90"),
          ("Café com leite", "R$ 5,00"), ("Bolo de cenoura", "R$ 25,00"), ("Sonho", "R$ 6,50")]
FINAL = [("Código", "Produto", "Preço"), ("1", "Pão francês (kg)", "R$ 16,90"), ("2", "Pão de queijo (kg)", "R$ 39,90"),
         ("3", "Bolo de cenoura", "R$ 25,00"), ("4", "Sonho", "R$ 6,50"), ("5", "Pudim (fatia)", "R$ 8,00")]
GUIAS_TAB = es.GUIAS + ["Design da Tabela", "Layout da Tabela"]

TAB_CSS = es.COMUM_CSS + """
.cena{display:flex;gap:34px;justify-content:center;align-items:flex-start}
.tb{border-collapse:collapse;font-family:'Carlito',sans-serif;font-size:16px;color:#111}
.tb td{border:1px solid #111;padding:6px 10px;height:35px;position:relative;white-space:nowrap}
.tb td.amar{background:#FEF3C7}
.tb td.verde{background:#DCFCE7}
.tb td.rosa{background:#FCE7F3;box-shadow:inset 0 0 0 3px #DB2777}
.tb td.nova{background:#DCFCE7}
.tb td.pl{padding-left:30px}
.tb td.sai{background:#FEE2E2;text-decoration:line-through;text-decoration-color:#DC2626}
.tb.est td{border:1px solid #8DB9D6}
.tb.est tr:first-child td{background:#156082;color:#fff;font-weight:700;border-color:#156082}
.tb.est tr:nth-child(even) td{background:#DCEBF6}
.tb.est tr td:first-child{font-weight:700}
.d-tit{font-size:25px;line-height:1.15;letter-spacing:-.2px;margin-bottom:22px}
.chip{position:absolute;z-index:6;display:inline-flex;align-items:center;gap:4px;background:#1F2937;color:#fff;
  font-family:'Inter',sans-serif;font-size:14px;font-weight:800;padding:4px 9px;border-radius:7px;white-space:nowrap}
.menu{position:absolute;background:#fff;border:1.5px solid #CBD5E1;border-radius:12px;box-shadow:0 18px 36px rgba(15,23,42,.2);
  padding:8px;z-index:7}
.menu .mi{font-size:16.5px;color:#374151;padding:9px 12px;border-radius:7px;display:flex;justify-content:space-between;
  align-items:center;position:relative;white-space:nowrap}
.menu .mi.on{background:#DBEAFE;color:#1D4ED8;font-weight:800;box-shadow:inset 0 0 0 2px #60A5FA}
.menu .mi > .bd{position:absolute;right:-18px;top:-14px}
.menu .sep{border-top:1px solid #E5E7EB;margin:6px 4px}
.menu .cab{font-size:15px;font-weight:700;color:#374151;background:#F3F4F6;padding:8px 12px;border-radius:6px}
.grade{display:grid;grid-template-columns:repeat(10,24px);gap:4px;padding:10px 12px;position:relative}
.grade i{width:24px;height:24px;border:1.5px solid #9CA3AF;background:#fff;display:block}
.grade i.on{border-color:#2563EB;background:#DBEAFE}
.chk{display:flex;align-items:center;gap:10px;font-size:15.5px;color:#374151;padding:4px 8px;border-radius:6px;white-space:nowrap}
.chk i{width:18px;height:18px;border:1.8px solid #6B7280;border-radius:3px;display:inline-flex;align-items:center;
  justify-content:center;font-style:normal;font-size:13px;color:#fff;font-weight:900}
.chk.ok i{background:#2563EB;border-color:#2563EB}
.chk.on{background:#DBEAFE;color:#1D4ED8;font-weight:800}
.miniatura{width:74px;height:56px;border-radius:4px;border:1.5px solid #E5E7EB;padding:5px;background:#fff;position:relative}
.miniatura.on{border:3px solid #2563EB;padding:3.5px}
.miniatura table{border-collapse:collapse;width:100%;height:100%}
.miniatura td{border:1px solid #9CA3AF}
.pq svg,.grande svg{flex:none}
.guias .g.ctx{background:#E0ECFF;border-radius:7px 7px 0 0}
.nota{margin-top:30px;text-align:center;font-size:20px;color:#4B5563}
.nota b{color:#1F2937}
"""


def tabela(linhas, classes=None, est=False, cursor=None, extra=None, larguras=None):
    """linhas: lista de tuplas. classes: {(l, c): 'classe'}. cursor: (l, c) da célula com o cursor.
    extra: {(l, c): html} posto dentro da célula. larguras: largura de cada coluna, em px."""
    classes = classes or {}
    extra = extra or {}
    out = f'<table class="tb{" est" if est else ""}">'
    if larguras:
        out += "<colgroup>" + "".join(f'<col style="width:{w}px">' for w in larguras) + "</colgroup>"
    for li, linha in enumerate(linhas):
        out += "<tr>"
        for ci, txt in enumerate(linha):
            cls = classes.get((li, ci), "")
            cur = '<span class="cursor"></span>' if cursor == (li, ci) else ""
            out += f'<td class="{cls}">{txt}{cur}{extra.get((li, ci), "")}</td>'
        out += "</tr>"
    return out + "</table>"


def folha(conteudo, largura=520, altura=None, padding="56px 50px 50px 64px"):
    alt = f"height:{altura}px;" if altura else ""
    return f'<div class="card shadow folha" style="width:{largura}px;{alt}padding:{padding}">{conteudo}</div>'


def janela_tab(guia_on, faixa, largura, badge_guia=None):
    """A janela do Word com as duas guias que só aparecem com o cursor dentro da tabela."""
    jan = es.janela(guia_on, faixa, largura, badge_guia=badge_guia, lista=GUIAS_TAB)
    for g in ("Design da Tabela", "Layout da Tabela"):
        jan = jan.replace(f'<span class="g">{g}', f'<span class="g ctx">{g}')
        jan = jan.replace(f'<span class="g on">{g}', f'<span class="g on ctx">{g}')
    return jan


def ic(desenho, w=30):
    return f'<svg width="{w}" height="{w}" viewBox="0 0 30 30">{desenho}</svg>'


GRADE_IC = ('<rect x="3" y="5" width="24" height="20" rx="2" fill="#fff" stroke="#374151" stroke-width="2"/>'
            '<path d="M3 12 H27 M3 18 H27 M11 5 V25 M19 5 V25" stroke="#374151" stroke-width="1.6"/>')


# ---------------------------------------------------------------- 1. linha, coluna e célula
def partes_html():
    base = INICIO[:4]
    lin = tabela(base, classes={(2, 0): "amar", (2, 1): "amar"})
    col = tabela(base, classes={(i, 1): "verde" for i in range(len(base))})
    cel = tabela(base, classes={(3, 0): "rosa"})
    cartao = '<div class="card shadow" style="padding:30px 32px">{}</div>'
    itens = (item(cartao.format(lin), "Linha", "A fila deitada, de um lado ao outro da tabela")
             + item(cartao.format(col), "Coluna", "A fila em pé, de cima para baixo")
             + item(cartao.format(cel), "Célula", "Cada quadradinho, onde fica o que você digita"))
    nota = ('<div class="nota">Numa tabela de preços, cada <b>linha</b> é um produto, e cada <b>coluna</b> '
            'é um tipo de informação: o nome do produto e o preço.</div>')
    return page(TAB_CSS, f'<div class="row">{itens}</div>{nota}')


# ---------------------------------------------------------------- 2. inserir a tabela
INS_LEG = [
    ("Inserir", "a guia da tabela"),
    ("Tabela", "o botão abre a grade de quadradinhos"),
    ("A grade", "passe o mouse até marcar 2 colunas e 6 linhas, e clique"),
]


def inserir_html():
    paginas = ('<div class="gr" style="width:140px"><div class="grande">'
               + ic('<rect x="7" y="3" width="16" height="24" rx="2" fill="#fff" stroke="#374151" stroke-width="2"/>'
                    '<path d="M3 15 H27" stroke="#374151" stroke-width="2" stroke-dasharray="3 3"/>', 36)
               + 'Quebra de<br>Página</div><div class="nm">Páginas</div></div>')
    tabelas = ('<div class="gr" style="width:120px"><div class="ctl" style="align-self:center">'
               f'<div class="grande on">{ic(GRADE_IC, 36)}Tabela ▾</div>'
               '<span class="bd" style="right:-20px;top:-14px">2</span></div><div class="nm">Tabelas</div></div>')
    ilus = ('<div class="gr" style="width:300px"><div style="display:flex;gap:16px;align-self:center">'
            + "".join(f'<div class="grande">{ic(d, 32)}{n}</div>' for n, d in [
                ("Imagens", '<rect x="3" y="5" width="24" height="20" rx="2" fill="#fff" stroke="#374151" stroke-width="2"/>'
                            '<path d="M6 22 L13 14 L18 19 L21 16 L25 22 Z" fill="#9CA3AF"/>'),
                ("Formas", '<circle cx="11" cy="11" r="7" fill="none" stroke="#374151" stroke-width="2"/>'
                           '<rect x="13" y="13" width="13" height="13" fill="none" stroke="#374151" stroke-width="2"/>'),
                ("Ícones", '<path d="M15 4 L18 12 L26 12 L19.5 17 L22 25 L15 20 L8 25 L10.5 17 L4 12 L12 12 Z" fill="none" '
                           'stroke="#374151" stroke-width="2"/>')])
            + '</div><div class="nm">Ilustrações</div></div>')
    faixa = paginas + tabelas + ilus + '<div class="gr" style="flex:1"></div>'
    jan = es.janela("Inserir", faixa, 860, badge_guia=1)
    quad = "".join(f'<i class="{"on" if (c < 2 and r < 6) else ""}"></i>' for r in range(8) for c in range(10))
    menu = ('<div class="menu" style="left:160px;top:250px;width:300px"><div class="cab">Tabela 2x6</div>'
            f'<div class="grade">{quad}<span class="bd ab" style="left:68px;top:150px">3</span></div>'
            '<div class="sep"></div><div class="mi">Inserir Tabela...</div><div class="mi">Desenhar Tabela</div>'
            '<div class="mi">Converter Texto em Tabela...</div><div class="mi">Planilha do Excel</div>'
            '<div class="mi">Tabelas Rápidas<span>›</span></div></div>')
    esq = f'<div style="position:relative;width:860px;height:760px">{jan}{menu}</div>'
    vazia = [("", "")] * 6
    f = folha(f'<div class="d-tit">{TITULO}</div>' + tabela(vazia, cursor=(0, 0), larguras=[220, 200]), largura=580)
    corpo = f'<div class="cena">{esq}<div>{f}<div class="cap">A tabela nova, com o cursor na primeira célula</div></div></div>'
    return page(TAB_CSS, corpo + es.legenda(INS_LEG, 3))


# ---------------------------------------------------------------- 3. digitar e andar com o Tab
TAB_LEG = [
    ("Clique e digite", "clique numa célula e digite o que vai nela"),
    ("Tab", "passa para a célula seguinte; no fim da linha, para a primeira célula da linha de baixo"),
    ("Tab na última célula", "cria uma linha nova no fim da tabela"),
]


def digitar_html():
    linhas = INICIO + [("", "")]
    extra = {
        (0, 0): bd(1, "left:-56px;top:-2px"),
        (0, 1): ('<span class="chip" style="left:-34px;top:-40px">Tab ➜</span>'
                 + bd(2, "left:40px;top:-52px")),
        (1, 0): '<span class="chip" style="right:-226px;top:-21px">Tab ↙</span>',
        (6, 0): bd(3, "left:-56px;top:-2px"),
        (5, 1): '<span class="chip" style="right:-74px;top:22px">Tab ↙</span>',
    }
    t = tabela(linhas, classes={(6, 0): "nova", (6, 1): "nova"}, cursor=(6, 0), extra=extra, larguras=[230, 160])
    f = folha(f'<div class="d-tit" style="margin-bottom:64px">{TITULO}</div>' + t, largura=640,
              padding="56px 70px 50px 100px")
    teclas = ('<div class="card shadow" style="width:430px;padding:34px 34px 30px">'
              '<div style="display:flex;align-items:center;gap:14px"><span class="tecla">Tab</span>'
              '<span style="font-size:19px;color:#374151">vai para a <b>próxima</b> célula</span></div>'
              '<div style="display:flex;align-items:center;gap:6px;margin-top:22px"><span class="tecla">Shift</span>'
              '<span class="mais">+</span><span class="tecla">Tab</span>'
              '<span style="font-size:19px;color:#374151;margin-left:8px">volta para a célula <b>anterior</b></span></div>'
              '<div style="margin-top:26px;padding-top:20px;border-top:1px solid #E5E7EB;font-size:17px;color:#374151;'
              'line-height:1.4">Dentro da tabela, o <b>Enter</b> não muda de célula: ele só abre uma linha nova '
              'dentro da mesma célula.</div></div>')
    return page(TAB_CSS, f'<div class="cena">{f}{teclas}</div>' + es.legenda(TAB_LEG, 3))


# ---------------------------------------------------------------- 4. pôr e tirar linhas e colunas
LC_LEG = [
    ("Layout da Tabela", "a guia aparece no fim da faixa quando o cursor está dentro da tabela"),
    ("Inserir", "Acima e Abaixo põem uma linha; à Esquerda e à Direita põem uma coluna, perto da célula do cursor"),
    ("Excluir", "tira a linha ou a coluna onde está o cursor"),
]


def linhas_colunas_html():
    def pq(nome, desenho, on=False):
        return f'<div class="pq{" on" if on else ""}">{ic(desenho, 26)}{nome}</div>'
    seta = '<path d="M15 8 V22 M9 16 L15 22 L21 16" stroke="#2563EB" stroke-width="2.6" fill="none"/>'
    tab = ('<div class="gr" style="width:190px"><div style="display:flex;flex-direction:column;gap:2px">'
           f'{pq("Selecionar ▾", GRADE_IC)}{pq("Propriedades", GRADE_IC)}</div><div class="nm">Tabela</div></div>')
    excluir = ('<div class="ctl"><div class="grande on" style="padding:8px 10px">'
               + ic(GRADE_IC + '<path d="M17 13 L27 23 M27 13 L17 23" stroke="#DC2626" stroke-width="3"/>', 36)
               + 'Excluir ▾</div><span class="bd" style="right:-14px;top:-16px">3</span></div>')
    acima = ('<div class="grande">' + ic(GRADE_IC + '<rect x="3" y="5" width="24" height="7" fill="#93C5FD" opacity=".9"/>', 36)
             + 'Inserir<br>Acima</div>')
    peq = ('<div class="ctl"><div style="display:flex;flex-direction:column;gap:2px">'
           + pq("Inserir Abaixo", GRADE_IC + '<rect x="3" y="18" width="24" height="7" fill="#93C5FD"/>')
           + pq("Inserir à Esquerda", GRADE_IC + '<rect x="3" y="5" width="8" height="20" fill="#93C5FD"/>')
           + pq("Inserir à Direita", GRADE_IC + '<rect x="19" y="5" width="8" height="20" fill="#93C5FD"/>')
           + '</div><span class="bd" style="right:-12px;top:-14px">2</span></div>')
    lc = (f'<div class="gr" style="width:430px"><div style="display:flex;gap:12px;align-items:flex-start">{excluir}{acima}{peq}</div>'
          '<div class="nm">Linhas e Colunas</div></div>')
    mesclar = ('<div class="gr" style="width:220px"><div style="display:flex;flex-direction:column;gap:2px">'
               f'{pq("Mesclar Células", GRADE_IC)}{pq("Dividir Células", GRADE_IC)}</div><div class="nm">Mesclar</div></div>')
    faixa = tab + lc + mesclar + '<div class="gr" style="flex:1"></div>'
    jan = janela_tab("Layout da Tabela", faixa, 1200, badge_guia=1)
    menu = ('<div class="menu" style="left:206px;top:290px;width:250px">'
            '<div class="mi">Excluir Células...</div><div class="mi">Excluir Colunas</div>'
            '<div class="mi on">Excluir Linhas</div><div class="mi">Excluir Tabela</div></div>')
    _ = seta
    t = tabela(INICIO, classes={(3, 0): "sai", (3, 1): "sai"}, cursor=(3, 0), larguras=[180, 110])
    f = folha(t, largura=420, padding="36px 36px 36px 40px")
    dir_ = (f'<div style="position:absolute;left:640px;top:350px">{f}'
            '<div class="cap">O cursor na linha que vai sair</div></div>')
    esq = f'<div style="position:relative;width:1200px;height:700px;margin:0 auto">{jan}{menu}{dir_}</div>'
    return page(TAB_CSS, esq + es.legenda(LC_LEG, 3))


# ---------------------------------------------------------------- 5. a largura da coluna
LARG_LEG = [
    ("Pare o mouse na linha", "entre duas colunas: ele vira duas setinhas"),
    ("Segure e arraste", "para o lado em que a coluna vai crescer ou diminuir"),
    ("Solte", "a coluna fica do tamanho novo"),
]

PONTEIRO = ('<svg width="44" height="34" viewBox="0 0 44 34"><path d="M19 3 V31 M25 3 V31" stroke="#111" stroke-width="3"/>'
            '<path d="M3 17 H15 M8 11 L2 17 L8 23 M41 17 H29 M36 11 L42 17 L36 23" stroke="#111" stroke-width="3" '
            'fill="none" stroke-linejoin="round"/></svg>')


def largura_html():
    antes = tabela(FINAL, classes={(r, 1): "pl" for r in range(len(FINAL))}, larguras=[150, 150, 150])
    seta = ('<svg class="ab" style="left:122px;top:22px" width="80" height="20" viewBox="0 0 80 20">'
            '<path d="M78 10 H6 M14 3 L5 10 L14 17" stroke="#16A34A" stroke-width="3.4" fill="none" '
            'stroke-linejoin="round" stroke-linecap="round"/></svg>')
    ponteiro = (f'<div class="ab" style="left:{50 + 150 - 22}px;top:118px">{PONTEIRO}</div>'
                + bd(1, "left:128px;top:116px")
                + '<div class="ab" style="left:199px;top:40px;height:250px;border-left:3px dashed #2563EB"></div>'
                + '<div class="ab" style="left:120px;top:40px;height:250px;border-left:3px dashed #16A34A"></div>'
                + seta + bd(2, "left:224px;top:12px"))
    f1 = (f'<div style="position:relative">{folha(antes, largura=560, padding="50px 50px 50px 50px")}{ponteiro}</div>')
    depois = tabela(FINAL, larguras=[70, 230, 150])
    f2 = folha(depois, largura=560, padding="50px 50px 50px 50px")
    f2 = f'<div style="position:relative">{f2}{bd(3, "left:101px;top:20px")}</div>'
    corpo = (f'<div class="cena"><div>{f1}<div class="cap">Antes: arrastando a linha para a esquerda</div></div>'
             f'<div>{f2}<div class="cap">Depois: a coluna Código mais estreita</div></div></div>')
    return page(TAB_CSS, corpo + es.legenda(LARG_LEG, 3))


# ---------------------------------------------------------------- 6. estilos de tabela
EST_LEG = [
    ("Design da Tabela", "a guia aparece quando o cursor está dentro da tabela"),
    ("Estilos de Tabela", "clique num modelo: a tabela toda muda de cor"),
    ("Linha de Cabeçalho", "marcada, a primeira linha fica diferente das outras"),
]


def mini(cab, tira=None, borda="#9CA3AF"):
    linhas = ""
    for r in range(4):
        fundo = cab if r == 0 else (tira if (tira and r % 2 == 1) else "#fff")
        linhas += "<tr>" + "".join(f'<td style="background:{fundo};border-color:{borda}"></td>' for _ in range(3)) + "</tr>"
    return f"<table>{linhas}</table>"


def estilos_html():
    opc = ('<div class="gr" style="width:390px"><div style="display:grid;grid-template-columns:1fr 1fr;gap:2px 6px">'
           '<div class="ctl" style="align-self:flex-start"><div class="chk ok on"><i>✓</i>Linha de Cabeçalho</div>'
           '<span class="bd" style="left:-26px;top:-18px">3</span></div>'
           '<div class="chk ok"><i>✓</i>Primeira Coluna</div>'
           '<div class="chk"><i></i>Linha de Total</div><div class="chk"><i></i>Última Coluna</div>'
           '<div class="chk ok"><i>✓</i>Linhas em Tiras</div><div class="chk"><i></i>Colunas em Tiras</div>'
           '</div><div class="nm">Opções de Estilo de Tabela</div></div>')
    modelos = [
        ("#fff", None, "#111"), ("#156082", "#DCEBF6", "#8DB9D6"), ("#E97132", "#FBE3D6", "#F1A983"),
        ("#196B24", "#D7EBD9", "#8EC496"), ("#595959", "#EDEDED", "#A6A6A6"), ("#0F9ED5", "#DDF1FA", "#7FCDEB"),
    ]
    mins = ""
    for k, (cab, tira, borda) in enumerate(modelos):
        on = " on" if k == 1 else ""
        b = '<span class="bd ab" style="right:-18px;top:-20px">2</span>' if k == 1 else ""
        mins += f'<div class="miniatura{on}">{mini(cab, tira, borda)}{b}</div>'
    est = (f'<div class="gr" style="width:560px"><div style="display:flex;gap:10px;align-self:center">{mins}</div>'
           '<div class="nm">Estilos de Tabela</div></div>')
    bordas = ('<div class="gr" style="width:150px"><div style="display:flex;flex-direction:column;gap:2px">'
              f'<div class="pq">{ic(GRADE_IC, 26)}Bordas ▾</div><div class="pq">{ic(GRADE_IC, 26)}Pincel</div>'
              '</div><div class="nm">Bordas</div></div>')
    faixa = opc + est + bordas + '<div class="gr" style="flex:1"></div>'
    jan = janela_tab("Design da Tabela", faixa, 1180, badge_guia=1)
    t = tabela(FINAL, est=True, larguras=[80, 220, 120])
    f = folha(t, largura=500, padding="44px 40px 44px 40px")
    corpo = (f'<div style="display:flex;justify-content:center">{jan}</div>'
             f'<div class="cena" style="margin-top:34px"><div>{f}<div class="cap">A tabela com o estilo escolhido</div></div></div>')
    return page(TAB_CSS, corpo + es.legenda(EST_LEG, 3))


# ---------------------------------------------------------------- 7. a tabela pronta (prática)
PRONTA_LEG = [
    ("O nome", "com o estilo Título"),
    ("A coluna Código", "posta à esquerda, mais estreita"),
    ("Pudim (fatia)", "a linha nova, criada com o Tab na última célula"),
    ("O estilo de tabela", "com a primeira linha colorida; o café com leite saiu"),
]


def pronta_html():
    extra = {(0, 0): bd(2, "left:-58px;top:-2px"), (5, 0): bd(3, "left:-58px;top:-2px"),
             (0, 2): bd(4, "right:-58px;top:-2px")}
    t = tabela(FINAL, est=True, extra=extra, larguras=[80, 240, 130])
    conteudo = (f'<div style="position:relative">{bd(1, "left:-58px;top:-4px")}<div class="d-tit">{TITULO}</div></div>{t}')
    f = folha(conteudo, largura=680, padding="60px 90px 60px 110px")
    leg = "".join(
        f'<div class="li"><span class="bd">{i}</span><div><div class="t">{tt}</div><div class="s">{s}</div></div></div>'
        for i, (tt, s) in enumerate(PRONTA_LEG, start=1))
    leg_html = (f'<div class="card shadow" style="width:430px;padding:30px 28px;display:flex;flex-direction:column;gap:22px">'
                f'{leg}</div>')
    return page(TAB_CSS, f'<div class="cena">{f}{leg_html}</div>')


PAGINAS = {
    "partes-da-tabela": partes_html,
    "inserir-tabela": inserir_html,
    "digitar-com-tab": digitar_html,
    "linhas-e-colunas": linhas_colunas_html,
    "largura-da-coluna": largura_html,
    "estilos-de-tabela": estilos_html,
    "tabela-pronta": pronta_html,
}

if __name__ == "__main__":
    render(PAGINAS, OUT, sys.argv[1:])
