"""Imagens do artigo "Estilos de título e sumário" e da prática do relatório da padaria (curso do SENAI).

O relatório de fim de ano da Padaria Pão Quente (fictícia) é o mesmo texto da prática.
Na folha, Carlito faz o papel da letra do Word (tem as medidas da Calibri); a tela do programa usa Inter.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parents[2]))
from estilo import page, render  # noqa: E402

OUT = pathlib.Path(__file__).parent / "saida"

NOME = "Relatório de fim de ano da Padaria Pão Quente"
PARTES = [
    ("Vendas", 1, "Em 2026, a padaria vendeu mais em dezembro e em julho. Em dezembro, as vendas cresceram com as "
                  "encomendas de panetone e de bolos para as festas de fim de ano."),
    ("Produtos mais vendidos", 1, "Os clientes procuraram mais os pães do dia a dia e os doces da vitrine."),
    ("Pães", 2, "O pão francês continua sendo o campeão de vendas, seguido do pão de queijo e do pão de forma da casa."),
    ("Doces e bolos", 2, "O bolo de cenoura com chocolate foi o mais pedido nas encomendas. Na vitrine, o sonho e o "
                         "pudim venderam bem todos os dias."),
    ("Equipe", 1, "A padaria terminou o ano com oito funcionários: quatro na produção, três no balcão e a gerente. "
                  "Em setembro, a equipe fez um curso de boas práticas na manipulação de alimentos."),
    ("Metas para 2027", 1, "Para o próximo ano, a padaria quer abrir aos domingos à tarde, colocar mesas na calçada "
                           "e receber encomendas pelo WhatsApp."),
]
PARTES_FINAL = [(("Planos para 2027" if n == "Metas para 2027" else n), nv, t) for n, nv, t in PARTES]

COMUM_CSS = """
.bd{display:inline-flex;align-items:center;justify-content:center;width:38px;height:38px;border-radius:50%;
  background:#2563EB;color:#fff;font-weight:800;font-size:18px;border:3px solid #fff;
  box-shadow:0 2px 6px rgba(15,23,42,.25);flex:none;font-family:'Inter',sans-serif;line-height:1}
