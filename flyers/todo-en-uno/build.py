# Flyer "todo en uno" con foto: promesa, 5 capacidades y para quién. 1080x1350, 1080x1080 y 1080x1920.
# Uso: python3 build.py && node render.js
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "..", "..", "videos", "encatalogo-promo", "assets", "img")
TD = "#A65353"
def icon(name, size=34, color=TD, sw=1.9):
    src = open(os.path.join(IMG, f"icon-{name}.svg")).read()
    inner = src[src.index(">", src.index("<svg")) + 1: src.rindex("</svg>")]
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{inner}</svg>')
def wa(size=32, color=TD):
    d = re.search(r'<path d="([^"]+)"', open(os.path.join(IMG, "logo-whatsapp.svg")).read()).group(1)
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" aria-hidden="true"><path d="{d}" fill="{color}"/></svg>'
# Orden de marca: inventario, app móvil, caja y facturación, WhatsApp, IA.
caps = [
  (icon("package"), "Inventario y traslados", "Stock por tienda, almacén y variante."),
  (icon("smartphone"), "App móvil y analítica", "Ventas y alertas de stock en tu celular."),
  (icon("receipt"), "Caja y factura electrónica", "Vendes, cobras y facturas en un flujo."),
  (wa(), "Vendedor IA en WhatsApp", "Responde con stock real, fotos y precios."),
  (icon("camera"), "Fotos de catálogo con IA", "De la foto del celular a la de catálogo."),
]
rows = "\n".join(f'    <li><span class="ic">{ic}</span><b>{t}</b><span class="d">{d}</span></li>' for ic, t, d in caps)
def page(W, H, extra):
    return f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><title>Flyer: todo EnCatalogo en uno</title>
