(() => {
'use strict';
const $ = (s, root=document) => root.querySelector(s);
const $$ = (s, root=document) => [...root.querySelectorAll(s)];
const STORE = 'lu-drive-v2:';
const store = {
  get(k, fallback=null){try{const v=localStorage.getItem(STORE+k);return v===null?fallback:JSON.parse(v)}catch(_){return fallback}},
  set(k,v){try{localStorage.setItem(STORE+k,JSON.stringify(v))}catch(_){}},
  remove(k){try{localStorage.removeItem(STORE+k)}catch(_){}},
  clear(){try{Object.keys(localStorage).filter(k=>k.startsWith(STORE)||k.startsWith('lu-drive-v1:')).forEach(k=>localStorage.removeItem(k))}catch(_){}}
};
const canon = s => (s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]/g,'');
const esc = s => String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

// Auto-enhance 3+ column tables into clean stacked cards on mobile
$$('.table-wrap table').forEach(tbl=>{
  const headers=$$('thead th',tbl).map(th=>th.textContent.trim());
  if(headers.length>=3){
    tbl.classList.add('mobile-cards');
    $$('tbody tr',tbl).forEach(tr=>{
      $$('td',tr).forEach((td,i)=>{if(headers[i]) td.setAttribute('data-label',headers[i])});
    });
  }
});

// Navigation, active section tracking, dynamic topbar & back-to-top
const sections = $$('[data-nav]');
$('#main-nav').innerHTML = sections.map(s=>`<a class="nav-link" href="#${s.id}"><span class="nav-icon">${s.dataset.icon||'•'}</span><span>${s.dataset.nav}</span></a>`).join('');
const closeNav=()=>{document.body.classList.remove('nav-open');$('#menu-toggle').setAttribute('aria-expanded','false')};
$('#menu-toggle').addEventListener('click',()=>{const open=document.body.classList.toggle('nav-open');$('#menu-toggle').setAttribute('aria-expanded',String(open))});
$('#menu-close')?.addEventListener('click',closeNav);
$('#nav-backdrop').addEventListener('click',closeNav);
$$('.nav-link').forEach(a=>a.addEventListener('click',closeNav));

const topbarTitle=$('#topbar-title');
const topbarProg=$('#topbar-progress-fill');
const backToTop=$('#back-to-top');
backToTop?.addEventListener('click',()=>window.scrollTo({top:0,behavior:'smooth'}));

let scrollQueued=false;
function activeNav(){
  let current=sections[0]; const y=window.scrollY+145;
  sections.forEach(s=>{if(s.offsetTop<=y) current=s});
  $$('.nav-link').forEach(a=>a.classList.toggle('active',a.getAttribute('href')==='#'+current.id));
  if(topbarTitle){
    topbarTitle.textContent = current.id==='start' ? 'Drive Luxembourg · Category B' : current.dataset.nav;
  }
  if(topbarProg){
    const maxScroll=Math.max(1,document.documentElement.scrollHeight-window.innerHeight);
    topbarProg.style.width=`${Math.min(100,Math.max(0,window.scrollY/maxScroll*100))}%`;
  }
  if(backToTop){
    backToTop.classList.toggle('visible', window.scrollY>600);
  }
  scrollQueued=false;
}
window.addEventListener('scroll',()=>{if(!scrollQueued){scrollQueued=true;requestAnimationFrame(activeNav)}},{passive:true});
window.addEventListener('resize',activeNav);activeNav();

// Theme (with dynamic mobile browser theme-color)
const savedTheme=store.get('theme');
const preferred=savedTheme||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');
function applyTheme(t){
  document.body.dataset.theme=t;
  const meta=$('meta[name="theme-color"]');
  if(meta) meta.setAttribute('content', t==='dark'?'#061b25':'#092c3c');
}
applyTheme(preferred);
function toggleTheme(){const next=document.body.dataset.theme==='dark'?'light':'dark';applyTheme(next);store.set('theme',next)}
$('#theme-toggle').addEventListener('click',toggleTheme);$('#theme-toggle-mobile').addEventListener('click',toggleTheme);

// Persistent lesson and checklist state
let completed=store.get('completed',[]);
function updateProgress(){
  $('#progress-number').textContent=`${completed.length} / 12`;
  $('#progress-bar').style.width=`${completed.length/12*100}%`;
  $$('[data-complete]').forEach(btn=>{const done=completed.includes(btn.dataset.complete);btn.classList.toggle('completed',done);btn.textContent=done?'✓ Lesson completed':'Mark lesson complete';btn.setAttribute('aria-pressed',String(done))});
  refreshDashboard();
}
$$('[data-complete]').forEach(btn=>btn.addEventListener('click',()=>{const id=btn.dataset.complete;completed=completed.includes(id)?completed.filter(x=>x!==id):[...completed,id];store.set('completed',completed);updateProgress()}));
$$('.check-grid input[type="checkbox"]').forEach((box,i)=>{const key='check-'+i;box.checked=!!store.get(key,false);box.addEventListener('change',()=>store.set(key,box.checked))});

// Interactive Mini-Lab 1: Stopping-Distance Simulator (Lesson 3)
(function initStopLab(){
  const slider=$('#stop-speed-slider');
  if(!slider)return;
  let surface=1;
  function update(){
    const v=+slider.value;
    const react=Math.round((v/10)*3);
    const brake=Math.round(((v/10)**2)*surface);
    const total=react+brake;
    $('#stop-speed-val').textContent=String(v);
    $('#stop-react-m').textContent=`${react} m`;
    $('#stop-brake-m').textContent=`${brake} m`;
    $('#stop-total-m').textContent=`${total} m`;
    const scaleMax=Math.max(total, 160);
    $('#stop-bar-react').style.width=`${Math.min(100,react/scaleMax*100)}%`;
    $('#stop-bar-brake').style.width=`${Math.min(100-Math.min(100,react/scaleMax*100),brake/scaleMax*100)}%`;
  }
  slider.addEventListener('input',update);
  $$('#stop-lab [data-surface]').forEach(btn=>btn.addEventListener('click',()=>{
    surface=parseFloat(btn.dataset.surface)||1;
    $$('#stop-lab [data-surface]').forEach(b=>b.classList.toggle('active',b===btn));
    update();
  }));
  update();
})();

// Interactive Mini-Lab 2: Blue Parking Disc Trainer (Lesson 9)
(function initDiscLab(){
  const timeIn=$('#disc-time-input');
  const limitSel=$('#disc-limit');
  if(!timeIn||!limitSel)return;
  const fmt=mins=>{
    const m=((mins%1440)+1440)%1440;
    return `${String(Math.floor(m/60)).padStart(2,'0')}:${String(m%60).padStart(2,'0')}`;
  };
  function update(){
    const parts=(timeIn.value||'14:07').split(':');
    const h=parseInt(parts[0],10)||0, m=parseInt(parts[1],10)||0;
    const arrival=h*60+m;
    // Luxembourg Model 7a: point arrow to the NEXT half-hour mark after arrival
    const setMins=(Math.floor(arrival/30)+1)*30;
    const limit=parseInt(limitSel.value,10)||120;
    const leaveMins=setMins+limit;
    const setStr=fmt(setMins), leaveStr=fmt(leaveMins), arrStr=fmt(arrival);
    $('#disc-window').textContent=setStr;
    $('#disc-set-val').textContent=setStr;
    $('#disc-leave-val').textContent=leaveStr;
    $('#disc-note').textContent=`Arriving at ${arrStr} sets the disc to the next half-hour mark (${setStr}). With a ${limit/60} h limit, you must move the vehicle by ${leaveStr}.`;
  }
  timeIn.addEventListener('input',update);
  limitSel.addEventListener('change',update);
  update();
})();

// French-on-signs glossary search
const glossaryInput=$('#glossary-search');
if(glossaryInput){
  glossaryInput.addEventListener('input',()=>{
    const q=canon(glossaryInput.value);
    $$('#glossary-grid .glossary-item').forEach(el=>{el.hidden=!!q&&!canon(el.dataset.g+' '+el.textContent).includes(q)});
  });
}

// Sign atlas filtering, starred bookmarks, swipeable detail dialog & sign asset lookup
const atlas=$('#sign-atlas');
const signIndex={};
const atlasCards=$$('.sign-card',atlas);
atlasCards.forEach(card=>{
  const code=card.dataset.code;
  signIndex[canon(code)]={code,family:card.dataset.family,title:card.dataset.title,meaning:card.dataset.meaning,src:$('img',card).getAttribute('src')};
});
let savedSigns=new Set(store.get('savedSigns',[]));
let family='all', recognition=false, dialogCards=[], dialogIdx=0, dialogRevealed=true;

function persistSavedSigns(){
  store.set('savedSigns',[...savedSigns]);
  syncStarUI();
  refreshSetupMeta();
  refreshDashboard();
}
function toggleStarCode(code){
  const k=canon(code);
  if(savedSigns.has(k)) savedSigns.delete(k); else savedSigns.add(k);
  persistSavedSigns();
  if(family==='saved') filterSigns();
}
function syncStarUI(){
  const count=savedSigns.size;
  const chipCnt=$('#saved-chip-count');
  if(chipCnt) chipCnt.textContent=String(count);
  atlasCards.forEach(card=>{
    const isStar=savedSigns.has(canon(card.dataset.code));
    const btn=$('.card-star',card);
    if(btn){
      btn.classList.toggle('starred',isStar);
      btn.textContent=isStar?'★':'☆';
      btn.setAttribute('aria-pressed',String(isStar));
    }
  });
  if(dialog.open && dialogCards[dialogIdx]){
    const isStar=savedSigns.has(canon(dialogCards[dialogIdx].dataset.code));
    const dbtn=$('#sign-star');
    if(dbtn){
      dbtn.classList.toggle('starred',isStar);
      dbtn.textContent=isStar?'★':'☆';
      dbtn.setAttribute('aria-pressed',String(isStar));
    }
  }
}

function visibleAtlasCards(){return atlasCards.filter(c=>!c.hidden)}

function filterSigns(){
  const q=canon($('#sign-search').value);let visible=0;
  atlasCards.forEach(card=>{
    const matchesFamily=family==='all'||(family==='saved'?savedSigns.has(canon(card.dataset.code)):card.dataset.family===family);
    const matchesQuery=!q||canon(card.dataset.search).includes(q);
    card.hidden=!(matchesFamily&&matchesQuery);if(!card.hidden)visible++;
  });
  $('#atlas-count').textContent=family==='saved'&&visible===0
    ?'No saved signs yet · tap ☆ on any sign card or in the viewer to bookmark hard signs'
    :`${visible} of ${atlasCards.length} signs & panels shown${recognition?' · tap a sign to test & swipe through':''}`;
}
$('#sign-search').addEventListener('input',filterSigns);
$$('#sign-filters .chip').forEach(btn=>btn.addEventListener('click',()=>{
  family=btn.dataset.family;
  $$('#sign-filters .chip').forEach(x=>x.classList.toggle('active',x===btn));
  btn.scrollIntoView({behavior:'smooth',inline:'center',block:'nearest'});
  filterSigns();
}));
$('#dash-saved-link')?.addEventListener('click',()=>{
  if(savedSigns.size>0){
    const savedChip=$('#sign-filters .chip[data-family="saved"]');
    if(savedChip) savedChip.click();
  }
});
function syncRecognitionAccessibility(){
  atlasCards.forEach(card=>{
    const img=$('img',card);
    if(recognition){
      card.setAttribute('aria-label','Open sign to identify');
      if(img) img.setAttribute('alt','Road sign');
    }else{
      card.setAttribute('aria-label',`Open ${card.dataset.code}: ${card.dataset.title}`);
      if(img) img.setAttribute('alt',`${card.dataset.code}: ${card.dataset.title}`);
    }
  });
}
$('#recognition-toggle').addEventListener('click',()=>{
  recognition=!recognition;
  atlas.classList.toggle('practice',recognition);
  $('#recognition-toggle').setAttribute('aria-pressed',String(recognition));
  $('#recognition-toggle').textContent=recognition?'Show all':'Recognition';
  syncRecognitionAccessibility();
  filterSigns();
});

const dialog=$('#sign-dialog');
function renderSignDialog(){
  const card=dialogCards[dialogIdx];
  if(!card)return;
  $('#sign-dialog-pos').textContent=`${dialogIdx+1} / ${dialogCards.length}`;
  const imgSrc=$('img',card).getAttribute('src');
  const showMeta=!recognition||dialogRevealed;
  const imgAlt=showMeta?`${esc(card.dataset.code)} sign enlarged`:'Road sign to identify';
  $('#sign-dialog-content').innerHTML=`<img src="${imgSrc}" alt="${imgAlt}">${showMeta?`<span class="sign-code">${esc(card.dataset.code)}</span><h3>${esc(card.dataset.title)}</h3><p>${esc(card.dataset.meaning)}</p>`:'<p class="small" style="text-align:center;margin:8px 0">Name this sign in your head, then tap Reveal.</p>'}`;
  $('#sign-reveal').hidden=showMeta;
  $('#sign-prev').disabled=dialogIdx<=0;
  $('#sign-next').disabled=dialogIdx>=dialogCards.length-1;
  syncStarUI();
}
function openSignCard(card){
  dialogCards=visibleAtlasCards();
  dialogIdx=Math.max(0,dialogCards.indexOf(card));
  dialogRevealed=!recognition;
  if(dialog.showModal){if(!dialog.open)dialog.showModal()}else dialog.setAttribute('open','');
  renderSignDialog();
}
function stepSignDialog(delta){
  const next=dialogIdx+delta;
  if(next<0||next>=dialogCards.length)return;
  dialogIdx=next;
  dialogRevealed=!recognition;
  renderSignDialog();
}
atlasCards.forEach(card=>{
  card.tabIndex=0;card.setAttribute('role','button');card.setAttribute('aria-label',`Open ${card.dataset.code}: ${card.dataset.title}`);
  const starBtn=$('.card-star',card);
  starBtn?.addEventListener('click',e=>{e.stopPropagation();toggleStarCode(card.dataset.code)});
  card.addEventListener('click',()=>openSignCard(card));
  card.addEventListener('keydown',e=>{if(e.target.closest('.card-star'))return;if(e.key==='Enter'||e.key===' '){e.preventDefault();openSignCard(card)}});
});
$('#sign-star')?.addEventListener('click',()=>{if(dialogCards[dialogIdx]) toggleStarCode(dialogCards[dialogIdx].dataset.code)});
$('#sign-prev').addEventListener('click',()=>stepSignDialog(-1));
$('#sign-next').addEventListener('click',()=>stepSignDialog(1));
$('#sign-reveal').addEventListener('click',()=>{dialogRevealed=true;renderSignDialog()});
$('.dialog-close').addEventListener('click',()=>dialog.close());
dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close()});
// Touch swipe left/right inside Sign Detail dialog
let touchStartX=0,touchStartY=0;
dialog.addEventListener('touchstart',e=>{if(e.touches.length===1){touchStartX=e.touches[0].clientX;touchStartY=e.touches[0].clientY}},{passive:true});
dialog.addEventListener('touchend',e=>{
  if(!e.changedTouches.length)return;
  const dx=e.changedTouches[0].clientX-touchStartX;
  const dy=e.changedTouches[0].clientY-touchStartY;
  if(Math.abs(dx)>52 && Math.abs(dx)>Math.abs(dy)*1.3){stepSignDialog(dx<0?1:-1)}
},{passive:true});

