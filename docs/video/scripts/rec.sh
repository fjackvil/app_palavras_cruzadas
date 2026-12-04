#!/bin/bash
# rec.sh start NAME | stop NAME
S=$(dirname "$0"); mkdir -p $S/cenas
case $1 in
 start) setsid nohup adb shell "screenrecord --bit-rate 16000000 /sdcard/$2.mp4" >/dev/null 2>&1 & sleep 1.5;;
 stop) sleep 1.5; adb shell pkill -INT screenrecord; sleep 2; adb pull /sdcard/$2.mp4 $S/cenas/$2.mp4 >/dev/null; adb shell rm /sdcard/$2.mp4;;
esac
