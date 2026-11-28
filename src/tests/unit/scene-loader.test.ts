import {afterEach,describe,expect,it,vi} from 'vitest';
import {createHash,randomBytes} from 'node:crypto';
import * as THREE from 'three';
import {sceneSha256} from '../../domain/scene-digest';
import {CAD_SCENE_CPU_BUILDER,validateSceneManifest} from '../../domain/cad-scene';
import {buildCpuLineCandidate} from '../../server/scene/cpu-line-candidate';
import {validateStoredScenePayload} from '../../domain/scene-payload';
import {sceneScope,tagImportedTree} from '../../viewers/three-dxf-viewer/scene-tags';
import {preflightSceneRoot,serializeSourceScene,restoreSourceScene} from '../../viewers/three-dxf-viewer/scene-serialization';
import {sceneOutlineProjection} from '../../viewers/three-dxf-viewer/scene-projection';
import {ViewerSource,type ReadyScene} from '../../viewers/core/source';
import {ViewerManager,type CadViewerAdapter} from '../../viewers/core/adapter';
const versionId='16400000-0000-4000-8000-000000000001';
const assetId='16400000-0000-4000-8000-000000000002';
const scope=sceneScope(versionId,'a'.repeat(64),'DXF_INSUNITS_4');
async function packet(){
  const root=new THREE.Group();root.position.set(100000000,25,0);
  const line=new THREE.Line(new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(0,0,0),new THREE.Vector3(10,5,0)]),new THREE.LineBasicMaterial());
  line.userData.cadLayer='NO_HANDLE';root.add(line);
  const asset=tagImportedTree(root,scope);
  return {...await serializeSourceScene(root,asset,'CUSTOM_DTO',{textIndex:{hits:[],skipped:{},truncated:false}}),root};
}
afterEach(()=>vi.unstubAllGlobals());
describe('SC-14/15/16 Scene loader',()=>{
  it('admits a measured 7.7 million scalar scene before serialization',()=>{
    const root=new THREE.Group();
    const geometry=new THREE.BufferGeometry();
    geometry.setAttribute('position',new THREE.BufferAttribute(new Float32Array(77_001),3));
    for(let i=0;i<100;i++)root.add(new THREE.Line(geometry));
    expect(preflightSceneRoot(root).attributeScalars).toBe(7_700_100);
  });
  it('rejects one oversized buffer even when the total geometry fits the expanded budget',async()=>{
    const root=new THREE.Group();
    const geometry=new THREE.BufferGeometry();
    geometry.setAttribute('position',new THREE.BufferAttribute(new Float32Array(2_000_001),3));
    root.add(new THREE.Line(geometry,new THREE.LineBasicMaterial()));
    await expect(serializeSourceScene(root,tagImportedTree(root,scope),'CUSTOM_DTO'))
      .rejects.toMatchObject({limit:'attributeScalars'});
  });
  it('restores a scene that reaches the accepted node depth',async()=>{
    const root=new THREE.Group();
    let tail=root;
    for(let i=0;i<128;i++){
      const child=new THREE.Group();
      tail.add(child);
      tail=child;
    }
    const p=await serializeSourceScene(root,tagImportedTree(root,scope),'CUSTOM_DTO');
    const restored=await restoreSourceScene(p.bytes,p.manifest,p.manifest);
    expect(preflightSceneRoot(restored).maxDepth).toBe(128);
  });
  it('checks SHA-256 on LAN HTTP with padding boundaries and binary bytes',()=>{
    for(const length of [0,1,3,55,56,63,64,65,127,128,10000]){
      const bytes=randomBytes(length);expect(sceneSha256(bytes)).toBe(createHash('sha256').update(bytes).digest('hex'));
    }
    expect(sceneSha256(new TextEncoder().encode('abc'))).toBe('ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad');
  });
  it('restores stable domain IDs and projects WCS geometry without Handle mapping or canonical claim',async()=>{
    const p=await packet();const restored=await restoreSourceScene(p.bytes,p.manifest,p.manifest);
    expect(restored.uuid).not.toBe(p.root.uuid);
    expect(restored.children[0].userData.cadSceneRef).toEqual(p.root.children[0].userData.cadSceneRef);
    const projection=sceneOutlineProjection(restored,scope);expect(projection.entities).toHaveLength(1);
    expect(projection.entities[0]).toMatchObject({handle:null,stable:false,layer:'NO_HANDLE',bounds:[100000000,25,100000010,30]});
  });
  it('loads only manifest/blob, never original adapter.load or DXF text Worker',async()=>{
    const p=await packet();const urls:string[]=[];
    vi.stubGlobal('fetch',vi.fn(async(url:string)=>{urls.push(url);return url.endsWith('/scene')?
      Response.json({status:'READY',manifest:p.manifest,assetId,revision:1,contentUrl:`/api/cad-files/${versionId}/scene/content?assetId=${assetId}`}):new Response(p.bytes as BodyInit);}));
    const load=vi.fn(),loadScene=vi.fn(async()=>({empty:false})),dispose=vi.fn();
    const factory=async():Promise<CadViewerAdapter>=>({load,loadScene,getSceneTextIndex:()=>({hits:[],skipped:{},truncated:false}),dispose,fitToView(){},zoomIn(){},zoomOut(){}});
    const manager=new ViewerManager(factory,new ViewerSource(),undefined,'DXF',{...scope,mode:'scene-first'});
    await manager.load(`/api/cad-files/${versionId}/content`,'DXF');await manager.getTextIndex();
    expect(urls).toHaveLength(2);expect(urls.some(url=>url.endsWith('/content'))).toBe(false);
    expect(load).not.toHaveBeenCalled();expect(loadScene).toHaveBeenCalledOnce();expect(manager.getLoadStrategy()).toBe('READY_SCENE');
    manager.dispose();expect(dispose).toHaveBeenCalledOnce();
  });

  it('#225 P1-D: CPU persisted READY loads; unknown Builder/foreign Version/SHA fail closed',async()=>{
    const original=new TextEncoder().encode([
      '0','SECTION','2','HEADER','9','$INSUNITS','70','4','0','ENDSEC',
      '0','SECTION','2','ENTITIES','0','LINE','8','0',
      '10','0','20','0','11','15','21','20','0','ENDSEC','0','EOF','',
    ].join('\n'));
    const originalSha=sceneSha256(original);
    const cpu=await buildCpuLineCandidate({source:original,versionId,sourceSha256:originalSha});
    const endpoint=`/api/cad-files/${versionId}/scene`;
    const blob=`${endpoint}/content?assetId=${assetId}`;
    const ready=(manifest:typeof cpu.manifest)=>({status:'READY',manifest,assetId,revision:0,contentUrl:blob});
    // Old browser-only scope is demonstrably incompatible with a valid CPU manifest.
    expect(()=>validateSceneManifest(cpu.manifest,{
      scope:sceneScope(versionId,originalSha,cpu.manifest.scope.sourceUnit),
      format:'CUSTOM_DTO',byteLength:cpu.bytes.length,sha256:cpu.manifest.sha256,
    })).toThrow('SCENE_MANIFEST_MISMATCH');
    const fetcher=vi.fn(async(url:string)=>url===endpoint
      ?Response.json(ready(cpu.manifest)):new Response(cpu.bytes as BodyInit));
    vi.stubGlobal('fetch',fetcher);
    const source=new ViewerSource();
    const load=vi.fn(),loadScene=vi.fn(async(_scene:ReadyScene)=>({empty:false}));
    const factory=async():Promise<CadViewerAdapter>=>({
      load,loadScene,dispose:vi.fn(),fitToView(){},zoomIn(){},zoomOut(){},
    });
    const manager=new ViewerManager(factory,source,undefined,'DXF',
      {...cpu.manifest.scope,mode:'scene-first'});
    await manager.load(`/api/cad-files/${versionId}/content`,'DXF');
    expect(manager.getLoadStrategy()).toBe('READY_SCENE');
    expect(loadScene).toHaveBeenCalledOnce();expect(load).not.toHaveBeenCalled();
    expect(loadScene.mock.calls[0][0].manifest.scope.builder).toBe(CAD_SCENE_CPU_BUILDER);
    expect(fetcher.mock.calls.map(call=>call[0])).toEqual([endpoint,blob]);
    manager.dispose();
    for(const manifest of [
      {...cpu.manifest,scope:{...cpu.manifest.scope,builder:'not-approved'}},
      {...cpu.manifest,scope:{...cpu.manifest.scope,versionId:'foreign-version'}},
      {...cpu.manifest,scope:{...cpu.manifest.scope,sourceSha256:'f'.repeat(64)}},
    ]){
      const failFetch=vi.fn(async()=>Response.json(ready(manifest)));
      vi.stubGlobal('fetch',failFetch);
      await expect(new ViewerSource().readScene(versionId,originalSha,new AbortController().signal))
        .rejects.toMatchObject({stage:'scene',reasonCode:'REBUILD_REQUIRED'});
      expect(failFetch).toHaveBeenCalledOnce();
    }
    const foreignSha=vi.fn(async()=>Response.json(ready(cpu.manifest)));
    vi.stubGlobal('fetch',foreignSha);
    await expect(new ViewerSource().readScene(versionId,'e'.repeat(64),new AbortController().signal))
      .rejects.toMatchObject({stage:'scene',reasonCode:'REBUILD_REQUIRED'});
    expect(foreignSha).toHaveBeenCalledOnce();
  });

  it.each(['MISSING','REBUILD_REQUIRED','FAILED'])('does not fall back to source for %s',async(status)=>{
    const fetcher=vi.fn(async()=>Response.json({status}));vi.stubGlobal('fetch',fetcher);
    const factory=vi.fn();const manager=new ViewerManager(factory,undefined,undefined,'DXF',{...scope,mode:'scene-first'});
    await expect(manager.load('/original','DXF')).rejects.toMatchObject({stage:'scene'});
    expect(fetcher).toHaveBeenCalledOnce();expect(factory).not.toHaveBeenCalled();
  });
  it('rejects a corrupt body and metadata from another Version, without original fetch',async()=>{
    const p=await packet();const corrupt=p.bytes.slice();corrupt[20]^=1;
    const fetcher=vi.fn().mockResolvedValueOnce(Response.json({status:'READY',manifest:p.manifest,assetId,revision:1,contentUrl:`/api/cad-files/${versionId}/scene/content?assetId=${assetId}`})).mockResolvedValueOnce(new Response(corrupt));
    vi.stubGlobal('fetch',fetcher);
    await expect(new ViewerSource().readScene(versionId,scope.sourceSha256,new AbortController().signal)).rejects.toMatchObject({stage:'scene',reasonCode:'REBUILD_REQUIRED'});
    expect(fetcher).toHaveBeenCalledTimes(2);
    vi.stubGlobal('fetch',vi.fn(async()=>Response.json({status:'READY',manifest:p.manifest})));
    await expect(new ViewerSource().readScene('different-version',scope.sourceSha256,new AbortController().signal)).rejects.toMatchObject({stage:'scene'});
  });
  it('fails closed on network errors and incompatible builders without reading source',async()=>{
    const fetcher=vi.fn().mockRejectedValueOnce(new Error('offline'));vi.stubGlobal('fetch',fetcher);
    await expect(new ViewerSource().readScene(versionId,scope.sourceSha256,new AbortController().signal)).rejects.toMatchObject({stage:'scene'});
    expect(fetcher).toHaveBeenCalledOnce();
    const p=await packet();fetcher.mockResolvedValueOnce(Response.json({status:'READY',manifest:{...p.manifest,scope:{...p.manifest.scope,builder:'unsupported'}}}));
    await expect(new ViewerSource().readScene(versionId,scope.sourceSha256,new AbortController().signal)).rejects.toMatchObject({stage:'scene',reasonCode:'REBUILD_REQUIRED'});
    expect(fetcher).toHaveBeenCalledTimes(2);
  });
  it('cancels Scene transfer before adapter construction',async()=>{
    let signal:AbortSignal|undefined;
    vi.stubGlobal('fetch',vi.fn((_url:string,options:RequestInit)=>new Promise((_resolve,reject)=>{signal=options.signal!;signal.addEventListener('abort',()=>reject(new DOMException('cancelled','AbortError')));})));
    const factory=vi.fn();const manager=new ViewerManager(factory,undefined,undefined,'DXF',{...scope,mode:'scene-first'});
    const pending=manager.load('/original','DXF');const rejected=expect(pending).rejects.toMatchObject({name:'AbortError'});manager.dispose();await rejected;
    expect(signal?.aborted).toBe(true);expect(factory).not.toHaveBeenCalled();
  });
  it('does not classify a READY renderer initialization failure as legacy fallback',async()=>{
    const p=await packet();const fetcher=vi.fn().mockResolvedValueOnce(Response.json({status:'READY',manifest:p.manifest,assetId,revision:0,contentUrl:`/api/cad-files/${versionId}/scene/content?assetId=${assetId}`})).mockResolvedValueOnce(new Response(p.bytes as BodyInit));
    vi.stubGlobal('fetch',fetcher);
    const manager=new ViewerManager(async()=>{throw new Error('GPU unavailable');},undefined,undefined,'DXF',{...scope,mode:'scene-first'});
    await expect(manager.load('/original','DXF')).rejects.toMatchObject({stage:'scene',reasonCode:'RENDERER_UNAVAILABLE'});
    expect(fetcher).toHaveBeenCalledTimes(2);
  });
  it('rejects client sidecars, integer storage corruption and external resource keys even with matching digest',async()=>{
    const p=await packet();
    for(const mutate of [
      (dto:Record<string,unknown>)=>{dto.viewerData={textIndex:{hits:[],skipped:{},truncated:false},memos:[]};},
      (dto:Record<string,unknown>)=>{dto.url='https://example.invalid/asset';},
      (dto:Record<string,unknown>)=>{const root=dto.root as {children:{geometry:{attributes:{position:{arrayType:string;array:number[]}}}}[]};root.children[0].geometry.attributes.position.arrayType='Uint8Array';root.children[0].geometry.attributes.position.array[0]=999;},
    ]){
      const dto=JSON.parse(new TextDecoder().decode(p.bytes));mutate(dto);const bytes=new TextEncoder().encode(JSON.stringify(dto));
      expect(()=>validateStoredScenePayload(bytes,{...p.manifest,byteLength:bytes.length,sha256:sceneSha256(bytes)})).toThrow();
    }
  });
  it('preserves single-material text glyph groups but rejects invalid multi-material references',async()=>{
    const root=new THREE.Group();const geometry=new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(0,0,0),new THREE.Vector3(1,0,0),new THREE.Vector3(1,1,0)]);
    geometry.addGroup(0,3,8);const mesh=new THREE.Mesh(geometry,new THREE.MeshBasicMaterial());root.add(mesh);
    const p=await serializeSourceScene(root,tagImportedTree(root,scope),'CUSTOM_DTO');
    expect(()=>validateStoredScenePayload(p.bytes,p.manifest)).not.toThrow();
    const dto=JSON.parse(new TextDecoder().decode(p.bytes));dto.root.children[0].materials.push(dto.root.children[0].materials[0]);
    const bytes=new TextEncoder().encode(JSON.stringify(dto));
    expect(()=>validateStoredScenePayload(bytes,{...p.manifest,byteLength:bytes.length,sha256:sceneSha256(bytes)})).toThrow();
  });
  it('round-trips dashed line distances and rejects a distance buffer with the wrong vertex count',async()=>{
    const root=new THREE.Group();
    const geometry=new THREE.BufferGeometry().setFromPoints([
      new THREE.Vector3(0,0,0),new THREE.Vector3(3,4,0),new THREE.Vector3(3,8,0),
    ]);
    const line=new THREE.Line(geometry,new THREE.LineDashedMaterial({dashSize:2,gapSize:1}));
    line.computeLineDistances();
    root.add(line);
    const p=await serializeSourceScene(root,tagImportedTree(root,scope),'CUSTOM_DTO');
    const restored=(await restoreSourceScene(p.bytes,p.manifest,p.manifest)).children[0] as THREE.Line;
    expect(Array.from(restored.geometry.getAttribute('lineDistance').array)).toEqual([0,5,9]);
    expect(restored.material).toMatchObject({type:'LineDashedMaterial',dashSize:2,gapSize:1});
    const dto=JSON.parse(new TextDecoder().decode(p.bytes));
    const distance=dto.root.children[0].geometry.attributes.lineDistance;
    distance.array.pop();
    const bytes=new TextEncoder().encode(JSON.stringify(dto));
    expect(()=>validateStoredScenePayload(bytes,{...p.manifest,byteLength:bytes.length,sha256:sceneSha256(bytes)})).toThrow();
  });
  it('#212: CUSTOM_DTO skips redundant root.toJSON and validates nested/repeated blocks and typed geometry before READY',async()=>{
    const root=new THREE.Group();root.name='synthetic';
    const shared=new THREE.BufferGeometry();
    shared.setAttribute('position',new THREE.BufferAttribute(new Float32Array([0,0,0,5,0,0]),3));
    for(let i=0;i<3;i++){
      const block=new THREE.Group();block.name='BLOCK';block.position.set(50*i,10,0);
      const inner=new THREE.Group();inner.name='NESTED';inner.position.set(3,0,0);
      const line=new THREE.Line(shared,new THREE.LineBasicMaterial({color:0x123456}));
      line.userData.cadLayer='SAFE_LAYER';
      inner.add(line);block.add(inner);root.add(block);
    }
    const mesh=new THREE.Mesh(new THREE.BufferGeometry().copy(new THREE.BoxGeometry(1,2,3)),new THREE.MeshBasicMaterial());
    mesh.userData.cadLayer='ANOTHER';root.add(mesh);
    const stats=preflightSceneRoot(root);expect(stats).toMatchObject({sceneNodes:11,geometryCount:4,maxDepth:3});
    const asset=tagImportedTree(root,scope);
    const json=vi.spyOn(root,'toJSON').mockImplementation(()=>{throw new Error('redundant JSON conversion called');});
    const phases:string[]=[];
    const p=await serializeSourceScene(root,asset,'CUSTOM_DTO',{textIndex:{hits:[],skipped:{},truncated:false}},
      phase=>phases.push(phase));
    expect(json).not.toHaveBeenCalled();json.mockRestore();
    expect(phases).toEqual(['CUSTOM_DTO_SERIALIZE','PAYLOAD_VALIDATE']);
    expect(()=>validateStoredScenePayload(p.bytes,p.manifest)).not.toThrow();
    const restored=await restoreSourceScene(p.bytes,p.manifest,p.manifest);
    const sourceRefs:string[]=[];const restoredRefs:string[]=[];
    root.traverse(node=>sourceRefs.push(node.userData.cadSceneRef.id));
    restored.traverse(node=>restoredRefs.push(node.userData.cadSceneRef.id));
    expect(restoredRefs).toEqual(sourceRefs);
    expect(restored.children).toHaveLength(root.children.length);
    const before=root.children[0].children[0].children[0] as THREE.Line;
    const after=restored.children[0].children[0].children[0] as THREE.Line;
    expect(after.geometry.getAttribute('position').array).toEqual(before.geometry.getAttribute('position').array);
    expect(after.userData.cadLayer).toBe('SAFE_LAYER');
    expect(restored.children[1].position.x).toBeCloseTo(50);
  });

});
