import * as THREE from 'three';
import { DXFViewer } from 'three-dxf-viewer';
import { explicitElevation } from '../../viewers/three-dxf-viewer/normalize';
import { sceneScope, sourceUnitFromDxf, tagImportedTree } from '../../viewers/three-dxf-viewer/scene-tags';
import { serializeSourceScene } from '../../viewers/three-dxf-viewer/scene-serialization';
import { ThreeDxfViewerAdapter } from '../../viewers/three-dxf-viewer/adapter';

// Recreate the legacy Browser Builder's original black-to-white conversion.
export async function buildLegacyReady(text:string,versionId:string,sourceSha256:string,mismatch:boolean){
  const url=URL.createObjectURL(new Blob([explicitElevation(text)]));
  try{
    const viewer=new DXFViewer();
    viewer.useCache=false;
    const root=await viewer.getFromPath(url,'/fonts/CadKorean.typeface.json');
    if(!root)throw new Error('DXF fixture is empty');
    let legacySlots=0;
    root.traverse(node=>{
      const mesh=node as THREE.Mesh;
      if(!mesh.material)return;
      const whiten=(original:THREE.Material)=>{
        const material=original.clone() as THREE.Material & {color?:THREE.Color};
        if(material.color?.getHex()===0){
          material.color.setHex(0xffffff);
          legacySlots++;
          if(mismatch)mesh.position.x+=1;
        }
        return material;
      };
      mesh.material=Array.isArray(mesh.material)?mesh.material.map(whiten):whiten(mesh.material);
    });
    if(legacySlots!==1)throw new Error('DXF fixture must contain one originally black slot');
    const scope=sceneScope(versionId,sourceSha256,sourceUnitFromDxf(text));
    const packet=await serializeSourceScene(root,tagImportedTree(root,scope),'CUSTOM_DTO');
    return {manifest:packet.manifest,bytes:Array.from(packet.bytes)};
  }finally{
    URL.revokeObjectURL(url);
  }
}

export async function compareWithFailedFrame(text:string, data:Awaited<ReturnType<typeof buildLegacyReady>>){
  const element=document.createElement('div');
  Object.assign(element.style,{width:'480px',height:'240px'});
  document.body.append(element);
  let gl:WebGL2RenderingContext|null=null, armed=false, attempted=false;
  function darkPixels(){
    if(!gl)return 0;
    const pixels=new Uint8Array(gl.drawingBufferWidth*gl.drawingBufferHeight*4);
    gl.readPixels(0,0,gl.drawingBufferWidth,gl.drawingBufferHeight,gl.RGBA,gl.UNSIGNED_BYTE,pixels);
    let count=0;
    for(let i=0;i<pixels.length;i+=4)if(pixels[i]<125&&pixels[i+1]<125&&pixels[i+2]<125)count++;
    return count;
  }
  const {versionId,sourceSha256}=data.manifest.scope;
  const adapter=new ThreeDxfViewerAdapter(element,{versionId,sourceSha256,onViewChange:()=>{
    if(armed&&darkPixels()>30){
      armed=false;attempted=true;
      throw new Error('fixture frame callback failed');
    }
  }});
  try{
    await adapter.loadScene({bytes:Uint8Array.from(data.bytes),manifest:data.manifest,
      assetId:'20600000-0000-4000-8000-000000000010',revision:data.manifest.revision});
    gl=element.querySelector('canvas')!.getContext('webgl2');
    adapter.setCanvasBackground('#ffffff');
    const before=darkPixels();
    armed=true;
    const error=await adapter.compareReadySourceContrast(new TextEncoder().encode(text).buffer,new AbortController().signal)
      .then(()=>null,(e:Error)=>e.message);
    const after=darkPixels();
    adapter.setCanvasBackground('#ffffff');
    return {attempted,error,before,after,nextFrame:darkPixels()};
  }finally{
    adapter.dispose();
    element.remove();
  }
}
Object.assign(window,{buildLegacyReady,compareWithFailedFrame});
