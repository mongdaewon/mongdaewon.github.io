# TODO

## 사용법 레시피 허브 + 앱 페이지 리뷰 (2026-12-18 사용자)
키워드 글만 내지 말고, 앱으로 할 수 있는 일(레시피)을 사용법 페이지 목록으로 두고 검색량 있는 것만 블로그 글로.
시안 3(도식 썸네일)·5(리뷰) 확정. JoinCut 으로 틀을 굳힌 뒤 다른 앱에 복사.
- [x] JoinCut 사용법 페이지를 레시피 허브로 (en·ko·ja)
      front matter `recipes`(id·제목·설명·post) → howto 레이아웃이 도식 썸네일 카드로 그림. 글이 그 언어에 없으면 페이지 안 절로.
- [x] 레시피 도식 SVG 9장 (`assets/recipes/joincut/`, 글자 없이)
- [x] 앱 페이지 스토어 리뷰 칸 + 리뷰 받아 오는 스크립트
      `data/reviews.toml`(고른 4~5점, 번역 포함) + `scripts/reviews.py`(ASC·Play·hub 로 새 리뷰 후보 출력). 4~5점 3개 이상인 앱만.
- [x] 빌드·화면(데스크톱·폰 폭, 라이트·다크) 확인
- [x] 나머지 앱 허브 (2026-12-18 사용자 "할 수 있는 건 다", 브랜치 feat/recipe-hubs)
      할 일 4개 미만인 앱은 허브 없이 둔다. 앱마다 en·ko·ja, 버튼 이름은 앱 문자열 그대로, 도식은 assets/recipes/<slug>/.
  - [x] 새 사용법 페이지: JoinEdit(사진으로 영상 1,600) · JoinPhoto(나란히 880) · JoinPDF · JoinSound
  - [x] 있던 사용법을 허브로: AudioJoin · RecNow · Where Is My Cursor · WidPass · Ivy To Do · Deep Breath · Jumpbar
  - [x] 빌드(0.163.2)·화면 확인 · 코드/UI 리뷰 반영
- [ ] 배속 글 머지되면 JoinEdit 허브 speed 카드에 글 연결
      `content/apps/joinedit/how-to/index.md` recipes 의 speed 에 `post: /blog/speed-up-video-iphone` (글이 main 에 없으면 빌드가 멈춘다).

## 블로그 새 글 (하루 1개, 2026-11-17 우버서제스트 미국 검색량)
글 하나 = 그날 키워드로 `/google-keyword` 재확인 → 앱 레포 기능·스크린샷 대조 → 발행·색인·월간 리뷰 기준선.
- [ ] 아이폰 영상 배속 글 쓰기 (speed-up-video-iphone, JoinEdit) @12/18
      how to speed up a video on iphone 18100 · sd 32 (12/16 우버서제스트 미국). 소제목 후보: part of a video · without changing pitch · photos / camera roll. slow down(8100)은 한 문장만, 따로 쓸 글감.
      앱: 클립 누름 → Speed, 0.5~4×, 소리 높낮이 유지, 일부만은 Split 뒤 그 조각에. 무료는 배속한 결과 길이로 1분까지. Android 도 같다.
      사진 앱은 Apple 문서(support.apple.com/104968)에 "30fps 넘게 찍은 영상을 느리게"만 있다 - 빠르게 된다는 글도 있으니 시뮬레이터로 보고 쓴다. iMovie 최대 배속은 공식 수치를 못 찾았다.
      캡처는 ios-joinedit 의 번역 수정(`fix/missing-translations`)이 든 빌드로. 출시판(20261130.1.0)은 속도 시트 일부가 한국어로 나오니 그 수정이 출시됐는지 보고에 적는다.
- [ ] 경쟁 앱 비교 글 후보 고르기 @12/1
      앱마다 스토어 상위 경쟁 앱을 받아 보고, 우리가 확연히 나은 점(무손실·무료 범위·업로드 없음·광고 없음 등)이 앱 레포로 확인되는 것만 남긴다.
      `<경쟁앱> alternative`·`<경쟁앱> vs`·`best <분류> app` 을 /google-keyword 로 재고 의도가 기존 글과 겹치면 기존 글 표에 넣는다.

## 한국어 블로그 시험 3편 (2026-11-24 시작)
규칙은 AGENTS §블로그. 우버서제스트 한국 검색량·난이도, 기준선 0.
- [ ] 한국어 3편 4주 결과 보고 계속할지 정하기 @12/24
      GSC `/ko/blog/` 노출·클릭, cta_click. 네이버 글과 같은 검색어에서 겹치는지도 본다.

## 일본어 사이트 추가 (2026-11-30 사용자)
순서 ja → zh-Hans → es (9/1~11/28 매출·설치로 정함, 2026-11-30).
- 일본: 설치 7.8%·매출 10.7%(68건). 구글이 주류라 사이트로 받을 수 있어 첫째.
- 중국 본토: 설치 10.3%·매출 12.8%(72건)로 일본과 오차 안. 구글이 막혀 검색 유입이 약해 둘째.
- 스페인어권: 설치 11~12%지만 매출 5.8%(결제 효율 0.5)라 셋째.
일본·중국 매출과 설치는 거의 JoinCut 하나 - 사이트 전체가 아니라 JoinCut 부터 옮긴다.
일본어 블로그(11/30 우버서제스트 일본, loc 2392). 직역 말고 제목·소제목을 아래 검색어로, 앱 화면은 일본어로 다시 찍는다. 세션에서 직접 만든다(자동 초안은 영어만).
- [ ] 일본어: 아이폰 영상 자르기 (trim-video-iphone) @12/1
      動画 切り取り iphone 1000 · 動画 トリミング iphone 880 · iphone 動画 カット 480
- [ ] 일본어: PDF 용량 줄이기 (compress-pdf-iphone) @12/2
      pdf 圧縮 iphone 1300
- [ ] 일본어: 음성 메모 자르기 (trim-voice-memo-iphone) @12/3
      ボイスメモ 編集 880 · ボイスメモ トリミング 320
- [ ] 일본어: 영상에서 소리 추출 (extract-audio-from-video-iphone) @12/4
      動画 音声 抽出 iphone 480 (動画から音声を抽出 8100 은 PC·온라인 섞임)
- [ ] 일본어: 음성 메모 MP3 변환 (convert-voice-memo-to-mp3-iphone) @12/5
      ボイスメモ mp3 変換 480 · ボイスメモ mp3 320
- [ ] 일본어: 아이비 리 방법 (ivy-lee-method-six-tasks-a-day) @12/6
      アイビーリーメソッド 320
- [ ] 일본어: 박스 호흡 (box-breathing-app) @12/7
      ボックス呼吸法 590 · sd 21, ボックスブリージング 390, ボックス呼吸 210(12/1 우버서제스트 일본). 478 글의 비교 표와 안 겹치게, 화면은 일본어로.

## 포기하면 안돼 덱 마켓 웹 페이지
구조·규칙은 AGENTS §포기하면 안돼 덱 마켓.
- [ ] 👤 아이폰 카메라로 덱 QR 찍어 앱 덱 상세 열림 확인
      링크 처리는 확인됨(11/10 iOS 출시판 devicectl, Android Play판 adb 둘 다 덱 상세). 남은 건 카메라·사파리 배너 [열기]·메시지 링크 경로. 11/10 QR 이 홈으로만 열렸다(디버그판도 깔려 있었다)

## 도메인 전환 후속 (mongdaewon.com, 2026-10-01)
- [ ] 옛 github.io GSC 속성 정리 @4/1
      2027-04 이후(주소 변경 180일). **그 전엔 지우지 않는다.**
