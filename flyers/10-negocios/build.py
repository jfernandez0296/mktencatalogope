# Flyer "Buscamos ayudar a 10 negocios antes de que acabe el año". 1080x1350, 1080x1080 y 1080x1920.
# Uso: python3 build.py && node render.js
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(HERE, "..", "..", "videos", "encatalogo-promo", "assets", "img")
TD = "#A65353"
def icon(name, color=TD, sw=1.9):
    src = open(os.path.join(IMG, f"icon-{name}.svg")).read()
    inner = src[src.index(">", src.index("<svg")) + 1: src.rindex("</svg>")]
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{inner}</svg>')
def wa(color=TD):
    d = re.search(r'<path d="([^"]+)"', open(os.path.join(IMG, "logo-whatsapp.svg")).read()).group(1)
    return f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}" fill="{color}"/></svg>'
caps = [
  (icon("package"), "Saber qué tienes, dónde está y qué falta."),
  (icon("smartphone"), "Ver cómo va tu tienda desde el celular."),
  (icon("receipt"), "Vender, cobrar y facturar en el mismo flujo."),
  (wa(), "Responder por WhatsApp con stock real, fotos y precios."),
]
rows = "\n".join(f'    <li><span class="ic">{ic}</span><b>{t}</b></li>' for ic, t in caps)
slots = "".join(f'<i>{icon("store", TD, 1.8)}</i>' for _ in range(10))
def page(W, H, extra):
    return f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><title>Flyer: buscamos ayudar a 10 negocios</title>
