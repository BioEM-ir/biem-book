import { chain, dipole } from "./models.mjs";

const root = document.querySelector('.organs-lesson');
const $=(s,p=root)=>p.querySelector(s), all=(s,p=root)=>[...p.querySelectorAll(s)];
const data=JSON.parse($('#lesson-25-data').textContent), key='bioem.lesson-2-5.v1';
const isPersian = root.lang === 'fa';
const tr = value => data.labels?.[value] ?? value;
const formatter = new Intl.NumberFormat(isPersian ? 'fa-IR' : 'en', {useGrouping: false});
const number = value => formatter.format(value);
const countOf = (value, total) => `${number(value)} ${tr('of')} ${number(total)}`;
const words = (...parts) => parts.filter(Boolean).join(' ');
let state={};
try { state=JSON.parse(localStorage.getItem(key)||'{}')||{} }catch{}
function save(){
 try{localStorage.setItem(key,JSON.stringify(state))}catch{$('#storage').hidden=false}
}
function download(name,content,type='text/plain;charset=utf-8'){
 const link=document.createElement('a'),url=URL.createObjectURL(new Blob([content],{type}));
 link.href=url;link.download=name;document.body.append(link);link.click();link.remove();setTimeout(()=>URL.revokeObjectURL(url),20000)
}
function exportJSON(name,obj){download(name,JSON.stringify(obj,null,2),'application/json')}
all('[data-download]').forEach(b=>b.onclick=()=>download('Lesson_2_5_Lab_'+b.dataset.download+'.py',$('#code'+b.dataset.download).textContent));
all('[data-copy]').forEach(b=>b.onclick=async()=>{
 const code=$('#code'+b.dataset.copy);
 try{await navigator.clipboard.writeText(code.textContent);b.textContent=tr('Copied')}
 catch{const r=document.createRange();r.selectNodeContents(code);getSelection().removeAllRanges();getSelection().addRange(r);b.textContent=tr('Selected · use Copy')}
 setTimeout(()=>b.textContent=tr('Copy code'),3000)
});
function filterTerms(){
 const q=$('#glossary').value.trim().toLowerCase();let shown=0;
 for(const d of all('#definitions details')){d.hidden=!d.textContent.toLowerCase().includes(q);if(!d.hidden)shown++}
 $('#matches').textContent=words(countOf(shown, 41), tr('Biological terms'))
}
$('#glossary').oninput=filterTerms;filterTerms();
const milestones=all('.milestone'),hw=all('.homecheck');
function counts(){
 const count=list=>list.filter(c=>c.checked).length;
 $('#milestones').textContent=words(countOf(count(milestones), 41), tr('Learning milestones'));
 $('#progressBar').value=count(milestones);
 for(const group of all('.checks')){const list=all('input',group);$('h4 span',group).textContent=count(list)+'/'+list.length}
 $('#homecount').textContent=`${tr('Homework completion')} · ${number(count(hw))}/${number(10)}`
}
function bindChecks(list,name){
 state[name]??=[];
 list.forEach((el,i)=>{el.checked=!!state[name][i];el.onchange=()=>{state[name][i]=el.checked;counts();save()}})
}
bindChecks(milestones,'milestones');bindChecks(hw,'homework');counts();
state.notes??={};
all('[data-store]').forEach(el=>{el.value=state.notes[el.dataset.store]||'';el.oninput=()=>{state.notes[el.dataset.store]=el.value;save()}});
$('#reset').onclick=()=>{if(confirm(tr('Clear the 41 milestone checks? Your other work will stay saved.'))){state.milestones=[];milestones.forEach(el=>el.checked=false);counts();save()}};
$('#export').onclick=()=>exportJSON('Lesson_2.5_progress.json',{
 lesson:'2.5 · From cells to organs',saved:new Date().toISOString(),
 milestones:milestones.map(c=>({name:c.parentElement.textContent.trim(),complete:c.checked})),
 homework:hw.map((c,i)=>({name:$('h4',c.closest('section')).textContent,complete:c.checked,notes:state.notes['homework'+i]||''})),
 written:all('.assignment').slice(0,6).map((el,i)=>({name:$('h4',el).textContent,answer:state.notes['written'+i]||''})),
 histology:state.histology,exam:data.quiz.map(([q,options],i)=>({question:q,answer:options[state.answers[i]]||null})),score:state.submitted?score():null
});
const quiz=$('#quiz'),questions=data.quiz;
state.answers??={};state.position??=0;
function score(){return questions.filter((q,i)=>state.answers[i]===q[2]).length}
function exam(pos=state.position,focus=false){
 state.position=pos;
 const done=state.submitted,answers=state.answers,n=Object.keys(answers).length,[q,opts,right,reason]=questions[pos];
 const caption = done
   ? `${tr('Score')} ${number(score())}/${number(20)} · ${tr(score() >= 18 ? 'Target reached' : 'Target 18/20')}`
   : words(number(n), tr('answered'));
 const status = answerStatus => `${tr('Question')} ${countOf(pos+1, 20)} · ${answerStatus}`;
 quiz.innerHTML=`<div class="eyebrow" role="status">${status(caption)}</div>
 <div class="keys">${questions.map((v,i)=>`<button aria-label="${words(tr('Question'), number(i+1), done ? tr(answers[i]===v[2]?'correct':'review') : i in answers ? tr('answered') : '')}" data-q="${i}" class="${done&&answers[i]!==v[2]?'miss':i in answers?'done':''}" ${pos===i?'aria-current="step"':''}>${number(i+1)}</button>`).join('')}</div>
 <h4 id="stem" tabindex="-1">${q}</h4>
 <div role="radiogroup" aria-labelledby="stem">${opts.map((a,i)=>`<label class="option ${!done?'':i===right?'correct':answers[pos]===i?'incorrect':''}"><input type="radio" name="exam" value="${i}" ${answers[pos]===i?'checked':''} ${done?'disabled':''}>${a}</label>`).join('')}</div>
 <div class="feedback" aria-live="polite">${done?`<b>${tr(answers[pos]===right?'Correct.':answers[pos]==null?'Unanswered.':'Review this answer.')}</b> ${answers[pos]!==right?`${tr('The answer is')} «${opts[right]}». `:''}${reason}`:''}</div>
 <div class="actions"><button id="backq" ${!pos?'disabled':''}>${tr('Previous')}</button><button id="nextq" ${pos===19?'disabled':''}>${tr('Next')}</button><button class="primary" id="submitq">${tr(done?'Retake examination':'Submit examination')}</button></div>`;
 all('[data-q]',quiz).forEach(b=>b.onclick=()=>exam(+b.dataset.q,true));
 all('input',quiz).forEach(r=>r.onchange=()=>{answers[pos]=+r.value;save();$('.eyebrow',quiz).textContent=`${status(words(number(Object.keys(answers).length), tr('answered')))}`;$('.keys button[aria-current]',quiz).classList.add('done')});
 $('#backq').onclick=()=>exam(pos-1,true);$('#nextq').onclick=()=>exam(pos+1,true);
 $('#submitq').onclick=()=>{
  if(done){if(!confirm(tr('Start over and clear your exam answers?')))return;state.answers={};state.submitted=false;exam(0,true)}
  else{if(n<20&&!confirm(words(number(20-n), tr('unanswered. Submit and count these as incorrect?'))))return;state.submitted=true;const first=questions.findIndex((v,i)=>answers[i]!==v[2]);exam(Math.max(first,0),true)}
  quiz.scrollIntoView({block:'start'})
 };
 if(focus)$('#stem').focus({preventScroll:true});save()
}
exam();


