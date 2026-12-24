"""SKELETON, NOT REGISTERED (24 Dec 2026, Task C step 6): TNPSC Group 4 (CCSE-IV, Notification 11/2026, exam 10 Jan 2027) marks checker
across answer keys. Copied from tools/tspc_checker26.py (TS Police Constable, 20 Dec 2026) and changed for TNPSC's OMR rules.

Nothing imports this module: build.py has no NOTIFS page for it, and it must not get one (or a tile) before a key exists.
Page when wired: /tnpsc-group-4-key-2027-marks-checker.html.
- Keys: the Learn with Anil key (src/tnpsc-group-4/key-2027-booklet-a.json, empty until exam day) + other institutes' keys
  (src/tnpsc-group-4/keys-2027.json, empty: add a key only after the institute has published it, copied exactly, with a source link).
  Keys hold letters A-D ("AC" when two are accepted); they are turned into 1-4 here so the page script can compare them.
  TNPSC numbers the questions the same in every booklet as far as the 2022-2025 papers show, so "booklets" stays {} unless that changes.
- Students: one-time registration (the same localStorage record "lwa-appsc-g2-student-v1" and Google Form as the app), then they mark
  the 200 answers they shaded: A, B, C, D, E (Answer not known) or "No bubble". The score under every key is 1.5 a right answer, no
  negative mark; Parts B and C count only if Part A (Q1-100) is at least 60 of 150; 2 marks come off the total if even one question was
  left with no bubble (Notification 1/2024 para 5.2.3; VERIFY in 11/2026 before wiring); minimum qualifying 90 / 300 for all communities.
- Each "Show my marks" sends one row to the student-records sheet: test "Key checker · TNPSC G4 2027 · booklet X".
"""
import html
import json
import os

import telegram_channels

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OURS = os.path.join(ROOT, 'src', 'tnpsc-group-4', 'key-2027-booklet-a.json')
KEYS = os.path.join(ROOT, 'src', 'tnpsc-group-4', 'keys-2027.json')
PAGE = 'tnpsc-group-4-key-2027-marks-checker.html'
NQ, MARK, PART_A_END, PART_A_MIN, TOTAL_MIN, UNSHADED_DEDUCT = 200, 1.5, 100, 60, 90, 2
L2D = {'A': '1', 'B': '2', 'C': '3', 'D': '4'}


def digits(a):
    """'A'..'D' (or 'AC') -> '1'..'4' (or '13'); '' stays ''."""
    a = str(a).upper()
    assert set(a) <= set('ABCD'), f'answer {a!r}: use A-D'
    return ''.join(L2D[c] for c in a)
FORM = {'url': 'https://docs.google.com/forms/d/e/1FAIpQLSfccfNp38-7VL9FHI5RYpRteSEBR3RgAjEYNG9LikjZ1IyIuQ/formResponse',
        'f': {'name': 'entry.43561638', 'phone': 'entry.2098019624', 'email': 'entry.2119736878', 'district': 'entry.1148431591',
              'help': 'entry.1999912595', 'test': 'entry.1498681403', 'score': 'entry.1095919350', 'acc': 'entry.859095496', 'time': 'entry.231757640'}}


def esc(s):
    return html.escape(str(s), quote=True)


def data(extra_keys=None):
    """Everything the page script needs, in booklet-A order. extra_keys: keys added for a preview only (never published)."""
    ours = json.load(open(OURS, encoding='utf-8'))
    kj = json.load(open(KEYS, encoding='utf-8'))
    books = {b: m for b, m in kj.get('booklets', {}).items() if b != 'A'}
    for b, m in books.items():
        assert sorted(m) == list(range(1, NQ + 1)), f'booklet {b}: order must use every booklet-A number once'
    mine = {x['q']: digits(x['a']) for x in ours['key']}
    keys = [{'id': 'lwa', 'name': 'Learn with Anil', 'booklet': 'A', 'when': ours['meta']['prepared'], 'src': '/tnpsc-group-4-answer-key-2027.html',
             'ours': 1, 'ans': [mine.get(q, '') for q in range(1, NQ + 1)]}]   # empty until exam day: every entry ''
    skipped = []
    for k in kj.get('keys', []) + (extra_keys or []):
        a = [digits(x) for x in k['ans']]
        assert len(a) == NQ, f'key {k["id"]}: need {NQ} answers (A-D, "" if none)'
        if k['booklet'] == 'A': d = a
        elif k['booklet'] in books:
            d = [''] * NQ
            for i, m in enumerate(books[k['booklet']]): d[m - 1] = a[i]
        else:
            skipped.append(k['id']); continue
        keys.append({'id': k['id'], 'name': k['name'], 'booklet': k['booklet'], 'when': k.get('when', ''), 'src': k.get('src', ''),
                     'sample': k.get('sample', 0), 'ans': d})
    cues = {x['q']: x['cue'] for x in ours['key']}
    return {'cues': [cues.get(q, '') for q in range(1, NQ + 1)], 'keys': keys, 'books': books,
            'qual': [['All communities', TOTAL_MIN]], 'partA': [PART_A_END, PART_A_MIN], 'mark': MARK, 'ded': UNSHADED_DEDUCT,
            'form': FORM, 'page': PAGE}, skipped

