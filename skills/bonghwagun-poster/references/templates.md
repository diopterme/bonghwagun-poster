# 포스터 틀 4가지와 HTML 뼈대

모든 틀의 공통 배치:
- 위쪽 ¼~⅓: 제목·날짜·장소를 한 덩어리로
- 가운데: 큰 그림(캐릭터·사진) 1장
- 맨 아래: 얇은 흰 띠에 군 마크·주최 로고를 한 줄로

칸(구역)은 `grid-template-areas`로 이름을 붙여 나눈다. 칸 높이는 A4(297mm) 기준의 출발점이다. 제목이 두 줄이 되는 등 내용이 넘치면 칸 높이를 바꿔도 된다(합이 297mm를 넘지 않게). 맨 아래 띠는 항상 흰색 또는 밝은 단색.

가운데 칸은 `minmax(0, 1fr)`로 둔다. 그냥 `1fr`이면 내용이 넘칠 때 칸이 늘어나 맨 아래 띠(군 마크)를 종이 밖으로 밀어내고, 종이 밖은 보이지 않아 아무도 모르게 된다.

## 공통 뼈대

```html
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>행사 이름</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<style>
  @page { size: A4; margin: 0; }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body { background: #e9ecef; }
  body { font-family: "Pretendard", "Malgun Gothic", "Apple SD Gothic Neo", sans-serif; color: #1b2a41;
         word-break: keep-all; }   /* 한글 낱말 중간에서 줄을 바꾸지 않는다 ('아카데/미' 방지) */
  .poster {
    width: 210mm; height: 297mm; margin: 10mm auto; background: #fff;
    position: relative; overflow: hidden; display: grid;
    -webkit-print-color-adjust: exact; print-color-adjust: exact;
  }
  @media print { html, body { background: #fff; } .poster { margin: 0; } }
  .footer { grid-area: footer; background: #fff; display: flex; align-items: center;
            justify-content: space-between; gap: 6mm; padding: 0 12mm;
            position: relative; z-index: 1; }   /* 꾸밈 그림이 군 마크를 덮지 않게 띠를 맨 위로 */
  .footer img { height: 10mm; }
  .corner { position: absolute; left: 12mm; top: 8mm; height: 8mm; }   /* 군 슬로건을 넣을 때만 */
  /* 여기에 고른 틀의 칸 나누기를 넣는다 */
</style>
</head>
<body>
<div class="poster">
  <!-- 군 슬로건은 분위기를 보고 넣거나 뺀다. 자리는 위 모서리가 기본, 맨 아래 띠 등 어울리는 곳이면 옮겨도 됨 -->
  <img class="corner" src="assets/common/slogan-1line.svg" alt="군 슬로건">
  <!-- 칸마다 grid-area 이름을 붙인 section -->
  <footer class="footer">
    <img src="assets/common/mark-horizontal.svg" alt="봉화군">
    <!-- 주최·주관 로고가 있으면 이 줄에 함께 (3~5개) -->
  </footer>
</div>
</body>
</html>
```

- 크기가 A4가 아니면 `@page size`와 `.poster`의 너비·높이를 함께 바꾸고, 칸 높이와 글자 크기를 비율대로 바꾼다. SNS·누리집용은 너비 210mm로 두고 높이만 바꾼다: 정사각형 210×210mm, 세로 4:5는 210×263mm.
- 그림 `<img>`에는 `height`나 `width` 중 하나만 정한다(비율 유지). `object-fit: fill`은 쓰지 않는다.
- 글씨체 링크는 지우지 않는다(인터넷이 안 되면 맑은 고딕으로 바뀜).

## 1번 그림 주인공형 (기본 틀)

언제: 축제·계절 행사·농산물. 글이 적고 캐릭터나 그림이 주인공일 때.
비율: 제목 25% · 그림 63% · 로고 띠 6%

