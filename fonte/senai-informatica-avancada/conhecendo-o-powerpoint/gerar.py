"""Imagens do artigo "Conhecendo o PowerPoint" e da prática dos slides do perfil profissional (curso do SENAI).

A janela segue o desenho da janela do Word dos outros conjuntos, com a cor do PowerPoint.
O perfil de exemplo é de uma aluna fictícia, Ana Souza, sem dado pessoal.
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
GUIAS_PP = ["Arquivo", "Página Inicial", "Inserir", "Design", "Transições", "Animações", "Apresentação de Slides",
            "Revisão", "Exibir"]
TEMA = "#0E7C86"

PP_CSS = es.COMUM_CSS + f"""
.pp .tit{{background:#C43E1C}}
.pp .guias .arq{{background:#C43E1C}}
.pp .guias .on{{color:#C43E1C;border-bottom-color:#C43E1C}}
.cena{{display:flex;gap:34px;justify-content:center;align-items:flex-start}}
.area{{display:flex;gap:18px;background:#E5E7EB;border-radius:0 0 16px 16px;padding:18px;position:relative}}
.mini-col{{width:190px;display:flex;flex-direction:column;gap:14px;position:relative}}
.mini-l{{display:flex;gap:8px;align-items:flex-start;font-size:14px;color:#4B5563;font-weight:700}}
.sl{{background:#fff;position:relative;overflow:hidden;font-family:'Inter',sans-serif;color:#111827;
  box-shadow:0 1px 3px rgba(15,23,42,.25)}}
.sl.sel{{outline:3px solid #C43E1C;outline-offset:2px}}
.ph{{position:absolute;border:1.5px dashed #9CA3AF;display:flex;align-items:center;justify-content:center;color:#6B7280;
  text-align:center;padding:6px}}
.ph.esq{{justify-content:flex-start;align-items:flex-start;text-align:left}}
.ttl{{position:absolute;font-weight:700;color:#111827;line-height:1.15}}
.bul{{position:absolute;color:#1F2937;line-height:1.5}}
.bul div::before{{content:"•";margin-right:10px}}
.tema-faixa{{position:absolute;left:0;top:0;bottom:0;background:{TEMA}}}
.ic-pp{{position:absolute;display:flex;align-items:center;justify-content:center}}
.menu{{position:absolute;background:#fff;border:1.5px solid #CBD5E1;border-radius:12px;
  box-shadow:0 18px 36px rgba(15,23,42,.2);padding:10px;z-index:7}}
.menu .mi{{font-size:16.5px;color:#374151;padding:9px 12px;border-radius:7px;display:flex;align-items:center;gap:10px;
  white-space:nowrap;position:relative}}
.menu .mi.on{{background:#DBEAFE;color:#1D4ED8;font-weight:800;box-shadow:inset 0 0 0 2px #60A5FA}}
.lay{{display:grid;grid-template-columns:repeat(2,150px);gap:12px 14px}}
.lay .op{{display:flex;flex-direction:column;align-items:center;gap:6px;font-size:14.5px;color:#374151;padding:6px;
  border-radius:8px;position:relative;text-align:center}}
.lay .op.on{{background:#DBEAFE;color:#1D4ED8;font-weight:800;box-shadow:inset 0 0 0 2px #60A5FA}}
.tm{{width:96px;height:56px;border-radius:4px;border:1.5px solid #D1D5DB;position:relative;overflow:hidden;background:#fff;flex:none}}
.tm.on{{border:3px solid #2563EB}}
.var{{width:52px;height:34px;border-radius:3px;border:1.5px solid #D1D5DB;overflow:hidden;display:flex;flex-direction:column;flex:none}}
.var i{{flex:1;display:block}}
.marca{{font-size:44px;font-weight:900;line-height:1}}
"""


def janela_pp(guia_on, faixa, largura, badge_guia=None, altura=None):
    jan = es.janela(guia_on, faixa, largura, titulo="Apresentação1 - PowerPoint", badge_guia=badge_guia,
                    altura=altura, lista=GUIAS_PP)
    return f'<div class="pp">{jan}</div>'


def ic(desenho, w=30, vb=30):
    return f'<svg width="{w}" height="{w}" viewBox="0 0 {vb} {vb}">{desenho}</svg>'


SLIDE_IC = ('<rect x="3" y="6" width="24" height="17" rx="2" fill="#fff" stroke="#374151" stroke-width="2"/>'
            '<path d="M8 12 H22 M8 17 H17" stroke="#C43E1C" stroke-width="2"/>')
ICONES = {
    "pessoa": '<circle cx="15" cy="10" r="5" fill="none" stroke="{c}" stroke-width="2.4"/>'
              '<path d="M5 27 C6 19 24 19 25 27" fill="none" stroke="{c}" stroke-width="2.4"/>',
    "documento": '<rect x="7" y="3" width="16" height="24" rx="2" fill="none" stroke="{c}" stroke-width="2.4"/>'
                 '<path d="M11 10 H19 M11 15 H19 M11 20 H16" stroke="{c}" stroke-width="2.2"/>',
    "alvo": '<circle cx="15" cy="15" r="11" fill="none" stroke="{c}" stroke-width="2.4"/>'
            '<circle cx="15" cy="15" r="6" fill="none" stroke="{c}" stroke-width="2.4"/><circle cx="15" cy="15" r="2" fill="{c}"/>',
    "computador": '<rect x="4" y="6" width="22" height="14" rx="2" fill="none" stroke="{c}" stroke-width="2.4"/>'
                  '<path d="M10 25 H20 M15 20 V25" stroke="{c}" stroke-width="2.4"/>',
}


def icone(nome, tam, cor=TEMA):
    return f'<svg width="{tam}" height="{tam}" viewBox="0 0 30 30">{ICONES[nome].format(c=cor)}</svg>'


def slide(w, conteudo, cls=""):
    h = round(w * 9 / 16)
    return f'<div class="sl {cls}" style="width:{w}px;height:{h}px">{conteudo}</div>'


def slide_titulo_vazio(w):
    s = w / 880
    return (f'<div class="ph" style="left:{90*s}px;top:{150*s}px;width:{700*s}px;height:{120*s}px;font-size:{40*s}px">'
            f'Clique para adicionar um título</div>'
            f'<div class="ph" style="left:{150*s}px;top:{290*s}px;width:{580*s}px;height:{70*s}px;font-size:{22*s}px">'
            f'Clique para adicionar um subtítulo</div>')


def com_tema(w, titulo, linhas=None, icone_nome=None, capa=False, sub=None):
    """Um slide do perfil de exemplo, com o tema escolhido (faixa colorida à esquerda)."""
    s = w / 880
    out = f'<div class="tema-faixa" style="width:{26*s}px"></div>'
    if capa:
        out += (f'<div style="position:absolute;left:0;right:0;top:0;height:{300*s}px;background:{TEMA}"></div>'
                f'<div class="ttl" style="left:{80*s}px;top:{150*s}px;font-size:{60*s}px;color:#fff">{titulo}</div>'
                f'<div class="ttl" style="left:{82*s}px;top:{335*s}px;font-size:{28*s}px;font-weight:500;color:#374151">'
                f'{sub}</div>')
        return out
    out += (f'<div class="ttl" style="left:{70*s}px;top:{50*s}px;font-size:{40*s}px;color:{TEMA}">{titulo}</div>')
    if linhas:
        out += (f'<div class="bul" style="left:{74*s}px;top:{150*s}px;font-size:{25*s}px">'
                + "".join(f"<div>{t}</div>" for t in linhas) + "</div>")
    if icone_nome:
        out += f'<div class="ic-pp" style="right:{60*s}px;top:{150*s}px">{icone(icone_nome, int(170*s))}</div>'
    return out


# ---------------------------------------------------------------- 1. a tela do PowerPoint
TELA_LEG = [
    ("As guias e a faixa", "os botões ficam em cima, como no Word"),
    ("As miniaturas", "cada slide aparece pequeno, à esquerda; clique num para abrir"),
    ("O slide", "a página que você está montando"),
    ("Clique para adicionar", "clique na caixa e digite: o texto de exemplo some"),
]


def faixa_inicial(novo_on=False, badge_novo=None, layout_badge=None):
    novo_cls = "grande on" if novo_on else "grande"
    bn = f'<span class="bd ab" style="right:-18px;top:-16px">{badge_novo}</span>' if badge_novo else ""
    bl = f'<span class="bd ab" style="right:-22px;top:-16px">{layout_badge}</span>' if layout_badge else ""
    colar = ('<div class="gr" style="width:110px"><div class="grande">'
             + ic('<rect x="6" y="5" width="18" height="22" rx="3" fill="#fff" stroke="#374151" stroke-width="2"/>'
                  '<rect x="11" y="2" width="8" height="6" rx="2" fill="#9CA3AF"/>', 34)
             + 'Colar</div><div class="nm">Área de Transferência</div></div>')
    slides = (f'<div class="gr" style="width:270px"><div style="display:flex;gap:10px;align-items:flex-start">'
              f'<div style="position:relative"><div class="{novo_cls}">{ic(SLIDE_IC, 36)}Novo<br>Slide ▾</div>{bn}</div>'
              f'<div style="display:flex;flex-direction:column;gap:2px;position:relative">'
              f'<div class="pq">{ic(SLIDE_IC, 24)}Layout ▾</div><div class="pq">{ic(SLIDE_IC, 24)}Redefinir</div>{bl}</div>'
              '</div><div class="nm">Slides</div></div>')
    fonte = ('<div class="gr" style="width:300px"><div style="display:flex;flex-direction:column;gap:8px">'
             '<div class="lin"><div class="box" style="width:170px">Aptos <i>▼</i></div>'
             '<div class="box" style="width:70px">18 <i>▼</i></div></div>'
             '<div class="lin"><div class="btn" style="font-weight:900">N</div><div class="btn" style="font-style:italic">I</div>'
             '<div class="btn" style="text-decoration:underline">S</div></div></div><div class="nm">Fonte</div></div>')
    return colar + slides + fonte + '<div class="gr" style="flex:1"></div>'


def tela_html():
    jan = janela_pp("Página Inicial", faixa_inicial(), 1460)
    jan = jan.replace('<div class="guias">', '<div class="guias" style="position:relative">'
                      '<span class="bd ab" style="left:300px;top:-22px">1</span>', 1)
    miniatura = (f'<div class="mini-l">1 {slide(150, slide_titulo_vazio(150), "sel")}</div>')
    grande = slide(880, slide_titulo_vazio(880)
                   + '<span class="bd ab" style="left:66px;top:132px">4</span>')
    area = (f'<div class="area"><div class="mini-col">{miniatura}'
            '<span class="bd ab" style="left:150px;top:-14px">2</span></div>'
            f'<div style="position:relative;margin:0 auto">{grande}'
            '<span class="bd ab" style="right:-14px;top:-14px">3</span></div></div>')
    jan = jan.replace("</div></div></div>", f"</div></div>{area}</div>", 1) if False else jan
    corpo = f'<div style="position:relative">{jan}<div style="margin-top:-6px">{area}</div></div>'
    return page(PP_CSS, corpo + es.legenda(TELA_LEG, 4))


# ---------------------------------------------------------------- 2. slide novo e layout
NOVO_LEG = [
    ("Novo Slide", "clique na metade de baixo, com a setinha, para escolher o layout"),
    ("Título e Conteúdo", "o layout com um título e uma lista de tópicos"),
    ("Layout", "troca o layout de um slide que já existe"),
]


def miniatura_layout(tipo):
    s = '<div class="sl" style="width:132px;height:74px;box-shadow:none;border:1.5px solid #D1D5DB">'
    if tipo == "titulo":
        s += ('<div class="ph" style="left:16px;top:20px;width:100px;height:18px"></div>'
              '<div class="ph" style="left:30px;top:44px;width:72px;height:10px"></div>')
    elif tipo == "conteudo":
        s += ('<div class="ph" style="left:10px;top:8px;width:112px;height:14px"></div>'
              '<div class="ph" style="left:10px;top:27px;width:112px;height:38px"></div>')
    elif tipo == "somente":
        s += '<div class="ph" style="left:10px;top:8px;width:112px;height:14px"></div>'
    return s + "</div>"


def novo_html():
    jan = janela_pp("Página Inicial", faixa_inicial(novo_on=True, badge_novo=1, layout_badge=3), 1100)
    ops = [("titulo", "Slide de Título", False), ("conteudo", "Título e Conteúdo", True),
           ("somente", "Somente Título", False), ("branco", "Em branco", False)]
    grade = "".join(
        f'<div class="op{" on" if on else ""}">{miniatura_layout(t)}{n}'
        + ('<span class="bd ab" style="right:-16px;top:-16px">2</span>' if on else "") + '</div>'
        for t, n, on in ops)
    menu = f'<div class="menu" style="left:118px;top:252px"><div class="lay">{grade}</div></div>'
    s = 520 / 880
    conteudo = (f'<div class="ph esq" style="left:{50*s}px;top:{30*s}px;width:{780*s}px;height:{90*s}px;'
                f'font-size:{34*s}px;align-items:center">Clique para adicionar um título</div>'
                f'<div class="ph esq" style="left:{50*s}px;top:{140*s}px;width:{780*s}px;height:{320*s}px;'
                f'font-size:{22*s}px">• Clique para adicionar texto</div>')
    novo = slide(520, conteudo)
    dir_ = f'<div style="position:absolute;left:520px;top:330px">{novo}<div class="cap">O slide novo, com o layout Título e Conteúdo</div></div>'
    esq = f'<div style="position:relative;width:1100px;height:660px;margin:0 auto">{jan}{menu}{dir_}</div>'
    return page(PP_CSS, esq + es.legenda(NOVO_LEG, 3))


# ---------------------------------------------------------------- 3. temas
TEMA_LEG = [
    ("Design", "a guia dos temas"),
    ("Temas", "pare o mouse num tema para ver como fica e clique para escolher"),
    ("Variantes", "as cores do mesmo tema"),
]


def mini_tema(cor, fundo="#fff", on=False, badge=None):
    b = f'<span class="bd ab" style="right:-18px;top:-18px">{badge}</span>' if badge else ""
    return (f'<div style="position:relative">{b}<div class="tm{" on" if on else ""}" style="background:{fundo}">'
            f'<div style="position:absolute;left:0;top:0;bottom:0;width:10px;background:{cor}"></div>'
            f'<div style="position:absolute;left:18px;top:16px;width:58px;height:7px;background:{cor};border-radius:2px"></div>'
            f'<div style="position:absolute;left:18px;top:30px;width:40px;height:5px;background:#9CA3AF;border-radius:2px"></div>'
            '</div></div>')


def temas_html():
    temas = [("#6B7280", "#fff", False), (TEMA, "#fff", True), ("#B45309", "#FFFBEB", False), ("#7C3AED", "#fff", False),
             ("#15803D", "#F0FDF4", False), ("#BE123C", "#fff", False)]
    gal = "".join(mini_tema(c, f, on, 2 if on else None) for c, f, on in temas)
    grupo_temas = (f'<div class="gr" style="width:700px"><div style="display:flex;gap:12px;align-self:center">{gal}</div>'
                   '<div class="nm">Temas</div></div>')
    variantes = "".join(
        f'<div class="var">' + "".join(f'<i style="background:{c}"></i>' for c in cores) + '</div>'
        for cores in [(TEMA, "#fff"), ("#1D4ED8", "#fff"), ("#B91C1C", "#fff"), ("#111827", "#F9FAFB")])
    grupo_var = (f'<div class="gr" style="width:300px"><div style="display:flex;gap:10px;align-self:center;position:relative">'
                 f'{variantes}<span class="bd ab" style="right:-24px;top:-28px">3</span></div>'
                 '<div class="nm">Variantes</div></div>')
    jan = janela_pp("Design", grupo_temas + grupo_var + '<div class="gr" style="flex:1"></div>', 1300, badge_guia=1)
    capa = slide(640, com_tema(640, "Ana Souza", capa=True, sub="Perfil profissional"))
    corpo = (f'<div style="display:flex;justify-content:center">{jan}</div>'
             f'<div class="cena" style="margin-top:34px"><div>{capa}<div class="cap">O primeiro slide com o tema escolhido</div></div></div>')
    return page(PP_CSS, corpo + es.legenda(TEMA_LEG, 3))


# ---------------------------------------------------------------- 4. texto curto
def texto_html():
    w = 640
    s = w / 880
    longo = (f'<div class="tema-faixa" style="width:{26*s}px"></div>'
             f'<div class="ttl" style="left:{70*s}px;top:{50*s}px;font-size:{40*s}px;color:{TEMA}">Quem sou eu</div>'
             f'<div style="position:absolute;left:{74*s}px;right:{50*s}px;top:{140*s}px;font-size:{19*s}px;line-height:1.45;'
             f'color:#1F2937">Meu nome é Ana Souza e eu estou fazendo o curso de Informática Avançada no SENAI, '
             f'onde aprendo Word, PowerPoint e Excel, porque quero trabalhar num escritório e acho que saber usar o '
             f'computador é muito importante hoje em dia, e também gosto muito de atender pessoas e de organizar as '
             f'coisas, e sou uma pessoa pontual e responsável, que sempre termina o que começa e procura aprender '
             f'coisas novas todos os dias.</div>')
    curto = com_tema(w, "Quem sou eu", ["Estudo Informática no SENAI", "Gosto de atender pessoas",
                                        "Sou organizada e pontual"], "pessoa")
    def lado(sl, marca, cor, t, sub):
        return (f'<div style="display:flex;flex-direction:column;align-items:center">{sl}'
                f'<div style="display:flex;align-items:center;gap:14px;margin-top:22px"><span class="marca" style="color:{cor}">{marca}</span>'
                f'<div><div style="font-size:24px;font-weight:800;color:#111827">{t}</div>'
                f'<div style="font-size:18px;color:#6B7280;margin-top:4px">{sub}</div></div></div></div>')
    corpo = (f'<div class="cena" style="gap:60px">'
             + lado(slide(w, longo), "✗", "#DC2626", "Assim não", "texto demais: ninguém lê enquanto você fala")
             + lado(slide(w, curto), "✓", "#16A34A", "Assim sim", "frases curtas, uma ideia por linha")
             + '</div>')
    return page(PP_CSS, corpo)


# ---------------------------------------------------------------- 5. imagens e ícones
IMG_LEG = [
    ("Imagens", "Este Dispositivo pega uma foto do computador; Imagens de Estoque traz fotos prontas da Microsoft"),
    ("Ícones", "desenhos simples, que combinam com qualquer tema"),
    ("No slide", "arraste para mudar de lugar e puxe um canto para mudar o tamanho"),
]


def imagens_html():
    imagens = ('<div style="position:relative"><div class="grande on">'
               + ic('<rect x="3" y="5" width="24" height="20" rx="2" fill="#fff" stroke="#374151" stroke-width="2"/>'
                    '<path d="M6 22 L13 14 L18 19 L21 16 L25 22 Z" fill="#9CA3AF"/>', 36)
               + 'Imagens ▾</div><span class="bd ab" style="right:-18px;top:-16px">1</span></div>')
    icones = ('<div style="position:relative"><div class="grande">'
              + icone("pessoa", 36, "#374151") + 'Ícones</div><span class="bd ab" style="right:-18px;top:-16px">2</span></div>')
    formas = ('<div class="grande">' + ic('<circle cx="11" cy="11" r="7" fill="none" stroke="#374151" stroke-width="2"/>'
                                          '<rect x="13" y="13" width="13" height="13" fill="none" stroke="#374151" '
                                          'stroke-width="2"/>', 36) + 'Formas</div>')
    grupo = (f'<div class="gr" style="width:330px"><div style="display:flex;gap:16px;align-self:center">{imagens}{icones}{formas}</div>'
             '<div class="nm">Ilustrações</div></div>')
    novo = (f'<div class="gr" style="width:120px"><div class="grande">{ic(SLIDE_IC, 36)}Novo<br>Slide ▾</div>'
            '<div class="nm">Slides</div></div>')
    jan = janela_pp("Inserir", novo + grupo + '<div class="gr" style="flex:1"></div>', 1460)
    menu = ('<div class="menu" style="left:140px;top:248px;width:270px">'
            '<div class="mi">Este Dispositivo...</div><div class="mi">Imagens de Estoque...</div>'
            '<div class="mi">Imagens Online...</div></div>')
    w = 560
    sl = slide(w, com_tema(w, "O que eu sei fazer", ["Criar documentos no Word", "Montar relatórios com sumário",
                                                    "Usar o computador com segurança"], "documento")
               + '<span class="bd ab" style="right:16px;top:12px">3</span>')
    dir_ = f'<div style="position:absolute;left:620px;top:330px">{sl}<div class="cap">Um ícone no slide, à direita</div></div>'
    esq = f'<div style="position:relative;width:1460px;height:700px">{jan}{menu}{dir_}</div>'
    return page(PP_CSS, esq + es.legenda(IMG_LEG, 3))


# ---------------------------------------------------------------- 6. o perfil pronto (prática)
def perfil_html():
    w = 640
    s1 = slide(w, com_tema(w, "Ana Souza", capa=True, sub="Perfil profissional"))
    s2 = slide(w, com_tema(w, "Quem sou eu", ["Estudo Informática no SENAI", "Gosto de atender pessoas",
                                             "Sou organizada e pontual"], "pessoa"))
    s3 = slide(w, com_tema(w, "O que eu sei fazer", ["Criar documentos no Word", "Montar relatórios com sumário",
                                                    "Usar o computador com segurança"], "documento"))
    s4 = slide(w, com_tema(w, "Meus objetivos", ["Trabalhar em um escritório", "Aprender Excel",
                                                "Fazer um curso técnico"], "alvo"))
    def cel(n, sl, t):
        return (f'<div><div style="display:flex;gap:12px;align-items:flex-start"><span class="bd">{n}</span>{sl}</div>'
                f'<div class="cap" style="margin-left:50px">{t}</div></div>')
    corpo = ('<div style="display:grid;grid-template-columns:repeat(2,auto);gap:34px 56px;justify-content:center">'
             + cel(1, s1, "Slide de Título: o nome e Perfil profissional")
             + cel(2, s2, "Título e Conteúdo: Quem sou eu")
             + cel(3, s3, "O que eu sei fazer, com um ícone")
             + cel(4, s4, "Meus objetivos, com um ícone ou uma imagem")
             + '</div>')
    return page(PP_CSS, corpo)


PAGINAS = {
    "tela-do-powerpoint": tela_html,
    "novo-slide": novo_html,
    "temas": temas_html,
    "texto-curto": texto_html,
    "imagens-e-icones": imagens_html,
    "perfil-pronto": perfil_html,
}

if __name__ == "__main__":
    render(PAGINAS, OUT, sys.argv[1:])