.ab{position:absolute;z-index:6}
.ctl{position:relative;display:inline-flex}
.ctl > .bd{position:absolute;top:-19px;right:-17px;z-index:6}
.lg{display:grid;gap:18px 28px;padding:28px 32px;margin:36px auto 0;width:1460px}
.li{display:flex;gap:16px;align-items:flex-start}
.li .t{font-size:21px;font-weight:800;color:#111827}
.li .s{font-size:17px;color:#6B7280;margin-top:3px;line-height:1.3}
.jan{border-radius:16px;position:relative}
.tit{height:46px;background:#2B579A;border-radius:16px 16px 0 0;display:flex;align-items:center;justify-content:flex-start;padding-left:24px;
  color:#fff;font-weight:600;font-size:17px}
.guias{display:flex;gap:2px;align-items:flex-end;padding:0 14px;background:#F3F3F3;height:54px}
.guias .g{font-size:18px;color:#374151;padding:8px 11px 10px;position:relative;white-space:nowrap}
.guias .arq{background:#2B579A;color:#fff;border-radius:7px 7px 0 0;font-weight:600}
.guias .on{color:#2B579A;font-weight:700;border-bottom:3px solid #2B579A}
.guias .g > .bd{position:absolute;top:-30px;left:-8px}
.faixa{display:flex;background:#FAFAFA;border-radius:0 0 16px 16px;padding:0 4px}
.gr{display:flex;flex-direction:column;justify-content:space-between;padding:18px 18px 10px;border-right:1px solid #E5E7EB}
.gr:last-child{border-right:none}
.gr .nm{font-size:14px;color:#6B7280;text-align:center;margin-top:10px}
.lin{display:flex;gap:9px;align-items:center}
.box{height:42px;border:1.5px solid #CBD5E1;border-radius:7px;background:#fff;display:flex;align-items:center;
  justify-content:space-between;padding:0 10px 0 12px;font-size:18px;color:#111827;gap:8px}
.box i{font-style:normal;color:#6B7280;font-size:12px}
.btn{width:46px;height:42px;border:1.5px solid #E5E7EB;border-radius:7px;background:#fff;display:flex;
  align-items:center;justify-content:center;font-size:21px;color:#111827;flex:none}
.grande{display:flex;flex-direction:column;align-items:center;gap:7px;font-size:16px;color:#374151;text-align:center;
  padding:6px 8px;border-radius:8px;line-height:1.15}
.grande.on{background:#DBEAFE;color:#1D4ED8;font-weight:700}
.pq{display:flex;align-items:center;gap:9px;font-size:16px;color:#374151;padding:6px 10px;border-radius:7px;white-space:nowrap}
.pq.on{background:#DBEAFE;color:#1D4ED8;font-weight:800}
.folha{background:#fff;border-radius:6px;position:relative;font-family:'Carlito',sans-serif;color:#111}
.d-nome{font-size:31px;line-height:1.15;letter-spacing:-.2px}
.d-h1{font-size:22px;color:#0F4761;margin:18px 0 5px;position:relative}
.d-h2{font-size:18px;color:#0F4761;margin:12px 0 4px;position:relative}
.d-p{font-size:15.5px;line-height:1.38}
.d-sum-t{font-size:22px;color:#0F4761;margin-bottom:8px}
.se{display:flex;align-items:baseline;gap:6px;font-size:15.5px;margin:7px 0;padding:0 4px;border-radius:4px}
.se .pt{flex:1;border-bottom:2px dotted #9CA3AF;transform:translateY(-4px)}
.se.n2{padding-left:26px}
.se.velho{background:#FEE2E2}
.se.novo{background:#DCFCE7}
.cursor{display:inline-block;width:2px;height:1.05em;background:#111;vertical-align:-3px;margin-left:2px}
.tecla{display:inline-flex;align-items:center;justify-content:center;min-width:66px;height:46px;padding:0 14px;border-radius:10px;
  background:#fff;border:2px solid #CBD5E1;border-bottom-width:5px;font-weight:800;font-size:19px;color:#111827;font-family:'Inter',sans-serif}
.mais{font-size:22px;font-weight:800;color:#6B7280;margin:0 8px}
.cap{margin-top:14px;text-align:center;font-size:17px;color:#6B7280;font-weight:700}
.nota{margin-top:30px}
"""

GUIAS = ["Arquivo", "Página Inicial", "Inserir", "Design", "Layout", "Referências", "Revisão", "Exibir"]


def bd(n, estilo=""):
    return f'<span class="bd ab" style="{estilo}">{n}</span>' if estilo else f'<span class="bd">{n}</span>'


def legenda(itens, colunas, largura=1460, inicio=1):
    linhas = "".join(
        f'<div class="li"><span class="bd">{i}</span><div><div class="t">{t}</div><div class="s">{s}</div></div></div>'
        for i, (t, s) in enumerate(itens, start=inicio))
    return (f'<div class="card shadow lg" style="grid-template-columns:repeat({colunas},1fr);width:{largura}px">'
            f'{linhas}</div>')


def janela(guia_on, faixa, largura, titulo="Relatório - Word", badge_guia=None, altura=None, lista=GUIAS):
    guias = ""
    for g in lista:
        cls = "g arq" if g == "Arquivo" else ("g on" if g == guia_on else "g")
        b = bd(badge_guia) if (g == guia_on and badge_guia) else ""
        guias += f'<span class="{cls}">{g}{b}</span>'
    alt = f"height:{altura}px;" if altura else ""
    return (f'<div class="card shadow jan" style="width:{largura}px"><div class="tit">{titulo}</div>'
            f'<div class="guias">{guias}</div><div class="faixa" style="{alt}">{faixa}</div></div>')


def sumario(partes, pagina=2, marca=None):
    out = ""
    for nome, nivel, _ in partes:
        cls = "se" + (" n2" if nivel == 2 else "")
        if marca and nome in marca:
            cls += " " + marca[nome]
        out += f'<div class="{cls}"><span>{nome}</span><span class="pt"></span><span>{pagina}</span></div>'
    return out


def partes_html(partes, badges=None, primeira_sem_margem=True):
    out = ""
    for k, (nome, nivel, texto) in enumerate(partes):
        cls = "d-h1" if nivel == 1 else "d-h2"
        estilo = ' style="margin-top:0"' if (k == 0 and primeira_sem_margem) else ""
        b = bd(badges[nome], "left:-62px;top:-7px") if badges and nome in badges else ""
        out += f'<div class="{cls}"{estilo}>{b}{nome}</div><div class="d-p">{texto}</div>'
    return out


# ---------------------------------------------------------------- 1. o relatório pronto
REL_CSS = """
.cena{display:flex;gap:34px;justify-content:center;align-items:flex-start}
.pg{width:520px;height:760px;padding:54px 44px 40px 80px}
.leg1{width:372px;padding:30px 28px}
.leg1 .li + .li{margin-top:24px}
"""

REL_LEGENDA = [
    ("Título", "o nome do relatório, com o estilo Título"),
    ("Sumário", "o Word monta sozinho, com a página de cada parte"),
    ("Quebra de Página", "as partes ficam na página 2"),
    ("Título 1", "o nome de cada parte"),
    ("Título 2", "uma parte dentro de outra"),
]


def relatorio_html():
    p1 = ('<div><div class="card shadow folha pg">'
          f'<div style="position:relative">{bd(1, "left:-62px;top:-2px")}<div class="d-nome">{NOME}</div></div>'
          f'<div style="position:relative;margin-top:36px">{bd(2, "left:-62px;top:-6px")}'
          f'<div class="d-sum-t">Sumário</div>{sumario(PARTES_FINAL)}</div>'
          '</div><div class="cap">Página 1</div></div>')
    p2 = ('<div><div class="card shadow folha pg">'
          f'{bd(3, "left:50%;top:-19px;transform:translateX(-50%)")}'
          f'{partes_html(PARTES_FINAL, {"Vendas": 4, "Pães": 5})}'
          '</div><div class="cap">Página 2</div></div>')
    leg = "".join(
        f'<div class="li"><span class="bd">{i}</span><div><div class="t">{t}</div><div class="s">{s}</div></div></div>'
        for i, (t, s) in enumerate(REL_LEGENDA, start=1))
    return page(COMUM_CSS + REL_CSS, f'<div class="cena">{p1}{p2}<div class="card shadow leg1">{leg}</div></div>')


# ---------------------------------------------------------------- 2. copiar do Aulab e colar no Word
COPIA_CSS = """
.duas{display:flex;gap:60px;justify-content:center;align-items:stretch}
.nav{width:700px;border-radius:16px;display:flex;flex-direction:column}
.nav .barra{height:58px;background:#E5E7EB;display:flex;align-items:center;gap:9px;padding:0 18px;border-radius:16px 16px 0 0}
.nav .barra i{width:13px;height:13px;border-radius:50%;background:#CBD5E1;display:block}
.nav .end{flex:1;margin-left:14px;height:36px;border-radius:18px;background:#fff;display:flex;align-items:center;
  padding:0 18px;font-size:16px;color:#4B5563}
.nav .corpo{padding:28px 34px 30px;flex:1;background:#fff;border-radius:0 0 16px 16px;position:relative}
.nav h4{font-size:21px;font-weight:800;color:#111827;margin-bottom:16px}
.cita{border-left:4px solid #CBD5E1;padding:2px 0 2px 18px;font-size:17px;line-height:1.45;color:#1F2937;position:relative}
.cita p{margin:0 0 9px}
.cita .sel{background:#BFDBFE}
.atalho{display:flex;align-items:center;justify-content:flex-end;margin-top:22px;position:relative}
.word{width:700px;display:flex;flex-direction:column}
.word .area{background:#E9EBEE;flex:1;border-radius:0 0 16px 16px;padding:24px 40px 0;position:relative}
.word .fl{background:#fff;height:100%;min-height:360px;border-radius:4px 4px 0 0;padding:44px 50px;position:relative}
.ctx{position:absolute;left:120px;top:58px;width:340px;background:#fff;border:1.5px solid #CBD5E1;border-radius:10px;
  box-shadow:0 14px 30px rgba(15,23,42,.18);padding:8px 6px;z-index:4}
.ctx .mi{font-size:17px;color:#374151;padding:8px 14px;border-radius:6px}
.ctx .mi.off{color:#9CA3AF}
.ctx .rot{font-size:15px;color:#6B7280;font-weight:700;padding:8px 14px 6px}
.ctx .ops{display:flex;gap:10px;padding:2px 14px 42px}
.op{width:50px;height:46px;border:1.5px solid #E5E7EB;border-radius:7px;display:flex;align-items:center;justify-content:center;
  position:relative;background:#fff}
.op.on{border-color:#2563EB;background:#DBEAFE;box-shadow:0 0 0 2px #93C5FD}
.op.on > .bd{position:absolute;top:-19px;right:-17px}
.dica{position:absolute;top:54px;left:-10px;white-space:nowrap;background:#111827;color:#fff;font-size:15px;
  padding:6px 10px;border-radius:6px;font-weight:600}
"""

COPIA_LEGENDA = [
    ("Selecione", "no Aulab, clique antes da primeira palavra e arraste até a última"),
    ("Copie", "segure a tecla Ctrl e aperte C"),
    ("Botão direito", "no Word, clique com o botão direito onde o texto vai entrar"),
    ("Manter Somente Texto", "em Opções de Colagem, o ícone com a letra A"),
]


def prancheta(extra):
    return ('<svg width="30" height="32" viewBox="0 0 30 32"><rect x="3" y="5" width="22" height="25" rx="3" '
            'fill="#F3F4F6" stroke="#6B7280" stroke-width="2"/><rect x="9" y="2" width="10" height="6" rx="2" '
            f'fill="#6B7280"/>{extra}</svg>')


def copiar_html():
    linhas = [NOME, PARTES[0][0], PARTES[0][2], PARTES[1][0], PARTES[1][2]]
    cita = "".join(f'<p><span class="sel">{t}</span></p>' for t in linhas)
    nav = ('<div class="card shadow nav"><div class="barra"><i></i><i></i><i></i><div class="end">aulab.com.br</div></div>'
           '<div class="corpo"><h4>Passo 1: traga o texto para o Word</h4>'
           f'<div class="cita">{bd(1, "left:-46px;top:-10px")}{cita}</div>'
           f'<div class="atalho"><span class="tecla">Ctrl</span><span class="mais">+</span>'
           f'<span class="tecla">C</span>{bd(2, "right:-20px;top:-16px")}</div></div></div>')
    op1 = prancheta('<path d="M15 27 L24 15" stroke="#D97706" stroke-width="4" stroke-linecap="round"/>')
    op2 = prancheta('<path d="M9 22 H22 M18 18 L22 22 L18 26" stroke="#2563EB" stroke-width="2.4" fill="none" '
                    'stroke-linecap="round" stroke-linejoin="round"/>')
    op3 = prancheta('<text x="8.5" y="26.5" font-family="Inter" font-weight="800" font-size="15" fill="#111827">A</text>')
    ctx = ('<div class="ctx"><div class="mi off">Recortar</div><div class="mi off">Copiar</div>'
           '<div class="rot">Opções de Colagem:</div>'
           f'<div class="ops"><div class="op">{op1}</div><div class="op">{op2}</div>'
           f'<div class="op on">{op3}<span class="bd">4</span><div class="dica">Manter Somente Texto (T)</div></div></div>'
           '<div class="mi">Fonte...</div><div class="mi">Parágrafo...</div></div>')
    guias = "".join(f'<span class="g{" arq" if g == "Arquivo" else (" on" if g == "Página Inicial" else "")}">{g}</span>'
                    for g in GUIAS[:6])
    word = ('<div class="card shadow word"><div class="tit">Documento1 - Word</div>'
            f'<div class="guias">{guias}</div>'
            '<div class="area"><div class="fl">'
            f'<span class="cursor" style="height:26px"></span>{bd(3, "left:16px;top:28px")}'
            f'{ctx}</div></div></div>')
    return page(COMUM_CSS + COPIA_CSS, f'<div class="duas">{nav}{word}</div>{legenda(COPIA_LEGENDA, 4)}')


# ---------------------------------------------------------------- 3. os estilos
EST_CSS = """
.galeria{display:flex;gap:8px;align-items:stretch}
.est{width:118px;height:98px;border:1.5px solid #E5E7EB;border-radius:7px;background:#fff;display:flex;flex-direction:column;
  align-items:center;justify-content:center;gap:8px;position:relative}
.est b{font-weight:400;font-family:'Carlito',sans-serif;white-space:nowrap}
.est .en{font-size:13.5px;color:#6B7280;font-family:'Inter',sans-serif}
.est > .bd{position:absolute;top:-19px;right:-15px}
.setas{width:26px;border:1.5px solid #E5E7EB;border-radius:7px;background:#fff;display:flex;flex-direction:column;
  align-items:center;justify-content:space-around;font-size:11px;color:#6B7280}
.baixo{display:flex;gap:34px;margin-top:40px;justify-content:center;align-items:stretch}
.legv{width:440px;padding:30px 30px}
.legv .li + .li{margin-top:26px}
.ex{width:986px;padding:34px 40px 30px}
.lx{display:flex;align-items:center;gap:22px;padding:7px 0}
.tag{width:118px;flex:none;text-align:center;font-family:'Inter',sans-serif;font-size:15px;font-weight:700;padding:6px 0;border-radius:20px}
.tg0{background:#111827;color:#fff}
.tg1{background:#1D4ED8;color:#fff}
.tg2{background:#BFDBFE;color:#1E3A8A}
.tgn{background:#E5E7EB;color:#374151}
.ex .d-h1,.ex .d-h2{margin:0}
.ex .d-p{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:800px}
"""

EST_LEGENDA = [
    ("Título", "o nome do relatório. Não entra no sumário"),
    ("Título 1", "o nome de cada parte, como Vendas"),
    ("Título 2", "uma parte dentro de outra, como Pães"),
    ("Normal", "o texto comum. É o que o Word já usa"),
]


def estilos_html():
    tiles = [
        ("Normal", "font-size:19px;color:#111", 4),
        ("Sem Espaç...", "font-size:19px;color:#111", None),
        ("Título 1", "font-size:21px;color:#0F4761", 2),
        ("Título 2", "font-size:18px;color:#0F4761", 3),
        ("Título", "font-size:25px;color:#111;letter-spacing:-.6px", 1),
        ("Subtítulo", "font-size:17px;color:#595959;letter-spacing:.4px", None),
    ]
    galeria = "".join(
        f'<div class="est"><b style="{st}">AaBbCc</b><span class="en">{nome}</span>{bd(n) if n else ""}</div>'
        for nome, st, n in tiles)
    colar = ('<div class="gr" style="width:112px"><div class="grande" style="margin-top:6px">'
             '<svg width="40" height="46" viewBox="0 0 30 32"><rect x="3" y="5" width="22" height="25" rx="3" fill="#F3F4F6" '
             'stroke="#6B7280" stroke-width="2"/><rect x="9" y="2" width="10" height="6" rx="2" fill="#6B7280"/></svg>Colar</div>'
             '<div class="nm">Transferência</div></div>')
    fonte = ('<div class="gr" style="width:300px"><div><div class="lin"><div class="box" style="width:178px">Calibri<i>▼</i></div>'
             '<div class="box" style="width:70px">12<i>▼</i></div></div>'
             '<div class="lin" style="margin-top:16px"><div class="btn" style="font-weight:800">N</div>'
             '<div class="btn" style="font-style:italic;font-family:serif">I</div>'
             '<div class="btn" style="text-decoration:underline">S</div>'
             '<div class="btn" style="flex-direction:column;font-weight:700;line-height:1">A'
             '<span style="width:20px;height:4px;background:#DC2626;margin-top:2px"></span></div></div></div>'
             '<div class="nm">Fonte</div></div>')
    linhas = "".join(f'<path d="M3 {5 + k * 7} H26" stroke="#374151" stroke-width="2.2"/>' for k in range(4))
    paragrafo = ('<div class="gr" style="width:190px"><div class="lin" style="margin-top:4px">'
                 f'<div class="btn"><svg width="28" height="28" viewBox="0 0 29 28">{linhas}</svg></div>'
                 '<div class="btn"><svg width="28" height="28" viewBox="0 0 29 28"><path d="M3 5 H26 M7 12 H22 M3 19 H26 M7 26 H22" '
                 'stroke="#374151" stroke-width="2.2"/></svg></div>'
                 '<div class="btn"><svg width="28" height="28" viewBox="0 0 29 28"><circle cx="5" cy="6" r="2.4" fill="#374151"/>'
                 '<circle cx="5" cy="14" r="2.4" fill="#374151"/><circle cx="5" cy="22" r="2.4" fill="#374151"/>'
                 '<path d="M11 6 H26 M11 14 H26 M11 22 H26" stroke="#374151" stroke-width="2.2"/></svg></div></div>'
                 '<div class="nm">Parágrafo</div></div>')
    estilos = (f'<div class="gr" style="flex:1"><div class="galeria">{galeria}'
               '<div class="setas"><span>▲</span><span>▼</span><span>▾</span></div></div><div class="nm">Estilos</div></div>')
    jan = janela("Página Inicial", colar + fonte + paragrafo + estilos, 1460)
    leg = "".join(
        f'<div class="li"><span class="bd">{i}</span><div><div class="t">{t}</div><div class="s">{s}</div></div></div>'
        for i, (t, s) in enumerate(EST_LEGENDA, start=1))
    ex_linhas = [
        ("tg0", "Título", f'<div class="d-nome" style="font-size:28px">{NOME}</div>'),
        ("tg1", "Título 1", f'<div class="d-h1">{PARTES[0][0]}</div>'),
        ("tgn", "Normal", f'<div class="d-p">{PARTES[0][2]}</div>'),
        ("tg1", "Título 1", f'<div class="d-h1">{PARTES[1][0]}</div>'),
        ("tgn", "Normal", f'<div class="d-p">{PARTES[1][2]}</div>'),
        ("tg2", "Título 2", f'<div class="d-h2">{PARTES[2][0]}</div>'),
        ("tgn", "Normal", f'<div class="d-p">{PARTES[2][2]}</div>'),
    ]
    ex = "".join(f'<div class="lx"><span class="tag {c}">{n}</span><div class="folha" style="min-width:0">{h}</div></div>'
                 for c, n, h in ex_linhas)
    baixo = (f'<div class="baixo"><div class="card shadow legv">{leg}</div>'
             f'<div class="card shadow ex">{ex}</div></div>')
    return page(COMUM_CSS + EST_CSS, jan + baixo)


# ---------------------------------------------------------------- 4. o Painel de Navegação
PAINEL_CSS = """
.corpo2{display:flex;background:#E9EBEE;border-radius:0 0 16px 16px;height:430px;overflow:hidden}
.pn{width:390px;background:#fff;border-right:1px solid #D1D5DB;padding:20px 22px;position:relative}
.pn .cab{display:flex;justify-content:space-between;font-size:20px;font-weight:700;color:#111827}
.pn .busca{margin-top:14px;height:40px;border:1.5px solid #CBD5E1;border-radius:7px;display:flex;align-items:center;
  padding:0 12px;font-size:16px;color:#9CA3AF}
.pn .abas{display:flex;gap:20px;margin-top:16px;font-size:16px;color:#6B7280;border-bottom:1px solid #E5E7EB}
.pn .abas span{padding-bottom:8px}
.pn .abas .on{color:#2B579A;font-weight:700;border-bottom:3px solid #2B579A}
.pn .lista{margin-top:12px;position:relative}
.pn .it{font-size:17px;color:#1F2937;padding:7px 10px;border-radius:6px}
.pn .it.n2{padding-left:38px}
.pn .it.on{background:#DBEAFE;color:#1D4ED8;font-weight:700}
.doc2{flex:1;padding:30px 60px 0}
.doc2 .folha{height:100%;padding:44px 70px;border-radius:4px 4px 0 0}
.chk{display:flex;align-items:center;gap:10px;font-size:16px;color:#374151;padding:4px 8px;border-radius:6px;white-space:nowrap}
.chk i{width:18px;height:18px;border:1.8px solid #6B7280;border-radius:3px;display:inline-flex;align-items:center;justify-content:center;
  font-style:normal;font-size:13px;color:#fff;font-weight:900}
.chk.on{background:#DBEAFE;color:#1D4ED8;font-weight:800}
.chk.on i{background:#2563EB;border-color:#2563EB}
"""

PAINEL_LEGENDA = [
    ("Exibir", "a guia do Painel de Navegação"),
    ("Painel de Navegação", "marque a caixinha: o painel abre à esquerda"),
    ("Os títulos", "só aparece o que tem estilo de título. Clique num deles para ir até lá"),
]


def painel_html():
    def icone_modo(desenho):
        return f'<svg width="34" height="34" viewBox="0 0 34 34">{desenho}</svg>'
    pagina = '<rect x="8" y="3" width="18" height="27" rx="2" fill="#fff" stroke="#374151" stroke-width="2"/>'
    modos = ('<div class="gr" style="width:330px"><div class="lin" style="gap:4px;align-items:flex-start">'
             f'<div class="grande">{icone_modo(pagina)}Modo de<br>Leitura</div>'
             f'<div class="grande on">{icone_modo(pagina + "<path d=\'M12 10 H22 M12 15 H22 M12 20 H19\' stroke=\'#1D4ED8\' stroke-width=\'2\'/>")}Layout de<br>Impressão</div>'
             f'<div class="grande">{icone_modo("<rect x=\'4\' y=\'6\' width=\'26\' height=\'21\' rx=\'2\' fill=\'#fff\' stroke=\'#374151\' stroke-width=\'2\'/>")}Layout<br>da Web</div>'
             '</div><div class="nm">Modos de Exibição</div></div>')
    mostrar = ('<div class="gr" style="width:300px"><div style="display:flex;flex-direction:column;gap:2px">'
               '<div class="chk"><i></i>Régua</div><div class="chk"><i></i>Linhas de Grade</div>'
               '<div class="ctl"><div class="chk on"><i>✓</i>Painel de Navegação</div>'
               '<span class="bd" style="right:-22px;top:-12px">2</span></div>'
               '</div><div class="nm">Mostrar</div></div>')
    zoom = ('<div class="gr" style="width:300px"><div class="lin" style="gap:4px;align-items:flex-start">'
            f'<div class="grande">{icone_modo("<circle cx=\'15\' cy=\'15\' r=\'9\' fill=\'none\' stroke=\'#374151\' stroke-width=\'2.4\'/><path d=\'M22 22 L30 30\' stroke=\'#374151\' stroke-width=\'2.6\'/>")}Zoom</div>'
            f'<div class="grande">{icone_modo("<text x=\'1\' y=\'23\' font-family=\'Inter\' font-size=\'13\' font-weight=\'700\' fill=\'#374151\'>100</text>")}100%</div>'
            f'<div class="grande">{icone_modo(pagina)}Uma<br>Página</div>'
            '</div><div class="nm">Zoom</div></div>')
    faixa = modos + mostrar + zoom + '<div class="gr" style="flex:1"></div>'
    guias = ""
    for g in GUIAS:
        cls = "g arq" if g == "Arquivo" else ("g on" if g == "Exibir" else "g")
        b = bd(1) if g == "Exibir" else ""
        guias += f'<span class="{cls}">{g}{b}</span>'
    itens = [("Vendas", 1, True), ("Produtos mais vendidos", 1, False), ("Pães", 2, False), ("Doces e bolos", 2, False),
             ("Equipe", 1, False), ("Metas para 2027", 1, False)]
    lista = "".join(f'<div class="it{" n2" if nv == 2 else ""}{" on" if on else ""}">{"◢ " if n == "Produtos mais vendidos" else ""}{n}</div>'
                    for n, nv, on in itens)
    pn = ('<div class="pn"><div class="cab"><span>Navegação</span><span style="color:#6B7280">×</span></div>'
          '<div class="busca">Pesquisar no documento</div>'
          '<div class="abas"><span class="on">Títulos</span><span>Páginas</span><span>Resultados</span></div>'
          f'<div class="lista">{bd(3, "right:-6px;top:-14px")}{lista}</div></div>')
    doc = f'<div class="doc2"><div class="folha">{partes_html(PARTES[:3])}</div></div>'
    jan = (f'<div class="card shadow jan" style="width:1460px"><div class="tit">Relatório - Word</div>'
           f'<div class="guias">{guias}</div><div class="faixa" style="border-radius:0">{faixa}</div>'
           f'<div class="corpo2">{pn}{doc}</div></div>')
    return page(COMUM_CSS + PAINEL_CSS, jan + legenda(PAINEL_LEGENDA, 3))


# ---------------------------------------------------------------- 5. a quebra de página
QUEBRA_CSS = """
.qcena{display:flex;gap:46px;justify-content:center;align-items:flex-start}
.esq5{display:flex;flex-direction:column;align-items:center}
.ou{display:flex;align-items:center;gap:6px;margin-top:30px;font-size:19px;color:#4B5563}
.ou b{margin-right:10px;font-weight:600}
.minis{display:flex;gap:26px}
.mini{width:330px;height:452px;padding:40px 28px 30px 44px}
.mini .d-nome{font-size:24px}
.mini .d-h1{font-size:19px}
.mini .d-h2{font-size:16px}
.mini .d-p{font-size:13.5px}
"""

QUEBRA_LEGENDA = [
    ("Clique no fim", "da última linha que fica na página de cima"),
    ("Inserir", "a guia da Quebra de Página"),
    ("Quebra de Página", "o que vem depois passa para a página seguinte"),
]


def quebra_html():
    def ic(desenho, w=30, h=30):
        return f'<svg width="{w}" height="{h}" viewBox="0 0 30 30">{desenho}</svg>'
    folha_ic = '<rect x="7" y="3" width="16" height="24" rx="2" fill="#fff" stroke="#374151" stroke-width="2"/>'
    paginas = ('<div class="gr" style="width:280px"><div style="display:flex;flex-direction:column;gap:2px">'
               f'<div class="pq">{ic(folha_ic + "<path d=\'M10 8 H20\' stroke=\'#2563EB\' stroke-width=\'3\'/>")}Folha de Rosto ▾</div>'
               f'<div class="pq">{ic(folha_ic)}Página em Branco</div>'
               f'<div class="ctl"><div class="pq on">{ic(folha_ic + "<path d=\'M3 15 H27\' stroke=\'#1D4ED8\' stroke-width=\'2.4\' stroke-dasharray=\'3 3\'/>")}Quebra de Página</div>'
               '<span class="bd" style="right:-22px;top:-10px">3</span></div>'
               '</div><div class="nm">Páginas</div></div>')
    tabela = ('<div class="gr" style="width:110px"><div class="grande">'
              + ic('<rect x="3" y="5" width="24" height="20" rx="2" fill="#fff" stroke="#374151" stroke-width="2"/>'
                   '<path d="M3 12 H27 M3 18 H27 M11 5 V25 M19 5 V25" stroke="#374151" stroke-width="1.6"/>', 38, 38)
              + 'Tabela</div><div class="nm">Tabelas</div></div>')
    ilus = ('<div class="gr" style="width:200px"><div class="lin" style="gap:2px;align-items:flex-start">'
            '<div class="grande">' + ic('<rect x="3" y="5" width="24" height="20" rx="2" fill="#fff" stroke="#374151" stroke-width="2"/>'
                                        '<path d="M5 23 L13 14 L19 20 L22 17 L26 22" stroke="#16A34A" stroke-width="2" fill="none"/>', 38, 38)
            + 'Imagens</div><div class="grande">' + ic('<circle cx="11" cy="12" r="7" fill="#fff" stroke="#374151" stroke-width="2"/>'
                                                       '<rect x="13" y="14" width="13" height="12" fill="#fff" stroke="#374151" stroke-width="2"/>', 38, 38)
            + 'Formas</div></div><div class="nm">Ilustrações</div></div>')
    jan = janela("Inserir", paginas + tabela + ilus, 700, badge_guia=2, lista=GUIAS[:6])
    ou = ('<div class="ou"><b>ou, no teclado:</b><span class="tecla">Ctrl</span><span class="mais">+</span>'
          '<span class="tecla">Enter</span></div>')
    p1 = ('<div><div class="card shadow folha mini">'
          f'<div style="position:relative">{bd(1, "right:-26px;bottom:-30px")}'
          f'<div class="d-nome">{NOME}<span class="cursor"></span></div></div>'
          '</div><div class="cap">Página 1</div></div>')
    p2 = (f'<div><div class="card shadow folha mini">{partes_html(PARTES[:4])}</div>'
          '<div class="cap">Página 2</div></div>')
    corpo = (f'<div class="qcena"><div class="esq5">{jan}{ou}</div><div class="minis">{p1}{p2}</div></div>')
    nota = ('<div class="nota">Não aperte <b>Enter</b> várias vezes para pular de página: se o texto de cima mudar, '
            'tudo desce junto e a página sai do lugar.</div>')
    return page(COMUM_CSS + QUEBRA_CSS, corpo + legenda(QUEBRA_LEGENDA, 3) + nota)


# ---------------------------------------------------------------- 6. inserir o sumário
SUM_CSS = """
.scena{display:flex;gap:44px;justify-content:center;align-items:flex-start}
.esq6{position:relative;width:830px;height:720px}
.gal{position:absolute;left:22px;top:250px;width:540px;background:#fff;border:1.5px solid #CBD5E1;border-radius:12px;
  box-shadow:0 18px 36px rgba(15,23,42,.2);padding:8px;z-index:7}
.gal .sec{font-size:15px;font-weight:700;color:#374151;background:#F3F4F6;padding:8px 12px;border-radius:6px}
.gal .op6{padding:10px 12px 12px;border-radius:8px;position:relative;margin-top:6px}
.gal .op6.on{background:#DBEAFE;box-shadow:inset 0 0 0 2px #60A5FA}
.gal .op6 .nm6{font-size:17px;color:#111827;font-weight:600}
.gal .op6.on .nm6{color:#1D4ED8;font-weight:800}
.gal .op6 > .bd{position:absolute;right:-18px;top:-16px}
.prev{margin-top:8px;background:#fff;border:1px solid #E5E7EB;border-radius:4px;padding:10px 14px;font-family:'Carlito',sans-serif}
.prev .pt6{font-size:16px;color:#0F4761;margin-bottom:4px}
.prev .se{font-size:13px;margin:3px 0}
.gal .mi6{font-size:16px;color:#374151;padding:9px 12px;border-top:1px solid #F3F4F6}
.res{width:586px;height:720px;padding:54px 44px 40px 60px}
"""

SUM_LEGENDA = [
    ("Referências", "a guia do sumário"),
    ("Sumário", "o botão abre os modelos prontos"),
    ("Sumário Automático 1", "o Word escreve Sumário e lista os títulos, com a página de cada um"),
]


def sumario_html():
    def ic(desenho, w=40, h=40):
        return f'<svg width="{w}" height="{h}" viewBox="0 0 30 30">{desenho}</svg>'
    icone = ic('<rect x="4" y="3" width="22" height="25" rx="2" fill="#fff" stroke="#374151" stroke-width="2"/>'
               '<path d="M8 9 H18 M8 14 H18 M11 19 H18" stroke="#374151" stroke-width="2"/>'
               '<path d="M20 9 H22 M20 14 H22 M20 19 H22" stroke="#2563EB" stroke-width="2"/>', 44, 44)
    grupo = ('<div class="gr" style="width:330px"><div class="lin" style="align-items:flex-start;gap:6px">'
             f'<div class="ctl"><div class="grande on" style="padding:6px 12px">{icone}Sumário ▾</div>'
             '<span class="bd" style="right:-16px;top:-14px">2</span></div>'
             '<div style="display:flex;flex-direction:column;gap:4px;margin-top:2px">'
             '<div class="pq">Adicionar Texto ▾</div><div class="pq">Atualizar Sumário</div></div>'
             '</div><div class="nm">Sumário</div></div>')
    notas = ('<div class="gr" style="width:190px"><div class="grande">'
             + ic('<rect x="5" y="3" width="20" height="25" rx="2" fill="#fff" stroke="#374151" stroke-width="2"/>'
                  '<path d="M9 21 H21" stroke="#374151" stroke-width="2"/><text x="9" y="17" font-family="Inter" font-size="9" '
                  'font-weight="700" fill="#2563EB">AB¹</text>')
             + 'Inserir Nota<br>de Rodapé</div><div class="nm">Notas de Rodapé</div></div>')
    pesquisa = ('<div class="gr" style="flex:1"><div class="grande">'
                + ic('<circle cx="13" cy="13" r="8" fill="none" stroke="#374151" stroke-width="2.4"/>'
                     '<path d="M19 19 L27 27" stroke="#374151" stroke-width="2.6"/>')
                + 'Pesquisar</div><div class="nm">Pesquisa</div></div>')
    jan = janela("Referências", grupo + notas + pesquisa, 830, badge_guia=1)
    previa = ('<div class="prev"><div class="pt6">{t}</div>'
              '<div class="se"><span>Título 1</span><span class="pt"></span><span>1</span></div>'
              '<div class="se n2"><span>Título 2</span><span class="pt"></span><span>1</span></div>'
              '<div class="se" style="padding-left:40px"><span>Título 3</span><span class="pt"></span><span>1</span></div></div>')
    gal = ('<div class="gal"><div class="sec">Interno</div>'
           f'<div class="op6 on"><div class="nm6">Sumário Automático 1</div>{previa.format(t="Sumário")}<span class="bd">3</span></div>'
           f'<div class="op6"><div class="nm6">Sumário Automático 2</div>{previa.format(t="Índice")}</div>'
           '<div class="op6"><div class="nm6">Sumário Manual</div></div>'
           '<div class="mi6">Sumário Personalizado...</div><div class="mi6">Remover Sumário</div></div>')
    res = ('<div><div class="card shadow folha res">'
           f'<div class="d-nome">{NOME}</div>'
           f'<div style="margin-top:36px"><div class="d-sum-t">Sumário</div>{sumario(PARTES)}</div>'
           '</div><div class="cap">O sumário pronto, na página 1</div></div>')
    corpo = f'<div class="scena"><div class="esq6">{jan}{gal}</div>{res}</div>'
    return page(COMUM_CSS + SUM_CSS, corpo + legenda(SUM_LEGENDA, 3))


# ---------------------------------------------------------------- 7. atualizar o sumário
ATU_CSS = """
.tres{display:flex;gap:40px;justify-content:center;align-items:stretch}
.c7{width:460px;padding:26px 28px 28px;display:flex;flex-direction:column}
.c7 .ct{font-size:22px;font-weight:800;color:#111827}
.c7 .cs{font-size:17px;color:#6B7280;margin-top:4px;line-height:1.35}
.cc{margin-top:54px;border:1.5px dashed #9CA3AF;border-radius:4px;padding:14px 12px 10px;position:relative;font-family:'Carlito',sans-serif}
.aba{position:absolute;left:-1px;top:-36px;display:flex;gap:4px}
.aba > span{height:34px;border:1.5px solid #9CA3AF;border-bottom:none;border-radius:6px 6px 0 0;background:#F3F4F6;
  display:flex;align-items:center;padding:0 10px;font-family:'Inter',sans-serif;font-size:15px;color:#374151;gap:6px}
.aba .on{background:#DBEAFE;color:#1D4ED8;font-weight:800;border-color:#60A5FA;position:relative}
.aba .on > .bd{position:absolute;right:-22px;top:-20px}
.dlg{width:460px;padding:0;overflow:hidden;display:flex;flex-direction:column}
.dlg .bar{display:flex;justify-content:space-between;align-items:center;padding:14px 18px;font-size:18px;font-weight:700;
  color:#111827;border-bottom:1px solid #E5E7EB}
.dlg .bar span{color:#6B7280;font-weight:400}
.dlg .txt{padding:22px 24px 6px;font-size:17px;color:#374151;line-height:1.4}
.rad{display:flex;align-items:center;gap:12px;padding:10px 24px;font-size:17px;color:#374151;position:relative}
.rad i{width:20px;height:20px;border-radius:50%;border:2px solid #6B7280;flex:none;display:inline-flex;align-items:center;justify-content:center}
.rad.on{color:#1D4ED8;font-weight:800}
.rad.on i{border-color:#2563EB}
.rad.on i:after{content:"";width:10px;height:10px;border-radius:50%;background:#2563EB}
.rad.on > .bd{position:absolute;right:16px;top:2px}
.bts{display:flex;justify-content:flex-end;gap:12px;padding:18px 24px 24px;margin-top:auto}
.bt{min-width:110px;height:42px;border-radius:7px;border:1.5px solid #CBD5E1;display:flex;align-items:center;justify-content:center;
  font-size:17px;color:#374151;background:#fff;position:relative}
.bt.pri{background:#2563EB;border-color:#2563EB;color:#fff;font-weight:700}
.bt.pri > .bd{position:absolute;right:-16px;top:-20px}
.obs{margin-top:16px;font-size:16px;color:#B91C1C;font-weight:600;line-height:1.35}
.obs.ok{color:#15803D}
"""

ATU_LEGENDA = [
    ("Atualizar Sumário", "clique dentro do sumário: o botão aparece no alto dele"),
    ("Atualizar o índice inteiro", "vale para título com nome novo e para página nova"),
    ("OK", "o sumário fica igual ao texto"),
]


def atualizar_html():
    doc_ic = ('<svg width="16" height="18" viewBox="0 0 16 18"><rect x="2" y="1" width="12" height="16" rx="1.5" fill="#fff" '
              'stroke="#374151" stroke-width="1.6"/><path d="M5 6 H11 M5 9 H11 M5 12 H9" stroke="#374151" stroke-width="1.4"/></svg>')
    antes = ('<div class="card shadow c7"><div class="ct">Antes</div>'
             '<div class="cs">No texto, a última parte passou a se chamar Planos para 2027.</div>'
             f'<div class="cc"><div class="aba"><span>{doc_ic}▾</span><span class="on">Atualizar Sumário...{bd(1)}</span></div>'
             f'<div class="d-sum-t">Sumário</div>{sumario(PARTES, marca={"Metas para 2027": "velho"})}</div>'
             '<div class="obs">O sumário ainda mostra o nome antigo.</div></div>')
    dlg = ('<div class="card shadow dlg"><div class="bar">Atualizar sumário<span>? ×</span></div>'
           '<div class="txt">O Word está atualizando o sumário. Selecione uma das seguintes opções:</div>'
           '<div class="rad"><i></i>Atualizar apenas os números de página</div>'
           f'<div class="rad on"><i></i>Atualizar o índice inteiro{bd(2)}</div>'
           f'<div class="bts"><div class="bt pri">OK{bd(3)}</div><div class="bt">Cancelar</div></div></div>')
    depois = ('<div class="card shadow c7"><div class="ct">Depois</div>'
              '<div class="cs">O Word leu os títulos de novo.</div>'
              f'<div class="cc" style="margin-top:40px"><div class="d-sum-t">Sumário</div>'
              f'{sumario(PARTES_FINAL, marca={"Planos para 2027": "novo"})}</div>'
              '<div class="obs ok">Agora o sumário mostra Planos para 2027.</div></div>')
    return page(COMUM_CSS + ATU_CSS, f'<div class="tres">{antes}{dlg}{depois}</div>' + legenda(ATU_LEGENDA, 3))


PAGINAS = {
    "relatorio-pronto": relatorio_html,
    "copiar-e-colar": copiar_html,
    "estilos": estilos_html,
    "painel-de-navegacao": painel_html,
    "quebra-de-pagina": quebra_html,
    "sumario": sumario_html,
    "atualizar-sumario": atualizar_html,
}

if __name__ == "__main__":
    render(PAGINAS, OUT, sys.argv[1:])
