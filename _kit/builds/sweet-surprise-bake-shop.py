"""Dec 17 2026: Sweet Surprise Bake Shop (home bakery, Aldie, VA). Facebook-only business: facts used are only
its name, trade, town and public email, as on its own Facebook listing. No menu, prices or reviews claimed.
Photos: bakery-02 (a), bakery-09 (b), bakery-06 (c)."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from sitekit import page, rv
from _photos import args, copy
out, repo = args(); S = "sweet-surprise-bake-shop"; E = "sweetsurprisebakeshop@gmail.com"; P = "Aldie, VA"
page(S, "Sweet Surprise Bake Shop", "Sweet Surprise", "Sweet Surprise Bake Shop · Home bakery in Aldie, VA",
"family=DM+Serif+Display:ital@0;1&family=Figtree:wght@400;600;800",
""":root{--f:Figtree,sans-serif;--h:'DM Serif Display',serif;--hw:400;--ls:-.01em;--brand:italic 400 26px 'DM Serif Display',serif;--bg:#2a1630;--ink:#fbeedd;--a:#f2b84b;--on:#2a1630;--r:8px;--ib:#f2b84b;--ic:#2a1630}
.demo{background:#f2b84b;color:#2a1630}h1 em,h2 em{color:var(--a)}
.hero{display:grid;grid-template-columns:1fr 1fr;gap:5vw;align-items:center}.frame{border-radius:20px;overflow:hidden;aspect-ratio:4/5;border:1px solid #f2b84b55}
.box{position:relative;aspect-ratio:1;max-width:420px;margin:auto;cursor:pointer;border:0;background:none;width:100%;color:inherit}.box .lid,.box .base{position:absolute;left:8%;right:8%;background:#f2b84b;border-radius:10px;transition:transform .9s var(--e),opacity .9s}
.box .base{top:38%;bottom:0;overflow:hidden}.box .lid{top:22%;height:18%;z-index:2;background:#e6a42e}.box .rib{position:absolute;left:46%;width:8%;top:22%;bottom:0;background:#b4304f;z-index:3;transition:opacity .5s}
.box.open .lid{transform:translateY(-70%) rotate(-14deg)}.box.open .rib{opacity:0}.box .pic{position:absolute;inset:0;opacity:0;transition:opacity .8s .3s}.box.open .pic{opacity:1}.box .pic img{border-radius:10px}
.say{text-align:center;margin-top:16px;font-size:15px;opacity:.8}
.form{background:#fbeedd;color:#2a1630}.form h2 em{color:#b4304f}.form .b{background:#2a1630;border-color:#2a1630;color:#fbeedd}
.f{display:grid;grid-template-columns:1fr 1fr;gap:14px}.f label{font-weight:600;font-size:14px}.f input,.f select{display:block;width:100%;font:400 16px Figtree;padding:13px;border-radius:8px;border:1.5px solid #2a163055;background:#fff;margin-top:6px}
@media(max-width:800px){.hero,.f{grid-template-columns:1fr}}""",
f"""<section class="hero" id="top"><div><h1 {rv()}>Every box holds a <em>sweet surprise.</em></h1><p class="lede rv" style="--d:.1s">Sweet Surprise Bake Shop is a home bakery in Aldie, VA, making treats for the people you love.</p><div class="cta rv" style="--d:.2s"><a class="b" href="#order">Plan a surprise</a><a class="b g" href="mailto:{E}">Email us</a></div></div>
<div><button class="box" id="bx" aria-label="Open the gift box"><span class="base"><span class="pic"><img src="img/a.jpg" alt="A chocolate drip cake with berries"></span></span><span class="lid"></span><span class="rib"></span></button><p class="say" id="say">Tap the box</p></div></section>
<section id="treats"><div class="two"><div class="frame rv"><img src="img/b.jpg" alt="Pastel macarons"></div><div><h2 {rv()}>Made at home in <em>Aldie.</em></h2><p class="rv" style="--d:.1s">Birthdays, thank-yous, or a Tuesday that needs cheering up. Tell us who it's for and we'll help you make it special.</p><div class="frame rv" style="--d:.15s;aspect-ratio:16/10;margin-top:28px"><img src="img/c.jpg" alt="A slice of layered cake"></div></div></div></section>
<section class="form" id="order"><h2 {rv()}>Plan a <em>surprise</em></h2><div class="f">
<label>Who is it for<input id="who" placeholder="My sister" maxlength="60"></label><label>What's the occasion<select id="oc"><option>Birthday</option><option>Thank you</option><option>Holiday</option><option>Wedding or shower</option><option>Just because</option></select></label>
<label>When<input id="dt" type="date"></label><label>Roughly how many people<input id="pp" type="number" min="1" max="200" value="10"></label></div>
<div class="cta"><button class="b" id="go" style="cursor:pointer">Email the plan</button></div></section>""",
[("Plan a surprise", "#order"), ("About", "#treats")], (("Email us", f"mailto:{E}"), ("Plan", "#order")), P, intro="Sweet <i>Surprise</i>",
js=f"""const $=i=>document.getElementById(i);$('bx').onclick=()=>{{const o=$('bx').classList.toggle('open');$('say').textContent=o?'Surprise! Tap to close':'Tap the box'}};setTimeout(()=>{{if(!$('bx').classList.contains('open'))$('bx').click()}},1900);
$('go').onclick=()=>{{const w=$('who').value.trim()||'someone special',d=$('dt').value,n=+$('pp').value||0;location.href='mailto:{E}?subject='+encodeURIComponent($('oc').value+' surprise')+'&body='+encodeURIComponent('Hi! I would like to plan a '+$('oc').value.toLowerCase()+' surprise for '+w+(d?' on '+d:'')+(n?', for about '+n+' people':'')+'.\\n\\nIdeas so far: ')}};""", out=out)
copy(out, repo, S, ["bakery-02", "bakery-09", "bakery-06"])
