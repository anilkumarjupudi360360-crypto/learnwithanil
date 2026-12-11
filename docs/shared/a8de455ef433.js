(function(){var API="https://script.google.com/macros/s/AKfycbxgNi2CfnbaEsVpA1Ghgy0AdYdUG7eYBkol5zqcbMgA2Q4D0Pvy0rndLxeyE7MlPy_3Rg/exec",KID="bk-g1m-ans",FILE="g1m-ans-2025-p2-c3d46ac02d.bin",EXAM="appsc-group-1",BOOKS="https://raw.githubusercontent.com/anilkumarjupudi360360-crypto/learnwithanil/books/";
function J(k){try{return JSON.parse(localStorage.getItem(k)||'null')}catch(e){return null}}
var els=document.querySelectorAll('[data-ans]');if(!els.length||!window.crypto||!crypto.subtle||!window.TextEncoder)return;
var a=(J('lwa-passes-v1')||{}).all||{},s=J('lwa-appsc-g2-student-v1');if(!a.paid||!(new Date(a.pyq+'T23:59:59+05:30')>=new Date())||!s||!s.phone)return;
function dev(){try{var d=localStorage.getItem('lwa-device');if(!d){d=Math.random().toString(36).slice(2)+Date.now().toString(36);localStorage.setItem('lwa-device',d)}return d}catch(e){return ''}}
function msg(t){els.forEach(function(e){var l=e.querySelector('.mlock')||e.parentNode.querySelector('.mlock');if(l)l.textContent=t})}
msg('Opening your model answer…');
var ck='lwa-key-'+KID,c=J(ck);
(c&&c.key?Promise.resolve(c):fetch(API,{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify({action:'mock',exam:EXAM,id:KID,phone:s.phone,email:s.email||'',device:dev()})}).then(function(r){return r.json()}).then(function(r){
if(!r||!r.ok)throw new Error((r&&r.error)||'');try{localStorage.setItem(ck,JSON.stringify({key:r.key}))}catch(_){}return r}))
.then(function(r){return fetch(BOOKS+FILE).then(function(x){if(!x.ok)throw new Error('');return x.arrayBuffer()}).then(function(buf){var b=new Uint8Array(buf);
return crypto.subtle.importKey('raw',Uint8Array.from(atob(r.key),function(c){return c.charCodeAt(0)}),'AES-GCM',false,['decrypt']).then(function(k){return crypto.subtle.decrypt({name:'AES-GCM',iv:b.slice(0,12),additionalData:new TextEncoder().encode(KID)},k,b.slice(12))})})})
.then(function(p){var A=JSON.parse(new TextDecoder().decode(p));els.forEach(function(e){var t=A[e.getAttribute('data-ans')];if(t){e.innerHTML=t;e.classList.remove('pw');var m=e.parentNode.querySelector(':scope>.mlock');if(m)m.remove();var h=document.getElementById('anshead');if(h)h.textContent='Model answer · All-in-One Pass'}})})
.catch(function(err){try{localStorage.removeItem(ck)}catch(_){}msg((err&&err.message)||'Could not open the answer. Please check your connection and reload the page.')});})();