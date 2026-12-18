---
title: "JoinCut 사용법"
description: "JoinCut으로 할 수 있는 일을 하나씩: 영상 가운데 잘라내기, 원하는 구간만 남기기, 여러 영상 통째로 또는 부분만 합치기, 블랙박스 영상 합치기, 구간별로 따로 저장, GIF 만들기."
layout: "howto"
recipes:
  - id: cut-middle
    title: "영상 가운데 잘라내기"
    desc: "앞뒤는 남기고 가운데만 뺍니다."
    post: /blog/trim-video-iphone
  - id: keep-parts
    title: "원하는 구간만 남기기"
    desc: "영상 하나에서 여러 구간을 골라 그것만 잇습니다."
  - id: merge-whole
    title: "여러 영상을 통째로 하나로"
    desc: "고른 순서대로 이어 붙입니다."
    post: /blog/merge-videos-iphone-without-losing-quality
  - id: parts-from-several
    title: "여러 영상에서 부분만 골라 합치기"
    desc: "영상마다 한 부분씩 골라 한 편으로."
  - id: dashcam
    title: "블랙박스 영상 수십 개 순서대로 합치기"
    desc: "파일 앱에서 고르면 파일 이름순으로 줄을 섭니다."
  - id: mixed-formats
    title: "형식이 다른 영상 섞어 합치기"
    desc: "다른 영상만 변환하고 나머지는 원본 그대로."
  - id: save-separately
    title: "구간별로 따로 저장"
    desc: "영상 하나에서 여러 개로 나눠 저장합니다."
  - id: gif
    title: "영상을 GIF로"
    desc: "크기와 속도를 고르고 저장합니다."
    post: /blog/video-to-gif-iphone
  - id: mkv
    title: "MKV 영상 열고 합치기"
    desc: "다시 인코딩하지 않고 아이폰에서 봅니다."
    post: /blog/open-mkv-files-on-iphone
---

**JoinCut - 무손실 영상 합치기**는 영상을 다시 인코딩하지 않고 자르고 이어 붙여, 저장한 영상이 원본과 똑같습니다. 위에서 하고 싶은 일을 고르거나 아래 순서를 보세요.

## 영상 가운데 잘라내기 {#cut-middle}

1. **사진에서 선택**을 눌러 영상을 고릅니다.
2. 옆의 **자르기**(가위)를 누릅니다.
3. 남길 첫 부분에 노란 손잡이를 맞춥니다.
4. **구간 추가**를 누르고, 뺄 부분 뒤쪽에 손잡이를 맞춥니다.
5. 오른쪽 위 체크 표시를 누릅니다.
6. **하나로 합쳐 저장**을 누릅니다. 두 부분이 이어지고 가운데는 빠집니다.

<div class="shots">
<figure><img src="jc-choose-photos.ko.jpg" alt="JoinCut 시작 화면, 사진에서 선택에 빨간 1번 표시" width="600" height="623" loading="lazy"><figcaption>1. 사진에서 선택</figcaption></figure>
<figure><img src="jc-trim.ko.jpg" alt="영상 목록, 가위 모양 자르기 버튼에 빨간 2번 표시" width="600" height="623" loading="lazy"><figcaption>2. 자르기(가위)</figcaption></figure>
</div>

<div class="shots">
<figure><img src="jc-handles.ko.jpg" alt="자르기 화면, 첫 구간의 노란 손잡이에 빨간 3번 표시" width="600" height="623" loading="lazy"><figcaption>3. 노란 손잡이 끌기</figcaption></figure>
<figure><img src="jc-add-segment.ko.jpg" alt="자르기 화면, 구간 추가에 빨간 4번 표시와 2번 구간 박스" width="600" height="623" loading="lazy"><figcaption>4. 구간 추가, 2번 구간 맞추기</figcaption></figure>
</div>

<div class="shots">
<figure><img src="jc-done.ko.jpg" alt="자르기 화면, 오른쪽 위 체크 버튼에 빨간 5번 표시" width="600" height="623" loading="lazy"><figcaption>5. 체크 표시 누르기</figcaption></figure>
<figure><img src="jc-merge-cut.ko.jpg" alt="영상 목록, 하나로 합쳐 저장에 빨간 6번 표시" width="600" height="623" loading="lazy"><figcaption>6. 하나로 합쳐 저장</figcaption></figure>
</div>

앞이나 뒤만 자를 때는 사진 앱으로도 충분합니다.

## 원하는 구간만 남기기 {#keep-parts}

1. **사진에서 선택**으로 영상을 고르고 옆의 **자르기**(가위)를 누릅니다.
2. 노란 손잡이로 첫 구간을 정하고, 더 남길 구간마다 **구간 추가**를 한 번씩 누릅니다.
3. 체크 표시를 누르고 **하나로 합쳐 저장**을 누릅니다. 고른 구간이 순서대로 이어져 영상 하나가 됩니다.

