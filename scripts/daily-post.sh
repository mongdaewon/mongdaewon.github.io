#!/bin/bash
# 월·수·금 한 편 블로그 새 글 초안을 Paseo 일정 에이전트가 쓰고 텔레그램으로 알린다. push(=배포)는 하지 않는다.
# Paseo 일정 「mongdaewon 블로그 초안」(월수금 9시 KST, cwd = 초안 worktree)이 에이전트를 띄우면, 에이전트가
#   1) scripts/daily-post.sh --prompt   앞 단계(worktree 를 오늘 브랜치로) + 지시문 출력. 오늘 할 일이 없으면 SKIP 한 줄
#   2) 지시대로 초안을 쓰고
#   3) scripts/daily-post.sh --post     결과 확인·텔레그램(이 세션으로 가는 Paseo 버튼)
# 하루 한 번 돈다(SKIP 세션도 목록에 남아 재시도 회차를 두지 않았다). 실패하면 그 세션을 열어 이어서 시키거나 --prompt --force 로 다시.
# 세션은 Paseo 목록에 남는다(일정 --no-archive-on-finish) — 이어서 「오늘 글 배포」 같은 걸 시킨다. 이전 방식(launchd + claude -p)은 2026-12-02 에 옮겼다.
#   scripts/daily-post.sh --prompt [--force]   --force 는 오늘 이미 했어도 다시
set -uo pipefail
export PATH="/opt/homebrew/bin:$HOME/.local/bin:/usr/local/bin:$PATH"
R=$HOME/repository/web/github-pages/mongdaewon
W=$HOME/repository/web/github-pages/mongdaewon-daily   # 초안용 worktree(메인 체크아웃을 안 건드린다)
S=$HOME/.cache/mongdaewon-daily-post; mkdir -p "$S"
today=$(TZ=Asia/Seoul date +%F)
report=$S/$today-report.txt

# 「Paseo 에서 열기」 버튼 — 이 일정 세션으로 간다(텔레그램은 paseo:// 를 못 실어 https 중계 페이지, my-wiki ops/mac-remote.md).
btn() {
  local u="https://cdn.mongdaewon.com/pgo-1fc5d8bc54ef.html?p=mongdaewon"
  [[ ${PASEO_WORKSPACE_ID:-} =~ ^wks_[0-9a-f]{16}$ ]] && u="https://cdn.mongdaewon.com/pgo-1fc5d8bc54ef.html?w=$PASEO_WORKSPACE_ID"
  printf '{"inline_keyboard":[[{"text":"Paseo에서 이 세션 열기","url":"%s"}]]}' "$u"
}
tg() {  # 텔레그램 한 통(키체인 retro-telegram, 개인 자동화와 같은 봇). $2 = reply_markup(선택)
  curl -s -o /dev/null "https://api.telegram.org/bot$(security find-generic-password -s retro-telegram -a token -w)/sendMessage" \
    --data-urlencode "chat_id=$(security find-generic-password -s retro-telegram -a chat -w)" --data-urlencode "text=$1" \
    ${2:+--data-urlencode "reply_markup=$2"}
}

if [[ "${1:-}" == --post ]]; then
  if [[ -n "$(git -C "$W" log origin/main..HEAD --oneline 2>/dev/null)" ]]; then
    echo "$today" > "$S/done"
    tg "📝 블로그 초안 ($(git -C "$W" branch --show-current))
$(cat "$report" 2>/dev/null || echo '(보고 파일 없음)')

배포: 버튼으로 이 세션을 열고 「오늘 글 배포」" "$(btn)"
    echo "ok: 텔레그램 보냄"
  else
    tg "블로그 초안 실패: 커밋 없음 (시도 $(rg -c "^$today$" "$S/tries" 2>/dev/null)/2)
$(tail -c 600 "$report" 2>/dev/null)" "$(btn)"
    echo "fail: 커밋 없음 — 실패 알림 보냄"; exit 1
  fi
  exit 0
fi

