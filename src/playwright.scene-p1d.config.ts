/** #225 P1-D: only an explicitly owned disposable Docker App/Worker harness. */
import {defineConfig} from '@playwright/test';

const origin=process.env.G7_P1D_ORIGIN;
const ci=process.env.G7_P1D_MODE==='ci'&&process.env.GITHUB_ACTIONS==='true'&&
  process.env.GITHUB_EVENT_NAME==='pull_request'&&
  process.env.G7_P1D_VOLUME?.startsWith('layoutmanager-ci-p1d-');
const local=process.env.G7_P1D_MODE==='local'&&process.env.GITHUB_ACTIONS!=='true'&&
  /^[A-Za-z0-9-]{1,80}$/.test(process.env.G7_P1D_LOCAL_RUN_ID??'')&&
  /^[a-f0-9]{64}$/.test(process.env.G7_P1D_SOURCE_FINGERPRINT??'')&&
  process.env.G7_P1D_VOLUME===`layoutmanager-vl-p1d-${process.env.G7_P1D_LOCAL_RUN_ID?.toLowerCase()}`;
if((!ci&&!local)||
   !origin||!/^http:\/\/127\.0\.0\.1:\d{4,5}$/.test(origin)||
   !process.env.G7_P1D_SETUP_CODE||
   !process.env.G7_P1D_WORKER_IMAGE||
   !process.env.G7_P1D_SOURCE_SHA?.match(/^[0-9a-f]{40}$/)) {
  throw new Error('P1D_DISPOSABLE_DOCKER_REQUIRED');
}

export default defineConfig({
  testDir:'./tests/p1d-e2e',
  workers:1,fullyParallel:false,
  timeout:180_000,
  expect:{timeout:20_000},
  use:{
    baseURL:origin,
    viewport:{width:1440,height:960},
    trace:'retain-on-failure',
    launchOptions:{executablePath:process.env.PLAYWRIGHT_CHROMIUM_EXECUTABLE,
      args:['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader']},
  },
});
