(function(){var d=document,h=d.documentElement,K="lwa-qview";
function setv(v){h.setAttribute("data-qv",v);d.querySelectorAll(".qv button").forEach(function(b){b.setAttribute("aria-pressed",b.getAttribute("data-v")===v?"true":"false")});try{localStorage.setItem(K,v)}catch(e){}}
try{var s=localStorage.getItem(K);if(s&&d.querySelector('.qv button[data-v="'+s+'"]'))setv(s)}catch(e){}
d.addEventListener("click",function(e){var b=e.target.closest(".qv button");if(b)setv(b.getAttribute("data-v"));if(e.target.closest("[data-jump]")){var n=d.getElementById("qnav");if(n)n.open=true}});
var n=d.getElementById("qnav");if(n&&window.matchMedia&&matchMedia("(min-width:961px)").matches)n.open=true;
var hero=d.querySelector(".sh"),bar=d.querySelector(".mbar"),tp=d.querySelector(".totop");
function sc(){var on=hero?hero.getBoundingClientRect().bottom<0:scrollY>400;if(bar)bar.classList.toggle("on",on);if(tp)tp.classList.toggle("on",on)}
addEventListener("scroll",sc,{passive:true});sc()})();