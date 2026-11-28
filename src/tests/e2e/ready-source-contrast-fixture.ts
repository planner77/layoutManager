import * as THREE from 'three';
import { DXFViewer } from 'three-dxf-viewer';
import { explicitElevation } from '../../viewers/three-dxf-viewer/normalize';
import { sceneScope, sourceUnitFromDxf, tagImportedTree } from '../../viewers/three-dxf-viewer/scene-tags';
import { serializeSourceScene } from '../../viewers/three-dxf-viewer/scene-serialization';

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
Object.assign(window,{buildLegacyReady});
