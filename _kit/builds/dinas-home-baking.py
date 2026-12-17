"""Dec 17 2026: Dina's Home Baking (home bakery, Ashburn, VA). Its own site dinashomebaking.com doesn't load and its Facebook
can't be read from the cloud: facts used are only its name, trade, town and public email. No menu, prices or reviews claimed.
Photos: bakery-01 (a), bakery-03 (b), bakery-04 (c)."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from sitekit import page, rv
from _photos import args, copy
out, repo = args(); S = "dinas-home-baking"; E = "dinasbaking@gmail.com"; P = "Ashburn, VA"
page(S, "Dina's Home Baking", "Dina's", "Dina's Home Baking · Home bakery in Ashburn, VA",
"family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;1,9..144,400&family=Outfit:wght@400;500;600",
""":root{--f:Outfit,sans-serif;--h:Fraunces,serif;--hw:400;--ls:-.035em;--brand:italic 400 28px Fraunces,serif;--bg:#f7f1ea;--ink:#2d2a26;--a:#7c8f6a;--on:#fff;--r:14px;--ib:#e9c9c0;--ic:#2d2a26}
.hero{text-align:center;padding-top:30px}.hero h1 em{font-style:italic;color:var(--a)}.hero .lede{margin:22px auto 0}.hero .cta{justify-content:center}
.trio{display:grid;grid-template-columns:1fr 1.4fr 1fr;gap:18px;margin-top:56px;align-items:end}.trio div{border-radius:200px 200px 18px 18px;overflow:hidden;aspect-ratio:3/4}.trio div:nth-child(2){aspect-ratio:4/5}
.plan{background:#e9c9c0;border-radius:32px;margin:0 var(--x)}.row{display:flex;gap:10px;flex-wrap:wrap;margin:10px 0 22px}.row button{font:500 15px Outfit;padding:11px 18px;border-radius:999px;border:1.5px solid var(--ink);background:none;cursor:pointer}.row button[aria-pressed=true]{background:var(--ink);color:#f7f1ea}
.lb{font-weight:600;font-size:13px;letter-spacing:.08em;text-transform:uppercase}input[type=range]{width:100%;accent-color:#2d2a26;margin:12px 0}input[type=date]{font:500 16px Outfit;padding:12px;border-radius:12px;border:1.5px solid var(--ink);background:#f7f1ea;margin:8px 0 20px}
.big{font-family:Fraunces;font-size:clamp(60px,8vw,110px);line-height:1}.big small{font-size:20px;font-family:Outfit}
@media(max-width:800px){.trio{grid-template-columns:1fr 1fr}.trio div:first-child{display:none}.plan{margin:0 12px}}""",
f"""<section class="hero" id="top"><h1 {rv()}>Baked at home,<br>made for <em>your day.</em></h1><p class="lede rv" style="--d:.1s">Dina's Home Baking is a home bakery in Ashburn, VA. Tell us what you're celebrating and we'll talk it through.</p><div class="cta rv" style="--d:.2s"><a class="b" href="#plan">Plan an order</a><a class="b g" href="mailto:{E}">Email Dina</a></div>
<div class="trio"><div class="rv"><img src="img/b.jpg" alt="Frosted cupcakes"></div><div class="rv" style="--d:.1s"><img src="img/a.jpg" alt="Cakes with fresh flowers"></div><div class="rv" style="--d:.2s"><img src="img/c.jpg" alt="Decorated cookies"></div></div></section>
<section class="plan" id="plan"><div class="two"><div><h2 {rv()}>Plan your order</h2>
<p class="lb">What's the occasion</p><div class="row" id="oc">{''.join(f'<button aria-pressed="{str(i==0).lower()}">{t}</button>' for i,t in enumerate(("Birthday","Wedding or shower","Holiday","Just because")))}</div>
<p class="lb">How many people</p><input type="range" id="pp" min="4" max="80" step="2" value="20" aria-label="Number of people">
<p class="lb">When do you need it</p><input type="date" id="dt" aria-label="Date"><div class="cta" style="margin-top:0"><button class="b" id="go" style="cursor:pointer;background:#2d2a26;border-color:#2d2a26">Email my idea to Dina</button></div></div>
<div><div class="big" aria-live="polite"><span id="n">20</span> <small>people</small></div><p id="hint" style="margin-top:12px;font-size:18px"></p></div></div></section>""",
[("Plan an order", "#plan")], (("Email Dina", f"mailto:{E}"), ("Plan", "#plan")), P, intro="Dina's <i>Home Baking</i>",
js=f"""const $=i=>document.getElementById(i);let oc='Birthday';
const draw=()=>{{const n=+$('pp').value;$('n').textContent=n;$('hint').textContent=n<=12?'A cozy get-together. Great for a single cake.':n<=40?'A proper party. Ask about a bigger cake or a mix of treats.':'A big crowd! Write early so there is time to plan.'}};
$('pp').oninput=draw;draw();
$('oc').onclick=e=>{{const b=e.target.closest('button');if(!b)return;oc=b.textContent;for(const x of $('oc').children)x.setAttribute('aria-pressed',x===b)}};
$('go').onclick=()=>{{const d=$('dt').value;location.href='mailto:{E}?subject='+encodeURIComponent(oc+' order idea')+'&body='+encodeURIComponent('Hi Dina! I am planning a '+oc.toLowerCase()+' for about '+$('pp').value+' people'+(d?' on '+d:'')+'.\\n\\nWhat I have in mind: ')}};""", out=out)
copy(out, repo, S, ["bakery-01", "bakery-03", "bakery-04"])
