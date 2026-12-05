"""Gera as imagens de exemplo do artigo "O que você vai aprender a fazer"."""
import asyncio
import os
import pathlib
import sys

from PIL import Image

from playwright.async_api import async_playwright

OUT = pathlib.Path(__file__).parent / "saida"
OUT.mkdir(exist_ok=True)

CHEVRON = ('<svg width="14" height="14" viewBox="0 0 24 24" style="margin-left:6px;vertical-align:-1px">'
           '<path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="3" '
           'stroke-linecap="round" stroke-linejoin="round"/></svg>')

XICARA = """
<svg width="340" height="260" viewBox="0 0 340 260">
  <ellipse cx="160" cy="236" rx="140" ry="16" fill="#C98B5A" opacity=".35"/>
  <path d="M60 96 h190 v62 a95 78 0 0 1 -95 78 a95 78 0 0 1 -95 -78 z" fill="#ffffff" stroke="#7A3E12" stroke-width="7"/>
  <path d="M250 116 h20 a32 32 0 0 1 0 64 h-26" fill="none" stroke="#7A3E12" stroke-width="11" stroke-linecap="round"/>
  <ellipse cx="155" cy="98" rx="92" ry="13" fill="#6B3A1C"/>
  <path d="M112 74 c-16 -18 16 -30 0 -52" fill="none" stroke="#C98B5A" stroke-width="7" stroke-linecap="round"/>
  <path d="M155 74 c-16 -18 16 -30 0 -52" fill="none" stroke="#C98B5A" stroke-width="7" stroke-linecap="round"/>
  <path d="M198 74 c-16 -18 16 -30 0 -52" fill="none" stroke="#C98B5A" stroke-width="7" stroke-linecap="round"/>
</svg>"""

PAO = """
<svg width="230" height="170" viewBox="0 0 230 170">
  <ellipse cx="115" cy="150" rx="100" ry="12" fill="#C98B5A" opacity=".3"/>
  <path d="M20 120 q0 -90 95 -90 q95 0 95 90 q0 18 -20 18 h-150 q-20 0 -20 -18 z" fill="#E9A75B" stroke="#7A3E12" stroke-width="6"/>
  <path d="M70 62 q10 25 0 50 M115 50 q10 30 0 62 M160 62 q10 25 0 50" fill="none" stroke="#B5652A" stroke-width="7" stroke-linecap="round"/>
</svg>"""

CADEADO = """
<svg width="70" height="80" viewBox="0 0 70 80">
  <path d="M18 36 v-12 a17 17 0 0 1 34 0 v12" fill="none" stroke="#7C3AED" stroke-width="7"/>
  <rect x="8" y="34" width="54" height="40" rx="9" fill="#7C3AED"/>
  <circle cx="35" cy="52" r="6" fill="#fff"/><rect x="32" y="54" width="6" height="11" rx="3" fill="#fff"/>
</svg>"""

PDF_ICON = """
<svg width="34" height="40" viewBox="0 0 34 40">
  <path d="M4 2 h18 l10 10 v26 a2 2 0 0 1 -2 2 h-26 a2 2 0 0 1 -2 -2 v-34 a2 2 0 0 1 2 -2 z" fill="#FEE2E2" stroke="#DC2626" stroke-width="2"/>
  <text x="17" y="30" font-family="Inter" font-size="10" font-weight="800" fill="#DC2626" text-anchor="middle">PDF</text>
</svg>"""