// Timed Training Question Engine + Visual Scenarios + Mistake Bank + Auto-Save/Resume
const allQuestions=JSON.parse($('#question-data').textContent);
const svgLibrary=JSON.parse($('#svg-library').textContent);
const MODULE_META={
  'TC-Code':{name:'Tronc Commun · Code',target:8,cap:3},
  'TC-Signs':{name:'Tronc Commun · Signs',target:8,cap:3},
  'TC-Priority':{name:'Tronc Commun · Priority',target:8,cap:2},
  'PS-Code':{name:'Specific B · Code',target:15,cap:6},
  'PS-Signs':{name:'Specific B · Signs',target:15,cap:6}
};
const MODULE_ORDER=['TC-Code','TC-Signs','TC-Priority','PS-Code','PS-Signs'];

let selectedMode='snca',session=null,tick=null,pendingConfirmAction=null,saveTick=0;
const topics=[...new Set(allQuestions.map(q=>q.t))].sort();
$('#quiz-topic').innerHTML=topics.map(t=>`<option value="${esc(t)}">${esc(t)}</option>`).join('');

function getMistakes(){return store.get('mistakes',{})}
function saveMistakes(m){store.set('mistakes',m);refreshSetupMeta();refreshDashboard()}
function getHistory(){return store.get('history',[])}
function saveHistory(h){store.set('history',h.slice(0,8));refreshSetupMeta();refreshDashboard()}
function getActiveSession(){return store.get('activeSession',null)}
function persistActiveSession(){
  if(!session||session.finished){store.remove('activeSession');return}
  store.set('activeSession',{
    questions:session.questions,
    index:session.index,
    answers:session.answers,
    flagged:[...session.flagged],
    totalTime:session.totalTime,
    remaining:session.remaining,
    label:session.label,
    style:session.style
  });
}
function clearActiveSession(){store.remove('activeSession');refreshResumeUI();refreshDashboard()}

