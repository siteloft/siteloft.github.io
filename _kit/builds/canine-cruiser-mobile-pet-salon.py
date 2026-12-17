"""Dec 17 2026: Canine Cruiser Mobile Pet Salon (Leesburg, VA). Facebook-only business: facts used are only
its name, trade (mobile dog grooming), town and public email, as on its own Facebook listing. No services, prices or reviews claimed.
Photos: pet-grooming-01 (a), pet-grooming-04 (b)."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from sitekit import page, rv
from _photos import args, copy
out, repo = args(); S = "canine-cruiser-mobile-pet-salon"; E = "caninecruisergrooming@gmail.com"; P = "Leesburg, VA"
page(S, "Canine Cruiser Mobile Pet Salon", "Canine Cruiser", "Canine Cruiser Mobile Pet Salon · Mobile dog grooming in Leesburg, VA",
"family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=DM+Sans:wght@400;500;700",
""":root{--f:'DM Sans',sans-serif;--h:'Bricolage Grotesque',sans-serif;--hw:800;--brand:800 24px 'Bricolage Grotesque',sans-serif;--bg:#f3f7f4;--ink:#0f2e2b;--a:#0f8f7e;--on:#fff;--r:999px;--ib:#0f8f7e;--ic:#f3f7f4}
.hero{display:grid;grid-template-columns:1.1fr .9fr;gap:5vw;align-items:center;padding-top:20px}.hero h1 span{color:var(--a)}
.ph{border-radius:36px;overflow:hidden;aspect-ratio:4/5;position:relative}.tag{position:absolute;left:16px;bottom:16px;background:#fff;border-radius:999px;padding:10px 16px;font-weight:700;font-size:14px}
.road{background:var(--ink);color:#f3f7f4;border-radius:40px;margin:0 var(--x)}.road h2{color:#7fe3d3}
.sz{display:flex;gap:10px;flex-wrap:wrap;margin:14px 0 24px}.sz button{font:700 15px 'DM Sans';padding:12px 20px;border-radius:999px;border:2px solid #7fe3d3;background:none;color:inherit;cursor:pointer}.sz button[aria-pressed=true]{background:#7fe3d3;color:var(--ink)}
.dog{font-size:15px;opacity:.8}.lbl{font-weight:700;font-size:13px;letter-spacing:.08em;text-transform:uppercase;margin-top:10px}
input,textarea{width:100%;font:500 16px 'DM Sans';padding:14px 16px;border-radius:16px;border:2px solid #ffffff33;background:#ffffff10;color:inherit;margin-top:8px}
.van{height:56px;position:relative;margin-top:28px;border-top:2px dashed #ffffff40}.van b{position:absolute;top:-30px;font-size:34px;transition:left 1s var(--e)}
.ph2{border-radius:30px;overflow:hidden;aspect-ratio:3/2}
@media(max-width:800px){.hero{grid-template-columns:1fr}.road{margin:0 12px;border-radius:28px}}""",
f"""<section class="hero" id="top"><div><h1 {rv()}>The grooming salon that <span>drives to you.</span></h1><p class="lede rv" style="--d:.1s">Canine Cruiser is a mobile pet salon in Leesburg, VA. Your dog gets pampered without the car ride.</p><div class="cta rv" style="--d:.2s"><a class="b" href="#ask">Ask for a visit</a><a class="b g" href="mailto:{E}">Email us</a></div></div><div class="ph rv"><img src="img/a.jpg" alt="A freshly groomed dog"><span class="tag">Mobile pet salon</span></div></section>
<section class="road" id="ask"><div class="two"><div><h2 {rv()}>Tell us about your dog</h2><p>Pick a size and add a few words. We'll open an email for you to send.</p>
<p class="lbl">Size</p><div class="sz" id="sz">{''.join(f'<button data-v="{v}" aria-pressed="{str(v=="Medium").lower()}">{v}</button>' for v in ("Small","Medium","Large","Extra large"))}</div>
<p class="lbl">Name and breed</p><input id="nm" placeholder="Biscuit, a goldendoodle" maxlength="80">
<p class="lbl">Anything we should know</p><textarea id="nt" rows="3" placeholder="Best days, coat, nerves, anything" maxlength="400"></textarea>
<div class="van" aria-hidden="true"><b id="vn" style="left:30%">🚐</b></div>
<div class="cta"><button class="b" id="go" style="cursor:pointer;background:#7fe3d3;border-color:#7fe3d3;color:#0f2e2b">Write the email</button></div></div>
<div class="ph2 rv"><img src="img/b.jpg" alt="Inside a grooming van"></div></div></section>
<section id="about"><div class="two"><h2 {rv()}>A salon on wheels for Leesburg dogs.</h2><p class="rv" style="--d:.1s">We bring the grooming to your driveway, so your dog stays close to home and you skip the drop-off. Send us a note and we'll set up a time.</p></div></section>""",
[("Ask for a visit", "#ask"), ("About", "#about")], (("Email us", f"mailto:{E}"), ("Ask", "#ask")), P, intro="Canine Cruiser 🚐",
js=f"""const $=i=>document.getElementById(i);let sz='Medium';const pos={{'Small':'10%','Medium':'30%','Large':'55%','Extra large':'80%'}};
$('sz').onclick=e=>{{const b=e.target.closest('button');if(!b)return;sz=b.dataset.v;for(const x of $('sz').children)x.setAttribute('aria-pressed',x===b);$('vn').style.left=pos[sz]}};
$('go').onclick=()=>{{const n=$('nm').value.trim()||'my dog',t=$('nt').value.trim();location.href='mailto:{E}?subject='+encodeURIComponent('Grooming visit for '+n)+'&body='+encodeURIComponent('Hi! I would like a grooming visit for '+n+' ('+sz.toLowerCase()+' dog).'+(t?'\\n\\n'+t:'')+'\\n\\nMy town: ')}};""", out=out)
copy(out, repo, S, ["pet-grooming-01", "pet-grooming-04"])
