# AGENTS.md

## 작업 운영

- 조회·분석만 하는 작업에는 브랜치가 필요 없다. 파일을 수정할 때는 먼저 `git status`를 확인하고 `feat/<name>`, `fix/<name>`, `chore/<name>`, `docs/<name>` 중 맞는 작업 브랜치를 만든다.
- 작고 명확하며 한 번에 끝낼 수 있는 저위험 변경은 바로 구현한다. 절차를 위한 `TODO.md`는 만들거나 수정하지 않는다.
- 여러 단계이거나 한 번에 끝내기 어렵고 조사·반복 수정이 필요한 작업은 구현 전에 `TODO.md`에 목표와 실행 가능한 체크리스트를 작성하고 진행 중 갱신한다.
- 아키텍처·대규모 리팩터링·보안·데이터 손실·회귀 위험이 있는 중요한 TODO 작업은 검사 후 `AGENTS.md`, `TODO.md`, `git diff`를 기준으로 독립 리뷰를 요청한다. 발견된 문제를 해결한 뒤 `finish-work`로 마무리한다.

This file provides guidance to 개발 에이전트 when working with code in this repository.

## 프로젝트 개요

Mongdaewon 개발사의 Hugo 기반 정적 웹사이트. 모바일·맥 앱 + 웹 도구(itool.co.kr) + 크롬 확장을 소개하는 회사 웹사이트.

- **사이트 URL:** https://mongdaewon.com/ (2026-10-01 전환. 옛 `mongdaewon.github.io` 는 같은 경로로 301 된다 — 레포 이름은 그대로다)
- **Hugo 버전:** 0.163.2 (extended) — GitHub Actions 워크플로에 고정
- **테마:** 없음. 직접 작성한 `layouts/` + 자체 스타일시트 `assets/css/site.css` 하나(프레임워크 없음). Blowfish 에 이어 pico.css 도 2026-10-02 에 걷어냈다(아래 레이아웃 절).

## 주요 명령어

```bash
# 로컬 개발 서버
hugo server

# 프로덕션 빌드
hugo --gc --minify
```

배포는 main 브랜치 push 시 GitHub Actions(`.github/workflows/deploy.yml`)가 자동으로 빌드 및 GitHub Pages에 배포. (서브모듈 없음 — 일반 clone으로 충분)

## 아키텍처

### 다국어 구조

기본 언어는 영어(`en`), 한국어(`ko`)를 추가 지원. `defaultContentLanguageInSubdir = false`이므로 en은 루트(`/`), ko는 `/ko/`. 콘텐츠 파일명 규칙:
- 영어: `_index.md` 또는 `index.md`
- 한국어: `_index.ko.md` 또는 `index.ko.md`

언어별 설정은 `config/_default/languages.*.toml`에서 관리. 템플릿의 화면 문구(탭·버튼·날짜 형식)는 `i18n/<언어>.toml`의 `T "키"`로만 쓴다 - 템플릿에 `eq .Lang "ko"` 분기를 새로 두지 않는다(언어를 더할 때 그 파일 하나만 만들면 되게, 2026-11-30). 언어를 더하면 `hugo --printI18nWarnings`로 빠진 키를 본다. 예외는 한국 전용인 Jumpbar 갤러리·덱 페이지. 언어 링크는 `partials/langlinks.html` 하나가 헤더 지구본 메뉴(`details.langs`)와 푸터에 같이 그린다 - 언어마다 그 페이지의 번역, 없으면 그 언어 홈으로 간다. 언어 이름은 `languages.*.toml`의 `label`.

### 콘텐츠 구조

```
content/
├── _index.md / _index.ko.md          # 홈페이지
└── apps/
    ├── _index.md / _index.ko.md      # 앱 목록 페이지
    └── <slug>/                        # 개별 앱 (Hugo branch bundle)
        ├── _index.md / _index.ko.md   # YAML front matter, type: app
        ├── icon.png                   # 실물 앱 아이콘 (256×256)
        └── privacy-policy/
            └── index.md               # 처리방침 (영어 단일)
```

등록 앱 목록은 `data/apps.toml`이 정본이다(여기에 적으면 낡는다).

**앱 상세 페이지 콘텐츠 구조:** 아이콘·이름·1줄 킬링멘트(`params.tagline`)·배지 줄 → 3줄 혜택(본문) → 써 본 사람들(리뷰, 있을 때만) → 사용법 카드 → "Posts about X"(그 언어에 그 앱 글이 있을 때만) → 하단 받기 → 문의·처리방침. 본문은 기능 나열이 아니라 "사용자가 얻는 혜택" 중심으로 작성.