function refreshResumeUI(){
  const saved=getActiveSession();
  const banner=$('#resume-banner');
  const dashBtn=$('#dash-resume-btn');
  if(saved && Array.isArray(saved.questions) && saved.questions.length){
    const answered=saved.answers.filter(a=>a&&a.selected!==null).length;
    const tStr=saved.totalTime?` · ${String(Math.floor(saved.remaining/60)).padStart(2,'0')}:${String(saved.remaining%60).padStart(2,'0')} left`:'';
    if(banner){
      banner.hidden=false;
      $('#resume-meta').textContent=`${saved.label} · ${answered}/${saved.questions.length} answered${tStr}`;
    }
    if(dashBtn) dashBtn.hidden=false;
  }else{
    if(banner) banner.hidden=true;
    if(dashBtn) dashBtn.hidden=true;
  }
}

function refreshDashboard(){
  const dl=$('#dash-lessons');
  if(!dl)return;
  dl.textContent=`${completed.length} / 12`;
  const mistakes=getMistakes();
  $('#dash-mistakes').textContent=String(Object.keys(mistakes).length);
  $('#dash-saved').textContent=String(savedSigns.size);
  const hist=getHistory().filter(h=>h.label==='54-Q Timed Training Exam' && (!h.style || h.style==='exam'));
  $('#dash-best').textContent=hist.length?`${Math.max(...hist.map(h=>h.pct))}%`:'—';
  let nextLesson=1;
  for(let i=1;i<=12;i++){if(!completed.includes(`lesson-${i}`)){nextLesson=i;break}if(i===12)nextLesson=12}
  const cont=$('#dash-continue-link');
  if(cont){
    if(completed.length>=12){cont.href='#mock';cont.textContent='All 12 done · Run Mock →'}
    else{cont.href=`#lesson-${nextLesson}`;cont.textContent=completed.length?`Continue Lesson ${nextLesson} →`:'Start Lesson 1 →'}
  }
  refreshResumeUI();
}

