from pathlib import Path
import sys

root = Path(sys.argv[1])
ui = root / 'app/src/main/assets/web/index.html'
ar = root / 'app/src/main/assets/web/ar/index.html'
s = ui.read_text(encoding='utf-8')

def rep(a,b):
    global s
    assert a in s, a[:150]
    s = s.replace(a,b)

rep('RoomFit 5.4 Design Edition','RoomFit 5.5 Design Edition')
rep('AR STUDIO · 5.4','AR STUDIO · 5.5')
rep('MY SPACE, MY STYLE','나를 위한 공간, 나만의 스타일')
rep('내 방에 어울리는<br>가구를 찾아보세요<span>.</span>','작은 공간,<br>나만의 인테리어<span>.</span>')
rep('취향과 예산에 맞춰 고르고, AR로 미리 확인해요.','취향과 예산에 맞는 가구를 찾고 실제 내 방에 미리 배치해 보세요.')
rep('ROOMFIT · 맞춤 인테리어','ROOMFIT · 나만의 공간')
rep('취향 선택부터 실제 공간 배치까지','가구 선택부터 AR 배치까지 한 번에')
rep('맞춤 가구 추천 시작 <span','맞춤 추천 시작하기 <span')
rep("'가구 둘러보기',CATALOG.length","'가구 탐색',CATALOG.length")
rep("'스크랩',fav.size","'찜한 가구',fav.size")
rep("'나의 인테리어',projects().length","'나의 프로젝트',projects().length")
rep('<h2>나의 최근 선택</h2><button data-go="last">전체 보기','<h2>나의 최근 선택</h2><button data-go="last">최근 선택 보기')
rep('<h3>${items.length}개 가구 · ${won(spent)}</h3>','<h3>지난 인테리어 이어가기</h3><b class="home-spent">${items.length}개 · ${won(spent)}</b>')
rep('<small>설정 예산 ${won(record.budget||0)}</small>','<small>설정 예산 ${won(record.budget||0)}</small><p class="home-recent-note">최근 선택한 스타일과 가구를 다시 확인해 보세요.</p>')
rep('어떤 분위기가 좋나요?','취향을 발견해 보세요')
rep('스타일 보기 <span>','6가지 스타일 모두 보기 <span>')
rep('6가지 스타일 · 분위기 참고 일러스트','원하는 분위기를 골라 맞춤 추천을 받아보세요. (참고 일러스트)')
rep("['favorites','heart','스크랩']","['favorites','heart','찜']")
rep("['my','user','MY']","['my','user','마이룸']")
rep('스크랩한 가구','찜한 가구')
rep('aria-label="스크랩"','aria-label="찜한 가구 추가 또는 해제"')
rep("const steps=['취향·생활','예산','가구 추천','AR 배치']","const steps=['취향 선택','예산 설정','추천 결과','AR 배치']")
rep("['취향과 생활패턴을 선택해요','원하는 스타일과 생활 우선순위를 최대 3개까지 순서대로 선택하세요.']","['어떤 공간을 꿈꾸나요?','원하는 인테리어 스타일과 생활 우선순위를 선택해 주세요.']")
rep("['예산을 설정해요','가구 구매에 사용할 금액을 입력하세요.']","['얼마의 예산을 생각하고 있나요?','예산에 맞는 가구 조합을 찾아드릴게요.']")
rep("manualMode?'원하는 가구를 골라요':'맞춤 가구를 추천했어요'","manualMode?'원하는 가구를 골라요':edited?'내가 고른 가구를 확인해요':'당신을 위한 가구를 골랐어요.'")
rep("manualMode?'전체 상품에서 원하는 가구를 직접 선택하세요.':'추천한 가구만 확인하고 AR로 배치해 보세요.'","manualMode?'전체 상품에서 원하는 가구를 직접 선택하세요.':edited?'선택한 가구를 확인하고 AR로 미리 배치해 보세요.':'선택한 취향과 예산을 반영한 추천 결과입니다.'")
rep("['내 공간에 가구를 놓아보세요','Chrome에서 실제 바닥을 인식해 3D 모형을 배치합니다.']","['내 방에 직접 놓아보세요','AR을 통해 가구의 크기와 배치 모습을 미리 확인하세요.']")
rep('선택한 순서가 추천에 반영됩니다. 다시 누르면 해제됩니다. (1~3개)','중요한 순서대로 1~3개를 선택해 주세요. 다시 누르면 선택이 해제돼요.')
rep('이렇게 추천했어요</h2>','${edited?"선택할 때 참고한 조건":"이렇게 추천했어요"}</h2>')
rep('생활 우선순위에 맞는 가구 종류를 먼저 고려하고 스타일, 가격 및 규격 자료를 함께 평가합니다.','선택한 생활 우선순위에 맞는 가구 종류와 스타일, 예산을 함께 고려했어요.')
rep('이대로 AR 배치 →','이대로 AR 배치하기 →')
rep('직접 선택하기 →','다른 가구 직접 선택하기 →')
rep('추천이 마음에 들면 바로 AR 배치로, 바꾸고 싶으면 직접 선택하기로 이동하세요.','마음에 들면 AR로 확인하고, 바꾸고 싶다면 다른 가구를 직접 골라보세요.')
rep('기존 선택을 유지했습니다. 같은 종류는 새 상품을 누르면 교체됩니다. 종류별 1개, 최대 5개 · 예산 범위 내 선택','추천받은 가구를 자유롭게 바꿔보세요. 같은 종류를 고르면 교체돼요. 예산 안에서 종류별 1개, 최대 5개를 선택할 수 있어요.')
rep('Chrome WebXR에서 한 번에 한 가구를 배치합니다. 사진 업로드는 필요하지 않습니다.','선택한 가구를 실제 내 공간에 하나씩 놓아보고 잘 어울리는지 확인해 보세요.')
rep('모형은 제조사 공식 3D가 아닌 참고 모형입니다. 규격 미확인 상품은 추정 치수를 적용합니다. 실제 크기 및 외형은 구매 전에 확인하세요.','AR 모형은 참고용이며 일부 상품은 추정 치수입니다. 실제 크기와 외형은 구매 전 상품 정보를 확인하세요.')
rep('선택 가구·예산 저장','가구 목록과 예산 저장')
rep('Chrome에서 AR 시작 버튼을 누르세요.','Chrome에서 AR 시작을 눌러 주세요.')
rep("a.push(`\${i+1}순위 \${n} → \${x.category}`)".replace('\\',''),"a.push(`\${i+1}순위 \${n}에 맞는 \${x.category}`)".replace('\\',''))
rep("a.push(style+' 분류 일치')","a.push(style+' 스타일 분류와 일치')")
rep("a.push('총예산의 '+Math.round(x.price/budget*100)+'%')","a.push('총예산의 약 '+Math.round(x.price/budget*100)+'% 사용')")
rep("a.push('공식 규격 자료 확인')","a.push('상품의 공식 규격 자료 확인')")
rep('</style>', '''
.home-intro h1{font-size:clamp(30px,7.8vw,42px);line-height:1.22}
.home-eyebrow{letter-spacing:.3px;font-size:11px}
.home-intro p{font-size:14px;line-height:1.6;max-width:32em}
.home-hero{min-height:252px}
.home-hero-content{padding:24px 18px 18px}
.home-cta{font-size:15px;min-height:49px}
.home-heading h2{font-size:18px;line-height:1.35}
.home-heading button{font-size:11px;white-space:normal;text-align:right;line-height:1.3;max-width:45%}
.home-recent-top{align-items:flex-start}
.home-spent{display:block;font-size:14px;margin:4px 0}
.home-recent-note{font-size:12px;color:var(--muted);margin:7px 0 0}
.home-recent small{display:block}
.home-styles img{aspect-ratio:1.04}
.home-note{line-height:1.5}
.result-body details{font-size:12px;line-height:1.5}
.manual-link{font-size:14px;min-height:44px}
@media(max-width:350px){.home-heading h2{font-size:16px}.home-heading button{font-size:10px}.home-thumbs img{width:25px}}
</style>''')
ui.write_text(s, encoding='utf-8')

