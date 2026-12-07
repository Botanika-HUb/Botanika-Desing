#!/bin/bash
# Horizontal 1920x1080 dos vídeos prontos: faixa esquerda | vídeo vertical 608x1080 | faixa direita
# Áudio normalizado em -14 LUFS (pico -1,5 dBFS).
# uso: ./montar-horizontal.sh <video> <produto-esq: hair|trimg|tetra|omega> <saida.mp4> [produto-dir]
#      sem produto-dir: faixa A e faixa B do mesmo produto; com produto-dir: faixa A de cada um
set -e
D="$(cd "$(dirname "$0")" && pwd)"
IN="$1"; P="$2"; OUT="$3"; P2="${4:-}"
L="$D/faixas/faixa-$P-a-656x1080.jpg"
if [ -n "$P2" ]; then R="$D/faixas/faixa-$P2-a-656x1080.jpg"; else R="$D/faixas/faixa-$P-b-656x1080.jpg"; fi
ffmpeg -y -loglevel error -i "$IN" -loop 1 -i "$L" -loop 1 -i "$R" \
  -filter_complex "[0:v]scale=608:1080:force_original_aspect_ratio=increase,crop=608:1080,setsar=1,fps=30[v];[1:v]setsar=1,fps=30[a];[2:v]setsar=1,fps=30[b];[a][v][b]hstack=inputs=3:shortest=1,format=yuv420p[out];[0:a]loudnorm=I=-14:TP=-1.5:LRA=11[au]" \
  -map "[out]" -map "[au]" -shortest -c:v libx264 -preset medium -crf 19 -c:a aac -b:a 160k -ar 48000 -movflags +faststart "$OUT"
