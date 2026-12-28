(function(){
"use strict";
const $=(s,r=document)=>r.querySelector(s);
const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const rich=s=>esc(s).replace(/`([^`]+)`/g,"<code>$1</code>");
const QB=window.NSCT_Q||[],C=window.NSCT_C||[];
const CN=Object.fromEntries(C.map(c=>[c.k,c]));
const LV={U:"Understand",A:"Apply",N:"Analyze",E:"Evaluate"};
const shuffle=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};

/* storage: this browser only */
const KEY="nsct-prep-2027";
const blank=()=>({dom:{},mocks:[]});
function load(){try{const v=JSON.parse(localStorage.getItem(KEY));return v&&v.dom&&Array.isArray(v.mocks)?v:blank()}catch(e){return blank()}}
function save(v){try{localStorage.setItem(KEY,JSON.stringify(v))}catch(e){}}
function record(c,ok){const s=load(),d=s.dom[c]=s.dom[c]||{c:0,t:0};d.t++;if(ok)d.c++;save(s)}

function qHTML(q,order,o){
  const opts=order.map((oi,pos)=>{
    let cls="";
    if(o.reveal){if(oi===q.a)cls="right";else if(oi===o.picked)cls="wrong"}else if(oi===o.picked)cls="sel";
    return `<button type="button" class="opt ${cls}" data-oi="${oi}" ${o.reveal?"disabled":""} aria-pressed="${oi===o.picked}"><span class="k">${"ABCD"[pos]}</span><span>${rich(q.o[oi])}</span></button>`}).join("");
  return `<div class="qmeta"><span class="pill info">${esc(CN[q.c].n)}</span><span class="pill warn">${LV[q.l]}</span><span class="note mono" style="margin-left:auto">Q ${o.num} of ${o.total}</span></div>
  <p class="qtext">${rich(q.q)}</p>${q.code?`<pre class="code"><code>${esc(q.code)}</code></pre>`:""}<div class="opts">${opts}</div>`;
}
const top=el=>el.scrollIntoView({block:"start"});

/* ---------- practice ---------- */
const P={sel:"all",count:10,st:null};
function practice(){
  const root=$("#practiceRoot"),st=P.st;
  if(!st){
    const pool=P.sel==="all"?QB:QB.filter(q=>q.c===P.sel);
    root.innerHTML=`<div class="panel stack"><h2 style="font-size:1.3rem">Choose a course</h2><div class="chips" id="pc"><button type="button" class="chip" data-d="all" aria-pressed="${P.sel==="all"}">All courses</button>${C.map(d=>`<button type="button" class="chip" data-d="${d.k}" aria-pressed="${P.sel===d.k}">${esc(d.n)}</button>`).join("")}</div>
    <h3>Number of questions</h3><div class="chips" id="pn">${[5,10,16].map(n=>`<button type="button" class="chip" data-n="${n}" aria-pressed="${P.count===n}">${n}</button>`).join("")}</div>
    <div><button class="btn btn-primary" id="go" type="button">Start ${Math.min(P.count,pool.length)} questions</button></div></div>`;
    root.querySelectorAll("#pc .chip").forEach(b=>b.onclick=()=>{P.sel=b.dataset.d;practice()});
    root.querySelectorAll("#pn .chip").forEach(b=>b.onclick=()=>{P.count=+b.dataset.n;practice()});
    $("#go").onclick=()=>{const qs=shuffle(pool).slice(0,P.count);P.st={qs,ord:qs.map(()=>shuffle([0,1,2,3])),i:0,picked:null,score:0};practice();top(root)};
    return;
  }
  if(st.i>=st.qs.length){
    const n=st.qs.length;
    root.innerHTML=`<div class="qcard"><h2>${n?`${st.score} of ${n} correct`:"Session ended"}</h2><p class="lede">${!n?"No questions were answered.":st.score/n>=.6?"Good. Try a weaker course next, or a timed mock.":"Note what each miss had in common, read that section of the guide, then try again."}</p><div class="qnav"><button class="btn btn-ghost" type="button" id="again">Choose another set</button><a class="btn btn-primary" href="progress.html">See my progress</a></div></div>`;
    $("#again").onclick=()=>{P.st=null;practice()};return;
  }
  const q=st.qs[st.i],rev=st.picked!=null,ok=st.picked===q.a;
  root.innerHTML=`<div class="progress" aria-hidden="true"><div style="width:${st.i/st.qs.length*100}%"></div></div>
  <div class="qcard">${qHTML(q,st.ord[st.i],{picked:st.picked,reveal:rev,num:st.i+1,total:st.qs.length})}
  ${rev?`<div class="explain ${ok?"":"bad"}" role="status"><b>${ok?"Correct.":"Not quite."}</b> ${rich(q.e)}</div>`:""}
  <div class="qnav"><button class="btn btn-ghost btn-sm" type="button" id="quit">End session</button>${rev?`<button class="btn btn-primary" type="button" id="next">${st.i+1<st.qs.length?"Next question":"See results"}</button>`:`<span class="note">Choose an answer</span>`}</div></div>`;
  root.querySelectorAll(".opt").forEach(b=>b.onclick=()=>{if(st.picked!=null)return;st.picked=+b.dataset.oi;const g=st.picked===q.a;if(g)st.score++;record(q.c,g);practice()});
  const n=$("#next");if(n){n.onclick=()=>{st.i++;st.picked=null;practice()};n.focus()}
  $("#quit").onclick=()=>{st.qs=st.qs.slice(0,st.i+(rev?1:0));st.i=st.qs.length;practice()};
}

/* ---------- mock ---------- */
const MODES=[{per:2,min:40,name:"Diagnostic",d:"Two questions from each course. Use it first, to find your weak areas."},{per:4,min:80,name:"Two-thirds",d:"Four questions from each course. Builds pace and stamina."},{per:6,min:120,name:"Full length",d:"Six from each course, at two minutes a question, like the official pace."}];
const M={st:null,t:null,ask:false,res:null};
const clock=ms=>{const s=Math.max(0,Math.ceil(ms/1000)),h=Math.floor(s/3600),m=Math.floor(s%3600/60);return (h?h+":"+String(m).padStart(2,"0"):m)+":"+String(s%60).padStart(2,"0")};
function startMock(m){
  const qs=C.flatMap(c=>shuffle(QB.filter(q=>q.c===c.k)).slice(0,m.per)); // one block per course, as in the framework
  M.st={m,qs,ord:qs.map(()=>shuffle([0,1,2,3])),ans:qs.map(()=>null),flag:qs.map(()=>false),i:0,end:Date.now()+m.min*6e4};
  M.ask=false;M.res=null;clearInterval(M.t);M.t=setInterval(tick,1000);mock();top($("#mockRoot"));
}
function tick(){if(!M.st)return;const l=M.st.end-Date.now();if(l<=0)return finish();const e=$("#tm");if(e){e.textContent=clock(l);e.classList.toggle("low",l<3e5)}}
function finish(){
  const st=M.st,per={};clearInterval(M.t);
  st.qs.forEach((q,i)=>{const p=per[q.c]=per[q.c]||{c:0,t:0},ok=st.ans[i]===q.a;p.t++;if(ok)p.c++;record(q.c,ok)});
  const ok=st.qs.filter((q,i)=>st.ans[i]===q.a).length,score=Math.round(ok/st.qs.length*100),s=load();
  s.mocks.unshift({at:Date.now(),mode:st.m.name,score,ok,n:st.qs.length});s.mocks=s.mocks.slice(0,30);save(s);
  M.res={st,per,ok,score};M.st=null;mock();top($("#mockRoot"));
}
function mock(){
  const root=$("#mockRoot");if(M.res)return result(root);const st=M.st;
  if(!st){
    root.innerHTML=`<div class="modes">${MODES.map((m,i)=>`<button class="mode" type="button" data-m="${i}"><span class="eyebrow">${m.name}</span><span class="big mono">${m.per*10}<span style="font-size:1rem;font-weight:500;color:var(--muted)"> questions</span></span><p>${m.d}</p><span class="spec"><span class="pill info">${m.min} minutes</span><span class="pill good">No negative marking</span></span></button>`).join("")}</div>`;
    root.querySelectorAll(".mode").forEach(b=>b.onclick=()=>startMock(MODES[+b.dataset.m]));return;
  }
  const q=st.qs[st.i],done=st.ans.filter(a=>a!=null).length,left=st.qs.length-done;
  root.innerHTML=`<div class="exam"><div class="qcard">${qHTML(q,st.ord[st.i],{picked:st.ans[st.i],reveal:false,num:st.i+1,total:st.qs.length})}
   <div class="qnav"><button class="btn btn-ghost btn-sm" type="button" id="prev" ${st.i?"":"disabled"}>Previous</button><button class="btn btn-ghost btn-sm" type="button" id="flag" aria-pressed="${st.flag[st.i]}">${st.flag[st.i]?"Unflag":"Flag for review"}</button><button class="btn btn-primary btn-sm" type="button" id="next">${st.i+1<st.qs.length?"Next":"Review and submit"}</button></div></div>
   <aside class="side"><div class="panel stack" style="gap:12px"><div><span class="eyebrow">Time left</span><div class="timer" id="tm">${clock(st.end-Date.now())}</div></div>
   <div class="note mono">${done} of ${st.qs.length} answered</div><div class="palette" aria-label="Question palette">${st.qs.map((_,i)=>`<button type="button" data-j="${i}" class="${st.ans[i]!=null?"ans":""} ${st.flag[i]?"flag":""} ${i===st.i?"cur":""}" aria-label="Question ${i+1}${st.ans[i]!=null?", answered":""}${st.flag[i]?", flagged":""}">${i+1}</button>`).join("")}</div>
   ${M.ask?`<div class="confirm"><b>Submit now?</b><span class="note">${left?`${left} unanswered. There is no penalty for guessing.`:"All questions are answered."}</span><div class="btns"><button class="btn btn-primary btn-sm" type="button" id="yes">Submit test</button><button class="btn btn-ghost btn-sm" type="button" id="no">Keep working</button></div></div>`:`<button class="btn btn-ghost btn-sm" type="button" id="sub">Submit test</button>`}</div></aside></div>`;
  root.querySelectorAll(".opt").forEach(b=>b.onclick=()=>{const v=+b.dataset.oi;st.ans[st.i]=st.ans[st.i]===v?null:v;mock()});
  root.querySelectorAll(".palette button").forEach(b=>b.onclick=()=>{st.i=+b.dataset.j;mock()});
  $("#prev").onclick=()=>{st.i--;mock()};$("#flag").onclick=()=>{st.flag[st.i]=!st.flag[st.i];mock()};
  $("#next").onclick=()=>{if(st.i+1<st.qs.length)st.i++;else M.ask=true;mock()};
  if($("#sub"))$("#sub").onclick=()=>{M.ask=true;mock()};
  if($("#yes")){$("#yes").onclick=finish;$("#no").onclick=()=>{M.ask=false;mock()}}
}
function result(root){
  const {st,per,ok,score}=M.res;
  const weak=C.filter(c=>per[c.k]).sort((a,b)=>per[a.k].c/per[a.k].t-per[b.k].c/per[b.k].t);
  const miss=st.qs.map((q,i)=>({q,p:st.ans[i],i})).filter(x=>x.p!==x.q.a);
  root.innerHTML=`<div class="panel stack"><span class="eyebrow">${esc(st.m.name)} mock</span><h2>${score}% · ${ok} of ${st.qs.length} correct</h2><p class="lede">${score>=50?"This is above 50%, the pass line used in the 2026 report.":"This is below 50%, the pass line used in the 2026 report."} The questions here are not real NSCT items, so treat the score as a guide to what to revise and not as a prediction.</p><div><button class="btn btn-primary" type="button" id="again">Take another mock</button></div></div>
  <div class="panel stack"><h3>By course, weakest first</h3><div class="tscroll"><table><thead><tr><th>Course</th><th class="num">Correct</th><th>Next step</th></tr></thead><tbody>${weak.map(c=>`<tr><td>${esc(c.n)}</td><td class="num">${per[c.k].c}/${per[c.k].t}</td><td><a href="courses/${c.s}.html">Study guide</a></td></tr>`).join("")}</tbody></table></div></div>
  <div class="stack"><h3>Questions to review (${miss.length})</h3><div class="review">${miss.map(x=>`<div class="ritem"><div class="qmeta"><span class="pill info">${esc(CN[x.q.c].n)}</span><span class="note mono" style="margin-left:auto">Q ${x.i+1}</span></div><p style="font-weight:500">${rich(x.q.q)}</p>${x.q.code?`<pre class="code"><code>${esc(x.q.code)}</code></pre>`:""}<p class="ans">Your answer: <b style="color:var(--rose)">${x.p==null?"Not answered":rich(x.q.o[x.p])}</b></p><p class="ans">Correct: <b style="color:var(--jade)">${rich(x.q.o[x.q.a])}</b></p><p class="note">${rich(x.q.e)}</p></div>`).join("")||`<p class="note">No mistakes. Well done.</p>`}</div></div>`;
  $("#again").onclick=()=>{M.res=null;mock()};
}

/* ---------- progress ---------- */
let ask=false;
function progress(){
  const root=$("#progressRoot"),s=load(),rows=C.map(c=>({c,p:s.dom[c.k]||{c:0,t:0}})),t=rows.reduce((a,r)=>a+r.p.t,0),k=rows.reduce((a,r)=>a+r.p.c,0);
  root.innerHTML=`${t?`<div class="stats"><div class="stat"><b>${t}</b><span>questions answered</span></div><div class="stat"><b>${Math.round(k/t*100)}%</b><span>overall accuracy</span></div><div class="stat"><b>${s.mocks.length}</b><span>mock tests</span></div><div class="stat"><b>${s.mocks.length?Math.max(...s.mocks.map(m=>m.score))+"%":"–"}</b><span>best mock</span></div></div>`:`<div class="panel stack"><h3>Nothing recorded yet</h3><p>Take the 20-question diagnostic mock and your accuracy by course will appear here.</p><div><a class="btn btn-primary" href="mock.html">Go to mock tests</a></div></div>`}
  <div class="panel"><div class="tscroll"><table><thead><tr><th>Course</th><th class="num">Answered</th><th class="num">Accuracy</th><th>Status</th></tr></thead><tbody>${rows.map(({c,p})=>{const v=p.t?p.c/p.t*100:null;return `<tr><td><a href="courses/${c.s}.html">${esc(c.n)}</a></td><td class="num">${p.t}</td><td class="num">${v==null?"–":Math.round(v)+"%"}</td><td>${v==null?'<span class="pill info">Not started</span>':v>=65?'<span class="pill good">Strong</span>':v>=50?'<span class="pill warn">Borderline</span>':'<span class="pill bad">Needs work</span>'}</td></tr>`}).join("")}</tbody></table></div></div>
  ${s.mocks.length?`<div class="panel stack"><h3>Mock history</h3><div class="tscroll"><table><thead><tr><th>Date</th><th>Test</th><th class="num">Score</th></tr></thead><tbody>${s.mocks.map(m=>`<tr><td>${new Date(m.at).toLocaleDateString("en-GB",{day:"numeric",month:"short",year:"numeric"})}</td><td>${esc(m.mode)}</td><td class="num">${+m.score}%</td></tr>`).join("")}</tbody></table></div></div>`:""}
  ${t?ask?`<div class="confirm"><b>Erase all saved progress from this browser?</b><div class="btns"><button class="btn btn-primary btn-sm" type="button" id="y">Erase progress</button><button class="btn btn-ghost btn-sm" type="button" id="n">Cancel</button></div></div>`:`<div><button class="btn btn-ghost btn-sm" type="button" id="r">Reset progress</button></div>`:""}`;
  if($("#r"))$("#r").onclick=()=>{ask=true;progress()};
  if($("#y")){$("#y").onclick=()=>{save(blank());ask=false;progress()};$("#n").onclick=()=>{ask=false;progress()}}
}

/* ---------- Part B self-scoring tool (level rules follow section 3.2.4 of the HEC framework) ---------- */
const R=[
 {k:"C1",n:"Knowledge and abstraction",w:20,i:["Splits the system into sub-systems","Asks for explicit models (data flow, states, risk, network)","Asks for a quantitative or scientific basis","Uses knowledge from my discipline correctly","Turns stakeholder needs into measurable targets"]},
 {k:"C2",n:"Problem formulation",w:25,i:["Frames the whole problem, not just “build an app”","Treats the cause of the past failure as unknown and asks for evidence","Names at least three conflicts between requirements","Identifies stakeholders, including weaker voices and possible bad actors","Separates facts, assumptions and unknowns, and asks for sources","Gives priorities or rules for deciding trade-offs"]},
 {k:"C3",n:"Design and evaluation",w:25,i:["Covers the full chain, including working without power or network","Asks for at least two designs to be compared","Defines measures or acceptance tests","Covers safety: failure modes, human approval, false or forged data","Covers society and culture: language, literacy, trust, fairness","Covers environment and law","Fits the budget, time and staff"]},
 {k:"C4",n:"Tools and limitations",w:20,i:["Asks for specific, fitting tools or techniques","Asks for each choice to be justified against alternatives","Requires the limitations of each tool","Asks for adaptation where ready-made tools fail","Asks how the tools will be validated","Recognises that the AI assistant itself can be wrong"]},
 {k:"C5",n:"Prompt craft",w:10,i:["States role, context and goal","Is structured and unambiguous","Specifies the output wanted","Asks for assumptions, questions or uncertainty to be stated","Refers to the scenario without copying it"]}];
function level(k,s){const n=s.filter(Boolean).length;
  if(!n)return 0;
  if(k==="C1")return n>=4?(s[1]&&s[2]?4:3):n===3?(s[1]?3:2):n;
  if(k==="C2")return n>=5?(s[1]&&s[2]?4:3):n===4?(s[1]||s[2]?3:2):n>=2?2:1;
  if(k==="C3")return n>=6?(s[2]&&s[3]&&s[4]?4:3):n>=4?(s[2]&&(s[3]||s[4])?3:2):n>=2?2:1;
  if(k==="C4")return n>=5?(s[2]?4:3):n===4?(s[2]?3:2):n>=2?2:1;
  return n===5?4:n===4?3:n===3?2:1}
window.NSCT_LEVEL=level;
function tool(){
  const root=$("#promptTool");let end=0,h=null;
  root.innerHTML=`<div class="toolbar"><button class="btn btn-primary btn-sm" type="button" id="ts">Start 30-minute timer</button><span class="timer" id="tt" style="font-size:1.4rem" aria-live="off">30:00</span><span class="note mono" id="wc">0 words</span></div>
  <label for="ta"><b>Your prompt</b> <span class="note">Stays on this page. It is not saved or sent.</span></label><textarea id="ta" placeholder="I am a … graduate on a team designing …"></textarea>
  <p>When you finish, tick only the points your own words clearly make. Be strict: copied text and tool names without a purpose do not count.</p>
  ${R.map(r=>`<fieldset><legend>${r.k} ${r.n} (${r.w} marks): <span id="s${r.k}" class="mono">0</span></legend>${r.i.map((t,j)=>`<label class="ck"><input type="checkbox" data-c="${r.k}" data-j="${j}"><span>${t}</span></label>`).join("")}</fieldset>`).join("")}
  <div class="count"><b id="tot" aria-live="polite"></b><span class="note">A self-check, not an official score. A clear technical error would limit C1–C5 to level 3.</span></div>`;
  $("#ta").oninput=e=>{const n=(e.target.value.match(/\S+/g)||[]).length;$("#wc").textContent=n+(n===1?" word":" words")};
  $("#ts").onclick=()=>{end=Date.now()+18e5;clearInterval(h);$("#ts").textContent="Restart timer";h=setInterval(()=>{const l=end-Date.now();$("#tt").textContent=l<=0?"Time is up":clock(l);$("#tt").classList.toggle("low",l<3e5);if(l<=0)clearInterval(h)},500)};
  const calc=()=>{let tot=0;R.forEach(r=>{const s=r.i.map((_,j)=>root.querySelector(`[data-c=${r.k}][data-j="${j}"]`).checked),m=r.w*level(r.k,s)/4;$("#s"+r.k).textContent=m;tot+=m});
    $("#tot").textContent=`${tot} / 100 · ${tot>=80?"Distinguished":tot>=65?"Proficient":tot>=50?"Competent":"Not yet competent"}`};
  root.addEventListener("change",calc);calc();
}

/* ---------- days to test ---------- */
const d=$("#days");if(d){const n=Math.ceil((Date.UTC(2027,0,22,19)-Date.now())/864e5);d.textContent=n>1?n+" days to go":n===1?"1 day to go":n>-2?"Test days: 23–24 January":"The January 2027 sitting has finished"}
if($("#practiceRoot")){const c=new URLSearchParams(location.search).get("course");if(CN[c])P.sel=c;practice()}
if($("#mockRoot"))mock();
if($("#progressRoot"))progress();
if($("#promptTool"))tool();
})();
