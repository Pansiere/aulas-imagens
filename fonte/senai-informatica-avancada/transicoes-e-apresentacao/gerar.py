"""Imagens do artigo "Transições, animações e apresentação" e da prática de apresentar o perfil (curso do SENAI).

Continua os slides do perfil de exemplo, da aluna fictícia Ana Souza, do conjunto conhecendo-o-powerpoint.
"""
import importlib.util
import pathlib
import sys

AQUI = pathlib.Path(__file__).parent
sys.path.insert(0, str(AQUI.parents[1]))
from estilo import page, render  # noqa: E402

_spec = importlib.util.spec_from_file_location("pp", AQUI.parent / "conhecendo-o-powerpoint" / "gerar.py")
pp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(pp)
es = pp.es

OUT = AQUI / "saida"
LINHAS = ["Estudo Informática no SENAI", "Gosto de atender pessoas", "Sou organizada e pontual"]
SEI = ["Criar documentos no Word", "Montar relatórios com sumário", "Usar o computador com segurança"]
QUERO = ["Trabalhar em um escritório", "Aprender Excel", "Fazer um curso técnico"]
NOTA = "Contar que faço o curso à noite, no SENAI. Dar um exemplo de quando atendi uma pessoa."

CSS = pp.PP_CSS + """
.bd.mini{width:30px;height:30px;font-size:15px;flex:none}
.x-mini{display:flex;gap:10px;align-items:flex-start}
.x-num{width:30px;display:flex;flex-direction:column;align-items:center;gap:5px;font-size:15px;font-weight:700;
  color:#4B5563;flex:none}
.x-gal{display:flex;gap:4px;border:1.5px solid #D1D5DB;border-radius:9px;background:#fff;padding:5px}
.x-lad{width:90px;display:flex;flex-direction:column;align-items:center;gap:5px;font-size:14px;color:#374151;
  padding:7px 4px;border-radius:8px;position:relative;text-align:center}
.x-lad.on{background:#DBEAFE;color:#1D4ED8;font-weight:800;box-shadow:inset 0 0 0 2px #60A5FA}
.x-campos{display:flex;flex-direction:column;gap:5px;align-items:flex-start}
.x-campo{display:flex;align-items:center;gap:8px;font-size:14.5px;color:#374151}
.x-cx{border:1.5px solid #D1D5DB;border-radius:4px;background:#fff;padding:1px 10px;min-width:92px;font-size:14px}
.x-apl{font-size:15px;font-weight:800;color:#1D4ED8;background:#DBEAFE;box-shadow:inset 0 0 0 2px #60A5FA;
  border-radius:7px;padding:4px 12px}
.x-quadros{display:flex;align-items:center;gap:16px}
.x-seta{font-size:34px;font-weight:800;color:#6B7280;margin-top:-34px}
.x-tag{position:absolute;width:22px;height:22px;border:1.5px solid #6B7280;background:#F9FAFB;color:#111827;font-size:13px;
  font-weight:800;display:flex;align-items:center;justify-content:center;border-radius:3px;z-index:3}
.x-sel{position:absolute;border:2px solid #6B7280;z-index:2}
.x-sel i{position:absolute;width:11px;height:11px;border-radius:50%;background:#fff;border:2px solid #6B7280}
.x-tit{font-size:20px;font-weight:800;color:#111827}
.x-notas{height:88px;background:#fff;border-top:2px solid #D1D5DB;display:flex;align-items:center;gap:16px;padding:0 26px}
.x-ph{box-shadow:inset 0 0 0 2px #60A5FA;background:#EFF6FF;color:#1D4ED8;font-weight:700;border-radius:7px;
  padding:9px 16px;font-size:19px}
.x-status{height:54px;background:#F3F4F6;border-top:1px solid #D1D5DB;border-radius:0 0 16px 16px;display:flex;
  align-items:center;gap:12px;padding:0 24px;font-size:15.5px;color:#4B5563}
.x-txt{margin-top:18px;border:1.5px solid #D1D5DB;border-radius:9px;background:#fff;padding:16px 18px;font-size:19px;
  line-height:1.5;color:#1F2937}
.x-mon{background:#111827;padding:14px;border-radius:12px;display:inline-block}
.x-pe{width:120px;height:26px;background:#374151;margin:0 auto;border-radius:0 0 10px 10px}
.x-tcs{display:flex;flex-direction:column;gap:22px}
.x-lt{display:flex;align-items:center;gap:20px;font-size:20px;color:#1F2937;font-weight:600}
.x-tecla{min-width:78px;height:62px;padding:0 14px;background:#fff;border:2px solid #9CA3AF;border-bottom-width:6px;
  border-radius:12px;display:inline-flex;align-items:center;justify-content:center;font-size:24px;font-weight:800;
  color:#111827;flex:none}
.x-apr{background:#1F2937;border-radius:16px;padding:26px 24px;width:830px;display:flex;gap:24px;margin-top:16px}
.x-apr .r{font-size:15px;color:#D1D5DB;font-weight:700;margin-bottom:8px}
.x-apr .n{font-size:20px;line-height:1.5;color:#fff}
.x-tela{background:#fff;border:10px solid #111827;border-radius:8px;margin-top:16px}
.x-bar{height:46px;background:#F3F4F6;border-radius:16px 16px 0 0;border-bottom:1px solid #E5E7EB;display:flex;
  align-items:center;justify-content:space-between;padding:0 20px;font-size:17px;font-weight:700;color:#374151}
.x-pastas{display:flex;height:170px;border-bottom:1px solid #E5E7EB}
.x-pastas .l{width:210px;background:#F9FAFB;border-right:1px solid #E5E7EB;padding:16px 14px;font-size:16px;color:#4B5563}
.x-pastas .l div{padding:8px 12px;border-radius:6px}
.x-pastas .l .on{background:#DBEAFE;color:#1D4ED8;font-weight:800}
.x-pastas .a{padding:20px 24px;font-size:16px;color:#374151;display:flex;gap:12px;align-items:flex-start}
.x-linha{display:flex;align-items:center;gap:14px;padding:14px 24px 0;font-size:17px;color:#374151}
.x-linha .r{width:64px;text-align:right;font-weight:700}
.x-inp{flex:1;border:1.5px solid #CBD5E1;border-radius:6px;padding:9px 14px;background:#fff;display:flex;
  justify-content:space-between}
.x-inp.on{border-color:#2563EB;box-shadow:0 0 0 3px #DBEAFE;font-weight:800;color:#1D4ED8}
.x-lista{margin:6px 76px 0 102px;border:1.5px solid #CBD5E1;border-radius:8px;background:#fff;padding:6px;font-size:16.5px;
  color:#374151}
.x-lista div{padding:8px 12px;border-radius:6px}
.x-lista .on{background:#DBEAFE;color:#1D4ED8;font-weight:800;box-shadow:inset 0 0 0 2px #60A5FA}
.x-bts{display:flex;justify-content:flex-end;align-items:center;gap:14px;padding:20px 24px 24px}
.x-bt{border:1.5px solid #CBD5E1;border-radius:7px;padding:9px 26px;font-size:17px;color:#374151;background:#fff}
.x-bt.pri{background:#2563EB;border-color:#2563EB;color:#fff;font-weight:800}
.x-file{display:flex;gap:20px;align-items:center;padding:26px 28px;width:500px}
.x-file .n{font-size:22px;font-weight:800;color:#111827}
.x-file .s{font-size:18px;color:#4B5563;line-height:1.4;margin-top:6px}
.x-sinais{display:flex;gap:44px;justify-content:center;padding:24px 34px;margin:34px auto 0;width:1360px}
.x-sinais > div{display:flex;gap:14px;align-items:flex-start;flex:1}
.x-sinais .t{font-size:20px;font-weight:800;color:#111827}
.x-sinais .s{font-size:17px;color:#6B7280;line-height:1.35;margin-top:3px}
"""


