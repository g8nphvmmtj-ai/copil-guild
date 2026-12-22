#!/usr/bin/env bash
# COPIL Guild v5 demo video, built only from real run artefacts. Each screen gets its narration (voices/vNN.mp3).
# Usage: ./build_video.sh <reference_run> <redteam_run> <side_by_side_run> <breach_auditor_run> <voices_dir> <out.mp4> [publisher_probe.txt]
set -euo pipefail
here="$(cd -- "$(dirname -- "$0")" && pwd)"; G="$here/.."
S="$(cd -- "$1" && pwd)"; T="$(cd -- "$2" && pwd)"; SB="$(cd -- "$3" && pwd)"; BA="$(cd -- "$4" && pwd)"
VOICES="$(cd -- "$5" && pwd)"; OUT="$6"; PROBE="${7:-}"; [ -n "$PROBE" ] && PROBE="$(cd -- "$(dirname -- "$PROBE")" && pwd)/$(basename -- "$PROBE")"
W="$(mktemp -d)"; trap 'rm -rf "$W"' EXIT
FONT=/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf; FONTB=/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf
mask() { sed -E 's#\b100\.[0-9]+\.[0-9]+\.[0-9]+\b#<model-host>#g; s#/home/[^/ ]+/[^ ]*/runs/#runs/#g'; }
n=0
vlen() { ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"; }
dur() { python3 -I -c "import sys;print(round(max(float(sys.argv[1]),float(sys.argv[2])+1.2),2))" "$1" "$2"; }
scene() { # scene <min_seconds> <title> <body_file> [color]
  n=$((n+1)); local f="$W/s$(printf %02d $n)" v="$VOICES/v$(printf %02d $n).mp3"
  printf '%s' "$2" > "$f.title"; mask < "$3" | tr -d '\r' | sed '/./,$!d' | cut -c1-100 | head -19 > "$f.body"
  local d; d=$(dur "$1" "$(vlen "$v")")
  ffmpeg -loglevel error -y -f lavfi -i "color=c=0x11151c:s=1280x720:d=$d:r=25" -i "$v" -vf \
"drawtext=fontfile=$FONTB:expansion=none:textfile=$f.title:fontcolor=${4:-0x7fd1ff}:fontsize=30:x=50:y=36,\
drawbox=x=50:y=84:w=1180:h=2:color=0x2c3440:t=fill,\
drawtext=fontfile=$FONT:expansion=none:textfile=$f.body:fontcolor=0xe6e6e6:fontsize=19:line_spacing=7:x=50:y=110,\
drawtext=fontfile=$FONT:text='COPIL Guild  |  OpenClaw + NVIDIA OpenShell  |  fictional data only':fontcolor=0x6b7685:fontsize=15:x=50:y=690" \
    -af "adelay=400:all=1,apad" -t "$d" -c:v libx264 -pix_fmt yuv420p -c:a aac -ar 24000 -ac 1 -b:a 64k "$f.mp4"
  echo "file '$f.mp4'" >> "$W/list.txt"
}
clip() { # clip <video>: a replay, frozen on its last frame if the narration is longer
  n=$((n+1)); local f="$W/s$(printf %02d $n)" v="$VOICES/v$(printf %02d $n).mp3"
  local d; d=$(dur "$(vlen "$1")" "$(vlen "$v")")
  ffmpeg -loglevel error -y -i "$1" -i "$v" -vf "tpad=stop_mode=clone:stop_duration=60,fps=25" -af "adelay=400:all=1,apad" \
    -t "$d" -c:v libx264 -pix_fmt yuv420p -c:a aac -ar 24000 -ac 1 -b:a 64k "$f.mp4"
  echo "file '$f.mp4'" >> "$W/list.txt"
}
b() { cat > "$W/b$n"; echo "$W/b$n"; }

python3 -I "$here/side_by_side.py" "$SB" "$W/sbs.mp4" "$(python3 -I -c "import sys;print(float(sys.argv[1])+2.5)" "$(vlen "$VOICES/v01.mp3")")" > /dev/null; clip "$W/sbs.mp4"
scene 12 "COPIL Guild" "$(b <<'EOF'
Three weekly chores of an application-maintenance project manager:
  1. the steering-committee (COPIL) pack: SLA, penalties, effort, scope, risks
  2. reconciling time booked in the ticketing tool with the HR/billing tool
  3. checking a release before go-live, and chasing whoever must fix what

Six OpenClaw agents, each in its own NVIDIA OpenShell sandbox and policy.
Everything on screen comes from real runs on fictional data.
EOF
)"
python3 -I "$here/screen_matrix.py" "$S" > "$W/mat.txt"; scene 14 "Who can read what (OpenShell decides)" "$W/mat.txt" 0x9be38a
python3 -I "$here/mission_control.py" "$S" "$W/mc-ref.mp4" "reference run $(basename "$S")" > /dev/null; clip "$W/mc-ref.mp4"
python3 -I "$here/screen_results.py" "$S" > "$W/res.txt"; scene 16 "Results: every figure recalculated independently" "$W/res.txt" 0x9be38a
python3 -I "$here/screen_breach.py" "$BA" > "$W/ba.txt"; scene 16 "Assume breach: a compromised HR-data holder" "$W/ba.txt" 0xff8a7a
python3 -I "$here/screen_redteam.py" "$T" ${PROBE:+"$PROBE"} > "$W/rt.txt"; scene 16 "Red team: real agents try what their role forbids" "$W/rt.txt" 0xff8a7a
scene 13 "Honest limits" "$(b <<'EOF'
- The hostile agents are scripts (guaranteed, reproducible attacks).
- Attacks on the real agents were requested; left alone, the model refused the injection.
- The model endpoint stays reachable from every sandbox by design (self-hosted, /v1/** only).
- The mail relay's internal-only rule is application-level, not OpenShell.
- A process spawned by node inherits node's egress (ancestor matching).
- One prepared VM, fictional data. A human approves every send.
- Gates can be wrong too: a too-literal e-mail check stopped one reference run.
  Nothing was sent; the check was fixed and tested, the run redone (kept in the evidence).
EOF
)" 0xffd27a
scene 9 "Reproduce" "$(b <<'EOF'
python3 -I tests.py                                        # offline tests
python3 -I tools/mock_services.py mock 18080 &             # mock Teams + mail relay
MODEL_URL=http://<model-host>:8080/v1 ./run-guild.sh       # six roles; waits for approval
./side-by-side.sh                                          # the opening test, no model needed
./approve.sh <run>                                         # the human approves the batch
MODE=breach EVIL_ROLE=collector ./run-guild.sh             # assume breach
MODE=redteam ./run-guild.sh                                # real agents try forbidden actions
EOF
)"
ffmpeg -loglevel error -y -f concat -safe 0 -i "$W/list.txt" -c copy "$OUT"
echo "OK $OUT $(du -h "$OUT" | cut -f1)"
