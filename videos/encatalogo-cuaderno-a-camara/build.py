# Edición del video a cámara "Si todavía anotas tus ventas en un cuaderno…" con la identidad de EnCatalogo.pe.
# Uso: python3 build.py   → escribe public/index.html, public/cards/*.html y storyboard.json
# Fuente: stt.json (ElevenLabs Scribe, tiempos por palabra sobre el video original).
# public/input-video.mp4 ya tiene recortados 0–1.3 s y la pausa 5.7–10.5 s del original, y va a velocidad 1.1x.
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "public")
FPS, WD, HT = 30, 1080, 1920
SPEED = 1.1
DUR = 49.637

def remap(t):  # tiempo del original → tiempo del video recortado
    return round((t - 1.3 if t < 6 else t - 6.1) / SPEED, 3)

FIX = {"Seguro": "¿Seguro", "pasado.": "pasado?", "notas": "anotas", "sabe": "sabes", "Catálogo.": "EnCatalogo.", "catálogo.pe.": "encatalogo.pe"}
words = [w for w in json.load(open(os.path.join(HERE, "stt.json")))["words"] if w["type"] == "word"]
W = []
for i, w in enumerate(words):
    t = w["text"]
    if t == "En" and i + 1 < len(words) and words[i + 1]["text"].startswith("Catálogo"):
        continue
    t = FIX.get(t, t)
    W.append({"text": t, "start": remap(w["start"]), "end": remap(w["end"])})
json.dump(W, open(os.path.join(HERE, "transcript.json"), "w"), ensure_ascii=False, indent=0)

# ---------- subtítulos: frases cortas (≤ 4 palabras / ~24 caracteres), corte en puntuación
caps, cur = [], []
for w in W:
    cur.append(w)
    txt = " ".join(x["text"] for x in cur)
    if re.search(r"[,.?!]$", w["text"]) or len(cur) >= 4 or len(txt) > 22:
        caps.append(cur); cur = []
if cur: caps.append(cur)
HL = {"cuaderno,", "talla", "medianoche", "excel", "encatalogo.", "stock", "celular", "boleta", "whatsapp", "ia", "gratis", "tarjeta", "7", "automática.", "tecnología."}
def capword(t):
    k = t.lower()
    return f'<b>{t}</b>' if k in HL or k.rstrip(",.") in {"excel", "whatsapp", "stock", "celular", "talla", "boleta", "gratis", "tarjeta"} else t
CAP_HTML, CAP_JS = [], []
for i, c in enumerate(caps):
    a = c[0]["start"]; b = caps[i + 1][0]["start"] if i + 1 < len(caps) else c[-1]["end"] + 0.4
    b = min(b, c[-1]["end"] + 0.5)
    ws_html = []
    for j, x in enumerate(c):
        hl = capword(x["text"]).startswith("<b>")
        ws_html.append(f'<i id="w{i}_{j}" class="w{" hl" if hl else ""}">{x["text"]}</i>')
        nxt = c[j + 1]["start"] if j + 1 < len(c) else b
        base = "#D99873" if hl else "#FFFFFF"
        CAP_JS.append(f'tl.to("#w{i}_{j}", {{ color:"#F2C9A8", scale:1.12, duration:.08, ease:"power2.out" }}, {x["start"]:.3f}); tl.to("#w{i}_{j}", {{ color:"{base}", scale:1, duration:.12 }}, {max(x["start"] + .1, nxt - .02):.3f});')
    CAP_HTML.append(f'<div class="cap" id="cap{i}"><span>{" ".join(ws_html)}</span></div>')
    CAP_JS.append(f'capShow("#cap{i}", {a:.3f}, {b:.3f});')

def t_of(word, nth=0):
    hits = [w["start"] for w in W if w["text"].lower().strip(",.") == word]
    return hits[nth]

