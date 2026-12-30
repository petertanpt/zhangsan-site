// 生成站点截图（桌面 + 手机）
// 用法：node tools/shoot.js
const puppeteer = require('/Users/petertan/DoubaoWork/shot-tools/node_modules/puppeteer-core');
const path = require('path');
const fs = require('fs');

const ROOT = path.resolve(__dirname, '..');
const OUT = path.join(ROOT, 'screenshots');
fs.mkdirSync(OUT, { recursive: true });
const URL = 'file://' + path.join(ROOT, 'index.html');

(async () => {
  const browser = await puppeteer.launch({
    executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    headless: 'new',
    args: ['--hide-scrollbars', '--force-device-scale-factor=1', '--font-render-hinting=none'],
  });

  // 桌面整页
  const errs = [];
  const d = await browser.newPage();
  d.on('pageerror', e => errs.push('desktop: ' + String(e)));
  d.on('console', m => { if (m.type() === 'error') errs.push('desktop console: ' + m.text()); });
  await d.setViewport({ width: 1440, height: 900, deviceScaleFactor: 1.5 });
  await d.goto(URL, { waitUntil: 'networkidle0' });
  await d.evaluate(() => new Promise(r => setTimeout(r, 900)));
  // 触发所有入场动画
  // 截图时直接展开所有入场动画元素，避免拍到“未淡入”的空白
  await d.evaluate(() => document.querySelectorAll('.reveal').forEach(el => el.classList.add('in')));
  await d.evaluate(() => new Promise(r => setTimeout(r, 700)));
  await d.screenshot({ path: path.join(OUT, 'desktop-full.png'), fullPage: true });
  await d.screenshot({ path: path.join(OUT, 'desktop-hero.png') });

  // 手机整页
  const m = await browser.newPage();
  m.on('pageerror', e => errs.push('mobile: ' + String(e)));
  m.on('console', msg => { if (msg.type() === 'error') errs.push('mobile console: ' + msg.text()); });
  await m.setViewport({ width: 390, height: 844, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
  await m.goto(URL, { waitUntil: 'networkidle0' });
  await m.evaluate(() => document.querySelectorAll('.reveal').forEach(el => el.classList.add('in')));
  await m.evaluate(() => new Promise(r => setTimeout(r, 700)));
  await m.screenshot({ path: path.join(OUT, 'mobile-full.png'), fullPage: true });
  await m.screenshot({ path: path.join(OUT, 'mobile-hero.png') });

  // 英文版（?lang=en）桌面截图，用于检查切换效果
  const e = await browser.newPage();
  await e.setViewport({ width: 1440, height: 900, deviceScaleFactor: 1.2 });
  await e.goto(URL + '?lang=en', { waitUntil: 'networkidle0' });
  await e.evaluate(() => document.querySelectorAll('.reveal').forEach(el => el.classList.add('in')));
  await e.evaluate(() => new Promise(r => setTimeout(r, 600)));
  await e.screenshot({ path: path.join(OUT, 'desktop-en.png'), fullPage: true });

  console.log('done', errs.length ? 'errors: ' + errs.join('; ') : 'no console/page errors');
  await browser.close();
})();
