import {test,expect} from '@playwright/test';
import {readFile} from 'node:fs/promises';
import {createHash} from 'node:crypto';
import {build} from 'esbuild';
import type {buildLegacyReady,compareWithFailedFrame} from './ready-source-contrast-fixture';
import {CANVAS_BACKGROUND_KEY} from '../../features/cad-viewer/canvas-background';
import {masterFields} from './master-helper';
import {clickViewerCommand,clickViewerTestCommand,openViewerMenu} from './viewer-menu-helper';

const dxf='0\nSECTION\n2\nENTITIES\n0\nLINE\n8\n0\n10\n0\n20\n0\n11\n100\n21\n100\n0\nENDSEC\n0\nEOF\n';

async function exportCanonical(page:import('@playwright/test').Page, format: 'glb' | 'gltf'){
  await clickViewerCommand(page,'drawing','GLB/glTF 내보내기');
  const dialog=page.getByTestId('cad-exchange-dialog');await expect(dialog).toBeVisible();
  await dialog.getByRole('combobox',{name:'형식',exact:true}).selectOption(format);
  const unit=dialog.getByRole('combobox',{name:'원본 단위'});
  if(await unit.isVisible()&&await unit.isEnabled())await unit.selectOption({label:'mm (0.001m)'});
  await dialog.getByTestId('cad-exchange-review').click();
  await expect(dialog.getByTestId('cad-exchange-preview')).toBeVisible();
  const ack=dialog.getByTestId('cad-exchange-partial-ack');if(await ack.count())await ack.check();
  const pending=page.waitForEvent('download');await dialog.getByTestId('cad-exchange-download').click();
  const download=await pending;const bytes=await readFile((await download.path())!);
  expect(download.suggestedFilename()).toMatch(new RegExp(`\\.${format}$`));
  if(format==='glb')expect(bytes.subarray(0,4).toString('ascii')).toBe('glTF');
  else expect(JSON.parse(bytes.toString('utf8')).asset.version).toBe('2.0');
  await dialog.getByRole('button',{name:'취소 / 닫기'}).click();
  return bytes;
}

