# Flyer 1080x1350 (4:5): ¿A qué negocios les sirve EnCatalogo? — Uso: python3 build.py && node render.js
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "..", "..", "videos", "encatalogo-promo", "assets", "img")
def icon(name, size, color, sw=2):
    src = open(os.path.join(IMG, f"icon-{name}.svg")).read()
    inner = src[src.index(">", src.index("<svg")) + 1: src.rindex("</svg>")]
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{inner}</svg>')
def wa(size, color):
    d = re.search(r'<path d="([^"]+)"', open(os.path.join(IMG, "logo-whatsapp.svg")).read()).group(1)
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" aria-hidden="true"><path d="{d}" fill="{color}"/></svg>'
TD = "#A65353"
items = [
  (icon("shirt", 52, TD, 1.8), "Tiendas de moda", "Ropa, calzado y accesorios. Stock por talla, color y variante."),
  (icon("store", 52, TD, 1.8), "Marcas con varias sedes", "Traslados entre tiendas y almacén. Todo desde el celular."),
  (wa(48, TD), "Negocios que venden por WhatsApp", "Vendedor IA con stock real, fotos y precios. Valida Yape y Plin."),
]
rows = "\n".join(f'''    <div class="it card"><div class="ic">{ic}</div><div><small>0{i+1}</small><b>{t}</b><span>{s}</span></div></div>''' for i, (ic, t, s) in enumerate(items))
def page(W, H, extra):
    return f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><title>Flyer: a qué negocios les sirve</title>
<link rel="stylesheet" href="../../brand/encatalogo/tokens.css">
<style>
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{ background:#ccc; font-family: var(--ec-font-sans); color: var(--ec-ink); }}
  #flyer {{ position:relative; width:{W}px; height:{H}px; overflow:hidden; background: var(--ec-cream); padding:72px 80px 0; }}
  .brand {{ display:flex; align-items:center; gap:16px; font-size:34px; font-weight:700; }}
  .brand img {{ height:54px; }}
  .badge {{ display:inline-block; margin-top:54px; padding:12px 26px; border-radius:999px; background: var(--ec-terracotta-soft); color: var(--ec-terracotta-dark); font-size:22px; font-weight:700; letter-spacing:.12em; }}
  h1 {{ font-family: var(--ec-font-display); font-weight:400; font-size:96px; line-height:1.02; letter-spacing:-.01em; margin-top:24px; }}
  h1 em {{ color: var(--ec-terracotta-dark); }}
  .lead {{ font-size:31px; line-height:1.4; color: var(--ec-body); margin-top:22px; }}
  .lead b {{ color: var(--ec-ink); }}
  .card {{ background:#fff; border:2px solid var(--ec-border); border-radius:32px; box-shadow: 0 2px 4px rgba(15,15,16,.04), 0 20px 50px rgba(15,15,16,.07); }}
  .list {{ margin-top:34px; display:flex; flex-direction:column; gap:18px; }}
  .it {{ display:flex; gap:26px; align-items:center; padding:24px 30px; }}
  .ic {{ flex:none; width:92px; height:92px; border-radius:24px; background: var(--ec-terracotta-soft); display:flex; align-items:center; justify-content:center; }}
  .it small {{ display:block; font-size:20px; font-weight:700; letter-spacing:.14em; color: var(--ec-terracotta-dark); }}
  .it b {{ display:block; font-size:33px; font-weight:700; margin-top:2px; }}
  .it span {{ display:block; font-size:24px; color: var(--ec-body); margin-top:6px; line-height:1.3; }}
  .no {{ margin-top:22px; display:flex; align-items:center; gap:14px; font-size:23px; color: var(--ec-muted); }}
  .no i {{ font-style:normal; display:inline-flex; width:30px; height:30px; border-radius:15px; background: var(--ec-border); color: var(--ec-body); align-items:center; justify-content:center; font-size:18px; font-weight:700; }}
  .foot {{ position:absolute; left:0; right:0; bottom:0; height:150px; background: var(--ec-ink); color:#fff; display:flex; align-items:center; justify-content:space-between; padding:0 80px; }}
  .foot .t {{ font-family: var(--ec-font-display); font-size:44px; line-height:1.05; }}
  .foot .t span {{ display:block; font-family: var(--ec-font-sans); font-size:22px; color: var(--ec-terracotta); margin-top:8px; letter-spacing:.04em; }}
  .btn {{ padding:24px 40px; border-radius:999px; background: var(--ec-terracotta); color: var(--ec-ink); font-size:30px; font-weight:700; }}
{extra}
</style></head><body>
<section id="flyer">
  <div class="brand"><img src="../../brand/encatalogo/logo/encatalogo-logo.svg" alt="">EnCatalogo.pe</div>
  <div class="badge">¿ES PARA TU NEGOCIO?</div>
  <h1>¿A qué negocios les <em>sirve</em> EnCatalogo?</h1>
  <p class="lead">Si vendes <b>productos con precio</b> y tus clientes te escriben por <b>WhatsApp</b>, probablemente a ti.</p>
  <div class="list">
{rows}
  </div>
  <div class="no"><i>✕</i>No es para ti si cotizas cada trabajo a medida o vendes solo en persona.</div>
  <div class="foot">
    <div class="t">Pruébalo 7 días gratis<span>SIN TARJETA · encatalogo.pe</span></div>
    <div class="btn">Crear mi cuenta</div>
  </div>
</section>
</body></html>'''
SQ = """
  #flyer { padding:56px 70px 0; }
  .brand { font-size:30px; } .brand img { height:46px; }
  .badge { margin-top:30px; font-size:19px; padding:10px 22px; }
  h1 { font-size:74px; margin-top:16px; }
  .lead { font-size:26px; margin-top:14px; }
  .list { margin-top:22px; gap:12px; }
  .it { padding:16px 24px; gap:20px; } .ic { width:70px; height:70px; } .ic svg { width:38px; height:38px; }
  .it small { font-size:16px; } .it b { font-size:28px; } .it span { font-size:20px; margin-top:2px; }
  .no { margin-top:16px; font-size:19px; } .no i { width:24px; height:24px; font-size:14px; }
  .foot { height:124px; padding:0 70px; } .foot .t { font-size:38px; } .foot .t span { font-size:19px; } .btn { font-size:26px; padding:20px 34px; }
"""
ST = """
  #flyer { padding:150px 72px 0; }
  .brand { font-size:38px; } .brand img { height:60px; }
  .badge { margin-top:56px; font-size:24px; padding:13px 28px; }
  h1 { font-size:100px; margin-top:24px; }
  .lead { font-size:34px; margin-top:24px; }
  .list { margin-top:44px; gap:20px; }
  .it { padding:28px 30px; } .ic { width:100px; height:100px; } .ic svg { width:56px; height:56px; }
  .it small { font-size:21px; } .it b { font-size:35px; } .it span { font-size:26px; }
  .no { margin-top:28px; font-size:25px; }
  .foot { height:340px; flex-direction:column; justify-content:center; gap:30px; text-align:center; padding-bottom:40px; }
  .foot .t { font-size:56px; } .foot .t span { font-size:26px; } .btn { font-size:36px; padding:28px 56px; }
"""
for name, W, H, extra in [("flyer", 1080, 1350, ""), ("flyer-cuadrado", 1080, 1080, SQ), ("flyer-historia", 1080, 1920, ST)]:
    open(os.path.join(HERE, name + ".html"), "w").write(page(W, H, extra))
