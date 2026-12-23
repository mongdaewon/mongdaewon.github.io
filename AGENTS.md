# AGENTS.md

Mongdaewon 개발사의 Hugo 사이트 https://mongdaewon.com/ - 모바일·맥 앱, 웹 도구(itool.co.kr), 크롬 확장 소개와 블로그.
옛 `mongdaewon.github.io` 는 같은 경로로 301 된다(레포 이름은 그대로).

- **Hugo 0.163.2 extended**(`.github/workflows/deploy.yml` 에 고정). main push = 배포(GitHub Actions → Pages). 로컬 `hugo server`, 확인 빌드 `hugo --gc --minify`.
- 빌드에 네트워크가 필요하다(덱 catalog, 아래). 에이전트 sandbox 밖에서 빌드한다. 로컬 Hugo 가 CI 와 판이 다르면 GitHub 릴리스의 0.163.2 pkg 를 `/tmp` 에 풀어 쓴다.
- 문서·콘텐츠: UTF-8, front matter 는 YAML(`---`), 독자용 글에 엠대시·엔대시 금지(하이픈).
- **경로(URL)는 바꾸지 않는다** - 색인·앱 링크(유니버설 링크·App Links)가 깨진다.

## 다국어

en 은 루트, ko `/ko/`, ja `/ja/`(`defaultContentLanguageInSubdir = false`). 파일은 `index.md`·`index.ko.md`·`index.ja.md`(섹션은 `_index.*`). 언어 설정은 `config/_default/languages.*.toml`.

- 템플릿 화면 문구는 `i18n/<언어>.toml` 의 `T "키"` 로만 쓴다 - `eq .Lang "ko"` 분기를 새로 두지 않는다(언어를 더할 때 파일 하나로 끝나게). 언어를 더하면 `hugo --printI18nWarnings`. 예외: 한국 전용인 Jumpbar 갤러리·덱 페이지.
- 언어 링크는 `partials/langlinks.html` 하나가 헤더·푸터에 그린다(번역이 없으면 그 언어 홈). 짝이 있는 페이지는 baseof 가 `hreflang`(+ x-default=en)을 건다(canonicalHome 페이지는 뺀다).
- 한국어로만 된 앱도 `name` 은 영어, 한글은 `name_ko`. 영어 본문 끝에 "The app is in Korean."(ja 「アプリは韓国語のみです。」). 술술낱말은 대신 지원 언어를 적는다.
- 일본어: 영문·숫자와 일본어 사이 공백 없음(「Androidで使えます」). 예외는 앱 이름 안 공백·인라인 코드·`**?** を`처럼 굵게가 기호로 끝나는 곳. 버튼 이름은 앱 xcstrings 의 ja 값 그대로. 처리방침은 영어 단일.
- ko·ja 에서 `**…**` 가 기호(…·?·:·×·+)로 끝나고 바로 글자가 붙으면 굵게가 깨진다 - `<strong>` 으로 쓴다. 빌드 뒤 `rg -c '\*\*' public/<언어>/…` 로 본다.

## 앱 페이지 — `content/apps/<slug>/`

앱 메타(순서·이름·스토어 링크·`promo`·`comingsoon`)는 `data/apps.toml` 이 단일 출처이고 레이아웃이 slug 로 콘텐츠와 붙인다. 스토어 링크는 지역 없는 글로벌 형태(`https://apps.apple.com/app/id…`, Play `?id=…`).

구성: 아이콘·이름·`params.tagline`·배지 → 3줄 혜택(기능 나열 말고 사용자가 얻는 것) → 써 본 사람들 → 사용법 카드 → 그 앱 글 → 받기 → 문의·처리방침.

**새 앱**: 기존 번들을 통째로 복사한다(모바일 `joincut/`, 맥 단독 `whereismycursor/`). `_index.md`(+`.ko`·`.ja`, YAML, `type: app`, 목록 한 줄 `summary`, `params.tagline` 은 중첩, 본문 줄바꿈은 줄 끝 공백 2개) + `icon.png`(256×256) + `data/apps.toml` 항목 + 처리방침.