test('AC-BG-05 explicitly compares a legacy Browser READY scene and repaints only its verified black-origin line', async({page,request})=>{
  test.setTimeout(120_000);
  const text=[
    '0','SECTION','2','HEADER','9','$INSUNITS','70','4','0','ENDSEC','0','SECTION','2','ENTITIES',
    ...[0,7,1].flatMap((color,i)=>['0','LINE','5',`A${i+1}`,'8','0','62',String(color),
      '10','0','20',String(i*20),'11','100','21',String(i*20)]),
    '0','ENDSEC','0','EOF','',
  ].join('\n');
  const original=Buffer.from(text), sha=createHash('sha256').update(original).digest('hex');
  const uploaded=await request.post('/api/cad-files',{multipart:{
    file:{name:'legacy-browser-ready.dxf',mimeType:'application/octet-stream',buffer:original},
    ...(await masterFields(request,{businessUnit:'ReadyContrast206',site:'render',building:'A',floor:'1'})),
    registeredAt:'2026-11-28',makeCurrent:'true',deletePassword:'1234',
  }});
  expect(uploaded.status()).toBe(201);
  const {id}=await uploaded.json();
  const sceneUrl=`/api/cad-files/${id}/scene`;
  const assetId='20600000-0000-4000-8000-000000000008';
  const bundle=await build({entryPoints:['tests/e2e/ready-source-contrast-fixture.ts'],bundle:true,
    platform:'browser',format:'iife',write:false});
  await page.route('**/__ready-contrast-fixture.js',route=>route.fulfill({
    contentType:'application/javascript',body:bundle.outputFiles[0].text,
  }));
  await page.route('**/__ready-contrast-fixture',route=>route.fulfill({
    contentType:'text/html',body:'<!doctype html><script src="/__ready-contrast-fixture.js"></script>',
  }));
  await page.addInitScript(key=>{
    localStorage.setItem(key,'#ffffff');
    const getContext=HTMLCanvasElement.prototype.getContext;
    HTMLCanvasElement.prototype.getContext=function(this:HTMLCanvasElement,type:string,options?:WebGLContextAttributes){
      return Reflect.apply(getContext,this,[type,type==='webgl2'?{...options,preserveDrawingBuffer:true}:options]);
    } as typeof getContext;
  },CANVAS_BACKGROUND_KEY);
  await page.goto('/__ready-contrast-fixture');
  const packets=await page.evaluate(async({text,id,sha})=>{
    const fixture=window as unknown as {buildLegacyReady:typeof buildLegacyReady};
    return [await fixture.buildLegacyReady(text,id,sha,false), await fixture.buildLegacyReady(text,id,sha,true)];
  },{text,id,sha});
  const failedFrame=await page.evaluate(({text,packet})=>{
    const fixture=window as unknown as {compareWithFailedFrame:typeof compareWithFailedFrame};
    return fixture.compareWithFailedFrame(text,packet);
  },{text,packet:packets[0]});
  expect(failedFrame).toEqual({attempted:true,error:'fixture frame callback failed',before:0,after:0,nextFrame:0});
  let packet=packets[0],gets=0,badSource=false;
  const delayed={hold:undefined as Promise<void>|undefined,finished:false};
  await page.route(`**${sceneUrl}`,route=>route.fulfill({json:{
    status:'READY',assetId,revision:packet.manifest.revision,manifest:packet.manifest,
    contentUrl:`${sceneUrl}/content?assetId=${assetId}`,
  }}));
  await page.route(`**${sceneUrl}/content?assetId=${assetId}`,route=>route.fulfill({
    contentType:'application/octet-stream',body:Buffer.from(packet.bytes),
  }));
  await page.route(`**/api/cad-files/${id}/content`,async route=>{
    gets++;
    if(delayed.hold){
      await delayed.hold;
      await route.continue().catch(()=>undefined);
      delayed.finished=true;
      return;
    }
    if(badSource)await route.fulfill({status:200,body:'different DXF bytes'});
    else await route.continue();
  });
  const canvas=page.getByTestId('cad-canvas').locator('canvas');
  const countDark=()=>canvas.evaluate(node=>{
    const gl=(node as HTMLCanvasElement).getContext('webgl2')!;
    const pixels=new Uint8Array(gl.drawingBufferWidth*gl.drawingBufferHeight*4);
    gl.readPixels(0,0,gl.drawingBufferWidth,gl.drawingBufferHeight,gl.RGBA,gl.UNSIGNED_BYTE,pixels);
    let dark=0;
    for(let i=0;i<pixels.length;i+=4)if(pixels[i]<125&&pixels[i+1]<125&&pixels[i+2]<125)dark++;
    return dark;
  });
  const status=page.getByTestId('viewer-source-contrast-status');
  await page.goto(`/cad/versions/${id}/viewer?renderer=three-dxf-viewer`);
  await expect(page.getByTestId('scene-status')).toContainText('READY');
  await expect(canvas).toBeVisible();
  expect(await countDark()).toBe(0);
  expect(gets).toBe(0);
  const glb=await exportCanonical(page,'glb'),gltf=await exportCanonical(page,'gltf');
  await clickViewerCommand(page,'view','원본 DXF 색상 대조');
  await expect(status).toContainText('재질 1개');
  expect(await countDark()).toBeGreaterThan(30);
  expect(gets).toBe(1);
  await clickViewerCommand(page,'view','배경색 설정');
  const background=page.getByTestId('canvas-background-dialog');
  await background.getByLabel('HEX 색상').fill('#000000');
  await background.getByRole('button',{name:'닫기'}).click();
  await clickViewerCommand(page,'view','배경색 설정');
  await background.getByLabel('HEX 색상').fill('#ffffff');
  await background.getByRole('button',{name:'닫기'}).click();
  expect(await countDark()).toBeGreaterThan(30);
  expect(gets).toBe(1);
  expect((await exportCanonical(page,'glb')).equals(glb)).toBe(true);
  expect((await exportCanonical(page,'gltf')).equals(gltf)).toBe(true);
  expect(gets).toBe(1);

  badSource=true;
  await clickViewerCommand(page,'view','원본 DXF 색상 대조');
  await expect(status).toContainText('체크섬');
  expect(await countDark()).toBeGreaterThan(30);
  badSource=false;
  packet=packets[1];
  await page.reload();
  await expect(page.getByTestId('scene-status')).toContainText('READY');
  await expect(canvas).toBeVisible();
  await clickViewerCommand(page,'view','원본 DXF 색상 대조');
  await expect(status).toContainText('대응하지 않습니다');
  expect(await countDark()).toBe(0);

  packet=packets[0];
  await page.reload();
  await expect(page.getByTestId('scene-status')).toContainText('READY');
  let release!:()=>void;
  delayed.hold=new Promise<void>(resolve=>{release=resolve;});
  try{
    await clickViewerCommand(page,'view','원본 DXF 색상 대조');
    await expect(status).toContainText('대조 중');
    await expect.poll(()=>gets).toBe(4);
    await clickViewerCommand(page,'drawing','다시 불러오기');
    await expect(page.getByTestId('viewer-loading-overlay')).toHaveCount(0);
    await expect(status).toHaveCount(0);
    expect(await countDark()).toBe(0);
  }finally{
    release();
  }
  await expect.poll(()=>delayed.finished).toBe(true);
  await expect(status).toHaveCount(0);
  expect(await countDark()).toBe(0);
});

