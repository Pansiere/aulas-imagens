"""Imagens da prática "Ofício no Word" (curso do SENAI).

Cenário: a Padaria Pão Quente pede à Prefeitura autorização para pôr mesas na calçada.
O texto do ofício segue o padrão ofício do Manual de Redação da Presidência da República (3ª edição).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parents[2]))
from estilo import page, render  # noqa: E402

OUT = pathlib.Path(__file__).parent / "saida"

DESTINATARIO = [
    "À Senhora",
    "Helena Duarte",
    "Secretária Municipal de Desenvolvimento Urbano",
    "Prefeitura Municipal de Aracruz",
    "Aracruz/ES",
]
TEXTO = [
    "A Padaria Pão Quente, localizada na Rua das Palmeiras, 80, Centro, solicita autorização para colocar "
    "quatro mesas e oito cadeiras na calçada em frente à loja, aos sábados e domingos, das 7h às 12h.",
    "A padaria se compromete a deixar livre um espaço de 1,5 metro para a passagem de pedestres e a manter "
    "a calçada limpa.",
]

COMUM_CSS = """
.bd{display:inline-flex;align-items:center;justify-content:center;width:38px;height:38px;border-radius:50%;
  background:#2563EB;color:#fff;font-weight:800;font-size:18px;border:3px solid #fff;
  box-shadow:0 2px 6px rgba(15,23,42,.25);flex:none;font-family:'Inter',sans-serif;line-height:1}
