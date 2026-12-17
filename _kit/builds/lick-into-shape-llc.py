"""Dec 17 2026: Lick Into Shape LLC (pet groomer, Ashburn / Leesburg, VA). Facebook-only business: facts used are only
its name, trade, towns and public email, as on its own Facebook listing. No services, prices or reviews claimed.
Photos: pet-grooming-03 (a), pet-grooming-05 (b)."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from sitekit import page, rv
from _photos import args, copy
out, repo = args(); S = "lick-into-shape-llc"; E = "lickintoshapellc@gmail.com"; P = "Ashburn and Leesburg, VA"
page(S, "Lick Into Shape LLC", "Lick Into Shape", "Lick Into Shape · Pet grooming in Ashburn and Leesburg, VA",
"family=Archivo+Black&family=Manrope:wght@400;600;800",
""":root{--f:Manrope,sans-serif;--h:'Archivo Black',sans-serif;--hw:400;--ls:-.02em;--brand:400 22px 'Archivo Black',sans-serif;--bg:#fff8ef;--ink:#1c1410;--a:#ff6a2b;--on:#fff;--r:12px;--ib:#ff6a2b;--ic:#1c1410}
.hero{padding-top:10px}.hero h1{font-size:clamp(52px,9vw,140px);text-transform:uppercase;line-height:.92}.hero h1 i{font-style:normal;color:var(--a)}
.strip{display:grid;grid-template-columns:2fr 1fr;gap:16px;margin-top:40px}.strip div{border-radius:20px;overflow:hidden;aspect-ratio:16/10}.strip div+div{aspect-ratio:auto}
.card{background:var(--a);color:#1c1410}.card h2{color:#fff}.pk{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:18px 0}
.pk button{font:800 15px Manrope;padding:18px 10px;border-radius:14px;border:2px solid #1c1410;background:#fff8ef;cursor:pointer;transition:transform .2s}.pk button[aria-pressed=true]{background:#1c1410;color:#fff8ef;transform:rotate(-2deg)}
.ticket{background:#fff8ef;border-radius:20px;padding:26px;font-size:17px;box-shadow:8px 8px 0 #1c1410}.ticket b{font-family:'Archivo Black';font-size:26px;display:block;margin-bottom:8px}
input{width:100%;font:600 16px Manrope;padding:14px;border-radius:12px;border:2px solid #1c1410;background:#fff8ef;margin-top:6px}
@media(max-width:800px){.strip{grid-template-columns:1fr}.pk{grid-template-columns:1fr 1fr}}""",
f"""<section class="hero" id="top"><h1 {rv()}>Get your dog <i>in shape.</i></h1><p class="lede rv" style="--d:.1s">Lick Into Shape is a pet groomer serving Ashburn and Leesburg, VA. Clean, fluffy and ready for belly rubs.</p><div class="cta rv" style="--d:.2s"><a class="b" href="#plan">Plan a groom</a><a class="b g" href="mailto:{E}">Email us</a></div>
<div class="strip"><div class="rv"><img src="img/a.jpg" alt="A happy dog after a bath"></div><div class="rv" style="--d:.1s"><img src="img/b.jpg" alt="A small groomed dog"></div></div></section>
<section class="card" id="plan"><div class="two"><div><h2 {rv()}>Plan a groom in 20 seconds</h2><p>What's the mood today? Pick one, add your dog's name, and send us the ticket.</p>
<div class="pk" id="pk">{''.join(f'<button data-v="{i}" aria-pressed="{str(i==0).lower()}">{t}</button>' for i,t in enumerate(("Fresh and clean","Tidy trim","Full makeover")))}</div>
<input id="nm" placeholder="Your dog's name" maxlength="40"></div>
<div class="ticket" aria-live="polite"><b id="tt">Your dog</b><span id="tx"></span><div class="cta"><button class="b" id="go" style="cursor:pointer;background:#1c1410;border-color:#1c1410">Send this ticket</button></div></div></div></section>
<section id="about"><div class="two"><h2 {rv()}>Ashburn and Leesburg pups, looking sharp.</h2><p class="rv" style="--d:.1s">Tell us about your dog and what you'd like, and we'll get back to you with a time. Questions are welcome too.</p></div></section>""",
[("Plan a groom", "#plan"), ("About", "#about")], (("Email us", f"mailto:{E}"), ("Plan", "#plan")), P, map_q="Ashburn, VA", intro="Lick Into Shape",
js=f"""const $=i=>document.getElementById(i);const M=["Fresh and clean","Tidy trim","Full makeover"],D=["A bath and a brush-out, back to soft and shiny.","A neat little trim so they look their best.","The works, from nose to tail."];let k=0;
const draw=()=>{{const n=$('nm').value.trim()||'Your dog';$('tt').textContent=n+': '+M[k];$('tx').textContent=D[k]}};
$('pk').onclick=e=>{{const b=e.target.closest('button');if(!b)return;k=+b.dataset.v;for(const x of $('pk').children)x.setAttribute('aria-pressed',x===b);draw()}};$('nm').oninput=draw;draw();
$('go').onclick=()=>{{const n=$('nm').value.trim()||'my dog';location.href='mailto:{E}?subject='+encodeURIComponent('Grooming for '+n)+'&body='+encodeURIComponent('Hi! I would like to book grooming for '+n+'. What I have in mind: '+M[k].toLowerCase()+'.\\n\\nBreed and size: \\nBest days: ')}};""", out=out)
copy(out, repo, S, ["pet-grooming-03", "pet-grooming-05"])