# ---------- íconos
def icon(name, size, color="#A65353", sw=1.8):
    src = open(os.path.join(PUB, "img", f"icon-{name}.svg")).read()
    inner = src[src.index(">", src.index("<svg")) + 1: src.rindex("</svg>")]
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{inner}</svg>')
def wa(size, color):
    d = re.search(r'<path d="([^"]+)"', open(os.path.join(PUB, "img", "logo-whatsapp.svg")).read()).group(1)
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" aria-hidden="true"><path d="{d}" fill="{color}"/></svg>'

# ---------- tarjetas (zona lower-third: x 60, y 1150, 960×330), salvo la de cierre (pantalla completa)
CARDS = [
    dict(id="card-01", start=0.25, end=3.9, kind="hook", kicker="¿TODAVÍA ANOTAS EN UN CUADERNO?", title="Escúchame <em>un minuto</em>", ic=icon("book-open", 64)),
    dict(id="card-02", start=t_of("uno") - 0.1, end=t_of("dos") - 0.15, kind="num", n="1", title="¿Me queda la talla?", sub="El cliente pregunta y no sabes si hay.", ic=icon("shirt", 60)),
    dict(id="card-03", start=t_of("dos") - 0.1, end=t_of("tres") - 0.15, kind="num", n="2", title="Chats hasta la medianoche", sub="Y aun así se escapan ventas.", ic=icon("clock", 60)),
    dict(id="card-04", start=t_of("tres") - 0.1, end=t_of("por") - 0.15, kind="num", n="3", title="El cuaderno no cuadra", sub="Ni el Excel con lo que hay en tienda.", ic=icon("calculator", 60)),
    dict(id="card-05", start=t_of("por") - 0.05, end=t_of("cada") - 0.1, kind="brand"),
    dict(id="card-06", start=t_of("cada") - 0.05, end=t_of("ves") - 0.1, kind="stock"),
    dict(id="card-07", start=t_of("ves") - 0.05, end=t_of("emites") - 0.1, kind="feat", kicker="APP MÓVIL", title="¿Qué tienes y qué te falta?", sub="Desde el celular.", ic=icon("smartphone", 60)),
    dict(id="card-08", start=t_of("emites") - 0.05, end=t_of("y", 3) - 0.05, kind="feat", kicker="CAJA", title="Comprobante en el momento", sub="Cada venta, en el mismo flujo.", ic=icon("receipt", 60)),
    dict(id="card-09", start=t_of("y", 3) - 0.05, end=t_of("y", 4) - 0.1, kind="wa"),
    dict(id="card-10", start=t_of("y", 4) - 0.05, end=t_of("pruébalo") - 0.1, kind="tech"),
    dict(id="card-11", start=t_of("pruébalo") - 0.05, end=DUR, kind="cta"),
]
ANIM = []  # (selector, from, to, at_abs)
def a(sel, frm, to, at): ANIM.append((sel, frm, to, at))

