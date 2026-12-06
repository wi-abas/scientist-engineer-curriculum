/* Interactive figures. Each lesson places <div class="viz" data-viz="name"></div>; the page calls VIZ[name](el). */
(function(){
const css=n=>getComputedStyle(document.documentElement).getPropertyValue(n).trim()||'#888';
function setup(el,opt){
  const W=opt.w||640,H=opt.h||360;
  const cv=document.createElement('canvas');cv.width=W*2;cv.height=H*2;cv.style.aspectRatio=W+'/'+H;
  el.appendChild(cv);const ctx=cv.getContext('2d');ctx.scale(2,2);
  const vals={};const ctl=document.createElement('div');ctl.className='ctl';
  (opt.params||[]).forEach(p=>{
    const id=(el.dataset.viz||'v')+'-'+p.k+'-'+Math.random().toString(36).slice(2,6);
    const lab=document.createElement('label');lab.htmlFor=id;lab.textContent=p.label;
    const inp=document.createElement('input');inp.type='range';inp.id=id;inp.min=p.min;inp.max=p.max;inp.step=p.step||0.01;inp.value=p.v;
    const out=document.createElement('output');
    vals[p.k]=+p.v;
    const fmt=()=>out.textContent=(p.fmt?p.fmt(vals[p.k]):(+vals[p.k]).toFixed(p.dp==null?2:p.dp));
    fmt();
    inp.addEventListener('input',()=>{vals[p.k]=+inp.value;fmt();draw();});
    ctl.append(lab,inp,out);
  });
  if(opt.params&&opt.params.length)el.appendChild(ctl);
  const ro=document.createElement('div');ro.className='readout';if(opt.readout)el.appendChild(ro);
  if(opt.cap){const c=document.createElement('div');c.className='cap';c.textContent=opt.cap;el.appendChild(c);}
  const C={ctx,W,H,v:vals,ro,
    ink:css('--ink'),muted:css('--muted'),line:css('--line'),acc:css('--accent'),warn:css('--warn'),bg:css('--bg')};
  function draw(){C.ink=css('--ink');C.muted=css('--muted');C.line=css('--line');C.acc=css('--accent');C.warn=css('--warn');ctx.clearRect(0,0,W,H);opt.draw(C);}
  C.redraw=draw;draw();return C;
}
/* coordinate plane helper */
function plane(C,xr,yr,pad){
  pad=pad==null?28:pad;const {ctx,W,H}=C;
  const sx=x=>pad+(x-xr[0])/(xr[1]-xr[0])*(W-2*pad), sy=y=>H-pad-(y-yr[0])/(yr[1]-yr[0])*(H-2*pad);
  const P={sx,sy,xr,yr,pad};
  P.grid=(step=1,label=true)=>{
    ctx.lineWidth=1;ctx.strokeStyle=C.line;ctx.font='11px IBM Plex Mono, monospace';ctx.fillStyle=C.muted;
    const xs=Math.ceil(xr[0]/step)*step;
    for(let x=xs;x<=xr[1]+1e-9;x+=step){ctx.beginPath();ctx.moveTo(sx(x),sy(yr[0]));ctx.lineTo(sx(x),sy(yr[1]));ctx.stroke();if(label&&Math.abs(x)>1e-9)ctx.fillText(+x.toFixed(2),sx(x)+2,sy(0)+12>H-4?H-4:Math.max(12,sy(0)+12));}
    const ys=Math.ceil(yr[0]/step)*step;
    for(let y=ys;y<=yr[1]+1e-9;y+=step){ctx.beginPath();ctx.moveTo(sx(xr[0]),sy(y));ctx.lineTo(sx(xr[1]),sy(y));ctx.stroke();if(label&&Math.abs(y)>1e-9)ctx.fillText(+y.toFixed(2),Math.min(W-30,Math.max(2,sx(0)+3)),sy(y)-2);}
    ctx.strokeStyle=C.muted;ctx.lineWidth=1.3;
    if(yr[0]<=0&&yr[1]>=0){ctx.beginPath();ctx.moveTo(sx(xr[0]),sy(0));ctx.lineTo(sx(xr[1]),sy(0));ctx.stroke();}
    if(xr[0]<=0&&xr[1]>=0){ctx.beginPath();ctx.moveTo(sx(0),sy(yr[0]));ctx.lineTo(sx(0),sy(yr[1]));ctx.stroke();}
  };
  P.fn=(f,color,w=2.2,a=xr[0],b=xr[1])=>{ctx.strokeStyle=color;ctx.lineWidth=w;ctx.beginPath();let pen=false;const N=600;
    for(let i=0;i<=N;i++){const x=a+(b-a)*i/N,y=f(x);if(!isFinite(y)||y>yr[1]+50*(yr[1]-yr[0])||y<yr[0]-50*(yr[1]-yr[0])){pen=false;continue;}
      const X=sx(x),Y=sy(y);pen?ctx.lineTo(X,Y):ctx.moveTo(X,Y);pen=true;}ctx.stroke();};
  P.dot=(x,y,color,r=4.5)=>{ctx.fillStyle=color;ctx.beginPath();ctx.arc(sx(x),sy(y),r,0,7);ctx.fill();};
  P.seg=(x1,y1,x2,y2,color,w=2,dash)=>{ctx.strokeStyle=color;ctx.lineWidth=w;ctx.setLineDash(dash||[]);ctx.beginPath();ctx.moveTo(sx(x1),sy(y1));ctx.lineTo(sx(x2),sy(y2));ctx.stroke();ctx.setLineDash([]);};
  P.arrow=(x1,y1,x2,y2,color,w=2.4)=>{P.seg(x1,y1,x2,y2,color,w);const a=Math.atan2(sy(y2)-sy(y1),sx(x2)-sx(x1)),X=sx(x2),Y=sy(y2);ctx.fillStyle=color;ctx.beginPath();ctx.moveTo(X,Y);ctx.lineTo(X-10*Math.cos(a-0.4),Y-10*Math.sin(a-0.4));ctx.lineTo(X-10*Math.cos(a+0.4),Y-10*Math.sin(a+0.4));ctx.fill();};
  P.text=(s,x,y,color,dx=6,dy=-6,font='13px IBM Plex Sans, sans-serif')=>{ctx.fillStyle=color;ctx.font=font;ctx.fillText(s,sx(x)+dx,sy(y)+dy);};
  return P;
}
const f2=x=>(+x).toFixed(2);
window.VIZPLANE=plane;window.VIZSETUP=setup;
const V={};

V.percent=el=>setup(el,{h:150,params:[{k:'p',label:'Percent change',min:-50,max:100,step:1,v:25,dp:0},{k:'b',label:'Starting value',min:10,max:200,step:1,v:80,dp:0}],readout:true,
 cap:'A percent change multiplies by (1 + p/100). Undoing a +25% change needs −20%, not −25%.',
 draw(C){const{ctx,W,v}=C;const m=1+v.p/100,n=v.b*m;const mx=Math.max(v.b,n,1)*1.1;const bw=W-120;
  ctx.font='13px IBM Plex Sans';ctx.fillStyle=C.muted;ctx.fillText('before',8,40);ctx.fillText('after',8,95);
  ctx.fillStyle=C.line;ctx.fillRect(70,25,bw*v.b/mx,24);ctx.fillStyle=C.acc;ctx.fillRect(70,80,bw*n/mx,24);
  ctx.fillStyle=C.ink;ctx.fillText(v.b.toFixed(0),74+bw*v.b/mx,42);ctx.fillText(n.toFixed(1),74+bw*n/mx,97);
  C.ro.textContent=`multiplier = 1 + ${v.p}/100 = ${m.toFixed(2)}\nto get back: ×${(1/m).toFixed(4)} = ${((1/m-1)*100).toFixed(1)}% change`;}});

V.quadratic=el=>setup(el,{params:[{k:'a',label:'a',min:-3,max:3,v:1},{k:'b',label:'b',min:-6,max:6,v:-2},{k:'c',label:'c',min:-6,max:6,v:-3}],readout:true,
 cap:'Drag a, b, c. The roots are where the parabola crosses the x-axis; the discriminant b² − 4ac decides how many there are.',
 draw(C){const P=plane(C,[-6,6],[-8,8]);P.grid(1);const{a,b,c}=C.v;P.fn(x=>a*x*x+b*x+c,C.acc);const D=b*b-4*a*c;let s=`y = ${f2(a)}x² + ${f2(b)}x + ${f2(c)}\ndiscriminant = ${D.toFixed(2)}`;
  if(Math.abs(a)>1e-6){const h=-b/(2*a);P.dot(h,a*h*h+b*h+c,C.warn);s+=`\nvertex x = −b/2a = ${h.toFixed(2)}`;
   if(D>=0){const r1=(-b-Math.sqrt(D))/(2*a),r2=(-b+Math.sqrt(D))/(2*a);P.dot(r1,0,C.ink);P.dot(r2,0,C.ink);s+=`\nroots: ${r1.toFixed(3)}, ${r2.toFixed(3)}`;}else s+='\nno real roots (two complex roots)';}
  C.ro.textContent=s;}});

V.transform=el=>setup(el,{params:[{k:'a',label:'stretch a',min:-3,max:3,v:1},{k:'h',label:'shift right h',min:-4,max:4,v:0},{k:'k',label:'shift up k',min:-4,max:4,v:0}],readout:true,
 cap:'Faint curve: f(x) = x². Solid curve: a·f(x − h) + k. Notice that shifting right means subtracting h inside.',
 draw(C){const P=plane(C,[-7,7],[-6,8]);P.grid(1);const{a,h,k}=C.v;P.fn(x=>x*x,C.line,2);P.fn(x=>a*(x-h)**2+k,C.acc);P.dot(h,k,C.warn);C.ro.textContent=`g(x) = ${f2(a)}·(x − ${f2(h)})² + ${f2(k)}`;}});

V.line=el=>setup(el,{params:[{k:'x1',label:'x₁',min:-5,max:5,v:-3},{k:'y1',label:'y₁',min:-5,max:5,v:-1},{k:'x2',label:'x₂',min:-5,max:5,v:3},{k:'y2',label:'y₂',min:-5,max:5,v:2}],readout:true,
 cap:'Two points fix a line. The slope is rise over run; distance comes from Pythagoras.',
 draw(C){const P=plane(C,[-6,6],[-6,6]);P.grid(1);const{x1,y1,x2,y2}=C.v;
  if(Math.abs(x2-x1)>1e-6){const m=(y2-y1)/(x2-x1);P.fn(x=>y1+m*(x-x1),C.acc,2);}else P.seg(x1,-6,x1,6,C.acc);
  P.seg(x1,y1,x2,y1,C.warn,1.5,[5,4]);P.seg(x2,y1,x2,y2,C.warn,1.5,[5,4]);P.dot(x1,y1,C.ink);P.dot(x2,y2,C.ink);
  const d=Math.hypot(x2-x1,y2-y1);C.ro.textContent=`run = ${f2(x2-x1)}   rise = ${f2(y2-y1)}\nslope m = ${Math.abs(x2-x1)>1e-6?f2((y2-y1)/(x2-x1)):'undefined (vertical)'}\ndistance = √(run² + rise²) = ${f2(d)}\nmidpoint = (${f2((x1+x2)/2)}, ${f2((y1+y2)/2)})`;}});

V.unitcircle=el=>setup(el,{w:680,h:320,params:[{k:'t',label:'angle θ (degrees)',min:0,max:720,step:1,v:40,dp:0}],readout:true,
 cap:'Left: the point (cos θ, sin θ) on the unit circle. Right: its height traced out over θ, which is the sine wave.',
 draw(C){const{ctx,v}=C;const t=v.t*Math.PI/180;const cx=120,cy=160,R=100;
  ctx.strokeStyle=C.line;ctx.lineWidth=1;ctx.beginPath();ctx.arc(cx,cy,R,0,7);ctx.stroke();ctx.beginPath();ctx.moveTo(cx-R-10,cy);ctx.lineTo(cx+R+10,cy);ctx.moveTo(cx,cy-R-10);ctx.lineTo(cx,cy+R+10);ctx.stroke();
  const px=cx+R*Math.cos(t),py=cy-R*Math.sin(t);
  ctx.strokeStyle=C.ink;ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(cx,cy);ctx.lineTo(px,py);ctx.stroke();
  ctx.strokeStyle=C.acc;ctx.lineWidth=3;ctx.beginPath();ctx.moveTo(px,cy);ctx.lineTo(px,py);ctx.stroke();
  ctx.strokeStyle=C.warn;ctx.beginPath();ctx.moveTo(cx,cy);ctx.lineTo(px,cy);ctx.stroke();
  ctx.fillStyle=C.ink;ctx.beginPath();ctx.arc(px,py,5,0,7);ctx.fill();
  const x0=260,x1=665,sx=th=>x0+(x1-x0)*th/(4*Math.PI);
  ctx.strokeStyle=C.line;ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(x0,cy);ctx.lineTo(x1,cy);ctx.stroke();
  ctx.strokeStyle=C.acc;ctx.lineWidth=2;ctx.beginPath();for(let i=0;i<=400;i++){const th=4*Math.PI*i/400;const X=sx(th),Y=cy-R*Math.sin(th);i?ctx.lineTo(X,Y):ctx.moveTo(X,Y);}ctx.stroke();
  ctx.setLineDash([4,4]);ctx.strokeStyle=C.muted;ctx.beginPath();ctx.moveTo(px,py);ctx.lineTo(sx(t),py);ctx.stroke();ctx.setLineDash([]);
  ctx.fillStyle=C.ink;ctx.beginPath();ctx.arc(sx(t),py,5,0,7);ctx.fill();
  ctx.font='11px IBM Plex Mono';ctx.fillStyle=C.muted;['0','π','2π','3π','4π'].forEach((s,i)=>ctx.fillText(s,sx(i*Math.PI)-4,cy+R+24));
  C.ro.textContent=`θ = ${v.t}° = ${(t).toFixed(3)} rad\ncos θ = ${Math.cos(t).toFixed(3)} (orange, horizontal)   sin θ = ${Math.sin(t).toFixed(3)} (green, vertical)\ntan θ = sin/cos = ${Math.abs(Math.cos(t))<1e-9?'undefined':Math.tan(t).toFixed(3)}`;}});

V.sinewave=el=>setup(el,{params:[{k:'A',label:'amplitude A',min:0,max:3,v:1},{k:'B',label:'frequency B',min:0.2,max:4,v:1},{k:'C',label:'phase shift C',min:-3.14,max:3.14,v:0},{k:'D',label:'vertical shift D',min:-2,max:2,v:0}],readout:true,
 cap:'y = A sin(B(x − C)) + D. Period = 2π/B.',
 draw(C){const P=plane(C,[-7,7],[-4,4]);P.grid(1);const{A,B,C:c,D}=C.v;P.fn(x=>Math.sin(x),C.line,1.5);P.fn(x=>A*Math.sin(B*(x-c))+D,C.acc);C.ro.textContent=`period = 2π/B = ${(2*Math.PI/B).toFixed(3)}   range = [${f2(D-A)}, ${f2(D+A)}]`;}});

V.exp=el=>setup(el,{params:[{k:'b',label:'base b',min:0.2,max:4,v:2},{k:'s',label:'show log',min:0,max:1,step:1,v:1,fmt:v=>v?'on':'off'}],readout:true,
 cap:'y = bˣ (green) and its inverse y = log_b x (orange) are mirror images across y = x.',
 draw(C){const P=plane(C,[-5,6],[-4,7]);P.grid(1);const{b,s}=C.v;P.seg(-4,-4,7,7,C.line,1,[4,4]);P.fn(x=>Math.pow(b,x),C.acc);if(s&&Math.abs(b-1)>0.02)P.fn(x=>Math.log(x)/Math.log(b),C.warn,2,0.001,6);P.dot(0,1,C.ink);
  C.ro.textContent=`b = ${f2(b)}: ${b>1?'growth':b<1?'decay':'flat'}   doubling/halving every ${Math.abs(b-1)>0.02?Math.abs(Math.log(2)/Math.log(b)).toFixed(3):'∞'} units\nevery exponential passes through (0, 1); every log through (1, 0)`;}});

V.complex=el=>setup(el,{params:[{k:'a',label:'z₁ real',min:-3,max:3,v:2},{k:'b',label:'z₁ imag',min:-3,max:3,v:1},{k:'c',label:'z₂ real',min:-3,max:3,v:0.5},{k:'d',label:'z₂ imag',min:-3,max:3,v:1.2}],readout:true,
 cap:'Green z₁, grey z₂, orange product. Multiplying adds the angles and multiplies the lengths.',
 draw(C){const P=plane(C,[-6,6],[-5,5]);P.grid(1);const{a,b,c,d}=C.v;const pr=a*c-b*d,pi=a*d+b*c;
  P.arrow(0,0,a,b,C.acc);P.arrow(0,0,c,d,C.muted);P.arrow(0,0,pr,pi,C.warn);P.text('z₁',a,b,C.acc);P.text('z₂',c,d,C.muted);P.text('z₁z₂',pr,pi,C.warn);
  const m=(x,y)=>Math.hypot(x,y),g=(x,y)=>Math.atan2(y,x)*180/Math.PI;
  C.ro.textContent=`z₁ = ${f2(a)} + ${f2(b)}i   |z₁| = ${f2(m(a,b))}  arg = ${g(a,b).toFixed(1)}°\nz₂ = ${f2(c)} + ${f2(d)}i   |z₂| = ${f2(m(c,d))}  arg = ${g(c,d).toFixed(1)}°\nz₁z₂ = ${f2(pr)} + ${f2(pi)}i   |z₁z₂| = ${f2(m(pr,pi))}  arg = ${g(pr,pi).toFixed(1)}°`;}});

V.series=el=>setup(el,{params:[{k:'r',label:'ratio r',min:-0.95,max:1.1,v:0.5},{k:'n',label:'terms n',min:1,max:40,step:1,v:10,dp:0}],readout:true,
 cap:'Bars: terms of a geometric sequence (a = 1). Line: running partial sums. When |r| < 1 the sums settle at 1/(1 − r).',
 draw(C){const{r,n}=C.v;let s=0,sums=[],terms=[];for(let i=0;i<n;i++){const t=Math.pow(r,i);terms.push(t);s+=t;sums.push(s);}
  const top=Math.max(2.2,...sums.map(Math.abs))*1.1;const P=plane(C,[-0.5,n+0.5],[Math.min(-1,...sums,...terms)*1.1,top]);P.grid(Math.max(1,Math.ceil(top/6)),false);
  terms.forEach((t,i)=>{P.seg(i+1,0,i+1,t,C.line,6);});C.ctx.strokeStyle=C.acc;C.ctx.lineWidth=2;C.ctx.beginPath();sums.forEach((v,i)=>{const X=P.sx(i+1),Y=P.sy(v);i?C.ctx.lineTo(X,Y):C.ctx.moveTo(X,Y)});C.ctx.stroke();sums.forEach((v,i)=>P.dot(i+1,v,C.acc,3));
  if(Math.abs(r)<1){P.seg(0,1/(1-r),n+0.5,1/(1-r),C.warn,1.5,[6,4]);}
  C.ro.textContent=`S_${n} = ${s.toFixed(4)}   ${Math.abs(r)<1?'limit 1/(1−r) = '+(1/(1-r)).toFixed(4):'|r| ≥ 1: the series diverges'}`;}});

V.limit=el=>setup(el,{params:[{k:'h',label:'distance from 0',min:0.001,max:2,v:1,dp:3}],readout:true,
 cap:'f(x) = sin(x)/x is undefined at x = 0, yet its values close in on 1 from both sides. That value is the limit.',
 draw(C){const P=plane(C,[-8,8],[-0.5,1.3]);P.grid(1,false);const f=x=>Math.sin(x)/x;P.fn(f,C.acc);const{h}=C.v;P.dot(h,f(h),C.ink);P.dot(-h,f(-h),C.ink);
  C.ctx.strokeStyle=C.acc;C.ctx.fillStyle=C.bg;C.ctx.lineWidth=2;C.ctx.beginPath();C.ctx.arc(P.sx(0),P.sy(1),5,0,7);C.ctx.fill();C.ctx.stroke();
  C.ro.textContent=`f(${h.toFixed(3)}) = ${f(h).toFixed(6)}\nf(−${h.toFixed(3)}) = ${f(-h).toFixed(6)}\nf(0) itself: 0/0, undefined (open circle)`;}});

V.tangent=el=>setup(el,{params:[{k:'x',label:'point x',min:-2.5,max:2.5,v:1},{k:'h',label:'gap h',min:0.001,max:2,v:1,dp:3}],readout:true,
 cap:'f(x) = x³ − 2x. Grey: secant line through x and x + h. As h shrinks, it turns into the tangent (green), whose slope is the derivative.',
 draw(C){const P=plane(C,[-3,3],[-5,5]);P.grid(1);const f=x=>x**3-2*x,df=x=>3*x*x-2;const{x,h}=C.v;P.fn(f,C.ink,2);
  const ms=(f(x+h)-f(x))/h;P.fn(t=>f(x)+ms*(t-x),C.muted,1.5);P.fn(t=>f(x)+df(x)*(t-x),C.acc,2);P.dot(x,f(x),C.acc);P.dot(x+h,f(x+h),C.muted);
  C.ro.textContent=`secant slope [f(x+h) − f(x)]/h = ${ms.toFixed(5)}\ntangent slope f'(x) = 3x² − 2 = ${df(x).toFixed(5)}`;}});

V.riemann=el=>setup(el,{params:[{k:'n',label:'rectangles n',min:1,max:100,step:1,v:6,dp:0},{k:'m',label:'sample point',min:0,max:2,step:1,v:1,fmt:v=>['left','middle','right'][v]}],readout:true,
 cap:'Area under f(x) = x² + 1 from 0 to 2, approximated by rectangles. The exact area is 14/3 ≈ 4.6667.',
 draw(C){const P=plane(C,[-0.3,2.3],[-0.5,5.5]);P.grid(1);const f=x=>x*x+1;const{n,m}=C.v;const dx=2/n;let s=0;const{ctx}=C;
  ctx.globalAlpha=.35;for(let i=0;i<n;i++){const xs=i*dx+dx*m/2,y=f(xs);s+=y*dx;ctx.fillStyle=C.acc;ctx.fillRect(P.sx(i*dx),P.sy(y),P.sx(dx)-P.sx(0),P.sy(0)-P.sy(y));}ctx.globalAlpha=1;
  P.fn(f,C.ink);C.ro.textContent=`sum = ${s.toFixed(5)}   exact = 4.66667   error = ${(s-14/3).toFixed(5)}`;}});

V.lintrans=el=>setup(el,{params:[{k:'a',label:'a (col 1, x)',min:-2,max:2,v:1},{k:'c',label:'c (col 1, y)',min:-2,max:2,v:0.3},{k:'b',label:'b (col 2, x)',min:-2,max:2,v:0.5},{k:'d',label:'d (col 2, y)',min:-2,max:2,v:1}],readout:true,
 cap:'The matrix [[a, b],[c, d]] sends î (green) to its first column and ĵ (orange) to its second. The grid follows. The determinant is the area of the shaded square after the map.',
 draw(C){const P=plane(C,[-4,4],[-3,3]);P.grid(1,false);const{a,b,c,d}=C.v;const T=(x,y)=>[a*x+b*y,c*x+d*y];C.ctx.globalAlpha=.6;
  for(let i=-6;i<=6;i++){let p=T(i,-6),q=T(i,6);P.seg(p[0],p[1],q[0],q[1],C.muted,1);p=T(-6,i);q=T(6,i);P.seg(p[0],p[1],q[0],q[1],C.muted,1);}C.ctx.globalAlpha=1;
  const det=a*d-b*c;C.ctx.fillStyle=det>=0?C.acc:C.warn;C.ctx.globalAlpha=.2;C.ctx.beginPath();[[0,0],[1,0],[1,1],[0,1]].map(p=>T(...p)).forEach((p,i)=>i?C.ctx.lineTo(P.sx(p[0]),P.sy(p[1])):C.ctx.moveTo(P.sx(p[0]),P.sy(p[1])));C.ctx.fill();C.ctx.globalAlpha=1;
  P.arrow(0,0,a,c,C.acc);P.arrow(0,0,b,d,C.warn);
  C.ro.textContent=`det = ad − bc = ${det.toFixed(3)}${Math.abs(det)<0.02?'  → space is squashed flat; no inverse':det<0?'  → orientation flipped':''}`;}});

V.eigen=el=>setup(el,{params:[{k:'t',label:'test vector angle°',min:0,max:180,step:1,v:20,dp:0}],readout:true,
 cap:'Matrix A = [[2, 1],[1, 2]]. Grey: input vector v. Green: Av. Turn v until Av lies on the same line; those directions are the eigenvectors (45° with λ = 3, 135° with λ = 1).',
 draw(C){const P=plane(C,[-4,4],[-3,3]);P.grid(1);const t=C.v.t*Math.PI/180;const x=Math.cos(t),y=Math.sin(t);const ax=2*x+y,ay=x+2*y;
  P.seg(-3*1,-3*1,3,3,C.line,1,[4,4]);P.seg(3,-3,-3,3,C.line,1,[4,4]);P.arrow(0,0,x,y,C.muted);P.arrow(0,0,ax,ay,C.acc);
  const cross=x*ay-y*ax;C.ro.textContent=`v = (${f2(x)}, ${f2(y)})   Av = (${f2(ax)}, ${f2(ay)})\n${Math.abs(cross)<0.03?'Av is parallel to v: eigenvector, λ = '+(Math.hypot(ax,ay)).toFixed(2):'Av points in a different direction'}`;}});

V.normal=el=>setup(el,{params:[{k:'mu',label:'mean μ',min:-3,max:3,v:0},{k:'s',label:'std dev σ',min:0.3,max:3,v:1},{k:'z',label:'cutoff x',min:-5,max:5,v:1}],readout:true,
 cap:'The normal distribution. The shaded area is P(X ≤ x). About 68% of the mass lies within one σ of μ, 95% within two.',
 draw(C){const{mu,s,z}=C.v;const pdf=x=>Math.exp(-((x-mu)**2)/(2*s*s))/(s*Math.sqrt(2*Math.PI));const P=plane(C,[-6,6],[-0.03,Math.max(0.45,pdf(mu)*1.1)]);P.grid(1,false);
  const{ctx}=C;ctx.fillStyle=C.acc;ctx.globalAlpha=.25;ctx.beginPath();ctx.moveTo(P.sx(-6),P.sy(0));for(let x=-6;x<=z;x+=0.02)ctx.lineTo(P.sx(x),P.sy(pdf(x)));ctx.lineTo(P.sx(z),P.sy(0));ctx.fill();ctx.globalAlpha=1;
  P.fn(pdf,C.acc);let a=0;for(let x=-12;x<z;x+=0.001)a+=pdf(x)*0.001;C.ro.textContent=`P(X ≤ ${f2(z)}) ≈ ${a.toFixed(4)}   z-score = (x − μ)/σ = ${((z-mu)/s).toFixed(3)}`;}});

V.bayes=el=>setup(el,{h:200,params:[{k:'p',label:'base rate (prevalence)',min:0.001,max:0.5,step:0.001,v:0.01,fmt:v=>(v*100).toFixed(1)+'%'},{k:'se',label:'sensitivity',min:0.5,max:1,v:0.95,fmt:v=>(v*100).toFixed(0)+'%'},{k:'sp',label:'specificity',min:0.5,max:1,step:0.001,v:0.95,fmt:v=>(v*100).toFixed(1)+'%'}],readout:true,
 cap:'1000 people tested. Green: sick and positive. Orange: healthy but positive. P(sick | positive) is green ÷ (green + orange).',
 draw(C){const{p,se,sp}=C.v;const{ctx,W}=C;const N=1000,cols=50,sz=Math.min((W-20)/cols,7.4);const sick=Math.round(N*p),tp=Math.round(sick*se),fp=Math.round((N-sick)*(1-sp));
  for(let i=0;i<N;i++){const x=10+(i%cols)*sz,y=10+Math.floor(i/cols)*sz;let col=C.line;if(i<tp)col=C.acc;else if(i<sick)col=C.muted;else if(i<sick+fp)col=C.warn;ctx.fillStyle=col;ctx.fillRect(x,y,sz-1.2,sz-1.2);}
  C.ro.textContent=`sick: ${sick}  → test positive: ${tp}\nhealthy: ${N-sick}  → false positives: ${fp}\nP(sick | positive) = ${tp}/(${tp}+${fp}) = ${(tp+fp?tp/(tp+fp)*100:0).toFixed(1)}%`;}});

V.regression=el=>{const pts=[[1,2.1],[2,2.9],[3,3.2],[4,4.8],[5,5.1],[6,5.9],[7,7.4],[8,7.8]];setup(el,{params:[{k:'m',label:'your slope',min:-1,max:2,v:0.5},{k:'b',label:'your intercept',min:-2,max:5,v:2}],readout:true,
 cap:'Try to minimise the sum of squared residuals (the vertical dashes) by hand, then compare with the least-squares line in orange.',
 draw(C){const P=plane(C,[0,9],[0,9]);P.grid(1);const{m,b}=C.v;let sse=0;pts.forEach(([x,y])=>{P.seg(x,y,x,m*x+b,C.muted,1,[3,3]);sse+=(y-m*x-b)**2;});
  const n=pts.length,sx=pts.reduce((s,p)=>s+p[0],0),sy=pts.reduce((s,p)=>s+p[1],0),sxx=pts.reduce((s,p)=>s+p[0]*p[0],0),sxy=pts.reduce((s,p)=>s+p[0]*p[1],0);const M=(n*sxy-sx*sy)/(n*sxx-sx*sx),B=(sy-M*sx)/n;let best=0;pts.forEach(([x,y])=>best+=(y-M*x-B)**2);
  P.fn(x=>M*x+B,C.warn,1.5);P.fn(x=>m*x+b,C.acc);pts.forEach(([x,y])=>P.dot(x,y,C.ink));C.ro.textContent=`your SSE = ${sse.toFixed(3)}\nbest line: y = ${M.toFixed(3)}x + ${B.toFixed(3)}   SSE = ${best.toFixed(3)}`;}});};

V.ode=el=>setup(el,{params:[{k:'k',label:'rate k',min:-1.5,max:1.5,v:-0.6},{k:'y0',label:'initial y(0)',min:-3,max:3,v:2.5},{k:'dt',label:'Euler step Δt',min:0.05,max:1.5,v:0.5}],readout:true,
 cap:"dy/dt = k·y. Short ticks: the slope field. Green: exact solution y₀e^{kt}. Orange: Euler's method, which follows the slope in straight steps.",
 draw(C){const P=plane(C,[0,8],[-4,4]);P.grid(1);const{k,y0,dt}=C.v;
  for(let t=0.25;t<8;t+=0.5)for(let y=-3.5;y<=3.5;y+=0.5){const s=k*y,L=0.18/Math.hypot(1,s);P.seg(t-L,y-L*s,t+L,y+L*s,C.line,1.2);}
  P.fn(t=>y0*Math.exp(k*t),C.acc);let t=0,y=y0;const{ctx}=C;ctx.strokeStyle=C.warn;ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(P.sx(0),P.sy(y0));while(t<8){y+=dt*k*y;t+=dt;ctx.lineTo(P.sx(t),P.sy(y));}ctx.stroke();
  C.ro.textContent=`exact y(4) = ${(y0*Math.exp(4*k)).toFixed(4)}\nEuler y(4) with Δt=${dt.toFixed(2)} ≈ ${(()=>{let yy=y0,tt=0;while(tt<4-1e-9){yy+=Math.min(dt,4-tt)*k*yy;tt+=dt;}return yy.toFixed(4)})()}`;}});

V.fourier=el=>setup(el,{params:[{k:'n',label:'number of sine terms',min:1,max:50,step:1,v:3,dp:0}],readout:true,
 cap:'A square wave built from odd sine harmonics: (4/π)[sin x + sin 3x/3 + sin 5x/5 + …]. The overshoot near the jumps (Gibbs phenomenon) never fully disappears.',
 draw(C){const P=plane(C,[-7,7],[-1.6,1.6]);P.grid(1,false);const n=C.v.n;P.fn(x=>Math.sign(Math.sin(x)),C.line,1.5);P.fn(x=>{let s=0;for(let k=0;k<n;k++){const m=2*k+1;s+=Math.sin(m*x)/m;}return 4/Math.PI*s;},C.acc);C.ro.textContent=`harmonics used: 1, 3, 5, … ${2*n-1}`;}});

V.gradient=el=>setup(el,{params:[{k:'lr',label:'learning rate η',min:0.01,max:1.05,v:0.15},{k:'x0',label:'start x',min:-3,max:3,v:-2.6},{k:'y0',label:'start y',min:-3,max:3,v:2.2}],readout:true,
 cap:'Contours of f(x, y) = x² + 3y². Each step moves against the gradient: (x, y) ← (x, y) − η∇f. Too large an η overshoots and diverges.',
 draw(C){const P=plane(C,[-3.5,3.5],[-3,3]);const{ctx}=C;ctx.lineWidth=1;ctx.strokeStyle=C.line;for(let c=0.5;c<30;c*=1.6){ctx.beginPath();for(let i=0;i<=100;i++){const t=2*Math.PI*i/100;const x=Math.sqrt(c)*Math.cos(t),y=Math.sqrt(c/3)*Math.sin(t);i?ctx.lineTo(P.sx(x),P.sy(y)):ctx.moveTo(P.sx(x),P.sy(y));}ctx.stroke();}
  const{lr,x0,y0}=C.v;let x=x0,y=y0;ctx.strokeStyle=C.acc;ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(P.sx(x),P.sy(y));let i=0;for(;i<30;i++){x-=lr*2*x;y-=lr*6*y;if(Math.abs(x)>50||Math.abs(y)>50)break;ctx.lineTo(P.sx(x),P.sy(y));}ctx.stroke();P.dot(x0,y0,C.ink);P.dot(0,0,C.warn,3);
  C.ro.textContent=`after ${i} steps: (${f2(x)}, ${f2(y)})   f = ${(x*x+3*y*y).toExponential(2)}\n${lr>1/3?'η > 1/3 → the steep y-direction oscillates and blows up':'converging'}`;}});

V.binary=el=>setup(el,{h:130,params:[{k:'n',label:'value (0–255)',min:0,max:255,step:1,v:173,dp:0}],readout:true,
 cap:'One byte = 8 bits. Each bit is worth a power of two; a filled box is a 1. Two hex digits describe exactly one byte.',
 draw(C){const{ctx,W,v}=C;const n=v.n|0;const bw=(W-40)/8;ctx.font='12px IBM Plex Mono';ctx.textAlign='center';
  for(let i=0;i<8;i++){const bit=(n>>(7-i))&1;const x=20+i*bw;ctx.fillStyle=bit?C.acc:'transparent';ctx.strokeStyle=C.line;ctx.lineWidth=1.5;ctx.beginPath();ctx.rect(x+4,30,bw-8,50);ctx.fill();ctx.stroke();
   ctx.fillStyle=bit?C.bg:C.muted;ctx.font='20px IBM Plex Mono';ctx.fillText(bit,x+bw/2,63);ctx.font='11px IBM Plex Mono';ctx.fillStyle=C.muted;ctx.fillText(String(1<<(7-i)),x+bw/2,20);}
  ctx.textAlign='left';C.ro.textContent=`decimal ${n}   binary ${n.toString(2).padStart(8,'0')}   hex 0x${n.toString(16).toUpperCase().padStart(2,'0')}   as signed int8: ${n>127?n-256:n}`;}});

V.bigo=el=>setup(el,{params:[{k:'e',label:'input size n',min:0.5,max:7,step:0.01,v:3,fmt:v=>Math.round(10**v).toLocaleString()}],readout:true,
 cap:'Operation counts for common complexity classes, both axes logarithmic. The gap between n log n and n² is why algorithm choice matters more than hardware. At 10⁹ simple operations per second, 10¹² operations take about 17 minutes.',
 draw(C){const{ctx,W,H,v}=C;const n=10**v.e;const fs=[['1',x=>1],['log n',x=>Math.max(1,Math.log2(x))],['n',x=>x],['n log n',x=>x*Math.max(1,Math.log2(x))],['n²',x=>x*x],['2ⁿ',x=>Math.pow(2,x)]];
  const cols=[C.muted,C.muted,C.ink,C.acc,C.warn,C.warn];const pad=36,R=W-pad-62;const lx=e=>pad+(e-0.5)/(7-0.5)*(R-pad),ly=y=>H-pad-Math.min(Math.log10(Math.max(y,1)),15)/15*(H-2*pad);
  ctx.strokeStyle=C.line;ctx.lineWidth=1;ctx.font='11px IBM Plex Mono';ctx.fillStyle=C.muted;for(let e=0;e<=15;e+=3){ctx.beginPath();ctx.moveTo(pad,ly(10**e));ctx.lineTo(R,ly(10**e));ctx.stroke();ctx.fillText('10^'+e,0,ly(10**e)+4);}
  for(let e=1;e<=7;e+=2){ctx.fillText('10^'+e,lx(e)-12,H-pad+16);}
  ctx.setLineDash([4,4]);ctx.beginPath();ctx.moveTo(lx(v.e),pad);ctx.lineTo(lx(v.e),H-pad);ctx.stroke();ctx.setLineDash([]);
  fs.forEach(([nm,f],i)=>{ctx.strokeStyle=cols[i];ctx.lineWidth=2;ctx.setLineDash(i===5?[6,3]:[]);ctx.beginPath();let last=0;for(let e=0.5;e<=7.001;e+=0.02){const y=f(10**e);if(Math.log10(y)>15)break;const X=lx(e),Y=ly(y);e===0.5?ctx.moveTo(X,Y):ctx.lineTo(X,Y);last=Y;}ctx.stroke();ctx.setLineDash([]);
   ctx.fillStyle=cols[i];ctx.font='12px IBM Plex Sans';const ye=Math.min(7,i===5?Math.log10(15/Math.log10(2)):i===4?7.5:7);ctx.fillText(nm,i===5?lx(Math.log10(15/Math.log10(2)))+4:R+4,i===5?pad+10:Math.max(pad+10,ly(f(10**7)))+4);});
  const fmt=y=>!isFinite(y)||y>1e300?'astronomical':y>=1e6?y.toExponential(1).replace('e+',' × 10^'):Math.round(y).toLocaleString();
  C.ro.textContent=fs.map(([nm,f])=>`${nm.padEnd(8)} ${fmt(f(n))}`).join('\n');}});

V.sort=el=>{let arr=[],steps=[],k=0,timer=null,alg='insertion';
 function gen(){arr=Array.from({length:28},()=>Math.floor(Math.random()*95)+5);steps=[];const a=arr.slice();let cmp=0;
  if(alg==='insertion'){for(let i=1;i<a.length;i++){let j=i;while(j>0){cmp++;steps.push({a:a.slice(),h:[j-1,j],cmp});if(a[j-1]>a[j]){[a[j-1],a[j]]=[a[j],a[j-1]];j--;}else break;}}}
  else{const ms=(lo,hi)=>{if(hi-lo<2)return;const mid=(lo+hi)>>1;ms(lo,mid);ms(mid,hi);const L=a.slice(lo,mid),R=a.slice(mid,hi);let i=0,j=0,t=lo;while(i<L.length&&j<R.length){cmp++;a[t++]=L[i]<=R[j]?L[i++]:R[j++];steps.push({a:a.slice(),h:[t-1],cmp});}while(i<L.length){a[t++]=L[i++];steps.push({a:a.slice(),h:[t-1],cmp});}while(j<R.length){a[t++]=R[j++];steps.push({a:a.slice(),h:[t-1],cmp});}};ms(0,a.length);}
  steps.push({a:a.slice(),h:[],cmp});k=0;}
 const bar=document.createElement('div');bar.style.cssText='display:flex;gap:8px;margin-bottom:10px;flex-wrap:wrap';
 const mk=(t,f)=>{const b=document.createElement('button');b.type='button';b.textContent=t;b.style.cssText='font:inherit;border:1px solid var(--line);background:var(--bg);color:var(--ink);border-radius:6px;padding:4px 10px;cursor:pointer';b.onclick=f;bar.appendChild(b);return b;};
 el.appendChild(bar);
 const C=setup(el,{h:200,readout:true,cap:'Insertion sort compares neighbours and shifts: about n²/4 comparisons. Merge sort splits in halves and merges: about n log₂ n. Both shown on the same 28 random values.',
  draw(C){const{ctx,W,H}=C;const s=steps[Math.min(k,steps.length-1)]||{a:arr,h:[],cmp:0};const bw=(W-20)/s.a.length;
   s.a.forEach((v,i)=>{ctx.fillStyle=s.h.includes(i)?C.warn:C.acc;ctx.fillRect(10+i*bw+1,H-10-v*1.8,bw-2,v*1.8);});
   C.ro.textContent=`${alg} sort   step ${Math.min(k,steps.length-1)}/${steps.length-1}   comparisons so far: ${s.cmp}`;}});
 const play=()=>{clearInterval(timer);timer=setInterval(()=>{k++;C.redraw();if(k>=steps.length-1)clearInterval(timer);},40);};
 mk('Insertion sort',()=>{alg='insertion';gen();C.redraw();play();});mk('Merge sort',()=>{alg='merge';gen();C.redraw();play();});mk('Pause',()=>clearInterval(timer));
 gen();C.redraw();};

V.projectile=el=>setup(el,{params:[{k:'v',label:'launch speed (m/s)',min:5,max:40,v:20,dp:1},{k:'a',label:'angle (°)',min:5,max:85,step:1,v:45,dp:0},{k:'d',label:'air drag',min:0,max:0.05,step:0.001,v:0,dp:3}],readout:true,
 cap:'Without drag the path is a parabola and 45° goes farthest. Add drag and the path becomes lopsided and the best angle drops.',
 draw(C){const P=plane(C,[0,90],[0,45],30);P.grid(10);const{v,a,d}=C.v;const g=9.81;let x=0,y=0,vx=v*Math.cos(a*Math.PI/180),vy=v*Math.sin(a*Math.PI/180),t=0,ymax=0;const dt=0.005;const{ctx}=C;
  ctx.strokeStyle=C.acc;ctx.lineWidth=2.2;ctx.beginPath();ctx.moveTo(P.sx(0),P.sy(0));while(y>=0&&t<20){const sp=Math.hypot(vx,vy);vx-=d*sp*vx*dt;vy-=(g+d*sp*vy)*dt;x+=vx*dt;y+=vy*dt;t+=dt;ymax=Math.max(ymax,y);ctx.lineTo(P.sx(x),P.sy(Math.max(y,0)));}ctx.stroke();
  if(d===0){const R=v*v*Math.sin(2*a*Math.PI/180)/g;C.ro.textContent=`range ${x.toFixed(1)} m (formula v²sin2θ/g = ${R.toFixed(1)} m)   max height ${ymax.toFixed(1)} m   flight time ${t.toFixed(2)} s`;}
  else C.ro.textContent=`range ${x.toFixed(1)} m   max height ${ymax.toFixed(1)} m   flight time ${t.toFixed(2)} s (with drag, solved numerically)`;}});

V.oscillator=el=>setup(el,{params:[{k:'w',label:'natural frequency ω₀',min:0.5,max:4,v:2},{k:'z',label:'damping ratio ζ',min:0,max:2,v:0.15},{k:'F',label:'driving amplitude',min:0,max:3,v:0},{k:'wd',label:'driving frequency ω',min:0.2,max:5,v:2}],readout:true,
 cap:'x″ + 2ζω₀x′ + ω₀²x = F cos(ωt), starting at x = 1. ζ < 1 oscillates, ζ = 1 is critically damped, ζ > 1 creeps back. Drive near ω₀ with light damping to see resonance build up.',
 draw(C){const P=plane(C,[0,30],[-4,4]);P.grid(5,false);P.seg(0,0,30,0,C.muted,1);const{w,z,F,wd}=C.v;let x=1,v=0,t=0;const dt=0.005;const{ctx}=C;ctx.strokeStyle=C.acc;ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(P.sx(0),P.sy(1));let amp=0;
  while(t<30){const acc=F*Math.cos(wd*t)-2*z*w*v-w*w*x;v+=acc*dt;x+=v*dt;t+=dt;ctx.lineTo(P.sx(t),P.sy(Math.max(-5,Math.min(5,x))));if(t>25)amp=Math.max(amp,Math.abs(x));}ctx.stroke();
  const ss=F/Math.sqrt((w*w-wd*wd)**2+(2*z*w*wd)**2);C.ro.textContent=`${z<1?'underdamped':z===1?'critically damped':'overdamped'}${F>0?`   steady-state amplitude F/√((ω₀²−ω²)² + (2ζω₀ω)²) = ${ss.toFixed(2)}`:''}`;}});

V.orbit=el=>setup(el,{h:380,params:[{k:'v',label:'launch speed (× circular)',min:0.4,max:1.5,v:1.15}],readout:true,
 cap:'A body launched sideways from distance 1 around a star (orange). At exactly circular speed the orbit is a circle; faster gives an ellipse; √2 × circular speed escapes.',
 draw(C){const P=plane(C,[-6,3],[-3.5,3.5],20);const{ctx}=C;const GM=1;let x=1,y=0,vx=0,vy=C.v.v;const dt=0.002;ctx.strokeStyle=C.acc;ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(P.sx(x),P.sy(y));let rmax=1,rmin=1,steps=0;
  for(;steps<60000;steps++){const r=Math.hypot(x,y);const ax=-GM*x/r**3,ay=-GM*y/r**3;vx+=ax*dt;vy+=ay*dt;x+=vx*dt;y+=vy*dt;rmax=Math.max(rmax,r);rmin=Math.min(rmin,r);ctx.lineTo(P.sx(x),P.sy(y));if(r>12||r<0.05)break;}ctx.stroke();
  P.dot(0,0,C.warn,7);P.dot(1,0,C.ink,4);const E=0.5*C.v.v**2-1;C.ro.textContent=`specific energy E = v²/2 − GM/r = ${E.toFixed(3)} → ${E<-1e-9?`bound (ellipse), perihelion ${rmin.toFixed(2)}, aphelion ${rmax.toFixed(2)}, eccentricity ${((rmax-rmin)/(rmax+rmin)).toFixed(2)}`:'unbound (escapes)'}`;}});

V.standing=el=>{let t0=performance.now();const C=setup(el,{h:240,params:[{k:'n',label:'harmonic n',min:1,max:6,step:1,v:2,dp:0},{k:'mode',label:'view',min:0,max:1,step:1,v:0,fmt:v=>v?'two travelling waves':'standing wave'}],readout:true,
 cap:'A string fixed at both ends can only vibrate in whole numbers of half-wavelengths: λₙ = 2L/n, fₙ = n·v/2L. A standing wave is two equal waves travelling in opposite directions.',
 draw(C){const P=plane(C,[0,1],[-2.2,2.2],20);const{n,mode}=C.v;const t=(performance.now()-t0)/1000;const k=n*Math.PI,w=2*n;
  if(mode){P.fn(x=>Math.sin(k*x-w*t),C.line,1.5);P.fn(x=>Math.sin(k*x+w*t),C.line,1.5);}
  P.fn(x=>2*Math.sin(k*x)*Math.cos(w*t),C.acc,2.5);for(let i=0;i<=n;i++)P.dot(i/n,0,C.warn,4);C.ro.textContent=`nodes: ${n+1}   wavelength = 2L/${n}   frequency = ${n} × fundamental`;}});
 (function loop(){if(!document.body.contains(el))return;C.redraw();requestAnimationFrame(loop);})();};

V.doubleslit=el=>setup(el,{params:[{k:'d',label:'slit separation d (µm)',min:5,max:60,v:20},{k:'lam',label:'wavelength λ (nm)',min:400,max:700,step:1,v:550,dp:0},{k:'a',label:'slit width a (µm)',min:1,max:10,v:3}],readout:true,
 cap:'Intensity on a screen 1 m away. Bright fringes where the path difference d·sinθ is a whole number of wavelengths; the single-slit envelope (from the slit width) modulates them.',
 draw(C){const{d,lam,a}=C.v;const L=1,l=lam*1e-9,D=d*1e-6,A=a*1e-6;const xr=[-0.12,0.12];const P=plane(C,xr,[-0.05,1.1],24);P.seg(xr[0],0,xr[1],0,C.muted,1);P.seg(0,0,0,1.05,C.line,1,[3,3]);
  const I=x=>{const th=Math.atan(x/L);const b=Math.PI*A*Math.sin(th)/l,g=Math.PI*D*Math.sin(th)/l;const s=Math.abs(b)<1e-9?1:Math.sin(b)/b;return s*s*Math.cos(g)**2;};
  const hue=Math.round(270-(lam-400)/300*270);P.fn(x=>{const th=Math.atan(x/L);const b=Math.PI*A*Math.sin(th)/l;return Math.abs(b)<1e-9?1:(Math.sin(b)/b)**2},C.line,1.5);P.fn(I,`hsl(${hue},75%,45%)`,2);
  C.ro.textContent=`fringe spacing Δy = λL/d = ${(l*L/D*1000).toFixed(2)} mm   central envelope width 2λL/a = ${(2*l*L/A*1000).toFixed(1)} mm   (screen axis in metres)`;}});

V.pbox=el=>setup(el,{params:[{k:'n',label:'quantum number n',min:1,max:6,step:1,v:1,dp:0},{k:'sh',label:'show',min:0,max:1,step:1,v:0,fmt:v=>v?'probability |ψ|²':'wavefunction ψ'}],readout:true,
 cap:'A particle trapped in a box of width L. Only standing waves fit, so energy is quantised: Eₙ = n²h²/8mL². The lowest energy is not zero (zero-point energy). Probability density |ψ|² has n humps.',
 draw(C){const P=plane(C,[-0.1,1.1],[-1.6,2.3],20);const{ctx}=C;ctx.fillStyle=C.line;ctx.fillRect(P.sx(-0.1),P.sy(2.3),P.sx(0)-P.sx(-0.1),P.sy(-1.6)-P.sy(2.3));ctx.fillRect(P.sx(1),P.sy(2.3),P.sx(1.1)-P.sx(1),P.sy(-1.6)-P.sy(2.3));
  const{n,sh}=C.v;P.seg(0,0,1,0,C.muted,1);const f=x=>Math.SQRT2*Math.sin(n*Math.PI*x);P.fn(sh?(x=>f(x)**2):f,C.acc,2.4,0,1);
  C.ro.textContent=`E_${n} = ${n*n} × E₁   (for an electron in a 1 nm box, E₁ ≈ 0.376 eV, so E_${n} ≈ ${(0.376*n*n).toFixed(2)} eV)\nnodes inside the box: ${n-1}`;}});

V.maxwell=el=>setup(el,{params:[{k:'T',label:'temperature (K)',min:50,max:1500,step:10,v:300,dp:0},{k:'m',label:'molar mass (g/mol)',min:2,max:130,step:1,v:28,dp:0}],readout:true,
 cap:'Maxwell–Boltzmann speed distribution for an ideal gas. Hotter or lighter gases have faster, broader speed spreads. Faint curve: N₂ at 300 K for comparison.',
 draw(C){const R=8.314;const f=(v,T,M)=>{const m=M/1000;const a=m/(2*R*T);return 4*Math.PI*(a/Math.PI)**1.5*v*v*Math.exp(-a*v*v);};const{T,m}=C.v;const peak=Math.max(f(Math.sqrt(2*R*T/(m/1000)),T,m),f(Math.sqrt(2*R*300/0.028),300,28));
  const P=plane(C,[0,3000],[0,peak*1.15],30);P.grid(500,false);C.ctx.fillStyle=C.muted;C.ctx.font='11px IBM Plex Mono';[0,1000,2000,3000].forEach(x=>C.ctx.fillText(x+' m/s',P.sx(x)-16,C.H-8));
  P.fn(v=>f(v,300,28),C.line,1.5);P.fn(v=>f(v,T,m),C.acc,2.4);const M=m/1000;C.ro.textContent=`most probable √(2RT/M) = ${Math.sqrt(2*R*T/M).toFixed(0)} m/s   mean √(8RT/πM) = ${Math.sqrt(8*R*T/(Math.PI*M)).toFixed(0)} m/s   rms √(3RT/M) = ${Math.sqrt(3*R*T/M).toFixed(0)} m/s`;}});

V.rc=el=>setup(el,{params:[{k:'R',label:'resistance R (kΩ)',min:1,max:100,step:1,v:10,dp:0},{k:'Cc',label:'capacitance C (µF)',min:1,max:100,step:1,v:47,dp:0}],readout:true,
 cap:'Capacitor charging through a resistor from a 5 V supply: V(t) = 5(1 − e^(−t/RC)). After one time constant τ = RC it reaches 63%; after 5τ it is effectively full.',
 draw(C){const{R,Cc}=C.v;const tau=R*1e3*Cc*1e-6;const P=plane(C,[0,10],[0,5.6],30);P.grid(1,false);P.fn(t=>5*(1-Math.exp(-t/tau)),C.acc,2.4);P.fn(t=>5*Math.exp(-t/tau),C.line,1.5);P.seg(tau,0,tau,5*(1-Math.exp(-1)),C.warn,1.2,[4,4]);if(tau<=10)P.dot(tau,5*(1-Math.exp(-1)),C.warn);
  C.ctx.fillStyle=C.muted;C.ctx.font='11px IBM Plex Mono';C.ctx.fillText('time (s) →',C.W-90,C.H-8);C.ro.textContent=`τ = RC = ${tau.toFixed(3)} s   V(τ) = 3.16 V   capacitor current (faint) decays the same way`;}});

V.gamma=el=>setup(el,{params:[{k:'b',label:'speed v/c',min:0,max:0.999,step:0.001,v:0.8,dp:3}],readout:true,
 cap:'The Lorentz factor γ = 1/√(1 − v²/c²). Moving clocks run slow by γ and moving lengths contract by γ. Effects are tiny at everyday speeds and explode near c.',
 draw(C){const P=plane(C,[0,1],[0,10],30);P.grid(0.1,false);P.fn(b=>1/Math.sqrt(1-b*b),C.acc,2.4,0,0.9995);const{b}=C.v;const g=1/Math.sqrt(1-b*b);P.dot(b,Math.min(g,10),C.warn);
  C.ro.textContent=`γ = ${g.toFixed(4)}\n1 hour on the moving clock = ${(g*60).toFixed(1)} min for you\na 100 m ship appears ${(100/g).toFixed(1)} m long`;}});

V.titration=el=>setup(el,{params:[{k:'pKa',label:'acid pKa (14 = strong)',min:2,max:14,step:0.1,v:4.76,dp:1,fmt:v=>v>=13.9?'strong':v.toFixed(2)},{k:'Ca',label:'acid conc. (M)',min:0.01,max:0.2,step:0.01,v:0.1}],readout:true,
 cap:'25 mL of acid titrated with 0.1 M NaOH. For a weak acid, the flat buffer region is centred on pH = pKa at half-equivalence; the equivalence point is above pH 7.',
 draw(C){const{pKa,Ca}=C.v;const strong=pKa>=13.9;const Va=25,Cb=0.1,Ka=strong?1e6:10**-pKa,Kw=1e-14;const Veq=Ca*Va/Cb;
  const pH=Vb=>{const V=Va+Vb,Na=Cb*Vb/V,CA=Ca*Va/V;let lo=0,hi=14;for(let i=0;i<60;i++){const m=(lo+hi)/2,h=10**-m;const f=h+Na-Kw/h-CA*Ka/(Ka+h);f>0?lo=m:hi=m;}return (lo+hi)/2;};
  const xm=Math.max(50,Veq*2);const P=plane(C,[0,xm],[0,14],30);P.grid(Math.max(5,Math.round(xm/10/5)*5),true);P.fn(pH,C.acc,2.4,0,xm);P.dot(Veq,pH(Veq),C.warn);if(!strong){P.dot(Veq/2,pH(Veq/2),C.ink);}
  C.ctx.fillStyle=C.muted;C.ctx.font='11px IBM Plex Mono';C.ctx.fillText('mL NaOH →',C.W-80,C.H-6);C.ro.textContent=`equivalence at ${Veq.toFixed(1)} mL, pH ${pH(Veq).toFixed(2)}${strong?'':`   half-equivalence pH ${pH(Veq/2).toFixed(2)} ≈ pKa`}   initial pH ${pH(0).toFixed(2)}`;}});

V.kinetics=el=>setup(el,{params:[{k:'k1',label:'k₁ (A → B)',min:0.05,max:2,v:0.6},{k:'k2',label:'k₂ (B → C)',min:0.05,max:2,v:0.2}],readout:true,
 cap:'Consecutive first-order reactions A → B → C, starting with pure A. The intermediate B rises then falls; its peak time and height depend on the two rate constants.',
 draw(C){const{k1,k2}=C.v;const P=plane(C,[0,15],[0,1.05],30);P.grid(1,false);const A=t=>Math.exp(-k1*t),B=t=>Math.abs(k1-k2)<1e-6?k1*t*Math.exp(-k1*t):k1/(k2-k1)*(Math.exp(-k1*t)-Math.exp(-k2*t));
  P.fn(A,C.ink);P.fn(B,C.acc,2.6);P.fn(t=>1-A(t)-B(t),C.warn);P.text('A',1,A(1),C.ink);P.text('C',13,1-A(13)-B(13),C.warn,0,-8);const tm=Math.abs(k1-k2)<1e-6?1/k1:Math.log(k1/k2)/(k1-k2);P.dot(tm,B(tm),C.acc);P.text('B',tm,B(tm),C.acc);
  C.ro.textContent=`A half-life = ln2/k₁ = ${(Math.log(2)/k1).toFixed(2)}   B peaks at t = ln(k₁/k₂)/(k₁ − k₂) = ${tm.toFixed(2)} with [B] = ${B(tm).toFixed(3)}`;}});

V.arrhenius=el=>setup(el,{params:[{k:'Ea',label:'activation energy Eₐ (kJ/mol)',min:10,max:150,step:1,v:50,dp:0},{k:'T',label:'temperature (°C)',min:0,max:100,step:1,v:25,dp:0}],readout:true,
 cap:'Energy distribution of molecules (Boltzmann). Only the shaded tail has enough energy to react. Warming slightly enlarges the tail a lot, so rates rise steeply with temperature.',
 draw(C){const{Ea,T}=C.v;const R=8.314e-3,TK=T+273.15;const P=plane(C,[0,40],[0,1.05],28);const f=E=>Math.sqrt(E/(R*TK))*Math.exp(-E/(R*TK));const mx=f(R*TK/2);const g=E=>f(E)/mx;
  const Es=Ea/4;const{ctx}=C;ctx.fillStyle=C.warn;ctx.globalAlpha=.3;ctx.beginPath();ctx.moveTo(P.sx(Es),P.sy(0));for(let E=Es;E<=40;E+=0.1)ctx.lineTo(P.sx(E),P.sy(g(E)));ctx.lineTo(P.sx(40),P.sy(0));ctx.fill();ctx.globalAlpha=1;
  P.fn(g,C.acc,2.4);P.seg(Es,0,Es,1,C.warn,1.5,[4,4]);P.text('Eₐ (scaled)',Es,0.95,C.warn);P.seg(0,0,40,0,C.muted,1);
  const k=T2=>Math.exp(-Ea/(R*(T2+273.15)));C.ro.textContent=`rate ratio k(T + 10 °C)/k(T) = ${(k(T+10)/k(T)).toFixed(2)}   fraction above Eₐ ∝ e^(−Eₐ/RT) = ${k(T).toExponential(2)}`;}});

V.michaelis=el=>setup(el,{params:[{k:'Km',label:'Kₘ (mM)',min:0.2,max:10,v:2},{k:'I',label:'inhibitor [I]/Kᵢ',min:0,max:5,v:0},{k:'type',label:'inhibition type',min:0,max:2,step:1,v:0,fmt:v=>['competitive','non-competitive','uncompetitive'][v]}],readout:true,
 cap:'Michaelis–Menten kinetics, Vmax = 1. Faint curve: no inhibitor. Competitive inhibitors raise the apparent Kₘ (overcome by more substrate); non-competitive lower Vmax; uncompetitive lower both.',
 draw(C){const{Km,I,type}=C.v;const a=1+I;const P=plane(C,[0,30],[0,1.1],30);P.grid(5,false);P.seg(0,1,30,1,C.line,1,[4,4]);
  const base=s=>s/(Km+s);let Vm=1,K=Km;if(type===0)K=Km*a;else if(type===1)Vm=1/a;else{Vm=1/a;K=Km/a;}const f=s=>Vm*s/(K+s);
  P.fn(base,C.line,1.6);P.fn(f,C.acc,2.4);P.dot(K,Vm/2,C.warn);P.seg(K,0,K,Vm/2,C.warn,1,[3,3]);C.ctx.fillStyle=C.muted;C.ctx.font='11px IBM Plex Mono';C.ctx.fillText('[S] (mM) →',C.W-84,C.H-6);
  C.ro.textContent=`apparent Vmax = ${Vm.toFixed(2)}   apparent Kₘ = ${K.toFixed(2)} mM   v at [S] = 5 mM: ${f(5).toFixed(3)} (vs ${base(5).toFixed(3)} uninhibited)`;}});

V.drift=el=>{let seed=1;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647;};
 const C=setup(el,{params:[{k:'N',label:'population size N',min:10,max:1000,step:10,v:50,dp:0},{k:'s',label:'selection advantage s',min:-0.05,max:0.1,step:0.005,v:0,dp:3},{k:'seed',label:'random seed',min:1,max:50,step:1,v:7,dp:0}],readout:true,
 cap:'Ten replicate populations, each starting with an allele at 50%. Each generation, 2N gene copies are drawn at random (Wright–Fisher model). Small populations drift to fixation or loss quickly, even with no selection.',
 draw(C){const{N,s}=C.v;const G=200;const P=plane(C,[0,G],[0,1],28);P.grid(50,false);let fixed=0,lost=0;const cols=[C.acc,C.warn,C.ink,C.muted];
  for(let r=0;r<10;r++){seed=C.v.seed*1000+r*7919+1;let p=0.5;C.ctx.strokeStyle=cols[r%4];C.ctx.lineWidth=1.4;C.ctx.beginPath();C.ctx.moveTo(P.sx(0),P.sy(p));
   for(let g=1;g<=G;g++){const pp=p*(1+s)/(1+s*p);let k=0;const n2=2*N;if(n2<=400){for(let i=0;i<n2;i++)if(rnd()<pp)k++;}else{const m=n2*pp,sd=Math.sqrt(n2*pp*(1-pp));let z=Math.sqrt(-2*Math.log(rnd()+1e-12))*Math.cos(2*Math.PI*rnd());k=Math.round(Math.min(n2,Math.max(0,m+sd*z)));}p=k/n2;C.ctx.lineTo(P.sx(g),P.sy(p));if(p===0||p===1){C.ctx.lineTo(P.sx(G),P.sy(p));break;}}
   C.ctx.stroke();if(p===1)fixed++;if(p===0)lost++;}
  C.ro.textContent=`after ${G} generations: ${fixed} fixed, ${lost} lost, ${10-fixed-lost} still polymorphic   (expected time to fixation by drift alone ≈ 4N = ${4*N} generations)`;}});};

V.pk=el=>setup(el,{params:[{k:'t12',label:'half-life (h)',min:1,max:24,step:0.5,v:6,dp:1},{k:'tau',label:'dosing interval (h)',min:2,max:24,step:1,v:8,dp:0},{k:'D',label:'dose (mg)',min:50,max:1000,step:50,v:500,dp:0}],readout:true,
 cap:'Repeated oral doses in a one-compartment model (Vd = 50 L, absorption half-life 30 min). Shaded band: an example therapeutic window of 5–15 mg/L. Steady state is reached after about 4–5 half-lives.',
 draw(C){const{t12,tau,D}=C.v;const k=Math.log(2)/t12,ka=Math.log(2)/0.5,Vd=50;const T=96;const conc=t=>{let c=0;for(let n=0;n*tau<=t;n++){const tt=t-n*tau;c+=D/Vd*ka/(ka-k)*(Math.exp(-k*tt)-Math.exp(-ka*tt));}return c;};
  let mx=0;for(let t=0;t<=T;t+=0.25)mx=Math.max(mx,conc(t));const P=plane(C,[0,T],[0,Math.max(20,mx*1.1)],30);P.grid(12,true);const{ctx}=C;ctx.fillStyle=C.acc;ctx.globalAlpha=.12;ctx.fillRect(P.sx(0),P.sy(15),P.sx(T)-P.sx(0),P.sy(5)-P.sy(15));ctx.globalAlpha=1;
  P.fn(conc,C.acc,2.2,0,T);let cmin=1e9,cmax=0;for(let t=T-tau;t<=T;t+=0.1){const c=conc(t);cmin=Math.min(cmin,c);cmax=Math.max(cmax,c);}ctx.fillStyle=C.muted;ctx.font='11px IBM Plex Mono';ctx.fillText('hours →',C.W-60,C.H-6);
  C.ro.textContent=`steady state: trough ≈ ${cmin.toFixed(1)} mg/L, peak ≈ ${cmax.toFixed(1)} mg/L   accumulation factor 1/(1 − e^(−kτ)) = ${(1/(1-Math.exp(-k*tau))).toFixed(2)}`;}});

const erf=x=>{const s=Math.sign(x);x=Math.abs(x);const t=1/(1+0.3275911*x);const y=1-(((((1.061405429*t-1.453152027)*t)+1.421413741)*t-0.284496736)*t+0.254829592)*t*Math.exp(-x*x);return s*y;};
const Phi=x=>0.5*(1+erf(x/Math.SQRT2));
const rng=s=>()=>{s=(s*16807)%2147483647;return s/2147483647;};
const gauss=r=>Math.sqrt(-2*Math.log(r()+1e-12))*Math.cos(2*Math.PI*r());

V.roc=el=>setup(el,{w:720,h:320,params:[{k:'d',label:'separation between groups (in SDs)',min:0,max:4,v:2},{k:'t',label:'decision threshold',min:-3,max:6,v:1}],readout:true,
 cap:'Left: test values in healthy (grey) and diseased (green) people; everything right of the threshold is called positive. Right: the ROC curve traced by moving the threshold; the dot is your current threshold.',
 draw(C){const{d,t}=C.v;const{ctx,W}=C;const pdf=(x,m)=>Math.exp(-((x-m)**2)/2)/Math.sqrt(2*Math.PI);
  const L={...C,W:W/2};const P=plane(L,[-4,7],[0,0.45],24);P.seg(-4,0,7,0,C.muted,1);ctx.fillStyle=C.warn;ctx.globalAlpha=.18;ctx.beginPath();ctx.moveTo(P.sx(t),P.sy(0));for(let x=t;x<=7;x+=0.05)ctx.lineTo(P.sx(x),P.sy(pdf(x,0)));ctx.lineTo(P.sx(7),P.sy(0));ctx.fill();ctx.globalAlpha=1;
  P.fn(x=>pdf(x,0),C.muted,2);P.fn(x=>pdf(x,d),C.acc,2.2);P.seg(t,0,t,0.44,C.ink,1.5,[4,3]);
  ctx.save();ctx.translate(W/2,0);const R=plane(L,[0,1],[0,1],28);R.grid(0.25,true);R.seg(0,0,1,1,C.line,1,[4,4]);R.fn(f=>{const th=-Math.SQRT2*0+ (()=>{let lo=-10,hi=10;for(let i=0;i<50;i++){const m=(lo+hi)/2;(1-Phi(m))>f?lo=m:hi=m;}return (lo+hi)/2;})();return 1-Phi(th-d);},C.acc,2.2,0.0005,0.9995);
  const se=1-Phi(t-d),sp=Phi(t);R.dot(1-sp,se,C.warn,5);ctx.fillStyle=C.muted;ctx.font='11px IBM Plex Sans';ctx.fillText('false positive rate →',W/2-150,C.H-6);ctx.restore();
  C.ro.textContent=`sensitivity ${(se*100).toFixed(1)}%   specificity ${(sp*100).toFixed(1)}%   AUC = Φ(d/√2) = ${Phi(d/Math.SQRT2).toFixed(3)}`;}});

V.activation=el=>setup(el,{params:[{k:'f',label:'function',min:0,max:3,step:1,v:2,fmt:v=>['sigmoid','tanh','ReLU','GELU'][v]}],readout:true,
 cap:'Solid: the activation function. Dashed: its derivative, which scales the gradient flowing backward. Where the derivative is near zero, learning through that unit stalls (saturation).',
 draw(C){const P=plane(C,[-5,5],[-1.5,2.5]);P.grid(1);const s=x=>1/(1+Math.exp(-x));const fs=[[s,x=>s(x)*(1-s(x))],[Math.tanh,x=>1-Math.tanh(x)**2],[x=>Math.max(0,x),x=>x>0?1:0],[x=>x*Phi(x),x=>Phi(x)+x*Math.exp(-x*x/2)/Math.sqrt(2*Math.PI)]];const[f,df]=fs[C.v.f];
  P.fn(f,C.acc,2.6);C.ctx.setLineDash([6,4]);P.fn(df,C.warn,2);C.ctx.setLineDash([]);C.ro.textContent=`max derivative ≈ ${Math.max(...Array.from({length:201},(_,i)=>df(-5+i*0.05))).toFixed(3)}   f(−4) = ${f(-4).toFixed(3)}, f'(−4) = ${df(-4).toFixed(4)}`;}});

V.overfit=el=>{const r=rng(11);const tr=Array.from({length:12},(_,i)=>{const x=-1+2*i/11+0.04*(r()-0.5);return[x,Math.sin(Math.PI*x)+0.25*gauss(r)];});const te=Array.from({length:60},()=>{const x=2*r()-1;return[x,Math.sin(Math.PI*x)+0.25*gauss(r)];});
 const fit=(d,lam)=>{const n=d+1,A=Array.from({length:n},()=>Array(n+1).fill(0));tr.forEach(([x,y])=>{for(let i=0;i<n;i++){for(let j=0;j<n;j++)A[i][j]+=x**(i+j);A[i][n]+=y*x**i;}});for(let i=0;i<n;i++)A[i][i]+=lam;
  for(let c=0;c<n;c++){let p=c;for(let k=c+1;k<n;k++)if(Math.abs(A[k][c])>Math.abs(A[p][c]))p=k;[A[c],A[p]]=[A[p],A[c]];for(let k=0;k<n;k++){if(k===c)continue;const f=A[k][c]/A[c][c];for(let j=c;j<=n;j++)A[k][j]-=f*A[c][j];}}return A.map((row,i)=>row[n]/row[i]);};
 setup(el,{params:[{k:'d',label:'polynomial degree',min:0,max:11,step:1,v:3,dp:0},{k:'l',label:'ridge penalty log₁₀ λ',min:-8,max:1,step:0.5,v:-8,dp:1}],readout:true,
  cap:'12 noisy training points (dark) from a sine curve (faint). Low degree underfits; high degree passes through every training point but swings wildly between them, so test error (on 60 fresh points) rises. Ridge regularisation tames it.',
  draw(C){const{d,l}=C.v;const w=fit(d,10**l);const p=x=>w.reduce((s,c,i)=>s+c*x**i,0);const P=plane(C,[-1.05,1.05],[-2,2]);P.grid(0.5,false);P.fn(x=>Math.sin(Math.PI*x),C.line,1.5);P.fn(p,C.acc,2.4);te.forEach(([x,y])=>P.dot(x,y,C.line,2.5));tr.forEach(([x,y])=>P.dot(x,y,C.ink,4));
   const mse=s=>s.reduce((a,[x,y])=>a+(p(x)-y)**2,0)/s.length;C.ro.textContent=`training MSE ${mse(tr).toFixed(4)}   test MSE ${mse(te).toFixed(4)}   (noise floor ≈ 0.0625)`;}});};

V.kmeans=el=>{const r=rng(5);const cs=[[-1.5,-0.8],[1.4,-0.6],[0.1,1.4]];const pts=[];cs.forEach(([a,b])=>{for(let i=0;i<25;i++)pts.push([a+0.55*gauss(r),b+0.55*gauss(r)]);});
 setup(el,{params:[{k:'k',label:'number of clusters k',min:1,max:6,step:1,v:3,dp:0},{k:'it',label:'iterations',min:0,max:10,step:1,v:0,dp:0}],readout:true,
  cap:'k-means: start from spread-out centres, then repeat two steps: assign each point to its nearest centre, move each centre to the mean of its points. Step the iterations slider to watch it converge. The within-cluster sum of squares (inertia) always falls as k grows, so it cannot choose k by itself.',
  draw(C){const{k,it}=C.v;let cen=[pts[0]];while(cen.length<k){let best=null,bd=-1;pts.forEach(p=>{const dd=Math.min(...cen.map(c=>(p[0]-c[0])**2+(p[1]-c[1])**2));if(dd>bd){bd=dd;best=p;}});cen.push(best);}cen=cen.map(c=>c.slice());
   const assign=()=>pts.map(p=>{let b=0,bd=1e9;cen.forEach((c,i)=>{const dd=(p[0]-c[0])**2+(p[1]-c[1])**2;if(dd<bd){bd=dd;b=i;}});return b;});let a=assign();
   for(let s=0;s<it;s++){cen=cen.map((c,i)=>{const m=pts.filter((_,j)=>a[j]===i);return m.length?[m.reduce((s,p)=>s+p[0],0)/m.length,m.reduce((s,p)=>s+p[1],0)/m.length]:c;});a=assign();}
   const P=plane(C,[-3.5,3.5],[-2.6,3],20);const col=i=>`hsl(${(i*360/k+160)%360},55%,45%)`;pts.forEach((p,j)=>P.dot(p[0],p[1],col(a[j]),3.5));cen.forEach((c,i)=>{P.dot(c[0],c[1],C.ink,8);P.dot(c[0],c[1],col(i),5);});
   const iner=pts.reduce((s,p,j)=>s+(p[0]-cen[a[j]][0])**2+(p[1]-cen[a[j]][1])**2,0);C.ro.textContent=`inertia (within-cluster sum of squares) = ${iner.toFixed(1)}   true number of groups in this data: 3`;}});};

V.softmax=el=>{const lab=['cat','dog','fox','car','tree'],z=[3,1.5,1,0.2,-1];setup(el,{h:240,params:[{k:'T',label:'temperature T',min:0.1,max:5,v:1}],readout:true,
 cap:'Softmax turns scores (logits) into probabilities: pᵢ = e^(zᵢ/T) / Σ e^(zⱼ/T). Low temperature concentrates probability on the top choice; high temperature flattens it. Language models sample next tokens this way.',
 draw(C){const{T}=C.v;const{ctx,W,H}=C;const e=z.map(v=>Math.exp(v/T)),s=e.reduce((a,b)=>a+b,0),p=e.map(v=>v/s);const bw=(W-60)/5;ctx.font='12px IBM Plex Sans';
  p.forEach((v,i)=>{const h=v*(H-60);ctx.fillStyle=i===0?C.acc:C.muted;ctx.fillRect(40+i*bw+8,H-30-h,bw-16,h);ctx.fillStyle=C.ink;ctx.fillText(lab[i],40+i*bw+bw/2-12,H-12);ctx.fillText((v*100).toFixed(1)+'%',40+i*bw+bw/2-16,H-36-h);});
  const Hn=-p.reduce((a,v)=>a+v*Math.log2(v),0);C.ro.textContent=`logits ${z.join(', ')}   entropy of the distribution ${Hn.toFixed(2)} bits (max ${Math.log2(5).toFixed(2)})`;}});};

V.pid=el=>setup(el,{params:[{k:'kp',label:'Kp (proportional)',min:0,max:20,v:4},{k:'ki',label:'Ki (integral)',min:0,max:10,v:1},{k:'kd',label:'Kd (derivative)',min:0,max:8,v:1}],readout:true,
 cap:'PID control of a mass on a damped spring (m = 1, c = 0.5, k = 1) asked to move to position 1 (dashed). P alone leaves a steady-state error, I removes it but adds overshoot, D adds damping.',
 draw(C){const{kp,ki,kd}=C.v;const P=plane(C,[0,20],[-0.2,2],30);P.grid(2,true);P.seg(0,1,20,1,C.muted,1.2,[5,4]);let x=0,v=0,I=0,t=0;const dt=0.005;const{ctx}=C;ctx.strokeStyle=C.acc;ctx.lineWidth=2.4;ctx.beginPath();ctx.moveTo(P.sx(0),P.sy(0));let mx=0,settle=0;
  while(t<20){const e=1-x;I+=e*dt;const u=kp*e+ki*I-kd*v;const a=u-0.5*v-x;v+=a*dt;x+=v*dt;t+=dt;mx=Math.max(mx,x);if(Math.abs(x-1)>0.02)settle=t;ctx.lineTo(P.sx(t),P.sy(Math.max(-0.2,Math.min(2,x))));}ctx.stroke();
  C.ro.textContent=`overshoot ${Math.max(0,(mx-1)*100).toFixed(1)}%   2% settling time ${settle>=19.99?'not settled':settle.toFixed(2)+' s'}   final error ${(1-x).toFixed(3)}`;}});

V.lowpass=el=>{const r=rng(3);const fs=200,N=400;const xs=Array.from({length:N},(_,i)=>{const t=i/fs;return Math.sin(2*Math.PI*1*t)+0.4*Math.sin(2*Math.PI*25*t)+0.2*gauss(r);});
 setup(el,{params:[{k:'fc',label:'cutoff frequency (Hz)',min:0.5,max:60,step:0.5,v:5,dp:1}],readout:true,
  cap:'A 1 Hz signal plus a 25 Hz interference tone and random noise, sampled at 200 Hz (faint). A first-order low-pass filter (green) removes content above the cutoff, at the cost of delay and some attenuation of the signal itself.',
  draw(C){const{fc}=C.v;const P=plane(C,[0,2],[-2,2],24);P.grid(0.25,false);const RC=1/(2*Math.PI*fc),dt=1/fs,al=dt/(RC+dt);let y=0;const ys=xs.map(x=>y+=al*(x-y));const{ctx}=C;
   ctx.strokeStyle=C.line;ctx.lineWidth=1;ctx.beginPath();xs.forEach((v,i)=>i?ctx.lineTo(P.sx(i/fs),P.sy(v)):ctx.moveTo(P.sx(0),P.sy(v)));ctx.stroke();ctx.strokeStyle=C.acc;ctx.lineWidth=2.4;ctx.beginPath();ys.forEach((v,i)=>i?ctx.lineTo(P.sx(i/fs),P.sy(v)):ctx.moveTo(P.sx(0),P.sy(v)));ctx.stroke();
   const g=f=>1/Math.sqrt(1+(f/fc)**2);C.ro.textContent=`gain at 1 Hz: ${g(1).toFixed(2)}   gain at 25 Hz: ${g(25).toFixed(3)}   phase lag at 1 Hz: ${(Math.atan(1/fc)*180/Math.PI).toFixed(1)}°`;}});};

V.arm=el=>setup(el,{h:360,params:[{k:'a',label:'shoulder angle θ₁ (°)',min:-180,max:180,step:1,v:30,dp:0},{k:'b',label:'elbow angle θ₂ (°)',min:-170,max:170,step:1,v:60,dp:0}],readout:true,
 cap:'A two-link planar arm (L₁ = 1, L₂ = 0.7). Forward kinematics gives the hand position from the joint angles. Shaded ring: the reachable workspace. When the elbow is straight (θ₂ = 0) the Jacobian determinant is zero: a singularity, where the hand cannot move along the arm.',
 draw(C){const P=plane(C,[-2,2],[-1.8,1.8],20);const{ctx}=C;const L1=1,L2=0.7;ctx.fillStyle=C.acc;ctx.globalAlpha=.08;ctx.beginPath();ctx.arc(P.sx(0),P.sy(0),P.sx(L1+L2)-P.sx(0),0,7);ctx.arc(P.sx(0),P.sy(0),P.sx(L1-L2)-P.sx(0),0,7,true);ctx.fill();ctx.globalAlpha=1;
  const a=C.v.a*Math.PI/180,b=C.v.b*Math.PI/180;const ex=L1*Math.cos(a),ey=L1*Math.sin(a),hx=ex+L2*Math.cos(a+b),hy=ey+L2*Math.sin(a+b);P.seg(0,0,ex,ey,C.ink,6);P.seg(ex,ey,hx,hy,C.acc,6);P.dot(0,0,C.warn,7);P.dot(ex,ey,C.ink,6);P.dot(hx,hy,C.warn,6);
  C.ro.textContent=`hand x = L₁cosθ₁ + L₂cos(θ₁+θ₂) = ${hx.toFixed(3)}   y = ${hy.toFixed(3)}\nJacobian determinant L₁L₂ sinθ₂ = ${(L1*L2*Math.sin(b)).toFixed(3)}${Math.abs(Math.sin(b))<0.05?'  → near singular':''}`;}});

window.VIZ=V;
})();
