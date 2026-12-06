(function(){try{if(/[?&]source=twa(&|$)/.test(location.search)||String(document.referrer).indexOf("android-app://in.learnwithanil.app")===0)sessionStorage.setItem("lwa-twa","1");if(sessionStorage.getItem("lwa-twa")!=="1")return}catch(e){return}
document.documentElement.classList.add("twa");
var R=/\s*·\s*₹\s?149(\s+once|\s+for 12 months)?|₹\s?149\s+once|₹\s?149\s*/g,K=/pass|Pass|PASS|Unlock|unlock|Subscribe|[Pp]ay|once|पास|పాస్/,S=/^(SCRIPT|STYLE|TEXTAREA)$/,L=/^\s*₹\s?149\s*$/;
function fix(n){var v=n.nodeValue,p=n.parentNode;if(!v||v.indexOf("₹")<0||v.indexOf("149")<0||(p&&S.test(p.nodeName)))return;
if(L.test(v)&&p&&p.closest){var h=p.closest(".hero-stats > span,.figure,.etile-price,.price");if(h)h.style.setProperty("display","none","important");else n.nodeValue="";return}
if(!K.test(v))return;var w=v.replace(R,function(m){return /once\s*$/.test(m)&&!/·/.test(m)?"All-in-One Pass":""});if(w!==v)n.nodeValue=w}
function walk(r){if(r.nodeType===3){fix(r);return}if(r.nodeType!==1||S.test(r.nodeName))return;var t=document.createTreeWalker(r,4),n;while((n=t.nextNode()))fix(n)}
new MutationObserver(function(ms){for(var i=0;i<ms.length;i++){var m=ms[i];if(m.type==="characterData")fix(m.target);else for(var j=0;j<m.addedNodes.length;j++)walk(m.addedNodes[j])}}).observe(document.documentElement,{childList:true,subtree:true,characterData:true});
})();