```css
.poster { grid-template-rows: 78mm minmax(0, 1fr) 20mm; grid-template-areas: "head" "art" "footer"; }
.head { grid-area: head; padding: 14mm 12mm 0; text-align: center; }
.art  { grid-area: art; display: flex; align-items: center; justify-content: center; padding: 0 12mm; }
.art img { max-height: 160mm; max-width: 100%; }
```

프로그램·장소가 있으면 그림 옆(2단)이나 아래에 짧은 목록으로 둔다.

## 2번 사진형

언제: 관광지·특산물·체험. 좋은 실제 사진이 있을 때.
비율: 사진 48% · 제목 16% · 안내 23% · 로고 띠 7%

```css
.poster { grid-template-rows: 142mm 52mm minmax(0, 1fr) 20mm; grid-template-areas: "photo" "head" "info" "footer"; }
.photo { grid-area: photo; position: relative; overflow: hidden; }
.photo img { width: 100%; height: 100%; object-fit: cover; }   /* 사진은 잘라 채워도 됨. 마크·캐릭터는 안 됨 */
.head { grid-area: head; padding: 6mm 12mm 0; }
.info { grid-area: info; padding: 3mm 12mm 0; display: grid; grid-template-columns: 1fr 1fr; gap: 3mm; align-content: start; }
```

```html
<section class="photo"><img src="사진.jpg" data-print="210x142" data-focus="50% 30%" style="object-position: 50% 30%" alt=""></section>
```

사진 출처는 사진 칸 구석에 작게(10pt) 적는다. 군 마크를 사진 위에 올리지 않는다.

## 3번 안내형

언제: 모집·교육·프로그램 안내. 알릴 항목이 6개보다 많을 때. 받은 항목은 모두 넣는다.
비율: 큰 첫 문구 26% · 제목·날짜 9% · 안내 2단 37% · 신청·문의 12% · 로고 띠 8%
(큰 첫 문구 예: '썰매 타러 봉화 가자!' — 사람을 부르는 짧은 말. 마땅한 말이 없으면 행사 이름을 이 칸에 크게 쓰고, '제목·날짜' 칸에는 날짜·장소를 쓴다. 이 틀에서는 큰 첫 문구가 60~100pt이고, 따로 쓰는 행사 이름은 그보다 작아도 된다)

```css
.poster { grid-template-rows: 76mm 28mm minmax(0, 1fr) 36mm 22mm; grid-template-areas: "hook" "head" "info" "apply" "footer"; }
.hook  { grid-area: hook; padding: 12mm 12mm 0; }
.head  { grid-area: head; padding: 0 12mm; display: flex; align-items: center; gap: 6mm; }
.info  { grid-area: info; padding: 4mm 12mm; display: grid; grid-template-columns: 1fr 1fr; gap: 4mm 6mm; align-content: start; }
.apply { grid-area: apply; padding: 0 12mm; display: flex; align-items: center; justify-content: space-between; }
```

안내 항목은 '굵은 소제목 + 설명 1~2줄'로 쓴다. 캐릭터는 첫 문구 칸 오른쪽이나 신청·문의 칸에 작게 둔다.

## 4번 원형 틀형

언제: 큰 사진 없이 기념일·계절 분위기를 낼 때.
비율: 꾸밈 10% · 큰 원(제목·날짜) 60% · 캐릭터 20% · 로고 띠 6%

```css
.poster { grid-template-rows: 30mm 178mm minmax(0, 1fr) 20mm; grid-template-areas: "deco" "circle" "chars" "footer"; }
.deco   { grid-area: deco; }   /* 분위기에 맞는 장식(눈송이·잎·사과 등)을 SVG로 그려 넣는 곳 */
.circle { grid-area: circle; display: flex; align-items: center; justify-content: center; }
.circle .ring { width: 170mm; height: 170mm; border-radius: 50%; background: #fff;
                display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; padding: 18mm; }
.chars  { grid-area: chars; display: flex; align-items: flex-end; justify-content: space-between; padding: 0 12mm; }
.chars img { height: 52mm; }
```

배경은 행사 분위기에 맞는 단색이나 은은한 무늬로 칠하고, 큰 원은 흰색으로 둔다.