<link rel="stylesheet" href="../../brand/encatalogo/tokens.css">
<style>
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{ background:#ccc; font-family: var(--ec-font-sans); color: var(--ec-ink); }}
  #flyer {{ position:relative; width:{W}px; height:{H}px; overflow:hidden; background: var(--ec-cream); padding:60px 72px 0; }}
  .brand {{ display:flex; align-items:center; gap:16px; font-size:34px; font-weight:700; }}
  .brand img {{ height:54px; }}
  .hero {{ display:grid; grid-template-columns:1fr 380px; gap:36px; margin-top:34px; align-items:center; }}
  .badge {{ display:inline-block; padding:11px 22px; border-radius:999px; background: var(--ec-terracotta-soft); color: var(--ec-terracotta-dark); font-size:19px; font-weight:700; letter-spacing:.12em; }}
  h1 {{ font-family: var(--ec-font-display); font-weight:400; font-size:60px; line-height:1.05; letter-spacing:-.01em; margin-top:22px; }}
  h1 .n {{ display:block; font-size:330px; line-height:.8; color: var(--ec-terracotta-dark); letter-spacing:-.03em; margin:14px 0 8px -10px; }}
  h1 em {{ color: var(--ec-terracotta-dark); }}
  .photo {{ height:520px; }}
  .photo img {{ width:100%; height:100%; object-fit:cover; object-position:50% 62%; border-radius:32px; display:block; }}
  ul {{ list-style:none; margin-top:34px; border-top:2px solid var(--ec-ink); }}
  li {{ display:grid; grid-template-columns:62px 1fr; align-items:center; padding:15px 0; border-bottom:2px solid var(--ec-border); }}
  li .ic {{ width:48px; height:48px; border-radius:13px; background: var(--ec-terracotta-soft); display:flex; align-items:center; justify-content:center; }}
  li .ic svg {{ width:28px; height:28px; }}
  li b {{ font-size:27px; font-weight:600; }}
  .slots {{ margin-top:30px; display:flex; align-items:center; gap:10px; }}
  .slots small {{ font-size:18px; font-weight:700; letter-spacing:.14em; color: var(--ec-terracotta-dark); margin-right:10px; white-space:nowrap; }}
  .slots i {{ width:54px; height:54px; border-radius:50%; background:#fff; border:2px solid var(--ec-border); display:flex; align-items:center; justify-content:center; }}
  .slots i svg {{ width:27px; height:27px; }}
  .foot {{ position:absolute; left:0; right:0; bottom:0; height:160px; background: var(--ec-ink); color:#fff; display:flex; align-items:center; justify-content:space-between; gap:30px; padding:0 72px; }}
  .foot .t {{ font-family: var(--ec-font-display); font-size:35px; line-height:1.08; white-space:nowrap; }}
  .foot .t span {{ display:block; font-family: var(--ec-font-sans); font-size:21px; color: var(--ec-terracotta); margin-top:8px; letter-spacing:.04em; }}
  .btn {{ flex:none; padding:24px 36px; border-radius:999px; background: var(--ec-terracotta); color: var(--ec-ink); font-size:29px; font-weight:700; }}
{extra}
</style></head><body>
<section id="flyer">
  <div class="brand"><img src="../../brand/encatalogo/logo/encatalogo-logo.svg" alt="">EnCatalogo.pe</div>
  <div class="hero">
    <div>
      <div class="badge">ANTES DE QUE ACABE EL AÑO</div>
      <h1>Buscamos ayudar a <span class="n">10</span>negocios a empezar el 2027 <em>en orden.</em></h1>
    </div>
    <div class="photo"><img src="../todo-en-uno/foto-tienda.jpg" alt="Dueña de una tienda de ropa revisa su celular"></div>
  </div>
  <ul>
{rows}
  </ul>
  <div class="slots"><small>SOLO 10 CUPOS</small>{slots}</div>
  <div class="foot">
    <div class="t">¿Tu negocio será uno de los 10?<span>CON TODA CONFIANZA · SIN COMPROMISO</span></div>
    <div class="btn">Escríbeme al interno</div>
  </div>
</section>
</body></html>'''
SQ = """
  #flyer { padding:44px 64px 0; }
  .brand { font-size:27px; gap:12px; } .brand img { height:40px; }
  .hero { grid-template-columns:1fr 300px; gap:32px; margin-top:20px; }
  .badge { font-size:15px; padding:8px 16px; }
  h1 { font-size:48px; margin-top:14px; } h1 .n { font-size:256px; margin:10px 0 6px -8px; }
  .photo { height:420px; } .photo img { border-radius:26px; object-position:50% 58%; }
  ul { margin-top:22px; }
  li { grid-template-columns:52px 1fr; padding:12px 0; } li .ic { width:40px; height:40px; border-radius:11px; } li .ic svg { width:23px; height:23px; }
  li b { font-size:23px; }
  .slots { margin-top:22px; gap:8px; } .slots small { font-size:15px; } .slots i { width:48px; height:48px; } .slots i svg { width:22px; height:22px; }
  .foot { height:118px; padding:0 64px; } .foot .t { font-size:29px; } .foot .t span { font-size:16px; margin-top:6px; } .btn { font-size:23px; padding:18px 28px; }
"""
ST = """
  #flyer { padding:150px 72px 0; }
  .brand { font-size:38px; } .brand img { height:60px; }
  .hero { grid-template-columns:1fr 370px; gap:30px; margin-top:48px; }
  .badge { font-size:21px; padding:12px 24px; }
  h1 { font-size:62px; margin-top:26px; } h1 .n { font-size:350px; }
  .photo { height:640px; }
  ul { margin-top:46px; }
  li { grid-template-columns:78px 1fr; padding:13px 0; } li .ic { width:60px; height:60px; } li .ic svg { width:34px; height:34px; }
  li b { font-size:30px; }
  .slots { margin-top:32px; flex-wrap:wrap; gap:14px; } .slots small { flex-basis:100%; font-size:21px; } .slots i { width:80px; height:80px; } .slots i svg { width:38px; height:38px; }
  .foot { height:330px; flex-direction:column; justify-content:center; gap:26px; text-align:center; padding-bottom:20px; }
  .foot .t { font-size:52px; } .foot .t span { font-size:24px; } .btn { font-size:35px; padding:26px 54px; }
"""
for name, W, H, extra in [("flyer", 1080, 1350, ""), ("flyer-cuadrado", 1080, 1080, SQ), ("flyer-historia", 1080, 1920, ST)]:
    open(os.path.join(HERE, name + ".html"), "w").write(page(W, H, extra))