const teal='var(--accent)',red='var(--warm)',blue='var(--blue)',purple='var(--violet)',ink='var(--ink)',muted='var(--muted)',line='var(--line)',paper='var(--paper)',pale='var(--pale)';
const {cos,sin,PI,exp,sqrt,abs,hypot}=Math, rad=a=>a*PI/180, round=(n,d=1)=>(Math.abs(n)<.5*10**-d?0:n).toFixed(d), seq=(n,fn)=>Array.from({length:n},(_,i)=>fn(i)).join('');
const svg=(body,h=220,w=640,alt='Illustration')=>`<svg viewBox="0 0 ${w} ${h}" role="img" aria-label="${tr(alt)}">${body}</svg>`;
const path=(d,c=teal,t=3,fill='none',more='')=>`<path d="${d}" stroke="${c}" stroke-width="${t}" stroke-linecap="round" stroke-linejoin="round" fill="${fill}" ${more}/>`;
const seg=(x,y,X,Y,c,t,more)=>path(`M${x} ${y}L${X} ${Y}`,c,t,'none',more);
const rect=(x,y,w,h,fill,c='none',r=6,opacity=1)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${fill}" stroke="${c}" stroke-width="2" opacity="${opacity}"/>`;
const dot=(x,y,r,c=teal,stroke='none')=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" stroke="${stroke}" stroke-width="2"/>`;
const txt=(x,y,s,c=ink,size=16,align='middle')=>`<text x="${x}" y="${y}" font-size="${size}" text-anchor="${align}" fill="${c}" font-weight="550">${tr(s)}</text>`;
const group=(x,y,content,a=0)=>`<g transform="translate(${x} ${y}) rotate(${a})">${content}</g>`;
function arrow(x,y,X,Y,c=teal,w=3){
 const a=Math.atan2(Y-y,X-x)*180/PI;
 if(hypot(X-x,Y-y)<.5)return dot(x,y,3,c);
 return seg(x,y,X,Y,c,w)+group(X,Y,path('M-10 -5L0 0L-10 5',c,w),a)
}
const legend=(...items)=>'<div class="legend">'+items.map(([t,c])=>`<span><i style="background:${c}"></i>${tr(t)}</span>`).join('')+'</div>';
const curve=(n,x,y,c=teal,w=3,more='')=>path(seq(n,i=>(i?'L':'M')+round(x(i),2)+' '+round(y(i),2)),c,w,'none',more);
const dashed='stroke-dasharray="6 6"';
const wave=t=>.14*exp(-(((t-.18)/.031)**2))-.15*exp(-(((t-.345)/.012)**2))+1.05*exp(-(((t-.37)/.011)**2))-.28*exp(-(((t-.397)/.015)**2))+.3*exp(-(((t-.65)/.059)**2));
const action=t=>t<.12?0:t<.14?(t-.12)*50:t<.2?1-(t-.14)*2.5:t<.59?.85-.3*(t-.2):t<.85?.733*(1+cos(PI*(t-.59)/.26))/2:0;
const spike=t=>1.03*exp(-(((t-.31)/.072)**2))-.135*exp(-(((t-.51)/.11)**2));
function graph(series,options={}){
 const {min=0,max=1,xmax=1,xmin=0,xlabel='',ylabel='',at=null,band=null,steps=400,width=640,height=258,nx=4,ny=4,shade=teal,dec=1,xdec=1,extra='',note=''}=options;
 const L=62,R=width-24,T=32,B=height-45,X=x=>L+(x-xmin)/(xmax-xmin)*(R-L),Y=y=>B-(y-min)/(max-min)*(B-T);
 let g=band?rect(X(band[0]),T,X(band[1])-X(band[0]),B-T,shade,'none',0,.14):'';
 g+=seq(ny+1,i=>{let v=min+(max-min)*i/ny;return seg(L,Y(v),R,Y(v),abs(v)<1e-8?muted:line,1)+txt(L-8,Y(v)+5,+round(v,dec),muted,15,'end')});
 g+=seq(nx+1,i=>{let v=xmin+(xmax-xmin)*i/nx;return seg(X(v),T,X(v),B,line,1)+txt(X(v),B+19,+round(v,xdec),muted,15)});
 g+=txt(L,T-12,ylabel,muted,15,'start')+txt((L+R)/2,height-3,xlabel,muted,15);
 const sample=i=>xmin+(xmax-xmin)*i/steps;
 g+=series.map(([fn,c,style,w])=>curve(steps+1,i=>X(sample(i)),i=>Y(fn(sample(i),i)),c,w||2.8,style)).join('');
 if(at!==null)g+=seg(X(at),T,X(at),B,muted,1.8,dashed)+series.map(([f,c])=>dot(X(at),Y(f(at)),5,c,paper)).join('');
 if(extra)g+=extra(X,Y,T,B);
 return svg(g,height,width,note || words(tr(ylabel), '·', tr(xlabel)))
}
function tissue(mode){
 let cells='';
 if(mode===0)cells=seq(5,j=>seq(3,i=>group(110+i*205,29+j*36,rect(-96,-14,192,28,'#b3ded0','#368b78',14)+dot(0,0,8,'#765c9c'))));
 if(mode===1)cells=seq(4,j=>seq(6,i=>group(65+102*i,35+j*42,rect(-38,-13,76,26,'#b3ded0','#368b78',13)+dot(0,0,7,'#765c9c'),(i*41+j*97)%70-35)));
 if(mode===2)cells=seq(8,i=>group(56+i*75,48,rect(-34,0,68,99,'#b3ded0','#368b78')+dot(0,66,14,'#765c9c')+seg(-31,0,31,0,'#1b5598',6)))+txt(320,25,'Lumen',blue)+txt(320,174,'Interstitium',teal);
 return svg(cells+txt(320,205,['Shared fiber axis','Mixed cell orientations','Polarized sheet'][mode]),220,640,['Aligned fibers','Disordered cells','Epithelial layer'][mode])
}
function epithelium(na=true,pump=true,k=true){
 let a=na?blue:muted,b=pump?teal:muted,c=k?red:muted;
 let s=rect(55,52,530,151,'#c9e8dd','#408977',16)+dot(320,149,30,'#a892c8','#765493')+txt(320,155,'Cell','#253244')+txt(320,24,'Tubular lumen')+txt(320,275,'Interstitium');
 s+=txt(80,40,'Apical',muted,15)+txt(427,188,'Basolateral membrane','#24554e',15);
 s+=rect(120,39,86,30,paper,a)+txt(163,60,'ENaC',a)+rect(430,39,86,30,paper,c)+txt(473,60,'ROMK',c);
 s+=rect(105,187,154,32,paper,b)+txt(182,209,'Na⁺/K⁺ pump',b,16);
 s+=na?arrow(164,74,164,147,a,4)+txt(142,112,'Na⁺','#235793',16,'end'):txt(164,102,'Closed','#36505a');
 s+=k?arrow(473,143,473,76,c,4)+txt(492,111,'K⁺','#99452e',16,'start'):txt(473,102,'Closed','#36505a');
 s+=pump?arrow(144,221,144,260,b)+txt(126,248,'3 Na⁺',b,16,'end')+arrow(219,260,219,221,b)+txt(237,248,'2 K⁺',b,16,'start'):txt(182,248,'Inactive',muted);
 return svg(s,292,640,'Apical sodium and potassium channels and basolateral sodium–potassium pump')
}
function anatomy(i){
 const c=j=>i===j?red:teal,w=j=>i===j?5:3;
 let d=seq(6,j=>group(141,109,path('M0 0Q-25 -5 -56 0L-94 -21M-55 0L-88 16M-34 -2L-46 -25M-76 -11L-79 -31',c(0),w(0)),j*40-100));
 d+=dot(140,110,33,'#b6e2d7',c(1))+dot(139,109,16,i===1?red:purple);
 d+=path('M169 96L218 107L218 114L169 124Z',c(2),w(2),i===2?red:'#9dd4c4');
 d+=seg(219,110,551,110,c(3),w(3)+3);
 d+=seq(4,j=>rect(233+j*80,92,66,36,i===4?'#f7bba3':'#a9cced',i===4?red:'#386ca3',17));
 d+=seq(3,j=>dot(306+80*j,110,i===5?9:5,c(5)));
 d+=seq(5,j=>path(`M548 110 Q565 ${105+(j-2)*28} 609 ${110+(j-2)*35}`,c(6),w(6))+dot(609,110+(j-2)*35,6,c(6)));
 const [x,y]=[[83,80],[139,76],[193,101],[221,116],[349,91],[386,117],[599,48]][i];
 return svg(d+arrow(x,y+(i===3||i===5?55:-39),x,y,red)+txt(375,204,['Dendrites','Soma','Initial segment','Axon','Myelin','Node of Ranvier','Terminals'][i],red,19),225,640,'Neuron with highlighted region')
}
function heart(i){
 const on=j=>i===j?red:i>j?teal:muted;
 let h=path('M320 58C246 -18 109 33 151 151Q176 234 330 286Q455 229 487 123C510 31 405 4 320 58Z','#a86768',3,'#f8e4df');
 h+=path('M316 58Q289 127 323 166L341 264 M157 134Q226 110 315 135Q399 105 482 133','#b37777',4);
 h+=txt(186,106,'RA','#783a39',19)+txt(413,95,'LA','#783a39',20)+txt(254,199,'RV','#783a39',20)+txt(393,199,'LV','#783a39',20);
 const stages=[dot(192,56,11,on(0)),path('M195 57Q230 15 303 78Q371 38 436 68M194 62Q211 105 293 122',on(1),5),dot(295,125,11,on(2)),path('M296 128L318 162',on(3),7),path('M318 162L306 237M318 162L355 244',on(4),5),path('M305 237Q255 243 212 174 M355 244Q419 226 452 154 M247 216L210 204 M396 224L439 201 M278 171L306 217 M385 160L350 216',on(5),5)];
 h+=[1,3,4,5,0,2].map(j=>stages[j]).join('')+txt(85,57,'SA node',ink,18)+seg(130,53,179,55,muted,1.5)+txt(74,126,'AV node',ink,18)+seg(118,121,281,125,muted,1.5);
 return svg(h,300,640,'Four chambers and highlighted cardiac conduction pathway')
}
const figs={
 1:()=>svg(seq(4,i=>{const x=83+158*i;return (i<3?arrow(x+48,70,x+105,70,muted,2):'')+txt(x,143,['Ions','Membranes','Tissue','Recording'][i],ink,18)})+seq(6,i=>dot(65+i%2*34,38+Math.floor(i/2)*31,12,i%2?red:blue)+txt(65+i%2*34,44,i%2?'−':'+',paper))+seq(2,i=>seq(7,j=>dot(201+j*13,57+30*i,5,teal)))+arrow(235,22,235,109,red)+seq(4,i=>rect(352,32+21*i,88,16,'#a9d8c6','#3c8b7d',8))+curve(170,i=>504+i*.63,i=>79-wave(i/170)*55,red),166,640,'Ions, membrane currents, organized tissue and recording'),
 3:()=>svg(seq(3,j=>seq(5,i=>group(65+i*126+j%2*14,40+70*j,rect(-50,-24,100,48,'#a8d7b6','#48855b',20)+dot(0,0,13,'#896bad'))))+path('M10 73H127L139 144H386L377 74H625 M252 5V74H378L390 144H516L510 208',blue,3.5,'none',dashed),222,640,'Cells, nuclei and extracellular pathways'),
 4:()=>svg(seq(5,j=>rect(65,20+32*j,510,24,'#c5e0dc','#6b9c9b',12))+arrow(94,94,550,94,'#10539c',5)+arrow(315,180,315,7,'#af4224',5)+txt(153,205,'Parallel',blue,18)+txt(438,205,'Transverse',red,18),220,640,'Comparison of directions parallel and transverse to fibers'),
 5:()=>svg(path('M294 173L320 135L346 173Z',teal,3,'#b3ded0')+seg(320,139,320,54,teal,7)+seq(5,j=>group(320,60,path('M0 0L29 0L46 14M29 0L53 -8',teal,3),180+j*45))+seq(2,j=>path(`M320 171L${250+140*j} 196`,teal,4))+arrow(176,63,282,63,blue)+arrow(463,63,357,63,blue)+arrow(290,164,194,164,red)+arrow(350,164,446,164,red)+path('M188 163Q122 113 172 64M450 164Q514 115 468 64',muted,2,'none',dashed)+txt(92,53,'Sink',blue,18)+txt(91,179,'Return source',red,17)+txt(545,119,'Extracellular',muted,15),220,640,'Dendritic sink with outward return currents'),
 6:()=>svg(seq(5,i=>txt(8,33+i*51,['Delta · 2 Hz','Theta · 6 Hz','Alpha · 10 Hz','Beta · 20 Hz','Gamma · 40 Hz'][i],ink,16,'start')+curve(700,j=>151+j*.67,j=>29+i*51-17*sin(2*PI*[2,6,10,20,40][i]*j/699),i%2?blue:teal,2))+txt(151,278,'0 s',muted)+txt(615,278,'1 s',muted),290,640,'Illustrative EEG bands over one second'),
 8:()=>graph([[t=>spike(t/5),blue]],{min:-.2,max:1.2,xmax:5,ny:2,nx:5,xlabel:'Time (ms)',ylabel:'Neuron · relative voltage',height:188})+graph([[t=>action(t/350),red]],{min:-.2,max:1.2,xmax:350,ny:2,nx:5,xlabel:'Time (ms)',ylabel:'Ventricle · relative voltage',height:188}),
 10:()=>epithelium(),
 11:()=>svg(rect(36,60,404,166,'#cbe5e4','#548580',65)+dot(174,142,12,'#b3442d')+dot(295,142,12,'#2d63a3')+seq(3,i=>path(`M174 142Q235 ${34+26*i} 295 142Q235 ${243-26*i} 174 142`,'#246862',2))+arrow(282,142,189,142,'#244048')+txt(235,211,'Volume conductor','#244048',17)+txt(148,148,'+','#943921',20)+txt(321,148,'−','#205397',20)+dot(163,60,7,ink)+dot(318,60,7,ink)+path('M163 60V16H527V80 M318 60V35H498V80',ink,2)+rect(465,80,138,88,paper,muted)+curve(131,i=>475+i*.91,i=>131-39*wave(i/130),teal,2.4)+txt(534,195,'Measurement',muted),245,640,'Dipole in a conducting volume with two recording electrodes')
};
all('[data-figure]').forEach(f=>f.innerHTML=figs[f.dataset.figure]());