def estrela(t=20, cor="#6B7280", op=1):
    return (f'<svg width="{t}" height="{t}" viewBox="0 0 24 24" style="flex:none;opacity:{op}">'
            '<path d="M12 2.5 L14.9 8.9 L21.8 9.7 L16.7 14.4 L18.1 21.2 L12 17.8 L5.9 21.2 L7.3 14.4 L2.2 9.7 L9.1 8.9 Z" '
            f'fill="{cor}"/></svg>')


def capa(w):
    return pp.com_tema(w, "Ana Souza", capa=True, sub="Perfil profissional")


def quem(w, n=3):
    return pp.com_tema(w, "Quem sou eu", LINHAS[:n], "pessoa")


def sei(w):
    return pp.com_tema(w, "O que eu sei fazer", SEI, "documento")


def quero(w):
    return pp.com_tema(w, "Meus objetivos", QUERO, "alvo")


def mini(n, conteudo, w=150, sel=False, badge=None):
    b = f'<span class="bd mini">{badge}</span>' if badge else ""
    return (f'<div class="x-mini"><div class="x-num">{n}{estrela(18)}{b}</div>'
            f'{pp.slide(w, conteudo, "sel" if sel else "")}</div>')


def tags(w):
    s = w / 880
    return "".join(f'<span class="x-tag" style="left:{max(20, 74 * s - 32):.0f}px;top:{150 * s + i * 37.5 * s + 37.5 * s / 2 - 11:.0f}px">'
                   f'{i + 1}</span>' for i in range(3))


