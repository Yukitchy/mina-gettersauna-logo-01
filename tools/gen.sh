#!/bin/zsh
# 1案をcodex(ChatGPT画像生成)で描く: zsh tools/gen.sh <i1..i5|t1..t5> [追加指示]
cd ~/mina-gettersauna-logo-01
n=$1; desc=$(grep "^$n	" tools/concepts.tsv | cut -f3)
if [[ $n == i* ]]; then KIND="a SQUARE 1024x1024 ICON/SYMBOL with NO text, NO letters at all. It must stay recognizable at 32px as a favicon."; else KIND="a WIDE 1536x1024 WORDMARK (text logo) only, NO icon, NO symbol, nothing but the text. Japanese katakana must be drawn with exactly correct standard shapes: ゲ ッ タ ー ザ ウ ナ (7 characters, small ッ)."; fi
P="BRIEF: Logo for 'ゲッターザウナ / Göttersauna' (German: 'sauna of the gods'), a private web app where two friends log and plan their sauna visits in Tokyo. Mood: a little chuunibyou (mythic, gods, oracle) but stylish and clean, and clearly about sauna: steam, water, heat. NOT all-black, NOT gothic-horror. App colors: bright blue #0067e5, navy #000f2e, yellow #fed200, cream #f6ecc8.
TASK: Use your built-in image generation tool to create $KIND Background MUST be TRANSPARENT (if truly impossible, pure flat white #FFFFFF). Save it as gen/$n.png.
DESIGN: $desc
Flat vector logo. No gradients, no shadows, no 3D, no glossy, no mockup, no extra text.
$2"
codex exec --skip-git-repo-check --sandbox workspace-write "$P" < /dev/null > gen/$n.log 2>&1
ls -la gen/$n.png 2>&1