const rows=(...xs)=>'<div class="metrics">'+xs.map(([name,value])=>`<div class="metric">${tr(name)}<b>${tr(value)}</b></div>`).join('')+'</div>';
const explain=(heading,text)=>`<div class="explain"><b>${tr(heading)}</b>${tr(text)}</div>`;
const polarity=v=>Math.abs(v)<1e-8?'Zero':v>0?'Positive':'Negative';
const plot=g=>'<div class="plot">'+g+'</div>';
function lab(n,config,draw){
 const root=$('#activity'+n+' .mount');
 const {choices=[],initial=0,ranges=[],checks=[],actions=[],presets=[],intro='',note='',onDraw}=config;
 let mode=initial, values=ranges.map(d=>d[1]),flags=checks.map(d=>d[1]);
 const label=(d,v)=> (d[6]!=null?round(v,d[6]):v.toLocaleString('en-US'))+(d[5]||'');
 root.innerHTML=(intro ? `<p>${tr(intro)}</p>` : '')+(choices.length?'<div class="choices">'+choices.map((s,i)=>`<button data-choice="${i}">${tr(s)}</button>`).join('')+'</div>':'')+
 '<div class="display"></div>'+
 (ranges.length?'<div class="controls">'+ranges.map(([title,v,min,max,step],i)=>`<label class="range"><div><span>${tr(title)}</span><output for="r${n}_${i}"></output></div><input id="r${n}_${i}" type="range" min="${min}" max="${max}" step="${step}" value="${v}"></label>`).join('')+'</div>':'')+
 checks.map(([t,v])=>`<label class="tick"><input type="checkbox" ${v?'checked':''}>${tr(t)}</label>`).join('')+
 '<div class="actions">'+presets.map(([label],i)=>`<button data-preset="${i}">${tr(label)}</button>`).join('')+
 actions.map(([label],i)=>`<button data-action="${i}">${tr(label)}</button>`).join('')+
 (ranges.length||checks.length?'<button class="restore">' + tr('Reset') + '</button>':'')+'</div><div class="response" aria-live="polite"></div>'+(note?`<div class="hint">${tr(note)}</div>`:'');
 const inputs=all('[type=range]',root),outputs=all('output',root),ticks=all('[type=checkbox]',root),buttons=all('[data-choice]',root);
 function refresh(){
  inputs.forEach((v,i)=>{v.value=values[i];outputs[i].value=label(ranges[i],values[i]);v.setAttribute('aria-valuetext',outputs[i].value)});
  ticks.forEach((v,i)=>v.checked=flags[i]);buttons.forEach((v,i)=>v.setAttribute('aria-pressed',mode===i));
  all('[data-action]',root).forEach((b,i)=>b.disabled=!!actions[i][2]?.(mode,values));
  const [g,response]=draw(mode,...values,...flags);
  $('.display',root).innerHTML=g;$('.response',root).innerHTML=response;
  if(onDraw)onDraw(root,values,refresh)
 }
 inputs.forEach((v,i)=>v.oninput=()=>{values[i]=+v.value;refresh()});
 ticks.forEach((v,i)=>v.onchange=()=>{flags[i]=v.checked;refresh()});
 buttons.forEach((v,i)=>v.onclick=()=>{mode=i;refresh()});
 all('[data-action]',root).forEach((b,i)=>b.onclick=()=>{mode=actions[i][1](mode,values);refresh()});
 all('[data-preset]',root).forEach((b,i)=>b.onclick=()=>{values=[...presets[i][1]];refresh()});
 if($('.restore',root))$('.restore',root).onclick=()=>{values=ranges.map(d=>d[1]);flags=checks.map(d=>d[1]);mode=initial;refresh()};
 refresh()
}
lab(1,{choices:['Aligned','Disordered','Epithelium']},i=>[
 plot(tissue(i)),
 explain(...[
 ['Aligned tissue','Elongated cells and fibers share a preferred orientation. Electrical transport can differ parallel and perpendicular to the fibers. Examples include skeletal muscle, cardiac muscle and organized white-matter tracts.'],
 ['Disordered tissue','Different orientations lead to a less pronounced shared axis. Compare the tortuous extracellular spaces in loosely organized connective tissue. A disordered appearance alone cannot establish electrical isotropy.'],
 ['Epithelial tissue','A polarized sheet separates two aqueous compartments. Transport may pass through the cells or between them. Kidney tubules are one example.']
 ][i])]);
