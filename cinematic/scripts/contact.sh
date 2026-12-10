#!/bin/bash
# contact sheet: scripts/contact.sh <name> <spec...>  -> review/shots/<name>.png (3x3 tiles at 640x360)
set -e
name=$1; shift
d=review/shots/tmp_$name; rm -rf $d; mkdir -p $d
NODE_PATH=$(npm root -g) node scripts/shoot.cjs $d "$@"
i=0; for sp in "$@"; do f=$d/$(echo $sp | sed 's#[/@]#_#g').png; cp "$f" $d/f$(printf %02d $i).png; i=$((i+1)); done
ffmpeg -loglevel error -y -framerate 1 -i $d/f%02d.png -vf "scale=640:360,tile=3x3:padding=4:color=0x333333" -frames:v 1 review/shots/$name.png
echo review/shots/$name.png
