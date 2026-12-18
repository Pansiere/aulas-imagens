"""Imagens do artigo "Relatório com a ajuda da IA: passo a passo" (curso do SENAI).

A janela da IA é genérica, sem marca: serve para qualquer IA de conversa que o professor mostrar.
O caminho é o que o professor usa: planejar o relatório no chat, a IA entregar o arquivo do Word pronto
e a turma conferir esse arquivo com o que aprendeu (estilos, sumário, cabeçalho, número e tabela).
O exemplo é o relatório da Padaria Pão Quente (fictícia), o mesmo das práticas de Word.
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
bd = es.bd
ARQUIVO = "relatorio-padaria-pao-quente.docx"

IA_CSS = es.COMUM_CSS + """
.cena{display:flex;gap:40px;justify-content:center;align-items:flex-start}
.chat{width:860px;background:#fff;border-radius:18px;border:1.5px solid #E5E7EB;position:relative;overflow:visible}
.chat .topo{height:58px;display:flex;align-items:center;gap:12px;padding:0 22px;border-bottom:1px solid #E5E7EB;
  font-size:18px;font-weight:800;color:#374151}
.av{width:34px;height:34px;border-radius:50%;background:#EDE9FE;color:#6D28D9;display:inline-flex;align-items:center;
  justify-content:center;font-size:18px;font-weight:900;flex:none}
.msgs{padding:26px 26px 18px;display:flex;flex-direction:column;gap:22px}
.eu{align-self:flex-end;background:#EEF2FF;border-radius:18px 18px 4px 18px;padding:14px 18px;max-width:80%;
  font-size:17px;line-height:1.45;color:#1F2937;position:relative}
.eu p + p{margin-top:8px}
.eu ul{margin:6px 0 0;padding-left:22px}
.eu li{margin:3px 0}
.ia{display:flex;gap:14px;align-items:flex-start;position:relative}
.ia .txt{font-size:17px;line-height:1.5;color:#1F2937}
.ia .txt p + p{margin-top:9px}
.ia ol{margin:8px 0 0;padding-left:24px}
.ia li{margin:4px 0}
.caixa{margin:0 22px 22px;border:2px solid #CBD5E1;border-radius:16px;padding:14px 16px 14px 18px;display:flex;
  align-items:flex-end;gap:14px;font-size:17px;line-height:1.5;color:#1F2937;position:relative}
.caixa .ph{color:#9CA3AF;flex:1}
.env{width:42px;height:42px;border-radius:50%;background:#D1D5DB;color:#fff;display:inline-flex;align-items:center;
  justify-content:center;font-size:22px;font-weight:900;flex:none;position:relative}
.inv{background:#FEE2E2;box-shadow:inset 0 0 0 2px #DC2626;border-radius:4px;padding:0 3px;position:relative}
.wn{color:#1D4ED8;font-weight:800}
.bd.mini{width:30px;height:30px;font-size:15px;position:relative;top:-2px;margin:0 6px 0 0;vertical-align:middle}
.regra{width:440px;padding:38px 34px 34px;display:flex;flex-direction:column;align-items:center;text-align:center}
.regra .t{margin-top:22px;font-size:25px;font-weight:800;color:#111827;line-height:1.25}
.regra .s{margin-top:12px;font-size:18px;color:#4B5563;line-height:1.4}
.arqv{display:flex;align-items:center;gap:14px;margin-top:12px;border:1.5px solid #D1D5DB;border-radius:12px;
  padding:12px 14px;width:600px;background:#fff;position:relative}
.arqv .an{font-size:17px;font-weight:700;color:#111827}
.arqv .at{font-size:14px;color:#6B7280;margin-top:2px}
.baixar{margin-left:auto;display:inline-flex;align-items:center;gap:8px;background:#2563EB;color:#fff;font-weight:800;
  font-size:16px;padding:9px 14px;border-radius:9px;position:relative;flex:none}
/* Word */
.tit2{height:46px;background:#2B579A;border-radius:16px 16px 0 0;display:flex;align-items:center;padding-left:24px;
  color:#fff;font-weight:600;font-size:17px}
.protegido{display:flex;align-items:center;gap:16px;background:#FFF4CE;border-top:1px solid #E8D58C;
  border-bottom:1px solid #E8D58C;padding:12px 18px;font-size:16px;color:#3B3B3B;position:relative}
.protegido b{font-weight:800;letter-spacing:.3px;color:#111827}
.hab{display:inline-flex;align-items:center;height:36px;padding:0 16px;border:1.5px solid #8A8A8A;border-radius:5px;
  background:#fff;font-size:16px;font-weight:700;color:#111827;position:relative;flex:none}
.hab.on{border-color:#2563EB;box-shadow:0 0 0 4px #DBEAFE;color:#1D4ED8}
.cinza{background:#E9EBEE;border-radius:0 0 16px 16px;display:flex;justify-content:center;overflow:hidden;position:relative}
.semest{font-family:'Carlito',sans-serif;font-size:15.5px;font-weight:700;color:#111;margin:14px 0 4px;position:relative}
.tab{border-collapse:collapse;font-family:'Carlito',sans-serif;font-size:13.5px;margin:8px 0 4px;width:300px}
.tab th{background:#0F4761;color:#fff;text-align:left;padding:3px 8px;font-weight:700}
.tab td{padding:3px 8px;border-bottom:1px solid #CBD5E1}
.tab tr:nth-child(even) td{background:#EEF4F8}
.nota-pn{margin:14px 10px 0;padding:8px 10px;border:2px dashed #DC2626;border-radius:8px;font-size:15px;color:#B91C1C;
  font-weight:700;position:relative}
.campo{background:#E5E7EB;border-radius:3px}
.ctx{position:absolute;background:#fff;border:1.5px solid #CBD5E1;border-radius:10px;box-shadow:0 18px 36px rgba(15,23,42,.2);
  padding:6px;z-index:7;width:300px}
.ctx .mi{font-size:16px;color:#374151;padding:8px 12px;border-radius:6px;position:relative}
.ctx .mi.on{background:#DBEAFE;color:#1D4ED8;font-weight:800;box-shadow:inset 0 0 0 2px #60A5FA}
.ctx .mi > .bd{position:absolute;right:-20px;top:-12px}
.ctx .sep{border-top:1px solid #E5E7EB;margin:5px 4px}
.ctx .col{display:flex;gap:8px;padding:4px 12px 8px}
.ctx .col span{width:34px;height:30px;border:1.5px solid #D1D5DB;border-radius:6px;display:inline-flex;align-items:center;
  justify-content:center;font-size:14px;font-weight:800;color:#4B5563}
"""


def chat(conteudo, largura=860):
    caixa = '<span class="ph">Mensagem</span><span class="env">↑</span>'
    return (f'<div class="chat shadow" style="width:{largura}px"><div class="topo"><span class="av">✦</span>Assistente de IA</div>'
            f'<div class="msgs">{conteudo}</div><div class="caixa">{caixa}</div></div>')


def resposta_ia(html):
    return f'<div class="ia"><span class="av">✦</span><div class="txt">{html}</div></div>'


def mini(n):
    return f'<span class="bd mini">{n}</span>'


ICONE_DOCX = ('<svg width="44" height="52" viewBox="0 0 44 52"><path d="M4 2 H30 L42 14 V48 a2 2 0 0 1 -2 2 H4 a2 2 0 0 1 -2 -2 V4 '
              'a2 2 0 0 1 2 -2 Z" fill="#fff" stroke="#9CA3AF" stroke-width="2"/><path d="M30 2 V14 H42" fill="#E5E7EB" '
              'stroke="#9CA3AF" stroke-width="2"/><rect x="2" y="26" width="34" height="14" rx="2" fill="#2B579A"/>'
              '<text x="19" y="37" font-family="Inter" font-size="10" font-weight="800" fill="#fff" text-anchor="middle">DOCX'
              '</text></svg>')


def cartao_arquivo(nome, badge=None):
    b = f'<span class="bd" style="margin-left:-4px">{badge}</span>' if badge else ""
    return (f'<div class="arqv">{ICONE_DOCX}<div><div class="an">{nome}</div><div class="at">Documento do Word</div></div>'
            f'<span class="baixar">↓ Baixar</span>{b}</div>')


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


# ---------------------------------------------------------------- 2. planejar com a IA
PLAN_LEG = [
    ("O que você quer e para quem", "o relatório de fim de ano, para o dono da padaria ler"),
    ("As informações", "só o que você sabe que é verdade, com o pedido de não inventar números"),
    ("O plano antes do arquivo", "você confere as partes antes de a IA montar o documento"),
    ("O plano da IA", "leia e, se quiser mudar alguma coisa, peça na mesma conversa"),
]


def planejar_html():
    eu = ('<div class="eu">'
          f'<p>{mini(1)}Preciso fazer o relatório de fim de ano da Padaria Pão Quente, para o dono da padaria ler. '
          'Use só as informações abaixo e não invente números.</p>'
          '<ul style="margin-top:10px">'
          f'<li>{mini(2)}Vendas: a padaria vendeu mais em dezembro e em julho. Em dezembro, cresceram as encomendas de panetone e de bolos.</li>'
          '<li>Pães mais vendidos: pão francês, pão de queijo e pão de forma da casa.</li>'
          '<li>Doces e bolos: o bolo de cenoura com chocolate foi o mais pedido nas encomendas. Na vitrine, o sonho e o pudim '
          'venderam bem.</li>'
          '<li>Preços: pão francês R$&nbsp;16,90 o quilo, pão de queijo R$&nbsp;39,90 o quilo, bolo de cenoura R$&nbsp;25,00, sonho R$&nbsp;6,50 '
          'e pudim R$&nbsp;8,00 a fatia.</li>'
          '<li>Equipe: oito funcionários, quatro na produção, três no balcão e a gerente. Em setembro, a equipe fez um curso '
          'de boas práticas.</li>'
          '<li>Planos para 2027: abrir aos domingos à tarde, colocar mesas na calçada e receber encomendas pelo WhatsApp.</li>'
          f'</ul><p style="margin-top:10px">{mini(3)}Antes de fazer o arquivo, me mostre como você vai organizar o relatório: '
          'as partes e o que vai em cada uma.</p></div>')
    plano = (f'<p>{mini(4)}Combinado! O relatório pode ficar assim:</p><ol>'
             '<li><b>Vendas:</b> os meses mais fortes e as encomendas de fim de ano.</li>'
             '<li><b>Produtos mais vendidos,</b> com duas partes, <b>Pães</b> e <b>Doces e bolos</b>, e a tabela de preços.</li>'
             '<li><b>Equipe:</b> quem trabalha na padaria e o curso de boas práticas.</li>'
             '<li><b>Planos para 2027:</b> domingos à tarde, mesas na calçada e encomendas pelo WhatsApp.</li>'
             '</ol><p>Quer que eu monte o arquivo assim?</p>')
    c = chat(eu + resposta_ia(plano), largura=1240)
    return page(IA_CSS, f'<div class="cena">{c}</div>' + es.legenda(PLAN_LEG, 2, largura=1240))


# ---------------------------------------------------------------- 3. pedir o arquivo do Word
ARQ_LEG = [
    ("Peça o arquivo do Word", "diga que quer o relatório num arquivo .docx"),
    ("Os nomes do Word", "com eles a IA entende o pedido, e depois você sabe o que conferir"),
    ("Baixar", "clique no botão ou no link: o arquivo normalmente vai para a pasta Downloads"),
]


def pedir_arquivo_html():
    eu = ('<div class="eu">'
          f'<p>{mini(1)}Pode montar. Faça um <b>arquivo do Word (.docx)</b> com:</p><ul>'
          f'<li>{mini(2)}o nome do relatório com o estilo <span class="wn">Título</span>;</li>'
          '<li>as partes com o estilo <span class="wn">Título 1</span>, e Pães e Doces e bolos com o estilo '
          '<span class="wn">Título 2</span>;</li>'
          '<li>um <span class="wn">sumário automático</span> na primeira página, com as partes começando na página 2;</li>'
          '<li>os preços numa <span class="wn">tabela</span>, com um <span class="wn">estilo de tabela</span>;</li>'
          '<li>o <span class="wn">cabeçalho</span> Padaria Pão Quente e o <span class="wn">número da página</span> embaixo, '
          'no meio;</li>'
          '<li>a primeira página sem cabeçalho e sem número.</li></ul></div>')
    resp = '<p>Pronto! Montei o relatório com o que você pediu:</p>' + cartao_arquivo(ARQUIVO, badge=3)
    c = chat(eu + resposta_ia(resp), largura=1180)
    return page(IA_CSS, f'<div class="cena">{c}</div>' + es.legenda(ARQ_LEG, 3, largura=1180))


# ---------------------------------------------------------------- 4. abrir no Word: Modo de Exibição Protegido
ABRIR_LEG = [
    ("Modo de Exibição Protegido", "o Word abre assim o arquivo que veio da internet: dá para ler, mas não dá para mexer"),
    ("Habilitar Edição", "clique para poder mexer, só em arquivo que você pediu ou que veio de quem você confia"),
]


def abrir_html():
    guias = "".join(f'<span class="g{" arq" if g == "Arquivo" else ""}">{g}</span>' for g in es.GUIAS)
    escudo = ('<svg width="30" height="30" viewBox="0 0 30 30"><path d="M15 3 L25 7 V14 C25 20 20.5 24.5 15 27 '
              'C9.5 24.5 5 20 5 14 V7 Z" fill="#FBBF24" stroke="#92400E" stroke-width="1.8"/>'
              '<path d="M15 9 V16" stroke="#92400E" stroke-width="2.6" stroke-linecap="round"/>'
              '<circle cx="15" cy="20.5" r="1.6" fill="#92400E"/></svg>')
    barra = (f'<div class="protegido">{bd(1)}{escudo}<b>MODO DE EXIBIÇÃO PROTEGIDO</b>'
             '<span>Cuidado — arquivos da Internet podem conter vírus.</span>'
             '<span class="hab on" style="margin-left:auto">Habilitar Edição</span>' + bd(2) +
             '<span style="font-size:20px;color:#6B7280;margin-left:6px">×</span></div>')
    folha = ('<div class="card folha" style="width:640px;margin-top:30px;padding:56px 60px 40px 80px;height:410px;'
             'border-radius:4px 4px 0 0">'
             f'<div class="d-nome">{es.NOME}</div>'
             f'<div style="margin-top:30px"><div class="d-sum-t">Sumário</div>{es.sumario(es.PARTES_FINAL)}</div></div>')
    jan = (f'<div class="card shadow jan" style="width:1460px"><div class="tit2">relatorio-padaria-pao-quente - Word</div>'
           f'<div class="guias">{guias}</div>{barra}<div class="cinza" style="height:440px">{folha}</div></div>')
    return page(IA_CSS, jan + es.legenda(ABRIR_LEG, 2))


# ---------------------------------------------------------------- 5. conferir os títulos e os números
CONF_LEG = [
    ("Painel de Navegação", "na guia Exibir: as partes com estilo de título aparecem no painel"),
    ("Equipe ficou de fora", "a IA só deixou a linha em negrito, sem estilo: clique nela e aplique o Título 1"),
    ("Número inventado", "ninguém disse quanto as vendas cresceram: troque pelo dado certo ou apague"),
]


def conferir_html():
    pagina_ic = '<rect x="8" y="3" width="18" height="27" rx="2" fill="#fff" stroke="#374151" stroke-width="2"/>'

    def ic(desenho):
        return f'<svg width="34" height="34" viewBox="0 0 34 34">{desenho}</svg>'
    modos = ('<div class="gr" style="width:330px"><div class="lin" style="gap:4px;align-items:flex-start">'
             f'<div class="grande">{ic(pagina_ic)}Modo de<br>Leitura</div>'
             f'<div class="grande on">{ic(pagina_ic)}Layout de<br>Impressão</div>'
             f'<div class="grande">{ic(pagina_ic)}Layout<br>da Web</div>'
             '</div><div class="nm">Modos de Exibição</div></div>')
    mostrar = ('<div class="gr" style="width:300px"><div style="display:flex;flex-direction:column;gap:2px">'
               '<div class="chk"><i></i>Régua</div><div class="chk"><i></i>Linhas de Grade</div>'
               '<div class="ctl" style="align-self:flex-start"><div class="chk on"><i>✓</i>Painel de Navegação</div>'
               '<span class="bd" style="right:-48px;top:-5px">1</span></div>'
               '</div><div class="nm">Mostrar</div></div>')
    faixa = modos + mostrar + '<div class="gr" style="flex:1"></div>'
    guias = "".join(f'<span class="g{" arq" if g == "Arquivo" else (" on" if g == "Exibir" else "")}">{g}</span>'
                    for g in es.GUIAS)
    itens = [("Vendas", 1), ("Produtos mais vendidos", 1), ("Pães", 2), ("Doces e bolos", 2), ("Planos para 2027", 1)]
    lista = "".join(f'<div class="it{" n2" if nv == 2 else ""}">{"◢ " if n == "Produtos mais vendidos" else ""}{n}</div>'
                    for n, nv in itens)
    pn = ('<div class="pn"><div class="cab"><span>Navegação</span><span style="color:#6B7280">×</span></div>'
          '<div class="busca">Pesquisar no documento</div>'
          '<div class="abas"><span class="on">Títulos</span><span>Páginas</span><span>Resultados</span></div>'
          f'<div class="lista">{lista}</div><div class="nota-pn">Equipe não aparece no painel</div></div>')
    tabela = ('<table class="tab"><tr><th>Produto</th><th>Preço</th></tr>'
              '<tr><td>Pão francês (kg)</td><td>R$&nbsp;16,90</td></tr><tr><td>Pão de queijo (kg)</td><td>R$&nbsp;39,90</td></tr>'
              '<tr><td>Bolo de cenoura</td><td>R$&nbsp;25,00</td></tr><tr><td>Sonho</td><td>R$&nbsp;6,50</td></tr>'
              '<tr><td>Pudim (fatia)</td><td>R$&nbsp;8,00</td></tr></table>')
    doc = ('<div class="doc2"><div class="folha" style="padding:36px 64px 0 96px">'
           '<div class="d-h1" style="margin-top:0">Vendas</div>'
           '<div class="d-p">Em 2026, a padaria vendeu mais em dezembro e em julho, e as vendas '
           f'<span class="inv">cresceram 18% em relação a 2025</span>{bd(3, "position:relative;display:inline-flex;width:30px;height:30px;font-size:15px;margin-left:6px;vertical-align:middle")}.</div>'
           '<div class="d-h1">Produtos mais vendidos</div><div class="d-h2" style="margin-top:6px">Pães</div>'
           '<div class="d-p">O pão francês é o campeão, seguido do pão de queijo e do pão de forma da casa.</div>'
           '<div class="d-h2">Doces e bolos</div>'
           '<div class="d-p">O bolo de cenoura com chocolate foi o mais pedido. Na vitrine, o sonho e o pudim.</div>'
           f'{tabela}'
           f'<div class="semest"><span class="inv">Equipe</span>{bd(2, "left:-62px;top:-8px")}</div>'
           '<div class="d-p">A padaria terminou o ano com oito funcionários.</div></div></div>')
    jan = (f'<div class="card shadow jan" style="width:1460px"><div class="tit">relatorio-padaria-pao-quente - Word</div>'
           f'<div class="guias">{guias}</div><div class="faixa" style="border-radius:0">{faixa}</div>'
           f'<div class="corpo2" style="height:520px">{pn}{doc}</div></div>')
    return page(IA_CSS + es.PAINEL_CSS, jan + es.legenda(CONF_LEG, 3))


# ---------------------------------------------------------------- 6. conferir o sumário
SUMC_LEG = [
    ("Botão direito no sumário", "clique com o botão direito em cima do sumário"),
    ("Atualizar Campo", "se aparecer, o sumário é automático. Se não aparecer, a IA digitou o sumário: apague e ponha "
                        "um Sumário Automático 1"),
    ("Atualizar o índice inteiro", "e depois OK: o sumário fica igual às partes do relatório"),
]


def conferir_sumario_html():
    folha = ('<div class="card shadow folha" style="width:600px;height:560px;padding:56px 50px 40px 80px">'
             f'<div class="d-nome">{es.NOME}</div>'
             f'<div style="margin-top:30px;position:relative">{bd(1, "left:-62px;top:40px")}'
             f'<div class="d-sum-t">Sumário</div><div class="campo">{es.sumario(es.PARTES_FINAL)}</div></div></div>')
    menu = ('<div class="ctx" style="left:330px;top:250px">'
            '<div class="mi">Recortar</div><div class="mi">Copiar</div>'
            '<div class="mi" style="padding-bottom:2px">Opções de Colagem:</div>'
            '<div class="col"><span>▤</span><span>✎</span><span>A</span></div><div class="sep"></div>'
            f'<div class="mi on">Atualizar Campo{bd(2)}</div>'
            '<div class="mi">Editar Campo...</div><div class="mi">Alternar Códigos de Campo</div><div class="sep"></div>'
            '<div class="mi">Fonte...</div><div class="mi">Parágrafo...</div></div>')
    esq = f'<div style="position:relative;width:660px;height:640px">{folha}{menu}</div>'
    dlg = ('<div class="card shadow dlg" style="margin-top:120px"><div class="bar">Atualizar sumário<span>? ×</span></div>'
           '<div class="txt">O Word está atualizando o sumário. Selecione uma das seguintes opções:</div>'
           '<div class="rad"><i></i>Atualizar apenas os números de página</div>'
           f'<div class="rad on"><i></i>Atualizar o índice inteiro{bd(3)}</div>'
           '<div class="bts"><div class="bt pri">OK</div><div class="bt">Cancelar</div></div></div>')
    corpo = f'<div class="cena" style="gap:60px">{esq}{dlg}</div>'
    return page(IA_CSS + es.ATU_CSS, corpo + es.legenda(SUMC_LEG, 3))


# ---------------------------------------------------------------- 7. pedir ajustes e receber o arquivo de novo
AJ_LEG = [
    ("Peça na mesma conversa", "a IA lembra do que fez: diga o que mudar e peça o arquivo de novo"),
    ("O arquivo novo", "baixe e confira tudo de novo: a IA pode ter mudado o que estava certo"),
]


def ajustes_html():
    eu = (f'<div class="eu"><p>{mini(1)}Deixe o texto de cada parte mais curto, com no máximo três frases, '
          'e mande o arquivo de novo.</p></div>')
    resp = ('<p>Pronto! Aqui está o relatório com as partes mais curtas:</p>'
            + cartao_arquivo("relatorio-padaria-pao-quente-2.docx", badge=2))
    c = chat(eu + resposta_ia(resp), largura=1000)
    return page(IA_CSS, f'<div class="cena">{c}</div>' + es.legenda(AJ_LEG, 2, largura=1000))


# ---------------------------------------------------------------- 8. o relatório conferido
_spec_cr = importlib.util.spec_from_file_location("cr", AQUI.parent / "cabecalho-e-rodape" / "gerar.py")
cr = importlib.util.module_from_spec(_spec_cr)
_spec_cr.loader.exec_module(cr)

FINAL_LEG = [
    ("Página 1", "o nome com o estilo Título e o sumário automático, sem cabeçalho e sem número"),
    ("Cabeçalho", "Padaria Pão Quente, da página 2 em diante"),
    ("Equipe com Título 1", "agora aparece no Painel de Navegação e no sumário"),
    ("Tabela", "com estilo de tabela e os preços conferidos, um por um"),
    ("Número da página", "no meio, embaixo"),
]


def final_html():
    def parte(nome, nivel, texto, badge=None, primeira=False):
        cls = "d-h1" if nivel == 1 else "d-h2"
        est = ' style="margin-top:0"' if primeira else ""
        b = bd(badge, "left:-62px;top:-7px") if badge else ""
        return f'<div class="{cls}"{est}>{b}{nome}</div>' + (f'<div class="d-p">{texto}</div>' if texto else "")
    tabela = ('<div style="position:relative">' + bd(4, "left:-62px;top:6px") +
              '<table class="tab" style="width:270px;font-size:12.5px"><tr><th>Produto</th><th>Preço</th></tr>'
              '<tr><td>Pão francês (kg)</td><td>R$&nbsp;16,90</td></tr><tr><td>Pão de queijo (kg)</td><td>R$&nbsp;39,90</td></tr>'
              '<tr><td>Bolo de cenoura</td><td>R$&nbsp;25,00</td></tr><tr><td>Sonho</td><td>R$&nbsp;6,50</td></tr>'
              '<tr><td>Pudim (fatia)</td><td>R$&nbsp;8,00</td></tr></table></div>')
    texto2 = (parte("Vendas", 1, "Em 2026, a padaria vendeu mais em dezembro e em julho, com as encomendas de panetone "
                                  "e de bolos.", primeira=True)
              + parte("Produtos mais vendidos", 1, "")
              + parte("Pães", 2, "O pão francês é o campeão, seguido do pão de queijo e do pão de forma da casa.")
              + parte("Doces e bolos", 2, "O bolo de cenoura com chocolate foi o mais pedido. Na vitrine, o sonho e o pudim.")
              + tabela
              + parte("Equipe", 1, "Oito funcionários: quatro na produção, três no balcão e a gerente.", badge=3)
              + parte("Planos para 2027", 1, "Abrir aos domingos à tarde, colocar mesas na calçada e receber encomendas "
                                            "pelo WhatsApp."))
    p1 = f'<div>{cr.pagina(cr.p1_html(), cab="", rod="", altura=860)}<div class="cap">Página 1</div></div>'
    p1 = p1.replace('<div class="d-nome">', f'{bd(1, "right:-19px;top:-19px")}<div class="d-nome">', 1)
    cab2 = bd(2, "left:18px;top:24px") + f'<span>{cr.CAB_TEXTO}</span>'
    rod2 = '<span style="position:relative">2' + bd(5, "left:26px;top:-10px") + '</span>'
    p2 = f'<div>{cr.pagina(texto2, cab=cab2, rod=rod2, altura=860)}<div class="cap">Página 2</div></div>'
    leg = "".join(
        f'<div class="li"><span class="bd">{i}</span><div><div class="t">{t}</div><div class="s">{s}</div></div></div>'
        for i, (t, s) in enumerate(FINAL_LEG, start=1))
    return page(IA_CSS + cr.CR_CSS, f'<div class="cena">{p1}{p2}<div class="card shadow leg1">{leg}</div></div>')


PAGINAS = {
    "tres-regras": regras_html,
    "planejar": planejar_html,
    "pedir-arquivo": pedir_arquivo_html,
    "abrir-no-word": abrir_html,
    "conferir-titulos": conferir_html,
    "conferir-sumario": conferir_sumario_html,
    "pedir-ajustes-arquivo": ajustes_html,
    "relatorio-conferido": final_html,
}

if __name__ == "__main__":
    render(PAGINAS, OUT, sys.argv[1:])