<link rel="stylesheet" href="../../brand/encatalogo/tokens.css">
<style>
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{ background:#ccc; font-family: var(--ec-font-sans); color: var(--ec-ink); }}
  #flyer {{ position:relative; width:{W}px; height:{H}px; overflow:hidden; background: var(--ec-cream); padding:60px 72px 0; }}
  .brand {{ display:flex; align-items:center; gap:16px; font-size:34px; font-weight:700; }}
  .brand img {{ height:54px; }}
  .hero {{ display:grid; grid-template-columns:1fr 410px; gap:40px; margin-top:34px; align-items:center; }}
  .badge {{ display:inline-block; padding:11px 22px; border-radius:999px; background: var(--ec-terracotta-soft); color: var(--ec-terracotta-dark); font-size:19px; font-weight:700; letter-spacing:.12em; }}
  h1 {{ font-family: var(--ec-font-display); font-weight:400; font-size:74px; line-height:1.03; letter-spacing:-.01em; margin-top:22px; }}
  h1 em {{ color: var(--ec-terracotta-dark); }}
  .lead {{ font-size:25px; line-height:1.42; color: var(--ec-body); margin-top:22px; }}
  .lead b {{ color: var(--ec-ink); }}
  .photo {{ position:relative; height:540px; }}
  .photo img {{ width:100%; height:100%; object-fit:cover; object-position:50% 62%; border-radius:32px; display:block; }}
  .chip {{ position:absolute; left:-46px; bottom:34px; background:#fff; border:2px solid var(--ec-border); border-radius:22px; padding:16px 20px; box-shadow:0 2px 4px rgba(15,15,16,.05), 0 18px 44px rgba(15,15,16,.16); width:300px; }}
  .chip small {{ display:block; font-size:14px; font-weight:700; letter-spacing:.14em; color: var(--ec-terracotta-dark); }}
  .chip b {{ display:block; font-size:21px; margin-top:5px; line-height:1.25; }}
  .chip span {{ display:block; font-size:17px; color: var(--ec-body); margin-top:3px; }}
  ul {{ list-style:none; margin-top:34px; border-top:2px solid var(--ec-ink); }}
  li {{ display:grid; grid-template-columns:62px 372px 1fr; align-items:center; padding:10px 0; border-bottom:2px solid var(--ec-border); }}
  li .ic {{ width:48px; height:48px; border-radius:13px; background: var(--ec-terracotta-soft); display:flex; align-items:center; justify-content:center; }}
  li .ic svg {{ width:28px; height:28px; }}
  li b {{ font-size:26px; font-weight:700; }}
  li .d {{ font-size:22px; color: var(--ec-body); }}
  .who {{ margin-top:24px; display:flex; align-items:center; gap:10px; flex-wrap:wrap; }}
  .who small {{ font-size:17px; font-weight:700; letter-spacing:.14em; color: var(--ec-terracotta-dark); margin-right:4px; }}
  .who span {{ padding:9px 15px; border-radius:999px; background:#fff; border:2px solid var(--ec-border); font-size:18px; font-weight:600; }}
  .foot {{ position:absolute; left:0; right:0; bottom:0; height:150px; background: var(--ec-ink); color:#fff; display:flex; align-items:center; justify-content:space-between; padding:0 72px; }}
  .foot .t {{ font-family: var(--ec-font-display); font-size:44px; line-height:1.05; }}
  .foot .t span {{ display:block; font-family: var(--ec-font-sans); font-size:22px; color: var(--ec-terracotta); margin-top:8px; letter-spacing:.04em; }}
  .btn {{ padding:24px 40px; border-radius:999px; background: var(--ec-terracotta); color: var(--ec-ink); font-size:30px; font-weight:700; }}
{extra}
</style></head><body>
<section id="flyer">
  <div class="brand"><img src="../../brand/encatalogo/logo/encatalogo-logo.svg" alt="">EnCatalogo.pe</div>
  <div class="hero">
    <div>
      <div class="badge">TODO EN UN SOLO SISTEMA</div>
      <h1>Tu mercadería en orden. Tu negocio <em>bajo control.</em></h1>
      <p class="lead">Buscamos ayudar a negocios a <b>ordenar su inventario</b> y <b>vender por cualquier canal</b>, desde el celular.</p>
    </div>
    <div class="photo">
      <img src="foto-tienda.jpg" alt="Dueña de una tienda de ropa revisa su celular">
      <div class="chip"><small>TRASLADO EN CAMINO</small><b>18 prendas a Miraflores</b><span>Almacén → tienda</span></div>
    </div>
  </div>
  <ul>
{rows}
  </ul>
  <div class="who"><small>¿PARA QUIÉN?</small><span>Tiendas de moda</span><span>Marcas con varias sedes</span><span>Ventas por WhatsApp</span></div>
  <div class="foot">
    <div class="t">Pruébalo 7 días gratis<span>SIN TARJETA · encatalogo.pe</span></div>
    <div class="btn">Crear mi cuenta</div>
  </div>
</section>
</body></html>'''
SQ = """
  #flyer { padding:44px 64px 0; }
  .brand { font-size:27px; gap:12px; } .brand img { height:40px; }
  .hero { grid-template-columns:1fr 330px; gap:36px; margin-top:22px; }
  .badge { font-size:15px; padding:8px 16px; }
  h1 { font-size:58px; margin-top:14px; }
  .lead { font-size:21px; margin-top:14px; }
  .photo { height:426px; } .photo img { border-radius:26px; object-position:50% 58%; }
  .chip { width:240px; left:-40px; bottom:22px; padding:12px 16px; border-radius:18px; } .chip small { font-size:12px; } .chip b { font-size:17px; } .chip span { font-size:14px; }
  ul { margin-top:22px; }
  li { grid-template-columns:52px 330px 1fr; padding:11px 0; } li .ic { width:40px; height:40px; border-radius:11px; } li .ic svg { width:23px; height:23px; }
  li b { font-size:22px; } li .d { font-size:19px; }
  .who { margin-top:14px; gap:10px; } .who small { font-size:15px; } .who span { font-size:17px; padding:7px 14px; }
  .foot { height:112px; padding:0 64px; } .foot .t { font-size:34px; } .foot .t span { font-size:17px; margin-top:6px; } .btn { font-size:24px; padding:18px 30px; }
"""
ST = """
  #flyer { padding:150px 72px 0; }
  .brand { font-size:38px; } .brand img { height:60px; }
  .hero { display:block; margin-top:40px; }
  .badge { font-size:22px; padding:12px 26px; }
  h1 { font-size:86px; margin-top:22px; }
  .lead { font-size:30px; margin-top:20px; }
  .photo { height:430px; margin-top:32px; } .photo img { object-position:50% 46%; }
  .chip { left:auto; right:28px; bottom:28px; width:330px; } .chip small { font-size:15px; } .chip b { font-size:23px; } .chip span { font-size:18px; }
  ul { margin-top:32px; }
  li { grid-template-columns:76px 1fr; padding:9px 0; row-gap:2px; } li .ic { width:58px; height:58px; grid-row:1 / span 2; } li .ic svg { width:33px; height:33px; }
  li b { font-size:29px; } li .d { font-size:23px; grid-column:2; }
  .who { margin-top:22px; } .who small { font-size:19px; flex-basis:100%; } .who span { font-size:21px; }
  .foot { height:262px; flex-direction:column; justify-content:center; gap:22px; text-align:center; padding-bottom:14px; }
  .foot .t { font-size:54px; } .foot .t span { font-size:25px; } .btn { font-size:35px; padding:26px 54px; }
"""
for name, W, H, extra in [("flyer", 1080, 1350, ""), ("flyer-cuadrado", 1080, 1080, SQ), ("flyer-historia", 1080, 1920, ST)]:
    open(os.path.join(HERE, name + ".html"), "w").write(page(W, H, extra))