function refreshSetupMeta(){
  const m=getMistakes();
  const count=Object.keys(m).length;
  $('#mistake-count').textContent=String(count);
  const btn=$('#mistakes-mode-btn');
  btn.disabled=count===0;
  if(count===0 && selectedMode==='mistakes'){
    selectedMode='snca';
    $$('.mode-card').forEach(x=>x.classList.toggle('selected',x.dataset.mode==='snca'));
  }
  const savedCnt=savedSigns.size;
  const sSpan=$('#saved-mode-count');
  if(sSpan) sSpan.textContent=String(savedCnt);
  const sBtn=$('#saved-signs-mode-btn');
  if(sBtn){
    sBtn.disabled=savedCnt===0;
    if(savedCnt===0 && selectedMode==='saved-signs'){
      selectedMode='snca';
      $$('.mode-card').forEach(x=>x.classList.toggle('selected',x.dataset.mode==='snca'));
    }
  }
  const hist=getHistory();
  const box=$('#history-box');
  if(hist.length){
    box.hidden=false;
    $('#history-list').innerHTML=hist.map(h=>`<div class="history-row"><strong>${esc(h.label)}</strong><span>${esc(h.score)} (${h.pct}%)</span><span>${esc(h.note)}</span><span class="small">${esc(h.date)}</span></div>`).join('');
  }else{
    box.hidden=true;
  }
  refreshResumeUI();
}

$$('.mode-card').forEach(btn=>btn.addEventListener('click',()=>{
  if(btn.disabled)return;
  selectedMode=btn.dataset.mode;
  $$('.mode-card').forEach(x=>x.classList.toggle('selected',x===btn));
  $('#topic-picker').hidden=selectedMode!=='topic';
  const preferredStyle=(selectedMode==='snca'||selectedMode==='quick')?'exam':'study';
  const radio=$(`input[name="quiz-style"][value="${preferredStyle}"]`);
  if(radio) radio.checked=true;
}));

function shuffle(arr){for(let i=arr.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[arr[i],arr[j]]=[arr[j],arr[i]]}return arr}

const TOURIST_SIGNS=new Set(['F,5','F,6','F,7','F,8','F,9','F,10','F,11','F,12','F,13']);

function shuffleQuestionOptions(q){
  const order=shuffle(q.o.map((_,i)=>i));
  return {...q,o:order.map(i=>q.o[i]),a:order.indexOf(q.a)};
}

function buildSignFlashcards(count=20, onlySaved=false){
  const allSigns=Object.values(signIndex);
  const byFamily={};
  allSigns.forEach(s=>{(byFamily[s.family]||(byFamily[s.family]=[])).push(s)});
  let source=onlySaved?allSigns.filter(s=>savedSigns.has(canon(s.code))):allSigns;
  let chosen;
  if(!onlySaved){
    const core=shuffle(source.filter(s=>!TOURIST_SIGNS.has(s.code)));
    const tourist=shuffle(source.filter(s=>TOURIST_SIGNS.has(s.code)));
    const touristPick=Math.min(tourist.length, Math.min(2, Math.floor(Math.random()*3)));
    chosen=shuffle([...core.slice(0,Math.min(count-touristPick,core.length)),...tourist.slice(0,touristPick)]).slice(0,count);
  }else{
    chosen=shuffle([...source]).slice(0,Math.min(count,source.length));
  }
  return chosen.map((s,idx)=>{
    const pool=shuffle((byFamily[s.family]||allSigns).filter(x=>x.code!==s.code && x.title!==s.title));
    const distractors=[];
    const usedTitles=new Set([s.title]);
    for(const cand of pool){
      if(distractors.length>=2)break;
      if(!usedTitles.has(cand.title)){distractors.push(cand);usedTitles.add(cand.title)}
    }
    for(const extra of shuffle([...allSigns])){
      if(distractors.length>=2)break;
      if(extra.code!==s.code && !usedTitles.has(extra.title)){distractors.push(extra);usedTitles.add(extra.title)}
    }
    const opts=shuffle([s,...distractors]);
    const correctIdx=opts.indexOf(s);
    const isPanel=s.code.startsWith('S,');
    return {
      id:`sign-${idx}`,
      m:s.family==='S'||s.family==='E'||s.family==='F'||s.family==='G'||s.family==='H'?'PS-Signs':'TC-Signs',
      t:onlySaved?'Saved sign':'Sign flashcard',
      q:isPanel?'What does this Luxembourg supplementary panel signify?':'What does this Luxembourg road sign signify?',
      o:opts.map(x=>x.title),
      a:correctIdx,
      x:`${s.code} — ${s.title}: ${s.meaning}`,
      sign:s.code,
      ephemeral:true
    };
  });
}

