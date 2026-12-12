from pathlib import Path
import sys
root=Path(sys.argv[1])
ar=root/'app/src/main/assets/web/ar/index.html'
ui=root/'app/src/main/assets/web/index.html'
java=root/'app/src/main/java/kr/ac/roomfit/app/MainActivity.java'
g=root/'app/build.gradle'
s=ar.read_text(encoding='utf-8')
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:100],s.count(a))
    s=s.replace(a,b,1)

rep('RoomFit 5.5 안정화 AR','RoomFit 5.6 안정화 AR')
rep('ROOMFIT 5.5 · AR 배치','ROOMFIT 5.6 · AR 배치')
rep('<div id="controls"><div class="ar-product">','''<div id="dragArea" aria-label="가구 회전 영역"><span id="dragHint">한 손가락으로 좌우 드래그하여 회전</span></div><div id="controls"><div class="ar-product">''')
rep('<button id="done" disabled>배치 확인 완료</button>','''<button id="done" disabled>배치 확인</button><section id="liveResult" hidden aria-live="polite"><span class="result-kicker">ROOMFIT · 배치 결과</span><h2>배치가 완료되었어요!</h2><b id="liveName"></b><p id="liveDims"></p><p id="liveAngle"></p><small id="saveStatus">결과 기록 준비 중</small><div class="result-buttons"><button id="adjust">계속 회전하기</button><button id="resultMove">다시 배치하기</button><button id="resultExit">AR 종료 · 앱에서 결과 확인</button></div><small>현재 카메라 화면에서 배치 모습을 확인하세요. 화면 녹화 또는 휴대폰 캡처로 실제 모습을 남길 수 있어요.</small></section>''')
rep('<pre id="diagnostic"></pre>','''<section id="endedResult" hidden><span class="result-kicker">ROOMFIT · 배치 기록</span><h2>배치 결과</h2><b id="endedName"></b><p id="endedDims"></p><p id="endedAngle"></p><p id="endedSaved"></p><button id="retryResult">다시 배치하기</button><small>실제 카메라 사진과 공간 좌표는 저장되지 않습니다. RoomFit 앱의 AR 탭에서도 마지막 확인 기록을 볼 수 있습니다.</small></section><pre id="diagnostic"></pre>''')
rep('let THREE,GLTFLoader,renderer','let confirmed=false, finishing=false, lastResult=null, dragPointer=null, lastX=0, saveTask=null;let THREE,GLTFLoader,renderer')
rep("move.disabled=!placed&&!placing;$('done').disabled=!placed||!tracking}","""move.disabled=!placed&&!placing;$('done').disabled=!placed||!tracking||!root?.visible||confirmed||finishing;$('dragArea').classList.toggle('enabled',!!session&&placed&&tracking&&!!root?.visible&&!confirmed&&!finishing);$('dragHint').textContent='좌우 드래그로 회전 · '+angleDeg()+'°';overlay.classList.toggle('confirmed',confirmed);$('liveResult').hidden=!confirmed;rotate.disabled=!placed||!tracking||!root?.visible||confirmed||finishing}""")
rep('function resetPlacement(){version++;','function resetPlacement(){confirmed=false;finishing=false;dragPointer=null;version++;')
rep("function cleanup(){version++;","function cleanup(){confirmed=false;finishing=false;dragPointer=null;version++;")
rep("status('AR 종료. 다시 시작할 수 있습니다.')}","status('AR 종료. 다시 시작할 수 있습니다.');if(lastResult)showEndedResult(lastResult)}")
rep("renderer.setAnimationLoop(null);renderer.domElement.remove();","try{renderer.setAnimationLoop(null)}catch(e){log('animation cleanup '+e.message)}renderer.domElement.remove();")
rep("s.addEventListener('end',cleanup,{once:true});","s.addEventListener('end',()=>queueMicrotask(cleanup),{once:true});")
rep("root.visible=true;tell(anchor?'배치 완료 · 공간과 잘 어울리는지 확인해 보세요.':'배치 완료 · 위치 고정 (앵커 미지원)')","root.visible=true;tell(confirmed?'배치 결과 · 실제 공간에서 확인하세요':anchor?'배치 완료 · 좌우 드래그로 회전':'배치 완료 · 좌우 드래그 (앵커 미지원)')")
rep("rotate.onclick=()=>{if(placed&&tracking){yaw+=Math.PI/4;root.rotation.y=yaw;log('rotate 45deg')}};","rotate.onclick=()=>turnBy(Math.PI/4);")
rep("$('exit').onclick=()=>session?.end();$('done').onclick=()=>{if(placed&&tracking){log('placement confirmed (not persisted)');session?.end()}};","""$('exit').onclick=endAR;$('done').onclick=confirmResult;$('resultExit').onclick=endAR;$('adjust').onclick=()=>{confirmed=false;sync()};$('resultMove').onclick=()=>{resetPlacement();tell('새로운 바닥 위치를 찾아주세요.')};$('retryResult').onclick=()=>{$('endedResult').hidden=true;start.click()};""")
rep("overlay.addEventListener('beforexrselect',e=>e.preventDefault());","""overlay.addEventListener('beforexrselect',e=>e.preventDefault());
function angleDeg(){return Math.round(((yaw*180/Math.PI)%360+360)%360)%360}
function turnBy(radians){if(!placed||!tracking||!root?.visible||confirmed||finishing)return;yaw=(yaw+radians)%(Math.PI*2);root.rotation.y=yaw;sync()}
const drag=$('dragArea');
drag.addEventListener('pointerdown',e=>{if(!drag.classList.contains('enabled')||dragPointer!==null||!e.isPrimary)return;dragPointer=e.pointerId;lastX=e.clientX;try{drag.setPointerCapture(e.pointerId)}catch{}e.preventDefault()});
drag.addEventListener('pointermove',e=>{if(dragPointer!==e.pointerId)return;const dx=e.clientX-lastX;lastX=e.clientX;turnBy(dx*.012);e.preventDefault()});
for(const name of ['pointerup','pointercancel','lostpointercapture'])drag.addEventListener(name,e=>{if(dragPointer===e.pointerId)dragPointer=null});
function showEndedResult(r){$('endedName').textContent=r.name;$('endedDims').textContent=r.dims;$('endedAngle').textContent='회전 각도 '+r.angle+'° (초기 배치 기준)';$('endedSaved').textContent=r.saved?'앱에 확인 기록 저장 완료':'이 화면에서만 확인 가능 · 앱 저장 실패';$('endedResult').hidden=false}
async function confirmResult(){
 if(!session||!placed||!tracking||!root?.visible||confirmed||finishing)return;
 const p=catalog.find(x=>x.arAsset===sel.value);if(!p)return;
 const r={id:p.arAsset,name:p.name,dims:p.arDims.join(' × ')+' cm (가로·깊이·높이)',angle:angleDeg(),saved:false};
 lastResult=r;confirmed=true;dragPointer=null;
 $('liveName').textContent=r.name;$('liveDims').textContent=r.dims;$('liveAngle').textContent='회전 각도 '+r.angle+'° (초기 배치 기준)';
 $('saveStatus').textContent='배치 기록 저장 중…';sync();
 // Confirm in the live AR overlay; never end the XR session on confirmation.
 log('confirmed '+r.id+' angle '+r.angle);
 saveTask=(async()=>{try{const q=new URLSearchParams({id:r.id,angle:String(r.angle)});const response=await fetch('save-result?'+q,{method:'POST',cache:'no-store'});if(!response.ok)throw Error('HTTP '+response.status);r.saved=true;$('saveStatus').textContent='앱에 배치 확인 기록 저장 완료'}catch(e){$('saveStatus').textContent='앱 저장 실패 · 현재 결과는 확인 가능';log('result save failed '+e.message)}if(!session)showEndedResult(r)})();
}
async function endAR(){if(!session||finishing)return;finishing=true;sync();const active=session;try{if(saveTask)await saveTask;if(session===active){renderer.setAnimationLoop(null);await active.end()}}catch(e){finishing=false;if(session===active)renderer.setAnimationLoop(loop);sync();tell('종료하지 못했어요. 다시 시도해 주세요.');log('end failed '+e.message)}}
""")
rep('</style>',"""
[hidden]{display:none!important}#dragArea{position:relative;flex:1;min-height:60px;pointer-events:none;touch-action:none;display:flex;align-items:flex-end;justify-content:center;padding:8px;user-select:none;-webkit-user-select:none}#dragArea.enabled{pointer-events:auto}#dragHint{display:none;background:#20372edb;color:#fff;border-radius:20px;padding:7px 12px;font-size:12px;pointer-events:none}#dragArea.enabled #dragHint{display:block}.confirmed #controls> :not(#liveResult){display:none!important}.confirmed #controls{display:block}#liveResult{pointer-events:auto;touch-action:manipulation;color:#263c33}#liveResult h2,#endedResult h2{font-size:20px;margin:5px 0 8px}#liveResult p,#endedResult p{font-size:13px;margin:4px 0}#liveResult small{display:block;font-size:11px;line-height:1.4;margin:7px 0}.result-kicker{font-size:10px;letter-spacing:1px;color:#597064;font-weight:800}.result-buttons{display:grid;grid-template-columns:1fr 1fr;gap:7px;margin:8px 0}#resultExit{grid-column:span 2}#adjust,#resultMove{background:#dce5d9;color:#263c33}#endedResult{background:white;border:1px solid #dce5d9;border-radius:18px;padding:16px;margin-top:16px}#endedResult small{display:block;font-size:12px;line-height:1.5}#overlay.confirmed #dragArea{pointer-events:none}#liveResult b{display:block;overflow-wrap:anywhere}#saveStatus{font-weight:700}
</style>""")
ar.write_text(s,encoding='utf-8')