def body(c):
    cid, k = c["id"], c["kind"]
    S = f'.card[data-card-id="{cid}"]'
    if k == "hook":
        a(f"{S} .ic", "{opacity:0,scale:.6}", "{opacity:1,scale:1,duration:.4,ease:'back.out(1.8)'}", c["start"] + .15)
        a(f"{S} .k", "{opacity:0,y:16}", "{opacity:1,y:0,duration:.4,ease:'power3.out'}", c["start"] + .25)
        a(f"{S} .t", "{opacity:0,y:24}", "{opacity:1,y:0,duration:.5,ease:'power3.out'}", c["start"] + .45)
        return f'<div class="root panel row"><div class="ic">{c["ic"]}</div><div><div class="k">{c["kicker"]}</div><div class="t">{c["title"]}</div></div></div>'
    if k == "num":
        a(f"{S} .num", "{opacity:0,scale:.5,rotation:-8}", "{opacity:1,scale:1,rotation:0,duration:.45,ease:'back.out(2)'}", c["start"] + .1)
        a(f"{S} .t", "{opacity:0,x:-40}", "{opacity:1,x:0,duration:.45,ease:'power3.out'}", c["start"] + .25)
        a(f"{S} .s", "{opacity:0,y:14}", "{opacity:1,y:0,duration:.4,ease:'power2.out'}", c["start"] + .5)
        a(f"{S} .ic", "{opacity:0,scale:.6}", "{opacity:1,scale:1,duration:.35,ease:'back.out(1.8)'}", c["start"] + .6)
        return f'<div class="root panel row"><div class="num">{c["n"]}</div><div class="grow"><div class="t">{c["title"]}</div><div class="s">{c["sub"]}</div></div><div class="ic sm">{c["ic"]}</div></div>'
    if k == "brand":
        a(f"{S} .logo", "{opacity:0,scale:.6}", "{opacity:1,scale:1,duration:.5,ease:'back.out(1.6)'}", c["start"] + .1)
        a(f"{S} .t", "{opacity:0,y:20}", "{opacity:1,y:0,duration:.45,ease:'power3.out'}", c["start"] + .35)
        return '<div class="root panel col center"><img class="logo" src="img/encatalogo-logo.svg" alt=""><div class="t">Por eso creamos <em>EnCatalogo</em></div></div>'
    if k == "stock":
        a(f"{S} .t", "{opacity:0,x:-40}", "{opacity:1,x:0,duration:.45,ease:'power3.out'}", c["start"] + .1)
        a(f"{S} .sale", "{opacity:0,scale:.6}", "{opacity:1,scale:1,duration:.35,ease:'back.out(2)'}", c["start"] + .9)
        a(f"{S} .badge-ok", "{opacity:0,y:12}", "{opacity:1,y:0,duration:.35,ease:'power2.out'}", t_of("automática") - .05)
        return (f'<div class="root panel row"><div class="grow"><div class="k">INVENTARIO</div><div class="t">Cada venta descuenta tu stock</div>'
                f'<div class="badge-ok">{icon("circle-check", 30, "#3F7A4F", 2.2)} Automático</div></div>'
                f'<div class="stockbox"><small>STOCK · TALLA M</small><b id="{cid}-n">24</b><span class="sale">−1 venta</span></div></div>')
    if k == "feat":
        a(f"{S} .ic", "{opacity:0,scale:.6}", "{opacity:1,scale:1,duration:.35,ease:'back.out(1.8)'}", c["start"] + .1)
        a(f"{S} .k", "{opacity:0,y:12}", "{opacity:1,y:0,duration:.35,ease:'power2.out'}", c["start"] + .2)
        a(f"{S} .t", "{opacity:0,x:-40}", "{opacity:1,x:0,duration:.45,ease:'power3.out'}", c["start"] + .3)
        a(f"{S} .s", "{opacity:0,y:12}", "{opacity:1,y:0,duration:.35,ease:'power2.out'}", c["start"] + .55)
        return f'<div class="root panel row"><div class="ic">{c["ic"]}</div><div class="grow"><div class="k">{c["kicker"]}</div><div class="t">{c["title"]}</div><div class="s">{c["sub"]}</div></div></div>'
    if k == "wa":
        a(f"{S} .bub.in", "{opacity:0,y:20}", "{opacity:1,y:0,duration:.35,ease:'back.out(1.6)'}", c["start"] + .2)
        a(f"{S} .bub.out", "{opacity:0,y:20}", "{opacity:1,y:0,duration:.35,ease:'back.out(1.6)'}", t_of("precios") - .1)
        a(f"{S} .moon", "{opacity:0,scale:.6}", "{opacity:1,scale:1,duration:.35,ease:'back.out(2)'}", t_of("duermes") - .1)
        return (f'<div class="root panel dark"><div class="wahead"><span class="wa">{wa(34, "#fff")}</span><b>Vendedor IA</b><i>en WhatsApp</i>'
                f'<span class="moon">Responde incluso de noche</span></div>'
                '<div class="bub in">¿Tienes la blusa en talla M?</div>'
                '<div class="bub out">Sí, quedan 4 · S/ 89 ✓</div></div>')
    if k == "tech":
        a(f"{S} .t", "{opacity:0,x:-40}", "{opacity:1,x:0,duration:.45,ease:'power3.out'}", c["start"] + .1)
        a(f"{S} .chip.c1", "{opacity:0,scale:.7}", "{opacity:1,scale:1,duration:.35,ease:'back.out(2)'}", t_of("excel", 1) - .1)
        a(f"{S} .chip.c2", "{opacity:0,scale:.7}", "{opacity:1,scale:1,duration:.35,ease:'back.out(2)'}", t_of("fotos") - .1)
        return (f'<div class="root panel col"><div class="k">SIN SABER DE TECNOLOGÍA</div><div class="t">Sube tus productos</div>'
                f'<div class="chips"><span class="chip c1">{icon("package", 34)} Desde Excel</span><span class="chip c2">{icon("smartphone", 34)} Fotos del celular</span></div></div>')
    if k == "cta":
        a(f"{S} .logo", "{opacity:0,scale:.6}", "{opacity:1,scale:1,duration:.5,ease:'back.out(1.6)'}", c["start"] + .1)
        a(f"{S} .t", "{opacity:0,y:24}", "{opacity:1,y:0,duration:.5,ease:'power3.out'}", c["start"] + .3)
        a(f"{S} .btn", "{opacity:0,scale:.7}", "{opacity:1,scale:1,duration:.45,ease:'back.out(1.8)'}", t_of("sin") - .1)
        a(f"{S} .url", "{opacity:0,y:12}", "{opacity:1,y:0,duration:.4,ease:'power2.out'}", t_of("encatalogo.pe") - .1)
        return ('<div class="root panel col center cta"><img class="logo" src="img/encatalogo-logo.svg" alt="">'
                '<div class="t">Pruébalo <em>7 días gratis</em></div><div class="btn">Sin tarjeta</div><div class="url">encatalogo.pe</div></div>')

