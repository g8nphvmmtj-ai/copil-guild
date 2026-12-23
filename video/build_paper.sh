#!/usr/bin/env bash
# Demo video in the paper style (1920x1080). Usage: build_paper.sh <run_dir> <voices_dir> <out.mp4> [approval_clip]
set -euo pipefail
h="$(cd -- "$(dirname -- "$0")" && pwd)"; run="$1"; V="$2"; OUT="$3"; CLIP="${4:-}"; P="$h/paper"; W="$(mktemp -d)"; trap 'rm -rf "$W"' EXIT; n=0
vl() { ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"; }
calc() { python3 -I -c "print(round($1,3))"; }
E=(-c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -r 25 -c:a aac -ar 48000 -ac 2 -b:a 128k)
scene() { # seq <voice|-> <total_s> <png:seconds>...  (last image holds until total)
  local v="$1" d="$2"; shift 2; n=$((n+1)); local l="$W/l$n.txt" p=""; : > "$l"
  for x in "$@"; do p="${x%:*}"; printf "file '%s'\nduration %s\n" "$p" "${x##*:}" >> "$l"; done; printf "file '%s'\n" "$p" >> "$l"
  local a=(-f lavfi -i "anullsrc=r=48000:cl=stereo"); [ "$v" != - ] && a=(-i "$v")
  ffmpeg -loglevel error -y -f concat -safe 0 -i "$l" "${a[@]}" -vf "fps=25,tpad=stop_mode=clone:stop_duration=60,format=yuv420p" -af "adelay=500:all=1,apad" -t "$d" "${E[@]}" "$W/s$(printf %02d $n).mp4"
  echo "file '$W/s$(printf %02d $n).mp4'" >> "$W/all.txt"; }
still() { local d; d=$(calc "$(vl "$1") + 1.5"); scene "$1" "$d" "$2:$d"; }
# 1 side by side, revealed with the voice
a=("$P/sbs-00.png:5.2"); for k in 01 02 03 04 05 06; do a+=("$P/sbs-$k.png:0.75"); done; a+=("$P/sbs-07.png:3.2"); for k in 08 09 10 11 12 13; do a+=("$P/sbs-$k.png:0.75"); done; a+=("$P/sbs-14.png:6")
scene "$V/v01.mp3" "$(calc "$(vl "$V/v01.mp3") + 3")" "${a[@]}"
still "$V/v02.mp3" "$h/frames/1-problem.png"; still "$V/v03.mp3" "$h/frames/3-who-can-read-what.png"
# 4 the run, up to the approval
N=$(cat "$P/run.json"); A=$(cat "$P/approval-state"); d=$(calc "max($(vl "$V/v04.mp3") + 2, $A * 0.95 + 2)"); a=()
for ((i=0;i<A;i++)); do a+=("$P/run-$(printf %02d $i).png:$(calc "($d - 2) / $A")"); done; scene "$V/v04.mp3" "$d" "${a[@]}"
# 5 approval: fingerprint, the filmed tap, delivery
scene - 5 "$h/frames/6-one-human-approval.png:5"
if [ -n "$CLIP" ]; then n=$((n+1)); f="$W/s$(printf %02d $n).mp4"; cd_=$(vl "$CLIP"); ffmpeg -loglevel error -y -i "$CLIP" -f lavfi -i "anullsrc=r=48000:cl=stereo" -map 0:v -map 1:a -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0xf4efe3,fps=25,format=yuv420p" -t "$cd_" "${E[@]}" "$f"; echo "file '$f'" >> "$W/all.txt"; fi
a=(); for ((i=A;i<N;i++)); do a+=("$P/run-$(printf %02d $i).png:0.9"); done; scene - "$(calc "($N - $A) * 0.9 + 1.5")" "${a[@]}"
still "$V/v05.mp3" "$h/frames/4-results.png"; still "$V/v06.mp3" "$h/frames/5-the-harder-case.png"; still "$V/v07.mp3" "$P/redteam.png"; still "$V/v08.mp3" "$h/frames/7-limits.png"; still "$V/v09.mp3" "$P/reproduce.png"
ffmpeg -loglevel error -y -f concat -safe 0 -i "$W/all.txt" -c copy -movflags +faststart "$OUT"; echo "OK $OUT $(vl "$OUT") s $(du -h "$OUT" | cut -f1)"
