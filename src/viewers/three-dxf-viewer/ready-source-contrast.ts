import { CAD_SCENE_BUILDER } from '../../domain/cad-scene';
import type { CustomNode, CustomSceneDto } from './scene-custom-dto';

type ContrastSlot = Readonly<{ path: readonly number[]; slot: number }>;

function identical(a: unknown, b: unknown): boolean {
  if (a === b) return true;
  if (Array.isArray(a)) return Array.isArray(b) && a.length === b.length && a.every((value, i) => identical(value, b[i]));
  if (!a || !b || typeof a !== 'object' || typeof b !== 'object' || Array.isArray(b)) return false;
  const left = a as Record<string, unknown>, right = b as Record<string, unknown>;
  const keys = Object.keys(left);
  return keys.length === Object.keys(right).length && keys.every(key => Object.hasOwn(right, key) && identical(left[key], right[key]));
}

/** Input trees come from validated READY and freshly serialized Browser payloads. */
export function compareReadySourceContrast(stored: CustomSceneDto, source: CustomSceneDto): ContrastSlot[] {
  const mismatch = () => { throw new Error('SCENE_CONTRAST_MISMATCH'); };
  if (stored.schema !== 2 || source.schema !== 2 || stored.asset.scope.builder !== CAD_SCENE_BUILDER ||
    stored.asset.sceneId !== source.asset.sceneId || !identical(stored.asset.scope, source.asset.scope)) mismatch();

  const slots: ContrastSlot[] = [];
  function compareNodes(saved: CustomNode, fresh: CustomNode, path: number[]) {
    const { children: savedChildren, materials: savedMaterials = [], ...savedNode } = saved;
    const { children: freshChildren, materials: freshMaterials = [], ...freshNode } = fresh;
    if (savedChildren.length !== freshChildren.length || savedMaterials.length !== freshMaterials.length ||
      !identical(savedNode, freshNode)) mismatch();

    savedMaterials.forEach(({color: savedColor, ...savedMaterial}, slot) => {
      const {color: freshColor, ...freshMaterial} = freshMaterials[slot];
      if (!identical(savedMaterial, freshMaterial)) mismatch();
      if (savedColor === freshColor) return;
      if (savedColor !== 0xffffff || freshColor !== 0x000000) mismatch();
      slots.push({path, slot});
    });
    savedChildren.forEach((child, i) => compareNodes(child, freshChildren[i], [...path, i]));
  }
  compareNodes(stored.root, source.root, []);
  return slots;
}
