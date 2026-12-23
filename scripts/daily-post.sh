#!/bin/bash
# 월·수·금 한 편 블로그 새 글 초안을 Paseo 일정 에이전트가 쓰고 mint 보고함으로 알린다. push(=배포)는 하지 않는다.
# Paseo 일정 「mongdaewon 블로그 초안」(월수금 7시 KST, cwd = 초안 worktree)이 에이전트를 띄우면, 에이전트가
#   1) scripts/daily-post.sh --prompt   앞 단계(worktree 를 오늘 브랜치로) + 지시문 출력. 오늘 할 일이 없으면 SKIP 한 줄
#   2) 지시대로 초안을 쓰고
#   3) scripts/daily-post.sh --post     결과 확인·mint 보고함
# 하루 한 번 돈다. 실패하면 이 레포에 새 세션을 띄워 --prompt --force 로 다시.
# 세션은 끝나면 보관된다(2026-12-22). 배포·수정은 mint 에서 답하면 mint 가 이 레포에 새 세션을 띄운다(mint/AGENTS.md 「결재함」). 이전 방식(launchd + claude -p)은 2026-12-02 에 옮겼다.
#   scripts/daily-post.sh --prompt [--force]   --force 는 오늘 이미 했어도 다시
set -uo pipefail
export PATH="/opt/homebrew/bin:$HOME/.local/bin:/usr/local/bin:$PATH"
R=$HOME/repository/web/github-pages/mongdaewon
W=$HOME/repository/web/github-pages/mongdaewon-daily   # 초안용 worktree(메인 체크아웃을 안 건드린다)
S=$HOME/.cache/mongdaewon-daily-post; mkdir -p "$S"
today=$(TZ=Asia/Seoul date +%F)
report=$S/$today-report.txt

tg() { "$HOME/.agents/scripts/telegram.sh" --report mint "$@" >/dev/null; }   # 보고는 mint 보고함으로(일일 보고가 묶어 보냄, 2026-12-22). 급한 호출은 telegram.sh 를 바로 부른다

if [[ "${1:-}" == --post ]]; then
  if [[ -n "$(git -C "$W" log origin/main..HEAD --oneline 2>/dev/null)" ]]; then
    echo "$today" > "$S/done"
    tg --button "📝 블로그 초안 ($(git -C "$W" branch --show-current))
$(cat "$report" 2>/dev/null || echo '(보고 파일 없음)')

결재: mint 에서 「배포」 또는 고칠 곳" && echo "ok: mint 보고함에 씀" || echo "ok: 초안 커밋됨, 보고함에는 못 씀"
  elif head -1 "$report" 2>/dev/null | rg -q '^거름'; then   # 최종 판단을 통과한 주제가 없는 날은 실패가 아니다
    echo "$today" > "$S/done"
    tg "블로그 초안 없음 ($today)
$(cat "$report")"
    echo "ok: 거른 이유만 보고"
  else
    tg --button "블로그 초안 실패: 커밋 없음 (시도 $(rg -c "^$today$" "$S/tries" 2>/dev/null)/2)
$(tail -c 600 "$report" 2>/dev/null)"
    echo "fail: 커밋 없음 — 실패 알림 보냄"; exit 1
  fi
  exit 0
fi

[[ "${1:-}" == --prompt ]] || { echo "사용: $0 --prompt [--force] | --post" >&2; exit 2; }
if [[ "${2:-}" != --force ]]; then
  [[ "$(cat "$S/done" 2>/dev/null)" == "$today" ]] && { echo "SKIP: 오늘 이미 끝남"; exit 0; }
  tries=$(rg -c "^$today$" "$S/tries" 2>/dev/null || echo 0)
  if (( tries >= 2 )); then
    echo "SKIP: 오늘 두 번 실패"
    [[ -f "$S/failed-$today" ]] || { touch "$S/failed-$today"; tg --button "블로그 초안 오늘 두 번 실패 — 내일로"; }
    exit 0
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

1. 주제: 고르기 전에 ~/repository/marketing/team/고객/*.md 의 「이번 달 방향」을 읽고 mongdaewon.com 줄을 본다. 아래 순서와 규칙이 앞서고,
   같은 날짜 항목이나 새 질문이 여럿이면 방향에 맞는 것을 먼저 고른다. 파일이나 이 채널 줄이 없으면 아래대로만 고른다.
   TODO.md 「블로그 새 글」 절에서 @M/D 가 오늘 이하인 항목 중 가장 이른 것 하나.
   이미 초안 브랜치가 있는 주제는 건너뛴다:
${drafts:-   (없음)}
   남은 항목이 없으면 $R/scripts/gsc-zero-click.sh 로 노출 있고 클릭 0 인 검색어를 보고, 그것도 마땅치 않으면
   /google-keyword 로 우리 앱이 답하는 새 질문 하나를 고른다(기존 글과 의도가 겹치면 안 된다).
   고른 주제는 ~/repository/marketing/team/지식/README.md 「최종 판단」으로 거른다. 걸리면 다음 주제로 바꾸고, 맞는 주제가 없으면
   글을 쓰지 않고 $report 첫 줄을 「거름: 주제와 이유」로 적은 뒤 6번으로 간다. 앱과 웹 중 무엇을 앞에 둘지도 거기 소득 기준을 따른다.
2. AGENTS.md 블로그 절 규칙대로 쓴다: 키워드 확인, 앱 레포로 사실·무료 범위 확인, 단계마다 빨간 박스 캡처(공용 시뮬레이터 잠금),
   첫 문장에서 답하기, 옆 글과 서로 링크, front matter date: $today. 독자용 글이므로 content-style README 를 먼저 읽는다.
3. hugo --gc --minify 로 빌드가 되는지 본다.
4. TODO.md 는 건드리지 않는다(항목은 배포할 때 지운다 - 안 머지된 초안끼리 같은 줄을 지워 충돌하지 않게). 바뀐 파일만 골라 커밋한다.
5. 한국어 5줄 이내(제목 / 경로(/blog/<slug>/) / 그림 수 / 사람이 확인할 점)를 $report 에 쓴다. mint 보고함으로 그대로 간다.
6. 마지막으로 bash $R/scripts/daily-post.sh --post 를 실행하고 그 출력 한 줄을 답 끝에 붙인다.
EOF