lab(2,{ranges:[['Longitudinal conductivity',.5,.05,1,.01,' S/m',2],['Transverse conductivity',.15,.05,1,.01,' S/m',2],['Applied field angle',45,0,180,1,'°']],presets:[['Anisotropic example',[.5,.15,45]],['Isotropic example',[.4,.4,45]]]},(_,a,b,t)=>{
 const x=cos(rad(t)),y=sin(rad(t)),j=Math.atan2(b*y,a*x)*180/PI;
 const vect=(theta,color,L)=>arrow(320,181,320+L*cos(rad(theta)),181-L*sin(rad(theta)),color,4);
 return [plot(svg(seq(9,i=>seg(55,20+20*i,585,20+20*i,line,2))+seg(320,10,320,186,muted,1,dashed)+vect(t,blue,155)+vect(j,red,117)+dot(320,181,5,ink)+txt(320,209,'Fiber axis →',muted),222,640,'Field and current directions relative to fibers')+legend(['Applied field E',blue],['Current density J',red])),
 rows(['Directional conductivity',round(a*x*x+b*y*y,3)+' S/m'],['Anisotropy ratio σ∥/σ⊥',round(a/b,2)],['Current direction',round(j)+'°'],['Angle between E and J',round(abs(j-t))+'°'])]});