CSS_CARD = """
.card-host .card .root.panel { position:absolute; inset:0; background:#FFFFFF; border:2px solid #E7DDD1; border-radius:36px;
  box-shadow:0 24px 60px rgba(15,15,16,.28); padding:34px 40px; display:flex; gap:28px; color:#0F0F10; font-family:"Inter",sans-serif; }
.card-host .card .root.row { align-items:center; }
.card-host .card .root.col { flex-direction:column; justify-content:center; }
.card-host .card .root.center { align-items:center; text-align:center; }
.card-host .card .root.dark { background:#0F0F10; border-color:#0F0F10; color:#fff; flex-direction:column; gap:18px; }
.card-host .card .grow { flex:1; min-width:0; }
.card-host .card .ic { flex:none; width:112px; height:112px; border-radius:30px; background:#F2E6CE; display:flex; align-items:center; justify-content:center; }
.card-host .card .ic.sm { width:96px; height:96px; border-radius:26px; }
.card-host .card .k { font-size:24px; font-weight:700; letter-spacing:.13em; color:#A65353; }
.card-host .card .t { font-family:"DM Serif Display",Georgia,serif; font-size:60px; line-height:1.04; margin-top:6px; }
.card-host .card .t em { color:#A65353; }
.card-host .card .s { font-size:30px; color:#57534E; margin-top:10px; line-height:1.3; }
.card-host .card .num { flex:none; width:128px; height:128px; border-radius:64px; background:#0F0F10; color:#D99873;
  font-family:"DM Serif Display",serif; font-size:92px; line-height:128px; text-align:center; }
.card-host .card .logo { height:110px; }
.card-host .card .badge-ok { display:inline-flex; align-items:center; gap:10px; margin-top:14px; padding:10px 20px; border-radius:999px; background:#E6F0E8; color:#3F7A4F; font-size:26px; font-weight:700; }
.card-host .card .stockbox { flex:none; width:230px; padding:20px; border-radius:28px; background:#FAF9F5; border:2px solid #E7DDD1; text-align:center; position:relative; }
.card-host .card .stockbox small { display:block; font-size:18px; font-weight:700; letter-spacing:.1em; color:#8A8178; }
.card-host .card .stockbox b { display:block; font-family:"DM Serif Display",serif; font-weight:400; font-size:110px; line-height:1.05; }
.card-host .card .stockbox .sale { position:absolute; top:-18px; right:-14px; padding:8px 16px; border-radius:999px; background:#A65353; color:#fff; font-size:22px; font-weight:700; }
.card-host .card .wahead { display:flex; align-items:center; gap:14px; font-size:30px; }
.card-host .card .wahead .wa { width:58px; height:58px; border-radius:29px; background:#25D366; display:flex; align-items:center; justify-content:center; }
.card-host .card .wahead i { font-style:normal; color:#D99873; font-size:26px; }
.card-host .card .wahead .moon { margin-left:auto; padding:8px 16px; border-radius:999px; background:rgba(217,152,115,.18); color:#D99873; font-size:20px; font-weight:700; }
.card-host .card .bub { max-width:78%; padding:16px 22px; border-radius:24px; font-size:30px; }
.card-host .card .bub.in { background:#2A2A2C; align-self:flex-start; border-top-left-radius:6px; }
.card-host .card .bub.out { background:#F2E6CE; color:#0F0F10; align-self:flex-end; border-top-right-radius:6px; font-weight:600; }
.card-host .card .chips { display:flex; gap:18px; margin-top:22px; }
.card-host .card .chip { display:inline-flex; align-items:center; gap:12px; padding:16px 26px; border-radius:999px; background:#F2E6CE; font-size:30px; font-weight:600; }
.card-host .card .root.cta { background:#F2EDE4; border:none; border-radius:0; box-shadow:none; gap:26px; }
.card-host .card .cta .logo { height:200px; }
.card-host .card .cta .t { font-size:104px; }
.card-host .card .cta .btn { padding:26px 60px; border-radius:999px; background:#0F0F10; color:#fff; font-size:44px; font-weight:600; }
.card-host .card .cta .url { font-size:40px; font-weight:700; color:#A65353; letter-spacing:.02em; }
"""

