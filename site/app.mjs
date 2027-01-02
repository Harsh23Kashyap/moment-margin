const $=id=>document.getElementById(id);
const methods=[['displayed','Displayed Proposition 3','Registered comparison'],['full_public_C','Full-error control','Conventional; public C'],['source_p4','Source Proposition 4','Posthoc source control'],['oracle_known_g','Known-gradient oracle','Clean information; diagnostic'],['exact_single_step','Exact one-step radius','Available at T=1']];
let data=null,index=28,method='displayed',trace=0,playing=null,previousNote='',editorNote='';
const STORE='moment-margin-review-v1',DATA_HASH='42b2dfb84f56d96d270af31a33fc4a8c95312567213b42ca1f372092d7b64b79';
const exp=n=>n===0?'0':Number(n).toExponential(2).replace('e-0','e-').replace('e+0','e+');
const pct=(n,digits=1)=>(100*n).toFixed(digits)+'%';
function current(){return data.cases[index];}
function wilson(k,n){const z=1.959963984540054,p=k/n,den=1+z*z/n,center=(p+z*z/(2*n))/den,rad=z*Math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den;return[center-rad,center+rad];}
function result(c){if(method==='source_p4'){const row=data.posthoc_source_control.rows.find(r=>r.id===c.id);return{...row,wilson95:wilson(row.exceedances,8192)};}return c.methods[method];}
function stop(){clearInterval(playing);playing=null;if($('play')){$('play').textContent='Play first 32';$('play').setAttribute('aria-pressed','false');}}
function choose(i){stop();index=i;trace=0;if(method==='exact_single_step'&&current().T!==1)method='displayed';render();}
function histogram(c,r){
 const h=c.histogram,W=innerWidth<600?340:800,H=260,pad=28,base=216,top=24,maxCount=Math.max(...h.counts),lo=h.edges[0],hi=h.edges.at(-1),x=v=>pad+(v-lo)/(hi-lo)*(W-2*pad),barwidth=(W-2*pad)/h.counts.length;
 let bars='',grid='';for(let i=0;i<h.counts.length;i++){const height=h.counts[i]/maxCount*(base-top);bars+=`<rect class="hist-bar" x="${x(h.edges[i])}" y="${base-height}" width="${Math.max(.5,barwidth-.3)}" height="${height}"/>`;}
 const ticks=W===340?[lo,0,hi]:[lo,lo/2,0,hi/2,hi];for(const v of ticks){const anchor=v===lo?'start':v===hi?'end':'middle';grid+=`<line x1="${x(v)}" x2="${x(v)}" y1="${top}" y2="${base}" stroke="#8b8592" opacity=".35"/><text x="${x(v)}" y="244" text-anchor="${anchor}" fill="currentColor" font-size="13">${exp(v)}</text>`;}
 const left=Math.max(lo,-r.radius),right=Math.min(hi,r.radius);const margin=`<rect x="${x(left)}" y="${top}" width="${Math.max(0,x(right)-x(left))}" height="${base-top}" fill="#7c9e8d" opacity=".2"/>`;
 $('histogram').setAttribute('viewBox',`0 0 ${W} ${H}`);$('histogram').innerHTML=`<title id="hist-title">Saved total-error histogram for ${c.id}; selected radius ${exp(r.radius)} gradient squared units</title>${grid}${margin}<g class="hist-bars">${bars}</g>${r.radius<hi?`<path d="M${x(-r.radius)} ${top}V${base}M${x(r.radius)} ${top}V${base}" class="margin-line" stroke="#425f55" stroke-width="2.5" stroke-dasharray="5 4"/>`:""}<path d="M${pad} ${base}H${W-pad}" stroke="currentColor"/><text x="${pad}" y="16" fill="currentColor" font-size="13">Peak bin: ${maxCount} trajectories</text>`;
 $('hist-caption').textContent=`Total error in gradient² units. Fixed range ±8 analytic standard deviations. Outside the histogram: ${h.underflow} below and ${h.overflow} above. ${r.radius>=hi?'The selected margin extends beyond both plot edges; the shaded area covers this displayed range.':'Dashed lines show the selected symmetric margin.'}`;
}
function matrix(){
 const fractions=data.input_spec.gradient_fractions,steps=data.input_spec.checkpoints;
 $('matrix-caption').textContent=methods.find(x=>x[0]===method)[1]+' — observed exceedance by case';
 $('matrix-head').innerHTML='<tr><th scope="col">Steps</th>'+fractions.map(f=>`<th scope="col">${100*f}% of C</th>`).join('')+'</tr>';
 $('matrix-body').innerHTML=steps.map((t,row)=>'<tr><th scope="row">'+t.toLocaleString()+'</th>'+fractions.map((f,col)=>{const i=row*6+col,c=data.cases[i],r=result(c);return'<td>'+(r?`<button data-case="${i}" class="${r.rate>.05?'bad':'ok'}" aria-label="${t} steps, ${f*100}% of C, ${pct(r.rate)} exceedance" aria-pressed="${i===index}">${pct(r.rate)}</button>`:'Unavailable')+'</td>';}).join('')+'</tr>').join('');
}
function render(){
 if(!data)return;const c=current(),r=result(c);
 const active = document.activeElement;
 const focusKey = ['step','gradient','method','case','trace'].find(key =>
  active?.dataset[key] !== undefined
 );
 const focusValue = focusKey && active.dataset[focusKey];
 $('steps').innerHTML=data.input_spec.checkpoints.map((t,i)=>`<button data-step="${i}" aria-pressed="${t===c.T}">${t.toLocaleString()}</button>`).join('');
 $('gradients').innerHTML=data.input_spec.gradient_fractions.map((f,i)=>`<button data-gradient="${i}" aria-pressed="${f===c.gradient_fraction}">${f*100}%</button>`).join('');
 $('methods').innerHTML=methods.map(([key,title,sub])=>`<button data-method="${key}" aria-pressed="${key===method}" ${key==='exact_single_step'&&c.T!==1?'disabled':''}>${title}<small>${sub}</small></button>`).join('');
 $('case-label').textContent=`${c.id}: g=${exp(c.g)}, T=${c.T.toLocaleString()}, Φ=${exp(c.phi)}. Fixed gradients, independent Gaussian noise.`;
 $('rate').textContent=pct(r.rate);$('rate-detail').textContent=`${r.exceedances.toLocaleString()} / 8,192 saved trajectories`;$('radius').textContent=exp(r.radius);$('interval').textContent=`95% Wilson interval: ${pct(r.wilson95[0],2)}–${pct(r.wilson95[1],2)}`;
 const notes={displayed:'Primary comparison: the larger displayed arXiv v1 Proposition 3 constant, also used in Table 3. Undercoverage here concerns this fixed-gradient bound, not optimizer privacy or trained-model accuracy.',full_public_C:'Conventional full-error control: a Gaussian cross-term margin plus a weighted chi-square margin, with a union bound. Uses public clipping C and may be conservative.',source_p4:'Posthoc comparison: the paper already provides a gradient-dependent Proposition 4. In this fixed deterministic setting its centered target equals the corrected-minus-clean error. This is not a certification of the general adaptive proof.',oracle_known_g:'Diagnostic oracle: uses the known clean gradient magnitude of this authored case. It is not a privacy-safe public calibration method for real private gradients.',exact_single_step:'Ordinary exact-distribution control for one step: a noncentral chi-square probability inversion gives a symmetric radius with 5% actual tail probability. This is not a new method.'};
 $('method-note').textContent=notes[method];histogram(c,r);
 $('traces').innerHTML=Array.from({length:32},(_,i)=>`<button data-trace="${i}" aria-label="Inspect trajectory ${i+1}" aria-pressed="${i===trace}">${i+1}</button>`).join('');
 $('exact-probability').textContent=c.T===1?`At the displayed Proposition 3 radius, the actual single-step exceedance probability is ${pct(c.exact_displayed_tail_normal)}. Normal-interval calculation: ${c.exact_displayed_tail_normal.toPrecision(12)}; independent noncentral chi-square: ${c.exact_displayed_tail_ncx2.toPrecision(12)}.`:'The exact single-step probability check is available at T=1. At longer checkpoints, the displayed rates use all 8,192 saved Gaussian trajectories.';
 $('variance-detail').textContent=`Analytic error variance: ${exp(c.analytic_variance)}. Sample variance: ${exp(c.sample_variance)}. Ratio: ${c.variance_ratio.toFixed(3)}. This is a finite simulation diagnostic, not a fitted uncertainty model.`;
 renderTrace();matrix();
 if(focusKey){
  const replacement = document.querySelector(`[data-${focusKey}="${focusValue}"]`);
  replacement?.focus({preventScroll:true});
 }
}
function renderTrace(){const c=current(),r=result(c),error=c.first32.error[trace];$('trace-title').textContent=`Trajectory ${trace+1} of first 32; original draw order`;$('linear').textContent=exp(c.first32.linear[trace]);$('quadratic').textContent=exp(c.first32.quadratic[trace]);$('total').textContent=exp(error);$('trace-result').textContent=`Absolute error ${exp(Math.abs(error))} ${Math.abs(error)>r.radius?'exceeds':'is within'} the selected margin ${exp(r.radius)}. The full rate uses all 8,192 trajectories.`;document.querySelectorAll('[data-trace]').forEach(b=>b.setAttribute('aria-pressed',String(Number(b.dataset.trace)===trace)));}
function notice(text){$('note-status').textContent=text;}
function exportReview(){const c=current(),review={study:'Moment Margin — arXivv1 fixed-gradient diagnostic',source_hash:DATA_HASH,case:c,selected_method:method,selected_result:result(c),source_control_posthoc:method==='source_p4',selected_trajectory:trace+1,review_note:$('review-note').value,scope:'Authored fixed-gradient Gaussian-noise diagnostic; not trained-model reproduction, privacy failure, or confirmed final-paper erratum.'};const blob=new Blob([JSON.stringify(review,null,2)+'\n'],{type:'application/json'}),url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download=`moment-margin-${c.id}.json`;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);notice('Review exported with source version, assumptions and saved evidence.');}
async function load(){stop();data=null;$('loading').hidden=false;$('error').hidden=true;$('evidence').hidden=true;$('primary').disabled=true;try{const [response,hashResponse]=await Promise.all([fetch('study.json',{cache:'no-store'}),fetch('study.sha256',{cache:'no-store'})]);if(!response.ok||!hashResponse.ok)throw Error('Saved evidence is unavailable.');const buffer=await response.arrayBuffer(),expected=(await hashResponse.text()).trim(),actual=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',buffer)),b=>b.toString(16).padStart(2,'0')).join('');if(actual!==expected||actual!==DATA_HASH)throw Error('Saved evidence failed its integrity check.');data=JSON.parse(new TextDecoder().decode(buffer));if(data.cases.length!==30||data.posthoc_source_control.rows.length!==30)throw Error('Unexpected study schema.');render();$('loading').hidden=true;$('evidence').hidden=false;$('primary').disabled=false;}catch(e){$('loading').hidden=true;$('error').hidden=false;$('error-message').textContent=e.message+' Numerical evidence and export stay hidden until verification succeeds.';}}
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.id==='theme'){const dark=document.documentElement.dataset.theme!=='dark';document.documentElement.dataset.theme=dark?'dark':'light';b.setAttribute('aria-pressed',String(dark));b.textContent=dark?'Light view':'Dark view';return;}if(b.id==='retry'){load();return;}if(!data)return;
 if(b.dataset.step!==undefined)choose(Number(b.dataset.step)*6+index%6);
 if(b.dataset.gradient!==undefined)choose(Math.floor(index/6)*6+Number(b.dataset.gradient));
 if(b.dataset.method){stop();method=b.dataset.method;render();}
 if(b.dataset.case!==undefined)choose(Number(b.dataset.case));
 if(b.dataset.trace!==undefined){stop();trace=Number(b.dataset.trace);renderTrace();}
 if(b.id==='primary'){method='displayed';choose(28);}
 if(b.id==='next'){stop();trace=(trace+1)%32;renderTrace();}
 if(b.id==='reset'){stop();trace=0;renderTrace();}
 if(b.id==='play'){if(playing){stop();return;}if(matchMedia('(prefers-reduced-motion:reduce)').matches){trace=(trace+1)%32;renderTrace();return;}trace=0;renderTrace();b.textContent='Stop trajectories';b.setAttribute('aria-pressed','true');playing=setInterval(()=>{trace++;if(trace>=32){trace=31;stop();}renderTrace();},500);}
 if(b.id==='save-note'){try{localStorage.setItem(STORE,JSON.stringify({index,method,trace,note:$('review-note').value}));notice('Review saved in this browser.');}catch{notice('Browser storage unavailable. Export JSON to keep this review.');}}
 if(b.id==='restore-note'){try{const s=JSON.parse(localStorage.getItem(STORE)||'null');if(!s||!Number.isInteger(s.index)||s.index<0||s.index>=30){notice('No saved review is available.');return;}method=methods.some(x=>x[0]===s.method)?s.method:'displayed';choose(s.index);trace=Math.max(0,Math.min(31,s.trace||0));$('review-note').value=s.note||'';renderTrace();notice('Saved case, margin, trajectory and note restored.');}catch{notice('Saved review could not be read.');}}
 if(b.id==='undo-note'){const now=$('review-note').value;$('review-note').value=previousNote;previousNote=now;notice('Note edit undone.');}
 if(b.id==='clear-note'){try{localStorage.removeItem(STORE);previousNote=$('review-note').value;$('review-note').value='';notice('Saved review cleared.');}catch{notice('Browser storage could not be cleared.');}}
 if(b.id==='export')exportReview();
});
document.addEventListener('focusin',e=>{if(e.target.id==='review-note')previousNote=e.target.value;});
document.addEventListener('click',e=>{if(e.target.closest('#edit-btn'))editorNote=$('review-note')?.value||'';},true);
document.addEventListener('keydown',e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='e')editorNote=$('review-note')?.value||'';},true);
document.addEventListener('study:restore',()=>{stop();if(data){render();$('review-note').value=editorNote;observer.disconnect();observer.observe($('traces'));}});
document.addEventListener('visibilitychange',()=>{if(document.hidden)stop();});
const observer=new IntersectionObserver(entries=>{if(!entries[0].isIntersecting)stop();},{threshold:.1});observer.observe($('traces'));
addEventListener('resize',()=>{if(data)histogram(current(),result(current()));});
$('hero-bars').innerHTML=Array.from({length:40},(_,i)=>{const x=24+i*10,y=145-100*Math.exp(-(((i-19.5)/9)**2)/2);return`<path d="M${x} 145V${y}" stroke="#b3bbc5" opacity=".55"/>`;}).join('');
load();
