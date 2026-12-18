"""Dec 18 2026: Bookshelf Bakery (online bakery, Woodbridge, VA). Facts only from its own The Knot listing (vendor-written text):
an up-and-coming online bakery in Woodbridge hoping to open a storefront; wedding cakes, cupcakes, cookies, bars, cannoli and pies,
plus couple-created baked goods; gluten free, dairy free, low carb/sugar and soy free available; questions by email.
No prices, hours, reviews or owner name used. Online business: town only.
Photos: bakery-08 (a), bakery-10 (b)."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from sitekit import page, rv
from _photos import args, copy
out, repo = args(); S = "bookshelf-bakery"; E = "bookshelfbakery@gmail.com"; P = "Woodbridge, VA"
BOOKS = [("Wedding cakes", "#7a2e2e", "The big day, from traditional tiers to your own idea."),
         ("Cupcakes", "#c98b3c", "A dozen or a tower of them, for any party."),
         ("Cookies", "#3f5b4a", "Trays for showers, favors and holidays."),
         ("Bars", "#5a4a7a", "Easy to share, easy to love."),
         ("Cannoli", "#b5654a", "Filled and ready for the dessert table."),
         ("Pies", "#2f4a63", "A slice of something homemade."),
         ("Your own idea", "#8a6d2f", "Have something in mind? Couple-created bakes are welcome.")]
DIET = ("Gluten free", "Dairy free", "Low carb or sugar", "Soy free")
spines = "".join(f'<button class="sp" style="--c:{c};--h:{78 + (i*7)%20}%" data-i="{i}" aria-pressed="false"><span>{t}</span></button>' for i, (t, c, _) in enumerate(BOOKS))
page(S, "Bookshelf Bakery", "Bookshelf Bakery", "Bookshelf Bakery · Bakery in Woodbridge, VA",
"family=Libre+Caslon+Display&family=Libre+Caslon+Text:ital@0;1&family=Karla:wght@400;600;700",
""":root{--f:Karla,sans-serif;--h:'Libre Caslon Display',serif;--hw:400;--ls:-.01em;--brand:400 24px 'Libre Caslon Display',serif;--bg:#f4ecdc;--ink:#26302a;--a:#26302a;--on:#f4ecdc;--r:4px;--ib:#26302a;--ic:#f4ecdc}
.demo{background:#26302a;color:#f4ecdc}h1 i,h2 i{font-family:'Libre Caslon Text',serif;color:#7a2e2e}
.hero{display:grid;grid-template-columns:1.1fr .9fr;gap:5vw;align-items:center}.cover{position:relative;aspect-ratio:3/4;border-radius:4px 14px 14px 4px;overflow:hidden;box-shadow:-10px 0 0 #7a2e2e,0 30px 60px #26302a33}
.cover:after{content:"";position:absolute;inset:0 auto 0 0;width:14px;background:linear-gradient(90deg,#0004,#0000)}.kick{font-size:13px;letter-spacing:.18em;text-transform:uppercase;font-weight:700;opacity:.7}
.shelf{background:#26302a;color:#f4ecdc}.shelf h2 i{color:#e6b866}.rack{display:flex;align-items:flex-end;gap:6px;height:320px;padding:0 10px;border-bottom:14px solid #8a6d2f;overflow-x:auto;margin-top:10px}
.sp{flex:0 0 64px;height:var(--h);background:var(--c);border:0;border-radius:3px 3px 0 0;color:#f4ecdc;cursor:pointer;position:relative;transition:transform .5s var(--e),box-shadow .5s;box-shadow:inset -6px 0 0 #0002,inset 0 10px 0 #fff1}
.sp span{writing-mode:vertical-rl;transform:rotate(180deg);font:400 19px 'Libre Caslon Display',serif;white-space:nowrap}.sp:hover{transform:translateY(-10px)}.sp[aria-pressed=true]{transform:translateY(-34px);box-shadow:inset -6px 0 0 #0002,0 0 0 3px #e6b866}
.note{min-height:56px;margin-top:22px;font:italic 20px 'Libre Caslon Text',serif;opacity:.9}.list{margin-top:8px;font-size:15px;opacity:.75}
.page{background:#fffaf0;border:1px solid #26302a22;border-radius:6px;padding:clamp(24px,4vw,48px);box-shadow:8px 8px 0 #26302a14}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 22px}.chips button{font:600 14px Karla;padding:9px 15px;border-radius:999px;border:1.5px solid #26302a;background:none;cursor:pointer}.chips button[aria-pressed=true]{background:#26302a;color:#f4ecdc}
.f{display:grid;grid-template-columns:1fr 1fr;gap:14px}.f label{font-weight:700;font-size:14px}.f input{display:block;width:100%;font:400 16px Karla;padding:12px;border-radius:4px;border:1.5px solid #26302a55;background:#fff;margin-top:6px}
.pic{aspect-ratio:4/5;border-radius:6px;overflow:hidden}
@media(max-width:800px){.hero,.f{grid-template-columns:1fr}.rack{height:260px}.sp{flex-basis:54px}}""",
f"""<section class="hero" id="top"><div><p class="kick rv">Woodbridge, VA · Online bakery</p><h1 {rv(1)}>Sweet stories, <i>baked to order.</i></h1><p class="lede rv" style="--d:.16s">Bookshelf Bakery is a small, up-and-coming bakery in Woodbridge, baking online today with a storefront on the way. Wedding cakes, cupcakes, cookies, bars, cannoli and pies.</p><div class="cta rv" style="--d:.24s"><a class="b" href="#shelf">Browse the shelf</a><a class="b g" href="mailto:{E}">Email a question</a></div></div>
<div class="cover rv" style="--d:.1s"><img src="img/a.jpg" alt="A pastel pink cake with gold leaf"></div></section>
<section class="shelf" id="shelf"><h2 {rv()}>Pull a book <i>off the shelf</i></h2><p class="rv" style="--d:.08s;opacity:.8;max-width:52ch">Tap a spine to read about it. Every book you pull out goes on your order list.</p>
<div class="rack rv" id="rack">{spines}</div><p class="note" id="note">Pick a book to begin.</p><p class="list" id="list"></p></section>
<section id="order"><div class="two"><div class="page"><h2 {rv()}>Write your <i>order</i></h2>
<p style="font-weight:700;font-size:14px">Any dietary needs</p><div class="chips" id="diet">{''.join(f'<button aria-pressed="false">{d}</button>' for d in DIET)}</div>
<div class="f"><label>Date you need it<input id="dt" type="date"></label><label>Roughly how many people<input id="pp" type="number" min="1" max="400" value="20"></label></div>
<p style="font-size:14px;opacity:.75;margin-top:16px">Gluten free, dairy free, low carb or sugar, and soy free are all available.</p>
<div class="cta"><button class="b" id="go" style="cursor:pointer">Email the order</button></div></div>
<div class="pic rv" style="--d:.1s"><img src="img/b.jpg" alt="A rustic semi-naked cake with figs"></div></div></section>""",
[("The shelf", "#shelf"), ("Order", "#order")], (("Email us", f"mailto:{E}"), ("Order", "#order")), P, intro="Bookshelf <i>Bakery</i>",
js="""const $=i=>document.getElementById(i),B=%s,pick=new Set();
document.querySelectorAll('.sp').forEach(s=>s.onclick=()=>{const i=+s.dataset.i,on=s.getAttribute('aria-pressed')!=='true';s.setAttribute('aria-pressed',on);on?pick.add(i):pick.delete(i);$('note').textContent=on?B[i][1]:'Put back. Pick another book.';$('list').textContent=pick.size?'Your order list: '+[...pick].sort((a,b)=>a-b).map(j=>B[j][0]).join(', '):''});
document.querySelectorAll('#diet button').forEach(b=>b.onclick=()=>b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')!=='true'));
$('go').onclick=()=>{const items=[...pick].sort((a,b)=>a-b).map(j=>B[j][0]),diet=[...document.querySelectorAll('#diet button[aria-pressed=true]')].map(b=>b.textContent.toLowerCase()),d=$('dt').value,n=+$('pp').value||0;
location.href='mailto:%s?subject='+encodeURIComponent('Order request'+(items.length?': '+items.join(', '):''))+'&body='+encodeURIComponent('Hi! I would like to order '+(items.length?items.join(', ').toLowerCase():'something sweet')+(d?' for '+d:'')+(n?', for about '+n+' people':'')+'.'+(diet.length?'\\nDietary needs: '+diet.join(', ')+'.':'')+'\\n\\nMy ideas so far: ')};""" % (str([[t, n] for t, _, n in BOOKS]).replace("'", '"'), E), out=out)
copy(out, repo, S, ["bakery-08", "bakery-10"])