function buildSessionQuestions(){
  if(selectedMode==='snca'){
    const out=[];
    MODULE_ORDER.forEach(mod=>{
      const pool=shuffle(allQuestions.filter(q=>q.m===mod));
      out.push(...pool.slice(0,MODULE_META[mod].target).map(shuffleQuestionOptions));
    });
    return {questions:out,time:1800,label:'54-Q Timed Training Exam'};
  }
  if(selectedMode==='quick'){
    return {questions:shuffle([...allQuestions]).slice(0,20).map(shuffleQuestionOptions),time:1200,label:'Quick Mixed Practice'};
  }
  if(selectedMode==='priority'){
    return {questions:shuffle(allQuestions.filter(q=>q.m==='TC-Priority')).map(shuffleQuestionOptions),time:0,label:'Priority Visual Drill'};
  }
  if(selectedMode==='signs'){
    return {questions:buildSignFlashcards(20,false),time:0,label:'Sign Flashcard Quiz'};
  }
  if(selectedMode==='saved-signs'){
    return {questions:buildSignFlashcards(40,true),time:0,label:'★ Saved Signs Drill'};
  }
  if(selectedMode==='mistakes'){
    const ids=new Set(Object.keys(getMistakes()).map(Number));
    const pool=shuffle(allQuestions.filter(q=>ids.has(q.id))).map(shuffleQuestionOptions);
    return {questions:pool,time:0,label:'Mistake Bank Review'};
  }
  const chosenTopic=$('#quiz-topic').value;
  return {questions:shuffle(allQuestions.filter(q=>q.t===chosenTopic)).map(shuffleQuestionOptions),time:0,label:`Topic · ${chosenTopic}`};
}

let visualUid=0;
function renderVisualHtml(q){
  if(q.svg && svgLibrary[q.svg]){
    const uid=`q${++visualUid}-`;
    return svgLibrary[q.svg].replace(/id="([^"]+)"/g,`id="${uid}$1"`).replace(/url\(#([^)]+)\)/g,`url(#${uid}$1)`);
  }
  if(q.sign){
    const codes=Array.isArray(q.sign)?q.sign:[q.sign];
    const imgs=codes.map(c=>{
      const entry=signIndex[canon(c)];
      return entry?`<img src="${entry.src}" alt="Sign illustration">`:'';
    }).filter(Boolean);
    if(imgs.length>1) return `<div style="display:flex;flex-direction:column;align-items:center;gap:8px">${imgs.join('')}</div>`;
    return imgs.join('');
  }
  return '';
}

function hideConfirmBar(){
  pendingConfirmAction=null;
  $('#quiz-confirm-bar').hidden=true;
}
function showConfirmBar(msg, okLabel, onOk){
  $('#quiz-confirm-msg').textContent=msg;
  $('#quiz-confirm-ok').textContent=okLabel;
  pendingConfirmAction=onOk;
  $('#quiz-confirm-bar').hidden=false;
}
$('#quiz-confirm-cancel').addEventListener('click',hideConfirmBar);
$('#quiz-confirm-ok').addEventListener('click',()=>{const fn=pendingConfirmAction;hideConfirmBar();if(fn)fn()});

function exitQuiz(){
  clearInterval(tick);
  session=null;
  clearActiveSession();
  hideConfirmBar();
  $('#quiz-shell').hidden=true;
  $('#quiz-results').hidden=true;
  $('#quiz-setup').hidden=false;
  refreshSetupMeta();
  $('#quiz-setup').scrollIntoView({behavior:'smooth',block:'start'});
  document.body.classList.remove('quiz-active');
}

function mountSession(sessObj){
  clearInterval(tick);
  hideConfirmBar();
  session=sessObj;
  document.body.classList.add('quiz-active');
  $('#question-dots').classList.remove('expanded');
  $('#dots-expand').setAttribute('aria-expanded','false');
  $('#dots-expand').textContent='Grid ▾';
  $('#quiz-setup').hidden=true;$('#quiz-results').hidden=true;$('#quiz-shell').hidden=false;
  $('#quiz-label').textContent=`${session.label} · ${session.style==='exam'?'Exam Simulation':'Study Mode'}`;
  $('#quiz-help').textContent=session.style==='exam'
    ?'Exam Simulation: pick or change any answer freely until you tap Finish. Swipe left/right on mobile to move.'
    :'Study Mode: answers check immediately with legal explanations. Swipe left/right on mobile to move.';
  renderDots();showQuestion();startTimer();persistActiveSession();
  $('#quiz-shell').scrollIntoView({behavior:'smooth',block:'start'});
}

function startQuiz(){
  const built=buildSessionQuestions();
  if(!built.questions.length)return;
  const style=($('input[name="quiz-style"]:checked')?.value)||'exam';
  mountSession({
    questions:built.questions,
    index:0,
    answers:built.questions.map(()=>({selected:null,checked:false})),
    flagged:new Set(),
    totalTime:built.time,
    remaining:built.time,
    label:built.label,
    style,
    finished:false,
    reviewFilter:'all'
  });
}

function resumeSavedQuiz(){
  const saved=getActiveSession();
  if(!saved||!saved.questions||!saved.questions.length)return;
  mountSession({
    questions:saved.questions,
    index:Math.min(saved.index||0,saved.questions.length-1),
    answers:saved.answers,
    flagged:new Set(saved.flagged||[]),
    totalTime:saved.totalTime||0,
    remaining:saved.remaining||0,
    label:saved.label||'Resumed Session',
    style:saved.style||'exam',
    finished:false,
    reviewFilter:'all'
  });
}