s = ar.read_text(encoding='utf-8')
rep('RoomFit 5.4 안정화 AR','RoomFit 5.5 안정화 AR')
rep('ROOMFIT 5.4 · STABLE AR','ROOMFIT 5.5 · AR 배치')
rep('실제 크기로 안정적으로 배치','내 공간에 가구를 놓아보세요.')
rep('밝고 무늬가 있는 바닥을 비춘 뒤, 초록색 조준점이 나타나면 배치하세요. 배치 후에는 위치와 크기가 고정됩니다.','밝은 바닥을 천천히 비춰주세요. 초록색 조준점이 보이면 가구를 배치할 수 있어요. 크기는 등록 규격에 맞춰 고정됩니다.')
rep('안정화 AR 시작','AR 시작하기')
rep('공간 추적이 불안정합니다. 밝은 바닥을 천천히 비춰주세요.','공간 인식이 불안정해요. 휴대폰을 천천히 움직여 주세요.')
rep('바닥 위치 안정됨. 아래 배치 버튼을 눌러주세요.','가구를 배치할 준비가 되었어요.')
rep('조준점을 바닥에 유지하세요 · 안정화 중','바닥을 천천히 비춰주세요. 위치를 확인하는 중이에요.')
rep('바닥을 찾는 중… 수평인 바닥을 비춰주세요.','바닥을 천천히 비춰주세요.')
rep('모형 준비 완료 · 등록 규격 1:1 고정','준비 완료 · 등록 규격 기준 1:1 크기')
rep("anchor?'배치 완료 · 앵커 고정 · 크기 1:1':'배치 완료 · 위치 고정 · 크기 1:1 (앵커 미지원)'","anchor?'배치 완료 · 공간과 잘 어울리는지 확인해 보세요.':'배치 완료 · 위치 고정 (앵커 미지원)'")
ar.write_text(s, encoding='utf-8')

g = root / 'app/build.gradle'
s = g.read_text()
rep("versionCode 540; versionName '5.4'","versionCode 550; versionName '5.5'")
g.write_text(s)
