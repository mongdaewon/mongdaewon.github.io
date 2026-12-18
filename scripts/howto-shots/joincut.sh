#!/bin/bash
# JoinCut 사용법 페이지(content/apps/joincut/how-to/)의 단계 캡처 원본을 찍는다.
# ios-joincut 의 DEBUG 데모 인자(-demoVideos·-demoScene)로 화면을 바로 열고, 메뉴는 AXe 로 누른다.
# 앱 레포 파일은 고치지 않는다(빌드 산출물만 생긴다). 표시 그리기는 annotate.py(같은 폴더)가 한다.
#
#   scripts/howto-shots/joincut.sh                 # en ko ja 전부
#   scripts/howto-shots/joincut.sh ko              # 한 언어
#   SCENES="start list2" scripts/howto-shots/joincut.sh en   # 몇 장면만
# 결과: build/howto-shots/joincut/<언어>/<장면>.png + .json(axe describe-ui) — build/ 는 git 밖이다.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
SITE=$(cd "$HERE/../.." && pwd)
APPREPO=${JOINCUT_REPO:-$HOME/repository/mobile/ios/ios-joincut}
VIDEOS=$APPREPO/store-assets/demo-videos
OUT=$SITE/build/howto-shots/joincut
LANGS=("$@"); [ ${#LANGS[@]} -eq 0 ] && LANGS=(en ko ja)
BUNDLE=com.mongdaewon.joincut.dev

source "${IOS_SIM_LIB:-$HOME/.agents/skills/app-release/scripts/ios-sim.sh}"
sim_phone; U=$SIM_UDID
trap 'xcrun simctl ui "$U" appearance light >/dev/null 2>&1 || true; sim_unlock' EXIT

echo "[빌드] ios-joincut Debug" >&2
(cd "$APPREPO" && nice -n 10 xcodebuild build -scheme Joincut -destination "id=$U" -jobs 6 -quiet >/dev/null)
APP=$(cd "$APPREPO" && xcodebuild -showBuildSettings -scheme Joincut -destination "id=$U" 2>/dev/null \
	| sed -n 's/ *BUILT_PRODUCTS_DIR = //p' | head -1)/Joincut.app
xcrun simctl install "$U" "$APP"

# 데모 영상: 스토어 촬영용 A·B·C·E + 블랙박스 이름 조각·해상도 다른 조각·MKV 는 여기서 만든다.
# 만든 것은 howto- 로 시작한다 - 앱의 다른 스크립트(mkv-repro 등)가 같은 폴더에 M.mkv 같은 것을 남긴다.
DOCS="$(xcrun simctl get_app_container "$U" $BUNDLE data)/Documents"; mkdir -p "$DOCS"
for v in A B C E; do [ -f "$DOCS/$v.MOV" ] || cp "$VIDEOS/$v.MOV" "$DOCS/"; done
for i in 0 1 2 3 4; do
	f="$DOCS/20261201_08$((15 + i))00.MOV"
	[ -f "$f" ] || ffmpeg -nostdin -loglevel error -y -ss $((i * 3)) -t 3 -i "$VIDEOS/E.MOV" -c copy "$f"
done
[ -f "$DOCS/howto-small.MOV" ] || ffmpeg -nostdin -loglevel error -y -t 4 -i "$VIDEOS/B.MOV" -vf scale=-2:720 -c:v libx264 -c:a aac "$DOCS/howto-small.MOV"
[ -f "$DOCS/howto-h264.mkv" ] || ffmpeg -nostdin -loglevel error -y -i "$DOCS/howto-small.MOV" -c copy "$DOCS/howto-h264.mkv"   # H.264+AAC 라 열린다
# VP9·Opus - 앱이 열지 않는 조합이라 안내 시트가 뜬다
[ -f "$DOCS/howto-vp9-aac.mkv" ] || ffmpeg -nostdin -loglevel error -y -t 3 -i "$DOCS/howto-small.MOV" -c:v libvpx-vp9 -b:v 1M -c:a aac "$DOCS/howto-vp9-aac.mkv"

n=0; total=${#LANGS[@]}
for lang in "${LANGS[@]}"; do
	n=$((n + 1)); echo "[$n/$total · $(( (n - 1) * 100 / total ))%] $lang 언어로 재부팅" >&2
	sim_prepare "$U" "$lang"
	mkdir -p "$OUT/$lang"
	uv run --quiet "$HERE/capture.py" "$U" "$BUNDLE" "$lang" "$OUT/$lang" "$APPREPO"
done
echo "[$total/$total · 100%] 끝: $OUT" >&2