$('#resume-saved-quiz')?.addEventListener('click',resumeSavedQuiz);
$('#dash-resume-btn')?.addEventListener('click',resumeSavedQuiz);
$('#discard-saved-quiz')?.addEventListener('click',clearActiveSession);

function startTimer(){
  clearInterval(tick);updateTimer();
  if(!session.totalTime){$('#quiz-timer').textContent='Untimed';$('#quiz-timer').classList.remove('urgent');return}
  if(session.remaining<=0){completeQuiz(true);return}
  saveTick=0;
  tick=setInterval(()=>{
    if(session.finished)return;
    session.remaining--;
    updateTimer();
    if(++saveTick>=5){saveTick=0;persistActiveSession()}
    if(session.remaining<=0)completeQuiz(true);
  },1000);
}
function updateTimer(){
  if(!session.totalTime){$('#quiz-timer').textContent='Untimed';return}
  const m=Math.floor(session.remaining/60),s=session.remaining%60;
  $('#quiz-timer').textContent=`${String(m).padStart(2,'0')}:${String(s).padStart(2,'0')}`;
  $('#quiz-timer').classList.toggle('urgent',session.remaining<=120);
}
function renderDots(){
  $('#question-dots').innerHTML=session.questions.map((q,i)=>`<button class="question-dot" type="button" data-index="${i}" aria-label="Question ${i+1}${session.flagged.has(i)?', marked for review':''}">${i+1}</button>`).join('');
  $$('.question-dot').forEach(b=>b.addEventListener('click',()=>{session.index=+b.dataset.index;showQuestion();persistActiveSession()}));
  updateDots();
}
function updateDots(){
  const answeredCount=session.answers.filter(a=>a.selected!==null).length;
  $('#quiz-progress-fill').style.width=`${answeredCount/session.questions.length*100}%`;
  let currentDot=null;
  $$('.question-dot').forEach((b,i)=>{
    const a=session.answers[i];
    const isCur=i===session.index;
    b.classList.toggle('current',isCur);
    b.classList.toggle('answered',a.selected!==null);
    b.classList.toggle('flagged',session.flagged.has(i));
    if(isCur) currentDot=b;
  });
  if(currentDot && !$('#question-dots').classList.contains('expanded')){
    currentDot.scrollIntoView({behavior:'smooth',inline:'center',block:'nearest'});
  }
}

$('#dots-expand').addEventListener('click',()=>{
  const exp=$('#question-dots').classList.toggle('expanded');
  $('#dots-expand').setAttribute('aria-expanded',String(exp));
  $('#dots-expand').textContent=exp?'Strip ▴':'Grid ▾';
});

function showQuestion(){
  if(!session)return;
  hideConfirmBar();
  const q=session.questions[session.index],ans=session.answers[session.index];
  $('#quiz-progress').textContent=`${session.index+1} / ${session.questions.length}`;
  $('#question-module').textContent=MODULE_META[q.m]?MODULE_META[q.m].name:q.m;
  $('#question-topic').textContent=q.t;
  const vis=$('#question-visual');
  const visHtml=renderVisualHtml(q);
  if(visHtml){vis.innerHTML=visHtml;vis.hidden=false}else{vis.innerHTML='';vis.hidden=true}
  $('#question-text').textContent=q.q;
  const locked=session.style==='study' && ans.checked;
  $('#answer-options').innerHTML=q.o.map((option,i)=>`<button class="answer-option" type="button" data-option="${i}" ${locked?'disabled':''}><span class="letter">${String.fromCharCode(65+i)}</span><span>${esc(option)}</span></button>`).join('');
  $$('.answer-option').forEach(btn=>btn.addEventListener('click',()=>selectAnswer(+btn.dataset.option)));
  if(session.style==='study' && ans.checked){
    markOptionsStudy();
  }else{
    $('#answer-feedback').hidden=true;
    $('#answer-feedback').className='answer-feedback';
    if(ans.selected!==null){
      $$('.answer-option').forEach((btn,i)=>btn.classList.toggle('picked',i===ans.selected));
    }
  }
  $('#prev-question').disabled=session.index===0;
  const isLast=session.index===session.questions.length-1;
  $('#next-question').textContent=isLast?'Finish →':'Next →';
  const flagged=session.flagged.has(session.index);
  $('#flag-question').setAttribute('aria-pressed',String(flagged));
  $('#flag-question').textContent=flagged?'★ Flagged':'☆ Flag';
  updateDots();
}

function recordMistakeResult(mistakes, q, right){
  if(q.ephemeral)return;
  const key=String(q.id);
  if(!right){
    mistakes[key]=0;
  }else if(key in mistakes){
    mistakes[key]=(mistakes[key]||0)+1;
    if(mistakes[key]>=2) delete mistakes[key];
  }
}

function selectAnswer(choice){
  if(!session||session.finished)return;
  const ans=session.answers[session.index];
  if(session.style==='study'){
    if(ans.checked)return;
    ans.selected=choice;ans.checked=true;ans.recorded=true;
    const q=session.questions[session.index];
    const mistakes=getMistakes();
    recordMistakeResult(mistakes,q,choice===q.a);
    saveMistakes(mistakes);
    markOptionsStudy();
  }else{
    ans.selected=choice;
    $$('.answer-option').forEach((btn,i)=>btn.classList.toggle('picked',i===choice));
    updateDots();
  }
  persistActiveSession();
}

function markOptionsStudy(){
  const q=session.questions[session.index],ans=session.answers[session.index],correct=ans.selected===q.a;
  $$('.answer-option').forEach((btn,i)=>{btn.disabled=true;if(i===q.a)btn.classList.add('correct');else if(i===ans.selected)btn.classList.add('incorrect')});
  const box=$('#answer-feedback');box.hidden=false;box.className='answer-feedback'+(correct?'':' wrong');
  box.innerHTML=`<strong>${correct?'✓ Correct':'Review this one · Correct answer: '+String.fromCharCode(65+q.a)}</strong><p>${esc(q.x)}</p>`;
  updateDots();
}

