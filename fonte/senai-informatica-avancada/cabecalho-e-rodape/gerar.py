"""Imagens do artigo "Cabeçalho, rodapé e número de página" e da prática do relatório da padaria (curso do SENAI).

Usa o mesmo relatório e o mesmo jeito de desenhar a tela do Word do conjunto estilos-e-sumario.
"""
import importlib.util
import pathlib
import sys

AQUI = pathlib.Path(__file__).parent
sys.path.insert(0, str(AQUI.parents[1]))
from estilo import page, render  # noqa: E402

_spec = importlib.util.spec_from_file_location("es", AQUI.parent / "estilos-e-sumario" / "gerar.py")
es = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(es)

OUT = AQUI / "saida"
CAB_TEXTO = "Padaria Pão Quente"

CR_CSS = es.COMUM_CSS + """
.zona{position:absolute;left:0;right:0;font-family:'Carlito',sans-serif;font-size:15.5px;color:#111}
.zona.cab{top:0;height:76px;padding:34px 44px 0 80px}
.zona.rod{bottom:0;height:70px;padding:18px 44px 0 80px;text-align:center}
.zona.ed.cab{border-bottom:2px dashed #2563EB}
.zona.ed.rod{border-top:2px dashed #2563EB}
.etq{position:absolute;left:10px;font-family:'Inter',sans-serif;font-size:13px;font-weight:700;color:#fff;background:#2563EB;
  padding:3px 9px;border-radius:4px}
.zona.cab .etq{bottom:-26px}
.zona.rod .etq{top:-26px}
.apagado{opacity:.35}
.cena{display:flex;gap:34px;justify-content:center;align-items:flex-start}
.leg1{width:400px;padding:30px 28px}
.leg1 .li + .li{margin-top:24px}
.leg1 .fim{margin-top:26px;padding-top:20px;border-top:1px solid #E5E7EB;font-size:17px;color:#374151;line-height:1.4}
.menu{position:absolute;background:#fff;border:1.5px solid #CBD5E1;border-radius:12px;box-shadow:0 18px 36px rgba(15,23,42,.2);
  padding:8px;z-index:7}
.menu .sec{font-size:15px;font-weight:700;color:#374151;background:#F3F4F6;padding:8px 12px;border-radius:6px}
.menu .mi{font-size:16.5px;color:#374151;padding:9px 12px;border-radius:7px;display:flex;justify-content:space-between;
  align-items:center;position:relative}
.menu .mi.on{background:#DBEAFE;color:#1D4ED8;font-weight:800;box-shadow:inset 0 0 0 2px #60A5FA}
.menu .mi > .bd{position:absolute;right:-18px;top:-14px}
.menu .sep{border-top:1px solid #E5E7EB;margin:6px 4px}
.op{padding:10px 12px 12px;border-radius:8px;position:relative;margin-top:6px}
.op.on{background:#DBEAFE;box-shadow:inset 0 0 0 2px #60A5FA}
.op .nm{font-size:16.5px;color:#111827;font-weight:600}
.op.on .nm{color:#1D4ED8;font-weight:800}
.op > .bd{position:absolute;right:-18px;top:-14px}
.prev{margin-top:8px;background:#fff;border:1px solid #E5E7EB;border-radius:4px;height:46px;position:relative;
  font-family:'Carlito',sans-serif;font-size:13px;color:#6B7280}
.prev .lt{position:absolute;top:8px}
.prev.rod .lt{top:auto;bottom:8px}
.prev .ln{position:absolute;left:10px;right:10px;border-top:1px dashed #93C5FD}
"""


def bd(n, estilo=""):
    return es.bd(n, estilo)


