"""Imagens do artigo "Golpes, senhas e verificação em duas etapas" (curso do SENAI)."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parents[2]))
from estilo import celular, item, page, render  # noqa: E402

OUT = pathlib.Path(__file__).parent / "saida"

# ---------------------------------------------------------------- ícones
ICONE_CHAVES = """<svg width="44" height="44" viewBox="0 0 48 48"><circle cx="16" cy="18" r="9" fill="none" stroke="#2563EB" stroke-width="4"/>
<path d="M23 22 l16 16 M33 32 l4 -4 M37 36 l4 -4" stroke="#2563EB" stroke-width="4" stroke-linecap="round" fill="none"/></svg>"""
ICONE_EMAIL = """<svg width="44" height="44" viewBox="0 0 48 48"><rect x="5" y="11" width="38" height="27" rx="5" fill="none" stroke="#7C3AED" stroke-width="4"/>
<path d="M7 14 l17 13 l17 -13" fill="none" stroke="#7C3AED" stroke-width="4" stroke-linejoin="round"/></svg>"""
ICONE_CELULAR = """<svg width="44" height="44" viewBox="0 0 48 48"><rect x="13" y="4" width="22" height="40" rx="5" fill="none" stroke="#16A34A" stroke-width="4"/>
<circle cx="24" cy="22" r="5" fill="none" stroke="#16A34A" stroke-width="3.5"/><path d="M24 27 v8 M24 31 h4" stroke="#16A34A" stroke-width="3.5" stroke-linecap="round"/></svg>"""
ICONE_BANCO = """<svg width="54" height="54" viewBox="0 0 48 48"><path d="M6 18 L24 7 L42 18 Z" fill="none" stroke="#2563EB" stroke-width="3.5" stroke-linejoin="round"/>
<path d="M11 21 v14 M19 21 v14 M29 21 v14 M37 21 v14 M7 39 h34" stroke="#2563EB" stroke-width="3.5" stroke-linecap="round"/></svg>"""
ICONE_DEVOLVE = """<svg width="54" height="54" viewBox="0 0 48 48"><path d="M38 24 a14 14 0 1 1 -5 -10.7" fill="none" stroke="#16A34A" stroke-width="4" stroke-linecap="round"/>
<path d="M34 6 v8 h-8" fill="none" stroke="#16A34A" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
<text x="24" y="30" font-family="Inter" font-size="15" font-weight="800" fill="#16A34A" text-anchor="middle">R$</text></svg>"""
ICONE_BO = """<svg width="54" height="54" viewBox="0 0 48 48"><path d="M11 5 h18 l9 9 v29 h-27 z" fill="none" stroke="#7C3AED" stroke-width="3.5" stroke-linejoin="round"/>
<path d="M16 22 h16 M16 29 h16 M16 36 h10" stroke="#7C3AED" stroke-width="3.5" stroke-linecap="round"/></svg>"""
CADEADO = """<svg width="58" height="66" viewBox="0 0 70 80"><path d="M18 36 v-12 a17 17 0 0 1 34 0 v12" fill="none" stroke="#0F766E" stroke-width="7"/>
<rect x="8" y="34" width="54" height="40" rx="9" fill="#0F766E"/><circle cx="35" cy="52" r="6" fill="#fff"/><rect x="32" y="54" width="6" height="11" rx="3" fill="#fff"/></svg>"""
SETA = """<svg width="56" height="56" viewBox="0 0 24 24"><path d="M9 5l7 7-7 7" fill="none" stroke="#9CA3AF" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>"""


# ---------------------------------------------------------------- 1. os cinco sinais de alerta
SINAIS_CSS = """
.cards5{display:flex;gap:24px;justify-content:center}
.scard{width:272px;padding:22px 18px 20px;display:flex;flex-direction:column}
.scard .topo{display:flex;align-items:center;gap:12px;height:58px}
.scard .num{width:38px;height:38px;border-radius:50%;background:#DC2626;color:#fff;font-weight:800;font-size:19px;display:flex;align-items:center;justify-content:center;flex:none}
.scard .tt{font-size:21px;font-weight:800;color:#111827;line-height:1.15}
.chat{height:170px;background:#EEF2F6;border-radius:14px;padding:14px;margin-top:14px;display:flex;flex-direction:column;justify-content:center}
.chat .de{font-size:13px;color:#6B7280;font-weight:700;margin-bottom:7px;letter-spacing:.2px}
.bolha{background:#fff;border-radius:16px 16px 16px 4px;padding:12px 14px;font-size:16.5px;line-height:1.42;color:#111827;box-shadow:0 1px 2px rgba(0,0,0,.06)}
.dica{margin-top:16px;font-size:16px;color:#4B5563;line-height:1.4;min-height:66px}
"""

SINAIS = [
    ("Pressa", "BANCO EXEMPLO",
     'Sua conta será bloqueada <span class="alerta">hoje</span>. Resolva <span class="alerta">agora</span>.',
     "A pressa é para você não parar para pensar."),
    ("Pede código, senha ou Pix", "CONTATO DESCONHECIDO",
     'Mandei um código para o seu celular sem querer. <span class="alerta" style="white-space:nowrap">Me passa ele?</span>',
     "Quem é de confiança não pede código nem senha."),
    ("Número desconhecido", "(00) 90000-0000",
     'Oi, mãe! <span class="alerta" style="white-space:nowrap">Troquei de número.</span> Salva esse aqui.',
     "Confirme com a pessoa pelo número antigo, numa ligação."),
    ("Link estranho", "ENTREGAS",
     'Sua encomenda está parada. Pague a taxa em <span class="lk alerta" style="white-space:nowrap">entrega.exemplo</span>',
     "Na dúvida, entre pelo aplicativo ou pelo site oficial."),
    ("Oferta boa demais", "LOJA PROMOÇÃO",
     'Celular novo por <span class="alerta" style="white-space:nowrap">R$ 299,00</span>. Só hoje, só no Pix!',
     "Preço muito abaixo do normal é isca."),
]


def sinais_html():
    cards = ""
    for i, (titulo, de, msg, dica) in enumerate(SINAIS, start=1):
        cards += (f'<div class="card shadow scard"><div class="topo"><div class="num">{i}</div>'
                  f'<div class="tt">{titulo}</div></div>'
                  f'<div class="chat"><div class="de">{de}</div><div class="bolha">{msg}</div></div>'
                  f'<div class="dica">{dica}</div></div>')
    return page(SINAIS_CSS, f'<div class="cards5">{cards}</div>')


# ---------------------------------------------------------------- 2. golpes comuns
GOLPES_CSS = """
.notif{margin:46px 12px 0;background:#fff;border-radius:16px;padding:12px 14px;box-shadow:0 4px 14px rgba(0,0,0,.12)}
.notif .app{font-size:12px;color:#6B7280;font-weight:700;display:flex;justify-content:space-between}
.notif .tx{font-size:14.5px;color:#111827;margin-top:4px;line-height:1.35}
.cab{display:flex;align-items:center;gap:10px;padding:14px 14px;border-bottom:1px solid #E5E7EB;background:#fff;margin-top:14px}
.cab .av{width:38px;height:38px;border-radius:50%;background:#D1D5DB}
.cab .nm{font-size:16px;font-weight:700;color:#111827}
.cab .st{font-size:12.5px;color:#6B7280}
.msg{margin:16px 14px 0;background:#fff;border-radius:16px 16px 16px 4px;padding:12px 14px;font-size:15.5px;line-height:1.42;color:#111827;box-shadow:0 1px 2px rgba(0,0,0,.08)}
.chamada{background:linear-gradient(180deg,#1F2937 0%,#111827 100%) !important;color:#fff;text-align:center;padding:76px 20px 0}
.chamada .rot{font-size:15px;color:#9CA3AF}
.chamada .quem{font-size:27px;font-weight:800;margin-top:10px}
.chamada .numt{font-size:16px;color:#D1D5DB;margin-top:6px}
.fala{margin:34px 4px 0;background:#fff;color:#111827;border-radius:16px;padding:14px 16px;font-size:15.5px;line-height:1.42;text-align:left}
.fala b{display:block;font-size:12px;color:#6B7280;letter-spacing:.3px;margin-bottom:4px}
.botoes{position:absolute;left:0;right:0;bottom:44px;display:flex;justify-content:space-around}
.botoes span{width:62px;height:62px;border-radius:50%;display:block}
.loja .perfil{display:flex;align-items:center;gap:10px;padding:52px 16px 12px;background:#fff}
.loja .perfil .av{width:40px;height:40px;border-radius:50%;background:linear-gradient(135deg,#F59E0B,#EF4444)}
.loja .perfil .nm{font-size:15.5px;font-weight:700;color:#111827}
.loja .perfil .novo{font-size:12.5px;color:#B91C1C;font-weight:700}
.loja .foto{height:170px;background:#E5E7EB;display:flex;align-items:center;justify-content:center}
.loja .foto div{width:84px;height:146px;border-radius:16px;background:#111827;border:5px solid #374151}
.loja .info{padding:14px 16px;background:#fff}
.loja .prod{font-size:17px;font-weight:700;color:#111827}
.loja .de{font-size:14px;color:#9CA3AF;text-decoration:line-through;margin-top:6px}
.loja .por{font-size:28px;font-weight:900;color:#DC2626}
.loja .pix{display:inline-block;margin-top:8px}
.loja .comprar{margin:12px 16px 0;background:#2563EB;color:#fff;text-align:center;font-weight:700;border-radius:10px;padding:11px}
"""


def golpes_html():
    clonagem = celular(
        '<div class="notif"><div class="app"><span>MENSAGENS</span><span>agora</span></div>'
        '<div class="tx">Seu código de verificação: <b style="white-space:nowrap">123-456</b>. Não compartilhe com ninguém.</div></div>'
        '<div class="cab"><div class="av"></div><div><div class="nm">Suporte</div>'
        '<div class="st">(00) 90000-0001</div></div></div>'
        '<div class="msg">Olá! Para manter a sua conta ativa, <span class="alerta">envie o código de 6 dígitos</span> '
        'que chegou por SMS.</div>')
    central = celular(
        '<div class="tela chamada" style="height:100%;border-radius:32px">'
        '<div class="rot">chamada recebida</div><div class="quem">Central de Segurança</div>'
        '<div class="numt">(00) 4000-0000</div>'
        '<div class="fala"><b>O QUE O GOLPISTA DIZ</b>“Detectamos uma compra suspeita. '
        '<span class="alerta">Confirme a sua senha</span> para cancelar.”</div>'
        '<div class="botoes"><span style="background:#DC2626"></span><span style="background:#16A34A"></span></div>'
        '</div>')
    loja = celular(
        '<div class="loja"><div class="perfil"><div class="av"></div><div><div class="nm">@ofertas.celular</div>'
        '<div class="novo">perfil criado há 5 dias</div></div></div>'
        '<div class="foto"><div></div></div>'
        '<div class="info"><div class="prod">Celular 256 GB, lacrado</div><div class="de">De R$ 2.499,00</div>'
        '<div class="por">R$ 399,00</div><span class="alerta pix">Pagamento só no Pix</span></div>'
        '<div class="comprar">Comprar</div></div>')
    row = "".join([
        item(clonagem, "Clonagem de WhatsApp", "Com o código, o golpista assume a sua conta e pede dinheiro aos seus contatos"),
        item(central, "Falsa central do banco", "Pede a sua senha ou pede para instalar um aplicativo"),
        item(loja, "Loja ou perfil falso", "Preço muito abaixo do normal e perfil novo: você paga e não recebe"),
    ])
    return page(GOLPES_CSS, f'<div class="row">{row}</div>')


# ---------------------------------------------------------------- 3. senhas
SENHAS_CSS = """
.lista{width:850px;padding:26px 30px}
.linha{display:grid;grid-template-columns:390px 1fr;align-items:center;gap:20px;padding:18px 4px;border-bottom:1px solid #EEF0F3}
.linha:last-child{border-bottom:none}
.pw{font-family:'Liberation Mono',monospace;font-size:22px;font-weight:700;color:#111827;white-space:nowrap}
.forca{display:flex;gap:6px;margin-top:10px}
.forca span{width:70px;height:9px;border-radius:5px;background:#E5E7EB}
.fraca .forca span:first-child{background:#DC2626}
.forte .forca span{background:#16A34A}
.tag{display:inline-block;font-size:13px;font-weight:800;letter-spacing:1px;text-transform:uppercase;padding:4px 10px;border-radius:999px;color:#fff;margin-bottom:6px}
.fraca .tag{background:#DC2626}
.forte .tag{background:#16A34A}
.motivo{font-size:18px;color:#374151;line-height:1.35}
.forte{background:#F0FDF4;border-radius:14px;padding:18px 14px !important;margin-top:6px}
.cuidados{display:flex;flex-direction:column;gap:20px;width:500px}
.cuid{display:flex;gap:18px;align-items:center;padding:22px 24px}
.cuid .ic{width:64px;height:64px;border-radius:16px;display:flex;align-items:center;justify-content:center;flex:none}
.cuid .t{font-size:21px;font-weight:800;color:#111827}
.cuid .s{font-size:16.5px;color:#4B5563;margin-top:4px;line-height:1.35}
"""

SENHAS = [
    ("123456", "fraca", "A senha mais usada do mundo. É a primeira que os golpistas tentam."),
    ("joao2005", "fraca", "Nome e ano de nascimento: fácil de adivinhar."),
    ("aracruz2026", "fraca", "Cidade e ano: está entre as primeiras tentativas."),
    ("jacare-violao-nuvem-pastel", "forte", "Quatro palavras sem relação: longa, difícil de adivinhar e fácil de lembrar."),
]


def senhas_html():
    linhas = ""
    for pw, nivel, motivo in SENHAS:
        tag = "Fraca" if nivel == "fraca" else "Forte"
        linhas += (f'<div class="linha {nivel}"><div><div class="pw">{pw}</div>'
                   f'<div class="forca"><span></span><span></span><span></span></div></div>'
                   f'<div><span class="tag">{tag}</span><div class="motivo">{motivo}</div></div></div>')
    lista = f'<div class="card shadow lista">{linhas}</div>'
    cuidados = (
        '<div class="cuidados">'
        f'<div class="card shadow cuid"><div class="ic" style="background:#DBEAFE">{ICONE_CHAVES}</div>'
        '<div><div class="t">Uma senha para cada conta</div>'
        '<div class="s">Se um site vazar a sua senha, as outras contas continuam seguras.</div></div></div>'
        f'<div class="card shadow cuid"><div class="ic" style="background:#EDE9FE">{ICONE_EMAIL}</div>'
        '<div><div class="t">Proteja primeiro o e-mail</div>'
        '<div class="s">É por ele que se recuperam as senhas das outras contas.</div></div></div>'
        f'<div class="card shadow cuid"><div class="ic" style="background:#DCFCE7">{ICONE_CELULAR}</div>'
        '<div><div class="t">Use o gerenciador de senhas</div>'
        '<div class="s">O do Google, no Android, ou o app Senhas, no iPhone.</div></div></div>'
        '</div>')
    row = item(lista, "Senha fraca e senha forte", h=540) + item(cuidados, "Três cuidados", h=540)
    return page(SENHAS_CSS, f'<div class="row">{row}</div>')


# ---------------------------------------------------------------- 4. confirmação em duas etapas no WhatsApp
DUAS_CSS = """
.passos{display:flex;gap:30px;justify-content:center}
.ap{background:#0F766E;color:#fff;font-size:15px;font-weight:700;padding:44px 14px 12px}
.ln{padding:13px 14px;font-size:14px;color:#111827;border-bottom:1px solid #EEF0F3;background:#fff}
.ln.perfil{display:flex;align-items:center;gap:10px;padding:14px}
.ln.perfil i{width:34px;height:34px;border-radius:50%;background:#D1D5DB;display:block}
.ln.on{background:#CCFBF1;outline:3px solid #0F766E;outline-offset:-3px;font-weight:700}
.corpo{padding:18px 14px;text-align:center}
.corpo p{font-size:13.5px;color:#374151;line-height:1.45}
.corpo .tt2{font-size:15px;font-weight:800;color:#111827;margin:10px 0 8px}
.bt{margin:16px auto 0;background:#0F766E;color:#fff;font-weight:700;font-size:14px;border-radius:999px;padding:10px 0;width:140px}
.bt.on{outline:4px solid #99F6E4}
.pin{display:flex;gap:6px;justify-content:center;margin:18px 0 6px}
.pin span{width:22px;height:30px;border-bottom:2.5px solid #0F766E;display:flex;align-items:center;justify-content:center;font-size:20px;color:#111827}
.campo{margin:12px 0 0;border-bottom:2px solid #0F766E;text-align:left;font-size:13.5px;padding:6px 2px;color:#111827}
.nlabel{display:inline-flex;width:30px;height:30px;border-radius:50%;background:#0F766E;color:#fff;font-size:16px;font-weight:800;align-items:center;justify-content:center;margin-right:8px;vertical-align:2px}
.passos .label{font-size:19px;max-width:240px;line-height:1.3}
"""


def duas_html():
    w, h = 236, 470
    t1 = ('<div class="ap">Configurações</div><div class="ln perfil"><i></i>Ana Paula</div>'
          '<div class="ln on">Conta</div><div class="ln">Privacidade</div><div class="ln">Conversas</div>'
          '<div class="ln">Notificações</div><div class="ln">Armazenamento</div>')
    t2 = ('<div class="ap">Conta</div><div class="ln">Notificações de segurança</div>'
          '<div class="ln on">Confirmação em duas etapas</div><div class="ln">Mudar número</div>'
          '<div class="ln">Apagar conta</div>')
    t3 = (f'<div class="ap">Confirmação em duas etapas</div><div class="corpo">{CADEADO}'
          '<div class="tt2">Mais segurança</div>'
          '<p>O PIN vai ser pedido quando alguém tentar registrar o seu número em outro celular.</p>'
          '<div class="bt on">Ativar</div></div>')
    t4 = ('<div class="ap">Confirmação em duas etapas</div><div class="corpo">'
          '<p style="margin-top:14px">Crie um PIN de 6 dígitos que você vai lembrar</p>'
          '<div class="pin"><span>•</span><span>•</span><span>•</span><span>•</span><span>•</span><span>•</span></div>'
          '<div class="bt">Avançar</div></div>')
    t5 = ('<div class="ap">Confirmação em duas etapas</div><div class="corpo">'
          '<p style="margin-top:6px">Adicione um e-mail para recuperar o PIN</p>'
          '<div class="campo">ana.ferreira@email.exemplo</div>'
          '<p style="margin-top:18px">Digite o código que chegou no e-mail</p>'
          '<div class="pin"><span>4</span><span>8</span><span>1</span><span>2</span><span>0</span><span>7</span></div>'
          '<div class="bt">Concluir</div></div>')
    passos = [
        (t1, "Configurações e depois Conta"),
        (t2, "Confirmação em duas etapas"),
        (t3, "Toque em Ativar"),
        (t4, "Crie o PIN de 6 dígitos"),
        (t5, "E-mail de recuperação e o código"),
    ]
    html = "".join(item(celular(t, w, h), f'<span class="nlabel">{i}</span>{rot}')
                   for i, (t, rot) in enumerate(passos, start=1))
    return page(DUAS_CSS, f'<div class="passos">{html}</div>')


# ---------------------------------------------------------------- 5. caiu num golpe?
CAIU_CSS = """
.fluxo{display:flex;align-items:center;justify-content:center;gap:10px}
.passo{width:390px;height:250px;padding:28px 30px;display:flex;flex-direction:column}
.passo .topo{display:flex;align-items:center;justify-content:space-between}
.passo .n{width:44px;height:44px;border-radius:50%;background:#111827;color:#fff;font-weight:800;font-size:21px;display:flex;align-items:center;justify-content:center}
.passo .t{font-size:25px;font-weight:800;color:#111827;margin-top:22px;line-height:1.2}
.passo .s{font-size:18px;color:#4B5563;margin-top:10px;line-height:1.4}
"""


def caiu_html():
    passos = [
        (ICONE_BANCO, "Avise o seu banco na hora", "Peça a contestação do Pix."),
        (ICONE_DEVOLVE, "O banco pede a devolução", "Pelo MED, o mecanismo de devolução do Pix."),
        (ICONE_BO, "Registre um boletim de ocorrência", "Guarde os prints da conversa e o comprovante do Pix."),
    ]
    partes = []
    for i, (ic, t, s) in enumerate(passos, start=1):
        partes.append(f'<div class="card shadow passo"><div class="topo"><div class="n">{i}</div>{ic}</div>'
                      f'<div class="t">{t}</div><div class="s">{s}</div></div>')
    fluxo = f'<div class="fluxo">{partes[0]}{SETA}{partes[1]}{SETA}{partes[2]}</div>'
    nota = '<div class="nota">Quanto antes você avisar o banco, <b>maior a chance de recuperar o dinheiro</b>.</div>'
    return page(CAIU_CSS, fluxo + nota)


PAGINAS = {
    "sinais-de-alerta": sinais_html,
    "golpes-comuns": golpes_html,
    "senhas": senhas_html,
    "duas-etapas-whatsapp": duas_html,
    "caiu-num-golpe": caiu_html,
}

if __name__ == "__main__":
    render(PAGINAS, OUT, sys.argv[1:])
