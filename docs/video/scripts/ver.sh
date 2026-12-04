#!/bin/bash
# ver.sh NAME: manda a cena para o servidor-fernando e traz uma folha com 12 quadros (cenas/NAME.jpg) e a duração
S=$(dirname "$0"); R=video-palavras
ssh servidor-fernando "mkdir -p ~/$R/cenas" && scp -q $S/cenas/$1.mp4 servidor-fernando:$R/cenas/
ssh servidor-fernando "cd ~/$R/cenas && d=\$(ffprobe -v error -show_entries format=duration -of csv=p=0 $1.mp4) && echo dur \$d && ffmpeg -y -loglevel error -i $1.mp4 -vf \"fps=12/\$d,scale=270:-1,tile=6x2\" -frames:v 1 /tmp/$1.jpg" && scp -q servidor-fernando:/tmp/$1.jpg $S/cenas/$1.jpg