def pagina(conteudo, largura=520, altura=800, cab=None, rod=None, editando=None, extra_style=""):
    """Uma folha. cab e rod são o HTML do cabeçalho e do rodapé; editando = 'cab' ou 'rod' desenha a faixa aberta."""
    zonas = ""
    if cab is not None:
        ed = " ed" if editando == "cab" else ""
        etq = '<span class="etq">Cabeçalho</span>' if editando == "cab" else ""
        zonas += f'<div class="zona cab{ed}">{etq}{cab}</div>'
    if rod is not None:
        ed = " ed" if editando == "rod" else ""
        etq = '<span class="etq">Rodapé</span>' if editando == "rod" else ""
        zonas += f'<div class="zona rod{ed}">{etq}{rod}</div>'
    return (f'<div class="card shadow folha" style="width:{largura}px;height:{altura}px;padding:100px 44px 80px 80px;'
            f'{extra_style}">{zonas}{conteudo}</div>')


def p1_html():
    return (f'<div class="d-nome">{es.NOME}</div>'
            f'<div style="margin-top:36px"><div class="d-sum-t">Sumário</div>{es.sumario(es.PARTES_FINAL)}</div>')


# ---------------------------------------------------------------- 1. o que é cabeçalho e rodapé
CONCEITO_LEG = [
    ("Cabeçalho", "a faixa no alto da página"),
    ("Rodapé", "a faixa no pé da página"),
    ("Número da página", "o Word conta as páginas sozinho"),
]


def conceito_html():
    folha = pagina(es.partes_html(es.PARTES_FINAL[:5]),
                   cab=f'{bd(1, "left:18px;top:24px")}<span style="position:relative">{CAB_TEXTO}</span>',
                   rod=f'<span style="position:relative">2{bd(3, "left:26px;top:-10px")}</span>{bd(2, "left:18px;top:6px")}',
                   editando=None)
    # a faixa do cabeçalho e a do rodapé desenhadas com uma linha fina, para mostrar onde ficam
    folha = folha.replace('class="zona cab"', 'class="zona cab" style="border-bottom:2px dashed #93C5FD"')
    folha = folha.replace('class="zona rod"', 'class="zona rod" style="border-top:2px dashed #93C5FD"')
    leg = "".join(
        f'<div class="li"><span class="bd">{i}</span><div><div class="t">{t}</div><div class="s">{s}</div></div></div>'
        for i, (t, s) in enumerate(CONCEITO_LEG, start=1))
    leg += ('<div class="fim">O que você põe no cabeçalho e no rodapé aparece <b>em todas as páginas</b>, '
            'sem precisar digitar de novo.</div>')
    return page(CR_CSS, f'<div class="cena">{folha}<div class="card shadow leg1">{leg}</div></div>')


# ---------------------------------------------------------------- 2. pôr o cabeçalho
CAB_LEG = [
    ("Inserir", "a guia do cabeçalho"),
    ("Cabeçalho", "o botão abre os modelos"),
    ("Em branco", "o primeiro da lista"),
    ("Digite", "o texto, no lugar de [Digite aqui]"),
]


def grupo_cab(on=None, badge=None):
    def ic(desenho):
        return f'<svg width="30" height="30" viewBox="0 0 30 30">{desenho}</svg>'
    folha_ic = '<rect x="6" y="3" width="18" height="24" rx="2" fill="#fff" stroke="#374151" stroke-width="2"/>'
    itens = [
        ("Cabeçalho", folha_ic + '<rect x="9" y="6" width="12" height="4" fill="#2563EB"/>'),
        ("Rodapé", folha_ic + '<rect x="9" y="20" width="12" height="4" fill="#2563EB"/>'),
        ("Número de Página", folha_ic + '<text x="12" y="24" font-family="Inter" font-size="8" font-weight="800" fill="#2563EB">#</text>'),
    ]
    linhas = ""
    for nome, desenho in itens:
        cls = "pq on" if nome == on else "pq"
        b = f'<span class="bd" style="right:-22px;top:-12px">{badge}</span>' if (nome == on and badge) else ""
        linhas += f'<div class="ctl"><div class="{cls}">{ic(desenho)}{nome} ▾</div>{b}</div>'
    return (f'<div class="gr" style="width:270px"><div style="display:flex;flex-direction:column;gap:2px">{linhas}</div>'
            '<div class="nm">Cabeçalho e Rodapé</div></div>')


