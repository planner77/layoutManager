import { defineConfig } from 'vitest/config';

const report = process.env.VERIFY_LOCAL_VITEST_REPORT;
export default defineConfig({
  test: {
    include: ['tests/**/*.test.ts'],
    testTimeout: 15000,
    fileParallelism: false,
    ...(report && { reporters: ['default', ['json', { outputFile: report }]] }),
  },
  resolve: { alias: { '@': new URL('.', import.meta.url).pathname } },
});
