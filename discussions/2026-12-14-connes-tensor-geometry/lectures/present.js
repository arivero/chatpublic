/* Each slide remains readable without JavaScript. */
(function(){
 const pages=[...document.querySelectorAll('section.panel')];
 const jump=document.querySelector('#jump');
 const prev=document.querySelector('button.prev'), next=document.querySelector('button.forward'),full=document.querySelector('button.full');
 let pos=0;
 function set(n){
  pos=Math.min(pages.length-1,Math.max(0,n));
  for(let i=0;i<pages.length;i++) pages[i].hidden=i!==pos;
  jump.selectedIndex=pos;
  prev.disabled=pos===0;next.disabled=pos===pages.length-1;
  try{history.replaceState(null,'','#slide-'+(pos+1))}catch{location.hash='slide-'+(pos+1)}
  document.title=pages[pos].querySelector('h2').textContent+' · '+(pos+1)+'/'+pages.length;
  window.scrollTo(0,0);
 }
 document.querySelector('.actions').hidden=false;
 prev.onclick=()=>set(pos-1);next.onclick=()=>set(pos+1);jump.onchange=()=>set(jump.selectedIndex);
 if(document.fullscreenEnabled){
  full.hidden=false;
  full.onclick=async()=>{try{if(document.fullscreenElement)await document.exitFullscreen();else await document.documentElement.requestFullscreen()}catch{full.hidden=true}};
  document.addEventListener('fullscreenchange',()=>full.textContent=document.fullscreenElement?'Exit full screen':'Full screen');
 }
 document.addEventListener('keydown',e=>{
  if(e.ctrlKey||e.altKey||e.metaKey||/^(INPUT|SELECT|BUTTON|A)$/.test(e.target.tagName))return;
  let nav={'ArrowRight':pos+1,'PageDown':pos+1,' ':pos+1,'ArrowLeft':pos-1,'PageUp':pos-1,'Home':0,'End':pages.length-1};
  if(Object.hasOwn(nav,e.key)){e.preventDefault();set(nav[e.key])}
 });
 set((parseInt(location.hash.replace('#slide-',''),10)||1)-1);
})();
