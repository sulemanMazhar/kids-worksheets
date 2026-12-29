// Saves each marked sheet on this device and lists weak spots. Used by every online set and results/.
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
  box.querySelector("button").onclick=e=>send(text(r),e.target);
  document.querySelector("#res .rc").append(box);
};
window.DD={load,store,esc,day,mins,line,text,send,save};
}
