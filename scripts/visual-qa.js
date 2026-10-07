#!/usr/bin/env node
/**
 * visual-qa.js — Check visual thực tế cho mọi sản phẩm web.
 *
 * Cách dùng:
 *   node visual-qa.js <file.html | url> [--out dir]
 *
 * Thực hiện:
 *  1. Mở trên browser thật (Chromium) ở 3 viewport: 390 / 768 / 1440
 *  2. Chụp screenshot từng viewport
 *  3. Check tự động: console errors, tràn ngang (px), title, thời gian load
 *  4. In báo cáo JSON + lưu screenshot
 *
 * Tiêu chuẩn: 0 console error, 0px tràn ngang ở mọi viewport.
 */
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const VIEWPORTS = [
  { name: 'mobile', width: 390, height: 844 },
  { name: 'tablet', width: 768, height: 1024 },
  { name: 'desktop', width: 1440, height: 900 },
];

async function main() {
  const target = process.argv[2];
  if (!target) {
    console.error('Cách dùng: node visual-qa.js <file.html|url> [--out dir]');
    process.exit(1);
  }
  const outIdx = process.argv.indexOf('--out');
  const outDir = outIdx > -1 ? process.argv[outIdx + 1]
    : path.join('/tmp', 'visual-qa-' + Date.now());
  fs.mkdirSync(outDir, { recursive: true });

  const url = target.startsWith('http') || target.startsWith('file')
    ? target : 'file://' + path.resolve(target);

  const browser = await chromium.launch();
  const report = { target: url, outDir, viewports: [], pass: true };

  for (const vp of VIEWPORTS) {
    const page = await browser.newPage({ viewport: { width: vp.width, height: vp.height } });
    const errors = [];
    page.on('pageerror', e => errors.push('pageerror: ' + e.message));
    page.on('console', m => { if (m.type() === 'error') errors.push('console: ' + m.text().slice(0, 200)); });

    const t0 = Date.now();
    await page.goto(url, { waitUntil: 'networkidle', timeout: 30000 }).catch(e => errors.push('load: ' + e.message));
    await page.waitForTimeout(1200);
    const loadMs = Date.now() - t0;

    const shot = path.join(outDir, `${vp.name}-${vp.width}.png`);
    await page.screenshot({ path: shot });

    const metrics = await page.evaluate(() => ({
      title: document.title,
      scrollW: document.documentElement.scrollWidth,
      clientW: document.documentElement.clientWidth,
      overflowX: document.documentElement.scrollWidth - document.documentElement.clientWidth,
      fonts: [...new Set([...document.querySelectorAll('*')].map(e => getComputedStyle(e).fontSize))].length,
    })).catch(() => ({ title: '', scrollW: 0, clientW: 0, overflowX: -1, fonts: 0 }));

    const vpPass = errors.length === 0 && metrics.overflowX <= 0;
    if (!vpPass) report.pass = false;
    report.viewports.push({
      viewport: `${vp.name} ${vp.width}px`,
      screenshot: shot,
      loadMs,
      title: metrics.title,
      overflowXpx: metrics.overflowX,
      consoleErrors: errors,
      pass: vpPass,
    });
    await page.close();
  }
  await browser.close();

  const reportPath = path.join(outDir, 'report.json');
  fs.writeFileSync(reportPath, JSON.stringify(report, null, 2));

  console.log(JSON.stringify({ pass: report.pass, outDir, report: reportPath }, null, 2));
  for (const v of report.viewports) {
    console.log(`[${v.pass ? 'PASS' : 'FAIL'}] ${v.viewport} | tràn ngang: ${v.overflowXpx}px | lỗi console: ${v.consoleErrors.length} | load: ${v.loadMs}ms`);
  }
  process.exit(report.pass ? 0 : 2);
}

main().catch(e => { console.error('FATAL', e.message); process.exit(1); });