test('T215-02/03 shared status is server-derived, OFF skips session and focus revalidates without polling',async({page})=>{
  let gate:'ACTIVE'|'OFF'|'BLOCKED'='ACTIVE',sessionStatus=401,statusRequests=0,sessionRequests=0;
  let statusHttp=200,actorValid=true,delayNext=false,releaseDelayed:(()=>void)|undefined;
  await page.route('**/api/g7-runtime/status',async route=>{
    statusRequests++;
    if(statusHttp!==200){await route.fulfill({status:statusHttp,json:{error:{code:'STATUS_UNAVAILABLE'}}});return;}
    await route.fulfill({json:{state:gate,authEnabled:gate==='ACTIVE',cadWriteEnabled:gate==='ACTIVE'}});
  });
  await page.route('**/api/g7-runtime/auth/session',async route=>{
    sessionRequests++;
    const observed=sessionStatus;
    if(delayNext){delayNext=false;await new Promise<void>(resolve=>{releaseDelayed=resolve;});}
    if(observed!==200)await route.fulfill({status:observed,json:{error:{code:'UNAUTHENTICATED'}}}).catch(()=>{});
    else await route.fulfill({json:{actor:{id:actorValid?'private-215-id':'',status:'ACTIVE',roles:['Reader','Admin','unknown']},csrfToken:'private-215-csrf'}}).catch(()=>{});
  });
  await page.goto('/');
  await expect(page.getByTestId('app-session-status')).toContainText('로그인 필요');
  expect(sessionRequests).toBeGreaterThan(0);
  sessionStatus=200;
  await page.evaluate(()=>window.dispatchEvent(new Event('focus')));
  await expect(page.getByTestId('app-session-status')).toContainText('로그인됨 · Admin, Reader');
  expect(await page.locator('body').innerText()).not.toMatch(/private-215/);
  await page.setViewportSize({width:320,height:720});
  expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth)).toBe(true);
  delayNext=true;
  await page.evaluate(()=>window.dispatchEvent(new Event('focus')));
  await expect.poll(()=>Boolean(releaseDelayed)).toBe(true);
  sessionStatus=401;
  await page.evaluate(()=>window.dispatchEvent(new Event('focus')));
  await expect(page.getByTestId('app-session-status')).toContainText('로그인 필요');
  releaseDelayed?.();
  await expect(page.getByTestId('app-session-status')).toContainText('로그인 필요');
  sessionStatus=403;
  await page.evaluate(()=>window.dispatchEvent(new Event('focus')));
  await expect(page.getByTestId('app-session-status')).toContainText('인증 확인 불가');
  sessionStatus=200;actorValid=false;
  await page.evaluate(()=>window.dispatchEvent(new Event('focus')));
  await expect(page.getByTestId('app-session-status')).toContainText('인증 확인 불가');
  const count=sessionRequests;
  await page.waitForTimeout(800);
  expect(sessionRequests).toBe(count);
  gate='OFF';
  await page.evaluate(()=>window.dispatchEvent(new Event('focus')));
  await expect(page.getByTestId('app-session-status')).toContainText('인증 미사용');
  expect(sessionRequests).toBe(count);
  gate='BLOCKED';
  await page.evaluate(()=>window.dispatchEvent(new Event('focus')));
  await expect(page.getByTestId('app-session-status')).toContainText('인증 구성 대기');
  statusHttp=503;
  await page.evaluate(()=>window.dispatchEvent(new Event('focus')));
  await expect(page.getByTestId('app-session-status')).toContainText('인증 확인 불가');
  expect(statusRequests).toBeGreaterThan(1);
});

