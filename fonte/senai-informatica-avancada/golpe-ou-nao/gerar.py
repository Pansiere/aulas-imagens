"""Prints do exercício "Golpe ou não?" (curso do SENAI).

Os sinais de golpe NÃO são marcados nas imagens: quem acha é a turma.
A resposta e a explicação de cada print ficam no exercício do Aulab.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parents[2]))
from estilo import page, render  # noqa: E402

OUT = pathlib.Path(__file__).parent / "saida"

CSS = """
.canvas{width:900px;padding:44px 70px 46px;display:flex;justify-content:center}
.print{width:760px;border-radius:26px;overflow:hidden;background:#fff}
.h{display:flex;align-items:center;gap:16px;padding:22px 26px}
.h .v{font-size:40px;line-height:1;color:#6B7280;font-weight:300}
.h .av{width:54px;height:54px;border-radius:50%;flex:none;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:22px}
.h .nm{font-size:25px;font-weight:700}
.h .sb{font-size:17px;margin-top:2px}
.corpo{padding:26px 28px 34px}
.hora{text-align:center;font-size:16px;color:#6B7280;margin-bottom:18px;font-weight:600}
.b{font-size:25px;line-height:1.45;color:#111827;padding:18px 22px;max-width:640px}
.b + .b{margin-top:12px}
.url{color:#2563EB;text-decoration:underline;white-space:nowrap}
.nw{white-space:nowrap}
.b small{display:block;text-align:right;font-size:15px;color:#6B7280;margin-top:6px}

.sms .h{background:#fff;border-bottom:1px solid #E5E7EB;color:#111827}
.sms .h .sb{color:#6B7280}
.sms .corpo{background:#F9FAFB}
.sms .b{background:#E5E7EB;border-radius:24px 24px 24px 6px}

.chat .h{background:#0F766E;color:#fff}
.chat .h .v{color:#CCFBF1}
.chat .h .sb{color:#CCFBF1}
.chat .corpo{background:#EFE9E1}
.chat .b{background:#fff;border-radius:6px 22px 22px 22px;box-shadow:0 1px 2px rgba(0,0,0,.08)}

.dm .h{background:#fff;border-bottom:1px solid #E5E7EB;color:#111827}
.dm .h .av{background:linear-gradient(135deg,#F59E0B,#EC4899);color:#fff}
.dm .h .sb{color:#6B7280}
.dm .corpo{background:#fff}
.dm .b{background:#F3F4F6;border-radius:24px 24px 24px 6px}
.dm .foto{width:300px;height:220px;border-radius:20px;background:#E5E7EB;display:flex;align-items:center;justify-content:center;margin-bottom:12px}

.email .barra{background:#F3F4F6;color:#4B5563;font-size:17px;font-weight:600;padding:14px 26px;border-bottom:1px solid #E5E7EB}
.email .de{display:flex;align-items:center;gap:16px;padding:22px 28px 6px}
.email .de .av{width:54px;height:54px;border-radius:50%;background:#FDE68A;color:#92400E;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:22px}
.email .de .nm{font-size:21px;font-weight:700;color:#111827}
.email .de .end{font-size:16.5px;color:#6B7280}
.email .ass{font-size:26px;font-weight:800;color:#111827;padding:16px 28px 6px;line-height:1.3}
.email .tx{font-size:22px;color:#374151;line-height:1.5;padding:10px 28px 0}
.email .bt{display:inline-block;margin:24px 28px 34px;background:#16A34A;color:#fff;font-weight:800;font-size:21px;padding:14px 30px;border-radius:12px}

.cham{background:linear-gradient(180deg,#1F2937,#111827) !important;color:#fff;padding:40px 34px 38px;text-align:center}
.cham .rot{font-size:18px;color:#9CA3AF}
.cham .quem{font-size:34px;font-weight:800;margin-top:10px}
.cham .num{font-size:19px;color:#D1D5DB;margin-top:6px}
.cham .fala{margin:28px auto 0;max-width:660px;background:#fff;color:#111827;border-radius:20px;padding:22px 24px;font-size:24px;line-height:1.45;text-align:left}
.cham .fala b{display:block;font-size:14.5px;letter-spacing:.4px;color:#6B7280;margin-bottom:6px}
.cham .botoes{display:flex;justify-content:center;gap:120px;margin-top:30px}
.cham .botoes span{width:70px;height:70px;border-radius:50%;display:block}
"""

FONE = """<svg width="120" height="120" viewBox="0 0 48 48"><path d="M10 28 v-4 a14 14 0 0 1 28 0 v4" fill="none" stroke="#6B7280" stroke-width="3.5"/>
<rect x="7" y="27" width="8" height="13" rx="3" fill="#6B7280"/><rect x="33" y="27" width="8" height="13" rx="3" fill="#6B7280"/></svg>"""


def sms(remetente, texto, hora):
    return (f'<div class="print sms shadow"><div class="h"><span class="v">‹</span><div>'
            f'<div class="nm">{remetente}</div><div class="sb">Mensagem de texto</div></div></div>'
            f'<div class="corpo"><div class="hora">Hoje, {hora}</div><div class="b">{texto}</div></div></div>')


def conversa(nome, sub, iniciais, cor, mensagens):
    bolhas = "".join(f'<div class="b">{t}<small>{h}</small></div>' for t, h in mensagens)
    return (f'<div class="print chat shadow"><div class="h"><span class="v">‹</span>'
            f'<div class="av" style="background:{cor[0]};color:{cor[1]}">{iniciais}</div><div>'
            f'<div class="nm">{nome}</div><div class="sb">{sub}</div></div></div>'
            f'<div class="corpo"><div class="hora">Hoje</div>{bolhas}</div></div>')


def dm(usuario, texto, hora):
    return (f'<div class="print dm shadow"><div class="h"><span class="v">‹</span>'
            f'<div class="av">F</div><div><div class="nm">{usuario}</div><div class="sb">Mensagem direta</div></div></div>'
            f'<div class="corpo"><div class="hora">Hoje, {hora}</div><div class="foto">{FONE}</div>'
            f'<div class="b">{texto}</div></div></div>')


def email(de_nome, de_end, assunto, texto, botao):
    return (f'<div class="print email shadow"><div class="barra">Caixa de entrada</div>'
            f'<div class="de"><div class="av">{de_nome[0]}</div><div><div class="nm">{de_nome}</div>'
            f'<div class="end">{de_end} · para você</div></div></div>'
            f'<div class="ass">{assunto}</div><div class="tx">{texto}</div><div class="bt">{botao}</div></div>')


def chamada(quem, numero, fala):
    return (f'<div class="print shadow"><div class="cham"><div class="rot">chamada recebida</div>'
            f'<div class="quem">{quem}</div><div class="num">{numero}</div>'
            f'<div class="fala"><b>O QUE A PESSOA DIZ NA LIGAÇÃO</b>“{fala}”</div>'
            f'<div class="botoes"><span style="background:#DC2626"></span><span style="background:#16A34A"></span></div>'
            f'</div></div>')


DESCONHECIDO = ("#E5E7EB", "#6B7280")

PRINTS = [
    # 1 golpe: pressa + link estranho
    lambda: sms("BANCO EXEMPLO",
                "BANCO EXEMPLO: identificamos um acesso suspeito na sua conta. Ela será bloqueada em 2 horas. "
                "Regularize agora: <span class=\"url\">bancoexemplo-seguranca.exemplo</span>", "14:32"),
    # 2 golpe: falso parente
    lambda: conversa("(00) 90000-1234", "online", "?", DESCONHECIDO, [
        ("Oi pai, troquei de número. Salva esse.", "19:02"),
        ("Tô com um problema no app do banco. Consegue fazer um Pix de R$ 850,00 pra mim agora? "
         "Amanhã te devolvo.", "19:03")]),
    # 3 verdadeira: aviso de compra sem link
    lambda: sms("BANCO EXEMPLO",
                "BANCO EXEMPLO: compra aprovada no cartão final 4417, R$ 23,90 em PADARIA PAO QUENTE. "
                "Não reconhece a compra? Ligue para o número que está no verso do seu cartão.", "08:15"),
    # 4 golpe: pede o código
    lambda: conversa("Suporte", "(00) 90000-5555", "S", DESCONHECIDO, [
        ("Olá! Aqui é o suporte. Detectamos que a sua conta será desativada. Para manter a conta, "
         "envie o código de 6 dígitos que chegou por SMS.", "10:47")]),
    # 5 golpe: taxa de entrega
    lambda: sms("ENTREGAS",
                "Sua encomenda está retida por falta de pagamento de uma taxa de R$ 4,90. Pague em até 24 horas "
                "para ela não ser devolvida: <span class=\"url\">taxa-entrega.exemplo</span>", "11:20"),
    # 6 golpe: vaga de trabalho em casa
    lambda: conversa("(00) 90000-7777", "online", "?", DESCONHECIDO, [
        ("Vaga de trabalho em casa! Ganhe R$ 300,00 por dia só curtindo vídeos.", "16:05"),
        ("Para começar hoje, pague a taxa de cadastro de R$ 50,00 no Pix.", "16:05")]),
    # 7 verdadeira: mãe pede pão e leite
    lambda: conversa("Mãe", "visto por último hoje às 17:40", "M", ("#FDE68A", "#92400E"), [
        ("Filho, quando sair da aula passa no mercado e compra pão e leite? "
         "Te dou o dinheiro quando chegar.", "17:41")]),
    # 8 golpe: loja falsa
    lambda: dm("@fones.originais.oficial",
               "Fone sem fio original de R$ 899,00 por R$ 39,90! Últimas 3 unidades. "
               "Pagamento só no Pix, envio hoje.", "21:12"),
    # 9 golpe: CPF cancelado
    lambda: sms("GOV",
                "Seu CPF está com pendência e será CANCELADO hoje. Evite o bloqueio dos seus benefícios: "
                "<span class=\"url\">regulariza-cpf.exemplo</span>", "09:58"),
    # 10 golpe: falsa central pede para instalar aplicativo
    lambda: chamada("Central do Banco Exemplo", "(00) 4000-0000",
                    "Identificamos uma compra de R$ 2.890,00 no seu cartão. Para cancelar, instale o aplicativo "
                    "de suporte que vou mandar por mensagem e me passe o código que aparecer."),
    # 11 verdadeira: pedido saiu para entrega
    lambda: sms("LOJA EXEMPLO",
                "Seu pedido 48213 saiu para entrega e chega hoje até as 18h. Para acompanhar, "
                "abra o aplicativo da Loja Exemplo.", "07:30"),
    # 12 golpe: prêmio que pede senha
    lambda: email("Promoções Mercado Bom Preço", "premios@bompreco-premios.exemplo",
                  "Parabéns! Você ganhou um vale-compras de <span class=\"nw\">R$ 1.000,00</span>",
                  "Para receber, clique no botão e informe o seu CPF, o número do cartão e a senha do banco. "
                  "O prêmio expira hoje.", "Resgatar prêmio"),
]

PAGINAS = {f"print-{i:02d}": (lambda f=f: page(CSS, f())) for i, f in enumerate(PRINTS, start=1)}

if __name__ == "__main__":
    render(PAGINAS, OUT, sys.argv[1:])
