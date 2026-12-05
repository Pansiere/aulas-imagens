"""Estilo comum das imagens das aulas: fundo cinza-claro, cartões brancos, fonte Inter.

Uso, num script de conjunto:

    sys.path.insert(0, str(pathlib.Path(__file__).parents[2]))
    from estilo import page, item, render
    render(PAGINAS, pathlib.Path(__file__).parent / "saida", sys.argv[1:])
"""
import asyncio
import os

from PIL import Image
from playwright.async_api import async_playwright

BASE_CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#F3F5F8}
body{font-family:'Inter',sans-serif;color:#1F2937;-webkit-font-smoothing:antialiased}
.canvas{width:1600px;padding:60px 70px 58px;background:#F3F5F8}
.row{display:flex;gap:44px;justify-content:center;align-items:flex-start}
.item{display:flex;flex-direction:column;align-items:center}
.label{margin-top:22px;font-size:26px;font-weight:700;color:#1F2937;text-align:center;letter-spacing:-.2px}
.sub{margin-top:6px;font-size:18px;color:#6B7280;text-align:center;line-height:1.35;max-width:360px}
.vis{display:flex;align-items:center;justify-content:center}
.shadow{box-shadow:0 16px 36px rgba(15,23,42,.13),0 3px 8px rgba(15,23,42,.08)}
.card{background:#fff;border-radius:20px;position:relative}
.nota{margin-top:34px;text-align:center;font-size:20px;color:#4B5563}
.nota b{color:#1F2937}
.alerta{background:#FEE2E2;color:#B91C1C;font-weight:700;padding:0 4px;border-radius:4px}
.lk{color:#2563EB;text-decoration:underline}
.cel{border-radius:44px;background:#111827;padding:14px;position:relative;flex:none}
.cel .tela{width:100%;height:100%;border-radius:32px;background:#F9FAFB;overflow:hidden;position:relative}
.cel .notch{position:absolute;top:14px;left:50%;transform:translateX(-50%);width:104px;height:22px;background:#111827;border-radius:0 0 15px 15px;z-index:3}
"""


def page(css, body):
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
            f'<style>{BASE_CSS}{css}</style></head><body><div class="canvas">{body}</div></body></html>')


def item(visual, label, sub=None, h=None, subw=None):
    estilo = f' style="max-width:{subw}px"' if subw else ''
    sub_html = f'<div class="sub"{estilo}>{sub}</div>' if sub else ''
    if h:
        visual = f'<div class="vis" style="height:{h}px">{visual}</div>'
    return f'<div class="item">{visual}<div class="label">{label}</div>{sub_html}</div>'


def celular(tela_html, largura=300, altura=560, classe=""):
    return (f'<div class="cel {classe}" style="width:{largura}px;height:{altura}px">'
            f'<div class="notch"></div><div class="tela">{tela_html}</div></div>')


async def _render(paginas, nomes, out):
    out.mkdir(exist_ok=True)
    async with async_playwright() as p:
        chrome = "/usr/bin/google-chrome"
        browser = await (p.chromium.launch(executable_path=chrome) if os.path.exists(chrome) else p.chromium.launch())
        pg = await browser.new_page(viewport={"width": 1600, "height": 900}, device_scale_factor=1)
        for nome in nomes:
            html = paginas[nome]()
            (out / f"{nome}.html").write_text(html, encoding="utf-8")
            await pg.set_content(html, wait_until="load")
            await pg.evaluate("document.fonts.ready")
            el = await pg.query_selector(".canvas")
            png = out / f"{nome}.png"
            await el.screenshot(path=str(png))
            Image.open(png).convert("RGB").save(out / f"{nome}.webp", "WEBP", quality=90, method=6)
            print(nome, "ok")
        await browser.close()


def render(paginas, out, nomes=None):
    asyncio.run(_render(paginas, nomes or list(paginas), out))