def keys_table(d):
    rows = ''.join(f'<tr><td>{esc(k["name"])}{" (our key)" if k.get("ours") else ""}</td><td>{esc(k["booklet"])}</td><td>{esc(k["when"])}</td>'
                   f'<td>{sum(1 for a in k["ans"] if a)}</td>'
                   f'<td>{("<a href=" + chr(34) + esc(k["src"]) + chr(34) + " rel=nofollow>View</a>") if k.get("src") else "–"}</td></tr>' for k in d['keys'])
    return ('<div style="overflow-x:auto"><table class="facts"><thead><tr><th>Key</th><th>Booklet</th><th>Published</th><th>Questions answered</th><th>Source</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div>')


CSS = '''<style>
.kc{--kc:#1846C7}.kc-card{border:1px solid var(--line);border-radius:14px;padding:14px 16px;margin:12px 0;background:var(--surface)}
.kc h3{margin:0 0 8px}.kc .muted{opacity:.8;font-size:14px}.kc label{display:flex;flex-direction:column;font-weight:600;gap:4px;margin:6px 0}
.kc input[type=text],.kc input[type=tel],.kc input[type=email],.kc select,.kc textarea{padding:9px 10px;font-size:16px;border:1px solid var(--line);border-radius:9px;background:#fff;color:inherit}
.kc .grid2{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:4px 14px}
.kc .consent{flex-direction:row;align-items:flex-start;font-weight:500;gap:8px}.kc .consent input{margin-top:4px}
.kc .btn{display:inline-block;border:0;border-radius:999px;padding:11px 20px;font-weight:700;font-size:16px;cursor:pointer;background:var(--kc);color:#fff;text-decoration:none}
.kc .btn.tg{background:#229ED9}.kc .btn.alt{background:#fff;color:var(--kc);border:2px solid var(--kc)}.kc .btn.wa{background:#128C7E}.kc .btn.wac{background:#25D366;color:#073b2c}
.kc .err{color:#b91c1c;font-weight:600}.kc .bar{position:sticky;top:0;z-index:5;background:var(--surface);border-bottom:1px solid var(--line);padding:8px 0;margin:0 0 6px;display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center}
.kc .prog{font-weight:700}.kc .blk{margin:10px 0}.kc .blk>summary{cursor:pointer;font-weight:700;padding:6px 0}
.kc .row{display:grid;grid-template-columns:46px 1fr;gap:2px 8px;align-items:center;padding:7px 0;border-top:1px solid var(--line)}
.kc .row .n{font-weight:700;font-variant-numeric:tabular-nums}.kc .row .cue{font-size:13.5px;opacity:.8;line-height:1.3}
.kc .opts{grid-column:1/-1;display:flex;gap:6px}.kc .opts button{flex:1;min-width:0;padding:8px 0;border:1px solid var(--line);border-radius:9px;background:#fff;font-weight:700;font-size:16px;cursor:pointer;color:inherit}
.kc .opts button.on{background:var(--kc);color:#fff;border-color:var(--kc)}.kc .opts button.bl{flex:.7;font-weight:600;font-size:13px}
.kc .opts button.bl.on{background:#64748b;border-color:#64748b}
.kc .res{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:10px}
.kc .rc{border:1px solid var(--line);border-radius:12px;padding:12px 14px;background:#fff}.kc .rc.ours{border:2px solid var(--kc)}
.kc .rc .nm{font-weight:700}.kc .rc .sc{font-size:30px;font-weight:800;font-variant-numeric:tabular-nums;margin:2px 0}.kc .rc .sc small{font-size:14px;font-weight:600;opacity:.7}
.kc .rc .rw{font-size:14px}.kc .chip{display:inline-block;border-radius:999px;padding:2px 10px;font-size:13px;font-weight:700;margin-top:6px}
.kc .ok{background:#dcfce7;color:#166534}.kc .no{background:#fee2e2;color:#991b1b}.kc .sm{background:#fef3c7;color:#92400e}
.kc table.dif{border-collapse:collapse;width:100%;font-size:14px}.kc table.dif th,.kc table.dif td{border:1px solid var(--line);padding:5px 6px;text-align:center;white-space:nowrap}
.kc table.dif td.m{background:#dcfce7;font-weight:700}.kc table.dif td.x{background:#fee2e2}
.kc .sum{display:flex;flex-wrap:wrap;gap:8px 18px;font-weight:600;margin:6px 0 10px}
</style>'''

