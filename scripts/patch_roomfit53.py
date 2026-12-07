from pathlib import Path
import sys
root=Path(sys.argv[1])
ui=root/'app/src/main/assets/web/index.html'
ar=root/'app/src/main/assets/web/ar/index.html'
s=ui.read_text(encoding='utf-8')
def replace(a,b):
    global s
    assert s.count(a)==1, (a[:100],s.count(a))
    s=s.replace(a,b,1)
replace('RoomFit 5.2 AR Studio','RoomFit 5.3 Design Edition')
replace('AR STUDIO · 5.2','AR STUDIO · 5.3')
replace('<div class="grid" id="review-products">','<div class="review-list" id="review-products">')
replace('items.map(p=>card(p,true,true))','items.map(p=>reviewCard(p))')
replace('function reviewPage(){','''function reviewCard(p){const b=breakdown(p),tags=[];priorities.forEach((n,i)=>{if(P[n]?.includes(p.category))tags.push(esc(n)+' '+(i+1)+'순위')});if(b.style)tags.push(esc(style)+' 일치');if(p.price<=budget)tags.push('예산 범위');if(b.size)tags.push('규격 확인');return `<article class="result-item"><button class="result-image" data-detail="${esc(p.id)}"><img src="${img(p)}" alt="${esc(p.name)}"></button><div class="result-body"><div class="result-tags">${tags.slice(0,3).map(t=>`<span>${t}</span>`).join('')}</div><small>${esc(p.brand)} · ${esc(p.category)}</small><h3>${esc(p.name)}</h3><b>${p.priceIsFrom?'부터 ':''}${won(p.price)}</b><details class="reason"><summary>추천 점수 ${Math.round(score(p))}/100 · 이유 보기</summary>${esc(why(p))}<br>생활 ${b.life.toFixed(1)}/50 · 스타일 ${b.style}/25 · 예산 ${b.budget.toFixed(1)}/20 · 규격 ${b.size}/5</details><button class="soft result-ar" data-ar="${esc(p.id)}">내 방에 놓아보기 →</button></div><button class="result-heart" data-fav="${esc(p.id)}" aria-label="스크랩">${fav.has(p.id)?'♥':'♡'}</button></article>`}
function reviewPage(){''')
replace('<div class="card"><h2>이렇게 추천했어요</h2>','<div class="card recommendation-explanation"><h2>이렇게 추천했어요</h2>')
replace('<div class="card"><div class="row spread"><h2>${edited?', '<div class="card review-summary"><div class="row spread"><h2>${edited?')
replace('<p class="muted">총예산 ${won(budget)} · 남은 금액 ${won(budget-total())}</p>','<div class="budget-meter" role="progressbar" aria-label="사용 예산" aria-valuenow="${Math.round(total()/budget*100)}" aria-valuemin="0" aria-valuemax="100"><i style="width:${Math.min(100,total()/budget*100)}%"></i></div><p class="muted">총예산 ${won(budget)} · 남은 금액 ${won(budget-total())}</p>')
replace("${manual?'선택 완료':'AR 배치 →'}","${manual?'선택 완료':'이대로 AR 배치 →'}")
replace('<h2 style="margin-top:20px">생활 우선순위</h2>','</div><div class="card lifestyle-card"><div class="kicker">YOUR LIFESTYLE</div><h2>이 방에서 가장 중요한 건 무엇인가요?</h2>')
replace('<b>${i>=0?`<span class="rank-number">${i+1}순위</span>`:', '<span class="rank-top"><span class="rank-icon" aria-hidden="true">${["▤","▥","☾","✧","▣","↔","♧","₩"][Object.keys(P).indexOf(n)]||"•"}</span>${i>=0?`<span class="rank-number">${i+1}</span>`:""}</span><b>${false?`<span class="rank-number">${i+1}순위</span>`:')
replace("if(step<3)s+=`<div class=\"bottomactions\">","if(step<3)s+=`<div class=\"bottomactions wizard-actions\">")
replace("${step===3?'선택 완료 · AR 배치':'다음 단계 →'}","${step===2?'추천 가구 보기 →':'다음 단계 →'}")
replace('<div class="steps">${steps.map','<div class="step-caption">STEP ${step} / 4 · ${steps[step-1]}</div><div class="steps">${steps.map')
css="""
:root{--bg:#f7f5f0;--ink:#253d33;--green:#344d40;--sage:#dce5d9;--nav-height:76px}
body{font-size:15px;letter-spacing:-.12px}header{height:64px;border:0;padding:10px 20px;background:var(--bg)}header b{font-size:25px}h1{font-size:clamp(25px,5.8vw,34px);letter-spacing:-1.15px}h2{font-size:19px}.card{border-radius:19px;padding:17px;border-color:#e3e2d9;box-shadow:0 3px 10px #263c3305}.step-caption{font-size:12px;font-weight:750;color:var(--muted);margin:20px 0 6px}.steps{margin:0 0 18px;gap:6px}.steps div{border-top:4px solid #dedfd5;border-radius:3px;padding-top:6px;font-size:11px}.steps .on,.steps .done{border-top-color:var(--green)}.steps b{width:auto;height:auto;line-height:1.4;background:none!important;margin:0;font-size:12px;color:var(--muted)}.steps .on b,.steps .done b{color:var(--green);font-weight:850}
.rank-grid{gap:9px}.rank-option{min-height:114px;border-radius:15px;padding:12px;display:flex;flex-direction:column;gap:4px}.rank-option.selected{background:var(--green)!important;color:white}.rank-option.selected small{color:#e3ebdf}.rank-top{display:flex;justify-content:space-between;align-items:center;margin-bottom:5px}.rank-icon{display:grid;place-items:center;background:#e3ebdf;border-radius:12px;width:34px;height:34px;color:var(--green);font-size:20px}.rank-number{background:white;color:var(--green);border-radius:50%;width:25px;height:25px;display:grid;place-items:center;margin:0;padding:0;font-size:13px}.rank-option b{font-size:16px}.rank-option small{font-size:12px}.lifestyle-card h2{margin:6px 0 10px}
.recommendation-explanation{background:var(--green);color:white}.recommendation-explanation .muted,.recommendation-explanation .reason{color:#e5ece3}.recommendation-explanation .rule-row span{background:#ffffff1b;color:white}.recommendation-explanation summary{font-size:13px;cursor:pointer;margin-top:8px}.review-summary .count{font-size:26px;margin:4px 0}.budget-meter{height:7px;border-radius:12px;background:#e5e8df;overflow:hidden}.budget-meter i{display:block;height:100%;background:#64856d;border-radius:12px}.review-list{display:grid;gap:10px}.result-item{display:grid;grid-template-columns:105px minmax(0,1fr) 32px;gap:10px;padding:12px;background:var(--white);border:1px solid var(--line);border-radius:17px;align-items:start}.result-image{padding:0;border-radius:12px;overflow:hidden;background:#e7e8de;aspect-ratio:1;display:block}.result-image img{width:100%;height:100%;object-fit:contain;display:block}.result-body{min-width:0;display:flex;flex-direction:column;gap:4px}.result-body h3{font-size:15px;line-height:1.35;margin:0;overflow-wrap:anywhere}.result-body small{font-size:11px}.result-body b{font-size:16px}.result-tags{display:flex;flex-wrap:wrap;gap:4px}.result-tags span{font-size:10px;padding:3px 6px;background:var(--sage);border-radius:20px}.result-heart{width:32px;height:32px;border:1px solid var(--line);background:var(--white);border-radius:50%;font-size:20px}.result-ar{font-size:12px;min-height:36px;padding:7px 10px;align-self:flex-start}.result-body details{font-size:11px}.result-body summary{cursor:pointer}.product .body h3{font-size:14px}.product .body small{font-size:12px}
.nav{left:9px;right:9px;bottom:calc(var(--safe-bottom) + 5px);height:var(--nav-height);padding:7px 4px 9px;border:1px solid var(--line);border-radius:22px;box-shadow:0 5px 22px #263c3316;max-width:760px;margin:auto}.nav button{border-radius:15px;min-height:44px}.fixed-next{bottom:calc(var(--nav-offset) + 11px);left:9px;right:9px;border-radius:19px;border:1px solid var(--line);max-width:760px;margin:auto;padding:10px 12px}.fixed-next-inner .primary{font-size:13px;padding:12px}.manual-link{background:#f1f4ed;border:1px solid #d5dfd2}.wizard-actions .primary{min-height:50px}.hero>div{padding:19px}.hero{box-shadow:0 8px 24px #263c3315}.tile{min-height:98px}.toast{bottom:calc(var(--nav-offset) + 20px)}body:has(main.recommend) .toast{bottom:calc(var(--nav-offset) + 160px)}main.recommend{padding-bottom:calc(var(--nav-offset) + 200px)}
@media(max-width:370px){.result-item{grid-template-columns:84px minmax(0,1fr) 28px;gap:7px;padding:9px}.result-heart{width:28px;height:28px}.fixed-next-inner .primary{font-size:12px;padding:9px}.rank-option b{font-size:14px}}
"""
replace('</style>',css+'\n</style>')
ui.write_text(s,encoding='utf-8')
# Redesign the actual WebXR interface without changing tracking math or fallback.
s=ar.read_text(encoding='utf-8')
replace('RoomFit 5.2 안정화 AR','RoomFit 5.3 안정화 AR')
replace('ROOMFIT 5.2 · STABLE AR','ROOMFIT 5.3 · STABLE AR')
replace('<div id="overlay"><div id="hint" role="status">바닥 인식 중…</div><div id="controls">','<div id="overlay"><div class="ar-status"><div id="hint" role="status">바닥 인식 중…</div><div class="ar-size" id="arSize">등록 규격 1:1</div></div><div id="controls"><div class="ar-product"><span class="ar-label">ROOMFIT · AR 배치</span><b id="arName">가구</b><small>크기 고정 · 참고 모형</small></div>')
replace('<button id="exit" style="grid-column:span 2">AR 종료</button>','<button id="exit">다른 가구 / 종료</button><button id="done" disabled>배치 확인 완료</button>')
replace("move.disabled=!placed&&!placing}","move.disabled=!placed&&!placing;$('done').disabled=!placed||!tracking}")
replace("$('exit').onclick=()=>session?.end();","$('exit').onclick=()=>session?.end();$('done').onclick=()=>{if(placed&&tracking){log('placement confirmed (not persisted)');session?.end()}};")
replace("$('dims').textContent=p.name+' · '+p.arDims.join(' × ')+' cm · '+p.arBasis;","$('dims').textContent=p.name+' · '+p.arDims.join(' × ')+' cm · '+p.arBasis;$('arName').textContent=p.name;$('arSize').textContent='W '+p.arDims[0]+' × D '+p.arDims[1]+' × H '+p.arDims[2]+' cm · '+p.arBasis;")
replace('</style>',"""
main{padding:24px 18px}main h1{font-size:27px;letter-spacing:-1px}main select,main button{min-height:49px}main p{font-size:14px}#overlay{padding:calc(16px + env(safe-area-inset-top)) 14px calc(12px + env(safe-area-inset-bottom))}.ar-status{display:flex;align-items:center;flex-direction:column;gap:7px}#hint{max-width:100%;text-align:center;background:#233d32e8;font-size:13px;border-radius:26px;padding:10px 15px;box-shadow:0 2px 12px #0003}.ar-size{padding:6px 10px;border-radius:20px;color:#263c33;background:#f7f5f0ed;font-size:11px;max-width:100%;text-align:center}#controls{background:#f7f5f0f5;color:#263c33;border-radius:22px;padding:14px;box-shadow:0 6px 24px #0003;gap:8px}.ar-product{grid-column:span 2;display:flex;flex-direction:column;gap:3px;min-width:0}.ar-product b{font-size:15px}.ar-product small{font-size:11px}.ar-label{font-size:10px;font-weight:750;color:#597064;letter-spacing:1px}#controls button{min-height:44px;font-size:13px;border-radius:12px}#place{background:#344d40;color:white}#rotate,#move,#exit{background:#e6ebe2;color:#263c33;border-color:#d5dfd3}#done{background:#344d40;color:white}
</style>""")
ar.write_text(s,encoding='utf-8')
g=root/'app/build.gradle'
s=g.read_text()
replace("versionCode 520; versionName '5.2'","versionCode 530; versionName '5.3'")
g.write_text(s)
