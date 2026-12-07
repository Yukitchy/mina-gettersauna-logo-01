// node tools/web/gen_as.mjs q3 q4 ... : ふだんのChrome(AppleScript経由JS)のChatGPTで1案ずつ描き gen/<n>.png に保存
// 9400の専用Chromeがログアウトの時の代替。要: Chrome「Apple EventsからのJavaScriptを許可」ON・chatgpt.comタブが1枚開いている
import fs from 'fs'; import {execFileSync} from 'child_process';
const D = process.env.HOME + '/mina-gettersauna-logo-01';
const C = Object.fromEntries(fs.readFileSync(D + '/tools/concepts.tsv', 'utf8').trim().split('\n').map(l => l.split('\t')).map(([k, , d]) => [k, d]));
const brief = n => `Logo for 'ゲッターザウナ / Göttersauna' (German: 'sauna of the gods'), a private web app where two friends log and plan their sauna visits in Tokyo. Mood: a little chuunibyou (mythic, gods, oracle) but stylish and clean, and clearly about sauna: steam, water, heat. NOT all-black, NOT gothic-horror. Colors: bright blue #0067e5, navy #000f2e, yellow #fed200, cream #f6ecc8. Create ${n[0] === 'i' ? 'a SQUARE 1024x1024 icon/symbol with NO letters at all, recognizable at 32px as a favicon' : 'a WIDE 1536x1024 wordmark (text only, no icon); the Japanese katakana must be exactly ゲ ッ タ ー ザ ウ ナ (7 characters, small ッ) with correct standard shapes and stroke counts'}. Flat vector logo only: no gradients, no shadows, no 3D, no texture, no noise, no mockup, no extra text. TRANSPARENT background (real alpha), nothing outside the logo. DESIGN: ${C[n]}`;
const ev = x => execFileSync('osascript', ['/Users/yuki/mina-gettersauna-logo-01/tools/web/cgpt.applescript', `(()=>{try{return String(${x})}catch(e){return 'ERR '+e}})()`], {maxBuffer: 1 << 28}).toString().trim();
const sleep = ms => new Promise(r => setTimeout(r, ms));
for (const n of process.argv.slice(2)) {
  ev(`location.href='https://chatgpt.com/'`); await sleep(8000);
  if (ev(`!!document.querySelector('.ProseMirror')`) !== 'true') { console.log('NOLOGIN'); process.exit(2); }
  ev(`(()=>{const e=document.querySelector('.ProseMirror');e.focus();document.execCommand('selectAll');document.execCommand('delete');document.execCommand('insertText',false,${JSON.stringify(brief(n))});return 1})()`); await sleep(1500);
  // 下書きの残りが混ざると前の案の絵が出る（12/7 取り違え）。入力欄＝今回の依頼文 だけの時だけ送る
  if (ev(`document.querySelector('.ProseMirror').innerText.trim()`) !== brief(n).trim()) { console.log(n, 'COMPOSER_MISMATCH'); continue; }
  ev(`((document.querySelector('button[aria-label="Send prompt"],button[aria-label="Send"],#composer-submit-button')||{click(){}}).click(),1)`);
  // 「Stop」ボタンは生成後も残るので見ない。生成画像のsrcが20秒変わらなくなったら完成とみなす
  let ok = false, last = '', same = 0;
  for (let t = 0; t < 72 && !ok; t++) { await sleep(5000); const s = ev(`[...document.querySelectorAll('img[alt^="Generated image"]')].pop()?.src||''`); same = s && s === last ? same + 1 : 0; last = s; ok = same >= 4; }
  if (!ok) { console.log(n, 'TIMEOUT', ev(`document.querySelector('main')?.innerText.slice(-300)`)); continue; }
  await sleep(4000);
  ev(`(window.__b=null,(async()=>{const im=[...document.querySelectorAll('img[alt^="Generated image"]')].pop();const u=new Uint8Array(await (await fetch(im.src)).arrayBuffer());let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));window.__b=btoa(s)})(),1)`);
  let len = 0; for (let t = 0; t < 30 && !len; t++) { await sleep(1000); len = +ev(`window.__b?window.__b.length:0`); }
  let b64 = ''; for (let i = 0; i < len; i += 400000) b64 += ev(`window.__b.slice(${i},${i + 400000})`);
  fs.writeFileSync(`${D}/gen/${n}.png`, Buffer.from(b64, 'base64')); console.log(n, 'saved', len);
}
process.exit(0);