**처리방침** `privacy-policy/index.md`(영어 단일, `layout: "single"`):
- 늘 넣는다: Introduction / Information We Collect / Information We Do NOT Collect / Third-Party Services / Data Security / Children's Privacy / Your Rights / Changes to This Policy / Contact Us.
- `Advertising`·`In-App Purchases` 는 없어도 넣고 명시적으로 부정한다(스토어 설문과 대조된다).
- 기능에 따라: Photo Library Access(joincut) · Screen and Audio Recording(recnow) · Data Storage / Local Data(ivy-todo·whereismycursor).
- ⚠️ 실태와 문구가 어긋나면 심사에서 걸린다(Analytics 만 쓰면서 crash 수집 문구 금지).
- ⚠️ 처리방침 URL 은 스토어 제출 전에 확보한다: 페이지 → main push → `https://mongdaewon.com/apps/<slug>/privacy-policy/` 200 확인.

**사용법 = 레시피 허브** `how-to/`(`layouts/_default/howto.html`): 맨 위 「무엇을 하고 싶으세요?」 카드 격자. front matter `recipes`(`id`·`title`·`desc`·`post`).
- 카드 그림 `assets/recipes/<slug>/<id>.svg`(viewBox 240×100, 글자 없음, 인라인, 없으면 빌드 멈춤). 배경과 맞닿는 색은 클래스(`rcp-ln`·`rcp-fl`·`rcp-fg`·`rcp-bgf`·`rcp-on` …)로만 - 다크에서도 보이게. 영상 막대(#4f8cff)·빨간 표시 같은 강조색만 고정색. 그림만 보고 무슨 일인지 알게 그린다.
- `post` 는 영어 글이 없으면 빌드가 멈추고, 그 언어 번역이 없으면 카드가 같은 페이지 `## 제목 {#id}` 절로 간다 - **id 는 세 언어 본문에 같은 앵커로 둔다.** 클릭 `cta_click`(`recipe_post`·`recipe_step` + `cta_app`).
- 레시피는 앱으로 할 수 있는 일 전부, 블로그 글은 그중 검색량 있는 것만(`/google-keyword`).
- 할 일이 4개 미만인 앱은 허브 없이 둔다.
- **캡처 설명서**(JoinCut 시범): 절마다 단계 화면 + 빨간 박스·번호, 그림 번호 = 본문 단계 번호. `scripts/howto-shots/joincut.sh [en ko ja]`(sandbox 밖)가 앱을 빌드해 공용 시뮬레이터에서 데모 장면을 찍고 라벨·좌표 JSON 을 `build/howto-shots/` 에 남기면, `uv run scripts/howto-shots/joincut-figs.py` 가 앱 xcstrings 의 그 언어 라벨로 표시할 곳을 찾아 `jc-*.jpg`(`.ko`·`.ja`)를 그린다. 앱 화면이 바뀌면 둘을 다시 돌린다. 화살표가 다른 글자를 가로지르면 `NEAR`·`AX` 로 피한다. 다른 앱으로 넓힐지는 월간 웹 리뷰가 정한다.

**스토어 리뷰 칸**: `data/reviews.toml` 에 고른 리뷰가 3개 이상인 앱만 「써 본 사람들」(`partials/reviews.html`). 4~5점만, 원문 그대로, 작성자 이름 없이, 칭찬만 잘라 붙이지 않는다(비판이 섞이면 통째로 넣거나 뺀다). 원문 언어가 다르면 `text_<언어>` 번역을 크게. 평균 별점·개수·리뷰 JSON-LD 는 넣지 않는다(구글 자사 리뷰 정책). 후보는 `scripts/reviews.py [slug]`(toml 에 없는 id 만 찍는다. API 키가 이 맥에만 있어 sandbox 밖에서 돌려 받고 커밋 - 빌드 때 받지 않는다). Play API 는 최근 7일뿐이고, hub 는 0개와 실패를 못 갈라 「모름」으로 찍힌다(「리뷰 없음」이 아니다).

**동작 데모 GIF**(선택): 번들에 `demo-<lang>.gif` 를 두면 혜택 옆에 붙고, 언어가 맞는 파일이 없으면 안 나온다. 실기기 화면 기록 → `ffmpeg`(palettegen/paletteuse, fps 12, 128색) → `gifsicle -O3 --lossy=90`, 폭 540, 4초, 650~800KB. 끝에 스크롤이 들어가면 용량이 두 배가 되니 화면이 멎는 곳에서 끊는다.

**홍보 영상**(선택, GIF 보다 우선): R2 `mongdaewon-cdn/promo/<slug>-<언어>.mp4` 에 두고 `apps.toml` `promo` 에 `https://cdn.mongdaewon.com/promo/…` 전체 URL. 언어 공용, 9:16 가정, 혜택 글 왼쪽(모바일은 이름 줄 아래). 레포·루트 경로에 넣지 않는다(git 에 영원히 남고, 루트 Worker 는 Pages 인증서 갱신을 깬다).
- 인코딩 `ffmpeg -i in.mp4 -c:v libx264 -preset slow -crf 26 -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart out.mp4`
- 올리기(sandbox 밖) `npx wrangler r2 object put mongdaewon-cdn/promo/<파일> --file <파일> --content-type video/mp4 --cache-control 'public, max-age=86400' --remote` - 덮어쓰면 하루까지 옛 영상이 보인다.
- 소리 켜기는 `cta_click` `promo_sound`(페이지당 한 번). 자동재생이라 R2 요청 수·페이지뷰로는 시청을 못 가른다.

## 블로그 — `content/blog/<slug>/index.md`

영어로 먼저 내고 골라서 현지화한다. 글 하나 = leaf bundle, 스크린샷도 번들에.

- front matter `title`·`description`·`date` 필수(`date` 가 없으면 빌드가 멈춘다). 한국 시간 기준이라 오늘 날짜 글은 바로 나가고 미래 날짜는 그날까지 빠진다. `layout` 은 쓰지 않는다.
- `app: <slug>` 를 넣으면 글 끝에 앱 카드와 같은 앱 다른 글이 붙는다(목적이 설치인 글). 슬러그가 틀리면 빌드가 멈춘다. 글 위에는 앱 줄을 두지 않는다.
- **글만 있는 글은 내지 않는다.** 앱 화면을 데모 장면으로 찍어 JPG(긴 변 1000)로 넣고 `<div class="shots">` 에 두 장(한 장이면 `shots one`). 그림을 누르면 전체 화면으로 크게 보고 좌우로 넘긴다(`baseof` 의 `dialog.zoom`, `cta_click` `shot_zoom`·`shot_swipe` 페이지당 한 번씩). 비교 글은 같은 입력 파일로 두 앱을 찍고, 표(✓·✗)로, 구조 차이는 `.lanes` 도식.
- **사용법 글은 보고 그대로 따라 하게**: 단계마다 화면 한 장, 누를 곳을 빨간 박스 + 번호(+ 짧은 말풍선)로, 번호 = 본문 단계 번호, 본문에는 화면의 버튼 이름 그대로. 완성 화면은 표시 없이. 끌기·길게 누르기는 짧은 GIF. 표시는 `~/.agents/skills/hand-diagram/annotate.py`, 좌표는 `axe describe-ui` frame(pt, 캡처는 3배). 누를 곳 주변 세로 400pt 만 잘라 폭 600 으로(전체 화면이면 폰에서 말풍선이 안 읽힌다). 버튼 이름은 `figcaption` 에도.
- 검색 의도 하나 = 글 하나. 같은 의도의 키워드는 기존 글이 맡고, 반대로 한 글이 모든 키워드를 잡으려 하거나 분량을 일부러 늘리지 않는다. 첫 1~2문장이 제목의 질문에 바로 답한다. 제목·소제목은 자동완성에 실제로 나오는 질문. FAQ 는 자동완성에 나오고 앱 레포로 확인한 것만.
- 같은 앱·옆 질문 글끼리 본문에서 링크한다(새 글에서 2개 안팎, 옆 글에서 1개 이상).
- ⚠️ 앱 기능은 앱 레포(`app-listing.md`·`AGENTS.md`)와 대조하고 없는 사양은 지어내지 않는다 - how-to 는 앱 릴리스보다 늦어 낡아 있을 수 있다(보이면 같이 고친다). 가격·무료 한도는 앱 `PurchaseManager` 상수로 보고 `rg -n -i 'plus|free|lifetime' content/blog content/apps/<slug>` 로 다른 글도 맞춘다.
- **한국어판**은 네이버 블로그 발행 글(`marketing/channels/blog.naver.com.*/발행한 글`)과 주제가 안 겹치고 `/google-keyword` 한국어(ko·2410)에 수요가 있을 때만. 겹치는 글은 구글에서 서로 경쟁한다. 직역 말고 제목·소제목·FAQ 를 한국어 검색어로, 한국 사정에 맞게, 앱 화면은 한국어로, 존댓말. 네이버 글 문장을 옮기지 않는다. 화면 파일은 `이름.ko.jpg`.
- **일본어판**은 `/google-keyword` 일본(ja·2392)으로 구성을 다시 짠다(영어 의도가 일본에선 0일 수 있다). annotate 글꼴은 `ヒラギノ角ゴシック W6.ttc`.
- 성과는 GA4: 페이지뷰 `page_location`, 설치 클릭 `cta_click`(`store_ios`·`store_android` + `cta_app`). 블로그로 들어가는 클릭은 `nav_blog` + `home_blog`(2026-10-02 전 `nav_blog` 와 비교할 땐 둘을 더한다).
- RSS 는 꺼져 있다(`disableKinds`). 열려면 블로그 섹션에만 `outputs` 를 준다.

**월·수·금 자동 초안**: Paseo 일정 「mongdaewon 블로그 초안」(월수금 7시)이 `scripts/daily-post.sh --prompt`(sandbox 밖) → 지시대로 worktree `../mongdaewon-daily` 의 `post/<날짜>` 브랜치에 TODO 「블로그 새 글」의 오늘 이하 가장 이른 항목을 써서 커밋 → `--post` 가 mint 보고함에 쓴다(세션은 보관된다). push 는 하지 않는다. 동작·다시 돌리기(`--force`)는 스크립트 머리 주석.
- **배포는 사람이** mint 결재함(또는 이 레포 세션)에서 「배포」로. mint 가 새 세션을 띄워 맡긴다: 그 브랜치를 main 에 머지 → 그 글의 TODO 항목을 main 에서 지움 → push. 초안은 TODO 를 건드리지 않는다(안 머지된 초안 둘이 같은 줄을 지워 충돌한다). 안 머지된 `post/*` 가 여럿이면 다 보여 주고 묻는다.
- 색인이 병목이라 월수금으로 줄여 두었다. GSC 「노출 있고 클릭 0」 글감은 `scripts/gsc-zero-click.sh`.
- 색인 요청은 `gsc-index.mjs --enqueue <url>` 로 공용 대기열에 넣는다(`/index-request`).

## 기타 콘텐츠

**Jumpbar 키워드 갤러리** `data/jumpbar-gallery.toml` → `/apps/jumpbar/gallery/`. `＋` 는 `mdjumpbar://add?k=&n=&u=` 로 앱 추가 폼을 채운다.
- 필드 `keyword`·`name`(+`name_ko`)·`url`(검색어 자리 `{query}`)·`locale`. 설명 필드는 두지 않는다. 파일 순서가 페이지 순서(카테고리 주석으로 묶는다).
- 행은 키워드 - 이름 - 호스트(그 사이트 링크) - ＋. 테두리·primary 색은 ＋ 에만. 좁으면 호스트가 줄고 이름은 안 줄인다.
- 키워드는 파일 안에서, 그리고 앱 기본 키워드(`Shared/Presets.swift`, 지역별 `rk` `kl` `lb` `fk` `ch` 포함)와 겹치면 안 된다. 한국 사이트는 한글 초성, 나머지는 영문 2글자.
- ⚠️ 주소는 그 사이트에서 실제로 두 단어를 검색해 확인한다. curl 이 403·캡차면 자동화 차단이지 주소 오류가 아니다 - 브라우저로 보거나 검색 폼 `action` 을 읽는다. `#` 뒤에 검색어가 붙는 사이트는 넣지 않는다.

**포기하면 안돼 덱 마켓** `/ko/apps/cantquit/decks/`: 레포에 페이지가 없다. `content/apps/cantquit/decks/_content.ko.gotmpl` 이 빌드 때 `https://cdn.mongdaewon.com/cantquit/catalog.json` 을 받아 덱마다 한 쪽(`type: deck` → `layouts/deck/`). 못 받으면 빌드가 멈춘다(조용히 사라지는 것보다 낫다).
- 카드·표지·칩은 앱 마켓 그리드(ios-cantquit `GalleryView.swift`), 상세는 `CardSetDetailSheet.swift` 를 따른다 - 사이트 토큰 규칙의 예외. 색은 `--cq` #2a6bd8(앱 #3b82f5 는 흰 글자 대비 부족). 분류 색·배추 포즈 식·칩 순서를 앱에서 바꾸면 `site.css` 와 `_content.ko.gotmpl` 도 고친다. 배추 SVG `static/img/cantquit/`.
- 상세 끝 QR(데스크톱만)은 Hugo `images.QR`. "받기 전 → 외운 뒤" 줄만 `data/cantquit-decks.toml`(근거 있는 덱만, 숫자를 지어내지 않는다). 검색 설명은 catalog `description`. catalog 가 한국어뿐이라 ko 에만 있다.
- 덱을 고치려면 `mobile/cantquit-decks` catalog 를 CDN 에 올리고 이 사이트를 다시 배포한다(push 또는 workflow_dispatch).
- 덱 상세 주소는 앱이 받는다(iOS `static/.well-known/apple-app-site-association`, Android `assetlinks.json` 은 Play **앱 서명 키** SHA-256). AASA 는 Pages 가 `application/octet-stream` 으로 내보내도 Apple CDN 이 받아 간다 - 헤더를 고치려 하지 않는다. 같은 도메인 링크는 앱을 안 열어 상세에 스마트 배너(front matter `smartBanner`).

**웹 도구·크롬 확장** `data/tools.toml` → 홈 「Tools」(`#tools`, 헤더 Tools 탭이 여기로). base 필드는 영어, `_<언어>` 가 그 언어 덮어쓰기(`url_ko` 포함). 아이콘 `static/img/tools/<slug>.png`. 확장 문구는 확장 레포 `public/_locales/{en,ko}/messages.json`(`extDesc`)를 그대로, 아이콘은 `public/icons/icon128.png`.
- 확장 처리방침은 `_index.md` 없이 `content/apps/<slug>/privacy-policy/` 만 두고 `apps.toml` 에는 등록하지 않는다(등록하면 앱 목록에 뜬다, 예: itool-mouser). 앱 절에 더해 `Website Access`(넓은 권한이 왜 필요하고 무엇을 안 하는지), 외부 통신이 있으면 그 절.

**목록 없는 폴더**(`content/help/` 등)는 `_index.*` 에 `build: {render: never, list: never}`. 없으면 `found no layout file … section` 경고(경고는 `--quiet` 없이 본다).

## 레이아웃·스타일

템플릿은 `layouts/`(뼈대 `_default/baseof.html`, 공용 조각 `partials/`), 스타일은 `assets/css/site.css` 한 파일(토큰 → 기본 → 구성 요소). 프레임워크·테마를 다시 들이지 않는다(pico 기본값이 자체 스케일과 싸워 걷어냈다).

- 글꼴 Pretendard Variable(`--font`). 글자 크기는 `--fs-sm`(14) `--fs-base`(16) `--fs-lg`(18) `--fs-xl`(20) `--fs-2xl`(24) 다섯 단계만, 웨이트 400·700, 루트 16px 고정. 예외는 인라인 `code`(.875em).
- 간격 4px 배수, radius 는 `--r`(8px) 하나. 예외: 앱 아이콘(크기의 약 22%), 데모 GIF(20px), 갤러리 ＋(999px), 덱 화면.
- 색은 토큰만. 라이트·다크는 토큰 블록에서만 갈린다(`data-theme` 가 이기고 없으면 OS). 다크 블록이 두 번 있는 건 의도다 - `light-dark()` 는 iOS 17.5+ 라 못 쓴다. 크게 보기 바탕 검정만 예외.
- 폭: 헤더·본문·푸터 70rem, 홈(과 `/apps/`)만 `main.wide` 두 칸, 나머지는 46rem 왼쪽 정렬, 블로그 본문 42.5rem.
- 목록 행 구분선은 `--rule`. 앱 아이콘은 `.app-ico` 테두리로 통일.
- canonical 은 baseof 가 만든다. `canonicalHome: true`(`content/apps/_index.*`)는 홈을 가리킨다.
- 푸터 = 신뢰 블록(소개·스토어에 낸 앱 수·개발자 페이지·문의·언어). 클릭 `footer_appstore`·`footer_googleplay`.
- 목록 거르기(`partials/filter.html`)·플랫폼 칩(`hub.html`)의 JS 는 baseof. 칩은 `data-plat` 있는 행(앱)만 거른다. `cta_click` `list_filter`·`app_plat_*`.
- ⚠️ JSON-LD 는 `{{ $dict | jsonify | safeJS }}` 로 끝낸다 - `jsonify` 만 쓰면 html/template 이 한 번 더 이스케이프해 구글이 못 읽는다(`app/list.html` 이 그 꼴).

**⚠️ 스토어 배지**: 어디서든 App Store → Mac App Store → Google Play 순서, 있는 것만. 순서는 `partials/storebadges.html` 하나가 강제하니 배지를 새로 그리는 곳은 이 파셜을 쓴다(손으로 나열 금지).
- 설치를 정하는 자리에만 둔다: 앱 상세·사용법(아이콘 줄 + 끝 `.dl-foot`, `partials/dlfoot.html`), 블로그 글 끝 앱 카드. 홈·앱 목록 행에는 배지도 플랫폼 글자도 두지 않는다(앱 이름보다 먼저 보인다). 새 배지 자리는 `.dl-row`, 폭 `--dl-col`.
- 배지 이미지는 테두리·여백 없는 검은 사각형이고 라운드·테두리·간격은 CSS 가 맡는다(다크는 테두리를 밝게).

## 설정·운영

- `config/_default/hugo.toml`(`timeZone = "Asia/Seoul"`, `enableRobotsTXT`, `disableKinds = ["taxonomy","term","RSS"]`), `markup.toml`(goldmark `unsafe = true`).
- `params.toml` 의 `supportEmail`(support@mongdaewon.com)이 템플릿의 유일한 연락 주소다. 처리방침·오픈소스 본문에는 글로 적혀 있어 주소를 바꾸면 `rg -l '<옛 주소>' content/` 로 같이 바꾼다(심사가 보는 연락처가 어긋나면 안 된다). 이 주소는 Cloudflare Email Routing 이 mongdaewon@naver.com 으로 넘긴다(받기만 - 답장은 네이버 주소로 나간다) - **Email Routing 을 끄거나 MX 를 지우면 반송된다.**
- 도메인·DNS·메일은 Cloudflare(zone `cdd71e4a4f1dedc02e23fa66d052382e`). DNS 는 `CLOUDFLARE_DNS_TOKEN`(zone 범위라 `/user/tokens/verify` 는 1000 Invalid 가 정상, zone 엔드포인트로 확인). Email Routing·갱신은 대시보드. 사이트용 A·AAAA·`www` CNAME 은 **DNS 전용(회색 구름)** 이어야 Pages 인증서가 갱신된다.
- Search Console 은 `sc-domain:mongdaewon.com`. `static/googled24a750a4d1fac6e.html` 을 지우면 소유 확인이 풀린다.
- `static/` 의 `app-ads.txt`·파비콘(baseof head)·`img/badges/`·`img/tools/` 는 그대로 루트로 나간다.

## my-wiki 연동

작업 전 읽기: `wiki/mobile/landing-site.md` - 앱 출시 때 이 사이트에서 하는 일의 순서(처리방침 URL 선확보)와 앱 쪽이 준비해 올 것.
구조·포맷의 진실은 이 파일이다. 위키에 옮겨 적지 않는다. 앱 등록·출시 상태가 바뀐 경우에만 `/wiki-sync`.