JS = r'''<script>(function(){
var K=window.KCDATA,SK="lwa-appsc-g2-student-v1",AK="lwa-keycheck-tn4-27",$=function(s){return document.querySelector(s)};
function rd(k,d){try{var v=JSON.parse(localStorage.getItem(k));return v||d}catch(e){return d}}
function wr(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
function tr(n,p){try{if(typeof gtag==="function")gtag("event",n,p||{})}catch(e){}}
function es(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]})}
var ST=rd(SK,{}),A=rd(AK,{b:"A",cat:0,a:[]});if(!Array.isArray(A.a)||A.a.length!==200){A.a=[];for(var i=0;i<200;i++)A.a.push(0)}
function post(rec){try{var b=new URLSearchParams();Object.keys(K.form.f).forEach(function(k){if(rec[k]!=null&&rec[k]!=="")b.append(K.form.f[k],String(rec[k]))});
 fetch(K.form.url,{method:"POST",mode:"no-cors",body:b,keepalive:true}).catch(function(){})}catch(e){}}
function who(){return{name:ST.name,phone:ST.phone,email:ST.email,district:ST.district}}
/* booklet number i (0-based) of booklet b -> booklet-A number (0-based) */
function mp(b,i){var m=K.books[b];return m?m[i]-1:i}
function mapped(b){return b==="A"||!!K.books[b]}
function show(){var reg=!!ST.name;$("#kcReg").hidden=reg;$("#kcEntry").hidden=!reg;if(reg){$("#kcHi").textContent=ST.name.split(" ")[0];draw()}}
/* ---- registration ---- */
$("#kcForm").addEventListener("submit",function(e){e.preventDefault();var f=e.target,v=function(n){return(f.elements[n].value||"").trim()},er=$("#kcErr");
 var name=v("name"),phone=v("phone").replace(/[\s-]/g,"").replace(/^(\+?91)/,""),email=v("email"),district=v("district");
 var bad=!name?"Please enter your name.":!/^[6-9]\d{9}$/.test(phone)?"Please enter a 10-digit mobile number.":!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)?"Please enter a valid email.":!district?"Please enter your district or city.":!f.elements.ok.checked?"Please tick the consent box.":"";
 if(bad){er.textContent=bad;er.hidden=false;return}er.hidden=true;
 ST=rd(SK,{});var isNew=!ST.name;ST.name=name;ST.phone=phone;ST.email=email;ST.district=district;ST.joined=ST.joined||Date.now();if(!Array.isArray(ST.pending))ST.pending=[];wr(SK,ST);
 if(isNew){post({name:name,phone:phone,email:email,district:district,test:"Registered · before TNPSC G4 2027 key checker"});tr("sign_up",{method:"key_checker",exam:"TNPSC Group 4",district:district})}
 show();$("#kcEntry").scrollIntoView({behavior:"smooth",block:"start"})});
/* ---- answer entry ---- */
function cnt(){return A.a.filter(function(x){return x}).length}
function prog(){$("#kcProg").textContent="Marked "+cnt()+" of 200"}
function draw(){var b=A.b,box=$("#kcRows"),h="",bk=[[1,50],[51,100],[101,150],[151,200]];
 $("#kcBook").value=b;$("#kcCat").value=A.cat;$("#kcMapNote").hidden=mapped(b);
 bk.forEach(function(r,j){h+='<details class="blk"'+(j===0?" open":"")+'><summary>Questions '+r[0]+"–"+r[1]+' <span class="muted" data-bc="'+j+'"></span></summary>';
  for(var i=r[0]-1;i<r[1];i++){var d=mp(b,i),cur=A.a[i];h+='<div class="row"><span class="n">Q'+(mapped(b)?i+1:d+1)+'</span><span class="cue">'+es(K.cues[d])+'</span><div class="opts" data-i="'+i+'">';
   for(var o=1;o<=5;o++)h+='<button type="button" data-o="'+o+'"'+(cur===o?' class="on"':"")+' aria-label="Question '+(i+1)+' option '+"ABCDE"[o-1]+'">'+"ABCDE"[o-1]+"</button>";
   h+='<button type="button" class="bl'+(cur===0?" on":"")+'" data-o="0">No bubble</button></div></div>'}
  h+="</details>"});box.innerHTML=h;prog();bc()}
function bc(){document.querySelectorAll("[data-bc]").forEach(function(s){var j=+s.dataset.bc,n=0;for(var i=j*50;i<j*50+50;i++)if(A.a[i])n++;s.textContent="· "+n+"/50 marked"})}
$("#kcRows").addEventListener("click",function(e){var t=e.target.closest("button[data-o]");if(!t)return;var p=t.parentNode,i=+p.dataset.i,o=+t.dataset.o;A.a[i]=o;wr(AK,A);
 p.querySelectorAll("button").forEach(function(x){x.classList.toggle("on",+x.dataset.o===o)});prog();bc()});
$("#kcBook").addEventListener("change",function(e){A.b=e.target.value;wr(AK,A);draw()});
$("#kcCat").addEventListener("change",function(e){A.cat=+e.target.value;wr(AK,A);if(!$("#kcRes").hidden)result(false)});
$("#kcFill").addEventListener("click",function(){var s=($("#kcType").value||"").toUpperCase().replace(/[^A-E0\-X]/g,""),er=$("#kcTypeErr");
 if(!s.length){er.textContent="Type your answers as letters first.";er.hidden=false;return}if(s.length>200){er.textContent="That is "+s.length+" answers; there are only 200 questions.";er.hidden=false;return}
 for(var i=0;i<s.length;i++){var c=s[i];A.a[i]="ABCDE".indexOf(c)+1}wr(AK,A);er.textContent="Filled "+s.length+" answers. Check them below, then tap Show my marks.";er.hidden=false;draw()});
$("#kcClear").addEventListener("click",function(){if(!confirm("Clear all your marked answers?"))return;for(var i=0;i<200;i++)A.a[i]=0;wr(AK,A);draw();$("#kcRes").hidden=true});
/* ---- results ---- */
/* TNPSC: 1.5 a right answer, no negative mark; E (5) = answer not known = 0; Parts B and C count only if Part A >= 60; flat deduction if any question has no bubble */
function score(k,D){var r=0,ra=0,w=0,e=0,b=0,n=0,nb=0;for(var q=0;q<200;q++){if(!D[q])nb++;var key=k.ans[q];if(!key)continue;n++;var s=D[q];
  if(!s)b++;else if(s===5)e++;else if(key.indexOf(String(s))>=0){r++;if(q<K.partA[0])ra++}else w++}
 var pa=ra*K.mark,ok=pa>=K.partA[1],tot=ok?r*K.mark:pa;tot-=nb?K.ded:0;
 return{r:r,w:w,e:e,b:b,n:n,pa:pa,ok:ok,s:Math.round(tot*100)/100}}
function result(log){var D=[];for(var q=0;q<200;q++)D.push(0);for(var i=0;i<200;i++)D[mp(A.b,i)]=A.a[i];
 var Q=K.qual[A.cat]||K.qual[0],out=K.keys.map(function(k){return{k:k,x:score(k,D)}}),h="";
 out.forEach(function(o){var k=o.k,x=o.x,pass=x.s>=Q[1];h+='<div class="rc'+(k.ours?" ours":"")+'"><div class="nm">'+es(k.name)+(k.ours?" · our key":"")+(k.sample?' <span class="chip sm">sample</span>':"")+'</div>'
  +'<div class="sc">'+x.s+' <small>/ '+(x.n*K.mark)+'</small></div><div class="rw">✓ '+x.r+' right · ✗ '+x.w+' wrong · E '+x.e+' · '+x.b+' no bubble</div>'
  +'<div class="rw">Part A: '+x.pa+' / 150'+(x.ok?"":" — below 60, Parts B and C not valued")+'</div>'
  +'<span class="chip '+(pass&&x.ok?"ok":"no")+'">'+(pass&&x.ok?"✓ Clears ":"✗ Below ")+Q[1]+" / 300</span></div>"});
 var ss=out.map(function(o){return o.x.s}),hi=Math.max.apply(null,ss),lo=Math.min.apply(null,ss),av=Math.round(ss.reduce(function(a,b){return a+b},0)/ss.length*100)/100;
 $("#kcSum").innerHTML=out.length>1?"<span>Keys: "+out.length+"</span><span>Highest: "+hi+"</span><span>Lowest: "+lo+"</span><span>Average: "+av+"</span>":"<span>More institute keys are added here as they are published.</span>";
 $("#kcCards").innerHTML=h;
 /* questions where the keys disagree */
 var rows="",nd=0;if(K.keys.length>1){for(var q=0;q<200;q++){var vals=K.keys.map(function(k){return k.ans[q]}),u=vals.filter(function(v,i,a){return v&&a.indexOf(v)===i});
  if(u.length<2)continue;nd++;rows+="<tr><td>"+(q+1)+"</td><td>"+(D[q]?"ABCDE"[D[q]-1]:"–")+"</td>"+vals.map(function(v){return'<td class="'+(!v?"":D[q]&&v.indexOf(String(D[q]))>=0?"m":D[q]?"x":"")+'">'+(v?v.split("").map(function(c){return"ABCD"[c-1]}).join(" or "):"–")+"</td>"}).join("")+"</tr>"}}
 $("#kcDiff").innerHTML=nd?'<h3>Where the keys disagree ('+nd+' questions, booklet A numbers)</h3><p class="muted">Green: your answer matches that key. Red: it does not.</p><div style="overflow-x:auto"><table class="dif"><thead><tr><th>Q</th><th>You</th>'+K.keys.map(function(k){return"<th>"+es(k.name)+"</th>"}).join("")+"</tr></thead><tbody>"+rows+"</tbody></table></div>":K.keys.length>1?"<p>All the keys agree on every question.</p>":"";
 $("#kcRes").hidden=false;
 var me=out[0].x;LAST={me:me,out:out};
 if(log){$("#kcRes").scrollIntoView({behavior:"smooth",block:"start"});
  post(Object.assign(who(),{test:"Key checker · TNPSC G4 2027 · booklet "+A.b,score:me.s+"/300 (Learn with Anil key)",acc:"R"+me.r+" W"+me.w+" B"+me.b,time:out.slice(1).map(function(o){return o.k.name+" "+o.x.s}).join("; ")}));
  tr("key_check",{exam:"TNPSC Group 4",booklet:A.b,keys:out.length,score:me.s,marked:cnt()})}}
var LAST=null;
$("#kcGo").addEventListener("click",function(){var n=cnt(),er=$("#kcGoErr");if(n<1){er.textContent="Mark at least one answer first.";er.hidden=false;return}er.hidden=true;
 if(n<200&&!confirm(n+" of 200 answers marked. The rest count as blank. Show your marks?"))return;result(true)});
$("#kcWA").addEventListener("click",function(){if(!LAST)return;var t="I checked my TNPSC Group 4 2027 marks in "+LAST.out.length+" answer key"+(LAST.out.length>1?"s":"")+" on Learn with Anil: "
 +LAST.out.map(function(o){return o.k.name+" "+o.x.s}).join(", ")+". Check yours in 2 minutes: https://learnwithanil.in/"+K.page+"?utm_source=friend&utm_medium=whatsapp&utm_campaign=tn4_key";
 tr("share_site",{from:"key_checker",via:"whatsapp"});window.open("https://wa.me/?text="+encodeURIComponent(t),"_blank")});
show();if(ST.name&&A.a.some(function(x){return x}))prog();
})();</script>'''


