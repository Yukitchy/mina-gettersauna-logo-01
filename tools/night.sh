#!/bin/zsh
# codex枠が戻ったら i1-5/t1-5 を描く → 白地なら描き直し → 切り出し → 透過検査 → ボード公開。枠切れなら30分おきに再挑戦（07:30まで）
cd ~/mina-gettersauna-logo-01; L=night-result.txt; echo "start $(date)" > $L
alpha() { python3 -c "
from PIL import Image;import sys;im=Image.open(sys.argv[1]).convert('RGBA');a=im.getchannel('A');h=a.histogram()
print('OK' if a.getpixel((0,0))==0 and h[0]/sum(h)>0.05 else 'NG')" $1 2>/dev/null || echo NG; }
ALL=(i1 i2 i3 i4 i5 t1 t2 t3 t4 t5)
for round in {1..14}; do
  todo=(); for n in $ALL; do [[ -f gen/$n.png ]] || todo+=$n; done
  [[ ${#todo} -eq 0 ]] && break
  for n in $todo; do zsh tools/gen.sh $n & sleep 2; done; wait
  for n in $todo; do [[ -f gen/$n.png ]] || { grep -q "usage limit" gen/$n.log && echo "$n 枠切れ $(date +%H:%M)" >> $L || echo "$n 失敗 $(date +%H:%M)" >> $L; }; done
  [[ $(date +%H%M) > 0730 && $(date +%H) -lt 12 ]] && break
  todo=(); for n in $ALL; do [[ -f gen/$n.png ]] || todo+=$n; done; [[ ${#todo} -gt 0 ]] && sleep 1800
done
for n in $ALL; do
  [[ -f gen/$n.png && $(alpha gen/$n.png) == NG ]] || continue
  mv gen/$n.png gen/$n-try1.png
  zsh tools/gen.sh $n "IMPORTANT: the previous attempt had a solid white background baked in - that is WRONG. The PNG must have a real alpha channel, everything outside the logo fully transparent."
  [[ -f gen/$n.png ]] || cp gen/$n-try1.png gen/$n.png
done
ok=(); for n in $ALL; do [[ -f gen/$n.png ]] && ok+=$n || echo "$n 生成なし" >> $L; done
python3 tools/cut.py $ok >> $L 2>&1
for n in $ok; do echo "$n gen=$(alpha gen/$n.png) out=$(alpha out/$n.png)" >> $L; done
[[ ${#ok} -lt 10 ]] && { echo "未完のため公開しない" >> $L; exit 1; }
python3 tools/build.py >> $L && node tools/shot.js >> $L 2>&1
git add -A && git commit -qm "ゲッターザウナ ロゴ5案＋タイプロゴ5案（ChatGPT画像生成・透過）ボード

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" && git push -q -u origin main >> $L 2>&1 && echo PUBLISHED >> $L
sleep 90; curl -s https://yukitchy.github.io/mina-gettersauna-logo-01/ | grep -o 'og:[a-z]*" content="[^"]*"' >> $L