const regions=['Dendrites','Cell body (soma)','Axon initial segment','Axon','Myelin','Nodes of Ranvier','Axon terminals'];
lab(3,{choices:regions},i=>[plot(anatomy(i)),explain(regions[i],[
 'Branching processes receiving and integrating many synaptic inputs. Important sites of transmembrane currents and spatial voltage variation.',
 'The soma contains the nucleus and integrates currents arriving from the dendrites. Its membrane also contributes to the cell’s electrical load.',
 'Near the start of the axon, a high density of voltage-gated channels favors initiation of an action potential.',
 'This extended process conducts excitation toward the terminals. Its internal resistance influences local current spread.',
 'Glial wrapping raises effective membrane resistance and lowers effective capacitance along the internode.',
 'Gaps in the sheath expose membrane where voltage-sensitive channels regenerate excitation.',
 'Arrival of excitation can trigger calcium entry and release of neurotransmitter into the synaptic cleft.'
][i])]);
lab(4,{choices:['Unmyelinated','Myelinated'],ranges:[['Propagation step',4,1,8,1,'/8']],actions:[['Previous step',(i,v)=>{v[0]--;return i},(_,v)=>v[0]===1],['Advance excitation',(i,v)=>{v[0]++;return i},(_,v)=>v[0]===8]]},(m,s)=>{
 const active=s-1;
 const g=rect(23,65,594,66,paper,muted,31)+seq(8,i=>{
 const c=i===active?red:i<active&&i>=active-2?purple:teal,x=54+76*i;
 return (m&&i<7?rect(x+10,47,56,102,'#b7d4ee','#5487a6',17):'')+rect(x-(m?7:29),68,m?14:58,60,c,'none',m?3:12,.85)+txt(x,177,i+1,i===active?red:muted,18)
 })+(s<8?arrow(54+active*76,31,130+active*76,31,red):txt(320,30,'End of illustrated path',red));
 return [plot(svg(g,194,640,'Axon showing active, refractory and available regions')+legend(['Active region',red],['Refractory region',purple],['Available membrane',teal])),explain(words(tr(m ? 'Node' : 'Region'), countOf(s, 8)),m?'Current spreads under the insulating sheath to the next exposed node. Excitation regenerates at successive nodes.':'Excitation regenerates in successive neighboring membrane regions. Recently excited regions are temporarily refractory.')]
});
lab(5,{ranges:[['Relative membrane resistance',4,1,16,.5,'×'],['Relative axial resistance',1,.5,5,.1,'×',1],['Distance',1,0,5,.1,' mm',1]]},(_,m,a,x)=>{
 const l=.5*sqrt(m/a),v=x=>100*exp(-x/l);
 return [plot(graph([[v,teal],[x=>100*exp(-x/.5),purple,dashed]],{xmax:5,max:100,nx:5,at:x,xlabel:'Distance (mm)',ylabel:'Remaining voltage (%)'})+legend(['Selected fiber',teal],['Reference fiber',purple])),
 rows(['Length constant',round(l,2)+' mm'],['Remaining voltage perturbation',round(v(x))+'%'])]
});
lab(6,{ranges:[['Elementary sources',1000,100,10000,100],['Orientation spread (SD)',25,0,180,1,'°'],['Synchronous fraction',70,0,100,1,'%']],note:'Arrows show a representative sample of orientations. The calculation uses exp(−σ²/2) with the angular spread σ in radians.'},(_,n,a,f)=>{
 const factor=exp(-(rad(a)**2)/2);
 const g=seq(50,i=>{const t=rad(a)*sqrt(-2*Math.log((i+.5)/50))*cos(i*2.39996);return group(35+(i%10)*46,26+Math.floor(i/10)*41,arrow(0,14,0,-14,(i*37)%50<f/2?teal:muted,2.4),t*180/PI)})+
 seg(488,5,488,212,line,2)+arrow(563,178,563,178-148*factor*f/100,red,5)+txt(563,203,'Mean',red);
 return [plot(svg(g,219,640,'Representative dipoles and mean coherent contribution')+legend(['Coherent group',teal],['Other sources',muted])),rows(['Orientation factor',round(factor,3)],['Coherent dipole moment',round(n*.002*factor*f/100,3)+' nA·m'])]
});
lab(7,{ranges:[['Dipole angle from radial',60,0,90,1,'°']],presets:[['Radial',[0]],['Oblique',[45]],['Tangential',[90]]]},(_,a)=>{
 const x=325+130*sin(rad(a)),y=149-130*cos(rad(a));
 const g=dot(325,209,196,'none',muted)+seg(325,209,325,8,muted,2,dashed)+seg(171,149,483,149,line,2)+seg(x,y,x,149,muted,2,dashed)+arrow(325,149,x,149,red,4)+arrow(325,149,x,y,teal,4)+dot(325,149,5,ink)+txt(262,53,'Radial',muted)+txt(570,173,'Tangential',red)+dot(325,209,4,muted);
 return [plot(svg(g,232,640,'Source moment and its tangential projection')+legend(['Source moment',teal],['Tangential component',red])),rows(['Normalized tangential component of source moment',round(100*sin(rad(a)))+'%'])]
});

