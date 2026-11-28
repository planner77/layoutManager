import { chromium, expect, test, type APIRequestContext, type Page } from '@playwright/test';
import { mkdtemp, rm, writeFile } from 'node:fs/promises';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { CANVAS_BACKGROUND_KEY } from '../../features/cad-viewer/canvas-background';
import { masterFields } from './master-helper';
import { openViewerMenu } from './viewer-menu-helper';

async function createVersion(request: APIRequestContext, floor: string, end: number) {
  const drawing = [
    '0', 'SECTION', '2', 'ENTITIES', '0', 'LINE', '5', 'A1', '8', 'EQUIP',
    '10', '0', '20', '0', '11', String(end), '21', '100', '0', 'ENDSEC', '0', 'EOF', '',
  ].join('\n');
  const response = await request.post('/api/cad-files', { multipart: {
    file: { name: `206-${end}.dxf`, mimeType: 'application/octet-stream', buffer: Buffer.from(drawing) },
    ...await masterFields(request, { businessUnit: 'Background206Boundaries', site: 'Viewer', building: 'A', floor }),
    registeredAt: '2026-11-28', makeCurrent: 'true', deletePassword: '1234',
  } });
  expect(response.status()).toBe(201);
  return await response.json() as { id: string; locationId: string; version: number };
}

const viewerUrl = (id: string) => `/cad/versions/${id}/viewer`;
const canvas = (page: Page) => page.getByTestId('cad-canvas').locator('canvas');
const viewTrigger = (page: Page) => page.getByRole('button', { name: '보기', exact: true });
const dialog = (page: Page) => page.getByRole('dialog', { name: 'Canvas 배경색 설정' });
const ready = (page: Page) => expect(page.getByRole('status')).toHaveText('도면 표시 완료');
const currentColor = (page: Page) => dialog(page).getByRole('status');

async function openSettings(page: Page) {
  const menu = await openViewerMenu(page, 'view');
  await menu.getByTestId('viewer-menu-canvas-background').click();
  await expect(dialog(page)).toBeVisible();
}

