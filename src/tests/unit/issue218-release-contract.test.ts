import { describe, expect, test } from 'vitest';
import packageInfo from '../../package.json';
import lock from '../../package-lock.json';
import { GREENFIELD_UPGRADE_REGISTRY as registry, resolveUpgradeChain } from
  '../../server/g7-operational/greenfield-upgrade-registry';
import {SCENE_BUILD_JOB_MIGRATION_SQL, SCENE_JOB_MIGRATION_NAME,
  SCENE_BUILD_JOB_MIGRATION_CHECKSUM} from
  '../../server/g7-operational/scene-job-ddl';

describe('#218/#225 Scene v2 → durable Job forward G7 release',()=>{
  test('0.60.0 remains immutable and 0.61.0 is a separate reviewed CPU migration',()=>{
    expect(lock.version).toBe(packageInfo.version);
    expect(lock.packages[''].version).toBe(packageInfo.version);
    const previous=registry.releases.find(r=>r.version==='0.58.1')!;
    const v59=registry.releases.find(r=>r.version==='0.59.0')!;
    const v60=registry.releases.find(r=>r.version==='0.60.0')!;
    const next=registry.releases.find(r=>r.version===packageInfo.version)!;
    const v62=registry.releases.find(r=>r.version==='0.62.0')!;
    expect(v59).toEqual({...previous,version:'0.59.0'});
    expect(v60.schemaId).toBe('G7-GREENFIELD-SCENE-JOBS-20261104-1');
    expect(v62.schemaId).toBe('G7-GREENFIELD-CPU-WORKER-20261104-1');
    expect(next.schemaId).toBe('G7-GREENFIELD-UNIFIED-TREE-20261113-1');
    expect(v62.schemaId).not.toBe(v60.schemaId);
    expect(next.checksum).not.toBe(v60.checksum);
    expect(resolveUpgradeChain(registry,'0.58.1','0.59.0'))
      .toEqual([{from:'0.58.1',to:'0.59.0',kind:'COMPATIBLE'}]);
    const chain=resolveUpgradeChain(registry,'0.59.0','0.60.0');
    expect(chain).toHaveLength(1);
    expect(chain[0]).toMatchObject({
      from:'0.59.0',to:'0.60.0',kind:'MIGRATION',
      sql:SCENE_BUILD_JOB_MIGRATION_SQL,
      migrationName:SCENE_JOB_MIGRATION_NAME,
      migrationChecksum:SCENE_BUILD_JOB_MIGRATION_CHECKSUM,
    });
    const cpuChain=resolveUpgradeChain(registry,'0.60.0','0.61.0');
    expect(cpuChain).toHaveLength(1);
    expect(cpuChain[0]).toMatchObject({from:'0.60.0',to:'0.61.0',kind:'MIGRATION'});
    const v61=registry.releases.find(r=>r.version==='0.61.0')!;
    expect(v62).toEqual({...v61,version:'0.62.0'});
    expect(next.schemaId).not.toBe(v62.schemaId);
    expect(resolveUpgradeChain(registry,'0.62.0','0.63.0')).toMatchObject([{kind:'MIGRATION'}]);
    const v63=registry.releases.find(r=>r.version==='0.63.0')!;
    expect(next).toEqual({...v63,version:packageInfo.version});
    expect(resolveUpgradeChain(registry,'0.64.2','0.64.3'))
      .toEqual([{from:'0.64.2',to:'0.64.3',kind:'COMPATIBLE'}]);
    expect(()=>resolveUpgradeChain(registry,'0.64.3','0.64.2'))
      .toThrow('G7_UPGRADE_UNSUPPORTED_PATH');
    expect(resolveUpgradeChain(registry,'0.64.4','0.64.5'))
      .toEqual([{from:'0.64.4',to:'0.64.5',kind:'COMPATIBLE'}]);
    expect(()=>resolveUpgradeChain(registry,'0.64.5','0.64.4'))
      .toThrow('G7_UPGRADE_UNSUPPORTED_PATH');
    expect(resolveUpgradeChain(registry,'0.64.3','0.64.4'))
      .toEqual([{from:'0.64.3',to:'0.64.4',kind:'COMPATIBLE'}]);
    expect(()=>resolveUpgradeChain(registry,'0.64.4','0.64.3'))
      .toThrow('G7_UPGRADE_UNSUPPORTED_PATH');
    expect(resolveUpgradeChain(registry,'0.64.1','0.64.2'))
      .toEqual([{from:'0.64.1',to:'0.64.2',kind:'COMPATIBLE'}]);
    expect(resolveUpgradeChain(registry,'0.64.0','0.64.1'))
      .toEqual([{from:'0.64.0',to:'0.64.1',kind:'COMPATIBLE'}]);
    expect(resolveUpgradeChain(registry,'0.63.0','0.63.1'))
      .toEqual([{from:'0.63.0',to:'0.63.1',kind:'COMPATIBLE'}]);
    expect(resolveUpgradeChain(registry,'0.63.1','0.64.0'))
      .toEqual([{from:'0.63.1',to:'0.64.0',kind:'COMPATIBLE'}]);
    expect(resolveUpgradeChain(registry,'0.61.1','0.62.0'))
      .toEqual([{from:'0.61.1',to:'0.62.0',kind:'COMPATIBLE'}]);
    expect(resolveUpgradeChain(registry,'0.61.0','0.61.1'))
      .toEqual([{from:'0.61.0',to:'0.61.1',kind:'COMPATIBLE'}]);
    expect(resolveUpgradeChain(registry,'0.60.0','0.61.1'))
      .toEqual([...cpuChain,{from:'0.61.0',to:'0.61.1',kind:'COMPATIBLE'}]);
    expect(()=>resolveUpgradeChain(registry,'0.61.1','0.61.0'))
      .toThrow('G7_UPGRADE_UNSUPPORTED_PATH');
    for(const key of ['schemaId','baseline','checksum','dataContract','runtimeContract'] as const){
      const drift={...registry,releases:registry.releases.map(r=>r.version==='0.61.1'
        ?{...r,[key]:r[key]+'-DRIFT'}:r)};
      expect(()=>resolveUpgradeChain(drift,'0.61.0','0.61.1'))
        .toThrow('G7_UPGRADE_SCHEMA_INCOMPATIBLE');
    }
    expect(()=>resolveUpgradeChain(registry,'0.60.0','0.59.0'))
      .toThrow('G7_UPGRADE_UNSUPPORTED_PATH');
    expect(()=>resolveUpgradeChain(registry,'0.59.0','0.58.1'))
      .toThrow('G7_UPGRADE_UNSUPPORTED_PATH');
  });
});