lab(8,{ranges:[['Junctional conductance',5,0,20,.1,' nS',1],['Membrane conductance per cell',2,.1,10,.1,' nS',1]],checks:[['Reduce coupling between cells 3 and 4 by 95%',false]]},(_,g,m,weak)=>{
 const v=chain(g,m,weak);
 return [plot(svg(seq(7,i=>{const x=50+90*i;return (i<6?seg(x+34,108,x+56,108,weak&&i===2?red:muted,g===0?0:weak&&i===2?2:8):'')+
 rect(x-34,82,68,54,paper,muted,12)+rect(x-34,82,68,54,teal,'none',12,.1+.7*(v[i]+85)/65)+dot(x,110,11,purple)+txt(x,162,words(tr('Cell'), number(i+1)),ink,15)})+
 path('M50 24H590',line,1)+curve(7,i=>50+90*i,i=>20+(-20-v[i])*.67,red,3)+seq(7,i=>dot(50+90*i,20+(-20-v[i])*.67,4,red)+txt(50+90*i,186,round(v[i]),red,17)),205,640,'Seven coupled cells with steady membrane voltages')+legend(['Steady voltage (mV)',red],['Voltage spread',teal])),
 rows(['Cell 2 steady voltage',round(v[1],2)+' mV'],['Cell 7 steady voltage',round(v[6],2)+' mV'])]
});
const stages=[['SA node initiation','Pacemaker activity initiates excitation in the right atrial region.'],['Atrial activation','Excitation spreads across both atria. Atrial depolarization contributes to the P wave.'],['AV nodal delay','Slower conduction in the AV region helps coordinate atrial and ventricular activity.'],['Bundle of His','The impulse passes through the insulating atrioventricular region along the specialized bundle.'],['Bundle branches','Right and left branches carry excitation along the ventricular septum.'],['Purkinje network','Rapid distribution across ventricular regions helps coordinate myocardial activation.']];
lab(9,{choices:['1','2','3','4','5','6'],actions:[['Previous',i=>i-1,i=>!i],['Next stage',i=>i+1,i=>i===5]]},i=>[plot(heart(i)+legend(['Current stage',red],['Earlier stages',teal])),explain(words(tr('Stage'), countOf(i+1, 6), '·', tr(stages[i][0])),stages[i][1])]);
const phases=[['Phase 4','Resting state','A stable resting potential is maintained with a strong contribution from potassium permeability.',0,.12],['Phase 0','Rapid depolarization','Rapid inward sodium current causes the steep ventricular upstroke.',.12,.14],['Phase 1','Early repolarization','Sodium current inactivates and transient outward currents produce a small fall.',.14,.20],['Phase 2','Plateau','Inward L-type calcium current and outward potassium currents contribute to a prolonged depolarized state.',.2,.59],['Phase 3','Repolarization','Outward potassium currents dominate as calcium current subsides, returning voltage toward rest.',.59,.85]];
lab(10,{choices:phases.map(x=>x[0]),initial:3},i=>{
 const [name,title,info,l,r]=phases[i];
 return [plot(graph([[t=>action(t/350),teal]],{max:1.2,xmax:350,band:[l*350,r*350],nx:5,ny:3,xlabel:'Illustrative time (ms)',ylabel:'Relative voltage'})),explain(words(tr(name), '·', tr(title)), info)]
});
lab(11,{ranges:[['Time after activation',180,0,600,5,' ms'],['Calcium-removal timescale',160,60,320,5,' ms']],note:'Reconstructed timing curves use independent exponential rises and decays. Changing calcium removal here does not change the prescribed force curve.'},(_,t,tau)=>{
 const ca=x=>(1-exp(-Math.max(0,x-18.3)/10))*exp(-Math.max(0,x-18.3)/tau);
 const force=x=>(1-exp(-Math.max(0,x-45)/36))*exp(-Math.max(0,x-45)/183);
 return [plot(graph([[x=>action((x+42)/350),blue],[ca,teal],[force,red]],{xmax:600,nx:6,at:t,xlabel:'Time (ms)',ylabel:'Dimensionless index',dec:2})+legend(['Excitation',blue],['Calcium',teal],['Force',red])),rows(['Normalized calcium signal index',round(ca(t),3)],['Normalized force index',round(force(t),3)])]
});
const components=[['P wave','Atrial depolarization spreads through the atrial myocardium.',.11,.245],['PR segment','Conduction continues through the AV region and specialized pathways before ventricular depolarization.',.245,.32],['QRS complex','Rapid, spatially distributed ventricular depolarization produces the major transient.',.32,.428],['ST segment','Much of the ventricular myocardium is depolarized. Small spatial differences can give a small lead voltage.',.428,.535],['T wave','Ventricular repolarization contributes the broad recovery wave.',.535,.78]];
lab(12,{choices:components.map(x=>x[0]),initial:2},i=>{
 const [name,info,l,r]=components[i];return [plot(graph([[wave,red]],{min:-.4,max:1.2,band:[l,r],xlabel:'Illustrative time (s)',ylabel:'Relative voltage',nx:5})),explain(name,info)]
});
lab(13,{ranges:[['Source orientation',45,0,360,1,'°'],['Lead orientation',0,0,360,1,'°']]},(_,a,b)=>{
 const projection=cos(rad(a-b));
 return [plot(svg(dot(320,101,90,'none',line)+group(320,101,arrow(-98,0,98,0,blue,3),-b)+group(320,101,arrow(0,0,0+75,0,red,4),-a)+dot(320,101,4,ink)+txt(140,106,'Source',red,18)+txt(494,106,'Lead (+)',blue,18),202,640,'Source and positive lead direction')+graph([[t=>wave(t)*projection,red]],{min:-1.2,max:1.2,height:195,xlabel:'Illustrative time (s)',ylabel:'Projected signal',nx:5})),rows(['Normalized projection',round(projection,3)],['Illustrative polarity',polarity(projection)])]
});
lab(14,{checks:[['ENaC sodium pathway available',true],['Basolateral Na⁺/K⁺ pump active',true],['ROMK potassium pathway available',true]]},(_,na,pump,k)=>[plot(epithelium(na,pump,k)),explain(na&&pump?'Sustained sodium absorption pathway available.':'Sustained sodium absorption pathway interrupted.',(na&&pump?tr('The model contains both apical sodium entry and basolateral active export.'):(!na?tr('Apical sodium entry is unavailable.'):'')+(!pump?' '+tr('Active sodium export is unavailable.'):''))+' '+(k?tr('A potassium secretion pathway is available. Actual potassium flux depends on its electrochemical driving force.'):tr('The illustrated apical potassium pathway is closed.')))]);
lab(15,{ranges:[['Active current density, lumen → interstitium',25,-60,60,1,' µA/cm²'],['Area-normalized resistance',1000,100,3000,50,' Ω·cm²'],['Tissue surface area',.5,.05,2,.05,' cm²']]},(_,j,r,a)=>{
 const active=j*a;
 const g=seg(100,50,540,50,muted,3)+seg(100,180,540,180,muted,3)+txt(320,30,'Lumen',ink,18)+txt(320,209,'Interstitium',ink,18)+seg(220,50,220,180,teal,3)+dot(220,115,38,paper,teal)+arrow(220,115-Math.sign(j)*23,220,115+Math.sign(j)*23,teal)+txt(164,120,'Active',teal,17,'end')+path('M420 50 V72 L404 81 L436 95 L404 109 L436 123 L404 137 L436 151 L420 160 V180',red,3)+arrow(475,115+Math.sign(j)*34,475,115-Math.sign(j)*34,red)+txt(495,120,'Shunt',red,17,'start');
 return [plot(svg(g,222,640,'Active source and shunt resistor with equal and opposite currents')),rows(['Open-circuit voltage',round(-j*r/1000)+' mV'],['Total shunt resistance',round(r/a,0)+' Ω'],['Active current',round(active,2)+' µA'],['Open-circuit net current','0 µA'])]
});