def grupos_inserir_antes():
    def ic(desenho, w=36):
        return f'<svg width="{w}" height="{w}" viewBox="0 0 30 30">{desenho}</svg>'
    folha_ic = '<rect x="7" y="3" width="16" height="24" rx="2" fill="#fff" stroke="#374151" stroke-width="2"/>'
    paginas = ('<div class="gr" style="width:120px"><div class="grande">'
               + ic(folha_ic + '<path d="M3 15 H27" stroke="#374151" stroke-width="2" stroke-dasharray="3 3"/>')
               + 'Quebra de<br>Página</div><div class="nm">Páginas</div></div>')
    tabela = ('<div class="gr" style="width:110px"><div class="grande">'
              + ic('<rect x="3" y="5" width="24" height="20" rx="2" fill="#fff" stroke="#374151" stroke-width="2"/>'
                   '<path d="M3 12 H27 M3 18 H27 M11 5 V25 M19 5 V25" stroke="#374151" stroke-width="1.6"/>')
              + 'Tabela</div><div class="nm">Tabelas</div></div>')
    return paginas + tabela


def cabecalho_html():
    faixa = grupos_inserir_antes() + grupo_cab("Cabeçalho", 2) + '<div class="gr" style="flex:1"></div>'
    jan = es.janela("Inserir", faixa, 830, badge_guia=1)
    prev_cab = '<div class="prev"><span class="lt" style="left:10px">[Digite aqui]</span><span class="ln" style="top:30px"></span></div>'
    prev_tres = ('<div class="prev"><span class="lt" style="left:10px">[Digite aqui]</span>'
                 '<span class="lt" style="left:50%;transform:translateX(-50%)">[Digite aqui]</span>'
                 '<span class="lt" style="right:10px">[Digite aqui]</span><span class="ln" style="top:30px"></span></div>')
    menu = ('<div class="menu" style="left:260px;top:262px;width:470px"><div class="sec">Interno</div>'
            f'<div class="op on"><div class="nm">Em branco</div>{prev_cab}<span class="bd">3</span></div>'
            f'<div class="op"><div class="nm">Em branco (Três Colunas)</div>{prev_tres}</div>'
            '<div class="sep"></div><div class="mi">Editar Cabeçalho</div><div class="mi">Remover Cabeçalho</div></div>')
    esq = f'<div style="position:relative;width:830px;height:690px">{jan}{menu}</div>'
    folha = pagina(f'<div class="apagado">{es.partes_html(es.PARTES_FINAL[:3])}</div>', largura=560, altura=690,
                   cab=(f'<span style="position:relative">{CAB_TEXTO}<span class="cursor"></span>'
                        f'{bd(4, "right:-56px;top:-10px")}</span>'),
                   editando="cab")
    corpo = f'<div class="cena">{esq}<div>{folha}<div class="cap">O cabeçalho aberto, com o texto digitado</div></div></div>'
    return page(CR_CSS, corpo + es.legenda(CAB_LEG, 4))


# ---------------------------------------------------------------- 3. o número da página
NUM_LEG = [
    ("Número de Página", "na guia Inserir"),
    ("Fim da Página", "o número fica no rodapé, embaixo"),
    ("Número sem Formatação 2", "o número no meio da linha"),
]