# Token-protected loopback endpoint saves only product ID and relative angle.
s=java.read_text(encoding='utf-8')
rep('&&!"HEAD".equals(parts[0]))','&&!"HEAD".equals(parts[0])&&!"POST".equals(parts[0]))')
rep('String f=path.substring(prefix.length());','''String f=path.substring(prefix.length());
  if("POST".equals(parts[0])){
   if(!f.equals("save-result")){reply(c,403,"text/plain",new byte[0],false);return;}
   try{
    Uri query=Uri.parse("http://127.0.0.1"+parts[1]);
    String id=query.getQueryParameter("id");int angle=Integer.parseInt(query.getQueryParameter("angle"));
    if(id==null||!id.matches("p[0-9]{2}")||Integer.parseInt(id.substring(1))>=82||angle<0||angle>=360)throw new IllegalArgumentException();
    org.json.JSONObject result=new org.json.JSONObject();
    result.put("asset",id);result.put("angle",angle);result.put("time",System.currentTimeMillis());
    boolean saved=getSharedPreferences("roomfit_ar",MODE_PRIVATE).edit().putString("last_result",result.toString()).commit();
    reply(c,saved?200:500,"text/plain",new byte[0],false);
   }catch(Exception e){reply(c,400,"text/plain",new byte[0],false);}
   return;
  }''')