def grupo(nome, miolo, largura):
    return (f'<div class="gr" style="width:{largura}px"><div style="display:flex;gap:12px;align-items:flex-start;'
            f'align-self:center">{miolo}</div><div class="nm">{nome}</div></div>')


RESTO = '<div class="gr" style="flex:1"></div>'


def grande(desenho, texto, on=False, badge=None):
    b = f'<span class="bd ab" style="right:-22px;top:-16px">{badge}</span>' if badge else ""
    cls = "grande on" if on else "grande"
    return f'<div style="position:relative"><div class="{cls}">{desenho}{texto}</div>{b}</div>'


def ladrilho(nome, desenho, on=False, badge=None):
    b = f'<span class="bd ab" style="right:-14px;top:-20px">{badge}</span>' if badge else ""
    cls = "x-lad on" if on else "x-lad"
    return f'<div class="{cls}">{desenho}<span>{nome}</span>{b}</div>'


def janela(guia, faixa, corpo, largura=1460, badge_guia=None):
    guias = ""
    for g in pp.GUIAS_PP:
        cls = "g" + (" arq" if g == "Arquivo" else "") + (" on" if g == guia else "")
        b = ""
        if badge_guia and g == guia:
            b = f'<span class="bd ab" style="right:-14px;top:-30px">{badge_guia}</span>'
        guias += f'<span class="{cls}" style="position:relative">{g}{b}</span>'
    fx = f'<div class="faixa" style="border-radius:0">{faixa}</div>' if faixa else ""
    return (f'<div class="pp"><div class="card shadow jan" style="width:{largura}px"><div class="tit">perfil-ana - PowerPoint</div>'
            f'<div class="guias">{guias}</div>{fx}{corpo}</div></div>')


EFEITO_IC = ('<rect x="3" y="6" width="24" height="17" rx="2" fill="#fff" stroke="#374151" stroke-width="2"/>'
             '<path d="M8 14.5 H20 M16 10.5 L20 14.5 L16 18.5" stroke="#C43E1C" stroke-width="2.4" fill="none"/>')
TOCAR_IC = ('<rect x="3" y="5" width="24" height="16" rx="2" fill="#fff" stroke="#374151" stroke-width="2"/>'
            '<path d="M12 9 L19 13 L12 17 Z" fill="#C43E1C"/><path d="M15 21 V26 M10 27 H20" stroke="#374151" stroke-width="2"/>')


def qd(miolo):
    return ('<svg width="56" height="34" viewBox="0 0 56 34" style="flex:none"><rect x="1" y="1" width="54" height="32" rx="3" '
            f'fill="#fff" stroke="#9CA3AF" stroke-width="1.6"/>{miolo}</svg>')


