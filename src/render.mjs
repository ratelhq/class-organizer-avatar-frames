import {createRequire} from 'module'; const require = createRequire('/tmp/shot/'); const puppeteer = require('puppeteer-core');
import fs from 'fs';
const files = process.argv.slice(2);
const b = await puppeteer.launch({executablePath:'/usr/bin/google-chrome', headless:'new',
  args:['--no-sandbox','--disable-dev-shm-usage','--force-color-profile=srgb']});
const p = await b.newPage();
await p.setViewport({width:512, height:512, deviceScaleFactor:1});
for (const f of files) {
  const svg = fs.readFileSync(f, 'utf8');
  await p.setContent(`<style>html,body{margin:0;padding:0;background:transparent}svg{display:block}</style>${svg}`, {waitUntil:'load'});
  await new Promise(r=>setTimeout(r,120));
  const el = await p.$('svg');
  await el.screenshot({path: f.replace(/\.svg$/, '.png'), omitBackground: true});
}
await b.close();
console.log('ok', files.length);