test('T206-01/02/04 Three DXF background changes real canvas pixels in place and survives reload',async({page,request})=>{
  test.setTimeout(120_000);
  const response=await request.post('/api/cad-files',{multipart:{
    file:{name:'background-206.dxf',mimeType:'application/octet-stream',buffer:Buffer.from(dxf)},
    ...(await masterFields(request,{businessUnit:'Background206',site:'render',building:'A',floor:'1'})),
    registeredAt:'2026-11-12',makeCurrent:'true',deletePassword:'1234',
  }});
  expect(response.status()).toBe(201);
  const file=await response.json();
  let sourceGets=0;
  await page.route('**/api/cad-files/*/content',async route=>{sourceGets++;await route.continue();});
  await page.goto(`/cad/versions/${file.id}/viewer?renderer=three-dxf-viewer`);
  await expect(page.getByTestId('viewer-active-renderer')).toHaveText('three-dxf-viewer');
  await expect(page.getByRole('status')).toHaveText('도면 표시 완료');
  await expect(page.getByTestId('viewer-loading-overlay')).toHaveCount(0);
  await expect(page.getByTestId('viewer-session-status')).toContainText('인증 미사용');
  await expect(page.getByTestId('viewer-session-status')).toHaveAttribute('aria-live','polite');
  const canvas=page.getByTestId('cad-viewer-shell').locator('canvas').first();
  await canvas.evaluate(node=>{node.setAttribute('data-background-test','same-canvas');Reflect.set(window,'__backgroundGl',(node as HTMLCanvasElement).getContext('webgl2'));});
  const beforeGets=sourceGets;
  const sample=async()=>{
    const png=(await canvas.screenshot()).toString('base64');
    return page.evaluate(async base64=>{
      const image=new Image();image.src=`data:image/png;base64,${base64}`;await image.decode();
      const scratch=document.createElement('canvas');scratch.width=image.width;scratch.height=image.height;
      const context=scratch.getContext('2d')!;context.drawImage(image,0,0);
      return [...context.getImageData(3,3,1,1).data].slice(0,3);
    },png);
  };
  const contrastPixels=async(bright:boolean)=>{
    const png=(await canvas.screenshot()).toString('base64');
    return page.evaluate(async ({base64,bright})=>{
      const image=new Image();image.src=`data:image/png;base64,${base64}`;await image.decode();
      const scratch=document.createElement('canvas');scratch.width=image.width;scratch.height=image.height;
      const context=scratch.getContext('2d')!;context.drawImage(image,0,0);
      const pixels=context.getImageData(0,0,image.width,image.height).data;
      let count=0;
      for(let i=0;i<pixels.length;i+=4){
        if(bright?pixels[i]>180&&pixels[i+1]>180&&pixels[i+2]>180:
          pixels[i]<75&&pixels[i+1]<75&&pixels[i+2]<75)count++;
      }
      return count;
    },{base64:png,bright});
  };
  const black=await sample();expect(black.every(channel=>channel<25)).toBe(true);
  expect(await contrastPixels(true)).toBeGreaterThan(10);
  const originalGlb=await exportCanonical(page,'glb');
  const originalGltf=await exportCanonical(page,'gltf');
  await openViewerMenu(page,'view');await page.getByTestId('viewer-menu-canvas-background').click();
  const dialog=page.getByTestId('canvas-background-dialog');await expect(dialog).toBeVisible();
  await page.evaluate(()=>new Promise<void>(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>resolve()))));
  await expect(dialog.getByLabel('Canvas 배경색 선택')).toBeFocused();
  await page.keyboard.press('Shift+Tab');await expect(dialog.getByRole('button',{name:'닫기'})).toBeFocused();
  await page.keyboard.press('Tab');await expect(dialog.getByLabel('Canvas 배경색 선택')).toBeFocused();
  await dialog.getByRole('button',{name:'팔레트 7 #173e35'}).click();
  await dialog.getByRole('button',{name:'닫기'}).click();
  const green = await sample();
  expect(green).toEqual([23,62,53]);
  const savedColor = () => page.evaluate(key => localStorage.getItem(key), CANVAS_BACKGROUND_KEY);
  expect(await savedColor()).toBe('#173e35');
  await page.context().grantPermissions(['clipboard-read','clipboard-write']);
  await page.evaluate(() => navigator.clipboard.writeText('#0956ab99'));
  await openViewerMenu(page,'view');
  await page.getByTestId('viewer-menu-canvas-background').click();
  const hex = dialog.getByLabel('HEX 색상');
  await hex.press('ControlOrMeta+a');
  await hex.press('ControlOrMeta+v');
  await expect(hex).toHaveValue('#0956ab99');
  await expect(hex).toHaveAttribute('aria-invalid', 'true');
  await expect(dialog.getByRole('alert')).toContainText('마지막 유효색');
  await expect(dialog.getByRole('status')).toHaveText('#173e35');
  await dialog.getByRole('button',{name:'닫기'}).click();
  expect(await sample()).toEqual(green);
  expect(await savedColor()).toBe('#173e35');
  await openViewerMenu(page,'view');
  await page.getByTestId('viewer-menu-canvas-background').click();
  await hex.fill('#ffffff');
  await expect(hex).toHaveAttribute('aria-invalid', 'false');
  await expect(dialog.getByText('현재 색상:')).toContainText('#ffffff');
  await dialog.getByRole('button',{name:'닫기'}).click();
  const white=await sample();expect(white.every(channel=>channel>230)).toBe(true);
  expect(await contrastPixels(false)).toBeGreaterThan(10);
  await openViewerMenu(page,'view');await page.getByTestId('viewer-menu-canvas-background').click();
  await dialog.getByLabel('HEX 색상').fill('#123');
  await expect(dialog.getByRole('alert')).toContainText('마지막 유효색');
  await dialog.getByRole('button',{name:'닫기'}).click();
  expect(await sample()).toEqual(white);
  await openViewerMenu(page,'view');await page.getByTestId('viewer-menu-canvas-background').click();
  await dialog.getByRole('button',{name:'기본 검정 복원'}).click();
  await expect(dialog).toContainText('#000000');
  for(let i=0;i<20;i++)await dialog.getByLabel('HEX 색상').fill(i%2?'#262626':'#ffffff');
  await dialog.getByRole('button',{name:'닫기'}).click();
  expect((await exportCanonical(page,'glb')).equals(originalGlb)).toBe(true);
  expect((await exportCanonical(page,'gltf')).equals(originalGltf)).toBe(true);
  expect(sourceGets).toBe(beforeGets);
  const original=await request.get(`/api/cad-files/${file.id}/content`);
  expect(original.ok()).toBe(true);
  expect(await original.body()).toEqual(Buffer.from(dxf));
  expect(await canvas.getAttribute('data-background-test')).toBe('same-canvas');
  expect(await canvas.evaluate(node=>(node as HTMLCanvasElement).getContext('webgl2')===Reflect.get(window,'__backgroundGl'))).toBe(true);
  await page.reload();
  await expect(page.getByRole('status')).toHaveText('도면 표시 완료');
  await openViewerMenu(page,'view');await page.getByTestId('viewer-menu-canvas-background').click();
  await expect(page.getByTestId('canvas-background-dialog')).toContainText('#262626');
  await page.keyboard.press('Escape');
  await expect(page.getByTestId('canvas-background-dialog')).toHaveCount(0);
  await expect(page.locator('[data-viewer-group="view"]')).toBeFocused();
  await page.setViewportSize({width:320,height:720});
  await openViewerMenu(page,'view');await page.getByTestId('viewer-menu-canvas-background').click();
  const dialogBounds=await page.getByTestId('canvas-background-dialog').boundingBox();
  expect(dialogBounds).not.toBeNull();expect(dialogBounds!.x).toBeGreaterThanOrEqual(0);
  expect(dialogBounds!.x+dialogBounds!.width).toBeLessThanOrEqual(320);
  expect(dialogBounds!.y+dialogBounds!.height).toBeLessThanOrEqual(720);
  await page.keyboard.press('Escape');
  await expect(page.getByTestId('canvas-background-dialog')).toHaveCount(0);
  await clickViewerCommand(page,'view','전체 화면 종료');
  await expect(page.getByTestId('cad-viewer-shell')).toHaveAttribute('data-fullscreen','false');
  await clickViewerCommand(page,'view','브라우저 전체 화면');
  await expect(page.getByTestId('cad-viewer-shell')).toHaveAttribute('data-native-fullscreen','true');
  await expect(page.getByTestId('viewer-session-status')).toHaveAttribute('aria-live','polite');
  await expect(page.getByTestId('app-session-status')).toHaveAttribute('aria-live','off');
  await clickViewerCommand(page,'view','브라우저 전체 화면 해제');
  await expect(page.getByTestId('cad-viewer-shell')).toHaveAttribute('data-native-fullscreen','false');
  await openViewerMenu(page,'view');
  await page.getByRole('menuitemradio',{name:'dxf-viewer',exact:true}).click();
  await expect(page.getByTestId('viewer-active-renderer')).toHaveText('dxf-viewer');
  const dxfMenu=await openViewerMenu(page,'view');
  await expect(dxfMenu.getByTestId('viewer-menu-canvas-background')).toHaveAttribute('aria-disabled','true');
  await dxfMenu.getByRole('menuitemradio',{name:'three-dxf-viewer',exact:true}).click();
  await expect(page.getByTestId('viewer-active-renderer')).toHaveText('three-dxf-viewer');
  await expect(page.getByRole('status')).toHaveText('도면 표시 완료');
  await openViewerMenu(page,'view');await page.getByTestId('viewer-menu-canvas-background').click();
  await expect(page.getByTestId('canvas-background-dialog')).toContainText('#262626');
  await page.evaluate(()=>{Storage.prototype.setItem=()=>{throw Error('blocked');};});
  await page.getByTestId('canvas-background-dialog').getByRole('button',{name:'팔레트 2 #ffffff'}).click();
  await expect(page.getByTestId('canvas-background-dialog')).toContainText('저장하지 못했습니다');
  await expect(page.getByTestId('canvas-background-dialog')).toContainText('#ffffff');
  await page.getByTestId('canvas-background-dialog').getByRole('button',{name:'닫기'}).click();
  await page.reload();
  await expect(page.getByRole('status')).toHaveText('도면 표시 완료');
  await openViewerMenu(page,'view');await page.getByTestId('viewer-menu-canvas-background').click();
  await expect(page.getByTestId('canvas-background-dialog')).toContainText('#262626');
  await page.getByTestId('canvas-background-dialog').getByRole('button',{name:'닫기'}).click();
  const second=await page.context().newPage();
  await second.goto(`/cad/versions/${file.id}/viewer?renderer=three-dxf-viewer`);
  await expect(second.getByRole('status')).toHaveText('도면 표시 완료');
  await openViewerMenu(second,'view');await second.getByTestId('viewer-menu-canvas-background').click();
  await expect(second.getByTestId('canvas-background-dialog')).toContainText('#262626');
  await second.getByTestId('canvas-background-dialog').getByRole('button',{name:'팔레트 2 #ffffff'}).click();
  await expect(second.getByTestId('canvas-background-dialog')).toContainText('#ffffff');
  await openViewerMenu(page,'view');await page.getByTestId('viewer-menu-canvas-background').click();
  await expect(page.getByTestId('canvas-background-dialog')).toContainText('#ffffff');
  await second.close();
});