# ---------------------------------------------------------------- 1. transições
TR = {
    "Nenhum": "",
    "Esmaecer": '<defs><linearGradient id="gr1"><stop offset="0" stop-color="#C43E1C"/><stop offset="1" stop-color="#fff"/>'
                '</linearGradient></defs><rect x="4" y="4" width="48" height="26" rx="2" fill="url(#gr1)"/>',
    "Empurrão": '<rect x="4" y="4" width="20" height="26" rx="2" fill="#F3B8A8"/><path d="M29 17 H49 M42 10 L49 17 L42 24" '
                'stroke="#C43E1C" stroke-width="3" fill="none"/>',
    "Apagar": '<rect x="28" y="4" width="24" height="26" rx="2" fill="#C43E1C"/>',
    "Dividir": '<rect x="4" y="4" width="14" height="26" rx="2" fill="#C43E1C"/>'
               '<rect x="38" y="4" width="14" height="26" rx="2" fill="#C43E1C"/>',
}
TR_LEG = [
    ("Transições", "a guia dos efeitos de troca de slide"),
    ("O efeito", "clique em um, como Esmaecer: o slide mostra como fica"),
    ("Aplicar a Tudo", "põe a mesma transição em todos os slides"),
    ("A estrela", "é o sinal de que o slide tem um efeito"),
]


def transicoes_html():
    lads = "".join(ladrilho(n, qd(d), on=(n == "Esmaecer"), badge=2 if n == "Esmaecer" else None) for n, d in TR.items())
    campos = ('<div class="x-campos"><div class="x-campo">Som: <span class="x-cx">[Sem Som]</span></div>'
              '<div class="x-campo">Duração: <span class="x-cx">00,70</span></div>'
              '<div style="display:flex;align-items:center;gap:10px"><span class="x-apl">Aplicar a Tudo</span>'
              '<span class="bd mini">3</span></div></div>')
    faixa = (grupo("Visualizar", grande(estrela(34, "#F59E0B"), "Visualizar"), 130)
             + grupo("Transição para este Slide", f'<div class="x-gal">{lads}</div>'
                     + grande(pp.ic(EFEITO_IC, 34), "Opções<br>de Efeito ▾"), 690)
             + grupo("Intervalo", campos, 300) + RESTO)
    w = 320
    meio = pp.slide(w, quem(w) + f'<div style="position:absolute;inset:0;background:#fff;opacity:.5">{capa(w)}</div>')
    qs = (f'<div>{pp.slide(w, capa(w))}<div class="cap">O slide 1</div></div><span class="x-seta">→</span>'
          f'<div>{meio}<div class="cap">Um some e o outro aparece</div></div><span class="x-seta">→</span>'
          f'<div>{pp.slide(w, quem(w))}<div class="cap">O slide 2</div></div>')
    area = ('<div class="area" style="gap:34px;padding:28px;align-items:center"><div class="mini-col" style="width:200px">'
            f'{mini(1, capa(150), sel=True, badge=4)}{mini(2, quem(150))}</div>'
            f'<div class="x-quadros" style="margin:0 auto">{qs}</div></div>')
    return page(CSS, janela("Transições", faixa, area, badge_guia=1) + es.legenda(TR_LEG, 4))


# ---------------------------------------------------------------- 2. animações
AN_LEG = [
    ("O texto da lista", "clique nele: aparece uma caixa em volta"),
    ("Animações", "a guia dos efeitos de uma parte do slide"),
    ("O efeito", "clique em um, como Aparecer"),
    ("Os números", "mostram a ordem: o 1 aparece no primeiro clique"),
]