<div class="shots one">
<figure><img src="jc-parts-3.ko.jpg" alt="자르기 화면, 구간 카드 세 장에 빨간 박스와 2번 표시" width="600" height="623" loading="lazy"><figcaption>2. 남길 곳마다 구간 하나</figcaption></figure>
</div>

- 구간 카드를 끌어 순서를 바꿉니다. 구간은 언제든 더하고 뺄 수 있습니다.
- 길이는 그대로 두고 구간을 통째로 옮기려면 미니맵에서 길게 누른 채 끕니다.
- 정확한 순간에서 잘라야 하면 띠를 확대합니다. 되돌리기와 다시 실행은 30단계까지 됩니다.
- 무료로는 영상 하나에 구간 2개까지 남깁니다. 더 많이 남기려면 JoinCut Plus가 필요합니다.

## 여러 영상을 통째로 하나로 {#merge-whole}

1. **사진에서 선택**을 눌러 이어 붙일 순서대로 영상을 고릅니다. 고르는 순서대로 번호가 붙습니다.
2. 순서를 바꾸려면 영상 옆의 줄 세 개(≡)를 꾹 눌러 끕니다.
3. 초록색 **재인코딩 없음 · 화질 그대로** 줄을 확인하고 **하나로 합쳐 저장**을 누릅니다.

<div class="shots">
<figure><img src="jc-reorder.ko.jpg" alt="영상 목록, 영상 옆 끌기 줄에 빨간 2번 표시" width="600" height="623" loading="lazy"><figcaption>2. 줄 세 개를 꾹 눌러 끌기</figcaption></figure>
<figure><img src="jc-merge-whole.ko.jpg" alt="영상 목록, 하나로 합쳐 저장에 빨간 3번 표시" width="600" height="623" loading="lazy"><figcaption>3. 하나로 합쳐 저장</figcaption></figure>
</div>

무료로는 영상 2개씩 합칩니다.

## 여러 영상에서 부분만 골라 합치기 {#parts-from-several}

1. **사진에서 선택**을 눌러 영상을 모두 고릅니다.
2. 영상마다 옆의 **자르기**를 눌러 쓸 부분만 남깁니다. 가위 아래 숫자가 남긴 구간 수입니다.
3. **하나로 합쳐 저장**을 누르면 남긴 부분만 목록 순서대로 이어집니다.

<div class="shots one">
<figure><img src="jc-trim-each.ko.jpg" alt="영상 두 개 목록, 두 자르기 버튼에 빨간 2번 표시" width="600" height="623" loading="lazy"><figcaption>2. 영상마다 자르기</figcaption></figure>
</div>

## 블랙박스 영상 수십 개 순서대로 합치기 {#dashcam}

1. 영상을 파일 앱으로 옮긴 뒤 **파일에서 선택**을 눌러 한 번 달린 영상을 모두 고릅니다.
2. 파일 앱에서 고른 영상은 파일 이름순으로 들어옵니다. 블랙박스 파일 이름은 녹화 시각으로 시작하므로 이미 찍은 순서대로 놓입니다. 아니라면 **정렬**(위아래 화살표)을 눌러 **이름**의 **가나다순**을 고릅니다.
3. **하나로 합쳐 저장**을 누릅니다.

<div class="shots">
<figure><img src="jc-choose-files.ko.jpg" alt="JoinCut 시작 화면, 파일에서 선택에 빨간 1번 표시" width="600" height="623" loading="lazy"><figcaption>1. 파일에서 선택</figcaption></figure>
<figure><img src="jc-sort.ko.jpg" alt="영상 목록, 정렬 버튼에 빨간 2번 표시" width="600" height="623" loading="lazy"><figcaption>2. 정렬</figcaption></figure>
</div>

사진 앱에서 고른 영상은 고른 순서 그대로입니다. **정렬**로 만든 날짜나 길이 순으로도 줄 세울 수 있습니다.

## 형식이 다른 영상 섞어 합치기 {#mixed-formats}

형식이 같은 영상끼리는 무손실로 이어집니다. 다른 영상이 섞이면 대개 그 영상만 가장 큰 영상에 맞춰 변환하고, 나머지는 원본 화질 그대로 둡니다.

변환할 영상에는 경고 표시가 붙고 버튼 위 줄에 몇 개를 변환해 맞추는지 나옵니다. 모두 원본 그대로 두고 싶으면 저장하기 전에 다른 영상을 빼면 됩니다.

<div class="shots one">
<figure><img src="jc-mixed.ko.jpg" alt="하나로 합쳐 저장 버튼 위 상태 줄에 빨간 박스" width="600" height="623" loading="lazy"><figcaption>버튼 위 줄에 변환되는 영상 수가 나옴</figcaption></figure>
</div>

## 구간별로 따로 저장 {#save-separately}

1. **자르기**와 **구간 추가**로 구간을 정하고 체크 표시를 누릅니다.
2. **하나로 합쳐 저장** 옆의 <strong>...</strong>를 누릅니다.
3. **구간별로 따로 저장**을 고릅니다. 구간마다 영상 하나로 저장됩니다.

