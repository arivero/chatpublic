(function(){
'use strict';
const teal='#006963',red='#a23f20',ink='#1c292d',grey='#495e64',grid='#c3d1cf',pale='#e6efec',warm='#f5e8df',white='#fdfcf8';
const pi=Math.PI, cs=Math.cos, sn=Math.sin, f=x=>Number(x.toFixed(3)), frac=x=>x.toFixed(3);
function line(x,y,a,b,c=grid,w=1,dash=''){
 return '<line x1="'+f(x)+'" y1="'+f(y)+'" x2="'+f(a)+'" y2="'+f(b)+'" stroke="'+c+'" stroke-width="'+w+'" '+(dash?'stroke-dasharray="'+dash+'"':'')+'/>';
}
function circ(x,y,r,c=ink,s='none',w=1){return '<circle cx="'+f(x)+'" cy="'+f(y)+'" r="'+r+'" fill="'+c+'" stroke="'+s+'" stroke-width="'+w+'"/>'}
function txt(x,y,t,z=17,c=ink,a='middle',b=400){return '<text x="'+f(x)+'" y="'+f(y)+'" font-size="'+z+'" fill="'+c+'" text-anchor="'+a+'" font-weight="'+b+'">'+t+'</text>'}
function path(ps,c=ink,w=1,cl='none',d=''){return '<path d="M'+ps.map(p=>f(p[0])+','+f(p[1])).join(' L')+'" fill="'+cl+'" stroke="'+c+'" stroke-width="'+w+'" stroke-linejoin="round" stroke-linecap="round" '+(d?'stroke-dasharray="'+d+'"':'')+'/>'}
function rect(x,y,w,h,c){return '<rect x="'+f(x)+'" y="'+f(y)+'" width="'+f(w)+'" height="'+f(h)+'" fill="'+c+'"/>'}
function ar(x,y,a,b,c=ink,w=2){let t=Math.atan2(b-y,a-x);return line(x,y,a,b,c,w)+path([[a-10*cs(t+.39),b-10*sn(t+.39)],[a,b],[a-10*cs(t-.39),b-10*sn(t-.39)]],c,w)}
const over=(x,y,t,c=grey)=>txt(x,y,t,14,c,'middle',700);
function row(y,label,value,color=ink){return txt(332,y,label,17,grey,'start')+txt(616,y,value,19,color,'end',600)}
function frame(id,h,content,desc){return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 '+h+'" width="640" height="'+h+'" role="img" aria-labelledby="dt-'+id+'" font-family="DejaVu Sans, sans-serif"><title id="dt-'+id+'">'+desc+'</title>'+rect(0,0,640,h,white)+content+'</svg>'}
const C={
 kink: ['One turn of a rotating phase', [['lam','Parameter λ',[0.1,1,0.01,0.001,0.0001],0.1]],'The two periodic zero modes are drawn at unit peak. The horizontal axis has the same scale for every choice of λ.'],
 orbit: ['A precessing orbit', [['q','Radial periods',1,5,4]],'Count the periapses. A dot marks the end of each radial period.'],
 clock: ['The price of closing a shift', [['N','Clock states',2,14,6],['q','Phase denominator',2,12,6]],'The open chain omits the last edge. Closing it tests the total phase.'],
 lattice: ['Which labels survive?', [['r','Subdivision index',1,10,6]],'The darker grid marks the intersection of all index-r images. The orange arrow is the mode (12,18).'],
 sea: ['Moving a filled sea', [['h','Shift',-6,6,6]],'Filled dots are occupied. An outlined orange dot below zero is a hole. Energies are in units of the level spacing.'],
 exchange: ['A second pass through the same device', [['measure','Measure between passes',0,1,0]],'Both devices split the first pass evenly. The second pass tests whether the alternatives still interfere.'],
 parity: ['When the even gaps disappear', [['N','Number of modes',2,14,4]],'Each colored square survives reduction modulo two. Sorting the row and column labels by parity exposes two rectangular blocks.'],
 exterior: ['Reading primes from exterior powers', [['p','Prime',[2,3,5,7],2]],'Bar height gives each binomial coefficient modulo the prime. Orange marks the first nonzero coefficient after the constant.'],
 transfer: ['One winding, several sheets', [['r','Refinement factor',1,4,2],['j','Fourier label',0,5,1]],'Equal phases mark the copies of one inherited coefficient. Sheet 0 is at the top.'],
 orientations: ['Weighting the two directions', [['rho','Reverse weight',0,2,1,0.1]],'The ellipse is the symbol on the uniform sector. Its passage through zero marks the failure of the index test.']
};
function init(id){return Object.fromEntries(C[id][1].map(([k,l,a,b,c])=>[k,Array.isArray(a)?b:c]))}
function diagram(id,p){
 let h=276,s='',out='';
 if(id==='kink'){
  let a=p.lam,b=Math.sqrt(a+4),z=0,x=t=>320+24*t,y=t=>197-127*t,states=[],v=t=>Math.sqrt(a+4*sn(t/2)**2);
  const K=1400;
  for(let i=0;i<=K;i++){let t=2*pi*i/K;if(i)z+=pi*(1/v(t)+1/v(t-2*pi/K))/K;states.push([z,v(t)])}
  h=263;s+=line(20,197,620,197)+line(320,56,320,197)+line(x(-z/2),51,x(-z/2),197,grey,1,'4 4')+line(x(z/2),51,x(z/2),197,grey,1,'4 4');
  for(let k=-10;k<=10;k+=5)s+=line(x(k),197,x(k),202,grey,1)+txt(x(k),219,k,14,grey);
  s+=path(states.map(([t,r])=>[x(t-z/2),y(r/b)]),teal,3)+path(states.map(([t,r])=>[x(t-z/2),y(Math.sqrt(a)/r)]),red,2.7,'none','5 4');
  s+=line(65,26,102,26,teal,3)+txt(110,32,'phase derivative',16,teal,'start',600)+line(349,26,383,26,red,2.7,'5 4')+txt(392,32,'reciprocal',16,red,'start',600);
  s+=txt(320,246,'One turn on the s axis   ·   period ≈ '+z.toFixed(2),17);
  out='At λ = '+a+', the largest reciprocal is '+(1/Math.sqrt(a)).toFixed(2)+' before normalization. The dotted endpoints move apart as λ decreases.';
 }else if(id==='orbit'){
  const q=p.q, e=Math.sqrt(1-(16/21)**2), pos=t=>[151+42*cs(t)/(1+e*cs(.8*t)),137-42*sn(t)/(1+e*cs(.8*t))];
  s+=circ(151,137,3.8,ink);
  for(let i=0;i<q;i++){
    let t=i*2.5*pi,u=pos(t),v=pos(t+2.5*pi);
    s+=path(Array.from({length:241},(_,j)=>pos(t+2.5*pi*j/240)),i+1===q?red:teal,i+1===q?2.7:1.55);
    s+=line(151,137,...u,grey,1,'4 4')+circ(...u,4.2,teal,white,1.1);
    if(i===q-1)s+=line(151,137,...v,grey,1,'4 4')+circ(...v,5.4,red,white,1.1)
  }
  s+=line(307,26,307,252)+over(473,51,'AZIMUTHAL / RADIAL   =   5/4')+row(98,'Periods',q)+row(137,'Turns',String(1.25*q))+row(176,'Apsis rotation',(90*q%360)+'°')+txt(473,230,q%4===0?'Orbit closes':'Apsis has moved',20,q%4?red:teal,'middle',700);
  out='After '+q+(q===1?' radial period':' radial periods')+' the particle has made '+(1.25*q)+' turns. '+(q%4?'It is away from the starting apsis.':'The fourth radial period completes the fifth turn.');
 }else if(id==='clock'){
  let N=p.N,q=p.q,z=N%q,err=2*Math.abs(sn(pi*N/q)),c=z?red:teal;
  let pt=(j,r=93)=>[150+r*sn(2*pi*j/N),138-r*cs(2*pi*j/N)];
  for(let i=0;i<N;i++){const a=pt(i),b=pt(i+1);s+=line(...a,...b,i+1===N?c:teal,i+1===N?3:2,i+1===N?'6 4':'')}
  for(let j=0;j<N;j++)s+=circ(...pt(j),5,j===0||j===N-1?c:teal,white,1)+txt(pt(j,116)[0],pt(j,116)[1]+5,j,14,ink);
  s+=rect(108,105,84,66,white)+txt(150,133,'N = '+N,20,ink,'middle',700)+txt(150,157,'q = '+q,17,grey);
  s+=line(301,24,301,254)+over(474,46,'CLOSING EDGE')+row(87,'Angle per step',f(360/q)+'°')+row(124,'Residual angle',f(360*z/q)+'°',c)+row(161,'Defect norm',frac(err),c)+rect(332,183,284,8,grid)+rect(332,183,142*err,8,c)+txt(474,232,z?'Does not close':'Closes exactly',20,c,'middle',700);
  out='At angle 1/'+q+', the closing edge has defect '+frac(err)+'. '+(z?q+' does not divide '+N+'.':q+' divides '+N+'.');
 }else if(id==='lattice'){
  h=318;let r=p.r,ok=(6%r===0),x=i=>52+i*12.7,y=j=>280-j*12.7;
  for(let a=0;a<=20;a++)s+=line(x(a),y(20),x(a),y(0),a%r?grid:'#92bcb3',a%r?.5:1)+line(x(0),y(a),x(20),y(a),a%r?grid:'#92bcb3',a%r?.5:1);
  for(let i=0;i<=20;i+=r)for(let j=0;j<=20;j+=r)s+=circ(x(i),y(j),r===1?2:3.4,teal);
  for(let i=0;i<=20;i+=4)s+=txt(x(i),301,i,13,grey)+txt(40,y(i)+4,i,13,grey,'end');
  s+=ar(x(0),y(0),x(12),y(18),red,2.4)+circ(x(12),y(18),6,ok?teal:white,red,2)+txt(219,18,'(12, 18)',15,red,'start',700);
  s+=over(475,63,'TEST BOTH COORDINATES')+row(110,'12 mod '+r,12%r,12%r?red:teal)+row(150,'18 mod '+r,18%r,18%r?red:teal)+line(335,175,615,175)+txt(475,211,ok?'Survives':'Excluded',23,ok?teal:red,'middle',700)+txt(475,250,'Divisors of 6',16,grey)+txt(475,278,'1     2     3     6',22,teal);
  out='At index '+r+', (12,18) '+(ok?'lies in every image lattice.':'is absent from at least one image lattice.');
 }else if(id==='sea'){
  h=244;let k=p.h,mid=321,x=j=>mid+(j+.5)*38;
  s+=over(164,29,'NEGATIVE LEVELS')+over(474,29,'POSITIVE LEVELS')+line(mid,42,mid,181,ink,1.3,'4 4');
  for(let j=-7;j<7;j++){
    s+=circ(x(j),75,9,j<0?teal:white,j<0?teal:grid,2)+txt(x(j),115,(j+.5).toFixed(1),13,grey);
    let change=(j<k)!==(j<0);s+=circ(x(j),148,9,j<k?change?red:teal:white,change?red:j<k?teal:grid,change?3:2)
  }
  s+=txt(321,213,'Charge  '+(k>0?'+':'')+k+'      ·      Excitation energy  '+(k*k/2)+' Δ',20,ink,'middle',600);
  out='Top, the reference sea. Bottom, the shifted sea with '+Math.abs(k)+(k<0?' holes':k===0?' crossings':' particles')+'. The energy is '+(k*k/2)+' Δ.';
 }else if(id==='exchange'){
  h=256;const m=p.measure;
  s+=over(117,30,'SETUP')+over(323,30,'FIRST PASS')+over(509,30,'SECOND PASS');
  for(let i=0;i<2;i++){
    let y=84+i*93,c=i===0?teal:red;
    s+=txt(40,y+5,i?'B':'A',22,c,'start',700)+circ(99,y,15,white,c,2)+txt(99,y+5,'0',15,ink);
    for(let k=0;k<2;k++){
      let dy=y+(2*k-1)*23;
      s+=line(115,y,181,dy,c,2)+circ(191,dy,10,c)+txt(191,dy+5,k,14,white);
      let x=0;
      for(let prob of [.5,m?.5:k===i?1:0]){
        let l=264+x++*189; s+=txt(l-10,dy+5,k,15,grey,'end')+rect(l,dy-8,102,16,grid)+rect(l,dy-8,102*prob,16,c)+txt(l+112,dy+5,(prob*100)+'%',16,c,'start',600)
      }
    }
  }
  s+=line(20,130,620,130)+txt(320,238,m?'Intermediate outcome recorded and discarded':'Both paths kept coherent',16,ink);
  out=m?'Both switch probabilities are 50%. The measurement erases relative phase.':'Device A returns the particle to channel 0. Device B sends it to channel 1.';
 }else if(id==='parity'){
  let N=p.N, order=Array.from({length:N},(_,i)=>i),side=191,size=side/N,x=Math.ceil(N/2),y=N-x;h=309;
  for(let a=0;a<2;a++){
    let list=a?order.slice().sort((i,j)=>(i%2-j%2)||i-j):order,l=74+a*318,t=66;
    s+=over(l+side/2,24,a?'EVEN, THEN ODD':'NATURAL ORDER');
    for(let i=0;i<N;i++){
      s+=txt(l+size*(i+.5),57,list[i],N>11?11:14,grey)+txt(l-9,t+size*(i+.5)+5,list[i],N>11?11:14,grey,'end')
      for(let j=0;j<N;j++){
        let o=list[i]%2!==list[j]%2,w=o?list[i]%2?red:teal:pale;
        s+=rect(l+size*j,t+size*i,size-1,size-1,w);
        if(N<=6)s+=txt(l+size*(j+.5),t+size*(i+.5)+6,list[i]-list[j],16,o?white:grey)
      }
    }
  }
  s+=line(320,18,320,265)+txt(320,293,'Odd gaps   '+(2*x*y)+' / '+N*N+'        ·        Block sizes   '+x+' × '+y+'   and   '+y+' × '+x,17,ink);
  out='With '+N+' modes, the two blocks keep '+(2*x*y)+' ordered pairs. The dense tensor minus the reduced value is '+frac(.5*Math.log(2)-Math.log(4*x*y/(N*N)))+' in natural logs.';
 }else if(id==='exterior'){
  h=286;
  let prime=p.p, first=[];
  for(let k=0;k<2;k++){
    let n=k?18:12,y=108+127*k,v=1,index=0;let x=j=>51+30*j;
    s+=over(116,y-76,'INDEX  '+n);
    for(let j=0;j<=n;j++){
      if(j)v=v*(n+1-j)/j;
      let a=Math.round(v)%prime,isfirst=j>0&&a!==0&&index===0;
      if(isfirst)index=j;
      let z=(a/(prime-1))*50;
      s+=rect(x(j)-9,y-Math.max(2,z),18,Math.max(2,z),a?isfirst?red:teal:grid)+txt(x(j),y+18,j,13,isfirst?red:grey,'middle',isfirst?700:400);
      if(a)s+=txt(x(j),y-z-6,a,14,isfirst?red:teal,'middle',600);
    }
    s+=txt(590,y-76,'First positive degree   '+index,16,red,'end',600);first.push(index)
  }
  s+=txt(320,279,'Degree of z',14,grey);
  out='Modulo '+prime+', the earlier positive degree is '+Math.min(...first)+'. This is the '+prime+'-part of the gcd.';
 }else if(id==='transfer'){
  h=290;let r=p.r,j=p.j;
  for(let k=0;k<2;k++){
    let n=k?6*r:6,cx=k?478:157,cy=144,N=k?r*j:j;
    s+=circ(cx,cy,93,'none',grid,1.4);
    for(let z=0;z<n;z++){
      let a=2*pi*z/n,x=cx+93*sn(a),y=cy-93*cs(a),c=z%6?teal:red,t=a*N;
      s+=circ(x,y,10,white,c,1.7)+line(x,y,x+8*sn(t),y-8*cs(t),c,2)+txt(cx+119*sn(a),cy-119*cs(a)+4,z,13,c)
    }
    s+=over(cx,cy-13,n+' SHEETS')+txt(cx,cy+21,'label '+N,21,ink);
  }
  s+=ar(293,143,343,143,red,2)+txt(317,127,'×'+r,16,red);
  out='Label '+j+' on six sheets lifts to label '+(j*r)+' on '+(6*r)+'. The '+r+' orange '+(r===1?'sheet lies':'sheets lie')+' over sheet 0.';
 }else if(id==='orientations'){
  h=262;let r=p.rho,rad=123/(1+r),c=r===1?red:teal,cx=151,cy=131;
  s+=line(11,cy,291,cy,grey,1)+line(cx,8,cx,h-8,grey,1);
  let loc=t=>[cx+123*cs(t),cy-rad*(1-r)*sn(t)];
  s+=path(Array.from({length:161},(_,j)=>loc(2*pi*j/160)),c,3);
  if(r!==1)s+=ar(...loc(1.42),...loc(1.67),c,2.4);
  s+=circ(cx,cy,4,red,white,1.2)+line(306,23,306,238)+over(476,44,'ORIENTATION TEST');
  s+=row(90,'Forward weight','1')+row(127,'Reverse weight',r.toFixed(1),c)+row(164,'Closest to zero',frac(Math.abs(1-r)),c)+txt(472,219,r===1?'No Fredholm index':'Index   '+(r>1?'−6':'+6'),22,c,'middle',700);
  out=r===1?'Equal weights. The segment passes through zero and there is no Fredholm index.':(r>1?'The reverse':'The forward')+' signal dominates. The field Hamiltonian stays fixed.';
 }
 return {svg:frame(id,h,s,out),out};
}
function contents(id){
 let c=C[id],base=init(id),d=diagram(id,base);
 let inputs=c[1].map(([k,l,a,b,x,step])=>{
    let name='in-'+id+'-'+k,tag='<label for="'+name+'">'+l+'</label>',com=' id="'+name+'" name="'+k+'"';
    if(k==='measure')return '<div class="ctrl"><input type="checkbox"'+com+'>'+tag+'</div>';
    if(Array.isArray(a))return '<div class="ctrl">'+tag+'<select'+com+'>'+a.map(o=>'<option>'+o+'</option>').join('')+'</select></div>';
    return '<div class="ctrl">'+tag+'<input type="range" min="'+a+'" max="'+b+'" value="'+x+'" step="'+(step||1)+'"'+com+'><output for="'+name+'">'+(step?x.toFixed(1):x)+'</output></div>'
  }).join('');
 let html='<figure class="lab" data-lab="'+id+'"><figcaption><span class="fn"></span> '+c[0]+'</figcaption><div class="graph">'+d.svg+'</div><div class="controls" hidden>'+inputs+'<button type="button" class="reset">Reset</button></div><p class="explain">'+c[2]+'</p><p class="value" aria-live="polite">'+d.out+'</p></figure>';
 return {...d,title:c[0],legend:c[2],html}
}
if(typeof module!=='undefined' && module.exports)module.exports=Object.fromEntries(Object.keys(C).map(k=>[k,contents(k)]));
if(typeof document==='undefined')return;
if(document.querySelector('.reading')){
  function fit(){
   for (let box of document.querySelectorAll('.equation')){
     let m=box.querySelector('math[display=block]');
     if(!m||!box.clientWidth) continue;
     m.style.fontSize='';
     let size=parseFloat(getComputedStyle(m).fontSize), ratio=(box.clientWidth-11)/m.getBoundingClientRect().width;
     if(ratio<1)m.style.fontSize=Math.max(size*.75,size*ratio*.984)+'px';
   }
  }
  window.addEventListener('resize',fit);
  document.fonts.ready.then(fit);
  document.querySelectorAll('details').forEach(t=>t.addEventListener('toggle',fit));
  const links=[...document.querySelectorAll('aside a[href^="#"]')],chapters=links.map(a=>document.getElementById(a.hash.slice(1)));
  function mark(){
    let i=chapters.filter(c=>c&&c.getBoundingClientRect().top<innerHeight*.32).length-1;
    links.forEach((v,j)=>{if(j===i)v.setAttribute('aria-current','location');else v.removeAttribute('aria-current')});
  }
  window.addEventListener('scroll',mark,{passive:true});mark();
}
for(const el of document.querySelectorAll('figure[data-lab]')){
 let id=el.dataset.lab,ctrl=el.querySelector('.controls'),inputs=[...ctrl.querySelectorAll('input,select')];
 function update(reset){
  let p=init(id);
  for(const v of inputs){
   if(reset){if(v.type==='checkbox')v.checked=false;else v.value=p[v.name]}
   p[v.name]=v.type==='checkbox'?+v.checked:+v.value;
   let out=v.parentNode.querySelector('output');if(out)out.textContent=(v.step==='0.1'?Number(v.value).toFixed(1):v.value);
  }
  let d=diagram(id,p);
  el.querySelector('.graph').innerHTML=d.svg;el.querySelector('.value').textContent=d.out;
 }
 ctrl.hidden=false;ctrl.addEventListener('input',()=>update(false));ctrl.querySelector('button').addEventListener('click',()=>update(true));update(false);
}
})();