def animacoes_html():
    surgir = ('<svg width="34" height="34" viewBox="0 0 34 34" style="flex:none"><g transform="translate(5,-1)">'
              '<path d="M12 2.5 L14.9 8.9 L21.8 9.7 L16.7 14.4 L18.1 21.2 L12 17.8 L5.9 21.2 L7.3 14.4 L2.2 9.7 L9.1 8.9 Z" '
              'fill="#16A34A"/></g><path d="M17 34 V25 M12 29.5 L17 24.5 L22 29.5" stroke="#16A34A" stroke-width="2.6" fill="none"/></svg>')
    itens = [("Nenhum", estrela(34, "#D1D5DB")), ("Aparecer", estrela(34, "#16A34A")),
             ("Esmaecer", estrela(34, "#16A34A", .4)), ("Surgir", surgir)]
    lads = "".join(ladrilho(n, d, on=(n == "Aparecer"), badge=3 if n == "Aparecer" else None) for n, d in itens)
    campos = ('<div class="x-campos" style="gap:9px"><div class="x-campo">Iniciar: <span class="x-cx">Ao Clicar</span></div>'
              '<div class="x-campo">Atraso: <span class="x-cx">00,00</span></div></div>')
    faixa = (grupo("Visualizar", grande(estrela(34, "#F59E0B"), "Visualizar"), 130)
             + grupo("Animação", f'<div class="x-gal">{lads}</div>'
                     + grande(pp.ic(EFEITO_IC, 34), "Opções<br>de Efeito ▾"), 600)
             + grupo("Intervalo", campos, 270) + RESTO)
    w = 620
    s = w / 880
    topo, lh = 150 * s, 37.5 * s
    sel = (f'<div class="x-sel" style="left:{74 * s - 8:.0f}px;top:{topo - 7:.0f}px;width:326px;height:{3 * lh + 14:.0f}px">'
           '<i style="left:-7px;top:-7px"></i><i style="right:-7px;top:-7px"></i><i style="left:-7px;bottom:-7px"></i>'
           '<i style="right:-7px;bottom:-7px"></i></div>')
    maior = pp.slide(w, quem(w) + sel + tags(w)
                     + f'<span class="bd ab" style="left:{74 * s + 334:.0f}px;top:{topo - 24:.0f}px">1</span>'
                     + f'<span class="bd ab" style="left:22px;top:{topo + 3 * lh + 14:.0f}px">4</span>')
    f = 236
    cliques = "".join(f'<div>{pp.slide(f, quem(f, n))}<div class="cap">{n}º clique</div></div>' for n in (1, 2, 3))
    lado = ('<div style="display:flex;flex-direction:column;gap:20px;justify-content:center">'
            '<div class="x-tit">Na apresentação, cada clique mostra um tópico</div>'
            f'<div style="display:flex;gap:14px">{cliques}</div></div>')
    area = f'<div class="area" style="gap:30px;padding:28px 24px;justify-content:center">{maior}{lado}</div>'
    return page(CSS, janela("Animações", faixa, area, badge_guia=2) + es.legenda(AN_LEG, 4))


# ---------------------------------------------------------------- 3. anotações
NO_LEG = [
    ("O espaço das anotações", "fica embaixo do slide: clique e digite"),
    ("Anotações", "abre e fecha esse espaço, na barra de baixo"),
    ("Os seus lembretes", "poucas palavras. Quem assiste não vê"),
]


def anotacoes_html():
    w = 600
    corpo = ('<div class="area" style="border-radius:0;gap:26px;padding:24px 26px"><div class="mini-col" style="width:180px">'
             f'{mini(1, capa(130), 130)}{mini(2, quem(130), 130, sel=True)}</div>'
             f'<div style="margin:0 auto">{pp.slide(w, quem(w))}</div></div>'
             '<div class="x-notas"><span class="x-ph">Clique para adicionar anotações</span><span class="bd">1</span></div>'
             '<div class="x-status"><span>Slide 2 de 4</span><span class="x-apl" style="margin-left:auto">≡ Anotações</span>'
             '<span class="bd mini">2</span></div>')
    card = ('<div class="card shadow" style="width:380px;padding:28px"><div style="display:flex;align-items:center;gap:12px">'
            f'<span class="bd">3</span><span class="x-tit">Depois de digitar</span></div><div class="x-txt">{NOTA}</div></div>')
    cena = f'<div class="cena" style="gap:36px;align-items:center">{janela("Página Inicial", "", corpo, largura=1044)}{card}</div>'
    return page(CSS, cena + es.legenda(NO_LEG, 3))


