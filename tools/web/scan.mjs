// node tools/web/scan.mjs N : 直近N件の会話を開き、依頼文のDESIGN冒頭と生成画像数を出す（取り違え照合用）
import {execFileSync} from 'child_process';
const ev = x => execFileSync('osascript', [process.env.HOME + '/mina-gettersauna-logo-01/tools/web/cgpt.applescript', `(()=>{try{return String(${x})}catch(e){return 'ERR '+e}})()`]).toString().trim();
const sleep = ms => new Promise(r => setTimeout(r, ms));
const hs = ev(`[...document.querySelectorAll('nav a[href^="/c/"]')].slice(0,${process.argv[2] || 12}).map(a=>a.getAttribute('href')).join(' ')`).split(' ');
for (const h of hs) { ev(`location.href='https://chatgpt.com${h}'`); await sleep(7000);
  console.log(h, ev(`document.querySelectorAll('img[alt^="Generated image"]').length+' | '+(document.querySelector('main').innerText.match(/DESIGN: (.{0,60})|named (\\S+)/)||[''])[0]`)); }
