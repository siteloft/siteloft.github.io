"""Dec 17 2026: Yanes Landscaping LLC (Manassas, VA; its Facebook says it serves Centreville and nearby towns).
Facebook-only business: facts used are only its name, trade, area and public email. No services list, prices or reviews claimed.
Photos: landscaping-01 (a), landscaping-03 (b), landscaping-07 (c)."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from sitekit import page, rv
from _photos import args, copy
out, repo = args(); S = "yanes-landscaping-llc"; E = "yaneslandscapingllc@yahoo.com"; P = "Manassas, VA"
page(S, "Yanes Landscaping LLC", "YANES", "Yanes Landscaping · Landscaping in Manassas, Centreville and nearby",
"family=Big+Shoulders+Display:wght@700;900&family=Public+Sans:wght@400;600;700",
""":root{--f:'Public Sans',sans-serif;--h:'Big Shoulders Display',sans-serif;--hw:900;--ls:0;--brand:900 30px 'Big Shoulders Display',sans-serif;--bg:#f4f6ee;--ink:#14301f;--a:#c6e04a;--on:#14301f;--r:6px;--ib:#14301f;--ic:#c6e04a}
.hero{position:relative;min-height:78vh;display:flex;align-items:flex-end;color:#fff;padding-top:0}.hero .bg{position:absolute;inset:0}.hero .bg:after{content:"";position:absolute;inset:0;background:linear-gradient(transparent 20%,#14301fe0)}
.hero>div:last-child{position:relative;max-width:900px}.hero h1{text-transform:uppercase;font-size:clamp(56px,9vw,150px);line-height:.88}.hero h1 span{color:var(--a)}.hero .b.g{color:#fff}
.yard{background:var(--ink);color:#f4f6ee}.yard h2{color:var(--a);text-transform:uppercase}
.ch{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:16px 0}.ch label{display:flex;gap:10px;align-items:center;padding:14px;border:1.5px solid #f4f6ee40;border-radius:6px;cursor:pointer;font-weight:600}.ch input{width:20px;height:20px;accent-color:#c6e04a}
.grass{height:120px;display:flex;align-items:flex-end;gap:3px;margin-top:20px}.grass i{flex:1;background:#c6e04a;border-radius:3px 3px 0 0;transition:height .6s var(--e)}
.sq{display:grid;grid-template-columns:1fr 1fr;gap:16px}.sq div{aspect-ratio:1;border-radius:6px;overflow:hidden}
select{font:600 16px 'Public Sans';padding:13px;border-radius:6px;background:#f4f6ee;margin-top:6px;width:100%}
@media(max-width:800px){.ch{grid-template-columns:1fr}}""",
f"""<section class="hero" id="top"><div class="bg"><img src="img/a.jpg" alt="A freshly mowed lawn"></div><div><h1 {rv()}>Yards done <span>right.</span></h1><p class="lede rv" style="--d:.1s">Yanes Landscaping LLC works in Manassas, Centreville and the towns nearby. Tell us what your yard needs.</p><div class="cta rv" style="--d:.2s"><a class="b" href="#yard">Get a quote</a><a class="b g" href="mailto:{E}">Email us</a></div></div></section>
<section class="yard" id="yard"><div class="two"><div><h2 {rv()}>What's on your list?</h2><p>Tick what you'd like help with and we'll open an email with your list.</p>
<div class="ch" id="ch">{''.join(f'<label><input type="checkbox" value="{t}">{t}</label>' for t in ("Lawn care","Garden beds","Mulch","Cleanup","Planting","Something else"))}</div>
<label style="font-weight:600">Your town<select id="tw"><option>Manassas</option><option>Centreville</option><option>Another nearby town</option></select></label>
<div class="cta"><button class="b" id="go" style="cursor:pointer">Email my list</button></div></div>
<div><div class="grass" id="gr" aria-hidden="true"></div><p id="ct" style="margin-top:14px;font-weight:600" aria-live="polite">Nothing picked yet</p></div></div></section>
<section id="work"><div class="two"><div><h2 {rv()}>Local crew, <span style="color:#5c7d1f">your yard.</span></h2><p class="rv" style="--d:.1s">From the first cut of spring to fall cleanup, send us a note about your yard and we'll set up a time to take a look.</p></div><div class="sq"><div class="rv"><img src="img/b.jpg" alt="A mulched garden bed"></div><div class="rv" style="--d:.1s"><img src="img/c.jpg" alt="An edged lawn by a walkway"></div></div></div></section>""",
[("Get a quote", "#yard"), ("Our work", "#work")], (("Email us", f"mailto:{E}"), ("Quote", "#yard")), P, intro="YANES <span style='color:#f4f6ee'>LANDSCAPING</span>",
js=f"""const $=i=>document.getElementById(i);const G=$('gr');for(let i=0;i<40;i++){{const b=document.createElement('i');b.style.height='6px';G.appendChild(b)}}
const pick=()=>[...$('ch').querySelectorAll('input:checked')].map(x=>x.value);
const draw=()=>{{const n=pick().length;[...G.children].forEach((b,i)=>b.style.height=(n?20+n*14+((i*37)%23):6)+'px');$('ct').textContent=n?n+' thing'+(n>1?'s':'')+' on your list':'Nothing picked yet'}};
$('ch').onchange=draw;draw();
$('go').onclick=()=>{{const p=pick();location.href='mailto:{E}?subject='+encodeURIComponent('Quote request from '+$('tw').value)+'&body='+encodeURIComponent('Hi! I would like a quote for my yard in '+$('tw').value+'.'+(p.length?'\\n\\nWhat I need: '+p.join(', ').toLowerCase():'')+'\\n\\nMy address or street: ')}};""", out=out)
copy(out, repo, S, ["landscaping-01", "landscaping-03", "landscaping-07"])