# ---------------------------------------------------------------- 4. apresentar
def apresentar_html():
    ini = (grande(pp.ic(TOCAR_IC, 38), "Do<br>Começo", on=True, badge=2)
           + '<span style="width:16px"></span>' + grande(pp.ic(TOCAR_IC, 38), "Do Slide<br>Atual", badge=3))
    conf = (grande(pp.ic(EFEITO_IC, 36), "Configurar<br>Apresentação") + grande(pp.ic(pp.SLIDE_IC, 36), "Ocultar<br>Slide"))
    faixa = grupo("Iniciar Apresentação de Slides", ini, 330) + grupo("Configurar", conf, 300) + RESTO
    w = 600
    monitor = (f'<div><div class="x-mon">{pp.slide(w, capa(w))}</div><div class="x-pe"></div>'
               '<div class="cap">O slide ocupa a tela inteira</div></div>')
    linhas = [("F5", "começa do primeiro slide"), ("→", "avança, como o clique do mouse"), ("←", "volta"),
              ("Esc", "sai da tela inteira")]
    teclas = "".join(f'<div class="x-lt"><span class="x-tecla">{t}</span><span>{d}</span></div>' for t, d in linhas)
    area = ('<div class="area" style="gap:80px;padding:32px;justify-content:center;align-items:center">'
            f'{monitor}<div class="x-tcs">{teclas}</div></div>')
    leg = [("Apresentação de Slides", "a guia para apresentar"), ("Do Começo", "começa do primeiro slide, como a tecla F5"),
           ("Do Slide Atual", "começa do slide que está aberto")]
    return page(CSS, janela("Apresentação de Slides", faixa, area, badge_guia=1) + es.legenda(leg, 3))


# ---------------------------------------------------------------- 5. modo de exibição do apresentador
MO_LEG = [
    ("O slide atual", "o mesmo que quem assiste está vendo"),
    ("O próximo slide", "para você saber o que vem depois"),
    ("As suas anotações", "só você vê"),
]


def apresentador_html():
    a = pp.slide(500, quem(500))
    atual = f'<div style="position:relative">{pp.slide(450, quem(450))}<span class="bd ab" style="right:-12px;top:-14px">1</span></div>'
    prox = f'<div style="position:relative">{pp.slide(290, sei(290))}<span class="bd ab" style="right:-12px;top:-14px">2</span></div>'
    voce = (f'<div class="x-apr"><div><div class="r">0:01:12</div>{atual}</div>'
            f'<div style="width:300px"><div class="r">Próximo slide</div>{prox}'
            f'<div style="display:flex;gap:12px;margin-top:22px"><span class="bd mini">3</span><div class="n">{NOTA}</div></div></div></div>')
    corpo = ('<div class="cena" style="gap:56px">'
             f'<div><div class="x-tit" style="text-align:center">Quem assiste vê</div><div class="x-tela">{a}</div>'
             '<div class="cap">No projetor: só o slide</div></div>'
             f'<div><div class="x-tit" style="text-align:center">Você vê</div>{voce}'
             '<div class="cap">No computador: o Modo de Exibição do Apresentador</div></div></div>')
    return page(CSS, corpo + es.legenda(MO_LEG, 3))


# ---------------------------------------------------------------- 6. salvar em PDF
def folha(sigla, cor, w=64):
    return (f'<svg width="{w}" height="{round(w * 52 / 44)}" viewBox="0 0 44 52" style="flex:none"><path d="M4 2 H30 L42 14 V48 '
            'a2 2 0 0 1 -2 2 H4 a2 2 0 0 1 -2 -2 V4 a2 2 0 0 1 2 -2 Z" fill="#fff" stroke="#9CA3AF" stroke-width="2"/>'
            '<path d="M30 2 V14 H42" fill="#E5E7EB" stroke="#9CA3AF" stroke-width="2"/>'
            f'<rect x="2" y="26" width="34" height="14" rx="2" fill="{cor}"/><text x="19" y="37" font-family="Inter" '
            f'font-size="10" font-weight="800" fill="#fff" text-anchor="middle">{sigla}</text></svg>')