test('T206-05 mobile menu remains pointer reachable after background Escape and resize',async({page,request})=>{
  test.setTimeout(25_000);
  const response=await request.post('/api/cad-files',{multipart:{
    file:{name:'mobile-206.dxf',mimeType:'application/octet-stream',buffer:Buffer.from(dxf)},
    ...(await masterFields(request,{businessUnit:'Mobile206',site:'render',building:'A',floor:'1'})),
    registeredAt:'2026-11-12',makeCurrent:'true',deletePassword:'1234',
  }});
  expect(response.status()).toBe(201);
  const file=await response.json();
  await page.goto(`/cad/versions/${file.id}/viewer?renderer=three-dxf-viewer`);
  await expect(page.getByRole('status')).toHaveText('도면 표시 완료');
  await page.reload();
  await expect(page.getByRole('status')).toHaveText('도면 표시 완료');
  await openViewerMenu(page,'view');await page.getByTestId('viewer-menu-canvas-background').click();
  await expect(page.getByTestId('canvas-background-dialog')).toBeVisible();
  await page.keyboard.press('Escape');
  await expect(page.locator('[data-viewer-group="view"]')).toBeFocused();
  await page.setViewportSize({width:320,height:720});
  await openViewerMenu(page,'view');
  await expect(page.getByRole('menu',{name:'보기 명령'})).toBeVisible();
});