def checker_html(extra_keys=None):
    d, skipped = data(extra_keys)
    if skipped: print('  key checker: keys skipped (booklet order missing):', ', '.join(skipped))
    bopts = ''.join(f'<option value="{b}">Booklet {b}</option>' for b in ['A'] + sorted(d['books']))
    copts = ''.join(f'<option value="{i}">{esc(q[0])}</option>' for i, q in enumerate(d['qual']))
    nk = len(d['keys'])
    return (CSS + '<div class="kc">'
            '<section class="kc-card" id="kcReg"><h3>Step 1 · Register once (free)</h3>'
            '<p class="muted" style="margin:0 0 6px">Your marks are shown right after this. Already registered on Learn with Anil on this phone? You will go straight in.</p>'
            '<form id="kcForm" novalidate><div class="grid2">'
            '<label>Full name<input type="text" name="name" autocomplete="name" maxlength="80" required></label>'
            '<label>Mobile number<input type="tel" name="phone" inputmode="tel" autocomplete="tel" maxlength="16" placeholder="10-digit number" required></label>'
            '<label>Email<input type="email" name="email" autocomplete="email" maxlength="120" required></label>'
            '<label>District / City<input type="text" name="district" autocomplete="address-level2" maxlength="60" required></label></div>'
            '<label class="consent"><input type="checkbox" name="ok"> <span>I agree to share these details and my marks with Learn with Anil. They are not shown publicly.</span></label>'
            '<p class="err" id="kcErr" role="alert" hidden></p><button class="btn" type="submit">Register and check my marks</button></form></section>'
            '<section class="kc-card" id="kcEntry" hidden><h3>Step 2 · Mark your answers, <span id="kcHi"></span></h3>'
            '<div class="bar"><label style="margin:0">Your booklet<select id="kcBook">' + bopts + '</select></label>'
            '<label style="margin:0">Category<select id="kcCat">' + copts + '</select></label><span class="prog" id="kcProg"></span></div>'
            '<p class="muted" id="kcMapNote" hidden>This booklet\'s question order is not on the site yet, so the questions below are in booklet A order. '
            'Find each one in your booklet by its first words and tap the option you marked.</p>'
            '<details class="blk"><summary>Faster: type all your answers at once</summary>'
            '<p class="muted">Type the options you shaded, in question order: A, B, C, D or E, and 0 or - for a question with no bubble shaded. Spaces are ignored, e.g. ACBD EBAD …</p>'
            '<textarea id="kcType" rows="3" autocapitalize="characters" style="width:100%;box-sizing:border-box"></textarea>'
            '<p><button class="btn alt" type="button" id="kcFill">Fill my answers</button></p><p class="muted" id="kcTypeErr" hidden></p></details>'
            '<div id="kcRows"></div>'
            '<p class="err" id="kcGoErr" role="alert" hidden></p>'
            '<p style="display:flex;flex-wrap:wrap;gap:10px"><button class="btn" type="button" id="kcGo">Show my marks in every key</button>'
            '<button class="btn alt" type="button" id="kcClear">Clear answers</button></p>'
            '<p class="muted">Your answers stay saved on this phone, so you can come back when new keys are added and check again.</p></section>'
            '<section class="kc-card" id="kcRes" hidden><h3>Step 3 · Your marks</h3>'
            '<p class="muted" style="margin:0">1.5 marks for a right answer; 0 for a wrong answer or (E). Parts B and C count only if Part A is at least 60 of 150; 2 marks come off if any question has no bubble shaded. "/ N" is the marks of the questions that key answers.</p>'
            '<div class="sum" id="kcSum"></div><div class="res" id="kcCards"></div>'
            '<p style="margin:12px 0;display:flex;flex-wrap:wrap;gap:10px"><button class="btn wa" type="button" id="kcWA">Share on WhatsApp</button>'
            + (f'<a class="btn wac" href="{telegram_channels.wa_for("tnpsc-group-4")}" rel="noopener">📢 Follow our WhatsApp channel for new keys</a>'
               if telegram_channels.wa_for("tnpsc-group-4") else
               f'<a class="btn tg" href="{telegram_channels.url_for("tnpsc-group-4")}" rel="noopener">✈ Join our Telegram for new keys</a>')
            + '</p>'
            '<div id="kcDiff"></div>'
            '<p class="muted">These are coaching keys and our own key, not TNPSC\'s. Your final score depends on TNPSC\'s final key, which may drop questions or accept two answers.</p></section>'
            '</div>'
            f'<script>window.KCDATA={json.dumps(d, ensure_ascii=False, separators=(",", ":"))};</script>' + JS), d


if __name__ == '__main__':
    h, d = checker_html()
    print(len(h), [k['name'] for k in d['keys']])
