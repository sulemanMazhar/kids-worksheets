// Saves each marked sheet on this device, sends a copy to a private Google Form and lists weak spots. Used by every online set and results/.
{
const KEY="dd-results";
const load=()=>{try{return JSON.parse(localStorage.getItem(KEY)||"[]")}catch(e){return []}};
const store=l=>{try{localStorage.setItem(KEY,JSON.stringify(l));return true}catch(e){return false}};
const esc=s=>String(s).replace(/[&<>"']/g,c=>`&#${c.charCodeAt(0)};`);
const topic=(title,q)=>title==="Tens and hundreds"?title:/ working$/.test(q)?(q.includes("+")?"Carrying":"Borrowing"):q.includes("☐")?"Missing number":q.includes("nearest")?"Rounding":q.includes(" of ")?"Fractions":q.includes("÷")?"Sharing":q.includes("×")?"Times":q.includes("+")?"Adding":"Taking away";
const day=t=>new Date(t).toLocaleDateString("en-GB",{day:"numeric",month:"short",year:"numeric"});
const mins=r=>r.n===1&&r.t0?Math.max(1,Math.round((r.t1-r.t0)/60000)):0;
const line=w=>`${w[0].replace(/ working$/,w[0].includes("+")?" (carrying)":" (borrowing)")}: put ${w[1]===""?"nothing":w[1]}, answer ${w[2]}`;
const text=r=>[`Worksheet result: Set ${r.set}${r.nm?" · "+r.nm:""}`,`${day(r.t1)} · try ${r.n} · ${r.ok}/${r.of}${mins(r)?` · ${mins(r)} min`:""}`,
  Object.entries(r.tp).map(([k,v])=>`${k} ${v[0]}/${v[1]}`).join(", "),r.bad.length?"Wrong:":"All correct",...r.bad.map(w=>"- "+line(w))].join("\n");
const send=async(t,btn)=>{
  if(navigator.share){try{await navigator.share({text:t});return}catch(e){if(e.name==="AbortError")return}}
  const old=btn.textContent;
  try{await navigator.clipboard.writeText(t);btn.textContent="Copied, now paste it"}catch(e){prompt("Copy this:",t)}
  setTimeout(()=>btn.textContent=old,2500);
};
// Google Form copy: write-only, no key needed, child's name left out. Unsent results retry on the next visit.
const FORM="https://docs.google.com/forms/d/e/1FAIpQLSeq-2mD0NjfZfaPQBBJF-DlWJHx_vJwxORkWMgT6GQxM45qhQ/formResponse";
const live=()=>location.hostname.endsWith("github.io")||window.DD_FORCE;
const stamp=t=>{const d=new Date(t),p=n=>String(n).padStart(2,"0");return `${d.getFullYear()}-${p(d.getMonth()+1)}-${p(d.getDate())} ${p(d.getHours())}:${p(d.getMinutes())}`};
const post=r=>fetch(FORM,{method:"POST",mode:"no-cors",keepalive:true,body:new URLSearchParams({
  "entry.682636045":r.set,"entry.1260972331":stamp(r.t1),"entry.858310360":r.n,"entry.960089226":r.ok,"entry.1353360015":r.of,"entry.1778433238":mins(r)||"",
  "entry.295556163":Object.entries(r.tp).map(([k,v])=>`${k} ${v[0]}/${v[1]}`).join(", "),"entry.1538524017":r.bad.map(line).join("\n")||"All correct"})});
let busy=null;
const flush=()=>busy??=(async()=>{
  let r;
  while(live()&&(r=load().find(x=>!x.up))){
    try{await post(r)}catch(e){break}
    const l=load(),x=l.find(x=>x.set===r.set&&x.t0===r.t0&&x.n===r.n);
    if(x)x.up=1;
    if(!store(l))break;
  }
})().finally(()=>{busy=null});
// one record per marking; marking the same answers again adds nothing
const save=(set,S,D,a,val,shown=(i,x)=>x)=>{
  const r={set,nm:(S.nm||"").trim(),t0:S.t0,t1:S.t1||Date.now(),n:1,ok:0,of:0,tp:{},bad:[]};let i=0,any=false;
  for(const s of D)for(const [q] of s.q){
    const v=val(i),ok=v!==""&&+v===a[i],t=r.tp[topic(s.t,q)]??=[0,0];
    if(v!=="")any=true;r.of++;t[1]++;
    if(ok){r.ok++;t[0]++}else r.bad.push([q,v===""?"":isNaN(+v)?"unfinished":String(shown(i,+v)),String(shown(i,a[i]))]);
    i++;
  }
  if(!any)return;
  const l=load(),same=l.filter(x=>x.set===set&&x.t0===r.t0);
  let saved=true;
  if(!same.some(x=>JSON.stringify(x.bad)===JSON.stringify(r.bad))){r.n=same.length+1;l.push(r);saved=store(l)}
  document.getElementById("ddr")?.remove();
  const box=document.createElement("div");box.id="ddr";box.style.cssText="flex-basis:100%;display:flex;gap:10px 14px;flex-wrap:wrap;align-items:center;font-size:16px";
  box.innerHTML=`<span>${saved?"Result saved ✓":"Couldn't save on this device, so send it"}</span><button type="button" class="alt">Send result</button><a href="../results/" style="color:#fff">All results</a>`;
  if(saved)flush().then(()=>{const up=load().some(x=>x.set===set&&x.t0===r.t0&&x.up&&JSON.stringify(x.bad)===JSON.stringify(r.bad));box.firstChild.textContent=up?"Result saved and sent ✓":"Result saved ✓ It will send next time you're online"});
  else if(live())post(r).then(()=>{box.firstChild.textContent="Result sent ✓"},()=>{});
  box.querySelector("button").onclick=e=>send(text(r),e.target);
  document.querySelector("#res .rc").append(box);
};
window.DD={load,store,esc,day,mins,line,text,send,save,flush};
flush();
}
