"""Imagens do artigo "Formatação de texto e de parágrafo" (curso do SENAI).

Os alinhamentos e o salvar em PDF usam as imagens do conjunto oficio-no-word.
As letras de amostra: Carlito no lugar da Calibri, Liberation Sans no lugar da Arial
e Liberation Serif no lugar da Times New Roman (as medidas são as mesmas).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parents[2]))
from estilo import page, render  # noqa: E402

OUT = pathlib.Path(__file__).parent / "saida"

COMUM_CSS = """
.duas{display:flex;gap:44px;justify-content:center;align-items:stretch}
.tres{display:flex;gap:36px;justify-content:center;align-items:stretch}
.cartao{padding:28px 30px 28px;display:flex;flex-direction:column}
.ct{font-size:27px;font-weight:800;color:#111827;letter-spacing:-.2px}
.cs{font-size:18px;color:#6B7280;margin-top:4px;line-height:1.35}
.cab{display:flex;align-items:center;gap:16px}
.btn{width:52px;height:48px;border:1.5px solid #E5E7EB;border-radius:7px;background:#fff;display:flex;
  align-items:center;justify-content:center;font-size:23px;color:#111827;flex:none}
.btn.on{background:#DBEAFE;border-color:#93C5FD}
.papel{background:#F8FAFC;border:1.5px solid #E2E8F0;border-radius:10px;padding:16px 18px;
  font-family:'Carlito',sans-serif;font-size:18px;line-height:1.35;color:#111}
.sel{background:#C9DBF5;border-radius:2px}
.leg{font-size:18.5px;color:#4B5563;line-height:1.4;margin-top:18px}
.leg b{color:#111827}
.grupo{display:inline-flex;flex-direction:column;align-items:center;background:#FAFAFA;border:1.5px solid #E5E7EB;
  border-radius:12px;padding:14px 16px 8px;gap:10px}
.grupo .lin{display:flex;gap:8px;align-items:center}
.grupo .nm{font-size:14px;color:#6B7280}
.box{height:42px;border:1.5px solid #CBD5E1;border-radius:7px;background:#fff;display:flex;align-items:center;
  justify-content:space-between;padding:0 10px 0 12px;font-size:18px;color:#111827;gap:8px}
.box i{font-style:normal;color:#6B7280;font-size:12px}
.seta{display:flex;align-items:center;justify-content:center;margin:12px 0}
"""


def icone_alinhar(tipo, w=26, cor="#374151"):
    comp = [w, w * .62, w, w * .62]
    linhas = ""
    for k, c in enumerate(comp):
        if tipo == "just":
            c = w
        x = {"esq": 0, "cen": (w - c) / 2, "dir": w - c, "just": 0}[tipo]
        y = 3 + k * 6
        linhas += (f'<line x1="{x:.1f}" y1="{y}" x2="{x + c:.1f}" y2="{y}" stroke="{cor}" '
                   'stroke-width="2.4" stroke-linecap="round"/>')
    return f'<svg width="{w}" height="24" viewBox="0 0 {w} 24">{linhas}</svg>'


def icone_marcadores(cor="#374151"):
    return ('<svg width="30" height="26" viewBox="0 0 30 26">'
            + "".join(f'<circle cx="4" cy="{5 + k * 8}" r="2.6" fill="{cor}"/>'
                      f'<line x1="11" y1="{5 + k * 8}" x2="28" y2="{5 + k * 8}" stroke="{cor}" stroke-width="2.3"/>'
                      for k in range(3)) + '</svg>')


def icone_numeracao(cor="#374151"):
    return ('<svg width="30" height="26" viewBox="0 0 30 26">'
            + "".join(f'<text x="0" y="{8.5 + k * 8}" font-family="Inter" font-size="8.5" font-weight="700" fill="{cor}">{k + 1}</text>'
                      f'<line x1="11" y1="{5 + k * 8}" x2="28" y2="{5 + k * 8}" stroke="{cor}" stroke-width="2.3"/>'
                      for k in range(3)) + '</svg>')


def icone_espacamento(cor="#374151"):
    return ('<svg width="32" height="26" viewBox="0 0 32 26">'
            '<path d="M5 2 v22 M1.5 6 L5 2 L8.5 6 M1.5 20 L5 24 L8.5 20" fill="none" stroke="#2563EB" stroke-width="2" '
            'stroke-linecap="round" stroke-linejoin="round"/>'
            + "".join(f'<line x1="13" y1="{5 + k * 8}" x2="30" y2="{5 + k * 8}" stroke="{cor}" stroke-width="2.3"/>'
                      for k in range(3)) + '</svg>')


def seta_baixo():
    return ('<div class="seta"><svg width="30" height="34" viewBox="0 0 30 34"><path d="M15 3 v24 M5 18 l10 10 10-10" '
            'fill="none" stroke="#9CA3AF" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/></svg></div>')


def grupo_fonte(letra="Calibri"):
    return ('<div class="grupo"><div class="lin">'
            f'<div class="box" style="width:150px">{letra}<i>▼</i></div><div class="box" style="width:62px">12<i>▼</i></div></div>'
            '<div class="lin"><div class="btn" style="font-weight:800">N</div>'
            '<div class="btn" style="font-style:italic;font-family:serif">I</div>'
            '<div class="btn" style="text-decoration:underline">S</div>'
            '<div class="btn" style="flex-direction:column;font-weight:700;line-height:1">A'
            '<span style="width:22px;height:4px;background:#DC2626;margin-top:2px"></span></div></div>'
            '<div class="nm">Fonte</div></div>')


def grupo_paragrafo():
    return ('<div class="grupo"><div class="lin">'
            f'<div class="btn">{icone_marcadores()}</div><div class="btn">{icone_numeracao()}</div>'
            f'<div class="btn">{icone_espacamento()}</div></div>'
            '<div class="lin">' + "".join(f'<div class="btn">{icone_alinhar(t)}</div>' for t in ("esq", "cen", "dir", "just"))
            + '</div><div class="nm">Parágrafo</div></div>')


# ---------------------------------------------------------------- 1. texto e parágrafo
TP_CSS = """
.tp{width:708px}
.tp .vis{display:flex;justify-content:center;margin:24px 0 6px}
.tp .papel{width:100%}
.cur{display:inline-block;width:2px;height:21px;background:#111;vertical-align:-4px;margin:0 1px}
"""


def texto_paragrafo_html():
    frase = "Nesta semana, o pão francês está em <b>promoção</b> na Padaria Pão Quente."
    texto = (
        '<div class="card shadow cartao tp"><div class="ct">Formatação de texto</div>'
        '<div class="cs">Vale só para o que está selecionado</div>'
        f'<div class="vis">{grupo_fonte()}</div>'
        '<div class="papel">Nesta semana, o pão francês está em <span class="sel">promoção</span> na Padaria Pão Quente.</div>'
        f'{seta_baixo()}<div class="papel">{frase}</div>'
        '<div class="leg">Selecione a palavra e clique em <b>Negrito</b>: <b>só ela muda</b>.</div></div>')
    paragrafo = (
        '<div class="card shadow cartao tp"><div class="ct">Formatação de parágrafo</div>'
        '<div class="cs">Vale para o parágrafo inteiro</div>'
        f'<div class="vis">{grupo_paragrafo()}</div>'
        '<div class="papel">Nesta semana, o pão francês está em pro<span class="cur"></span>moção na Padaria Pão Quente.</div>'
        f'{seta_baixo()}<div class="papel" style="text-align:center">Nesta semana, o pão francês está em promoção na Padaria Pão Quente.</div>'
        '<div class="leg">Clique em qualquer lugar do parágrafo e em <b>Centralizar</b>: <b>o parágrafo todo muda</b>.</div></div>')
    return page(COMUM_CSS + TP_CSS, f'<div class="duas">{texto}{paragrafo}</div>')


# ---------------------------------------------------------------- 2. a letra: nome, tamanho e cor
LETRA_CSS = """
.lt{width:462px}
.lt .papel{margin-top:22px;flex:1}
.amostra{display:flex;align-items:baseline;justify-content:space-between;gap:12px;padding:9px 0;border-bottom:1px solid #E5E7EB}
.amostra:last-child{border-bottom:none}
.amostra span{font-family:'Inter',sans-serif;font-size:15px;color:#6B7280;white-space:nowrap}
.pal{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
.pal i{width:30px;height:30px;border-radius:6px;display:block;border:1px solid rgba(0,0,0,.08)}
"""


def letra_html():
    nomes = [("Calibri", "'Carlito'"), ("Arial", "'Liberation Sans'"), ("Times New Roman", "'Liberation Serif'")]
    nome = (
        '<div class="card shadow cartao lt"><div class="cab"><div class="box" style="width:180px">Calibri<i>▼</i></div></div>'
        '<div class="ct" style="margin-top:18px">Nome da letra</div><div class="cs">Cada letra tem um desenho</div>'
        '<div class="papel">'
        + "".join(f'<div class="amostra"><div style="font-family:{f};font-size:24px">Pão Quente</div><span>{n}</span></div>'
                  for n, f in nomes)
        + '</div></div>')
    tamanhos = [10, 12, 20, 28]
    tamanho = (
        '<div class="card shadow cartao lt"><div class="cab"><div class="box" style="width:76px">12<i>▼</i></div></div>'
        '<div class="ct" style="margin-top:18px">Tamanho</div><div class="cs">Quanto maior o número, maior a letra</div>'
        '<div class="papel">'
        + "".join(f'<div class="amostra"><div style="font-size:{t * 1.45:.0f}px;line-height:1.1">Pão Quente</div><span>{t}</span></div>'
                  for t in tamanhos)
        + '</div></div>')
    cores = ["#000000", "#1F2937", "#DC2626", "#EA580C", "#CA8A04", "#16A34A", "#2563EB", "#7C3AED"]
    cor = (
        '<div class="card shadow cartao lt"><div class="cab"><div class="btn" style="flex-direction:column;font-weight:700;line-height:1">A'
        '<span style="width:22px;height:4px;background:#DC2626;margin-top:2px"></span></div>'
        '<div style="font-size:16px;color:#6B7280">a setinha ao lado abre as cores</div></div>'
        '<div class="ct" style="margin-top:18px">Cor da Fonte</div><div class="cs">Preto no texto; cor só para destacar</div>'
        '<div class="papel"><div class="pal">' + "".join(f'<i style="background:{c}"></i>' for c in cores) + '</div>'
        '<div style="margin-top:16px;font-size:24px;font-weight:700;color:#DC2626">PROMOÇÃO DE NATAL</div>'
        '<div style="margin-top:6px;font-size:18px">Panetone com 20% de desconto até sexta.</div></div></div>')
    return page(COMUM_CSS + LETRA_CSS, f'<div class="tres">{nome}{tamanho}{cor}</div>')


# ---------------------------------------------------------------- 3. negrito, itálico e sublinhado
DEST_CSS = """
.ds{width:462px}
.ds .papel{margin-top:20px;font-size:21px}
.ds .uso{font-size:18px;color:#4B5563;line-height:1.4;margin-top:16px}
"""

DESTAQUES = [
    ("font-weight:800", "N", "Negrito", "Deixa a letra mais grossa",
     '<b>Assunto:</b> Mesas e cadeiras na calçada.', "Para o que é mais importante, como o assunto de um ofício."),
    ("font-style:italic;font-family:serif", "I", "Itálico", "Deixa a letra inclinada",
     'Agora a padaria faz <i>delivery</i>.', "Para palavras de outra língua."),
    ("text-decoration:underline", "S", "Sublinhado", "Passa um traço embaixo",
     'Rua das <u>Palmeiras</u>, 80', "Use pouco: na tela, texto sublinhado parece link."),
]


def destaques_html():
    cards = "".join(
        f'<div class="card shadow cartao ds"><div class="cab"><div class="btn" style="{estilo}">{letra}</div>'
        f'<div><div class="ct">{nome}</div><div class="cs" style="margin-top:0">{sub}</div></div></div>'
        f'<div class="papel">{exemplo}</div><div class="uso">{uso}</div></div>'
        for estilo, letra, nome, sub, exemplo, uso in DESTAQUES)
    nota = ('<div class="nota" style="font-size:21px">No Word em português, os botões são <b>N</b>, de negrito, <b>I</b>, de itálico, '
            'e <b>S</b>, de sublinhado. Para tirar o destaque, selecione de novo e clique no mesmo botão.</div>')
    return page(COMUM_CSS + DEST_CSS, f'<div class="tres">{cards}</div>{nota}')


# ---------------------------------------------------------------- 4. listas
LISTAS_CSS = """
.ls{width:708px}
.ls .papel{margin-top:22px;font-size:20px;padding:20px 26px}
.ls .tt{font-weight:700;margin-bottom:8px}
.ls ul,.ls ol{margin-left:30px}
.ls li{padding:3px 0 3px 6px}
"""


def listas_html():
    compras = ["Farinha de trigo", "Açúcar", "Ovos", "Fermento"]
    caixa = ["Contar o dinheiro da gaveta", "Conferir com o relatório do dia", "Guardar o dinheiro no cofre"]
    marcadores = (
        f'<div class="card shadow cartao ls"><div class="cab"><div class="btn">{icone_marcadores()}</div>'
        '<div><div class="ct">Marcadores</div><div class="cs" style="margin-top:0">Para itens sem ordem</div></div></div>'
        '<div class="papel"><div class="tt">Lista de compras</div><ul>'
        + "".join(f'<li>{c}</li>' for c in compras) + '</ul></div></div>')
    numeracao = (
        f'<div class="card shadow cartao ls"><div class="cab"><div class="btn">{icone_numeracao()}</div>'
        '<div><div class="ct">Numeração</div><div class="cs" style="margin-top:0">Para passos que têm ordem</div></div></div>'
        '<div class="papel"><div class="tt">Como fechar o caixa</div><ol>'
        + "".join(f'<li>{c}</li>' for c in caixa) + '</ol></div></div>')
    nota = ('<div class="nota" style="font-size:21px">O <b>Enter</b> cria o próximo item da lista. '
            '<b>Enter duas vezes</b> termina a lista.</div>')
    return page(COMUM_CSS + LISTAS_CSS, f'<div class="duas">{marcadores}{numeracao}</div>{nota}')


# ---------------------------------------------------------------- 5. espaçamento entre linhas e recuo
ESP_CSS = """
.topo{display:flex;gap:36px;justify-content:center;align-items:stretch}
.bt{width:430px}
.menu{margin-top:18px;background:#fff;border:1.5px solid #CBD5E1;border-radius:10px;padding:6px;box-shadow:0 10px 24px rgba(15,23,42,.12)}
.menu div{font-size:18px;color:#374151;padding:7px 14px;border-radius:7px}
.menu .on{background:#DBEAFE;color:#1D4ED8;font-weight:800}
.amostras{display:flex;gap:24px}
.am{width:300px;display:flex;flex-direction:column;align-items:center}
.am .papel{width:100%;font-size:18px;height:228px}
.am .rot{margin-top:12px;font-size:24px;font-weight:800;color:#111827}
.am .sub2{font-size:16px;color:#6B7280}
.rec{margin:36px auto 0;width:1460px;display:flex;gap:30px;align-items:center;padding:26px 30px}
.rec .papel{flex:1;font-size:19px;text-align:justify}
.tecla{display:inline-flex;align-items:center;justify-content:center;min-width:86px;height:50px;padding:0 16px;border-radius:10px;
  background:#fff;border:2px solid #CBD5E1;border-bottom-width:5px;font-weight:800;font-size:20px;color:#111827;flex:none}
"""

FRASE_ESP = ("A padaria se compromete a deixar livre um espaço de 1,5 metro para a passagem de pedestres "
             "e a manter a calçada limpa.")


def espacamento_html():
    botao = (
        f'<div class="card shadow cartao bt"><div class="cab"><div class="btn">{icone_espacamento()}</div>'
        '<div><div class="ct" style="font-size:23px">Espaçamento de Linha e Parágrafo</div></div></div>'
        '<div class="cs" style="margin-top:10px">No grupo Parágrafo, da guia Página Inicial</div>'
        '<div class="menu">' + "".join(f'<div class="{"on" if v == "1,5" else ""}">{v}</div>'
                                        for v in ["1,0", "1,15", "1,5", "2,0", "2,5", "3,0"]) + '</div></div>')
    amostras = "".join(
        f'<div class="am"><div class="card shadow papel" style="line-height:{lh}">{FRASE_ESP}</div>'
        f'<div class="rot">{v}</div><div class="sub2">{s}</div></div>'
        for v, lh, s in [("1,0", 1.2, "linhas juntas"), ("1,5", 1.8, "pedido em muitos trabalhos"), ("2,0", 2.4, "bem espaçado")])
    recuo = (
        '<div class="card shadow rec"><div><div class="ct">Recuo</div><div class="cs">A primeira linha começa mais para dentro</div>'
        '<div style="display:flex;align-items:center;gap:14px;margin-top:16px">'
        '<div style="font-size:17px;color:#4B5563;max-width:230px;line-height:1.35">Clique no começo do parágrafo e aperte</div>'
        '<div class="tecla">Tab</div></div></div>'
        f'<div class="papel" style="text-indent:46px">{FRASE_ESP} Os clientes poderão tomar o café da manhã ao ar livre.</div></div>')
    return page(COMUM_CSS + ESP_CSS, f'<div class="topo">{botao}<div class="amostras">{amostras}</div></div>{recuo}')


PAGINAS = {
    "texto-e-paragrafo": texto_paragrafo_html,
    "a-letra": letra_html,
    "negrito-italico-sublinhado": destaques_html,
    "listas": listas_html,
    "espacamento-e-recuo": espacamento_html,
}

if __name__ == "__main__":
    render(PAGINAS, OUT, sys.argv[1:])
