"""Imagens do artigo "Relatório com a ajuda da IA: passo a passo" (curso do SENAI).

A janela da IA é genérica, sem marca: serve para qualquer IA de conversa que o professor mostrar.
O exemplo é o relatório da Padaria Pão Quente (fictícia), o mesmo da prática de estilos e sumário.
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

IA_CSS = es.COMUM_CSS + """
.cena{display:flex;gap:40px;justify-content:center;align-items:flex-start}
.chat{width:860px;background:#fff;border-radius:18px;border:1.5px solid #E5E7EB;position:relative;overflow:visible}
.chat .topo{height:58px;display:flex;align-items:center;gap:12px;padding:0 22px;border-bottom:1px solid #E5E7EB;
  font-size:18px;font-weight:800;color:#374151}
.av{width:34px;height:34px;border-radius:50%;background:#EDE9FE;color:#6D28D9;display:inline-flex;align-items:center;
  justify-content:center;font-size:18px;font-weight:900;flex:none}
.msgs{padding:26px 26px 18px;display:flex;flex-direction:column;gap:20px}
.vazio{height:150px;display:flex;align-items:center;justify-content:center;font-size:24px;font-weight:700;color:#9CA3AF}
.eu{align-self:flex-end;background:#EEF2FF;border-radius:18px 18px 4px 18px;padding:14px 18px;max-width:78%;
  font-size:17px;line-height:1.45;color:#1F2937;position:relative}
.ia{display:flex;gap:14px;align-items:flex-start;position:relative}
.ia .txt{font-size:17px;line-height:1.5;color:#1F2937}
.ia .txt p + p{margin-top:9px}
.copiar{display:inline-flex;align-items:center;gap:7px;margin-top:12px;font-size:15px;font-weight:700;color:#4B5563;
  border:1.5px solid #D1D5DB;border-radius:8px;padding:5px 10px;position:relative}
.copiar.on{background:#DBEAFE;color:#1D4ED8;border-color:#60A5FA}
.caixa{margin:0 22px 22px;border:2px solid #CBD5E1;border-radius:16px;padding:14px 16px 14px 18px;display:flex;
  align-items:flex-end;gap:14px;font-size:17px;line-height:1.5;color:#1F2937;position:relative}
.caixa.on{border-color:#2563EB;box-shadow:0 0 0 4px #DBEAFE}
.caixa .ph{color:#9CA3AF}
.env{width:42px;height:42px;border-radius:50%;background:#D1D5DB;color:#fff;display:inline-flex;align-items:center;
  justify-content:center;font-size:22px;font-weight:900;flex:none;position:relative}
.env.on{background:#2563EB}
.inv{background:#FEE2E2;box-shadow:inset 0 0 0 2px #DC2626;border-radius:4px;padding:0 3px;position:relative}
.u1{border-bottom:3px solid #2563EB}.u2{border-bottom:3px solid #16A34A}.u3{border-bottom:3px solid #D97706}
.u4{border-bottom:3px solid #9333EA}
.chave{display:flex;flex-direction:column;gap:16px}
.chave .k{display:flex;align-items:center;gap:12px;font-size:18px;color:#374151}
.chave .k i{width:34px;height:6px;border-radius:3px;display:inline-block;flex:none}
.sim{background:#FEE2E2;box-shadow:inset 0 0 0 2px #DC2626;border-radius:4px;padding:0 2px;color:#B91C1C;font-weight:700}
.word-txt{font-family:'Carlito',sans-serif;font-size:17px;line-height:1.5;color:#111}
.word-txt p + p{margin-top:8px}
.bd.mini{width:30px;height:30px;font-size:15px;position:relative;top:-2px;margin:0 6px;vertical-align:middle}
.regra{width:440px;padding:38px 34px 34px;display:flex;flex-direction:column;align-items:center;text-align:center}
.regra .t{margin-top:22px;font-size:25px;font-weight:800;color:#111827;line-height:1.25}
.regra .s{margin-top:12px;font-size:18px;color:#4B5563;line-height:1.4}
"""


def chat(conteudo, caixa, largura=860, caixa_on=False):
    cls = " on" if caixa_on else ""
    return (f'<div class="chat shadow" style="width:{largura}px"><div class="topo"><span class="av">✦</span>Assistente de IA</div>'
            f'<div class="msgs">{conteudo}</div><div class="caixa{cls}">{caixa}</div></div>')


def resposta_ia(html, extra=""):
    return f'<div class="ia"><span class="av">✦</span><div class="txt">{html}{extra}</div></div>'


ENVIAR = '<span class="env{}">↑{}</span>'
PRANCHETA = ('<span style="width:54px;height:50px;border:1.5px solid #D1D5DB;border-radius:8px;display:inline-flex;'
             'align-items:center;justify-content:center"><svg width="30" height="32" viewBox="0 0 30 32">'
             '<rect x="4" y="5" width="22" height="25" rx="3" fill="#fff" stroke="#6B7280" stroke-width="2.4"/>'
             '<rect x="10" y="2" width="10" height="6" rx="2" fill="#9CA3AF"/>{}</svg></span>')


# ---------------------------------------------------------------- 1. as três regras
def regras_html():
    ic_dado = ('<svg width="96" height="96" viewBox="0 0 96 96"><rect x="12" y="22" width="72" height="52" rx="8" fill="#fff" '
               'stroke="#374151" stroke-width="4"/><circle cx="33" cy="44" r="9" fill="#9CA3AF"/>'
               '<path d="M20 64 C22 54 44 54 46 64" fill="#9CA3AF"/><path d="M54 40 H74 M54 50 H74 M54 60 H68" '
               'stroke="#9CA3AF" stroke-width="4" stroke-linecap="round"/>'
               '<circle cx="70" cy="70" r="18" fill="#DC2626"/><path d="M61 61 L79 79 M79 61 L61 79" stroke="#fff" '
               'stroke-width="5" stroke-linecap="round"/></svg>')
    ic_conf = ('<svg width="96" height="96" viewBox="0 0 96 96"><rect x="14" y="10" width="54" height="70" rx="6" fill="#fff" '
               'stroke="#374151" stroke-width="4"/><path d="M24 26 H58 M24 36 H58 M24 46 H48" stroke="#9CA3AF" '
               'stroke-width="4" stroke-linecap="round"/><circle cx="60" cy="58" r="16" fill="#fff" stroke="#2563EB" '
               'stroke-width="5"/><path d="M72 70 L86 84" stroke="#2563EB" stroke-width="7" stroke-linecap="round"/>'
               '<path d="M53 58 L58 63 L67 53" stroke="#16A34A" stroke-width="4.5" fill="none" stroke-linecap="round" '
               'stroke-linejoin="round"/></svg>')
    ic_resp = ('<svg width="96" height="96" viewBox="0 0 96 96"><rect x="18" y="10" width="60" height="76" rx="6" fill="#fff" '
               'stroke="#374151" stroke-width="4"/><path d="M28 26 H68 M28 36 H68 M28 46 H58" stroke="#9CA3AF" '
               'stroke-width="4" stroke-linecap="round"/><path d="M30 70 C36 60 40 76 46 66 C50 60 54 72 60 66" '
               'stroke="#1D4ED8" stroke-width="4" fill="none" stroke-linecap="round"/>'
               '<path d="M28 78 H66" stroke="#374151" stroke-width="2.5"/></svg>')
    cartoes = [
        (ic_dado, "1. Não cole dado pessoal nem da empresa",
         "Nada de CPF, telefone, endereço, senha ou dados de clientes. O que você escreve para a IA pode ficar guardado"),
        (ic_conf, "2. Confira tudo", "A IA erra e inventa números, nomes e fatos, sempre com muita certeza"),
        (ic_resp, "3. Quem entrega responde", "Se o trabalho sair com erro, o erro é de quem entregou, não da IA"),
    ]
    corpo = "".join(f'<div class="card shadow regra">{ic}<div class="t">{t}</div><div class="s">{s}</div></div>'
                    for ic, t, s in cartoes)
    return page(IA_CSS, f'<div class="row" style="gap:34px">{corpo}</div>')


# ---------------------------------------------------------------- 2. o pedido
PED_LEG = [
    ("A caixa de mensagem", "fica embaixo: clique nela e digite"),
    ("O pedido", "diz o que você quer, sobre o quê, as partes e o tamanho"),
    ("Enviar", "clique na seta ou aperte Enter"),
]


def pedido_html():
    texto = ('<span><span class="u1">Escreva um relatório de fim de ano curto</span> para '
             '<span class="u2">a Padaria Pão Quente</span>, com estas partes: '
             '<span class="u3">Vendas, Produtos mais vendidos, Equipe e Planos para 2027</span>. '
             '<span class="u4">Use frases simples e um parágrafo para cada parte</span>. Não invente números.</span>')
    caixa = (bd(1, "left:-19px;top:-19px") + texto
             + ENVIAR.format(" on", '<span class="bd ab" style="right:-20px;top:-22px">3</span>')
             + bd(2, "left:330px;top:-19px"))
    c = chat('<div class="vazio">Como posso ajudar?</div>', caixa, largura=860, caixa_on=True)
    chave = ('<div class="card shadow" style="width:430px;padding:30px 30px 32px"><div style="font-size:21px;font-weight:800;'
             'color:#111827;margin-bottom:20px">Um bom pedido diz</div><div class="chave">'
             '<div class="k"><i style="background:#2563EB"></i>o que você quer</div>'
             '<div class="k"><i style="background:#16A34A"></i>sobre o quê</div>'
             '<div class="k"><i style="background:#D97706"></i>quais são as partes</div>'
             '<div class="k"><i style="background:#9333EA"></i>o tamanho e o jeito do texto</div></div></div>')
    return page(IA_CSS, f'<div class="cena">{c}{chave}</div>' + es.legenda(PED_LEG, 3))


# ---------------------------------------------------------------- 3. a resposta, com o que a IA inventou
RESP_LEG = [
    ("Número inventado", "ninguém disse à IA quanto as vendas cresceram"),
    ("Outro número errado", "o relatório da padaria fala em oito funcionários, não doze"),
    ("Copiar", "o botão que algumas IAs têm embaixo da resposta"),
]


def resposta_html():
    eu = ('<div class="eu">Escreva um relatório de fim de ano curto para a Padaria Pão Quente, com estas partes: '
          'Vendas, Produtos mais vendidos, Equipe e Planos para 2027...</div>')
    txt = ('<p><b>Relatório de fim de ano da Padaria Pão Quente</b></p>'
           '<p><b>Vendas.</b> Em 2026, as vendas <span class="inv">cresceram 18% em relação a 2025</span>'
           '<span class="bd mini">1</span>, puxadas pelas encomendas de fim de ano.</p>'
           '<p><b>Produtos mais vendidos.</b> O pão francês e o pão de queijo seguem como os favoritos dos clientes.</p>'
           '<p><b>Equipe.</b> A padaria conta com <span class="inv">12 funcionários</span><span class="bd mini">2</span>, '
           'que fizeram um curso de boas práticas.</p>'
           '<p><b>Planos para 2027.</b> Abrir aos domingos à tarde e receber encomendas pelo WhatsApp.</p>')
    copiar = '<div style="margin-top:6px"><span class="copiar on">⧉ Copiar</span><span class="bd mini">3</span></div>'
    c = chat(eu + resposta_ia(txt, copiar), '<span class="ph" style="flex:1">Mensagem</span>' + ENVIAR.format("", ""),
             largura=1100)
    return page(IA_CSS, f'<div class="cena">{c}</div>' + es.legenda(RESP_LEG, 3))


# ---------------------------------------------------------------- 4. no Word: Manter Somente Texto e os símbolos
COLAR_LEG = [
    ("Manter Somente Texto", "no botão direito, em Opções de Colagem: cola só o texto, sem as cores e as letras da IA"),
    ("# no começo da linha", "é como a IA marca um título: apague o # e use os estilos do Word"),
    ("** em volta das palavras", "é como a IA marca o negrito: apague os **"),
]


def colar_html():
    menu = ('<div class="card shadow" style="width:330px;padding:16px 16px 18px">'
            '<div style="font-size:15px;font-weight:700;color:#6B7280;margin:0 0 12px 4px">Opções de Colagem:</div>'
            '<div style="display:flex;gap:12px">'
            + (PRANCHETA.format("") + PRANCHETA.format('<path d="M20 22 L28 30" stroke="#D97706" stroke-width="4" '
                                                          'stroke-linecap="round"/>')) +
            '<span style="width:54px;height:50px;border:3px solid #2563EB;background:#DBEAFE;border-radius:8px;'
            'display:inline-flex;align-items:center;justify-content:center;font-size:24px;font-weight:900;'
            'color:#1D4ED8;position:relative">A<span class="bd ab" style="right:-22px;top:-22px">1</span></span></div>'
            '<div style="margin-top:12px;font-size:16px;font-weight:800;color:#1D4ED8">Manter Somente Texto</div></div>')
    txt = ('<div class="word-txt">'
           '<p><span class="sim"># </span>Relatório de fim de ano da Padaria Pão Quente</p>'
           '<p style="position:relative"><span class="sim">## </span>Vendas<span class="bd ab" style="left:-62px;top:-4px">2</span></p>'
           '<p>Em 2026, as vendas cresceram com as encomendas de fim de ano.</p>'
           '<p style="position:relative"><span class="sim">**</span>Produtos mais vendidos<span class="sim">**</span>'
           '<span class="bd ab" style="left:-62px;top:-4px">3</span></p>'
           '<p>O pão francês e o pão de queijo seguem como os favoritos dos clientes.</p>'
           '<p><span class="sim">## </span>Equipe</p>'
           '<p>A padaria terminou o ano com oito funcionários.</p></div>')
    f = (f'<div class="card shadow folha" style="width:720px;padding:56px 60px 56px 100px">{txt}</div>')
    corpo = (f'<div class="cena"><div style="margin-top:60px">{menu}</div><div>{f}'
             '<div class="cap">O texto da IA colado no Word: os símbolos marcados de vermelho saem</div></div></div>')
    return page(IA_CSS, corpo + es.legenda(COLAR_LEG, 3))


# ---------------------------------------------------------------- 5. pedir ajustes na mesma conversa
AJ_LEG = [
    ("Peça na mesma conversa", "a IA lembra do que escreveu antes, então você só diz o que mudar"),
    ("A resposta nova", "leia e confira de novo, como da primeira vez"),
]


def ajustes_html():
    eu = ('<div class="eu" style="position:relative">Deixe a parte Equipe com uma frase só e use o número certo: '
          'a padaria terminou o ano com oito funcionários.<span class="bd ab" style="left:-22px;top:-22px">1</span></div>')
    txt = ('<p><b>Equipe.</b> A padaria terminou o ano com oito funcionários, '
           'que fizeram um curso de boas práticas.<span class="bd mini">2</span></p>')
    c = chat(eu + resposta_ia(txt), '<span class="ph" style="flex:1">Mensagem</span>' + ENVIAR.format("", ""), largura=1000)
    return page(IA_CSS, f'<div class="cena">{c}</div>' + es.legenda(AJ_LEG, 2))


PAGINAS = {
    "tres-regras": regras_html,
    "pedido": pedido_html,
    "resposta": resposta_html,
    "colar-no-word": colar_html,
    "pedir-ajustes": ajustes_html,
}

if __name__ == "__main__":
    render(PAGINAS, OUT, sys.argv[1:])