LT = dict(left=60, top=230, width=960, height=330)  # pared libre sobre la cabeza (cara ≈ y 650–1280)
hosts, js = [], []
for i, c in enumerate(CARDS):
    full = c["kind"] == "cta"
    bx = dict(left=0, top=0, width=WD, height=HT) if full else LT
    if c["kind"] == "wa": bx = dict(LT, top=210, height=370)
    frag = f'<div class="card" data-card-id="{c["id"]}">{body(c)}</div>'
    open(os.path.join(PUB, "cards", c["id"] + ".html"), "w").write(frag + "\n")
    s, e = round(c["start"], 3), round(c["end"], 3)
    st = ";".join(f"{k}:{v}px" for k, v in bx.items())
    hosts.append(f'<div class="card-host clip" data-card-id="{c["id"]}" data-start="{s}" data-duration="{round(e - s, 3)}" data-track-index="{2 + i % 2}" style="{st};visibility:hidden;opacity:0;">{frag}</div>')
    H = f'.card-host[data-card-id="{c["id"]}"]'
    js.append(f"tl.set('{H}', {{ visibility:'visible' }}, {s});")
    if full:
        js.append(f"tl.fromTo('{H}', {{ opacity:0 }}, {{ opacity:1, duration:.5, ease:'power2.out' }}, {s});")
    else:
        js.append(f"tl.fromTo('{H}', {{ opacity:0, y:-60, scale:.92, rotation:-1.5 }}, {{ opacity:1, y:0, scale:1, rotation:0, duration:.5, ease:'back.out(1.7)' }}, {s});")
        js.append(f"tl.to('{H}', {{ opacity:0, y:-20, duration:.25, ease:'power2.in' }}, {round(e - .25, 3)});")
        js.append(f"tl.set('{H}', {{ visibility:'hidden' }}, {e});")
# cámara: empuje lento continuo + golpes de zoom en cada tarjeta
beats = [round(c["start"], 3) for c in CARDS if c["kind"] != "cta"]
cta_t = round(CARDS[-1]["start"], 3)
z = 1.0
for i, bt in enumerate(beats):
    nxt = beats[i + 1] if i + 1 < len(beats) else cta_t
    z0 = 1.12 if i % 2 == 0 else 1.0
    js.append(f"tl.to('#video-wrap', {{ scale:{z0 + .06:.3f}, duration:.18, ease:'power3.out' }}, {bt});")
    js.append(f"tl.to('#video-wrap', {{ scale:{z0:.3f}, duration:.35, ease:'power2.inOut' }}, {bt + .18:.3f});")
    js.append(f"tl.to('#video-wrap', {{ scale:{z0 + .04:.3f}, duration:{max(.3, nxt - bt - .6):.3f}, ease:'none' }}, {bt + .55:.3f});")