**사용법 = 레시피 허브**(2026-12-18 사용자, JoinCut 부터): how-to 페이지 맨 위에 「무엇을 하고 싶으세요?」 카드 격자. front matter `recipes`(`id`·`title`·`desc`·`post`)를 `howto.html`이 그린다.
- 카드 그림은 `assets/recipes/<slug>/<id>.svg`(viewBox 240×100, 글자 없음, 인라인). 색은 클래스(`rcp-ln`·`rcp-fl`·`rcp-fg`·`rcp-bgf`·`rcp-on` …)로 토큰을 따라 다크에서도 보인다 - 선·화면 바탕처럼 배경과 맞닿는 색은 클래스로만 쓰고, 영상 막대(#4f8cff)·빨간 표시 같은 강조색만 고정색으로 둔다. 그림만 보고 무슨 일인지 알게 그린다. 파일이 없으면 빌드가 멈춘다.
- `post`(블로그 경로)는 영어 글이 없으면 빌드가 멈추고, 그 언어 번역이 없으면 카드가 같은 페이지의 `## 제목 {#id}` 절로 간다. 그래서 **id 는 세 언어 본문에 다 같은 앵커로 둔다.** 클릭은 `cta_click`(`recipe_post`·`recipe_step` + `cta_app`).
- 레시피는 앱으로 할 수 있는 일 전부, 블로그 글은 그중 검색량 있는 것만(`/google-keyword`). 검색량 0인 레시피는 페이지 절로 끝낸다.
- **캡처 설명서**(2026-12-18 사용자, JoinCut 시범): 레시피 절마다 단계 화면 + 빨간 박스·번호. `scripts/howto-shots/joincut.sh [en ko ja]`(sandbox 밖)가 앱을 빌드해 공용 시뮬레이터에서 데모 장면(`-demoScene` 등)을 찍고 라벨·좌표 JSON 을 `build/howto-shots/` 에 남기고, `uv run scripts/howto-shots/joincut-figs.py` 가 앱 xcstrings 의 그 언어 라벨로 표시할 곳을 찾아 `jc-*.jpg`(ko·ja 는 `.ko`·`.ja`)를 그린다. 앱 화면이 바뀌면 둘을 다시 돌리면 된다. 그림 번호 = 본문 단계 번호. 화살표가 다른 버튼 글자를 가로지르면 `NEAR`(말풍선을 표시 곳 바로 옆에)·`AX`(화살표 x)로 피한다. 다른 앱으로 넓힐지는 월간 웹 리뷰의 `recipe_step`·스토어 클릭을 보고 정한다.
- **캡처 크게 보기**(2026-12-18 사용자): `.shots` 그림을 누르면 `baseof.html` 의 `dialog.zoom` 이 그 페이지 그림 전부를 전체 화면으로 띄우고 좌우로 넘긴다(블로그 글도 같다). 바탕은 사진 보기 관례로 검정(색 토큰 예외). 측정은 `cta_click` `shot_zoom`(열기)·`shot_swipe`(다른 그림으로 넘김), 각각 페이지당 한 번.

**스토어 리뷰 칸(선택):** `data/reviews.toml`에 고른 리뷰가 **3개 이상**인 앱만 앱 페이지에 「써 본 사람들」이 뜬다(`partials/reviews.html`). 4~5점만, 원문은 고치지 않고, 작성자 이름은 옮기지 않고, 칭찬만 잘라 붙이지 않는다(비판이 섞인 리뷰는 통째로 넣거나 뺀다). 페이지 언어와 원문 언어가 다르면 `text_<언어>` 번역을 크게, 원문을 작게 보인다. 평균 별점·개수·리뷰 JSON-LD 는 넣지 않는다(구글 자사 리뷰 구조화 데이터 정책). 새 후보는 `scripts/reviews.py [slug]`(ASC·Play API 키가 이 맥에만 있어 sandbox 밖 로컬 실행, 받아서 커밋 - 빌드 때 받지 않는다)가 toml 에 없는 id 만 찍는다. Play API 는 최근 7일, hub 는 0개와 실패를 구분 못 해 「모름」으로 찍힌다.

**동작 데모(선택):** 번들에 `demo-<lang>.gif`(예: `demo-ko.gif`)를 두면 혜택 본문 옆(모바일은 위)에
자동으로 붙는다. **언어가 맞는 파일이 없으면 아무것도 안 나온다** — 한국어 사파리 화면을 영어
페이지에 붙이면 없느니만 못하다. 실기기 화면 기록에서 뽑고, 변환은
`ffmpeg`(palettegen/paletteuse) → `gifsicle -O3 --lossy` 순서. 폭 540px 이면 모바일에서 딱 2배다.
  현재 설정은 `fps=12`·`max_colors=128`·`--lossy=90`, 4초, 언어당 650~800KB.
  ⚠️ **끝에 스크롤이 들어가면 용량이 두 배가 된다** — GIF 은 움직인 픽셀만큼 커진다.
  화면이 멎는 지점에서 끊는다(영문 첫 인코딩이 1.6MB 였던 이유).

**홍보 영상(선택, GIF 보다 우선):** 앱마다 한 개를 R2 `mongdaewon-cdn/promo/<slug>-<언어>.mp4`
(`https://cdn.mongdaewon.com/promo/...`)에 두고 `data/apps.toml` 의 `promo` 에 전체 URL 을 적는다.
**언어 공용**이라 en·ko 페이지에 같은 영상이 뜬다(자동재생·무음·반복, 소리는 controls).
영상은 이름·배지 줄 아래, **혜택 글 왼쪽**에서 글과 같은 높이로 시작한다(최대 280px·칸의 40%, DOM 은 글 뒤 - `row-reverse`, 모바일은 이름·배지 → 영상 → 혜택). 영상이 이름 줄까지 걸치는 히어로는 데스크톱에서 어중간해 되돌렸다(2026-10-30). 레포에 넣지 않는다 —
git 히스토리에 영원히 남고 GitHub Pages 한도를 먹는다. 루트 경로(`mongdaewon.com/promo/`)도 안 된다 — Worker 를
얹으려면 루트 DNS 를 프록시로 바꿔야 하고 그러면 Pages 인증서 갱신이 깨진다. 레이아웃은 9:16 세로를 가정한다.
- 인코딩: `ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 26 -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart out.mp4`
  (HyperFrames 렌더 20초 17.9MB → 1.9MB, SSIM 0.998)
- 올리기(sandbox 밖, `/tmp` 에서): `npx wrangler r2 object put mongdaewon-cdn/promo/<파일> --file <파일> --content-type video/mp4 --cache-control 'public, max-age=86400' --remote`
  같은 이름으로 덮어쓰면 하루까지 옛 영상이 보인다.
- 측정: 소리를 켜면 `cta_click`(`cta=promo_sound` + `cta_app`)이 페이지당 한 번 나간다(`baseof.html`, `<video data-ev>`). 자동재생이라 R2 요청 수·페이지뷰로는 시청을 못 가른다.

**새 앱 추가 시:** 가장 빠른 길은 기존 번들을 통째로 복사하는 것이다 — 모바일 앱은 `content/apps/joincut/`, 맥 단독은 `content/apps/whereismycursor/`.

1. `content/apps/<slug>/_index.md`(+`.ko.md`). front matter는 **YAML**이며 `params.tagline`은 중첩이다:
   ```yaml
   ---
   type: app
   title: "JoinCut - Lossless Video Merge"
   description: "..."
   summary: "..."        # 목록에 뜨는 한 줄
   params:
     tagline: "..."      # 상세 페이지 1줄 킬링멘트
   ---
   ```
   본문은 3줄 혜택. 줄바꿈은 줄 끝 공백 2개(hard break).
2. `content/apps/<slug>/icon.png` (256×256 실물 아이콘) 배치.
3. `data/apps.toml`에 `[[app]]` 항목 추가(slug, name, 스토어 URL 등).
4. `content/apps/<slug>/privacy-policy/index.md` 처리방침 작성(아래 규칙).

**처리방침 섹션 규칙** (실물 5개에서 확립. 영어 단일, `layout: "single"`)

항상 넣는 8개: `Introduction` / `Information We Collect` / `Information We Do NOT Collect` / `Third-Party Services` / `Data Security` / `Children's Privacy` / `Your Rights` / `Changes to This Policy` / `Contact Us`

`Advertising`·`In-App Purchases`는 **있든 없든 넣는다** — 없으면 "does not display any advertisements" 처럼 명시적으로 부정한다(스토어 설문과 대조되는 항목이라 침묵보다 명시가 안전).

앱 기능에 따라 추가:

| 섹션 | 넣는 경우 | 실물 |
|---|---|---|
| `Photo Library Access` | 사진·영상 라이브러리 접근 | joincut |
| `Screen and Audio Recording` | 화면 캡처·마이크 | recnow |
| `Data Storage` · `Local Data` | 로컬·iCloud 저장 | ivy-todo · whereismycursor |

⚠️ **실태와 문구가 어긋나면 스토어 심사에서 걸린다.** Analytics만 쓰면서 crash·성능 수집 문구를 넣지 말 것.
⚠️ **처리방침 URL은 스토어 제출 전에 확보한다.** 페이지 생성 → main push → `https://mongdaewon.com/apps/<slug>/privacy-policy/` 200 확인 순서.

### 블로그 — `content/blog/`

앱 개발 문의를 푼 기록과 앱으로 끌어오는 글을 **영어로 먼저** 발행하고, 골라서 한국어로 현지화한다.

- **한국어판(`index.ko.md`)은 두 조건이 다 맞을 때만 낸다**(2026-11-24 사용자): 네이버 블로그 발행 글(`marketing/blog.naver.com.*/발행한 글`)과 주제가 겹치지 않고, `/google-keyword` 한국어(`ko`·`2410`)에서 의도가 맞는 수요가 있다. 겹치는 글은 구글에서 서로 경쟁하므로 내지 않는다.
- 현지화는 직역이 아니다. 구성은 영어 글을 따르되 제목·소제목·FAQ는 한국어 검색어로 다시 쓰고, 한국 사정이 다른 부분(갤럭시 메뉴 이름 등)을 바꾸고, 앱 화면은 한국어로 찍는다. 네이버 글 문장을 옮기지 않는다.
- 한국어 글은 존댓말로 쓴다. 같은 번들에 두면 `/ko/blog/<slug>/` 로 나가고 hreflang 이 걸린다. 화면 파일은 `이름.ko.jpg` 로 두고 본문에서는 `이름.ko.jpg` 로 부른다.

- 글 하나는 leaf bundle: `content/blog/<slug>/index.md` → `/blog/<slug>/`. 스크린샷은 같은 번들에 둔다.
- **글만 있는 글은 내지 않는다**(2026-10-20 사용자). 앱 화면을 시뮬레이터·에뮬레이터 데모 장면(각 앱 `shoot.sh`의 `-demoScene`·`-demoVideos` 등)으로 찍어 번들에 JPG(긴 변 1000)로 넣고, `<div class="shots">` 안 `<figure>` 두 장을 나란히 둔다(한 장이면 `shots one`). 화면이 그대로 맞으면 앱 레포 `store-assets/screenshots/`의 영어 원본(문구·베젤 얹기 전)을 줄여 써도 된다(`magick 원본.png -resize x1000 -quality 82`). 비교 글은 같은 입력 파일로 두 앱을 찍는다. **비교는 표로 한다**(✓·✗), 구조 차이는 `.lanes` 블록 도식으로 보인다.
- **사용법 글은 보고 그대로 따라 할 수 있게 쓴다**(2026-11-26 사용자). 조작 단계마다 화면 한 장(보통 3~6장)을 넣고, 누를 곳을 빨간 박스 + 번호(+ 짧은 말풍선)로 짚는다. 번호는 본문 단계 번호와 맞추고, 본문 단계에는 화면에 보이는 버튼 이름을 그대로 쓴다. 완성 화면은 표시 없이 둔다. 끌기·길게 누르기처럼 한 장으로 안 보이는 조작은 짧은 GIF(위 데모 GIF 인코딩, 4초 안팎)로 넣는다. 표시는 네이버 블로그 레포와 같은 `~/.agents/skills/hand-diagram/annotate.py` 모양을 쓰되, 좌표는 눈대중 말고 시뮬레이터에서 `axe describe-ui`의 frame(pt, 캡처는 3배)으로 읽는다. 표시를 그릴 화면은 전체를 쓰지 말고 누를 곳 주변 세로 400pt만 잘라(`annotate`의 `y0`·`y1`) 폭 600으로 줄인다 — 전체 화면을 높이 1000으로 줄이면 말풍선 글자가 폰에서 안 읽힌다(2026-11-26 자동 초안 첫 회). 사진 속 글자는 검색에 안 잡히니 버튼 이름을 `figcaption`에도 쓴다.
- **월·수·금 한 편 자동 초안**(2026-11-26 사용자, 시험 중. 2026-12-01 하루 한 편에서 줄였다 - 블로그 27개 중 22개가 미색인이라 생산이 아니라 색인이 병목이었다. 색인이 따라오면 다시 늘린다): launchd `com.mongdaewon.daily-post`(`scripts/launchd/`, `~/Library/LaunchAgents/`에 복사해 bootstrap)가 매시·로그인 때 `scripts/daily-post.sh`를 부르고, 월·수·금이 아니거나 오늘 이미 끝났으면 나간다(9시 전엔 안 돌고, 실패는 하루 2번까지). worktree `../mongdaewon-daily`에서 브랜치 `post/<날짜>`로 headless Claude(`--permission-mode auto`, `git push` 금지)가 TODO 「블로그 새 글」의 오늘 이하 가장 이른 항목을 써서 커밋하고, 결과가 텔레그램(개인 자동화 봇)으로 온다. **배포는 사람이** 세션에서 「오늘 글 배포」로 그 브랜치를 main 에 머지하고, 그 글의 TODO 항목을 main 에서 지운 뒤 push 한다(초안은 TODO 를 안 건드린다 - 안 머지된 초안 둘이 같은 줄을 지워 충돌했다, 2026-11-30). 안 머지된 `post/*` 가 여럿이면 다 보여 주고 묻는다. 성공 알림에는 「Paseo에서 mongdaewon 열기」 버튼이 붙어 폰 Paseo 에서 이 레포 새 세션이 열린다(텔레그램이 `paseo://` 버튼을 거절해 R2 중계 페이지 `scripts/paseo-go.html`을 거친다. 페이지는 `?w=<workspaceId>`(열린 세션)·`?r=<~/repository 기준 경로>&id=<projectId>`(새 세션 화면)만 Paseo 링크로 바꾸고, 페어링 링크는 넣지 않는다. 링크는 `~/.agents/scripts/paseo-link.sh`로 만든다). 상태·로그는 `~/.cache/mongdaewon-daily-post/`, 다시 돌리기 `scripts/daily-post.sh --force`. GSC 「노출 있고 클릭 0」 글감은 `scripts/gsc-zero-click.sh`(노출이 쌓이면 TODO 대신 이걸 1순위로 바꾼다).
- front matter는 `title`·`description`·`date` 셋 다 필수다. **`date`가 없으면 빌드가 멈춘다**(`blog/single.html`의 `errorf`) — 두면 목록 맨 끝으로 가고 `Jan 1, 0001`이 찍힌다. 날짜는 한국 시간으로 읽으니(`timeZone`) 오늘 날짜 글은 몇 시에 올려도 나간다. 미래 날짜 글은 그날이 될 때까지 빌드에서 빠진다. `layout`은 지정하지 않는다(섹션 템플릿이 자동).
- 목록의 한 줄 설명은 `description`이고, 없으면 본문 앞부분(`.Summary`)이 대신 들어간다.
- `app: <slug>`(선택)를 넣으면 글 **끝에** 앱 카드(아이콘·이름·한 줄·배지, `appcard.html`)와 "More about X"(같은 앱의 다른 글)가 붙는다. 검색으로 들어온 사람이 답을 다 읽은 자리다. **글의 목적이 설치라면 넣는다.** 글 위에는 앱 줄을 두지 않는다(2026-10-02 A3).
- **`app:` 슬러그가 틀리면 빌드가 멈춘다**(`partials/app.html`의 `errorf`). 예전에는 배지만 조용히 사라졌다.
- 글은 영어 검색 의도에서 출발한다. 제목·소제목은 구글 자동완성에 실제로 나오는 질문을 쓴다(`/naver-keyword`의 구글 자동완성).
- **검색 의도 하나 = 글 하나.** 같은 의도의 키워드(combine/merge, photos to pdf/make pdf from photos)는 새 글로 나누지 않고 기존 글이 맡는다. 반대로 한 글이 모든 키워드를 잡으려 하거나 분량을 일부러 늘리지 않는다 — 질문 하나에 답하고 끝낸다(2026-11-17 사용자, Vaultaire 안내 글 방식).
- **첫 1~2문장이 제목의 질문에 바로 답한다.** 상황 묘사는 그 뒤에 둔다.
- **같은 앱·옆 질문 글끼리 본문 흐름 안에서 링크한다**(글 끝 "More about X"와 별개). 새 글을 내면 그 글에서 2개 안팎, 옆 글에서 그 글로 1개 이상 건다 — 트래픽 있는 글이 새 글을 끌어 준다.
- FAQ 절은 자동완성에 실제로 나오고 앱 레포로 사실을 확인한 옆 질문만 둔다. 없으면 두지 않는다.
- ⚠️ **앱 기능을 적기 전에 앱 레포를 본다.** `content/apps/<slug>/how-to/`만 믿으면 안 된다 — 이 사이트는 앱 릴리즈보다 늦게 갱신되므로 how-to 가 낡아 있을 수 있다(2026-09-24 JoinCut MKV 가 그랬다). 앱 레포의 `app-listing.md`(출시 노트·기능 목록)와 `AGENTS.md`를 대조하고, 어느 쪽에도 없는 사양(코덱·해상도 조건 등)은 지어내지 않는다. 글을 쓰다 how-to 가 낡은 걸 발견하면 how-to 도 같이 고친다.
- **가격·무료 범위는 글마다 적혀 있어 앱이 바꾸면 한꺼번에 낡는다.** 새 글을 쓸 때 그 앱의 Plus 상품·무료 한도를 앱 코드(`PurchaseManager` 의 한도 상수)로 보고, `rg -n -i 'plus|free|lifetime' content/blog content/apps/<slug>` 로 같은 앱의 다른 글·앱 페이지도 맞춘다(2026-11-19 JoinSound 1주 구독·JoinPDF 무료 3→5쪽·Android 무료 압축이 글 6곳에서 낡아 있었다).
- 글의 성과는 GA4 에서 본다. 페이지뷰는 `page_location`, 설치로 나가는 클릭은 `cta_click`(`store_ios`·`store_android` + `cta_app`)이라 "어느 글을 읽고 어느 스토어로 갔는지"가 둘의 교차로 나온다. 블로그로 들어가는 클릭은 헤더 탭 `nav_blog`와 홈의 최근 글·All posts `home_blog` 둘이다(2026-10-02 리디자인부터 — 그 전 `nav_blog` 수치와 비교할 때 둘을 더한다).
- 헤더 Blog 탭은 `GetPage "/blog"`로 그린다(ko 는 `content/blog/_index.ko.md`).
- RSS는 `disableKinds`로 꺼져 있다. 구독을 열려면 블로그 섹션에만 `outputs`를 주고 켠다(전역 해제는 홈·앱 섹션 피드까지 만든다).

### 앱 메타데이터 단일 출처 — `data/apps.toml`

언어 무관 앱 메타(표시 순서, 이름, 스토어 링크, 이모지/색 fallback)는 `data/apps.toml`에서 한 곳으로 관리. 레이아웃이 slug로 매칭해 콘텐츠(제목/요약/본문, 언어별)와 결합.

- 스토어 링크는 **글로벌 형태**로: 애플은 `https://apps.apple.com/app/id{ID}` (country 코드·`mt=` 제거 → Apple이 접속자 지역으로 자동 리다이렉트). Google Play는 지역 파라미터 없이 `?id=...`.
- 필드: `appstore`, `macappstore`, `googleplay`, (선택) `comingsoon`, (선택) `promo`(홍보 영상 URL, 위 참조).

### Jumpbar 키워드 갤러리 — `data/jumpbar-gallery.toml`

`/apps/jumpbar/gallery/`(`layouts/_default/gallery.html`). `＋` 를 누르면
`mdjumpbar://add?k=&n=&u=` 로 Jumpbar 앱의 사이트 추가 폼이 채워진다.

- 필드: `keyword`, `name`(+`name_ko`), `url`(검색어 자리는 `{query}`), `locale`(`"ko"` | `"en"`).
  **설명 필드는 없다** — 100줄 넘는 목록에 한 줄씩 붙으면 벽이 된다.
- 행은 `키워드 - 이름 - 호스트 - ＋` 한 줄(44px)이고, **호스트는 그 사이트로 나가는 링크**다.
  행에서 테두리·primary 색을 쓰는 건 `＋` 하나뿐이다 — 키워드에도 칩을 두르면 안 눌리는 게 버튼처럼 보인다.
  좁은 화면에서 자리가 모자라면 **호스트가 줄고 이름은 안 줄인다**(이름이 그 행의 정체다).
- **파일 순서가 곧 페이지 순서다.** 카테고리 주석으로 묶어 둔다.
- 키워드는 파일 안에서 유일해야 하고 **앱 기본 키워드(`Shared/Presets.swift`)와도 겹치면 안 된다**
  — 겹치면 한 화면에 같은 사이트가 두 번 뜬다. 지역별 기본(`rk` `kl` `lb` `fk` `ch`)까지 본다.
- 한국 사이트는 한글 초성(자판을 안 바꾸게), 나머지는 영문 2글자.
- ⚠️ **주소는 그 사이트에서 실제로 두 단어를 검색해 확인한다.** curl 이 403·캡차로 막히는 곳
  (Reddit·npm·IMDb·G마켓·오늘의집·올리브영 등)은 **주소가 틀린 게 아니라 자동화를 막는 것**이므로
  브라우저를 띄워 결과 페이지를 보거나, 그 사이트의 검색 폼 `action` 을 읽어 맞춘다.
- `#` 뒤(fragment)에 검색어가 붙는 사이트는 넣지 않는다 — 확장이 넘기지 못한다.

### 포기하면 안돼 덱 마켓 — `/ko/apps/cantquit/decks/`

덱 페이지는 레포에 없다. `content/apps/cantquit/decks/_content.ko.gotmpl`(content adapter)이 빌드 때
`https://cdn.mongdaewon.com/cantquit/catalog.json`(앱 마켓과 같은 파일)을 받아 덱마다 한 쪽씩 만든다(`type: deck` → `layouts/deck/`).

- **빌드에 네트워크가 필요하다.** catalog 를 못 받으면 빌드가 멈춘다(덱 페이지가 조용히 사라지는 것보다 낫다). 에이전트 sandbox 안에서는 Hugo 가 DNS 를 못 찾으니 sandbox 밖에서 빌드한다.
- 덱 카드·표지·칩은 앱 마켓 그리드(ios-cantquit `GalleryView.swift`), 덱 상세는 앱 덱 상세 시트(`CardSetDetailSheet.swift`, 미리보기 카드는 `CardFaceView`·`BackSection`의 칸 색·글자 크기)를 따라 한다. 이 두 화면만 사이트 토큰 규칙(radius 8·웨이트 400/700·5단계 글자)의 예외다 - 웹에서 본 것을 앱에서 다시 익히지 않게(2026-11-02 사용자). 앱 강조색 #3b82f5 는 흰 글자 대비가 모자라 `--cq` #2a6bd8 을 쓴다 - 웹에서 본 표지를 앱에서 알아보게(2026-11-02 사용자). 분류 색·배추 포즈 고르는 식·칩 순서가 앱과 같아야 하니, 앱에서 바꾸면 `site.css` 색과 `_content.ko.gotmpl` 포즈 식도 고친다. 배추 SVG 는 `static/img/cantquit/`(앱 Assets 복사).
- 덱 상세 끝의 QR(데스크톱에서만 보임)은 Hugo `images.QR` 이 빌드 때 페이지 주소로 만든다(`public/img/qr/`). 폰으로 넘어가는 길이다.
- 덱 상세의 "받기 전 → 외운 뒤" 줄만 웹 전용으로 `data/cantquit-decks.toml`(키 = 덱 id)에 둔다. 근거 있는 덱만 적고 숫자를 지어내지 않는다. 검색 설명(meta description)은 catalog `description`이다.
- catalog 가 한국어뿐이라 ko 에만 있다. 덱을 고치려면 `mobile/cantquit-decks` 의 catalog 를 고쳐 CDN 에 올리고 이 사이트를 다시 배포한다(push 또는 workflow_dispatch).
- 덱 상세 주소는 앱이 받는다 - iOS 는 유니버설 링크(`static/.well-known/apple-app-site-association`), Android 는 App Links(`assetlinks.json`, Play 앱 서명 키 SHA-256). **경로를 바꾸면 앱 링크가 깨진다.** 같은 도메인 안 링크는 앱을 열지 않으므로 덱 상세에 스마트 배너(`apple-itunes-app`, front matter `smartBanner`)를 단다. AASA 는 GitHub Pages 가 `application/octet-stream` 으로 내보내도 Apple CDN 이 받아 간다(2026-11-02 `app-site-association.cdn-apple.com/a/v1/mongdaewon.com` 확인).

### 웹 도구·크롬 확장 — `data/tools.toml` (홈 "Tools" 섹션)

앱 외 자사 웹 도구·브라우저 확장은 `data/tools.toml`에서 관리하며, 홈의 "Tools" 섹션(`partials/toolslist.html`, 데스크톱은 오른쪽 칸·모바일은 아래)에 노출. 헤더의 Tools 탭은 홈의 `#tools`로 온다(도구 전용 페이지는 없다).

- 필드: `slug`, `name`/`name_ko`, `desc`/`desc_ko`, `url`/`url_ko`, `kind`(`"web"` | `"chrome"`).
- **base 필드는 영어, `_<언어>` 접미사(`_ko` 등)가 그 언어 override**(없으면 base로 fallback). `url_ko`도 동일 — 예: iTool은 en `https://itool.co.kr/en/`, ko `https://itool.co.kr`.
- `kind`는 지금 사이트가 읽지 않는다. 도구 행은 앱 행과 같은 모양이고 행 전체가 새 탭 링크(↗)다. 크롬 웹스토어 배지는 2026-10-02 리디자인에서 뺐다.
- 아이콘: `static/img/tools/<slug>.png`. (앱 아이콘과 동일하게 CSS 테두리로 크기 통일)
- 현재: iTool(web) + 크롬 확장 4개(유튜브 자막 도우미·네이버 블로그 도구·Oh My Table·iTool Mouser).
- **확장 문구는 확장 저장소의 `public/_locales/{en,ko}/messages.json`(`extDesc`)를 그대로 옮긴다.** 여기서 새로 쓰면 스토어 설명과 어긋난다. 아이콘도 확장의 `public/icons/icon128.png`를 복사(128px가 관례).

**크롬 확장의 처리방침**은 `content/apps/<slug>/privacy-policy/index.md`에 둔다(앱과 같은 경로).
`data/apps.toml`에는 **등록하지 않는다** — `applist.html`이 apps.toml을 순회하므로 등록하지 않으면
앱 목록·홈에 뜨지 않고 처리방침 페이지만 생긴다. 확장은 `tools.toml`이 자리이기 때문이다.
`_index.md` 없이 `privacy-policy/`만 두면 되고, Hugo가 leaf bundle로 렌더한다(itool-mouser가 그 예).

확장 처리방침에는 앱에 없는 두 절을 넣는다:
- `Website Access` — `<all_urls>` 같은 광범위 권한이 왜 필요한지, 무엇을 **하지 않는지**
- 외부로 나가는 통신이 있으면 그 절(예: 선택한 글자를 검색엔진으로 보내는 경우)

### ⚠️ 스토어 다운로드 배지 — 순서·정렬 규칙

- **버튼 순서는 홈·앱 목록·앱 상세 등 어디서든 항상 동일하게 애플(App Store) → 안드로이드(Google Play) 순으로 정렬한다.** (Mac App Store는 애플 계열이므로 App Store 다음.) 있는 것만 노출하고 없으면 생략.
- **배지는 설치를 결정하는 자리에만 둔다.** 앱 상세·사용법은 아이콘 줄 우측(모바일은 아이콘 아래 왼쪽 정렬) +
  본문 끝 `.dl-foot`(「받기」 + 배지, `partials/dlfoot.html`), 블로그 글은 끝의 앱 카드(`partials/appcard.html`).
  **홈·앱 목록 행에는 배지를 두지 않는다** — 행마다 검은 배지 두 개면 앱 이름보다 배지가 먼저 보인다(2026-10-02 A3).
  목록 행에는 플랫폼 글자도 두지 않는다 - 거의 모든 행에 「iPhone · Android」가 되풀이돼 잡음이었다(2026-12-02 사용자).
  대신 앱 제목 줄 아래 칩(전체·iOS·Android·Mac, `hub.html`)이 목록을 거른다. 행의 `data-plat`은 스토어 필드에서만 정하고,
  칩은 `data-plat`이 있는 행(앱)만 거른다(도구 행은 남는다). 칩 클릭은 `cta_click`(`app_plat_ios`·`app_plat_android`·`app_plat_mac`·`app_plat_all`). 행 전체가 상세로 가는 링크다. 배지를 새로 두는 곳은 `.dl-row`를 쓰고 폭은 `--dl-col`(128px) 한 값이다.
- 이 순서는 `layouts/partials/storebadges.html` **단일 파샬**이 강제한다(렌더 순서: `appstore` → `macappstore` → `googleplay`). 배지를 새로 렌더하는 곳이 생기면 반드시 이 파샬을 재사용할 것 — 순서를 손으로 나열하지 말 것.
- 배지 이미지(`static/img/badges/app-store.png`, `google-play.png`)는 **버튼만 있는 불투명 검은 사각형**(테두리·여백 없음, 동일 크기). 라운드(`border-radius`)·테두리(`border`)·간격(`gap`)은 전부 CSS가 담당하며, 다크모드에서는 테두리를 밝게 처리해 경계를 확보한다.

### 레이아웃 (`layouts/`)

```
assets/css/site.css             # 스타일 전부 (토큰 → 기본 → 구성 요소). baseof 가 minify+fingerprint 로 링크
layouts/
├── _default/baseof.html      # 뼈대(헤더 탭 + 언어/테마, main, 푸터, GA4, 테마 토글 스크립트)
├── _default/single.html      # 처리방침 등 단일 페이지
├── _default/gallery.html     # Jumpbar 키워드 갤러리 (layout: "gallery")
├── _default/howto.html       # 앱 사용법 (content/apps/<slug>/how-to/, recipes 카드 격자)
├── blog/list.html            # /blog/ 글 목록
├── blog/single.html          # 블로그 글 (제목+날짜 → 본문 → app: 있으면 앱 카드 + 같은 앱 다른 글)
├── index.html                # 홈 = partials/hub.html
├── apps/list.html            # /apps/ = partials/hub.html (홈의 중복, canonicalHome)
├── app/list.html             # 앱 상세 (type="app" 섹션, 데모 GIF·사용법 카드·이 앱 이야기)
└── partials/
    ├── app.html              # 슬러그 → apps.toml 항목(+ .page). 틀린 슬러그는 errorf 로 빌드 실패
    ├── hub.html              # 홈 본문: h1 한 줄 소개 · 앱 목록 | 최근 글 + 도구
    ├── applist.html          # 앱 목록 행 (아이콘·이름·한 줄·플랫폼·›, 배지 없음)
    ├── toolslist.html        # 도구 섹션 (#tools, data/tools.toml)
    ├── postlist.html         # 글 목록 한 벌 (블로그 목록·홈·앱 상세·글 끝 공용)
    ├── dlfoot.html           # 「Get X / X 받기」 + 배지 (앱 상세·사용법 끝)
    ├── appcard.html          # 블로그 글 끝 앱 카드
    ├── reviews.html          # 앱 페이지 「써 본 사람들」 (data/reviews.toml, 3개 이상일 때만)
    ├── storebadges.html      # 스토어 배지 (순서 강제, 위 규칙 참조)
    ├── galleryicon.html      # 3x3 아이콘 (갤러리 제목 + 앱 상세 링크 공용)
    └── filter.html           # 목록 거르기 칸 (홈 앱·블로그 목록·갤러리 제목 줄 오른쪽, 폰은 제목 밑. 거르는 JS 는 baseof, 첫 입력에 cta_click `list_filter` 한 번)

layouts/robots.txt              # robots + sitemap 위치 (enableRobotsTXT = true)
```

- **CSS는 `assets/css/site.css` 한 파일**이다. 맨 위에 토큰, 그다음 기본 스타일(pico 가 해 주던 리셋·링크·제목·목록·표·코드·포커스), 그 아래 구성 요소. 프레임워크를 다시 들이지 않는다 — pico 기본값이 자체 스케일과 싸워서 생긴 결함(제목 아래 margin collapse, 제목 크기 덮어쓰기, 넓은 화면에서 루트 글자가 21px 까지 커지는 것)이 리디자인의 이유였다.
- **폰트: Pretendard Variable**(jsdelivr, dynamic-subset). `--font` 토큰.
- **타이포는 5단계 토큰만 쓴다** — `--fs-sm`(14) `--fs-base`(16) `--fs-lg`(18) `--fs-xl`(20) `--fs-2xl`(24). 새 `font-size`에 임의값을 쓰지 말 것. 웨이트는 400·700 두 개만. 루트 글자는 **16px 고정**이다(화면 폭 따라 키우지 않는다). 예외는 인라인 `code`(둘러싼 줄의 .875em) 하나.
- **간격은 4px 의 배수**, **radius 는 `--r`(8px) 하나.** 예외는 셋 — 앱 아이콘(크기의 약 22%, iOS 아이콘 관례), 기기 화면 모양인 데모 GIF(20px), 갤러리의 원형 ＋ 버튼(999px).
- **색은 토큰만**(`--bg` `--fg` `--muted` `--accent` `--rule` `--badge-line` …). 라이트·다크는 토큰 블록에서만 갈린다 — `data-theme` 가 이기고 없으면 OS 설정. 다크 블록이 두 번(미디어쿼리용·속성용) 적힌 것은 의도다: `light-dark()`는 iOS 17.5+ 라 미지원 브라우저에서 색이 통째로 사라진다.
- **컨테이너 폭:** 헤더·본문·푸터 모두 70rem. 홈(과 `/apps/`)만 `main.wide`로 두 칸을 쓰고, 나머지 페이지는 그 안에서 46rem 을 **왼쪽 정렬**로 읽는다 — 홈↔상세를 오갈 때 브랜드가 옆으로 튀지 않게. 블로그 글 본문·제목·앱 카드는 42.5rem(18px 에서 한 줄 약 75자).
- 리스트 행은 `--rule` 구분선으로 나눈다. 테마별로 정해 둬서 양쪽 다 ~1.6:1 로 보인다(예전 pico 구분선은 다크에서 ~1.3:1 로 사라졌다).
- `<link rel=canonical>`은 baseof에서 생성. front matter `canonicalHome: true`인 페이지(`content/apps/_index.md*`)는 홈을 가리켜 홈/`/apps/` 중복을 정리한다.
- 언어 짝이 있는 페이지는 baseof 가 `hreflang`(있는 언어마다 + x-default=en)을 건다(canonicalHome 페이지는 빼고). 짝이 없는 언어로 가는 링크는 그 언어의 **홈**으로 간다.
- 일본어(`/ja/`, 2026-11-30)는 앱 페이지·사용법·도움말과 골라 옮긴 블로그 글(`index.ja.md`)이 있다. 처리방침은 영어 단일.
  일본어 글은 `/google-keyword` 일본(`ja`·`2392`) 검색량으로 구성을 다시 짠다 - 영어 제목의 의도가 일본에선 0일 수 있다(box breathing vs 4-7-8 → 478呼吸法 4,400, 2026-12-01). 야후 재팬은 구글 엔진이라 GSC 색인 요청만 하면 된다. 화면 표시를 `annotate.py`로 그릴 때는 글꼴을 `ヒラギノ角ゴシック W6.ttc`로 바꿔 부른다.
  일본어 표기: 영문·숫자와 일본어 사이에 공백을 두지 않는다(「Androidで使えます」, App Store 일본어 문구와 같게). 앱 이름 안 공백·인라인 코드·`**?** を`처럼 굵게가 기호로 끝나는 곳은 예외(빼면 굵게가 깨진다). 앱 버튼 이름은 앱 xcstrings 의 ja 값 그대로(Where Is My Cursor 「マウスハロー」 등).
- 푸터는 신뢰 블록이다: 소개 한 줄(`footer_about`), 스토어에 낸 앱 수(apps.toml 에서 빌드 때 센다), App Store·Google Play 개발자 페이지(`params.toml`), 문의, 언어 링크. 클릭은 `footer_appstore`·`footer_googleplay` cta.
- **한국어로만 된 앱**도 `name` 은 영어, 한글은 `name_ko` 다. 영어 본문 끝에 "The app is in Korean." 한 줄(ja 는 「アプリは韓国語のみです。」)을 둔다(척척장기·포기하면 안돼). 술술낱말은 한국어 학습자용으로 en·ja·zh-Hans·vi 화면을 지원해 그 줄 대신 지원 언어를 적는다.
- 테마(라이트/다크) 토글은 헤더에 있으며 `data-theme` + `localStorage`로 유지. 미설정 시 `prefers-color-scheme` 따름.
- 앱 아이콘은 `.app-ico`에 CSS 테두리(`--rule`)로 박스 경계를 통일.
- **⚠️ JSON-LD 함정:** `<script type="application/ld+json">` 안에서 `{{ $dict | jsonify }}`만 쓰면 Go html/template이 `<script>` 컨텍스트로 보고 JSON 문자열을 **JS 문자열로 한 번 더 인코딩**해(`>"{\"@context\"...` 이중 이스케이프 → 구글이 파싱 못 함). 반드시 **`jsonify | safeJS`**로 끝낼 것. 현재 `app/list.html`의 SoftwareApplication 스키마가 이 패턴. 새 스키마 추가 시 동일 적용. (수정 커밋 3e4e61e)

### 설정 (`config/_default/`)

- `hugo.toml` — baseURL, `timeZone = "Asia/Seoul"`, 다국어 기본, `enableRobotsTXT = true`, `disableKinds = ["taxonomy","term","RSS"]` (RSS·태그·JSON 미생성)
- `languages.en.toml` / `languages.ko.toml` — 언어별 title·`description`(홈 h1)·`displayName`(언어 스위처) (`locale`/`label` 키 사용)
- `params.toml` — `supportEmail`과 푸터의 스토어 개발자 페이지(`appStoreDeveloper`·`googlePlayDeveloper`). **템플릿이 쓰는** 연락 주소의 유일한 출처다(푸터·앱 상세 문의·갤러리). 처리방침·오픈소스 **본문**(`content/apps/*/privacy-policy`, `*/open-source`, 14곳)에는 주소가 글로 적혀 있어 따로다 — 주소를 바꿀 때 `rg -l '<옛 주소>' content/`로 같이 바꾼다. 스토어 심사가 보는 처리방침의 연락처가 사이트와 어긋나면 안 된다. 지금 값은 `support@mongdaewon.com`이고, Cloudflare Email Routing 이 `mongdaewon@naver.com`으로 넘긴다(받기만 — 답장은 네이버 주소로 나간다). **Email Routing 을 끄거나 MX 레코드를 지우면 이 주소가 반송된다**
- `markup.toml` — goldmark(`unsafe = true`)
- **도메인·DNS·메일은 Cloudflare**(zone `cdd71e4a4f1dedc02e23fa66d052382e`). DNS 는 zone 범위 토큰 `CLOUDFLARE_DNS_TOKEN`(DNS Edit + Zone Read)으로 API 를 쓸 수 있다 — 이 토큰은 `/user/tokens/verify` 가 `1000 Invalid` 를 주는 게 정상이니 zone 엔드포인트로 확인한다. Email Routing·Registrar(갱신)는 이 토큰 권한 밖이라 대시보드에서 한다. 사이트용 A·AAAA·`www` CNAME 은 **DNS 전용(회색 구름)** 이어야 GitHub Pages 인증서가 갱신된다. Search Console 은 도메인 속성 `sc-domain:mongdaewon.com`(서비스 계정 소유자).
- `static/` — 정적 파일, 빌드 시 사이트 루트로 복사: `app-ads.txt`, 파비콘(`favicon.ico`, `favicon-*.png`, `apple-touch-icon.png`, `android-chrome-*.png`, `site.webmanifest` — favicon.io 패키지, head 링크는 baseof.html), `img/badges/`(스토어 배지), `img/tools/`(도구 아이콘), `googled24a750a4d1fac6e.html`(구글 서치콘솔 소유확인 — 지우면 인증이 풀린다)
- `data/apps.toml` / `data/tools.toml` — 앱·도구 메타 단일 출처(위 참조). 앱 `name`은 영어, 한국어 이름이 따로면 `name_ko`(ko 사이트에서 `partials/app.html`·`applist.html`이 바꿔 씀)

**목록 없는 폴더:** `content/help/`처럼 하위 페이지만 있고 목록 페이지가 없는 폴더에는 `_index.md`·`_index.ko.md`에 `build: {render: never, list: never}`를 둔다. 없으면 Hugo가 빈 섹션을 만들고 `found no layout file for "html" for kind "section"` 경고를 낸다. 하위 페이지와 sitemap에는 영향이 없다. 경고 확인은 `--quiet` 없이 한다(`--quiet`는 WARN도 숨긴다).

**경로(URL) 안정성:** 콘텐츠 슬러그/경로는 SEO·색인에 영향을 주므로 함부로 바꾸지 않는다.

## 규칙

- *.md 파일은 반드시 UTF-8 인코딩
- Front matter는 YAML 형식(`---` 구분자) 사용
- 한국어로 소통
- 콘텐츠(앱 설명 등)에 em대시(—/–) 사용 금지, 하이픈(-) 사용

## my-wiki 연동

작업 전 읽기:
- `wiki/mobile/landing-site.md` — 앱 출시 시 이 사이트에서 하는 일의 **순서**(처리방침 URL 선확보)와 앱 쪽이 준비해 올 payload

**이 파일이 구조·포맷의 진실이다.** landing-site는 디렉토리 구조·front matter·CSS 규칙을 복제하지 않고 여기로 넘긴다. 위키를 갱신할 때도 그것들을 옮겨 적지 말 것.

작업 완료 후: 앱 등록·출시 상태가 바뀐 경우에만 `/wiki-sync`. (등록 앱 목록은 `data/apps.toml`이 단일 출처라 위키에 표를 두지 않는다.)
