/** Shared CUSTOM_DTO admission budget for the browser and server. */
export const SCENE_MAX_ARRAY_VALUES = 2_000_000;
export const LEGACY_SCENE_PAYLOAD_LIMITS = Object.freeze({
  bytes: 32 * 1024 * 1024,
  attributeScalars: 2_000_000,
});
export const SCENE_PAYLOAD_LIMITS = Object.freeze({
  bytes: 52 * 1024 * 1024,
  nodes: 100_000,
  attributeScalars: 8_000_000,
  depth: 128,
});