test('AC-BG-03/04 preference follows distinct Versions and Locations through automatic fallback', async ({ page, request, browser }) => {
  const v1 = await createVersion(request, '1', 100);
  const v2 = await createVersion(request, '1', 110);
  const other = await createVersion(request, '2', 120);
  expect(v1.id).not.toBe(v2.id);
  expect(v1.locationId).toBe(v2.locationId);
  expect(v1.version).toBe(1);
  expect(v2.version).toBe(2);
  expect(other.locationId).not.toBe(v2.locationId);

  await page.goto(viewerUrl(v1.id));
  await ready(page);
  await openSettings(page);
  await dialog(page).getByLabel('Canvas 배경색 선택').fill('#173e35');
  await expect(dialog(page).getByLabel('HEX 색상')).toHaveValue('#173e35');
  await expect(dialog(page).getByRole('button', { name: /팔레트.*#173e35/ })).toHaveAttribute('aria-pressed', 'true');
  await page.keyboard.press('Escape');

  await page.goto(viewerUrl(v2.id));
  await ready(page);
  await openSettings(page);
  await expect(currentColor(page)).toHaveText('#173e35');
  await page.keyboard.press('Escape');

  const font = '**/fonts/CadKorean.typeface.json';
  await page.route(font, route => route.abort());
  await page.goto(viewerUrl(other.id));
  await expect(page.getByTestId('viewer-active-renderer')).toHaveText('dxf-viewer');
  await ready(page);
  await expect(page.getByTestId('viewer-recovery-notice')).toContainText('dxf-viewer로 표시했습니다');
  const fallbackMenu = await openViewerMenu(page, 'view');
  const unavailable = fallbackMenu.getByTestId('viewer-menu-canvas-background');
  await expect(unavailable).toHaveAttribute('aria-disabled', 'true');
  await expect(unavailable).toHaveAccessibleDescription('three-dxf-viewer에서만 배경색을 설정할 수 있습니다.');
  expect(await page.evaluate(key => localStorage.getItem(key), CANVAS_BACKGROUND_KEY)).toBe('#173e35');
  await page.unroute(font);
  await fallbackMenu.getByRole('menuitemradio', { name: 'three-dxf-viewer', exact: true }).click();
  await ready(page);
  await openSettings(page);
  await expect(currentColor(page)).toHaveText('#173e35');
  await dialog(page).getByRole('button', { name: '기본 검정 복원' }).click();
  expect(await page.evaluate(key => localStorage.getItem(key), CANVAS_BACKGROUND_KEY)).toBe('#000000');
  await page.goto(viewerUrl(v1.id));
  await ready(page);
  await openSettings(page);
  await expect(currentColor(page)).toHaveText('#000000');

  await page.evaluate(key => localStorage.setItem(key, '#123456ff'), CANVAS_BACKGROUND_KEY);
  await page.reload();
  await ready(page);
  await openSettings(page);
  await expect(currentColor(page)).toHaveText('#000000');

  const blocked = await browser.newContext({ baseURL: new URL(page.url()).origin });
  try {
    await blocked.addInitScript(() => {
      Object.defineProperty(window, 'localStorage', {
        get: () => { throw new DOMException('Test storage restriction', 'SecurityError'); },
      });
    });
    const blockedPage = await blocked.newPage();
    await blockedPage.goto(viewerUrl(v1.id));
    await ready(blockedPage);
    await openSettings(blockedPage);
    await expect(currentColor(blockedPage)).toHaveText('#000000');
    await dialog(blockedPage).getByRole('button', { name: /팔레트.*#ffffff/ }).click();
    await expect(currentColor(blockedPage)).toHaveText('#ffffff');
    await expect(dialog(blockedPage).getByRole('alert')).toContainText('저장하지 못했습니다');
  } finally {
    await blocked.close();
  }
});

test('AC-BG-04 keeps settings unavailable during initial source load and source failure', async ({ page, request }) => {
  const version = await createVersion(request, '3', 130);
  let failSource!: () => void;
  const proceed = new Promise<void>(resolve => { failSource = resolve; });
  await page.route(`**/api/cad-files/${version.id}/content`, async route => {
    await proceed;
    await route.fulfill({ status: 404, body: '' });
  });
  try {
    await page.goto(viewerUrl(version.id));
    await expect(page.getByTestId('viewer-loading-overlay')).toBeVisible();
    const menu = await openViewerMenu(page, 'view');
    const command = menu.getByTestId('viewer-menu-canvas-background');
    await expect(command).toHaveAttribute('aria-disabled', 'true');
    await expect(command).toHaveAccessibleDescription('DXF 도면 표시가 완료된 뒤 설정할 수 있습니다.');
    failSource();
    await expect(page.getByTestId('cad-viewer-shell').getByRole('alert')).toContainText('source:HTTP_404');
    await expect(command).toHaveAttribute('aria-disabled', 'true');
    await expect(dialog(page)).toHaveCount(0);
  } finally {
    failSource();
  }
});

test('AC-BG-07 a 320px touch backdrop dismisses only the dialog and restores menu focus', async ({ browser, request, baseURL }) => {
  const version = await createVersion(request, '4', 140);
  const context = await browser.newContext({ baseURL, viewport: { width: 320, height: 720 }, hasTouch: true });
  try {
    const page = await context.newPage();
    await page.goto(viewerUrl(version.id));
    await ready(page);
    const surface = await canvas(page).elementHandle();
    await openSettings(page);
    await dialog(page).getByRole('button', { name: /팔레트.*#ffffff/ }).tap();
    await expect(currentColor(page)).toHaveText('#ffffff');
    await page.getByTestId('canvas-background-backdrop').tap({ position: { x: 2, y: 2 } });
    await expect(dialog(page)).toHaveCount(0);
    await expect(viewTrigger(page)).toBeFocused();
    await expect(page).toHaveURL(new RegExp(`${viewerUrl(version.id)}(?:\\?|$)`));
    await expect(page.getByTestId('cad-viewer-shell')).toHaveAttribute('data-fullscreen', 'true');
    expect(await canvas(page).evaluate((node, previous) => node === previous, surface)).toBe(true);
  } finally {
    await context.close();
  }
});

test('AC-BG-07 keyboard palette selection and dialog bounds at actual Chromium 200% tab zoom', async ({ request, baseURL }) => {
  const version = await createVersion(request, '5', 150);
  const extension = await mkdtemp(join(tmpdir(), 'cad-206-browser-zoom-'));
  try {
    await writeFile(join(extension, 'manifest.json'), JSON.stringify({
      name: 'CAD browser zoom fixture',
      version: '1.0',
      manifest_version: 3,
      background: { service_worker: 'zoom.js' },
    }));
    await writeFile(join(extension, 'zoom.js'), 'chrome.runtime.onInstalled.addListener(() => {});');
    const context = await chromium.launchPersistentContext('', {
      // Chromium's full browser supports the extension API for actual tab zoom.
      channel: 'chromium',
      executablePath: chromium.executablePath(),
      ignoreDefaultArgs: ['--disable-extensions'],
      viewport: null,
      baseURL,
      args: [
        `--disable-extensions-except=${extension}`, `--load-extension=${extension}`,
        '--window-size=1440,900', '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
      ],
    });
    try {
      const worker = context.serviceWorkers()[0] ?? await context.waitForEvent('serviceworker', { timeout: 8000 });
      const page = context.pages()[0];
      await page.goto(viewerUrl(version.id));
      await ready(page);
      const measure = () => page.evaluate(() => ({ width: innerWidth, height: innerHeight, dpr: devicePixelRatio }));
      const before = await measure();
      const zoom = await worker.evaluate(async () => {
        const { tabs } = (globalThis as unknown as { chrome: {
          tabs: {
            query: (query: { active: boolean }) => Promise<{ id: number }[]>;
            setZoom: (id: number, zoom: number) => Promise<void>;
            getZoom: (id: number) => Promise<number>;
          };
        } }).chrome;
        const [{ id }] = await tabs.query({ active: true });
        await tabs.setZoom(id, 2);
        return tabs.getZoom(id);
      });
      expect(zoom).toBe(2);
      await expect.poll(async () => (await measure()).dpr).toBe(before.dpr * 2);
      const viewport = await measure();
      expect(Math.abs(viewport.width * 2 - before.width)).toBeLessThanOrEqual(2);
      // The default Layers panel becomes a modal drawer below the mobile breakpoint.
      const layers = page.getByRole('dialog', { name: '레이어' });
      await expect(layers).toBeVisible();
      await page.keyboard.press('Escape');
      await expect(layers).toHaveCount(0);
      await expect(page.getByRole('button', { name: '작업', exact: true })).toBeFocused();
      await page.keyboard.press('Shift+Tab');
      await expect(viewTrigger(page)).toBeFocused();
      await page.keyboard.press('Enter');
      await expect(page.getByRole('menu', { name: '보기 명령' })).toBeVisible();
      const command = page.getByTestId('viewer-menu-canvas-background');
      await page.keyboard.press('ArrowDown');
      await page.keyboard.press('ArrowDown');
      await expect(command).toBeFocused();
      await page.keyboard.press('Space');
      await expect(dialog(page).getByLabel('Canvas 배경색 선택')).toBeFocused();
      await page.keyboard.press('Tab');
      await page.keyboard.press('Tab');
      await expect(dialog(page).getByRole('button', { name: /팔레트.*#ffffff/ })).toBeFocused();
      await page.keyboard.press('Space');
      await expect(currentColor(page)).toHaveText('#ffffff');
      const bounds = await dialog(page).boundingBox();
      expect(bounds).not.toBeNull();
      expect(bounds!.x).toBeGreaterThanOrEqual(0);
      expect(bounds!.x + bounds!.width).toBeLessThanOrEqual(viewport.width);
      expect(bounds!.y).toBeGreaterThanOrEqual(0);
      expect(bounds!.y + bounds!.height).toBeLessThanOrEqual(viewport.height);
      await page.keyboard.press('Escape');
      await expect(dialog(page)).toHaveCount(0);
      await expect(viewTrigger(page)).toBeFocused();
    } finally {
      await context.close();
    }
  } finally {
    await rm(extension, { recursive: true, force: true });
  }
});
