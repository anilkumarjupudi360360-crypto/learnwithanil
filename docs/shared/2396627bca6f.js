(function(){var s=document.getElementById("free-sample");if(!s)return;var sc=s.querySelector(".sscore"),tot=s.querySelectorAll(".sq").length,got=0,done=0;
s.addEventListener("click",function(e){var b=e.target.closest(".sopts button");if(!b)return;var q=b.closest(".sq");if(!q||q.classList.contains("done"))return;
q.classList.add("done");var a=q.getAttribute("data-a").split(","),ok=a.indexOf(b.getAttribute("data-i"))>=0;
q.querySelectorAll(".sopts button").forEach(function(x){x.disabled=true;if(a.indexOf(x.getAttribute("data-i"))>=0)x.classList.add("right")});
if(!ok)b.classList.add("wrong");var d=q.querySelector("details");if(d)d.open=true;done++;if(ok)got++;
sc.textContent=(done<tot?"Your score so far: ":"Your score: ")+got+" / "+done+(done<tot?" · "+(tot-done)+" more to go":(got>=Math.ceil(tot*0.7)?" · well done!":" · the All-in-One Pass has every paper for more practice"));sc.hidden=false;
try{if(done===tot&&window.gtag)gtag("event","sample_done",{score:got})}catch(_){}});})();