def pdf_html():
    dlg = ('<div class="card shadow" style="width:800px"><div class="x-bar">Salvar como<span>×</span></div>'
           '<div class="x-pastas"><div class="l"><div>Área de Trabalho</div><div class="on">Documentos</div><div>Downloads</div></div>'
           f'<div class="a">{folha("PPTX", "#C43E1C", 34)}<span style="margin-top:8px">perfil-ana.pptx</span></div></div>'
           '<div class="x-linha"><span class="r">Nome:</span><span class="x-inp">perfil-ana</span><span style="width:38px"></span></div>'
           '<div class="x-linha"><span class="r">Tipo:</span><span class="x-inp on">PDF<span>▾</span></span><span class="bd">1</span></div>'
           '<div class="x-lista"><div>Apresentação do PowerPoint</div><div class="on">PDF</div><div>Modelo do PowerPoint</div></div>'
           '<div class="x-bts"><span class="x-bt pri">Salvar</span><span class="bd">2</span><span class="x-bt">Cancelar</span></div></div>')
    arqs = ('<div style="display:flex;flex-direction:column;gap:30px;justify-content:center">'
            f'<div class="card shadow x-file">{folha("PPTX", "#C43E1C")}<div><div class="n">perfil-ana.pptx</div>'
            '<div class="s">para mudar e apresentar: guarda as transições e as animações</div></div></div>'
            f'<div class="card shadow x-file">{folha("PDF", "#DC2626")}<div><div class="n">perfil-ana.pdf</div>'
            '<div class="s">para mandar: abre em qualquer lugar, com os slides parados</div></div></div></div>')
    leg = [("Tipo", "clique na setinha e escolha PDF"), ("Salvar", "o PDF fica na pasta escolhida, ao lado do .pptx")]
    return page(CSS, f'<div class="cena" style="gap:60px;align-items:stretch">{dlg}{arqs}</div>' + es.legenda(leg, 2))


# ---------------------------------------------------------------- 7. o perfil com os efeitos (prática)
def perfil_html():
    w = 600

    def cel(n, sl, t):
        return ('<div><div style="display:flex;gap:12px;align-items:flex-start"><div class="x-num" style="width:38px;gap:10px">'
                f'<span class="bd">{n}</span>{estrela(26)}</div>{sl}</div><div class="cap" style="margin-left:50px">{t}</div></div>')
    corpo = ('<div style="display:grid;grid-template-columns:repeat(2,auto);gap:30px 56px;justify-content:center">'
             + cel(1, pp.slide(w, capa(w)), "Com a transição")
             + cel(2, pp.slide(w, quem(w) + tags(w)), "Com a transição e a animação na lista")
             + cel(3, pp.slide(w, sei(w) + tags(w)), "Com a transição e a animação na lista")
             + cel(4, pp.slide(w, quero(w) + tags(w)), "Com a transição e a animação na lista") + '</div>')
    num = '<span class="x-tag" style="position:relative;width:30px;height:30px;font-size:16px;flex:none">1</span>'
    sinais = ('<div class="card shadow x-sinais">'
              f'<div>{estrela(32)}<div><div class="t">A estrela</div><div class="s">a transição, nos quatro slides</div></div></div>'
              f'<div>{num}<div><div class="t">Os números</div><div class="s">a animação da lista, nos slides 2, 3 e 4</div></div></div>'
              '</div>')
    return page(CSS, corpo + sinais)


PAGINAS = {
    "transicoes": transicoes_html,
    "animacoes": animacoes_html,
    "anotacoes": anotacoes_html,
    "apresentar": apresentar_html,
    "modo-do-apresentador": apresentador_html,
    "salvar-em-pdf": pdf_html,
    "perfil-com-efeitos": perfil_html,
}

if __name__ == "__main__":
    render(PAGINAS, OUT, sys.argv[1:])