def numero_html():
    faixa = grupos_inserir_antes() + grupo_cab("Número de Página", 1) + '<div class="gr" style="flex:1"></div>'
    jan = es.janela("Inserir", faixa, 760)
    menu1 = ('<div class="menu" style="left:250px;top:262px;width:330px">'
             '<div class="mi">Início da Página<span>›</span></div>'
             '<div class="mi on">Fim da Página<span>›</span><span class="bd">2</span></div>'
             '<div class="mi">Margens da Página<span>›</span></div>'
             '<div class="mi">Posição Atual<span>›</span></div><div class="sep"></div>'
             '<div class="mi">Formatar Números de Página...</div><div class="mi">Remover Números de Página</div></div>')

    def prev(pos):
        lugar = {"esq": "left:12px", "meio": "left:50%;transform:translateX(-50%)", "dir": "right:12px"}[pos]
        return (f'<div class="prev rod"><span class="ln" style="top:14px"></span>'
                f'<span class="lt" style="{lugar};font-weight:700;color:#111">1</span></div>')
    menu2 = ('<div class="menu" style="left:566px;top:322px;width:340px"><div class="sec">Simples</div>'
             f'<div class="op"><div class="nm">Número sem Formatação 1</div>{prev("esq")}</div>'
             f'<div class="op on"><div class="nm">Número sem Formatação 2</div>{prev("meio")}<span class="bd">3</span></div>'
             f'<div class="op"><div class="nm">Número sem Formatação 3</div>{prev("dir")}</div></div>')
    esq = f'<div style="position:relative;width:910px;height:690px">{jan}{menu1}{menu2}</div>'
    folha = pagina(f'<div class="apagado">{es.partes_html(es.PARTES_FINAL[2:6], primeira_sem_margem=True)}</div>',
                   largura=480, altura=690, rod='2', editando="rod",
                   extra_style="padding-top:40px")
    corpo = f'<div class="cena">{esq}<div>{folha}<div class="cap">O número no rodapé da página 2</div></div></div>'
    nota = ('<div class="nota">Se o rodapé já tiver um texto, o número escolhido nessa lista fica <b>no lugar dele</b>. '
            'Por isso, no relatório, o texto vai no cabeçalho e o número vai no rodapé.</div>')
    return page(CR_CSS, corpo + es.legenda(NUM_LEG, 3) + nota)


# ---------------------------------------------------------------- 4. primeira página diferente e fechar
OPC_LEG = [
    ("Cabeçalho e Rodapé", "a guia aparece quando o cabeçalho ou o rodapé está aberto"),
    ("Primeira Página Diferente", "a página 1 fica sem cabeçalho e sem número"),
    ("Fechar Cabeçalho e Rodapé", "volta para o texto do documento"),
]