brand_t = round(next(c for c in CARDS if c["kind"] == "brand")["start"], 3)
js.append(f"tl.fromTo('#flash', {{ opacity:0 }}, {{ opacity:.85, duration:.08 }}, {brand_t - .08:.3f}); tl.to('#flash', {{ opacity:0, duration:.35, ease:'power2.out' }}, {brand_t:.3f});")
SFX = [("whoosh", c["start"] - .12) for c in CARDS] + [("pop", at) for sel, frm, to, at in ANIM if "scale:.5" in frm or "scale:.7" in frm or "scale:.6" in frm]
json.dump(sorted([[k, round(t, 3)] for k, t in SFX], key=lambda e: e[1]), open(os.path.join(HERE, "sfx.json"), "w"))
for sel, frm, to, at in ANIM:
    js.append(f"tl.fromTo('{sel}', {frm}, {to}, {round(at, 3)});")
# contador del stock 24 → 23
c6 = next(c for c in CARDS if c["kind"] == "stock")
js.append(f"(() => {{ const o={{v:24}}; tl.to(o, {{ v:23, duration:.3, onUpdate:()=>{{ const el=document.getElementById('card-06-n'); if(el) el.textContent=Math.round(o.v); }} }}, {round(c6['start'] + 1.0, 3)}); }})();")