function requestFinish(){
  if(!session)return;
  const unanswered=session.answers.filter(a=>a.selected===null).length;
  if(unanswered){
    showConfirmBar(`${unanswered} question(s) have no answer yet. Finish and score them as mistakes?`,'Finish & score',()=>completeQuiz(false));
    return;
  }
  completeQuiz(false);
}

$('#start-quiz').addEventListener('click',startQuiz);
$('#prev-question').addEventListener('click',()=>{if(session&&session.index>0){session.index--;showQuestion();persistActiveSession()}});
$('#next-question').addEventListener('click',()=>{
  if(!session)return;
  if(session.index<session.questions.length-1){session.index++;showQuestion();persistActiveSession()}
  else requestFinish();
});
$('#flag-question').addEventListener('click',()=>{
  if(!session)return;
  session.flagged.has(session.index)?session.flagged.delete(session.index):session.flagged.add(session.index);
  const flagged=session.flagged.has(session.index);
  $('#flag-question').setAttribute('aria-pressed',String(flagged));
  $('#flag-question').textContent=flagged?'★ Flagged':'☆ Flag';
  updateDots();persistActiveSession();
});
$('#exit-quiz').addEventListener('click',()=>{
  if(!session)return;
  const answered=session.answers.filter(a=>a.selected!==null).length;
  if(answered){
    showConfirmBar('Leave and discard this session without scoring your answers?','Exit session',exitQuiz);
  }else{
    exitQuiz();
  }
});
$('#finish-quiz').addEventListener('click',requestFinish);

// Touch swipe left/right between quiz questions on mobile
const qCard=$('.question-card');
if(qCard){
  let qx=0,qy=0;
  qCard.addEventListener('touchstart',e=>{if(e.touches.length===1){qx=e.touches[0].clientX;qy=e.touches[0].clientY}},{passive:true});
  qCard.addEventListener('touchend',e=>{
    if(!session||session.finished||!e.changedTouches.length)return;
    const dx=e.changedTouches[0].clientX-qx;
    const dy=e.changedTouches[0].clientY-qy;
    if(Math.abs(dx)>64 && Math.abs(dx)>Math.abs(dy)*1.5){
      if(dx<0 && session.index<session.questions.length-1){session.index++;showQuestion();persistActiveSession()}
      else if(dx>0 && session.index>0){session.index--;showQuestion();persistActiveSession()}
    }
  },{passive:true});
}

function completeQuiz(auto){
  if(!session||session.finished)return;
  session.finished=true;clearInterval(tick);hideConfirmBar();clearActiveSession();document.body.classList.remove('quiz-active');
  const mistakes=getMistakes();
  const modStats={};
  MODULE_ORDER.forEach(m=>{modStats[m]={total:0,correct:0,wrong:0}});
  let correct=0,attempted=0;

  session.questions.forEach((q,i)=>{
    const a=session.answers[i];
    a.checked=true;
    if(a.selected!==null) attempted++;
    const right=a.selected===q.a;
    if(right) correct++;
    if(modStats[q.m]){modStats[q.m].total++;if(right)modStats[q.m].correct++;else modStats[q.m].wrong++}
    if(!a.recorded){
      recordMistakeResult(mistakes,q,right);
      a.recorded=true;
    }
  });
  saveMistakes(mistakes);

  const total=session.questions.length,wrongTotal=total-correct,percent=Math.round(correct/total*100),flagged=session.flagged.size;
  const isTimedFull=session.label==='54-Q Timed Training Exam' && session.style==='exam';
  const outsideTargetModules=MODULE_ORDER.filter(m=>modStats[m].total>0 && modStats[m].wrong>MODULE_META[m].cap);
  const modelTargetsMet=isTimedFull && wrongTotal<=11 && outsideTargetModules.length===0;

  let message='';
  if(isTimedFull){
    message=modelTargetsMet
      ?'Training targets met in this unverified school model. This is not an official SNCA pass/fail assessment. Aim for two consecutive strong runs and confirm requirements with your school.'
      :`Keep reviewing: ${wrongTotal} total error(s)${outsideTargetModules.length?'; outside this unverified model’s target(s) in '+outsideTargetModules.map(m=>MODULE_META[m].name).join(', '):''}. This is not an official SNCA pass/fail assessment. Missed questions were added to your Mistake Bank.`;
  }else{
    message=percent>=90?'Excellent accuracy—keep testing with fresh shuffles and full 54-question timed runs.'
      :percent>=75?'Solid base. Drill your Mistake Bank and review weak lessons before your next timed run.'
      :'Re-read the weak lessons and visual scenarios first, then clear your Mistake Bank.';
  }

  const hist=getHistory();
  const d=new Date();
  const histLabel=(session.label==='54-Q Timed Training Exam' && session.style!=='exam')?'54-Q Practice (Study)':session.label;
  hist.unshift({
    label:histLabel,
    style:session.style,
    score:`${correct}/${total}`,
    pct:percent,
    note:isTimedFull?(modelTargetsMet?'Targets met (unverified model)':`${wrongTotal} errors`):`${wrongTotal} errors`,
    date:`${String(d.getDate()).padStart(2,'0')}.${String(d.getMonth()+1).padStart(2,'0')}`
  });
  saveHistory(hist);

  const activeMods=MODULE_ORDER.filter(m=>modStats[m].total>0);
  const modGridHtml=activeMods.length?`<div class="module-breakdown">${activeMods.map(m=>{
    const st=modStats[m],meta=MODULE_META[m],warn=isTimedFull&&st.wrong>meta.cap;
    return `<div class="module-cell ${warn?'warn':''}"><strong>${esc(meta.name)}</strong><span>${st.correct}/${st.total}</span><small>${st.wrong} error(s)${isTimedFull?' · unverified target ≤ '+meta.cap:''}</small></div>`;
  }).join('')}</div>`:'';

  $('#quiz-shell').hidden=true;$('#quiz-results').hidden=false;
  $('#quiz-results').innerHTML=`<div class="score-hero"><span class="score-number">${correct}/${total}</span><div><h3>${auto?'Time is up · session scored':'Session complete · '+percent+'%'}</h3><p>${esc(message)}</p></div></div>${modGridHtml}<p class="small">Answered: ${attempted}/${total} · Unanswered: ${total-attempted} · Flagged: ${flagged} · Mistake Bank now holds ${Object.keys(mistakes).length} question(s). Training distribution and targets are explicitly unverified; confirm current marking with SNCA/your driving school.</p><div class="result-actions"><button class="button primary" id="retry-quiz" type="button">New shuffled session</button><button class="button" id="setup-quiz" type="button">Change mode</button><button class="button ghost" id="review-all" type="button">Show all</button><button class="button ghost" id="review-errors" type="button">Show mistakes &amp; flagged</button></div><div class="result-review" id="result-review"></div>`;
  const draw=()=>renderResultReview(session.reviewFilter);
  $('#retry-quiz').addEventListener('click',startQuiz);
  $('#setup-quiz').addEventListener('click',()=>{$('#quiz-results').hidden=true;$('#quiz-setup').hidden=false;refreshSetupMeta();$('#quiz-setup').scrollIntoView({behavior:'smooth'})});
  $('#review-all').addEventListener('click',()=>{session.reviewFilter='all';draw()});
  $('#review-errors').addEventListener('click',()=>{session.reviewFilter='errors';draw()});
  draw();
  $('#quiz-results').scrollIntoView({behavior:'smooth',block:'start'});
}