function mapView(sources,x,y,paired){
 const scale=2.5;
 const loc=(x,y)=>[200+x*scale,200-y*scale];
 const marks=sources.map(([cx,p])=>{
  const [X,Y]=loc(cx,0),dy=Math.sign(p)*14;
  return dot(X,Y,12,'white','#566374')+arrow(X,Y+dy,X,Y-dy,'#11293b',2.4)
 }).join('');
 const [u,v]=loc(x,y);
 return plot(`<div class="mapbox"><canvas width="301" height="301" aria-label="${tr('Potential on the x-y plane. Blue is negative and red is positive.')}"></canvas>${svg(seg(200,0,200,400,'#546673',.8,dashed)+seg(0,200,400,200,'#546673',.8,dashed)+marks+dot(u,v,6,'#ffe773','#142e3a')+txt(200,19,'+y','#16364c',15)+txt(378,221,'+x','#16364c',15),400,400,'Dipole arrows and observation point')}</div>`+
 legend(['Negative','#295ca9'],['Positive','#bd402b'],['Observation point','#bd8600'])+
 `<div class="hint">${words(tr('Both axes span −80 to +80 mm.'), tr(paired ? 'Color saturates at ±80 µV.' : 'The arrow points along the positive dipole axis.'))}</div>`)
}
function paintMap(root,sources,sigma,paired){
 const canvas=$('canvas',root),ctx=canvas.getContext('2d'),d=ctx.createImageData(301,301);
 for(let j=0;j<=300;j++)for(let i=0;i<=300;i++){
  const x=(i-150)*80/150,y=(150-j)*80/150;
  let v=0,skip=false;
  for(const [cx,p] of sources){if((x-cx)**2+y*y<25){skip=true;break}v+=dipole(x-cx,y,p,sigma)}
  const m=skip?0:paired?Math.min(1,abs(v)/80):Math.tanh(Math.sqrt(abs(v)/40));
  const k=4*(i+301*j);
  d.data[k]=249-m*(v<0?209:58);d.data[k+1]=249-m*(v<0?158:189);d.data[k+2]=247-m*(v<0?75:203);d.data[k+3]=255
 }
 ctx.putImageData(d,0,0)
}
lab(16,{ranges:[['Current-dipole moment',20,0,100,1,' nA·m'],['Observation distance',30,10,75,1,' mm'],['Conductivity',.30,.05,1,.01,' S/m',2],['Angle relative to dipole',30,0,180,1,'°']],onDraw:(root,[p,r,s,a])=>paintMap(root,[[0,p]],s,false)},(_,p,r,s,a)=>{
 const x=r*sin(rad(a)),y=r*cos(rad(a)),v=dipole(x,y,p,s);
 return [mapView([[0,p]],x,y,false),rows(['Potential relative to infinity',round(v,2)+' µV'],['Source polarity contribution',polarity(v)])]
});
const tissues=['Nervous tissue','Cardiac muscle','Renal epithelium'],fields=['Specimen and source','Scale or magnification','Observed biological structures','Relevance to electromagnetic modeling','What cannot be inferred from the image alone?'];
function notebook(){
 const root=$('#activity17 .mount');
 state.histology??=Object.fromEntries(tissues.map(t=>[t,{}]));
 let index=0;
 root.innerHTML='<div class="choices">'+tissues.map(t=>`<button>${tr(t)}</button>`).join('')+'</div>'+
 fields.map((f,i)=>`<label class="field">${tr(f)}${i<2?'<input type="text">':'<textarea rows="3"></textarea>'}</label>`).join('')+
 '<div class="counter" role="status"></div><div class="hint">' + tr('Fill in all five fields to finish a specimen. Partial observations are saved too.') + '</div><button class="primary">' + tr('Export histology observations') + '</button>';
 const controls=all('input,textarea',root),tabs=all('.choices button',root);
 function count(){$('.counter',root).textContent=words(number(tissues.filter(t=>fields.every(f=>state.histology[t][f]?.trim())).length), tr('of 3 specimen observations recorded'))}
 function select(i){
  index=i;tabs.forEach((b,j)=>b.setAttribute('aria-pressed',j===i));controls.forEach((el,j)=>el.value=state.histology[tissues[i]][fields[j]]||'');count()
 }
 controls.forEach((el,j)=>el.oninput=()=>{state.histology[tissues[index]][fields[j]]=el.value;save();count()});
 tabs.forEach((b,j)=>b.onclick=()=>select(j));$('.primary',root).onclick=()=>exportJSON('Lab_17_histology.json',state.histology);select(0)
}
notebook();
const peaks=state.peaks??=[];
function addPeak(v){
 const sample=Math.round(v[0]*128);let best=sample;
 for(let i=Math.max(0,sample-6);i<=Math.min(1279,sample+6);i++)if(data.ecg[i]>data.ecg[best])best=i;
 v[0]=best/128;
 if(!peaks.includes(best)&&peaks.length<5){peaks.push(best);save()}
}
lab(18,{intro:'Mark five consecutive R peaks. Click near a peak or place the time cursor and choose “Mark peak”. Each mark snaps to the local maximum within six samples. Check each selection against the trace.',
 ranges:[['Time cursor',1,0,1279/128,1/128,' s',3]],
 actions:[['Mark peak',(_,v)=>{addPeak(v);return 0},()=>peaks.length===5],['Undo mark',()=>{peaks.pop();save();return 0},()=>!peaks.length],['Clear marks',()=>{peaks.length=0;save();return 0}]],
 onDraw:(root,values,refresh)=>{
  $('.restore',root).textContent=tr('Reset time cursor');const el=$('svg',root);el.style.cursor='crosshair';el.onclick=e=>{
   const point=new DOMPoint(e.clientX,e.clientY).matrixTransform(el.getScreenCTM().inverse());
   values[0]=Math.max(0,Math.min(1279,Math.round((point.x-62)*1280/554)))/128;
   addPeak(values);refresh()
  }
 },
 note:'ECG1 · 128 samples per second. The R–R interval is the time between adjacent marked peaks. Review your selections before interpreting the intervals.'},(_,t)=>{
 const sorted=peaks.slice().sort((a,b)=>a-b);
 const vals=sorted.slice(1).map((p,i)=>(p-sorted[i])/128);
 const response=rows(['Selected peaks',peaks.length+'/5'],['Cursor value',data.ecg[Math.round(t*128)]+' '+tr('counts')])+(vals.length?'<div class="scroll"><table><thead><tr><th>' + tr('Pair') + '</th><th>' + tr('R–R (s)') + '</th><th>' + tr('60/T (beats/min)') + '</th></tr></thead><tbody>'+vals.map((v,i)=>`<tr><td>${i+1} → ${i+2}</td><td>${round(v,3)}</td><td>${round(60/v)}</td></tr>`).join('')+'</tbody></table></div>':'');
 return [plot(graph([[x=>data.ecg[Math.min(1279,Math.round(128*x))],teal,'',1.45]],{min:-200,max:700,ny:3,xmax:10,nx:5,steps:1280,at:t,xlabel:'Time (s)',ylabel:'ECG1 · digital counts',height:290,extra:(X,Y,T,B)=>sorted.map((s,i)=>seg(X(s/128),T,X(s/128),B,red,1.5,dashed)+dot(X(s/128),Y(data.ecg[s]),4,red)+txt(X(s/128),T+14,i+1,red,15)).join('')})),response]
});
lab(19,{choices:['Subject 1','Subject 2','Subject 3'],ranges:[['Frequency cursor',10,2.1875,35,.3125,' Hz',2]],note:'The shaded region spans 8–13 Hz. The vertical scale shows 10 log₁₀ of the power density relative to 1 µV²/Hz. Band powers below the graph use the original linear scale.'},(i,f)=>{
 const [a,b]=data.spectra.slice(i*2,i*2+2),bin=Math.round(f/.3125)-7;
 const db=v=>10*Math.log10(Math.max(v,1e-8));
 const series=[a,b].map(([p],idx)=>[x=>db(p[Math.round(x/.3125)-7]),idx?red:blue,idx?dashed:'',2.3]);
 return [plot(graph(series,{min:-25,max:40,ny:5,xmin:2.1875,xmax:35,nx:5,steps:105,band:[8,13],at:f,xlabel:'Frequency (Hz)',ylabel:'Spectral density (dB re 1 µV²/Hz)',height:300})+legend(['Eyes open · solid',blue],['Eyes closed · dashed',red])),rows(['Open · alpha power',a[1]+' µV²'],['Closed · alpha power',b[1]+' µV²'],['Open · cursor',round(a[0][bin],2)+' µV²/Hz'],['Closed · cursor',round(b[0][bin],2)+' µV²/Hz'])]
});
const pair=(d,i)=>[[-d/2,20],[d/2,i?-20:20]];
lab(20,{choices:['Aligned','Opposed'],ranges:[['Source separation',20,10,60,1,' mm'],['Observation x',0,-70,70,1,' mm'],['Observation y',50,-70,70,1,' mm']],
 onDraw:(root,[d])=>paintMap(root,pair(d,+all('[data-choice]',root)[1].matches('[aria-pressed=true]')),.3,true)},(i,d,x,y)=>{
 const src=pair(d,i),mask=src.some(([cx])=>hypot(x-cx,y)<5);
 const v=mask?null:src.reduce((sum,[cx,p])=>sum+dipole(x-cx,y,p,.3),0);
 return [mapView(src,x,y,true),rows(['Net dipole moment',(i?0:40)+' nA·m'],[`${tr('Potential at')} (${x}, ${y}) mm`,mask?'Excluded region':round(v,3)+' µV'])]
});