test('T215-04 Viewer account link asks before discarding a live source selection',async({page,request})=>{
  const polygon=Buffer.from([
    '0','SECTION','2','HEADER','9','$INSUNITS','70','4','0','ENDSEC',
    '0','SECTION','2','ENTITIES','0','LWPOLYLINE','5','A1','8','EQUIP','90','4','70','1',
    '10','0','20','0','10','100','20','0','10','100','20','100','10','0','20','100',
    '0','ENDSEC','0','EOF','',
  ].join('\n'));
  const response=await request.post('/api/cad-files',{multipart:{
    file:{name:'account-guard-215.dxf',mimeType:'application/octet-stream',buffer:polygon},
    ...(await masterFields(request,{businessUnit:'AccountGuard215',site:'selection',building:'A',floor:'1'})),
    registeredAt:'2026-11-12',makeCurrent:'true',deletePassword:'1234',
  }});
  expect(response.status()).toBe(201);const file=await response.json();
  await page.goto(`/cad/versions/${file.id}/viewer?renderer=three-dxf-viewer`);
  await expect(page.getByRole('status')).toHaveText('도면 표시 완료');
  await clickViewerTestCommand(page,'viewer-menu-outline-tool');
  const canvas=page.getByTestId('cad-canvas').locator('canvas');const rect=await canvas.boundingBox();expect(rect).not.toBeNull();
  await page.mouse.move(rect!.x+5,rect!.y+5);await page.mouse.down();
  await page.mouse.move(rect!.x+rect!.width-5,rect!.y+rect!.height-5,{steps:8});await page.mouse.up();
  await expect(page.getByTestId('outline-selection-count')).toContainText('선택 1개');
  await page.route('**/api/g7-runtime/status',route=>route.fulfill({json:{state:'ACTIVE',authEnabled:true,cadWriteEnabled:true}}));
  await page.route('**/api/g7-runtime/auth/session',route=>route.fulfill({json:{actor:{id:'private-id',status:'ACTIVE',roles:['Reader']},csrfToken:'private-token'}}));
  await page.evaluate(()=>window.dispatchEvent(new Event('focus')));
  await expect(page.getByTestId('viewer-session-status')).toContainText('로그인됨 · Reader');
  page.once('dialog',async dialog=>{expect(dialog.type()).toBe('confirm');await dialog.dismiss();});
  await page.getByTestId('viewer-session-status').getByRole('link').click();
  await expect(page).toHaveURL(new RegExp(`/cad/versions/${file.id}/viewer`));
  await expect(page.getByTestId('outline-selection-count')).toContainText('선택 1개');
});
