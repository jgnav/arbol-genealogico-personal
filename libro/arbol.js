// Los enlaces de cuando todo era una sola página llevan ahora a la de su rama
const SITIOS=@@SITIOS@@;
{const i=decodeURIComponent(location.hash.slice(1));if(i&&!document.getElementById(i))for(const p in SITIOS)if(SITIOS[p].includes(i))location.replace(p+'.html#'+i)}

// El árbol completo en un ordenador: se mueve arrastrándolo con el ratón y se puede ampliar
(()=>{const m=document.querySelector('.todos'),l=m.firstElementChild,g=document.querySelector('[data-p]');let z=1,s=null;
const grande=v=>{document.documentElement.classList.toggle('grande',v);g.textContent=v?'Cerrar':'Ver en grande'};
addEventListener('keydown',e=>{if(e.key==='Escape')grande(false)});
m.addEventListener('pointerdown',e=>{if(e.pointerType==='mouse'&&!e.button&&!e.target.closest('a')&&m.scrollWidth>m.clientWidth){s=[e.clientX,e.clientY,m.scrollLeft,m.scrollTop];m.classList.add('va')}});
addEventListener('pointermove',e=>{if(s){m.scrollLeft=s[2]+s[0]-e.clientX;m.scrollTop=s[3]+s[1]-e.clientY}});
addEventListener('hashchange',()=>{const t=document.querySelector(':target');if(t&&m.contains(t)&&m.scrollWidth>m.clientWidth)m.scrollIntoView({block:'center'})});
addEventListener('pointerup',()=>{s=null;m.classList.remove('va')});
document.querySelectorAll('.mando button').forEach(b=>b.onclick=()=>{if(b===g)return grande(g.textContent!=='Cerrar');
const x=(m.scrollLeft+m.clientWidth/2)/m.scrollWidth,y=(m.scrollTop+m.clientHeight/2)/m.scrollHeight;z=Math.min(1.5,Math.max(.4,z*b.dataset.z));l.style.setProperty('--z',z);
m.scrollLeft=x*m.scrollWidth-m.clientWidth/2;m.scrollTop=y*m.scrollHeight-m.clientHeight/2})})();

// Y en el móvil: una persona en el centro, sus padres y sus abuelos encima y, debajo, el camino hasta Juan y sus hermanos.
// Al tocar a cualquiera, pasa él al centro. Los datos se leen de la misma lista que se ve en un ordenador
(()=>{const v=document.querySelector('.pasea'),G={};
document.querySelectorAll('.todos .n').forEach((li,i)=>{const yo=li.firstElementChild,t=yo.firstElementChild,q=s=>t.querySelector(s),b=q('.nm b'),a=b.querySelector('a'),up=li.parentElement.closest('.n'),k=yo.id?yo.id.slice(2):'_'+i,x=s=>q(s)?q(s).textContent:'';
li.dataset.k=k;G[k]={abajo:up?up.dataset.k:'',arriba:[],e:['ok','dat','sup'].find(c=>li.classList.contains(c)),sin:li.classList.contains('sin')?' sin':'',toca:!!yo.id,ico:q('.nm svg').outerHTML+q('.nm .vh').outerHTML,nombre:b.textContent,pila:yo.dataset.n,ir:a?a.getAttribute('href'):'',fe:x('.fe'),es:x('.g'),otras:[...t.querySelectorAll('.ot')].map(o=>o.outerHTML).join(''),her:yo.children[1]?yo.children[1].outerHTML:''};
if(up)G[up.dataset.k].arriba.push(k)});
const uno=k=>{const x=G[k],d=`${x.ico}<span><b>${x.nombre}</b>${x.fe?`<small>${x.fe}</small>`:''}</span>`;return x.toca?`<button type="button" data-k="${k}">${d}${x.arriba.length?'<i aria-hidden="true">↑</i>':''}</button>`:`<p>${d}</p>`},
caja=(l,c)=>`<div class="caja ${c}">${l.map(uno).join('')}</div>`,
raya=l=>`<svg class="raya" viewBox="0 0 100 18" preserveAspectRatio="none" aria-hidden="true">${l.map(([x,y,e])=>`<path class="${e}" d="M${x} 0V9H${y}V18"/>`).join('')}</svg>`;
let esta='';
const pon=k=>{const x=G[k],P=x.arriba,c=P.length>1?[25,75]:[50],una=P.length>1?'':' una',tope=(a,b)=>a==='sup'||b==='sup'?'sup':a==='dat'||b==='dat'?'dat':'ok';let h='';
if(P.some(p=>G[p].arriba.length))h+=`<div class="f${una}">${P.map(p=>G[p].arriba.length?caja(G[p].arriba,'dos'):'<div></div>').join('')}</div>`+raya(P.flatMap((p,i)=>G[p].arriba.length?[[c[i],c[i],G[p].arriba.map(y=>G[y].e).reduce(tope)]]:[]));
h+=P.length?`<div class="f${una}">${P.map(p=>caja([p],G[p].e+G[p].sin)).join('')}</div>`+raya(P.map((p,i)=>[c[i],50,G[p].e])):'<p class="nada">De aquí no se ha podido pasar</p>';
h+=`<div class="foco" tabindex="-1">${x.es?`<p class="es">${x.es}</p>`:''}<p class="nm">${x.ico}<b>${x.nombre}</b></p>${x.fe?`<p>${x.fe}</p>`:''}${x.otras}${x.ir?`<p><a href="${x.ir}">Leer su historia</a></p>`:''}</div>`;
const l=[];for(let y=x.abajo;y;y=G[y].abajo)l.push(`<button type="button" data-k="${y}">${G[y].pila}</button>`);
if(l.length)h+=`<p class="camino"><span>Hasta Juan:</span> ${l.join('<i aria-hidden="true">›</i>')}</p>`;
v.innerHTML=h+x.her;esta=k},
ve=(k,mira)=>{pon(k);history.replaceState(null,'','#t-'+k);const y=v.getBoundingClientRect().top;if(mira||y<0||y>innerHeight*.6)v.scrollIntoView();v.querySelector('.foco').focus({preventScroll:true})},
movil=()=>getComputedStyle(v).display!=='none',de=h=>h.startsWith('#t-')&&G[h.slice(3)]?h.slice(3):'';
document.documentElement.classList.add('js');pon(de(location.hash)||'juan');if(de(location.hash)&&movil()){const va=()=>v.scrollIntoView();va();addEventListener('load',()=>setTimeout(va))}
v.addEventListener('click',e=>{const b=e.target.closest('button');if(b)ve(b.dataset.k)});
document.querySelector('.ir').addEventListener('click',e=>{const a=e.target.closest('a');if(a&&movil()){e.preventDefault();ve(de(a.getAttribute('href')),1)}})})()
