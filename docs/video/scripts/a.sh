#!/bin/bash
# a.sh tap x y | text "..." | key K | swipe x1 y1 x2 y2 ms | shot  (coordinates in 0.4-scaled screenshot space)
S=$(dirname "$0")
f(){ python3 -c "print(round($1/0.4))"; }
while [ $# -gt 0 ]; do
case $1 in
 tap) adb shell input tap $(f $2) $(f $3); shift 3; sleep 1.2;;
 text) adb shell input text "$(echo "$2" | sed 's/ /%s/g')"; shift 2; sleep 0.6;;
 key) adb shell input keyevent $2; shift 2; sleep 0.8;;
 swipe) adb shell input swipe $(f $2) $(f $3) $(f $4) $(f $5) $6; shift 6; sleep 1;;
 wait) sleep $2; shift 2;;
 shot) adb exec-out screencap -p > $S/t.png; python3 -c "from PIL import Image;Image.open('$S/t.png').resize((432,960)).save('$S/s.png')"; shift;;
esac; done