BASE_CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#F3F5F8}
body{font-family:'Inter',sans-serif;color:#1F2937;-webkit-font-smoothing:antialiased}
.canvas{width:1600px;padding:60px 70px 58px;background:#F3F5F8}
.row{display:flex;gap:44px;justify-content:center;align-items:flex-start}
.item{display:flex;flex-direction:column;align-items:center}
.label{margin-top:22px;font-size:26px;font-weight:700;color:#1F2937;text-align:center;letter-spacing:-.2px}
.sub{margin-top:6px;font-size:18px;color:#6B7280;text-align:center;line-height:1.35;max-width:360px}
.shadow{box-shadow:0 16px 36px rgba(15,23,42,.13),0 3px 8px rgba(15,23,42,.08)}
.thumb{position:relative;overflow:hidden;background:#fff;border-radius:4px}
.a4{position:absolute;top:0;left:0;width:794px;height:1123px;transform-origin:top left;background:#fff}
.slidebox{position:relative;overflow:hidden;border-radius:6px;background:#fff}
.slide{position:absolute;top:0;left:0;width:1280px;height:720px;transform-origin:top left;overflow:hidden;background:#fff;font-family:'Inter'}
.card{background:#fff;border-radius:20px;position:relative}
.nota{margin-top:34px;text-align:center;font-size:20px;color:#4B5563}
.nota b{color:#1F2937}
.vis{display:flex;align-items:center;justify-content:center}
"""


def a4(inner, cls, w=330):
    s = w / 794
    h = round(1123 * s)
    return (f'<div class="thumb shadow" style="width:{w}px;height:{h}px">'
            f'<div class="a4 {cls}" style="transform:scale({s:.5f})">{inner}</div></div>')


def slide(inner, cls, w=440):
    s = w / 1280
    h = round(720 * s)
    return (f'<div class="slidebox shadow" style="width:{w}px;height:{h}px">'
            f'<div class="slide {cls}" style="transform:scale({s:.5f})">{inner}</div></div>')


def item(visual, label, sub=None, h=None, subw=None):
    estilo = f' style="max-width:{subw}px"' if subw else ''
    sub_html = f'<div class="sub"{estilo}>{sub}</div>' if sub else ''
    if h:
        visual = f'<div class="vis" style="height:{h}px">{visual}</div>'
    return f'<div class="item">{visual}<div class="label">{label}</div>{sub_html}</div>'


def page(css, body):
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
            f'<style>{BASE_CSS}{css}</style></head><body><div class="canvas">{body}</div></body></html>')


# ---------------------------------------------------------------- Word
WORD_CSS = """
.oficio{padding:86px 76px 80px 113px;font-family:'Liberation Serif',serif;font-size:17.5px;line-height:1.55;color:#111}
.oficio .timbre{display:flex;align-items:center;gap:18px;padding-bottom:18px;border-bottom:3px solid #1E4E8C;margin-bottom:38px}
.oficio .mono{width:66px;height:66px;border-radius:14px;background:#1E4E8C;color:#fff;font-family:'Inter';font-weight:800;font-size:26px;display:flex;align-items:center;justify-content:center}
.oficio .empresa{font-family:'Inter';font-weight:800;font-size:25px;color:#1E4E8C}
.oficio .end{font-family:'Inter';font-size:14px;color:#555;margin-top:4px}
.oficio .num{font-weight:700;margin-bottom:4px}
.oficio .data{text-align:right;margin-bottom:30px}
.oficio .dest{margin-bottom:24px}
.oficio .assunto{margin-bottom:24px}
.oficio p{text-indent:48px;text-align:justify;margin-bottom:12px}
.oficio p.np{text-indent:0}
.oficio .assin{margin-top:64px;text-align:center}
.oficio .linha{width:300px;border-top:1.5px solid #111;margin:0 auto 8px}

.relatorio{padding:78px 90px;font-family:'Carlito',sans-serif;color:#1a1a1a}
.relatorio .cab{display:flex;justify-content:space-between;font-size:15px;color:#777;border-bottom:1.5px solid #ddd;padding-bottom:10px;margin-bottom:76px}
.relatorio h1{font-size:46px;color:#1E4E8C;margin-bottom:44px;font-weight:700}
.relatorio .t{display:flex;align-items:baseline;font-size:23px;margin-bottom:22px}
.relatorio .t.n2{padding-left:36px;font-size:21px;color:#333}
.relatorio .t b{font-weight:700}
.relatorio .dots{flex:1;border-bottom:3px dotted #9aa3ad;margin:0 12px;transform:translateY(-6px)}
.relatorio .rod{position:absolute;bottom:58px;left:0;right:0;text-align:center;font-size:16px;color:#777}

.folheto{background:linear-gradient(165deg,#FFF5E6 0%,#FFDDB0 100%);font-family:'Inter';color:#3B2414;padding:64px 66px}
.folheto .marca{display:inline-block;background:#7A3E12;color:#FFF5E6;font-weight:800;letter-spacing:4px;font-size:22px;padding:12px 24px;border-radius:999px}
.folheto h1{font-size:86px;line-height:1.0;font-weight:900;margin:36px 0 0;color:#7A3E12;letter-spacing:-2px}
.folheto .ilus{display:flex;justify-content:center;align-items:flex-end;gap:10px;margin:26px 0 6px}
.folheto .preco-linha{display:flex;align-items:center;gap:24px}
.folheto .preco{display:inline-block;background:#E4572E;color:#fff;font-weight:900;font-size:66px;padding:12px 32px;border-radius:22px;transform:rotate(-3deg)}
.folheto .por{font-size:26px;font-weight:700;color:#7A3E12;line-height:1.2}
.folheto .itens{font-size:27px;margin:30px 0 34px;color:#5A3A22}
.folheto .cols{display:flex;gap:26px}
.folheto .cols div{flex:1;background:rgba(255,255,255,.75);border-radius:18px;padding:22px 24px;font-size:22px;line-height:1.4}
.folheto .cols b{display:block;color:#7A3E12;font-size:17px;letter-spacing:2px;text-transform:uppercase;margin-bottom:6px}

.cv{padding:76px 80px;font-family:'Open Sans',sans-serif;color:#222}
.cv .top{display:flex;align-items:center;gap:28px;padding-bottom:26px;border-bottom:4px solid #2B579A;margin-bottom:22px}
.cv .foto{width:112px;height:112px;border-radius:50%;background:#DCE6F5;color:#2B579A;font-weight:800;font-size:40px;display:flex;align-items:center;justify-content:center;font-family:'Inter'}
.cv h1{font-size:40px;font-weight:800;font-family:'Inter';color:#1a1a1a;letter-spacing:-.5px}
.cv .contato{font-size:16px;color:#555;margin-top:8px}
.cv h2{font-family:'Inter';font-size:19px;letter-spacing:2px;text-transform:uppercase;color:#2B579A;margin:26px 0 8px}
.cv p{font-size:18.5px;line-height:1.5}
"""

OFICIO = """
<div class="timbre"><div class="mono">BP</div><div><div class="empresa">Mercado Bom Preço Ltda.</div>
<div class="end">Av. Brasil, 250 · Centro · Aracruz – ES · CEP 29190-000</div></div></div>
<div class="num">Ofício nº 012/2026</div>
<div class="data">Aracruz, 10 de dezembro de 2026.</div>
<div class="dest">À Secretaria Municipal de Meio Ambiente<br>Aracruz – ES</div>
<div class="assunto"><b>Assunto:</b> pedido de autorização para feira de reciclagem</div>
<p class="np">Prezado(a) Senhor(a),</p>
<p>O Mercado Bom Preço solicita, por meio deste ofício, autorização para realizar uma feira de troca de
materiais recicláveis no estacionamento da loja, no dia 20 de dezembro de 2026, das 8h às 12h.</p>
<p>O objetivo é incentivar a separação do lixo em casa. Os moradores poderão trocar garrafas PET e latas de
alumínio por mudas de plantas e sacolas retornáveis.</p>
<p>Ficamos à disposição para qualquer esclarecimento pelo telefone (27) 0000-0000.</p>
<p class="np" style="margin-top:22px">Atenciosamente,</p>
<div class="assin"><div class="linha"></div><b>Maria Souza</b><br>Gerente</div>
"""

RELATORIO = """
<div class="cab"><span>Relatório de vendas · 1º semestre de 2026</span><span>Padaria Pão Quente</span></div>
<h1>Sumário</h1>
<div class="t"><b>1</b>&nbsp; Introdução<span class="dots"></span>3</div>
<div class="t"><b>2</b>&nbsp; Vendas do semestre<span class="dots"></span>4</div>
<div class="t n2">2.1&nbsp; Produtos mais vendidos<span class="dots"></span>5</div>
<div class="t n2">2.2&nbsp; Vendas por mês<span class="dots"></span>6</div>
<div class="t"><b>3</b>&nbsp; Clientes<span class="dots"></span>7</div>
<div class="t n2">3.1&nbsp; Pesquisa de satisfação<span class="dots"></span>8</div>
<div class="t"><b>4</b>&nbsp; Conclusão<span class="dots"></span>9</div>
<div class="rod">2</div>
"""

FOLHETO = f"""
<div class="marca">PADARIA PÃO QUENTE</div>
<h1>Café da manhã completo</h1>
<div class="ilus">{XICARA}{PAO}</div>
<div class="preco-linha"><div class="preco">R$ 14,90</div><div class="por">por pessoa,<br>todos os dias</div></div>
<div class="itens">Café ou suco · pão na chapa · bolo do dia</div>
<div class="cols"><div><b>Horário</b>Segunda a sábado<br>das 6h às 12h</div>
<div><b>Endereço</b>Rua das Palmeiras, 80<br>Centro · Aracruz</div></div>
"""

CURRICULO = """
<div class="top"><div class="foto">AF</div><div><h1>Ana Paula Ferreira</h1>
<div class="contato">Aracruz – ES · (27) 90000-0000 · ana.ferreira@email.exemplo</div></div></div>
<h2>Objetivo</h2><p>Vaga de auxiliar administrativo.</p>
<h2>Formação</h2><p><b>Ensino médio completo</b> · Escola Estadual Exemplo · 2025</p>
<h2>Cursos</h2><p><b>Informática Avançada – Aplicativos de Escritório</b> · SENAI · 2027</p>
<h2>Experiência</h2><p><b>Atendente</b> · Padaria Pão Quente · 2025 a 2026<br>
Atendimento ao cliente, caixa e controle de estoque.</p>
<h2>Habilidades</h2><p>Word, Excel e PowerPoint · Atendimento ao público · Trabalho em equipe</p>
"""


def word_html():
    row = "".join([
        item(a4(OFICIO, "oficio"), "Ofício", "A carta formal de empresas e órgãos públicos"),
        item(a4(RELATORIO, "relatorio"), "Relatório com sumário", "O Word monta o sumário com as páginas sozinho"),
        item(a4(FOLHETO, "folheto"), "Folheto", "Texto, imagem e cor para divulgar um comércio"),
        item(a4(CURRICULO, "cv"), "Currículo", "Pronto para mandar em PDF"),
    ])
    return page(WORD_CSS, f'<div class="row">{row}</div>')


# ---------------------------------------------------------------- PowerPoint
PPT_CSS = """
.slide .rodape{position:absolute;left:0;right:0;bottom:0;height:58px;background:#1E3A5F;color:#DCE6F2;display:flex;align-items:center;justify-content:space-between;padding:0 50px;font-size:21px;font-weight:500}
.slide .logo{position:absolute;top:34px;right:44px;width:66px;height:66px;border-radius:50%;background:#F28C28;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:25px}
.slide h2{position:absolute;top:44px;left:66px;font-size:48px;color:#1E3A5F;font-weight:800;max-width:1000px;letter-spacing:-.5px}
.slide.capa{background:linear-gradient(135deg,#1E3A5F 0%,#2F5A8A 100%)}
.slide.capa h1{position:absolute;left:84px;top:210px;font-size:92px;color:#fff;font-weight:900;letter-spacing:-2px}
.slide.capa .subt{position:absolute;left:88px;top:338px;font-size:36px;color:#F7C08A;font-weight:600}
.slide.capa .faixa{position:absolute;left:88px;top:404px;width:170px;height:9px;background:#F28C28;border-radius:5px}
.slide.capa .rodape{background:rgba(0,0,0,.25)}
.slide ul{position:absolute;top:178px;left:72px;width:650px;list-style:none}
.slide li{font-size:36px;color:#1F2937;margin-bottom:34px;padding-left:42px;position:relative;line-height:1.25}
.slide li:before{content:'';position:absolute;left:0;top:14px;width:18px;height:18px;border-radius:5px;background:#F28C28}
.slide .ilus{position:absolute;right:70px;top:170px;transform:scale(1.15);transform-origin:top right}
.slide .grafico{position:absolute;left:96px;right:96px;top:160px;bottom:92px;display:flex;flex-direction:column}
.slide .barras{flex:1;display:flex;align-items:flex-end;gap:44px;border-bottom:3px solid #CBD5E1;padding:0 26px}
.slide .barra{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%}
.slide .barra .v{font-size:26px;font-weight:800;color:#1E3A5F;margin-bottom:10px}
.slide .barra .b{width:100%;background:#2F5A8A;border-radius:10px 10px 0 0}
.slide .barra.destaque .b{background:#F28C28}
.slide .meses{display:flex;gap:44px;padding:12px 26px 0}
.slide .meses span{flex:1;text-align:center;font-size:25px;color:#475569;font-weight:600}
"""

MASTER = '<div class="logo">PQ</div><div class="rodape"><span>Padaria Pão Quente · 2026</span><span>{n}</span></div>'


def ppt_html():
    capa = ('<h1>Resultados de 2026</h1><div class="subt">Padaria Pão Quente · Aracruz</div>'
            '<div class="faixa"></div>' + MASTER.format(n=1))
    texto = ('<h2>Por que o café da manhã vende mais</h2><ul>'
             '<li>Clientes passam aqui antes do trabalho</li>'
             '<li>Combo com preço fechado</li>'
             '<li>Pão saindo do forno às 6h</li></ul>'
             f'<div class="ilus">{XICARA}</div>' + MASTER.format(n=2))
    valores = [("Jan", 12), ("Fev", 14), ("Mar", 13), ("Abr", 16), ("Mai", 18), ("Jun", 21)]
    barras = "".join(
        f'<div class="barra{" destaque" if v == 21 else ""}"><div class="v">{v}</div>'
        f'<div class="b" style="height:{v / 21 * 84:.1f}%"></div></div>' for _, v in valores)
    meses = "".join(f"<span>{m}</span>" for m, _ in valores)
    grafico = ('<h2>Vendas do café da manhã (R$ mil)</h2>'
               f'<div class="grafico"><div class="barras">{barras}</div><div class="meses">{meses}</div></div>'
               + MASTER.format(n=3))
    row = "".join([
        item(slide(capa, "capa"), "Slide de título"),
        item(slide(texto, "texto"), "Pouco texto e uma imagem"),
        item(slide(grafico, "graf"), "Gráfico"),
    ])
    nota = ('<div class="nota"><b>Slide mestre:</b> o mesmo rodapé, as mesmas cores e o mesmo símbolo '
            'aparecem sozinhos em todos os slides.</div>')
    return page(PPT_CSS, f'<div class="row">{row}</div>{nota}')


# ---------------------------------------------------------------- Excel
XL_CSS = """
.xl{width:720px;background:#fff;border-radius:14px;overflow:hidden}
.xl .topo{background:#217346;color:#fff;font-weight:600;font-size:19px;padding:13px 20px}
.xl .fbar{display:flex;align-items:center;gap:14px;padding:11px 16px;border-bottom:1px solid #E5E7EB;font-size:19px}
.xl .fbar .nome{border:1px solid #D1D5DB;border-radius:6px;padding:4px 12px;font-weight:600;color:#374151}
.xl .fbar .fx{font-style:italic;color:#6B7280;font-family:'Liberation Serif',serif;font-size:21px}
.xl .fbar .formula{font-family:'Liberation Mono',monospace;color:#111;font-size:19px}
table.grid{border-collapse:collapse;width:100%;font-family:'Carlito',sans-serif;font-size:19px}
table.grid th{background:#F3F4F6;color:#6B7280;font-weight:400;border:1px solid #E5E7EB;padding:6px 8px;font-family:'Inter';font-size:15px}
table.grid tr.hdr th{text-align:center}
table.grid td{border:1px solid #E5E7EB;padding:7px 10px;white-space:nowrap}
table.grid td.n{text-align:right}
table.grid td.h{font-weight:700;background:#E8F3EC;color:#14532D}
table.grid td.tot{font-weight:700;background:#F0FDF4}
table.grid td.sel{outline:3px solid #217346;outline-offset:-2px;background:#DCFCE7}
.lado{display:flex;flex-direction:column}
.xcard{width:340px;padding:24px 26px}
.xcard .tt{font-size:20px;font-weight:700;color:#1F2937;margin-bottom:18px}
.xcard .barras{display:flex;align-items:flex-end;gap:26px;height:210px;border-bottom:2px solid #D1D5DB;padding:0 12px}
.xcard .barra{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%}
.xcard .barra .v{font-size:15px;font-weight:700;color:#14532D;margin-bottom:6px;white-space:nowrap}
.xcard .barra .b{width:100%;background:#217346;border-radius:7px 7px 0 0}
.xcard .meses{display:flex;gap:26px;padding:8px 12px 0}
.xcard .meses span{flex:1;text-align:center;font-size:17px;color:#4B5563;font-weight:600}
table.piv{border-collapse:collapse;width:100%;font-family:'Carlito',sans-serif;font-size:19px}
table.piv th{background:#217346;color:#fff;text-align:left;padding:9px 10px;font-weight:700;font-size:17px}
table.piv th.n,table.piv td.n{text-align:right}
table.piv td{padding:9px 10px;border-bottom:1px solid #E5E7EB}
table.piv tr.tg td{font-weight:700;background:#E8F3EC;border-bottom:none}
"""


def excel_html():
    dados = [
        ("Jan", "Pão francês", "3.200", "0,80", "2.560,00"),
        ("Jan", "Bolo", "140", "25,00", "3.500,00"),
        ("Fev", "Pão francês", "3.450", "0,80", "2.760,00"),
        ("Fev", "Bolo", "160", "25,00", "4.000,00"),
        ("Mar", "Pão francês", "3.600", "0,80", "2.880,00"),
        ("Mar", "Bolo", "175", "25,00", "4.375,00"),
    ]
    linhas = ['<tr class="hdr"><th></th><th>A</th><th>B</th><th>C</th><th>D</th><th>E</th></tr>',
              '<tr><th>1</th><td class="h">Mês</td><td class="h">Produto</td><td class="h n">Quantidade</td>'
              '<td class="h n">Preço (R$)</td><td class="h n">Total (R$)</td></tr>']
    for i, (m, p, q, pr, t) in enumerate(dados, start=2):
        linhas.append(f'<tr><th>{i}</th><td>{m}</td><td>{p}</td><td class="n">{q}</td>'
                      f'<td class="n">{pr}</td><td class="n">{t}</td></tr>')
    linhas.append('<tr><th>8</th><td class="tot">Total</td><td class="tot"></td><td class="tot"></td>'
                  '<td class="tot"></td><td class="n tot sel">20.075,00</td></tr>')
    planilha = ('<div class="xl shadow"><div class="topo">Vendas da padaria.xlsx</div>'
                '<div class="fbar"><span class="nome">E8</span><span class="fx">fx</span>'
                '<span class="formula">=SOMA(E2:E7)</span></div>'
                f'<table class="grid">{"".join(linhas)}</table></div>')
    meses = [("Jan", 6060, "6.060"), ("Fev", 6760, "6.760"), ("Mar", 7255, "7.255")]
    barras = "".join(f'<div class="barra"><div class="v">R$ {txt}</div>'
                     f'<div class="b" style="height:{v / 7255 * 82:.1f}%"></div></div>' for _, v, txt in meses)
    grafico = ('<div class="card shadow xcard"><div class="tt">Total por mês (R$)</div>'
               f'<div class="barras">{barras}</div>'
               f'<div class="meses">{"".join(f"<span>{m}</span>" for m, _, _ in meses)}</div></div>')
    pivo = ('<div class="card shadow xcard"><div class="tt">Total por produto</div>'
            '<table class="piv"><tr><th>Produto</th><th class="n">Soma de Total (R$)</th></tr>'
            '<tr><td>Bolo</td><td class="n">11.875,00</td></tr>'
            '<tr><td>Pão francês</td><td class="n">8.200,00</td></tr>'
            '<tr class="tg"><td>Total geral</td><td class="n">20.075,00</td></tr></table></div>')
    row = "".join([
        item(planilha, "Fórmulas e funções", "A fórmula =SOMA(E2:E7) calcula o total", h=445, subw=520),
        item(grafico, "Gráfico", "Os números viram imagem", h=445),
        item(pivo, "Tabela dinâmica", "Resume a planilha inteira em segundos", h=445),
    ])
    return page(XL_CSS, f'<div class="row">{row}</div>')


# ---------------------------------------------------------------- Ferramentas colaborativas
COLAB_CSS = """
.grid2{display:grid;grid-template-columns:repeat(2,690px);gap:40px 48px;justify-content:center}
.ccard{width:690px;height:300px;padding:28px 32px}
.ccard .ct{font-size:23px;font-weight:700;color:#111827;margin-bottom:18px}
.av{width:46px;height:46px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:17px;flex:none}
.inp{border:1.5px solid #D1D5DB;border-radius:10px;padding:12px 16px;color:#9CA3AF;font-size:18px;margin-bottom:16px}
.pessoa{display:flex;align-items:center;gap:14px;margin-bottom:12px}
.pessoa .nm{flex:1;display:flex;flex-direction:column;font-size:18px;color:#111827}
.pessoa .nm span{font-size:15px;color:#6B7280}
.perm{font-size:17px;color:#374151;border:1.5px solid #E5E7EB;border-radius:8px;padding:7px 12px;font-weight:600;display:flex;align-items:center}
.btn{background:#2563EB;color:#fff;font-weight:700;font-size:18px;padding:10px 24px;border-radius:10px}
.btn2{color:#2563EB;font-weight:700;font-size:18px;padding:10px 18px;border:1.5px solid #BFDBFE;border-radius:10px}
.acoes{position:absolute;right:32px;bottom:26px;display:flex;gap:12px;align-items:center}
.coed .bar{display:flex;align-items:center;justify-content:space-between;margin-bottom:22px}
.coed .arq{font-size:21px;font-weight:700;color:#111827}
.coed .avs{display:flex;align-items:center;gap:8px}
.coed .avs .av{width:38px;height:38px;font-size:14px;border:3px solid #fff}
.coed .avs .edit{font-size:15px;color:#15803D;font-weight:600;margin-left:6px}
.coed .l{height:13px;background:#E5E7EB;border-radius:7px;margin-bottom:17px;position:relative}
.cursor{position:absolute;top:-8px;width:3px;height:29px;background:var(--c)}
.cursor i{position:absolute;top:-30px;left:0;background:var(--c);color:#fff;font-style:normal;font-size:14px;font-weight:700;padding:3px 9px;border-radius:6px 6px 6px 0;white-space:nowrap}
.email .campo{display:flex;gap:14px;border-bottom:1px solid #E5E7EB;padding:9px 0;font-size:18px;color:#111827}
.email .campo span{color:#6B7280;width:76px}
.email .corpo{font-size:17px;color:#374151;line-height:1.5;margin-top:12px}
.anexo{position:absolute;left:32px;bottom:24px;display:flex;align-items:center;gap:10px;background:#F9FAFB;border:1.5px solid #E5E7EB;border-radius:10px;padding:8px 14px;font-size:16px;font-weight:600;color:#111827}
.anexo small{color:#6B7280;font-weight:400}
.form .faixa{position:absolute;left:0;right:0;top:0;height:12px;background:#0F766E;border-radius:20px 20px 0 0}
.form .q{font-size:17px;color:#374151;font-weight:600;margin:6px 0 6px}
.form .linha{font-size:18px;color:#111827;border-bottom:2px solid #0F766E;padding:4px 0 6px;width:420px;margin-bottom:12px}
.form .radios{display:flex;align-items:center;gap:12px;font-size:18px;color:#111827}
.rd{width:22px;height:22px;border-radius:50%;border:2.5px solid #6B7280;display:inline-block;position:relative}
.rd.on{border-color:#0F766E}
.rd.on:after{content:'';position:absolute;inset:3px;border-radius:50%;background:#0F766E}
.form .resp{font-size:16px;color:#0F766E;font-weight:700;background:#CCFBF1;padding:7px 12px;border-radius:999px}
"""


def colab_html():
    compartilhar = (
        '<div class="card shadow ccard"><div class="ct">Compartilhar “Relatório de vendas.docx”</div>'
        '<div class="inp">Adicionar pessoas pelo nome ou e-mail</div>'
        '<div class="pessoa"><div class="av" style="background:#DBEAFE;color:#1D4ED8">AP</div>'
        '<div class="nm"><b>Ana Paula Ferreira</b><span>ana.ferreira@email.exemplo</span></div>'
        f'<div class="perm">Pode editar{CHEVRON}</div></div>'
        '<div class="pessoa"><div class="av" style="background:#DCFCE7;color:#15803D">CL</div>'
        '<div class="nm"><b>Carlos Lima</b><span>carlos.lima@email.exemplo</span></div>'
        f'<div class="perm">Pode ver{CHEVRON}</div></div></div>')
    linhas = [
        ("92%", None), ("78%", None), ("86%", ("62%", "#1D4ED8", "Ana")), ("64%", None),
        ("95%", None), ("72%", ("40%", "#15803D", "Carlos")), ("82%", None)]
    doc = ""
    for w, cur in linhas:
        c = (f'<span class="cursor" style="left:{cur[0]};--c:{cur[1]}"><i>{cur[2]}</i></span>' if cur else "")
        doc += f'<div class="l" style="width:{w}">{c}</div>'
    coedicao = (
        '<div class="card shadow ccard coed"><div class="bar"><span class="arq">Relatório de vendas.docx</span>'
        '<div class="avs"><div class="av" style="background:#DBEAFE;color:#1D4ED8">AP</div>'
        '<div class="av" style="background:#DCFCE7;color:#15803D;margin-left:-14px">CL</div>'
        '<span class="edit">2 pessoas editando</span></div></div>'
        f'<div style="padding-top:10px">{doc}</div></div>')
    email = (
        '<div class="card shadow ccard email"><div class="ct">Nova mensagem</div>'
        '<div class="campo"><span>Para</span>rh@empresa.exemplo</div>'
        '<div class="campo"><span>Assunto</span>Currículo – Ana Paula Ferreira</div>'
        '<div class="corpo">Prezados, envio em anexo o meu currículo para a vaga de auxiliar administrativo.<br>'
        'Atenciosamente, Ana Paula Ferreira</div>'
        f'<div class="anexo">{PDF_ICON}Curriculo_Ana_Paula.pdf <small>120 KB</small></div>'
        '<div class="acoes"><div class="btn">Enviar</div></div></div>')
    formulario = (
        '<div class="card shadow ccard form"><div class="faixa"></div>'
        '<div class="ct" style="margin-top:6px">Inscrição na feira de reciclagem</div>'
        '<div class="q">Nome completo</div><div class="linha">Ana Paula Ferreira</div>'
        '<div class="q">Qual dia você vai?</div>'
        '<div class="radios"><span class="rd on"></span>Sábado<span style="width:18px"></span>'
        '<span class="rd"></span>Domingo</div>'
        '<div class="acoes"><div class="resp">12 respostas</div>'
        '<div class="btn" style="background:#0F766E">Enviar</div></div></div>')
    grid = "".join([
        item(compartilhar, "Compartilhar com permissão de ver ou de editar"),
        item(coedicao, "Editar em grupo, ao mesmo tempo"),
        item(email, "E-mail profissional, com anexo"),
        item(formulario, "Formulário de inscrição"),
    ])
    return page(COLAB_CSS, f'<div class="grid2">{grid}</div>')


# ---------------------------------------------------------------- Segurança
SEG_CSS = """
.cel{width:320px;height:560px;border-radius:44px;background:#111827;padding:14px;position:relative}
.cel .tela{width:100%;height:100%;border-radius:32px;background:#F9FAFB;overflow:hidden;position:relative}
.cel .notch{position:absolute;top:14px;left:50%;transform:translateX(-50%);width:110px;height:24px;background:#111827;border-radius:0 0 16px 16px;z-index:2}
.sms .topo{padding:46px 18px 14px;background:#fff;border-bottom:1px solid #E5E7EB;text-align:center}
.sms .topo .avs{width:46px;height:46px;border-radius:50%;background:#D1D5DB;margin:0 auto 6px}
.sms .topo .num{font-size:17px;font-weight:700;color:#111827}
.sms .bolha{margin:22px 16px 0;background:#E5E7EB;border-radius:20px 20px 20px 6px;padding:16px 16px;font-size:16.5px;line-height:1.45;color:#111827}
.sms .bolha .lk{color:#2563EB;text-decoration:underline;white-space:nowrap}
.mk{display:inline-flex;width:26px;height:26px;border-radius:50%;background:#DC2626;color:#fff;font-weight:800;font-size:15px;align-items:center;justify-content:center;vertical-align:middle;margin-left:6px;font-style:normal}
.sms .hora{font-size:13px;color:#9CA3AF;margin:8px 0 0 20px}
.marca-n{position:absolute;width:34px;height:34px;border-radius:50%;background:#DC2626;color:#fff;font-weight:800;font-size:18px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 4px #fff}
.golpe{display:flex;gap:34px;align-items:center}
.legenda{display:flex;flex-direction:column;gap:20px;width:230px}
.legenda div{display:flex;align-items:center;gap:12px;font-size:20px;font-weight:600;color:#111827}
.legenda span{width:34px;height:34px;border-radius:50%;background:#DC2626;color:#fff;font-weight:800;font-size:18px;display:flex;align-items:center;justify-content:center;flex:none}
.senhas{width:480px;padding:28px 28px;display:flex;flex-direction:column;gap:22px}
.sen{border-radius:16px;padding:20px 20px}
.sen.fraca{background:#FEF2F2;border:2px solid #FECACA}
.sen.forte{background:#F0FDF4;border:2px solid #BBF7D0}
.sen .tag{display:inline-block;font-size:15px;font-weight:800;letter-spacing:1px;text-transform:uppercase;padding:4px 10px;border-radius:999px;color:#fff}
.sen.fraca .tag{background:#DC2626}
.sen.forte .tag{background:#16A34A}
.sen .pw{white-space:nowrap;font-family:'Liberation Mono',monospace;font-size:22px;font-weight:700;margin:12px 0 8px;color:#111827}
.sen .obs{font-size:17px;color:#374151;line-height:1.4}
.duas .tela{display:flex;flex-direction:column;align-items:center;padding:70px 22px 0;text-align:center}
.duas .tt{font-size:22px;font-weight:800;color:#111827;margin:18px 0 10px}
.duas .tx{font-size:16px;color:#4B5563;line-height:1.4}
.pin{display:flex;gap:8px;margin:26px 0 22px}
.pin span{width:32px;height:42px;border-bottom:3px solid #7C3AED;display:flex;align-items:center;justify-content:center;font-size:30px;color:#111827}
.duas .ok{font-size:15px;color:#6D28D9;background:#EDE9FE;border-radius:12px;padding:12px 14px;line-height:1.4;font-weight:600}
"""


def seg_html():
    sms = (
        '<div class="cel"><div class="notch"></div><div class="tela sms">'
        '<div class="topo"><div class="avs"></div><div class="num">(00) 90000-0000<i class="mk">1</i></div></div>'
        '<div class="bolha">BANCO EXEMPLO: sua conta será bloqueada <b>HOJE</b>.<i class="mk">2</i> Para evitar, '
        'confirme os seus dados em <span class="lk">atualiza-dados.exemplo</span><i class="mk">3</i></div>'
        '<div class="hora">Agora</div></div></div>')
    legenda = ('<div class="legenda"><div><span>1</span>Número desconhecido</div>'
               '<div><span>2</span>Pressa</div><div><span>3</span>Link estranho</div>'
               '<div style="font-weight:500;color:#4B5563;font-size:17px;line-height:1.4">Três sinais de golpe '
               'numa mensagem só</div></div>')
    golpe = f'<div class="golpe">{sms}{legenda}</div>'
    senhas = (
        '<div class="card shadow senhas">'
        '<div class="sen fraca"><span class="tag">Fraca</span><div class="pw">123456</div>'
        '<div class="obs">A senha mais usada do mundo. É a primeira que os golpistas tentam.</div></div>'
        '<div class="sen forte"><span class="tag">Forte</span><div class="pw">jacare-violao-nuvem-pastel</div>'
        '<div class="obs">Quatro palavras sem relação entre si: longa, difícil de adivinhar e fácil de lembrar.</div>'
        '</div></div>')
    duas = (
        '<div class="cel duas"><div class="notch"></div><div class="tela">'
        f'{CADEADO}<div class="tt">Confirmação em duas etapas</div>'
        '<div class="tx">Digite o seu PIN de 6 dígitos</div>'
        '<div class="pin"><span>•</span><span>•</span><span>•</span><span>•</span><span></span><span></span></div>'
        '<div class="ok">Mesmo com o código do SMS, ninguém entra na sua conta sem o seu PIN.</div>'
        '</div></div>')
    row = "".join([
        item(golpe, "Reconhecer golpes", h=580),
        item(senhas, "Criar senhas fortes", h=580),
        item(duas, "Proteger as suas contas", h=580),
    ])
    return page(SEG_CSS, f'<div class="row">{row}</div>')


PAGINAS = {
    "seguranca": seg_html,
    "word": word_html,
    "powerpoint": ppt_html,
    "colaboracao": colab_html,
    "excel": excel_html,
}


async def main(nomes):
    async with async_playwright() as p:
        chrome = "/usr/bin/google-chrome"
        browser = await (p.chromium.launch(executable_path=chrome) if os.path.exists(chrome) else p.chromium.launch())
        pg = await browser.new_page(viewport={"width": 1600, "height": 900}, device_scale_factor=1)
        for nome in nomes:
            html = PAGINAS[nome]()
            (OUT / f"{nome}.html").write_text(html, encoding="utf-8")
            await pg.set_content(html, wait_until="load")
            await pg.evaluate("document.fonts.ready")
            el = await pg.query_selector(".canvas")
            png = OUT / f"{nome}.png"
            await el.screenshot(path=str(png))
            Image.open(png).convert("RGB").save(OUT / f"{nome}.webp", "WEBP", quality=90, method=6)
            print(nome, "ok")
        await browser.close()


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1:] or list(PAGINAS)))
