function mountStudy({root,data,t,lab,add,group,actions,note,button,select,results,sequence}) {
  const localKey = key => "bioem26-" + key;
  function stored(key,fallback) {
    try { return JSON.parse(localStorage.getItem(localKey(key))) ?? fallback; }
    catch { return fallback; }
  }
  function save(key,value) {
    try { localStorage.setItem(localKey(key),JSON.stringify(value)); }
    catch { /* Continue using the in-page record if browser storage is blocked. */ }
  }
  function download(name,text) {
    const link=document.createElement("a");
    link.href=URL.createObjectURL(new Blob([text],{type:"text/plain;charset=utf-8"}));
    link.download=name;
    link.click();
    setTimeout(()=>URL.revokeObjectURL(link.href),5000);
  }
  const reset = t("Reset","بازنشانی");
  sequence(lab(14),data.cases.map((_,i)=>String(i+1)),(panel,i)=>{
    const [prompt,correct,choices,explanation]=data.cases[i];
    add(panel,"strong",prompt);
    const tools=actions(panel);
    const response=note(panel);
    response.setAttribute("role","status");
    choices.forEach((text,j)=>button(tools,text,()=>{
      response.textContent=(j===correct?t("Correct. ","درست است. "):t("Review the mechanism. ","سازوکار را بررسی کنید. "))+explanation;
    }));
  });

  {
    const host=lab(15);
    const entries=data.structures.slice(0,4);
    const fields=[
      ["Experimental structure-determination method","روش تعیین ساختار"], ["Reported resolution","تفکیک‌پذیری"],
      ["Principal biological function","کارکرد زیستی"], ["Molecular structural observations","مشاهدات ساختاری"],
      ["Relevant magnetic interaction mechanism","سازوکار برهم‌کنش مغناطیسی"],
      ["Limits of structural interpretation","محدودیت‌های تفسیر ساختار"],
    ];
    const records=stored("worksheet",{});
    const picker=select(group(host),t("Structure","ساختار"),entries.map(entry=>entry.id+" · "+t(entry.label,entry.fa)),render);
    const jump=add(host,"a",t("Go to embedded model","رفتن به مدل سه‌بعدی"));
    const area=group(host);
    const total=results(host,[t("Completed structural observations","بررسی‌های ساختاری تکمیل‌شده")]);
    function update(){
      total(entries.filter(entry=>records[entry.id]?.every(value=>value.trim())).length+" / 4");
    }
    function render(){
      area.replaceChildren();
      const model=entries[+picker.value];
      jump.href="#magnetic-pdb-"+model.id;
      const record=records[model.id]??=Array(fields.length).fill("");
      fields.forEach(([en,fa],i)=>{
        const row=add(area,"label",t(en,fa),"membrane-input");
        const field=add(row,i<3?"input":"textarea");
        if(field.tagName==="TEXTAREA")field.rows=3;
        field.value=record[i];
        field.addEventListener("input",()=>{record[i]=field.value;save("worksheet",records);update();});
      });
      update();
    }
    render();
    button(actions(host),t("Export molecular laboratory notes","دریافت یادداشت‌های ساختاری"),()=>{
      const output=entries.map(({id,label})=>[id+" · "+label,
        ...fields.map(([name],i)=>name+": "+(records[id]?.[i]||""))].join("\n")).join("\n\n");
      download("lesson-2-6-structures.txt",output);
    });
  }

  function viewer(host) {
    const model=data.structures.find(entry=>entry.id===host.dataset.magStructure);
    const chains=Object.values(model.chains);
    const points=chains.flat();
    const center=[0,1,2].map(axis=>points.reduce((sum,p)=>sum+p[axis],0)/points.length);
    const coords=chains.map(chain=>chain.map(point=>point.map((v,i)=>v-center[i])));
    const radius=coords.flat().reduce((extent,point)=>Math.max(extent,Math.hypot(...point)),0);
    const board=add(host,"canvas",undefined,"membrane-graphic rotatable mag-structure");
    board.width=960;
    board.height=555;
    board.setAttribute("role","img");
    board.setAttribute("aria-label",t(model.label,model.fa)+" · "+model.id);
    const ctx=board.getContext("2d");
    note(host,model.method+" · "+model.resolution+" · "+chains.length+t(" protein chains"," زنجیرهٔ پروتئینی"));
    const tools=group(host);
    const axes=[[t("Azimuth","زاویهٔ افقی"),25,-180,180,"°"],[t("Elevation","زاویهٔ عمودی"),20,-90,90,"°"],
      [t("Zoom","بزرگ‌نمایی"),100,55,320,"%"]];
    const values=axes.map(([label,initial,min,max,unit])=>{
      const row=add(tools,"label",undefined,"membrane-input");
      add(row,"span",label);
      const output=add(row,"span",undefined,"magnetic-slider-value");
      const field=add(row,"input");
      Object.assign(field,{type:"range",min,max,value:initial});
      function show(){output.textContent=field.value+unit;field.setAttribute("aria-valuetext",output.textContent);}
      show();
      field.addEventListener("input",()=>{show();draw();});
      return {field,show};
    });
    const residues=Object.entries(model.ligands);
    const options=new Map();
    const ligandColors={HEM:"#d27f29",Iron:"#ee4952",OXY:"#53b7f4",FAD:"#e0a122"};
    const controls=actions(host);
    for(const [name] of residues){
      const row=add(controls,"label",name==="HEM"?"Heme":name==="OXY"?"O₂":name,"membrane-toggle mag-ligand");
      row.style.setProperty("--ligand-color",ligandColors[name]||"#e0a122");
      const checkbox=add(row,"input");
      Object.assign(checkbox,{type:"checkbox",checked:true});
      checkbox.addEventListener("change",draw);
      options.set(name,checkbox);
    }
    if(model.id==="9BPJ"){
      note(host,t("The coordinate model shows the protein cage. The experimental EM map shows the mineral density.",
        "مدل مختصات قفس پروتئینی را نشان می‌دهد. چگالی هستهٔ معدنی در نقشهٔ تجربی دیده می‌شود."));
    }
    const palette=["#377bab","#b96483","#5a9c8b","#9d75b6","#a58b41","#4d9ec2"];
    function draw(){
      const [az,elev,zoom]=values.map(({field})=>+field.value);
      const toRadians=Math.PI/180;
      const a=az*toRadians,e=elev*toRadians;
      const scale=2.45*zoom/radius;
      const ca=Math.cos(a),sa=Math.sin(a),ce=Math.cos(e),se=Math.sin(e);
      function project([x,y,z]){
        return [480+scale*(x*ca+z*sa),277-scale*(y*ce-(z*ca-x*sa)*se)];
      }
      ctx.clearRect(0,0,board.width,board.height);
      ctx.lineWidth=2.6;
      ctx.lineJoin="round";
      coords.forEach((chain,i)=>{
        ctx.beginPath();
        ctx.strokeStyle=palette[i%palette.length];
        let last;
        for(const point of chain){
          const projected=project(point);
          if(last&&Math.hypot(...point.map((v,j)=>v-last[j]))<4.8)ctx.lineTo(...projected);
          else ctx.moveTo(...projected);
          last=point;
        }
        ctx.stroke();
      });
      for(const [name,atoms] of residues){
        if(!options.get(name).checked)continue;
        ctx.fillStyle=ligandColors[name]||"#e0a122";
        for(const atom of atoms){
          const [x,y]=project(atom.map((v,i)=>v-center[i]));
          ctx.beginPath();
          ctx.arc(x,y,name==="Iron"?6:3.3,0,2*Math.PI);
          ctx.fill();
        }
      }
    }
    let drag;
    board.addEventListener("pointerdown",event=>{
      drag=[event.clientX,event.clientY,+values[0].field.value,+values[1].field.value];
      board.setPointerCapture(event.pointerId);
    });
    board.addEventListener("lostpointercapture",()=>{drag=undefined;});
    board.addEventListener("pointermove",event=>{
      if(!drag)return;
      const horizontal=drag[2]+event.clientX-drag[0];
      values[0].field.value=((horizontal+180)%360+360)%360-180;
      values[1].field.value=Math.max(-90,Math.min(90,drag[3]+event.clientY-drag[1]));
      values[0].show();
      values[1].show();
      draw();
    });
    draw();
  }
  const observer=new IntersectionObserver(entries=>{
    entries.filter(entry=>entry.isIntersecting).forEach(({target})=>{
      observer.unobserve(target);
      viewer(target);
    });
  },{rootMargin:"350px"});
  root.querySelectorAll("[data-mag-structure]").forEach(node=>observer.observe(node));

  {
    const host=lab("exam");
    const questions=data.questions;
    const chosen=stored("exam",{});
    let index=0,graded=false;
    const progress=note(host);
    progress.setAttribute("role","status");
    const menu=actions(host);
    const navigation=questions.map((_,i)=>button(menu,String(i+1),()=>{index=i;render();}));
    const view=add(host,"fieldset",undefined,"membrane-question");
    view.lang=t("en","fa");
    view.dir=t("ltr","rtl");
    const tools=actions(host);
    const previous=button(tools,t("Previous","قبلی"),()=>{index--;render();});
    const next=button(tools,t("Next","بعدی"),()=>{index++;render();});
    const submit=button(tools,t("Submit examination","ثبت آزمون"),()=>{graded=true;render();});
    submit.dataset.submitExam="";
    button(tools,reset,()=>{
      Object.keys(chosen).forEach(key=>delete chosen[key]);
      save("exam",chosen);
      index=0;graded=false;render();
    });
    const feedback=note(host);
    feedback.setAttribute("role","status");
    function update(){
      progress.textContent=t("Question ","پرسش ")+(index+1)+" / 20 · "+Object.keys(chosen).length+t(" answered"," پاسخ");
      navigation.forEach((control,i)=>{
        control.setAttribute("aria-pressed",i===index);
        control.classList.toggle("answered",Object.hasOwn(chosen,i));
      });
      const [,correct,options,explanation]=questions[index];
      const score=questions.filter((question,i)=>chosen[i]===question[1]).length;
      feedback.textContent=graded?t("Score ","امتیاز ")+score+" / 20 · "+options[correct]+". "+explanation:"";
    }
    function render(){
      view.replaceChildren();
      const [prompt,,options]=questions[index];
      add(view,"legend",prompt);
      options.forEach((choice,i)=>{
        const row=add(view,"label",undefined,"membrane-choice");
        const field=add(row,"input");
        Object.assign(field,{type:"radio",name:"magnetic-quiz-answer",checked:chosen[index]===i});
        row.append(document.createTextNode(choice));
        field.addEventListener("change",()=>{chosen[index]=i;save("exam",chosen);update();});
      });
      previous.disabled=index===0;
      next.disabled=index===questions.length-1;
      update();
    }
    render();
  }

  function checklist(host,key,entries){
    const checked=new Set(stored(key,[]));
    const show=results(host,[t("Completed","تکمیل‌شده")]);
    const progress=add(host,"progress");
    progress.max=entries.length;
    progress.setAttribute("aria-label",t("Completion","پیشرفت"));
    const fields=entries.map(([container,title],i)=>{
      const row=add(container,"label",title,"membrane-toggle");
      const field=add(row,"input");
      Object.assign(field,{type:"checkbox",checked:checked.has(i)});
      field.addEventListener("change",()=>{
        if(field.checked)checked.add(i);
        else checked.delete(i);
        update();
      });
      return field;
    });
    function update(){
      progress.value=checked.size;
      show(checked.size+" / "+entries.length);
      save(key,[...checked]);
    }
    update();
    const tools=actions(host);
    button(tools,t("Export progress record","دریافت گزارش پیشرفت"),()=>download("lesson-2-6-"+key+".txt",
      entries.map(([,title],i)=>(checked.has(i)?"[x] ":"[ ] ")+title).join("\n")));
    button(tools,reset,()=>{checked.clear();fields.forEach(field=>{field.checked=false;});update();});
  }

  const homework=[...root.querySelectorAll("[data-mag-homework]")];
  checklist(lab("homework"),"homework",homework.map((node,i)=>[node,t("Mark assignment ","تمرین ")+(i+1)+t(" complete"," انجام شد")]));
  const progress=lab("progress");
  let section;
  const entries=[];
  data.milestones.forEach(line=>{
    if(line.startsWith("####")){
      section=add(progress,"fieldset");
      add(section,"legend",line.replace(/^#### \*\*|\*\*$/g,""));
    }else{
      entries.push([section,line]);
    }
  });
  checklist(progress,"milestones",entries);
}

export {mountStudy};