function renderResultReview(filter){
  let rows=session.questions.map((q,i)=>({q,i,a:session.answers[i]}));
  if(filter==='errors') rows=rows.filter(r=>r.a.selected!==r.q.a||session.flagged.has(r.i));
  $('#result-review').innerHTML=rows.length?rows.map(({q,i,a})=>{
    const right=a.selected===q.a;
    const vis=renderVisualHtml(q);
    return `<article class="result-question ${right?'right':'wrong'}"><h4>${i+1}. [${esc(MODULE_META[q.m]?MODULE_META[q.m].name:q.m)}] ${esc(q.q)}${session.flagged.has(i)?' ★':''}</h4>${vis?`<div class="question-visual" style="max-width:300px;margin:10px 0">${vis}</div>`:''}<p><strong>Your answer:</strong> ${a.selected===null?'No selection':esc(q.o[a.selected])}</p><p><strong>Correct answer:</strong> ${esc(q.o[q.a])}</p><p class="explanation">${esc(q.x)}</p></article>`;
  }).join(''):'<p class="card">No mistakes or flagged questions in this review. Excellent—repeat with a fresh shuffle to test consistency.</p>';
}

// Keyboard shortcuts
document.addEventListener('keydown',e=>{
  if(e.key==='Escape') closeNav();
  if(e.metaKey||e.ctrlKey||e.altKey) return;
  if(dialog.open){
    if(e.key==='ArrowLeft'){e.preventDefault();stepSignDialog(-1)}
    else if(e.key==='ArrowRight'){e.preventDefault();stepSignDialog(1)}
    else if(e.key===' ' && !dialogRevealed){e.preventDefault();dialogRevealed=true;renderSignDialog()}
    return;
  }
  if(/input|textarea|select/i.test(document.activeElement.tagName)) return;
  if(session && !session.finished && !$('#quiz-shell').hidden){
    const k=e.key.toLowerCase();
    if(k==='1'||k==='a') selectAnswer(0);
    else if(k==='2'||k==='b') selectAnswer(1);
    else if(k==='3'||k==='c') selectAnswer(2);
    else if(e.key==='ArrowLeft' && session.index>0){session.index--;showQuestion();persistActiveSession()}
    else if(e.key==='ArrowRight' && session.index<session.questions.length-1){session.index++;showQuestion();persistActiveSession()}
    else if(k==='f') $('#flag-question').click();
    return;
  }
  if(e.key==='/'){e.preventDefault();$('#sign-search').focus();$('#signs').scrollIntoView()}
});

// Print and reset (inline two-tap confirmation instead of jarring confirm())
$('#print-guide').addEventListener('click',()=>{const details=$$('details');details.forEach(d=>d.open=true);const images=$$('#sign-atlas img');images.forEach(img=>img.loading='eager');const btn=$('#print-guide');btn.textContent='Preparing print…';Promise.all(images.map(img=>img.complete?Promise.resolve():new Promise(resolve=>{img.addEventListener('load',resolve,{once:true});img.addEventListener('error',resolve,{once:true})}))).then(()=>{btn.textContent='Print / save as PDF';window.print()})});
let resetArmed=false,resetTimer=null;
$('#reset-progress').addEventListener('click',()=>{
  const btn=$('#reset-progress');
  if(!resetArmed){
    resetArmed=true;
    btn.textContent='Tap again to confirm reset';
    clearTimeout(resetTimer);
    resetTimer=setTimeout(()=>{resetArmed=false;btn.textContent='Reset local progress'},4000);
    return;
  }
  clearTimeout(resetTimer);resetArmed=false;
  clearInterval(tick);session=null;document.body.classList.remove('quiz-active');
  $('#quiz-shell').hidden=true;$('#quiz-results').hidden=true;$('#quiz-setup').hidden=false;
  store.clear();completed=[];savedSigns=new Set();$$('.check-grid input[type="checkbox"]').forEach(b=>b.checked=false);
  updateProgress();syncStarUI();filterSigns();refreshSetupMeta();
  btn.textContent='✓ Progress cleared';
  setTimeout(()=>{btn.textContent='Reset local progress'},2200);
});

// Initial sync
syncStarUI();
filterSigns();
updateProgress();
refreshSetupMeta();
})();
