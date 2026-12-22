"""Imagens do artigo "Apresentação com a ajuda da IA: passo a passo" (curso do SENAI).

O mesmo caminho do relatório com IA: planejar no chat, a IA entregar o arquivo do PowerPoint pronto e a turma conferir com o
que aprendeu. A janela da IA é genérica, sem marca. O exemplo são as encomendas da Padaria Pão Quente (fictícia).
"""
import importlib.util
import pathlib
import sys

AQUI = pathlib.Path(__file__).parent
sys.path.insert(0, str(AQUI.parents[1]))
from estilo import page, render  # noqa: E402


def carregar(nome, pasta):
    spec = importlib.util.spec_from_file_location(nome, AQUI.parent / pasta / "gerar.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


tp = carregar("tp", "transicoes-e-apresentacao")
ia = carregar("ia", "ia-relatorio")
pp, es = tp.pp, tp.es
OUT = AQUI / "saida"
COR = "#8A4B14"
ARQ = "encomendas-padaria-pao-quente"

pp.ICONES.update({
    "bolo": '<rect x="5" y="15" width="20" height="11" rx="2" fill="none" stroke="{c}" stroke-width="2.4"/>'
            '<path d="M5 19.5 C7.5 22.5 9.5 22.5 11.7 19.5 C14 22.5 16 22.5 18.3 19.5 C20.5 22.5 22.5 22.5 25 19.5" fill="none" '
            'stroke="{c}" stroke-width="2"/><path d="M15 15 V9" stroke="{c}" stroke-width="2.4"/>'
            '<circle cx="15" cy="6" r="1.9" fill="{c}"/>',
    "etiqueta": '<path d="M4 14.5 L14.5 4 H26 V15.5 L15.5 26 Z" fill="none" stroke="{c}" stroke-width="2.4" '
                'stroke-linejoin="round"/><circle cx="20.5" cy="9.5" r="2" fill="{c}"/>',
    "sacola": '<path d="M7 11 H23 L25 26 H5 Z" fill="none" stroke="{c}" stroke-width="2.4" stroke-linejoin="round"/>'
              '<path d="M11 14.5 V8.5 C11 3.5 19 3.5 19 8.5 V14.5" fill="none" stroke="{c}" stroke-width="2.4"/>',
})

CSS = tp.CSS + """
.inv{background:#FEE2E2;box-shadow:inset 0 0 0 2px #DC2626;border-radius:4px;padding:0 5px}
.semest{width:18px;height:18px;border:2px dashed #DC2626;border-radius:50%;flex:none}
.protegido{display:flex;align-items:center;gap:16px;background:#FFF4CE;border-top:1px solid #E8D58C;
  border-bottom:1px solid #E8D58C;padding:12px 18px;font-size:16px;color:#3B3B3B}
.protegido b{font-weight:800;letter-spacing:.3px;color:#111827}
.hab{display:inline-flex;align-items:center;height:36px;padding:0 16px;border:1.5px solid #2563EB;border-radius:5px;
  background:#fff;font-size:16px;font-weight:700;color:#1D4ED8;box-shadow:0 0 0 4px #DBEAFE;flex:none}
"""


def s1(w):
    return pp.com_tema(w, "Padaria Pão Quente", capa=True, sub="Encomendas")


def s2(w):
    return pp.com_tema(w, "O que você pode encomendar",
                       ["Bolo de cenoura com chocolate", "Pudim", "Sonho", "Pão de queijo"], "bolo")


def s3(w):
    return pp.com_tema(w, "Preços", ["Bolo de cenoura: R$&nbsp;25,00", "Pudim: R$&nbsp;8,00 a fatia", "Sonho: R$&nbsp;6,50",
                                     "Pão de queijo: R$&nbsp;39,90 o quilo"], "etiqueta")


def s4(w, erro=False, marcado=True):
    fim = "Retirada na padaria"
    if erro:
        fim = "Entrega grátis em toda a cidade"
        fim = f'<span class="inv">{fim}</span>' if marcado else fim
    return pp.com_tema(w, "Como encomendar", ["No balcão ou pelo telefone", "Até um dia antes", fim], "sacola")


def cor(html):
    return html.replace(pp.TEMA, COR)


def mini(n, conteudo, w=130, sel=False, sinal="estrela", badge=None):
    marca = {"estrela": tp.estrela(18), "falta": '<span class="semest"></span>', "nada": ""}[sinal]
    b = f'<span class="bd mini">{badge}</span>' if badge else ""
    return (f'<div class="x-mini"><div class="x-num">{n}{marca}{b}</div>'
            f'{pp.slide(w, conteudo, "sel" if sel else "")}</div>')


def janela(corpo, largura=1460):
    return tp.janela("", "", corpo, largura=largura).replace("perfil-ana - PowerPoint", f"{ARQ} - PowerPoint")


# ---------------------------------------------------------------- 1. planejar com a IA
PLAN_LEG = [
    ("O que você quer e para quem", "a apresentação, quantos slides e quem vai assistir"),
    ("As informações", "só o que você sabe que é verdade, com o pedido de não inventar"),
    ("O plano antes do arquivo", "você confere os slides antes de a IA montar tudo"),
    ("O plano da IA", "leia e, se quiser mudar alguma coisa, peça na mesma conversa"),
]


def planejar_html():
    m = ia.mini
    eu = ('<div class="eu">'
          f'<p>{m(1)}Preciso de uma apresentação curta, de quatro slides, sobre as encomendas da Padaria Pão Quente, para mostrar '
          'aos clientes. Use só as informações abaixo e não invente nada.</p><ul style="margin-top:10px">'
          f'<li>{m(2)}O que dá para encomendar: bolo de cenoura com chocolate, pudim, sonho e pão de queijo.</li>'
          '<li>Preços: bolo de cenoura R$&nbsp;25,00, pudim R$&nbsp;8,00 a fatia, sonho R$&nbsp;6,50 e pão de queijo '
          'R$&nbsp;39,90 o quilo.</li>'
          '<li>Como encomendar: no balcão ou pelo telefone, até um dia antes.</li>'
          '<li>Retirada: na padaria.</li></ul>'
          f'<p style="margin-top:10px">{m(3)}Antes de fazer o arquivo, me mostre o plano: o título de cada slide e o que vai '
          'escrito nele.</p></div>')
    plano = (f'<p>{m(4)}Combinado! A apresentação pode ficar assim:</p><ol>'
             '<li><b>Padaria Pão Quente:</b> a capa, com o subtítulo Encomendas.</li>'
             '<li><b>O que você pode encomendar:</b> os quatro produtos.</li>'
             '<li><b>Preços:</b> o preço de cada produto.</li>'
             '<li><b>Como encomendar:</b> onde pedir, o prazo e a retirada.</li></ol>'
             '<p>Quer que eu monte o arquivo assim?</p>')
    c = ia.chat(eu + ia.resposta_ia(plano), largura=1180)
    return page(ia.IA_CSS, f'<div class="cena">{c}</div>' + es.legenda(PLAN_LEG, 2, largura=1180))


# ---------------------------------------------------------------- 2. pedir o arquivo do PowerPoint
ARQ_LEG = [
    ("Peça o arquivo do PowerPoint", "diga que quer um arquivo .pptx"),
    ("Os nomes do PowerPoint", "com eles a IA entende o pedido, e depois você sabe o que conferir"),
    ("Baixar", "clique no botão ou no link: o arquivo normalmente vai para a pasta Downloads"),
]


def pedir_html():
    m = ia.mini
    eu = ('<div class="eu">'
          f'<p>{m(1)}Pode montar. Faça um <b>arquivo do PowerPoint (.pptx)</b> com:</p><ul>'
          f'<li>{m(2)}o primeiro slide com o layout <span class="wn">Slide de Título</span>, e os outros com o layout '
          '<span class="wn">Título e Conteúdo</span>;</li>'
          '<li>o mesmo <span class="wn">tema</span> em todos os slides;</li>'
          '<li>frases curtas, uma ideia por linha, com letra grande;</li>'
          '<li>um <span class="wn">ícone</span> ou uma <span class="wn">imagem</span> nos slides 2, 3 e 4;</li>'
          '<li>a <span class="wn">transição</span> Esmaecer em todos os slides;</li>'
          '<li>nas <span class="wn">anotações</span> de cada slide, o que eu vou falar.</li></ul></div>')
    cartao = (f'<div class="arqv" style="width:640px">{tp.folha("PPTX", "#C43E1C", 44)}<div><div class="an">{ARQ}.pptx</div>'
              '<div class="at">Apresentação do PowerPoint</div></div><span class="baixar">↓ Baixar</span>'
              '<span class="bd" style="margin-left:-4px">3</span></div>')
    c = ia.chat(eu + ia.resposta_ia('<p>Pronto! Montei a apresentação com o que você pediu:</p>' + cartao), largura=1180)
    return page(ia.IA_CSS, f'<div class="cena">{c}</div>' + es.legenda(ARQ_LEG, 3, largura=1180))


# ---------------------------------------------------------------- 3. abrir no PowerPoint
ABRIR_LEG = [
    ("Modo de Exibição Protegido", "o PowerPoint abre assim o arquivo que veio da internet: dá para ler, mas não dá para mexer"),
    ("Habilitar Edição", "clique para poder mexer, só em arquivo que você pediu ou que veio de quem você confia"),
]


def abrir_html():
    escudo = ('<svg width="30" height="30" viewBox="0 0 30 30" style="flex:none"><path d="M15 3 L25 7 V14 C25 20 20.5 24.5 15 27 '
              'C9.5 24.5 5 20 5 14 V7 Z" fill="#FBBF24" stroke="#92400E" stroke-width="1.8"/>'
              '<path d="M15 9 V16" stroke="#92400E" stroke-width="2.6" stroke-linecap="round"/>'
              '<circle cx="15" cy="20.5" r="1.6" fill="#92400E"/></svg>')
    barra = (f'<div class="protegido"><span class="bd">1</span>{escudo}<b>MODO DE EXIBIÇÃO PROTEGIDO</b>'
             '<span>Cuidado — arquivos da Internet podem conter vírus.</span>'
             '<span class="hab" style="margin-left:auto">Habilitar Edição</span><span class="bd">2</span>'
             '<span style="font-size:20px;color:#6B7280;margin-left:6px">×</span></div>')
    minis = (mini(1, s1(130), sel=True) + mini(2, s2(130)) + mini(3, s3(130)) + mini(4, s4(130, erro=True, marcado=False), sinal="nada"))
    area = (f'<div class="area" style="gap:34px;padding:26px 28px"><div class="mini-col" style="width:200px">{minis}</div>'
            f'<div style="margin:0 auto">{pp.slide(620, s1(620))}</div></div>')
    return cor(page(CSS, janela(barra + area) + es.legenda(ABRIR_LEG, 2)))


# ---------------------------------------------------------------- 4. conferir os slides
CONF_LEG = [
    ("Sem a estrela", "a transição não veio no slide 4: ponha você, na guia Transições"),
    ("Informação inventada", "ninguém falou em entrega: troque pelo que você passou para a IA"),
    ("As anotações", "leia e mude para o seu jeito de falar"),
]


def conferir_html():
    w = 600
    s = w / 880
    minis = (mini(1, s1(130)) + mini(2, s2(130)) + mini(3, s3(130))
             + mini(4, s4(130, erro=True), sel=True, sinal="falta", badge=1))
    maior = pp.slide(w, s4(w, erro=True) + f'<span class="bd ab" style="left:{74 * s + 312:.0f}px;top:{150 * s + 75 * s - 6:.0f}px">2</span>')
    corpo = ('<div class="area" style="border-radius:0;gap:26px;padding:24px 26px"><div class="mini-col" style="width:180px">'
             f'{minis}</div><div style="margin:0 auto">{maior}</div></div>'
             '<div class="x-notas"><span style="font-size:18px;color:#1F2937">Explicar que a encomenda é feita no balcão ou pelo '
             'telefone, até um dia antes.</span><span class="bd">3</span></div>'
             '<div class="x-status"><span>Slide 4 de 4</span><span style="margin-left:auto">≡ Anotações</span></div>')
    card = ('<div class="card shadow" style="width:380px;padding:28px"><div class="x-tit">O que você passou para a IA</div>'
            '<div class="x-txt">Como encomendar: no balcão ou pelo telefone, até um dia antes.<br><br><b>Retirada: na padaria.</b>'
            '</div></div>')
    cena = f'<div class="cena" style="gap:36px;align-items:center">{janela(corpo, largura=1044)}{card}</div>'
    return cor(page(CSS, cena + es.legenda(CONF_LEG, 3)))


# ---------------------------------------------------------------- 5. a apresentação conferida
def final_html():
    w = 600

    def cel(n, sl):
        return ('<div style="display:flex;gap:12px;align-items:flex-start"><div class="x-num" style="width:38px;gap:10px">'
                f'<span class="bd">{n}</span>{tp.estrela(26)}</div>{sl}</div>')
    corpo = ('<div style="display:grid;grid-template-columns:repeat(2,auto);gap:34px 56px;justify-content:center">'
             + cel(1, pp.slide(w, s1(w))) + cel(2, pp.slide(w, s2(w))) + cel(3, pp.slide(w, s3(w)))
             + cel(4, pp.slide(w, s4(w))) + '</div>')
    tema = (f'<svg width="34" height="34" viewBox="0 0 34 34" style="flex:none"><rect x="2" y="6" width="30" height="22" rx="3" '
            f'fill="#fff" stroke="#374151" stroke-width="2"/><rect x="3" y="7" width="28" height="9" fill="{COR}"/></svg>')
    certo = ('<svg width="34" height="34" viewBox="0 0 34 34" style="flex:none"><circle cx="17" cy="17" r="14" fill="#16A34A"/>'
             '<path d="M10 17.5 L15 22.5 L24.5 12" stroke="#fff" stroke-width="3.6" fill="none" stroke-linecap="round" '
             'stroke-linejoin="round"/></svg>')
    sinais = ('<div class="card shadow x-sinais">'
              f'<div>{tp.estrela(34)}<div><div class="t">A transição</div><div class="s">a estrela nos quatro slides</div></div></div>'
              f'<div>{tema}<div><div class="t">O mesmo tema</div><div class="s">e frases curtas, uma ideia por linha</div></div></div>'
              f'<div>{certo}<div><div class="t">Tudo conferido</div><div class="s">cada produto, preço e prazo</div></div></div></div>')
    return cor(page(CSS, corpo + sinais))


PAGINAS = {
    "planejar-slides": planejar_html,
    "pedir-arquivo": pedir_html,
    "abrir-no-powerpoint": abrir_html,
    "conferir-slides": conferir_html,
    "apresentacao-conferida": final_html,
}

if __name__ == "__main__":
    render(PAGINAS, OUT, sys.argv[1:])
