# python3 tools/build.py → index.html（ロゴ5案×タイプロゴ5案を、本実装3番のヘッダーに当てて選ぶボード）。絵は out/ の透過PNGをそのまま使う
import html, csv
U = 'https://yukitchy.github.io/mina-gettersauna-logo-01/'; E = html.escape
C = {r[0]: r[1] for r in csv.reader(open('tools/concepts.tsv'), delimiter='\t')}
I = [f'i{n}' for n in range(1, 6)]; T = [f't{n}' for n in range(1, 6)]
def pick(name, keys, lab):
    return f'<fieldset class="pick"><legend>{lab}</legend>' + ''.join(
        f'<label><input type="radio" name="{name}" value="{k}"{" checked" if k in ("i1", "t1") else ""}><span><img src="out/{k}.png" alt=""><b>{k[1]}</b></span></label>' for k in keys) + '</fieldset>'
HERO = '''<div class="hero"><div class="top"><span class="lg"><img class="ic ko" alt=""><img class="wd ko" alt="ゲッターザウナ"></span><span class="rk">巡礼 3/13</span></div>
<div class="nx"><div><p class="k">次の神託</p><p class="h">サウナ未定</p><p class="dt">12月20日（土）</p></div><div class="cd">あと<b>14</b>日</div></div></div>'''
CARD = '''<div class="card"><span class="lg"><img class="ic" alt=""><img class="wd" alt="ゲッターザウナ"></span><p>ユウキとめしあぴの巡礼記録</p></div>'''
icons = ''.join(f'<figure class="cell"><div class="stage"><img src="out/{k}.png" alt="ロゴ{k[1]} {E(C[k])}"></div><figcaption><b>ロゴ {k[1]}</b><br>{E(C[k])}<span class="fav"><img src="out/{k}-32.png" width="16" height="16" alt=""><img src="out/{k}-32.png" width="32" height="32" alt="">実寸</span></figcaption><div class="on"><span class="b ko"><img src="out/{k}.png" alt=""></span><span class="c"><img src="out/{k}.png" alt=""></span></div></figure>' for k in I)
words = ''.join(f'<figure class="cell w"><div class="stage"><img src="out/{k}.png" alt="タイプロゴ{k[1]} {E(C[k])}"></div><figcaption><b>タイプロゴ {k[1]}</b><br>{E(C[k])}</figcaption></figure>' for k in T)
CSS = '''*{box-sizing:border-box;margin:0}body{font:500 15px/1.7 "Zen Kaku Gothic New","Hiragino Sans",system-ui,sans-serif;color:#000f2e;background:#fcfaf2}
.wrap{max-width:1120px;margin:0 auto;padding:56px 24px 96px}h1{font-size:28px;font-weight:900;word-break:keep-all}h2{font-size:20px;font-weight:900;margin:64px 0 8px}.lead{color:#515a8a;margin:8px 0 24px;max-width:44em}
.pick{border:0;padding:0;margin:0 0 16px;display:grid;grid-template-columns:repeat(5,max-content);gap:8px}.pick legend{font-size:13px;font-weight:700;color:#515a8a;margin-bottom:8px}
.pick input{position:absolute;opacity:0}.pick span{display:flex;align-items:center;gap:8px;height:56px;padding:0 14px;border:1px solid #e6dfc4;border-radius:10px;background:#fff;cursor:pointer}
.pick img{height:32px;max-width:104px;object-fit:contain}.pick b{font:800 14px/1 Outfit,sans-serif;color:#515a8a}.pick input:checked+span{border-color:#0067e5;box-shadow:0 0 0 2px #0067e5}.pick input:focus-visible+span{outline:2px solid #000f2e;outline-offset:2px}
.frames{display:grid;grid-template-columns:390px minmax(0,1fr);gap:24px;align-items:start;margin-top:8px}.lbl{font-size:12px;color:#515a8a;margin-bottom:6px}
.fr{background:#f6ecc8;border-radius:14px;overflow:hidden}
.hero{background:#0067e5;color:#fff;position:relative;padding:16px 18px 64px}.hero::after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:44px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 48' preserveAspectRatio='none'%3E%3Cpath d='M0 24C50 4 100 4 150 24S250 44 300 24 350 4 400 24V48H0Z' fill='%23f6ecc8'/%3E%3C/svg%3E") 0 0/100% 100%}
.top{display:flex;justify-content:space-between;align-items:center;gap:12px}.lg{display:flex;align-items:center;gap:10px;min-width:0}.lg .ic{height:36px;width:36px;object-fit:contain;flex:none}.lg .wd{height:30px;max-width:190px;object-fit:contain;object-position:left}
img.ko{filter:brightness(0) invert(1)}.rk{background:#fed200;color:#000f2e;border-radius:999px;font-size:12px;font-weight:900;padding:6px 12px;white-space:nowrap}
.nx{margin-top:26px;display:grid;grid-template-columns:1fr auto;gap:12px;align-items:end}.nx .k{font-size:12px;font-weight:900;letter-spacing:.2em}.nx .h{font:900 30px/1.25 "Zen Kaku Gothic New",sans-serif;margin:6px 0}.nx .dt{font:800 20px/1.3 Outfit,sans-serif}
.cd{width:92px;height:92px;border-radius:50%;background:#fed200;color:#000f2e;display:grid;place-content:center;text-align:center;font-size:12px;font-weight:900;line-height:1.2}.cd b{font:800 38px/1 Outfit,sans-serif;display:block}
.card{margin:8px 18px 20px;background:#fcfaf2;border-radius:12px;padding:16px}.card p{font-size:12px;color:#515a8a;margin-top:8px}.card .wd{max-width:220px}
.fr.pc .hero{padding:20px 40px 72px}.fr.pc .card{margin:8px 40px 24px}
.grid{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:16px}.grid.w{grid-template-columns:repeat(auto-fill,minmax(320px,1fr))}
.cell{background:#fff;border:1px solid #e6dfc4;border-radius:12px;padding:16px}.stage{display:grid;place-items:center;aspect-ratio:1;background:repeating-conic-gradient(#f2efe4 0 25%,#fff 0 50%) 0 0/16px 16px;border-radius:8px}
.w .stage{aspect-ratio:auto;height:150px;padding:16px}.stage img{max-width:84%;max-height:84%;object-fit:contain}.w .stage img{max-height:96px}
figcaption{font-size:13px;color:#515a8a;margin-top:10px}figcaption b{color:#000f2e;font-weight:900}.fav{display:flex;align-items:center;gap:8px;margin-top:6px;font-size:12px}
.on{display:flex;gap:6px;margin-top:10px}.on span{flex:1;display:grid;place-items:center;height:48px;border-radius:8px}.on img{height:32px;width:32px;object-fit:contain}.on .b{background:#0067e5}.on .c{background:#f6ecc8}.on .ko img{filter:brightness(0) invert(1)}
.note{font-size:13px;color:#515a8a;margin-top:8px}
@media(max-width:860px){.frames{grid-template-columns:minmax(0,1fr)}.frames>div+div{display:none}.grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.grid.w{grid-template-columns:minmax(0,1fr)}.cell{padding:10px}.pick{grid-template-columns:repeat(5,minmax(0,1fr))}.pick span{justify-content:center;padding:0 6px}.pick img{max-width:100%}.pick b{display:none}.wrap{padding:32px 16px 64px}}'''
D = 'ゲッターザウナ（Göttersauna＝神々のサウナ）のロゴ5案とタイプロゴ5案。番号を選ぶと本実装3番「冷水の聖泉」のヘッダーに入れて見比べられる。'
open('index.html', 'w').write(f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ゲッターザウナ ロゴ5案とタイプロゴ5案</title><meta name="description" content="{D}"><meta property="og:title" content="ゲッターザウナ ロゴ5案とタイプロゴ5案"><meta property="og:description" content="{D}">
<meta property="og:type" content="website"><meta property="og:url" content="{U}"><meta property="og:image" content="{U}out/og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="out/i1-32.png"><link href="https://fonts.googleapis.com/css2?family=Outfit:wght@500;700;800&family=Zen+Kaku+Gothic+New:wght@500;700;900&display=swap" rel="stylesheet"><style>{CSS}</style></head><body><div class="wrap">
<h1>ゲッターザウナ<wbr> ロゴ5案と<wbr>タイプロゴ5案</h1><p class="lead">ロゴとタイプロゴを1つずつ選ぶと、本実装3番「冷水の聖泉」と同じヘッダーに入ります。青地の上は白抜き、クリーム地の上は元の色です。絵はすべてChatGPTの画像生成で描き、透過で切り出しています。</p>
{pick("ic", I, "ロゴ（1〜5）")}{pick("wd", T, "タイプロゴ（1〜5）")}
<div class="frames" id="mock"><div><p class="lbl">スマホ幅 390px</p><div class="fr sp">{HERO}{CARD}</div></div><div><p class="lbl">PC幅</p><div class="fr pc">{HERO}{CARD}</div></div></div>
<h2>ロゴ5案</h2><p class="lead">下の2つの帯は、本実装の青地に白抜きで置いた時と、クリーム地に元の色で置いた時の32px表示です。</p><div class="grid">{icons}</div>
<h2>タイプロゴ5案</h2><p class="lead">カタカナ表記が軸です。英字のGöttersaunaを添えた案もあります。</p><div class="grid w">{words}</div>
<p class="note">市松模様は透明の部分です。本番にはまだ入れていません。</p></div>
<script>const f=()=>{{const i=document.querySelector('[name=ic]:checked').value,w=document.querySelector('[name=wd]:checked').value;document.querySelectorAll('.lg .ic').forEach(e=>e.src='out/'+i+'.png');document.querySelectorAll('.lg .wd').forEach(e=>e.src='out/'+w+'.png')}};document.querySelectorAll('.pick input').forEach(e=>e.onchange=f);f()</script></body></html>''')
print('built')
