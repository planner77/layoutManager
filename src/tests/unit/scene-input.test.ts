import { describe, expect, test } from 'vitest';
import { parseScenePublicationInput } from '../../server/scene/scene-input';

const request=(body:string)=>new Request('https://cad.example.test/api/cad-files/id/scene',{
  method:'POST',headers:{'content-type':'application/json'},body});
describe('#164 bounded Scene publication envelope',()=>{
  test('accepts canonical base64 beyond 1 MiB without regex stack exhaustion',async()=>{
    const bytes=Buffer.alloc(1024*1024+17,0x5a);
    const parsed=await parseScenePublicationInput(request(JSON.stringify({manifest:{synthetic:true},
      bytesBase64:bytes.toString('base64'),expectedRevision:null})));
    expect(parsed.bytes).toEqual(bytes);
    expect(parsed.expectedRevision).toBeNull();
  });
  test('rejects noncanonical and malformed large base64 before any storage call',async()=>{
    const bytes=Buffer.alloc(1024*1024+17,0x5a),base64=bytes.toString('base64');
    for(const value of [base64.slice(0,-1)+'?',base64+'=',base64.slice(0,-1)+'=']){
      await expect(parseScenePublicationInput(request(JSON.stringify({manifest:{},bytesBase64:value,
        expectedRevision:null})))).rejects.toMatchObject({code:'SCENE_INVALID'});
    }
  });
  test('decodes a 33 MiB candidate and rejects a 70 MiB envelope before reading',async()=>{
    const bytes=Buffer.alloc(33*1024*1024,0x5a);
    const parsed=await parseScenePublicationInput(request(JSON.stringify({manifest:{},
      bytesBase64:bytes.toString('base64'),expectedRevision:null})));
    expect(Buffer.compare(parsed.bytes,bytes)).toBe(0);
    const tooLarge=request('{}');
    tooLarge.headers.set('content-length',String(70*1024*1024));
    await expect(parseScenePublicationInput(tooLarge)).rejects.toMatchObject({code:'REQUEST_TOO_LARGE',status:413});
    expect(tooLarge.bodyUsed).toBe(false);
  });
});
