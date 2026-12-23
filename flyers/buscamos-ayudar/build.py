# Flyer "Buscamos ayudar a negocios a…" en 3 formatos (1080x1350, 1080x1080, 1080x1920).
# Uso: python3 build.py && node render.js
import os
HERE = os.path.dirname(os.path.abspath(__file__))
# Orden de marca: inventario, app móvil, caja y facturación, WhatsApp, IA (brand/encatalogo/frame.md).
items = [
  ("saber qué tienen, dónde está y qué falta.", "Inventario y traslados"),
  ("ver cómo va su tienda desde el celular.", "App móvil y analítica"),
  ("vender, cobrar y facturar en el mismo flujo.", "Caja y factura electrónica"),
  ("responder por WhatsApp con stock real, fotos y precios.", "Vendedor IA"),
  ("pasar de la foto del celular a la foto de catálogo.", "AI Studio"),
]
rows = "\n".join(f'''    <li><span class="n">0{i+1}</span><p><i>…</i>{t}</p><small>{k}</small></li>''' for i, (t, k) in enumerate(items))
def page(W, H, extra):
    return f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><title>Flyer: buscamos ayudar a negocios a…</title>
<link rel="stylesheet" href="../../brand/encatalogo/tokens.css">
<style>
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{ background:#ccc; font-family: var(--ec-font-sans); color: var(--ec-ink); }}
  #flyer {{ position:relative; width:{W}px; height:{H}px; overflow:hidden; background: var(--ec-cream); padding:60px 80px 0; }}
  .brand {{ display:flex; align-items:center; gap:16px; font-size:34px; font-weight:700; }}
  .brand img {{ height:54px; }}
  .badge {{ display:inline-block; margin-top:38px; padding:12px 26px; border-radius:999px; background: var(--ec-terracotta-soft); color: var(--ec-terracotta-dark); font-size:22px; font-weight:700; letter-spacing:.12em; }}
  h1 {{ font-family: var(--ec-font-display); font-weight:400; font-size:92px; line-height:1.02; letter-spacing:-.01em; margin-top:18px; text-wrap:balance; }}
  h1 em {{ color: var(--ec-terracotta-dark); }}
  ul {{ list-style:none; margin-top:26px; border-top:2px solid var(--ec-ink); }}
  li {{ display:grid; grid-template-columns:86px 1fr; column-gap:8px; align-items:baseline; padding:14px 0 15px; border-bottom:2px solid var(--ec-border); }}
  li .n {{ grid-row:1 / span 2; font-family: var(--ec-font-display); font-size:52px; line-height:1; color: var(--ec-terracotta); }}
  li p {{ font-family: var(--ec-font-display); font-size:37px; line-height:1.14; text-wrap:balance; }}
  li p i {{ color: var(--ec-terracotta-dark); margin-right:.08em; }}
  li small {{ display:block; margin-top:7px; font-size:19px; font-weight:700; letter-spacing:.14em; text-transform:uppercase; color: var(--ec-terracotta-dark); }}
  .promise {{ margin-top:26px; font-family: var(--ec-font-display); font-style:italic; font-size:34px; color: var(--ec-terracotta-dark); }}
  .foot {{ position:absolute; left:0; right:0; bottom:0; height:150px; background: var(--ec-ink); color:#fff; display:flex; align-items:center; justify-content:space-between; padding:0 80px; }}
  .foot .t {{ font-family: var(--ec-font-display); font-size:44px; line-height:1.05; }}
  .foot .t span {{ display:block; font-family: var(--ec-font-sans); font-size:22px; color: var(--ec-terracotta); margin-top:8px; letter-spacing:.04em; }}
  .btn {{ padding:24px 40px; border-radius:999px; background: var(--ec-terracotta); color: var(--ec-ink); font-size:30px; font-weight:700; }}
{extra}
</style></head><body>
<section id="flyer">
  <div class="brand"><img src="../../brand/encatalogo/logo/encatalogo-logo.svg" alt="">EnCatalogo.pe</div>
  <div class="badge">¿QUÉ BUSCAMOS?</div>
  <h1>Buscamos ayudar a negocios a<em>…</em></h1>
  <ul>
{rows}
  </ul>
  <p class="promise">Tu mercadería en orden. Tu negocio bajo control.</p>
  <div class="foot">
    <div class="t">Pruébalo 7 días gratis<span>SIN TARJETA · encatalogo.pe</span></div>
    <div class="btn">Crear mi cuenta</div>
  </div>
</section>
</body></html>'''
SQ = """
  #flyer { padding:56px 70px 0; }
  .brand { font-size:28px; gap:12px; } .brand img { height:42px; }
  .badge { margin-top:32px; font-size:17px; padding:9px 20px; }
  h1 { font-size:80px; margin-top:16px; }
  ul { margin-top:24px; }
  li { grid-template-columns:64px 1fr 250px; padding:14px 0 15px; }
  li .n { grid-row:auto; font-size:40px; }
  li p { font-size:32px; }
  li small { margin-top:0; font-size:15px; text-align:right; letter-spacing:.1em; }
  .promise { margin-top:24px; font-size:32px; }
  .foot { height:118px; padding:0 70px; } .foot .t { font-size:36px; } .foot .t span { font-size:18px; } .btn { font-size:25px; padding:19px 32px; }
"""
ST = """
  #flyer { padding:150px 72px 0; }
  .brand { font-size:38px; } .brand img { height:60px; }
  .badge { margin-top:54px; font-size:24px; padding:13px 28px; }
  h1 { font-size:104px; margin-top:24px; }
  ul { margin-top:38px; }
  li { grid-template-columns:100px 1fr; padding:19px 0 21px; }
  li .n { font-size:58px; } li p { font-size:42px; } li small { font-size:22px; margin-top:12px; }
  .promise { margin-top:30px; font-size:40px; }
  .foot { height:300px; flex-direction:column; justify-content:center; gap:30px; text-align:center; padding-bottom:20px; }
  .foot .t { font-size:56px; } .foot .t span { font-size:26px; } .btn { font-size:36px; padding:28px 56px; }
"""
for name, W, H, extra in [("flyer", 1080, 1350, ""), ("flyer-cuadrado", 1080, 1080, SQ), ("flyer-historia", 1080, 1920, ST)]:
    open(os.path.join(HERE, name + ".html"), "w").write(page(W, H, extra))
