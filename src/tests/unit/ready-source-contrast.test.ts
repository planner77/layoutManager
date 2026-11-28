import { expect, test } from 'vitest';
import * as THREE from 'three';
import { cpuSceneScope, sceneScope } from '../../domain/cad-scene';
import { tagImportedTree } from '../../viewers/three-dxf-viewer/scene-tags';
import { toCustomDto } from '../../viewers/three-dxf-viewer/scene-custom-dto';
import { compareReadySourceContrast } from '../../viewers/three-dxf-viewer/ready-source-contrast';
import { withDisplayContrast } from '../../viewers/three-dxf-viewer/display-contrast';

const scope = sceneScope('test-version', 'a'.repeat(64));

function lineScene(colors: number[], differentGeometry = false, scene = scope) {
  const root = new THREE.Group();
  colors.forEach((color, index) => {
    const geometry = new THREE.BufferGeometry().setFromPoints([
      new THREE.Vector3(0, index, 0),
      new THREE.Vector3(differentGeometry && index === 1 ? 20 : 10, index, 0),
    ]);
    const line = new THREE.Line(geometry, new THREE.LineBasicMaterial({ color }));
    line.userData.cadLayer = 'LINE';
    root.add(line);
  });
  return toCustomDto(root, tagImportedTree(root, scene));
}

test('finds only the matching slots that the legacy renderer converted from black to white', () => {
  const stored = lineScene([0xffffff, 0xffffff, 0xff0000]);
  const source = lineScene([0, 0xffffff, 0xff0000]);
  expect(compareReadySourceContrast(stored, source)).toEqual([{ path: [0], slot: 0 }]);
  expect(stored.root.children[0].materials?.[0].color).toBe(0xffffff);
});

test('a geometry, Builder, transform or material mismatch rejects the entire comparison', () => {
  const stored = lineScene([0xffffff, 0xffffff]);
  for (const source of [
    lineScene([0, 0xffffff], true),
    lineScene([0, 0xffffff], false, cpuSceneScope(scope.versionId, scope.sourceSha256)),
    lineScene([0, 0xff0000]),
  ]) expect(() => compareReadySourceContrast(stored, source)).toThrow('SCENE_CONTRAST_MISMATCH');
  const moved = lineScene([0, 0xffffff]);
  moved.root.children[1].matrix[12] = 1;
  expect(() => compareReadySourceContrast(stored, moved)).toThrow('SCENE_CONTRAST_MISMATCH');
});

test('light canvas temporarily paints verified slots black and restores the stored color even on render failure', () => {
  const restored = new THREE.LineBasicMaterial({ color: 0xffffff });
  const originalWhite = new THREE.LineBasicMaterial({ color: 0xffffff });
  withDisplayContrast([], '#000000', () => expect(restored.color.getHex()).toBe(0xffffff), [restored]);
  expect(() => withDisplayContrast([], '#ffffff', () => {
    expect(restored.color.getHex()).toBe(0);
    expect(originalWhite.color.getHex()).toBe(0xffffff);
    throw new Error('frame failed');
  }, [restored])).toThrow('frame failed');
  expect(restored.color.getHex()).toBe(0xffffff);
});
