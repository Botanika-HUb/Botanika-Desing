#!/bin/bash
# Horizontal 1920x1080 dos vídeos prontos: faixa A | vídeo vertical 608x1080 | faixa B (áudio original)
# uso: ./montar-horizontal.sh <video.mp4> <produto: hair|trimg|tetra|omega> <saida.mp4>
set -e
D="$(cd "$(dirname "$0")" && pwd)"
IN="$1"; P="$2"; OUT="$3"
ffmpeg -y -loglevel error -i "$IN" -loop 1 -i "$D/faixas/faixa-$P-a-656x1080.jpg" -loop 1 -i "$D/faixas/faixa-$P-b-656x1080.jpg" \
  -filter_complex "[0:v]scale=608:1080:force_original_aspect_ratio=increase,crop=608:1080,setsar=1,fps=30[v];[1:v]setsar=1,fps=30[a];[2:v]setsar=1,fps=30[b];[a][v][b]hstack=inputs=3,format=yuv420p[out]" \
  -map "[out]" -map 0:a? -shortest -c:v libx264 -preset medium -crf 19 -c:a aac -b:a 160k -movflags +faststart "$OUT"
