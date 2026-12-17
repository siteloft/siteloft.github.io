"""Siteloft site kit: the page() template every preview uses. Build a preview with:
    page(slug, name, brand, title, fonts, css, body, links, cta, place, intro=None, js="", out=OUT_DIR)
"""
import pathlib
from urllib.parse import quote
OUT = pathlib.Path("site-out")

BASE = """*{box-sizing:border-box;margin:0;padding:0}html{scroll-padding-top:90px}body{font-family:var(--f);background:var(--bg);color:var(--ink);line-height:1.6;overflow-x:hidden;-webkit-font-smoothing:antialiased}
img{display:block;width:100%;height:100%;object-fit:cover}a{color:inherit;text-decoration:none}html.lenis,html.lenis body{height:auto}
.demo{background:var(--ink);color:var(--bg);text-align:center;font-size:12px;padding:8px 14px}
nav{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:20px var(--x)}nav .l{font:var(--brand);letter-spacing:-.02em}nav div{display:flex;gap:26px;align-items:center;font-size:14px;font-weight:600}
:root{--x:clamp(20px,5vw,72px);--e:cubic-bezier(.16,1,.3,1)}section{padding:clamp(64px,9vw,120px) var(--x)}h1,h2,h3{font-family:var(--h);font-weight:var(--hw);line-height:1.02;letter-spacing:var(--ls,-.03em)}h1{font-size:clamp(44px,7vw,104px)}h2{font-size:clamp(34px,4.6vw,64px);margin-bottom:28px}
.b{display:inline-block;padding:15px 26px;border-radius:var(--r);font-weight:700;font-size:15px;background:var(--a);color:var(--on);border:1.5px solid var(--a);transition:transform .3s var(--e),opacity .3s}.b:hover{transform:translateY(-3px)}.b.g{background:none;color:inherit;border-color:currentColor}.cta{display:flex;gap:12px;flex-wrap:wrap;margin-top:30px}.lede{font-size:clamp(16px,1.4vw,19px);max-width:46ch;margin-top:22px;opacity:.85}
.js .rv{opacity:0;transform:translateY(30px);transition:opacity 1s var(--e) var(--d,0s),transform 1s var(--e) var(--d,0s)}.js .rv.in{opacity:1;transform:none}
#intro{position:fixed;inset:0;z-index:99;background:var(--ib);color:var(--ic);display:grid;place-items:center;font:var(--brand);font-size:clamp(28px,5vw,60px);text-align:center;padding:20px;transition:transform .8s var(--e);cursor:pointer}#intro.off{transform:translateY(-101%)}#intro span{animation:in .8s var(--e) both}@keyframes in{from{opacity:0;transform:translateY(24px)}}
footer{padding:34px var(--x) 34px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:10px;font-size:13px;opacity:.75}.map{border:0;width:100%;height:380px;display:block}.mob{display:none}.two{display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,5vw,80px);align-items:center}
@media(max-width:800px){nav div a:not(.b){display:none}.two{grid-template-columns:1fr}.mob{display:flex;position:fixed;left:12px;right:12px;bottom:12px;gap:8px;z-index:20}.mob .b{flex:1;text-align:center;padding:14px 8px}.mob .b.g{background:var(--bg);color:var(--ink)}footer{padding-bottom:92px}}
@media(prefers-reduced-motion:reduce){#intro{display:none}.js .rv{opacity:1;transform:none;transition:none}*{animation:none!important}}"""

JS = """document.documentElement.classList.add('js');const I=document.getElementById('intro'),off=()=>{I.classList.add('off');setTimeout(()=>I.remove(),900)};I.onclick=off;setTimeout(off,1100);
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});document.querySelectorAll('.rv').forEach(e=>io.observe(e));
if(window.Lenis&&!matchMedia('(prefers-reduced-motion: reduce)').matches){const l=new Lenis({lerp:.075,wheelMultiplier:.9,smoothWheel:true,anchors:true});(function r(t){l.raf(t);requestAnimationFrame(r)})(0)}"""

def page(slug, name, brand, title, fonts, css, body, links, cta, place, intro=None, js="", out=None, map_q=None):
    """links: [(text, href)] nav; cta: ((text, href), (text, href)) for nav and the phone bar"""
    (c1, h1), (c2, h2) = cta
    ext = lambda h: ' target="_blank" rel="noopener"' if h.startswith("http") else ""
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="robots" content="noindex">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fonts}&display=swap"><style>{BASE}
{css}</style></head><body>
<div id="intro"><span>{intro or brand}</span></div>
<div class="demo">Demo website · a preview made for <b>{name}</b> by Siteloft · photos are placeholders · Like it? Email <a href="mailto:siteloft.web@gmail.com" style="color:inherit;text-decoration:underline">siteloft.web@gmail.com</a></div>
<nav><a class="l" href="#top">{brand}</a><div>{''.join(f'<a href="{h}">{t}</a>' for t, h in links)}<a class="b" style="padding:11px 20px" href="{h1}"{ext(h1)}>{c1}</a></div></nav>
{body}
<iframe class="map" id="map" loading="lazy" title="Map" src="https://www.google.com/maps?q={quote(map_q or place)}&output=embed"></iframe>
<footer><span>{name} · {place}</span><span>Site by <b>Siteloft</b></span></footer>
<div class="mob"><a class="b" href="{h1}"{ext(h1)}>{c1}</a><a class="b g" href="{h2}"{ext(h2)}>{c2}</a></div>
<script src="https://unpkg.com/lenis@1.3.4/dist/lenis.min.js"></script><script>{JS}
{js}</script></body></html>"""
    d = pathlib.Path(out or OUT) / slug; d.mkdir(parents=True, exist_ok=True); (d / "index.html").write_text(html, encoding="utf-8"); print("ok", slug)

rv = lambda i=0: f'class="rv" style="--d:{i*.08:.2f}s"'
dirs = lambda p: "https://maps.google.com/?q=" + quote(p)

