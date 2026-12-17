"""Cloud test build, Dec 16 2026: HennaBySravs (Aldie, VA).
Facts only from the business's own listings: The Knot (about text), GigSalad (travel, pricing), Thumbtack (payments, rating).
python3 builds/hennabysravs.py <out_dir> [photo_a.jpg]  (photo used: henna-02)"""
import sys, shutil, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from sitekit import page, rv
out = sys.argv[1] if len(sys.argv) > 1 else "site-out"
photo = sys.argv[2] if len(sys.argv) > 2 else None
knot = "https://www.theknot.com/marketplace/hennabysravs-aldie-va-2074993"
gig = "https://www.gigsalad.com/hennabysravs_aldie"
P = "Aldie, VA"
pic = '<img src="img/a.jpg" alt="">' if photo else '<svg viewBox="0 0 400 400" aria-hidden="true" class="art" id="art2"></svg>'
page("hennabysravs", "HennaBySravs", "Henna by Sravs", "Henna by Sravs · Wedding and event henna in Aldie, VA",
"family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Karla:wght@400;600;700",
""":root{--f:Karla,sans-serif;--h:'Cormorant Garamond',serif;--hw:600;--ls:-.02em;--brand:italic 500 27px 'Cormorant Garamond',serif;--bg:#f6ecdf;--ink:#3b1d12;--a:#8a3b1c;--on:#fff7ee;--r:4px;--ib:#3b1d12;--ic:#e9b872}
h1 em,h2 em{font-style:italic;color:var(--a)}.hero{display:grid;grid-template-columns:1fr 1fr;gap:5vw;align-items:center;padding-top:16px}.hero h1{font-size:clamp(50px,7.4vw,118px)}
.disc{aspect-ratio:1;border-radius:50%;background:#3b1d12;display:grid;place-items:center;overflow:hidden;box-shadow:0 0 0 14px #f6ecdf,0 0 0 16px #8a3b1c}.disc svg{width:86%;height:86%}.disc img{border-radius:50%}
.art .p{fill:none;stroke:#e9b872;stroke-width:1.6;stroke-linecap:round}.art .d{fill:#e9b872}.art g{transform-origin:200px 200px;animation:spin 1.2s var(--e) both}@keyframes spin{from{transform:rotate(-40deg) scale(.6);opacity:0}}
.mk{background:#3b1d12;color:#f6ecdf}.mk h2 em{color:#e9b872}.lb{font-weight:700;margin:24px 0 10px;font-size:14px;letter-spacing:.06em;text-transform:uppercase}.op{display:flex;gap:10px;flex-wrap:wrap}
.op button{font:600 16px Karla,sans-serif;min-height:46px;padding:0 20px;border-radius:4px;border:1.5px solid #f6ecdf66;background:none;color:inherit;cursor:pointer;transition:background .3s,color .3s}.op button[aria-pressed=true]{background:#e9b872;color:#3b1d12;border-color:#e9b872}
.mk .b{background:#e9b872;border-color:#e9b872;color:#3b1d12}.mk .b.g{background:none;color:#f6ecdf;border-color:#f6ecdf}.mk .disc{box-shadow:0 0 0 14px #3b1d12,0 0 0 16px #e9b872}
.f3{display:grid;grid-template-columns:repeat(3,1fr);gap:40px;border-top:1.5px solid #3b1d12;padding-top:30px}.f3 h3{font-size:34px;margin-bottom:8px}
@media(max-width:800px){.hero{grid-template-columns:1fr}.disc{max-width:360px;margin:auto;width:100%}.f3{grid-template-columns:1fr;gap:24px}}""",
f"""<section class="hero" id="top"><div><h1 {rv()}>Henna for your <em>wedding</em> and every party after.</h1><p class="lede rv" style="--d:.1s">Wedding and event henna from Aldie, VA. All types of designs, for all kinds of parties.</p><div class="cta rv" style="--d:.2s"><a class="b" href="{knot}" target="_blank" rel="noopener">Message on The Knot</a><a class="b g" href="{gig}" target="_blank" rel="noopener">Find us on GigSalad</a></div></div><div class="disc rv">{pic}</div></section>
<section class="mk" id="design"><div class="two"><div><h2 {rv()}>Sketch a <em>design</em></h2><p>Play with a pattern to start the conversation. The real one is drawn just for you.</p>
<p class="lb">Petals</p><div class="op" id="pe">{''.join(f'<button data-v="{n}" aria-pressed="{str(n==8).lower()}">{n}</button>' for n in (6,8,12))}</div>
<p class="lb">Rings</p><div class="op" id="ri">{''.join(f'<button data-v="{n}" aria-pressed="{str(n==3).lower()}">{n}</button>' for n in (2,3,4))}</div>
<p class="lb">Style</p><div class="op" id="st">{''.join(f'<button data-v="{v}" aria-pressed="{str(v==0).lower()}">{t}</button>' for v,t in ((0,"Bridal"),(1,"Simple"),(2,"Vine")))}</div>
<div class="cta"><a class="b" href="{knot}" target="_blank" rel="noopener">Ask about a design</a></div></div><div class="disc"><svg viewBox="0 0 400 400" class="art" id="art" role="img" aria-label="Henna pattern sketch"></svg></div></div></section>
<section id="info"><div class="f3">{''.join(f'<div {rv(i)}><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate([("Weddings and events","Bridal henna and designs for every kind of party."),("We come to you","Travels up to 120 miles from Aldie."),("Ask for a quote","Pricing depends on your event. Cash and Zelle accepted.")]))}</div></section>""",
[("Sketch a design", "#design"), ("Details", "#info")], (("Message us", knot), ("GigSalad", gig)), P, intro="Henna <i>by</i> Sravs",
js="""const S={pe:8,ri:3,st:0},$=i=>document.getElementById(i);
function pat(n,r,s){let o='';for(let k=1;k<=r;k++){const R=40+k*38,m=n*(s==1?1:k),w=Math.PI*2/m;o+=`<circle class="p" cx="200" cy="200" r="${R-18}"/>`;
for(let j=0;j<m;j++){const a=j*w,x=200+Math.cos(a)*R,y=200+Math.sin(a)*R,x1=200+Math.cos(a-w/2)*(R-18),y1=200+Math.sin(a-w/2)*(R-18),x2=200+Math.cos(a+w/2)*(R-18),y2=200+Math.sin(a+w/2)*(R-18);
if(s==2)o+=`<path class="p" d="M${x1} ${y1}Q${200+Math.cos(a)*(R+14)} ${200+Math.sin(a)*(R+14)} ${x2} ${y2}"/><circle class="d" cx="${x}" cy="${y}" r="2.6"/>`;
else o+=`<path class="p" d="M${x1} ${y1}Q${x} ${y} ${x2} ${y2}"/>`+(s==0?`<circle class="d" cx="${200+Math.cos(a)*(R-6)}" cy="${200+Math.sin(a)*(R-6)}" r="3"/>`:'')}}
return `<g>${o}<circle class="d" cx="200" cy="200" r="9"/><circle class="p" cx="200" cy="200" r="22"/></g>`}
const draw=()=>{$('art').innerHTML=pat(S.pe,S.ri,S.st)};for(const g of['pe','ri','st'])$(g).onclick=e=>{const b=e.target.closest('button');if(!b)return;S[g]=+b.dataset.v;for(const x of $(g).children)x.setAttribute('aria-pressed',x===b);draw()};draw();
if($('art2'))$('art2').innerHTML=pat(12,4,0);""", out=out)
if photo:
    d = pathlib.Path(out) / "hennabysravs" / "img"; d.mkdir(parents=True, exist_ok=True); shutil.copy(photo, d / "a.jpg")