def opcoes_html():
    def ic(desenho, w=30):
        return f'<svg width="{w}" height="{w}" viewBox="0 0 30 30">{desenho}</svg>'
    folha_ic = '<rect x="6" y="3" width="18" height="24" rx="2" fill="#fff" stroke="#374151" stroke-width="2"/>'
    cr = ('<div class="gr" style="width:250px"><div style="display:flex;flex-direction:column;gap:2px">'
          f'<div class="pq">{ic(folha_ic + "<rect x=9 y=6 width=12 height=4 fill=#2563EB />")}Cabeçalho ▾</div>'
          f'<div class="pq">{ic(folha_ic + "<rect x=9 y=20 width=12 height=4 fill=#2563EB />")}Rodapé ▾</div>'
          f'<div class="pq">{ic(folha_ic)}Número de Página ▾</div>'
          '</div><div class="nm">Cabeçalho e Rodapé</div></div>')
    nav = ('<div class="gr" style="width:230px"><div style="display:flex;flex-direction:column;gap:2px">'
           '<div class="pq">Ir para Cabeçalho</div><div class="pq">Ir para Rodapé</div></div>'
           '<div class="nm">Navegação</div></div>')
    opc = ('<div class="gr" style="width:420px"><div style="display:flex;flex-direction:column;gap:2px">'
           '<div class="ctl" style="align-self:flex-start"><div class="chk on"><i>✓</i>Primeira Página Diferente</div>'
           '<span class="bd" style="right:-44px;top:-8px">2</span></div>'
           '<div class="chk"><i></i>Páginas Pares e Ímpares Diferentes</div>'
           '<div class="chk"><i style="background:#6B7280;border-color:#6B7280">✓</i>Mostrar Texto do Documento</div>'
           '</div><div class="nm">Opções</div></div>')
    fechar = ('<div class="gr" style="width:170px"><div class="ctl" style="align-self:center">'
              '<div class="grande on" style="padding:8px 14px">'
              + ic('<rect x="3" y="3" width="24" height="24" rx="4" fill="#DC2626"/>'
                   '<path d="M10 10 L20 20 M20 10 L10 20" stroke="#fff" stroke-width="3" stroke-linecap="round"/>', 40)
              + 'Fechar Cabeçalho<br>e Rodapé</div><span class="bd" style="right:-18px;top:-14px">3</span></div>'
              '<div class="nm">Fechar</div></div>')
    guias = es.GUIAS + ["Cabeçalho e Rodapé"]
    jan = es.janela("Cabeçalho e Rodapé", cr + nav + opc + fechar + '<div class="gr" style="flex:1"></div>', 1460,
                    badge_guia=1, lista=guias)
    jan = jan.replace('<span class="g on">Cabeçalho e Rodapé',
                      '<span class="g on" style="background:#DBEAFE;border-radius:7px 7px 0 0">Cabeçalho e Rodapé')
    return page(CR_CSS + ".chk{display:flex;align-items:center;gap:10px;font-size:16px;color:#374151;padding:4px 8px;"
                "border-radius:6px;white-space:nowrap}.chk i{width:18px;height:18px;border:1.8px solid #6B7280;"
                "border-radius:3px;display:inline-flex;align-items:center;justify-content:center;font-style:normal;"
                "font-size:13px;color:#fff;font-weight:900}.chk.on{background:#DBEAFE;color:#1D4ED8;font-weight:800}"
                ".chk.on i{background:#2563EB;border-color:#2563EB}",
                jan + es.legenda(OPC_LEG, 3))


# ---------------------------------------------------------------- 5. o relatório com cabeçalho e número
MOD_LEG = [
    ("Página 1", "sem cabeçalho e sem número, com a Primeira Página Diferente"),
    ("Cabeçalho", "Padaria Pão Quente, da página 2 em diante"),
    ("Número da página", "no meio, embaixo"),
]


def modelo_html():
    p1 = (f'<div>{pagina(p1_html(), cab="", rod="")}<div class="cap">Página 1</div></div>')
    p1 = p1.replace('class="card shadow folha"', 'class="card shadow folha" data-p="1"', 1)
    p1 = p1.replace('<div class="d-nome">', f'{bd(1, "right:-19px;top:-19px")}<div class="d-nome">', 1)
    cab2 = bd(2, "left:18px;top:24px") + f'<span>{CAB_TEXTO}</span>'
    rod2 = '<span style="position:relative">2' + bd(3, "left:26px;top:-10px") + '</span>'
    p2 = (f'<div>{pagina(es.partes_html(es.PARTES_FINAL), cab=cab2, rod=rod2)}'
          '<div class="cap">Página 2</div></div>')
    leg = "".join(
        f'<div class="li"><span class="bd">{i}</span><div><div class="t">{t}</div><div class="s">{s}</div></div></div>'
        for i, (t, s) in enumerate(MOD_LEG, start=1))
    return page(CR_CSS, f'<div class="cena">{p1}{p2}<div class="card shadow leg1">{leg}</div></div>')


PAGINAS = {
    "cabecalho-e-rodape": conceito_html,
    "inserir-cabecalho": cabecalho_html,
    "numero-de-pagina": numero_html,
    "primeira-pagina-diferente": opcoes_html,
    "relatorio-com-cabecalho": modelo_html,
}

if __name__ == "__main__":
    render(PAGINAS, OUT, sys.argv[1:])