<div class="shots">
<figure><img src="jc-more.ko.jpg" alt="영상 목록, 하나로 합쳐 저장 옆 ... 버튼에 빨간 2번 표시" width="600" height="623" loading="lazy"><figcaption>2. ... 누르기</figcaption></figure>
<figure><img src="jc-save-separately.ko.jpg" alt="열린 메뉴, 구간별로 따로 저장에 빨간 3번 표시" width="600" height="623" loading="lazy"><figcaption>3. 구간별로 따로 저장</figcaption></figure>
</div>

구간별로 따로 저장은 JoinCut Plus 기능입니다.

## 영상을 GIF로 {#gif}

1. **사진에서 선택**으로 영상을 고르고 **자르기**로 쓸 부분을 남깁니다.
2. **하나로 합쳐 저장** 옆의 <strong>...</strong>를 누르고 **GIF 내보내기**를 고릅니다.
3. 크기와 속도를 고르고 **GIF 저장**을 누릅니다.

<div class="shots">
<figure><img src="jc-export-gif.ko.jpg" alt="열린 메뉴, GIF 내보내기에 빨간 2번 표시" width="600" height="623" loading="lazy"><figcaption>2. GIF 내보내기</figcaption></figure>
<figure><img src="jc-gif-save.ko.jpg" alt="GIF 설정 화면, GIF 저장에 빨간 3번 표시" width="600" height="623" loading="lazy"><figcaption>3. GIF 저장</figcaption></figure>
</div>

무료로 만든 GIF에는 작은 워터마크가 붙습니다.

## MKV 영상 열고 합치기 {#mkv}

MP4·MOV뿐 아니라 MKV도 열립니다. 파일 앱에서 똑같이 고르면 되고, 다시 인코딩하지 않습니다.

조건이 있습니다. 영상이 H.264 또는 HEVC, 소리가 AAC·AC-3·E-AC-3·MP3여야 합니다. 여기서 벗어나는 파일은 아예 열지 않고, 무엇을 바꾸면 되는지 알려줍니다. 소리만 문제라면 영상은 그대로 두고 소리만 AAC로 바꾸면 됩니다. AVI는 지원하지 않습니다. 자세한 내용은 [아이폰에서 MKV 파일 재생하기](/ko/blog/open-mkv-files-on-iphone/)에 있습니다.

<div class="shots">
<figure><img src="jc-mkv.ko.jpg" alt="MKV 파일이 열린 영상 목록에 빨간 박스" width="600" height="623" loading="lazy"><figcaption>H.264 MKV는 그대로 열림</figcaption></figure>
<figure><img src="jc-mkv-refused.ko.jpg" alt="불러오지 못한 파일 시트, VP9 코덱과 H.264·HEVC 안내에 빨간 박스" width="600" height="623" loading="lazy"><figcaption>조건 밖 파일은 무엇을 바꿀지 알려 줌</figcaption></figure>
</div>

## 불러오기와 저장하기

사진 앱이나 파일 앱에서 영상을 고릅니다. Mac에서는 Finder, iPad에서는 파일 앱에서 끌어다 놓아도 됩니다.

다른 앱에서 바로 열 수도 있습니다. iPhone과 iPad에서는 파일 앱에서 영상을 공유하고 JoinCut을 고릅니다. 한 번에 하나씩 열립니다. Android에서는 영상을 하나 또는 여러 개 골라 JoinCut으로 공유합니다.

처음 저장할 때 사진 앱(Android는 갤러리)과 파일 중 어디에 저장할지 묻습니다. 파일을 고르면 저장할 때마다 폴더를 정합니다. 고른 곳은 기억해 두며, 저장 버튼 옆 **...** 메뉴에서 바꿀 수 있습니다. Mac에서는 늘 폴더를 직접 고릅니다.

## 무손실이 왜 중요한가

대부분의 편집 앱은 영상을 다시 인코딩해서 시간도 걸리고 화질도 떨어집니다. JoinCut은 원본 프레임을 건드리지 않고 고른 구간만 이어 붙이기 때문에, 저장한 영상이 원본과 똑같아 보이고 속도도 빠릅니다.

## 무료와 Plus

고른 구간을 무손실로 합쳐 저장하는 핵심 기능은 영원히 무료이고 광고도 없습니다.

무료로는 영상 하나에 구간 2개, 한 번에 영상 2개까지 합칠 수 있습니다.

JoinCut Plus는 두 제한을 모두 풀고, GIF 워터마크를 없애고, 선택한 구간을 따로따로 파일로 저장합니다. 1주 또는 1년 구독이나, 한 번 사면 계속 쓰는 평생 이용권 중에서 고릅니다. 구독은 App Store나 Google Play 계정 설정에서 언제든 해지할 수 있습니다.

## 알아두면 좋은 것

- iPhone, iPad, Apple 실리콘 Mac, Android에서 사용할 수 있습니다.