[[ "${1:-}" == --prompt ]] || { echo "사용: $0 --prompt [--force] | --post" >&2; exit 2; }
if [[ "${2:-}" != --force ]]; then
  [[ "$(cat "$S/done" 2>/dev/null)" == "$today" ]] && { echo "SKIP: 오늘 이미 끝남"; exit 0; }
  tries=$(rg -c "^$today$" "$S/tries" 2>/dev/null || echo 0)
  if (( tries >= 2 )); then
    [[ -f "$S/failed-$today" ]] || { touch "$S/failed-$today"; tg "블로그 초안 오늘 두 번 실패 — 내일로. 세션 기록은 Paseo 목록에" "$(btn)"; }
    echo "SKIP: 오늘 두 번 실패"; exit 0
  fi
fi
echo "$today" >> "$S/tries"; rm -f "$report"

git -C "$R" fetch -q origin main
if [[ -d "$W" ]]; then  # 어제 초안 브랜치는 남는다(폴더는 오늘 브랜치로 바꾼다 — 에이전트가 이 폴더에서 돌아 지우지 않는다)
  git -C "$W" checkout -qf -B "post/$today" origin/main && git -C "$W" clean -fdq
else
  git -C "$R" worktree add -q -B "post/$today" "$W" origin/main
fi || { echo "SKIP: worktree 준비 실패"; tg "블로그 초안 실패: worktree"; exit 1; }
drafts=$(git -C "$R" for-each-ref --no-merged origin/main --format='%(refname:short) %(contents:subject)' 'refs/heads/post/*' | rg -v "^post/$today ")

cat <<EOF
오늘($today) mongdaewon.com 블로그 새 글 한 편의 초안을 worktree $W (브랜치 post/$today, origin/main 기준)에 만든다.
사람은 지금 없다. 묻지 말고 끝까지 하고, 막히면 거기까지 커밋한 뒤 무엇이 막혔는지 보고한다. git push·머지·main 체크아웃은 하지 않는다(push 가 곧 배포다).
서브에이전트(작성·검수)는 백그라운드로 띄우지 말고 결과를 받을 때까지 같은 턴에서 기다린다(Claude 는 run_in_background: false). 이 세션은 턴이 끝나면 닫힌 것으로 처리돼, "끝나면 이어서 하겠다"며 턴을 끝내면 거기서 멈춘다(2026-12-11 몽대원·솔맷 초안이 이렇게 멈췄다).

1. 주제: TODO.md 「블로그 새 글」 절에서 @M/D 가 오늘 이하인 항목 중 가장 이른 것 하나.
   이미 초안 브랜치가 있는 주제는 건너뛴다:
${drafts:-   (없음)}
   남은 항목이 없으면 $R/scripts/gsc-zero-click.sh 로 노출 있고 클릭 0 인 검색어를 보고, 그것도 마땅치 않으면
   /google-keyword 로 우리 앱이 답하는 새 질문 하나를 고른다(기존 글과 의도가 겹치면 안 된다).
2. AGENTS.md 블로그 절 규칙대로 쓴다: 키워드 확인, 앱 레포로 사실·무료 범위 확인, 단계마다 빨간 박스 캡처(공용 시뮬레이터 잠금),
   첫 문장에서 답하기, 옆 글과 서로 링크, front matter date: $today. 독자용 글이므로 content-style README 를 먼저 읽는다.
3. hugo --gc --minify 로 빌드가 되는지 본다.
4. TODO.md 는 건드리지 않는다(항목은 배포할 때 지운다 - 안 머지된 초안끼리 같은 줄을 지워 충돌하지 않게). 바뀐 파일만 골라 커밋한다.
5. 한국어 5줄 이내(제목 / 경로(/blog/<slug>/) / 그림 수 / 사람이 확인할 점)를 $report 에 쓴다. 텔레그램으로 그대로 간다.
6. 마지막으로 bash $R/scripts/daily-post.sh --post 를 실행하고 그 출력 한 줄을 답 끝에 붙인다.
EOF