.leg{padding:30px 32px}
.li{display:flex;gap:16px;align-items:flex-start}
.li + .li{margin-top:20px}
.li .t{font-size:22px;font-weight:800;color:#111827}
.li .s{font-size:17px;color:#6B7280;margin-top:3px;line-height:1.3}
.btn{width:52px;height:48px;border:1.5px solid #E5E7EB;border-radius:7px;background:#fff;display:flex;
  align-items:center;justify-content:center;font-size:23px;color:#111827;flex:none}
"""


def legenda(itens, largura):
    linhas = "".join(
        f'<div class="li"><span class="bd">{i}</span><div><div class="t">{t}</div><div class="s">{s}</div></div></div>'
        for i, (t, s) in enumerate(itens, start=1))
    return f'<div class="card shadow leg" style="width:{largura}px">{linhas}</div>'


def icone_alinhar(tipo, w=26, cor="#374151"):
    """O desenho dos botões de alinhamento do Word: quatro linhas."""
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


# ---------------------------------------------------------------- 1. o modelo do ofício, com as partes
MODELO_CSS = """
.cena{display:flex;gap:46px;justify-content:center;align-items:flex-start}
.folha{width:660px;height:820px;padding:60px 54px 60px 92px;font-family:'Carlito',sans-serif;font-size:17px;
  line-height:1.3;color:#111;border-radius:6px}
.folha .pt{position:relative}
.folha .pt > .bd{position:absolute;left:-72px;top:-8px}
.folha .ln{min-height:22px}
.folha .gap{height:22px}
.folha .dir{text-align:right}
.folha .neg{font-weight:700}
.folha .par{text-align:justify;text-indent:42px;margin-bottom:7px}
.folha .rec{text-indent:42px}
.folha .cen{text-align:center}
"""

PARTES = [
    ("Número", "OFÍCIO Nº, o número e o ano, em maiúsculas"),
    ("Local e data", "alinhados à direita, com ponto no fim"),
    ("Destinatário", "tratamento, nome, cargo e órgão"),
    ("Assunto", "em negrito, em poucas palavras"),
    ("Vocativo", "o cumprimento, com vírgula no fim"),
    ("Texto", "justificado, com recuo no começo de cada parágrafo"),
    ("Fecho", "Atenciosamente, com recuo"),
    ("Assinatura", "nome em maiúsculas e cargo, centralizados"),
]


def modelo_html():
    def pt(n, miolo):
        return f'<div class="pt"><span class="bd">{n}</span>{miolo}</div>'

    gap = '<div class="gap"></div>'
    folha = (
        '<div class="card shadow folha">'
        + pt(1, '<div class="ln">OFÍCIO Nº 12/2026</div>') + gap
        + pt(2, '<div class="ln dir">Aracruz, 14 de dezembro de 2026.</div>') + gap
        + pt(3, "".join(f'<div class="ln">{linha}</div>' for linha in DESTINATARIO)) + gap
        + pt(4, '<div class="ln neg">Assunto: Mesas e cadeiras na calçada.</div>') + gap
        + pt(5, '<div class="ln">Senhora Secretária,</div>') + gap
        + pt(6, "".join(f'<div class="par">{p}</div>' for p in TEXTO))
        + pt(7, '<div class="ln rec">Atenciosamente,</div>') + gap + gap
        + pt(8, '<div class="ln cen">MARINA SOUZA</div><div class="ln cen">Gerente da Padaria Pão Quente</div>')
        + '</div>')
    return page(COMUM_CSS + MODELO_CSS, f'<div class="cena">{folha}{legenda(PARTES, 560)}</div>')


# ---------------------------------------------------------------- 2. os botões da guia Página Inicial
FAIXA_CSS = """
.jan{width:1460px;margin:0 auto;border-radius:16px}
.tit{height:50px;background:#2B579A;border-radius:16px 16px 0 0;display:flex;align-items:center;justify-content:center;
  color:#fff;font-weight:600;font-size:18px}
.guias{display:flex;gap:4px;align-items:flex-end;padding:0 18px;background:#F3F3F3;height:58px}
.guias span{font-size:19px;color:#374151;padding:9px 14px 11px}
.guias .arq{background:#2B579A;color:#fff;border-radius:7px 7px 0 0;font-weight:600}
.guias .on{color:#2B579A;font-weight:700;border-bottom:3px solid #2B579A}
.faixa{display:flex;background:#FAFAFA;height:206px;border-radius:0 0 16px 16px;padding:0 4px}
.gr{display:flex;flex-direction:column;justify-content:space-between;padding:22px 20px 12px;border-right:1px solid #E5E7EB}
.gr:last-child{border-right:none}
.gr .nm{font-size:15px;color:#6B7280;text-align:center}
.lin{display:flex;gap:10px;align-items:center}
.ctl{position:relative;display:inline-flex}
.ctl > .bd{position:absolute;top:-21px;right:-17px;z-index:5}
.box{height:46px;border:1.5px solid #CBD5E1;border-radius:7px;background:#fff;display:flex;align-items:center;
  justify-content:space-between;padding:0 12px 0 14px;font-size:20px;color:#111827;gap:10px}
.box i{font-style:normal;color:#6B7280;font-size:14px}
.colar{display:flex;flex-direction:column;align-items:center;gap:8px;font-size:16px;color:#374151;margin-top:4px}
.colar .ic{width:46px;height:56px;border-radius:7px;background:#E5E7EB;position:relative}
.colar .ic:after{content:"";position:absolute;left:10px;top:12px;width:26px;height:32px;border-radius:4px;background:#fff;border:1.5px solid #9CA3AF}
.estilo{width:108px;height:96px;border:1.5px solid #E5E7EB;border-radius:7px;background:#fff;display:flex;flex-direction:column;
  align-items:center;justify-content:center;gap:6px}
.estilo b{font-size:20px;font-weight:500;color:#111827}
.estilo span{font-size:13px;color:#6B7280}
.ed{display:flex;flex-direction:column;gap:6px;margin-top:2px}
.ed .op{display:flex;align-items:center;gap:10px;font-size:17px;color:#374151;padding:5px 10px;border-radius:6px}
.ed .op.aberto{background:#E5EDFB;color:#1E3A8A;font-weight:600}
.menu{position:absolute;right:-14px;top:46px;width:390px;background:#fff;border:1.5px solid #CBD5E1;border-radius:10px;
  box-shadow:0 14px 30px rgba(15,23,42,.18);padding:6px;z-index:6}
.menu .mi{font-size:17px;color:#374151;padding:10px 14px;border-radius:7px;position:relative}
.menu .mi.on{background:#DBEAFE;color:#1D4ED8;font-weight:800}
.menu .mi.on > .bd{position:absolute;left:-26px;top:2px}
.legenda2{display:grid;grid-template-columns:repeat(4,1fr);gap:18px 26px;margin:130px auto 0;width:1460px;padding:30px 34px}
.legenda2 .li + .li{margin-top:0}
"""

FAIXA_LEGENDA = [
    ("Selecionar Tudo", "marca o texto inteiro, para mudar tudo de uma vez"),
    ("Letra", "o nome da letra, como Calibri"),
    ("Tamanho", "o tamanho da letra, como 12"),
    ("Negrito", "deixa a letra mais grossa"),
    ("Alinhar à Esquerda", "o texto encostado na margem da esquerda"),
    ("Centralizar", "o texto no meio da folha"),
    ("Alinhar à Direita", "o texto encostado na margem da direita"),
    ("Justificar", "as linhas retas dos dois lados"),
]


def bd(n):
    return f'<span class="bd">{n}</span>'


def faixa_html():
    lupa = ('<svg width="20" height="20" viewBox="0 0 20 20"><circle cx="8" cy="8" r="5.5" fill="none" stroke="#374151" '
            'stroke-width="2"/><path d="M12.5 12.5 L18 18" stroke="#374151" stroke-width="2.2" stroke-linecap="round"/></svg>')
    troca = ('<svg width="22" height="20" viewBox="0 0 22 20"><text x="0" y="9" font-family="Inter" font-size="9" fill="#374151">ab</text>'
             '<text x="9" y="19" font-family="Inter" font-size="9" fill="#2563EB">ac</text></svg>')
    seta = ('<svg width="18" height="20" viewBox="0 0 18 20"><path d="M3 2 L3 16 L7 12.5 L10 18 L12.5 17 L9.5 11 L15 11 Z" '
            'fill="#374151"/></svg>')
    guias = ('<div class="guias"><span class="arq">Arquivo</span><span class="on">Página Inicial</span><span>Inserir</span>'
             '<span>Design</span><span>Layout</span><span>Referências</span><span>Revisão</span><span>Exibir</span></div>')
    transf = ('<div class="gr" style="width:132px"><div class="colar"><div class="ic"></div>Colar</div>'
              '<div class="nm">Transferência</div></div>')
    fonte = (
        '<div class="gr" style="width:330px"><div>'
        f'<div class="lin"><div class="ctl">{bd(2)}<div class="box" style="width:196px">Calibri<i>▼</i></div></div>'
        f'<div class="ctl">{bd(3)}<div class="box" style="width:76px">12<i>▼</i></div></div></div>'
        '<div class="lin" style="margin-top:30px">'
        f'<div class="ctl">{bd(4)}<div class="btn" style="font-weight:800">N</div></div>'
        '<div class="btn" style="font-style:italic;font-family:serif">I</div>'
        '<div class="btn" style="text-decoration:underline">S</div>'
        '<div class="btn" style="flex-direction:column;gap:0;font-weight:700;line-height:1">A<span style="width:22px;height:4px;background:#DC2626;margin-top:2px"></span></div>'
        '</div></div><div class="nm">Fonte</div></div>')
    paragrafo = (
        '<div class="gr" style="width:300px"><div>'
        '<div class="lin" style="height:46px;padding-left:6px">'
        + "".join('<svg width="34" height="26" viewBox="0 0 34 26"><circle cx="4" cy="5" r="2.5" fill="#374151"/>'
                  '<circle cx="4" cy="13" r="2.5" fill="#374151"/><circle cx="4" cy="21" r="2.5" fill="#374151"/>'
                  '<path d="M11 5 H30 M11 13 H30 M11 21 H30" stroke="#374151" stroke-width="2.2"/></svg>' for _ in range(1))
        + '</div><div class="lin" style="margin-top:30px">'
        + "".join(f'<div class="ctl">{bd(n)}<div class="btn">{icone_alinhar(t)}</div></div>'
                  for n, t in ((5, "esq"), (6, "cen"), (7, "dir"), (8, "just")))
        + '</div></div><div class="nm">Parágrafo</div></div>')
    estilos = ('<div class="gr" style="width:270px"><div class="lin">'
               '<div class="estilo"><b>AaBbCc</b><span>Normal</span></div>'
               '<div class="estilo"><b style="color:#2B579A">AaBbCc</b><span>Título 1</span></div>'
               '</div><div class="nm">Estilos</div></div>')
    edicao = (
        '<div class="gr" style="width:300px"><div class="ed">'
        f'<div class="op">{lupa}Localizar</div><div class="op">{troca}Substituir</div>'
        f'<div class="ctl"><div class="op aberto">{seta}Selecionar ▾</div>'
        '<div class="menu">'
        f'<div class="mi on">Selecionar Tudo{bd(1)}</div>'
        '<div class="mi">Selecionar Objetos</div>'
        '<div class="mi">Selecionar Todo o Texto com Formatação Semelhante</div>'
        '<div class="mi">Painel de Seleção...</div>'
        '</div></div></div><div class="nm">Edição</div></div>')
    janela = (f'<div class="card shadow jan"><div class="tit">Documento1 - Word</div>{guias}'
              f'<div class="faixa">{transf}{fonte}{paragrafo}{estilos}{edicao}</div></div>')
    leg = "".join(
        f'<div class="li"><span class="bd">{i}</span><div><div class="t">{t}</div><div class="s">{s}</div></div></div>'
        for i, (t, s) in enumerate(FAIXA_LEGENDA, start=1))
    return page(COMUM_CSS + FAIXA_CSS, janela + f'<div class="card shadow legenda2">{leg}</div>')


# ---------------------------------------------------------------- 3. os quatro alinhamentos
ALIN_CSS = """
.quatro{display:flex;gap:28px;justify-content:center}
.al{width:338px;padding:24px 24px 24px;display:flex;flex-direction:column}
.al .cab{display:flex;align-items:center;gap:14px}
.al .nome{font-size:22px;font-weight:800;color:#111827}
.papel{margin-top:18px;background:#F8FAFC;border:1.5px solid #E2E8F0;border-radius:10px;padding:16px 18px;
  font-family:'Carlito',sans-serif;font-size:17px;line-height:1.32;color:#111;height:176px}
.uso{margin-top:16px;font-size:17.5px;color:#4B5563;line-height:1.38}
.uso b{color:#111827}
"""

EXEMPLO = ("A Padaria Pão Quente solicita autorização para colocar quatro mesas e oito cadeiras "
           "na calçada em frente à loja, aos sábados e domingos.")

ALINHAMENTOS = [
    ("esq", "left", "Alinhar à Esquerda", "<b>No ofício:</b> número, destinatário, assunto e vocativo. O Word já começa assim."),
    ("cen", "center", "Centralizar", "<b>No ofício:</b> a assinatura, com o nome e o cargo."),
    ("dir", "right", "Alinhar à Direita", "<b>No ofício:</b> o local e a data."),
    ("just", "justify", "Justificar", "<b>No ofício:</b> o texto. As linhas ficam retas dos dois lados."),
]


def alinhamentos_html():
    cards = "".join(
        f'<div class="card shadow al"><div class="cab"><div class="btn">{icone_alinhar(t)}</div>'
        f'<div class="nome">{nome}</div></div>'
        f'<div class="papel" style="text-align:{css}">{EXEMPLO}</div><div class="uso">{uso}</div></div>'
        for t, css, nome, uso in ALINHAMENTOS)
    nota = ('<div class="nota" style="font-size:21px">Para alinhar um parágrafo, clique em qualquer lugar dele e aperte o botão. '
            '<b>Não precisa selecionar.</b></div>')
    return page(COMUM_CSS + ALIN_CSS, f'<div class="quatro">{cards}</div>{nota}')


# ---------------------------------------------------------------- 4. salvar também em PDF
FOLHA_ARQ = ('<path d="M8 3 h29 l17 17 v49 a4 4 0 0 1 -4 4 h-42 a4 4 0 0 1 -4 -4 v-62 a4 4 0 0 1 4 -4 z" fill="#fff" '
             'stroke="#CBD5E1" stroke-width="2.5" stroke-linejoin="round"/>'
             '<path d="M37 3 v13 a4 4 0 0 0 4 4 h13" fill="#EEF2F6" stroke="#CBD5E1" stroke-width="2.5" stroke-linejoin="round"/>')
CORES = {"docx": "#2563EB", "pdf": "#DC2626"}


def arq(ext, w=60):
    h = round(w * 76 / 60)
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 60 76" style="flex:none">{FOLHA_ARQ}'
            f'<rect x="1" y="40" width="46" height="21" rx="5" fill="{CORES[ext]}"/>'
            f'<text x="24" y="55.5" font-family="Inter" font-size="13" font-weight="800" fill="#fff" '
            f'text-anchor="middle">{ext.upper()}</text></svg>')


def pasta(w=24):
    h = round(w * 52 / 64)
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 64 52" style="flex:none">'
            '<path d="M3 9 a5 5 0 0 1 5 -5 h15 l6 7 h27 a5 5 0 0 1 5 5 v27 a5 5 0 0 1 -5 5 h-48 a5 5 0 0 1 -5 -5 z" '
            'fill="#F59E0B"/><path d="M3 19 h58 v24 a5 5 0 0 1 -5 5 h-48 a5 5 0 0 1 -5 -5 z" fill="#FCD34D"/></svg>')


PDF_CSS = """
.cena{display:flex;gap:40px;justify-content:center;align-items:flex-start}
.dlg{width:930px;border-radius:14px}
.dlg .tb{height:50px;display:flex;align-items:center;justify-content:space-between;padding:0 20px;font-size:17px;
  font-weight:600;color:#111827;border-bottom:1px solid #E5E7EB}
.dlg .tb i{font-style:normal;font-weight:400;color:#6B7280;font-size:20px}
.dlg .end{margin:14px 20px;height:42px;border:1.5px solid #CBD5E1;border-radius:7px;display:flex;align-items:center;
  padding:0 14px;font-size:16.5px;color:#374151;gap:10px}
.dlg .meio{display:flex;height:150px;border-top:1px solid #E5E7EB;border-bottom:1px solid #E5E7EB}
.dlg .nav{width:230px;border-right:1px solid #E5E7EB;padding:10px}
.dlg .nav div{display:flex;gap:10px;align-items:center;font-size:16px;color:#374151;padding:6px 10px;border-radius:6px}
.dlg .nav .on{background:#E5EDFB;color:#1E3A8A;font-weight:600}
.dlg .lista{flex:1;padding:14px 18px;font-size:15.5px;color:#9CA3AF}
.dlg .camp{padding:18px 20px 20px}
.dlg .lin{display:flex;align-items:center;gap:14px;margin-bottom:12px}
.dlg .rot{width:160px;font-size:17px;color:#111827;text-align:right;flex:none}
.dlg .inp{flex:1;height:44px;border:1.5px solid #CBD5E1;border-radius:7px;display:flex;align-items:center;
  padding:0 14px;font-size:17px;color:#111827;justify-content:space-between;position:relative}
.dlg .inp.foco{border:2.5px solid #2563EB}
.dlg .inp i{font-style:normal;color:#6B7280;font-size:13px}
.dlg .inp > .bd{position:absolute;right:-24px;top:-22px;z-index:7}
.menu{position:absolute;left:-2.5px;right:-2.5px;top:44px;background:#fff;border:1.5px solid #CBD5E1;border-radius:8px;
  box-shadow:0 14px 30px rgba(15,23,42,.18);padding:5px;z-index:6}
.menu div{padding:8px 12px;font-size:16px;color:#374151;border-radius:6px;position:relative}
.menu .on{background:#2563EB;color:#fff;font-weight:700}
.menu .on > .bd{position:absolute;right:-26px;top:-2px}
.opcoes{height:204px;display:flex;justify-content:space-between;align-items:flex-start;padding:6px 0 0 174px;font-size:15.5px;color:#6B7280}
.bts{display:flex;justify-content:flex-end;gap:12px}
.bt{padding:11px 30px;border-radius:7px;font-size:17px;border:1.5px solid #CBD5E1;background:#fff;color:#111827;position:relative}
.bt.pri{background:#2563EB;border-color:#2563EB;color:#fff;font-weight:700}
.bt > .bd{position:absolute;right:-22px;top:-24px}
.res{width:420px;padding:28px 30px}
.res .tt{font-size:24px;font-weight:800;color:#111827}
.res .sb{font-size:17px;color:#6B7280;margin-top:4px;line-height:1.35}
.res .ar{display:flex;gap:18px;align-items:center;margin-top:26px}
.res .fn{font-family:'Liberation Mono',monospace;font-size:16px;color:#111827;white-space:nowrap}
.res .ds{font-size:17px;color:#4B5563;margin-top:5px;line-height:1.35}
.legp{margin-top:30px;border-top:1px solid #E5E7EB;padding-top:24px}
"""


def pdf_html():
    tipos = ['Documento do Word (*.docx)', 'Documento do Word 97-2003 (*.doc)', 'Modelo do Word (*.dotx)',
             f'PDF (*.pdf){bd(2)}', 'Texto sem Formatação (*.txt)']
    menu = "".join(f'<div class="{"on" if t.startswith("PDF") else ""}">{t}</div>' for t in tipos)
    dialogo = (
        '<div class="card shadow dlg"><div class="tb">Salvar como<i>✕</i></div>'
        f'<div class="end">{pasta(22)}Este Computador › Documentos › Informática Avançada</div>'
        '<div class="meio"><div class="nav">'
        f'<div>{pasta(22)}Área de Trabalho</div><div class="on">{pasta(22)}Documentos</div>'
        f'<div>{pasta(22)}Downloads</div><div>{pasta(22)}Imagens</div></div>'
        '<div class="lista"></div></div>'
        '<div class="camp">'
        f'<div class="lin"><div class="rot">Nome do arquivo:</div><div class="inp">oficio-padaria-ana{bd(1)}</div></div>'
        f'<div class="lin"><div class="rot">Tipo:</div><div class="inp foco">PDF (*.pdf)<i>▼</i><div class="menu">{menu}</div></div></div>'
        '<div class="opcoes"></div>'
        f'<div class="bts"><div class="bt pri">Salvar{bd(3)}</div><div class="bt">Cancelar</div></div>'
        '</div></div>')
    resultado = (
        '<div class="card shadow res"><div class="tt">Os dois arquivos</div>'
        '<div class="sb">Na pasta, ficam dois arquivos com o mesmo nome e extensões diferentes.</div>'
        f'<div class="ar">{arq("docx", 62)}<div><div class="fn">oficio-padaria-ana.docx</div>'
        '<div class="ds">Documento do Word: você ainda pode mudar o texto.</div></div></div>'
        f'<div class="ar">{arq("pdf", 62)}<div><div class="fn">oficio-padaria-ana.pdf</div>'
        '<div class="ds">PDF: pronto para enviar ou imprimir, do jeito que está.</div></div></div>'
        '<div class="legp">'
        + "".join(f'<div class="li"><span class="bd">{i}</span><div><div class="t">{t}</div><div class="s">{s}</div></div></div>'
                  for i, (t, s) in enumerate([("Nome do arquivo", "o mesmo nome do .docx"),
                                              ("Tipo", "escolha PDF (*.pdf)"),
                                              ("Salvar", "o Word cria o PDF na pasta")], start=1))
        + '</div></div>')
    return page(COMUM_CSS + PDF_CSS, f'<div class="cena">{dialogo}{resultado}</div>')


PAGINAS = {
    "modelo-do-oficio": modelo_html,
    "botoes-de-formatacao": faixa_html,
    "alinhamentos": alinhamentos_html,
    "salvar-em-pdf": pdf_html,
}

if __name__ == "__main__":
    render(PAGINAS, OUT, sys.argv[1:])
