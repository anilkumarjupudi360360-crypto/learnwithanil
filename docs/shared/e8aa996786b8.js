try{var c=(new URLSearchParams(location.search).get("ref")||"").toUpperCase(),st=JSON.parse(localStorage.getItem("lwa-appsc-g2-student-v1")||"{}")||{},rf=JSON.parse(localStorage.getItem("lwa-ref-from")||"null");
if(/^[A-Z]{6}$/.test(c)&&!st.name&&!(rf&&rf.c&&Date.now()-rf.t<2592e6))localStorage.setItem("lwa-ref-from",JSON.stringify({c:c,t:Date.now()}))}catch(e){}
try{var a=(JSON.parse(localStorage.getItem("lwa-passes-v1")||"{}").all)||{},L=function(d){return!!d&&new Date(d+"T23:59:59+05:30")>=new Date()};
if(!(a.paid&&L(a.pyq))&&L(a.bonus)){document.querySelectorAll(".lk").forEach(function(e){e.textContent="✓ ";e.className="lk ok"});
var f=document.querySelector(".passon");if(f){f.textContent="🎁 Your free days from inviting friends are active until "+new Date(a.bonus+"T12:00:00+05:30").toLocaleDateString("en-IN",{day:"numeric",month:"long",year:"numeric"})+": every previous paper, sectional and quiz is unlocked on this device.";f.hidden=false}}
if(a.paid&&L(a.pyq)){
document.querySelectorAll(".lk").forEach(function(e){e.textContent="✓ ";e.className="lk ok"});
document.querySelectorAll("[data-paidtxt]").forEach(function(e){e.textContent=e.getAttribute("data-paidtxt")});
document.querySelectorAll('a[href*="?buy=pyq"]').forEach(function(e){e.textContent="✓ All-in-One Pass active"});
var b=document.querySelector(".passon");if(b){b.textContent="✓ Your All-in-One Pass is active until "+new Date(a.pyq+"T12:00:00+05:30").toLocaleDateString("en-IN",{day:"numeric",month:"long",year:"numeric"})+": every previous paper, sectional and quiz of every exam is unlocked on this device. Students without the pass see a lock (🔒) on these buttons.";b.hidden=false}}}catch(e){}