rep('public class Bridge {','''public class Bridge {
  @JavascriptInterface public String lastArResult(){return getSharedPreferences("roomfit_ar",MODE_PRIVATE).getString("last_result","{}");}''')
rep(' @Override public void onBackPressed()',''' @Override protected void onResume(){super.onResume();if(web!=null)web.evaluateJavascript("window.rfArResultRefresh && window.rfArResultRefresh()",null);}
 @Override public void onBackPressed()''')
java.write_text(s,encoding='utf-8')

# Show saved result in the Android WebView, including when Chrome is closed.
s=ui.read_text(encoding='utf-8')
rep('RoomFit 5.5 Design Edition','RoomFit 5.6 Design Edition')
rep('AR STUDIO · 5.5','AR STUDIO · 5.6')
rep('function arPanel(){return ','function arPanel(){return arResultCard()+')
rep('function arPanel(){','''let arSeenTime=0;
function readArResult(){try{const r=JSON.parse(window.RoomfitNative?.lastArResult?.()||'{}');const p=CATALOG.find(x=>x.arAsset===r.asset);return p&&Number.isInteger(r.angle)&&r.angle>=0&&r.angle<360&&Number.isFinite(r.time)?{p,angle:r.angle,time:r.time}:null}catch{return null}}
function arResultCard(){const r=readArResult();if(!r)return '';const p=r.p;return '<section class="card ar-last"><div class="kicker">최근 AR 배치 결과</div><h2>배치 확인 완료</h2><div class="ar-last-product"><img src="'+img(p)+'" alt="'+esc(p.name)+'"><div><b>'+esc(p.name)+'</b><p>'+esc(p.arDims.join(' × '))+' cm (가로·깊이·높이)</p><p>회전 '+r.angle+'° · '+won(p.price)+'</p><small>'+esc(p.arBasis)+'</small></div></div><button class="primary full" data-ar="'+esc(p.id)+'">다시 배치하기 →</button><button class="soft full" data-go="furniture">다른 가구 보기</button><p class="muted">상품·각도 확인 기록입니다. 실제 공간 사진과 위치는 저장하지 않습니다.</p></section>'}
window.rfArResultRefresh=function(){const r=readArResult();if(r&&r.time>arSeenTime){arSeenTime=r.time;go('ar')}};
function arPanel(){''')
rep('function projectPage(){return ','function projectPage(){return arResultCard()+')
rep('AR 배치 위치는 저장되지 않습니다. 배치 화면은 휴대폰 화면 캡처로 저장하세요.','배치 확인 기록은 AR 탭에서 확인할 수 있습니다. 실제 공간 모습은 휴대폰 화면 캡처로 남겨 주세요.')
rep('</style>',"""
.ar-last{border:1px solid #c6d5c3;background:#f4f7ef}.ar-last-product{display:flex;align-items:center;gap:12px;margin:14px 0}.ar-last-product img{width:88px;height:88px;object-fit:contain;background:white;border-radius:12px}.ar-last-product>div{min-width:0;overflow-wrap:anywhere;flex:1}.ar-last-product p{font-size:12px;margin:5px 0}.ar-last .soft{margin-top:8px}.ar-last .muted{font-size:12px}
</style>""")
ui.write_text(s,encoding='utf-8')
s=g.read_text()
rep("versionCode 550; versionName '5.5'","versionCode 560; versionName '5.6'")
g.write_text(s)