html = f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width={WD}, height={HT}">
<title>EnCatalogo — cuaderno (a cámara)</title>
<style>
@font-face {{ font-family:"DM Serif Display"; font-weight:400; src:url("fonts/dm-serif-display-latin-400-normal.woff2") format("woff2"); font-display:block; }}
@font-face {{ font-family:"DM Serif Display"; font-weight:400; font-style:italic; src:url("fonts/dm-serif-display-latin-400-italic.woff2") format("woff2"); font-display:block; }}
@font-face {{ font-family:"Inter"; font-weight:400; src:url("fonts/inter-latin-400-normal.woff2") format("woff2"); font-display:block; }}
@font-face {{ font-family:"Inter"; font-weight:500; src:url("fonts/inter-latin-500-normal.woff2") format("woff2"); font-display:block; }}
@font-face {{ font-family:"Inter"; font-weight:600; src:url("fonts/inter-latin-600-normal.woff2") format("woff2"); font-display:block; }}
@font-face {{ font-family:"Inter"; font-weight:700; src:url("fonts/inter-latin-700-normal.woff2") format("woff2"); font-display:block; }}
* {{ box-sizing:border-box; margin:0; padding:0; }}
html, body {{ width:{WD}px; height:{HT}px; overflow:hidden; background:#0F0F10; font-family:"Inter","DM Serif Display",sans-serif; }}
#stage {{ position:relative; width:{WD}px; height:{HT}px; overflow:hidden; }}
.video-wrapper {{ position:absolute; left:0; top:0; width:{WD}px; height:{HT}px; overflow:hidden; }}
.video-wrapper video {{ width:100%; height:100%; object-fit:cover; }}
.grade {{ position:absolute; inset:0; pointer-events:none; background:linear-gradient(180deg, rgba(15,15,16,.25) 0%, rgba(15,15,16,0) 30%, rgba(15,15,16,0) 52%, rgba(15,15,16,.45) 100%); }}
.brandbar {{ position:absolute; left:56px; top:110px; display:flex; align-items:center; gap:14px; padding:12px 24px 12px 14px; border-radius:999px; background:rgba(242,237,228,.94); font-size:30px; font-weight:700; color:#0F0F10; }}
.brandbar img {{ height:46px; }}
.card-host {{ position:absolute; pointer-events:none; }}
.card-host .card {{ position:relative; width:100%; height:100%; }}
.cap {{ position:absolute; left:0; width:{WD}px; top:1400px; text-align:center; visibility:hidden; opacity:0; }}
.cap span {{ display:inline-block; padding:12px 26px; border-radius:18px; background:rgba(15,15,16,.82); color:#fff; font-size:46px; font-weight:700; letter-spacing:-.01em; }}
.cap span i.w {{ font-style:normal; display:inline-block; margin:0 .06em; color:#FFFFFF; transform-origin:50% 70%; }}
.cap span i.w.hl {{ color:#D99873; }}
.flash {{ position:absolute; inset:0; background:#F2EDE4; opacity:0; pointer-events:none; }}
.video-wrapper {{ transform-origin:50% 42%; }}
{CSS_CARD}
</style></head><body>
<div id="stage" data-composition-id="talking-head-recut" data-start="0" data-duration="{DUR}" data-fps="{FPS}" data-width="{WD}" data-height="{HT}">
  <div class="video-wrapper" id="video-wrap"><video id="bg-video" src="input-video.mp4" muted playsinline data-start="0" data-duration="{DUR}" data-track-index="1"></video></div>
  <audio id="source-audio" src="input-video.mp4" data-start="0" data-duration="{DUR}" data-track-index="10" data-volume="1"></audio>
  <audio id="music-bed" src="musica.wav" data-start="0" data-duration="{DUR}" data-track-index="11" data-volume="0.18"></audio>
  <audio id="sfx" src="sfx.wav" data-start="0" data-duration="{DUR}" data-track-index="12" data-volume="0.5"></audio>
  <div class="grade"></div>
  <div class="flash" id="flash"></div>
  <div class="brandbar clip" id="brandbar" data-start="0" data-duration="{round(CARDS[-1]['start'], 3)}" data-track-index="4"><img src="img/encatalogo-logo.svg" alt="">EnCatalogo.pe</div>
  {chr(10).join("  " + h for h in hosts)}
  {chr(10).join("  " + h for h in CAP_HTML)}
  <script src="vendor/gsap.min.js"></script>
  <script>
  (function () {{
    const tl = window.gsap.timeline({{ paused: true }});
    const capShow = (sel, a, b) => {{
      tl.fromTo(sel, {{ autoAlpha:0, y:10, scale:.96 }}, {{ autoAlpha:1, y:0, scale:1, duration:.15, ease:"back.out(2)" }}, Math.max(0, a - .04));
      tl.set(sel, {{ autoAlpha:0 }}, b);
    }};
    tl.fromTo("#brandbar", {{ opacity:0, y:-20 }}, {{ opacity:1, y:0, duration:.5, ease:"power3.out" }}, 0.1);
    {chr(10).join("    " + j for j in js)}
    {chr(10).join("    " + j for j in CAP_JS)}
    window.__timelines = window.__timelines || {{}};
    window.__timelines["talking-head-recut"] = tl;
  }})();
  </script>
</div>
</body></html>
'''
open(os.path.join(PUB, "index.html"), "w").write(html)
sb = {"schemaVersion": 3, "composition": {"fps": FPS, "width": WD, "height": HT, "durationSeconds": DUR, "layout": "portrait", "themeId": "encatalogo", "seed": 1},
      "videoTrack": {"sourcePath": "input-video.mp4", "startSec": 0, "endSec": DUR, "bounds": {"x": 0, "y": 0, "width": WD, "height": HT}},
      "subtitles": {"enabled": True}, "cards": [{"id": c["id"], "intent": c["kind"], "startSec": round(c["start"], 3), "endSec": round(c["end"], 3),
      "accentIndex": 0, "zone": "fullscreen" if c["kind"] == "cta" else "lower-third", "contentHints": {k: v for k, v in c.items() if k in ("kicker", "title", "sub", "n")}} for c in CARDS]}
json.dump(sb, open(os.path.join(HERE, "storyboard.json"), "w"), ensure_ascii=False, indent=1)
print("cards", len(CARDS), "captions", len(caps), "anims", len(ANIM))
