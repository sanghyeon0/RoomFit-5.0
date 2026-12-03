from pathlib import Path
import sys
root=Path(sys.argv[1] if len(sys.argv)>1 else 'RoomFit-5.0-AR-Studio')
p=root/'app/src/main/assets/web/index.html'
s=p.read_text(encoding='utf-8')
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:100],s.count(a))
 s=s.replace(a,b,1)
rep('RoomFit 5.0 AR Studio','RoomFit 5.1 AR Studio')
rep('AR STUDIO · 5.0','AR STUDIO · 5.1')
rep('let selectionOpen=false;','let selectionOpen=false,manualMode=false,edited=false;')
rep('function card(p,choose=false)','function card(p,choose=false,review=false)')
rep('<button class="${picked.includes(p.id)?\'primary\':\'soft\'} full" data-pick="${esc(p.id)}">${picked.includes(p.id)?\'✓ 선택됨\':\'선택\'}</button>','${review?`<span class="score-tag">✓ ${edited?\'현재 선택\':\'맞춤 추천\'}</span>`:`<button class="${picked.includes(p.id)?\'primary\':\'soft\'} full" data-pick="${esc(p.id)}">${picked.includes(p.id)?\'✓ 선택됨 · 해제\':manualMode&&picked.some(id=>product(id)?.category===p.category)?\'이 가구로 교체\':\'선택\'}</button>`}')
rep("if(picked.length>=5){toast('최대 5개까지 선택할 수 있어요.');return false}","if(manualMode){const old=picked.find(x=>product(x)?.category===p.category);if(old){if(total()-product(old).price+p.price>budget){toast('교체하면 예산을 초과합니다.');return false}picked=picked.map(x=>x===old?id:x);return true}}if(picked.length>=5){toast('최대 5개까지 선택할 수 있어요.');return false}")
start=s.index('if(step===3)s+=');end=s.index('if(step===4)s+=',start)
s=s[:start]+'''if(step===3)s+=manualMode?manualPage():reviewPage();'''+s[end:]
rep('function wizard(){','''function nextBar(manual=false){return `<div class="fixed-next"><div class="fixed-next-inner"><div><b>선택 ${picked.length}개 · ${won(total())}</b><small>남은 예산 ${won(budget-total())}</small></div><button class="primary" data-action="${manual?'review':'next'}" ${picked.length?'':'disabled'}>${manual?'선택 완료':'AR 배치 →'}</button></div>${manual?'':`<button class="soft full manual-link" data-action="manual">직접 선택하기 →</button>`}</div>`}
function reviewPage(){const items=picked.map(product).filter(Boolean);return `<button class="plain" data-action="back">← 예산 수정</button>${recommendationSummary()}<div class="card"><div class="row spread"><h2>${edited?'내가 선택한 가구':'맞춤 추천 가구'} ${items.length}개</h2>${edited?'<button class="plain" data-action="auto">자동 추천 복원</button>':''}</div><p class="count">${won(total())}</p><p class="muted">총예산 ${won(budget)} · 남은 금액 ${won(budget-total())}</p><p class="notice">${edited?'직접 선택한 가구를 확인하고 AR로 배치하세요.':'추천이 마음에 들면 바로 AR 배치로, 바꾸고 싶으면 직접 선택하기로 이동하세요.'}</p></div><div class="grid" id="review-products">${items.map(p=>card(p,true,true)).join('')||'<p class="empty">예산 내 추천 상품이 없습니다. 직접 선택하거나 예산을 수정해 주세요.</p>'}</div>${nextBar()}`}
function manualPage(){return `<button class="plain" data-action="review">← 추천 결과로 돌아가기</button><div class="card"><h2>직접 가구 선택하기</h2><p class="muted">기존 선택을 유지했습니다. 같은 종류는 새 상품을 누르면 교체됩니다. 종류별 1개, 최대 5개 · 예산 범위 내 선택</p><div class="row spread"><b>선택 ${picked.length}개 · ${won(total())}</b><button class="plain" data-action="auto">자동 추천 복원</button></div><details class="selection-details" ${selectionOpen?'open':''}><summary>선택한 가구 ${picked.length}개 보기</summary><div class="mini-list">${picked.map(id=>`<div class="mini-item"><span>${esc(product(id)?.name)}<br><small>${won(product(id)?.price||0)}</small></span><button class="plain" data-pick="${esc(id)}" aria-label="선택 해제">×</button></div>`).join('')||'<p class="muted">선택한 가구가 없습니다.</p>'}</div></details></div>${filters()}<div id="products" class="grid">${listProducts(CATALOG).map(p=>card(p,true)).join('')||'<p class="empty">검색 결과가 없습니다.</p>'}</div>${nextBar(true)}`}
function wizard(){''')
rep("['실제 가구를 선택해요','예산과 취향을 기준으로 실제 상품을 추천합니다.']","[manualMode?'원하는 가구를 골라요':'맞춤 가구를 추천했어요',manualMode?'전체 상품에서 원하는 가구를 직접 선택하세요.':'추천한 가구만 확인하고 AR로 배치해 보세요.']")
rep("function start(){picked=[];","function start(){manualMode=false;edited=false;picked=[];")
rep("function restoreSelection(p){style=","function restoreSelection(p){manualMode=false;edited=!!p.edited;style=")
rep("budget,picked:[...picked],date:new Date().toISOString()})}","budget,picked:[...picked],edited,date:new Date().toISOString()})}")
rep("function changeStep(n){step=","function changeStep(n){manualMode=false;step=")
rep("if(d.detailPick){if(!picked.includes(d.detailPick)&&!togglePick(d.detailPick))return;rememberSelection();$('modal').close();changeStep(3);return}","if(d.detailPick){if(!picked.includes(d.detailPick)){if(!togglePick(d.detailPick))return;edited=true}rememberSelection();$('modal').close();if(page==='wizard'&&step===3){render()}else changeStep(3);return}")
rep("if(d.pick){if(togglePick(d.pick))rememberSelection();","if(d.pick){if(togglePick(d.pick)){edited=true;rememberSelection()}")
rep("case 'back':changeStep(step-1);break;case 'auto':autoPick();render();break;","case 'manual':manualMode=true;selectionOpen=false;query=cat=brand='';sort='추천순';render();window.scrollTo(0,0);break;case 'review':manualMode=false;rememberSelection();render();window.scrollTo(0,0);break;case 'back':if(manualMode){manualMode=false;render();window.scrollTo(0,0)}else changeStep(step-1);break;case 'auto':edited=false;autoPick();render();break;")
rep("if(page==='wizard'&&step>1){changeStep(step-1);return true}","if(page==='wizard'&&step===3&&manualMode){manualMode=false;render();window.scrollTo(0,0);return true}if(page==='wizard'&&step>1){changeStep(step-1);return true}")
rep("if(!picked.length)autoPick();rememberSelection();query=cat=brand=''","if(!picked.length){edited=false;autoPick()}rememberSelection();query=cat=brand=''")
rep('</style>','.manual-link{display:block;margin:7px auto 0;max-width:724px;padding:10px}main.recommend{padding-bottom:calc(var(--nav-offset) + 180px)}body:has(main.recommend) .toast{bottom:calc(var(--nav-offset) + 145px)}\n</style>')
p.write_text(s,encoding='utf-8')
g=root/'app/build.gradle'; t=g.read_text();assert "versionCode 500; versionName '5.0'" in t;g.write_text(t.replace("versionCode 500; versionName '5.0'","versionCode 510; versionName '5.1'"))
for f in ['START-HERE-KO.txt','INSTALL_EXISTING_APK.bat','BUILD_AND_INSTALL_WINDOWS.bat','CAPTURE_AR_LOG_WINDOWS.bat']:
 q=root/f;t=q.read_bytes();q.write_bytes(t.replace(b'RoomFit-5.0',b'RoomFit-5.1').replace(b'RoomFit 5.0',b'RoomFit 5.1'))
