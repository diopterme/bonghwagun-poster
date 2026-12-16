# 봉화군 포스터 도우미

Claude에게 행사 내용을 알려 주면 봉화군 마크가 들어간 A4 포스터를 만들어 줍니다.

<img src="docs/images/예시_포스터.jpg" alt="도우미로 만든 포스터 예시" width="300">

군 마크, 슬로건, 캐릭터(솔봉이, 솔향이, 봉숭이)는 원본 그림을 그대로 씁니다. 날짜와 전화번호도 알려 준 그대로 들어갑니다.

## 들어 있는 그림

Claude가 행사 주제를 보고 알아서 고릅니다. 원하는 캐릭터가 있으면 "봉숭이로 해 줘"처럼 말하면 됩니다.

| 그림 | 이름 | 이럴 때 씁니다 |
|---|---|---|
| <img src="skills/bonghwagun-poster/assets/characters/solbong.svg" height="70"> | 솔봉이 (송이버섯) | 송이, 농산물, 축제, 친근한 안내 |
| <img src="skills/bonghwagun-poster/assets/characters/solhyang.svg" height="70"> | 솔향이 (소나무) | 소나무, 관광, 축제, 친근한 안내 |
| <img src="skills/bonghwagun-poster/assets/characters/solbong-solhyang.svg" height="70"> | 솔봉이와 솔향이 | 봉화군 대표 캐릭터가 필요할 때 |
| <img src="skills/bonghwagun-poster/assets/characters/bongsungi-apple-bag.svg" height="70"> | 봉숭이 (사과 가방) | 농산물 홍보 |
| <img src="skills/bonghwagun-poster/assets/characters/bongsungi-apple-hug.svg" height="70"> | 봉숭이 (사과 안기) | 사과 수확, 판매, 축제 |
| <img src="skills/bonghwagun-poster/assets/characters/bongsungi-id-card.svg" height="70"> | 봉숭이 (공무원증) | 군청 행정, 민원 안내 |
| <img src="skills/bonghwagun-poster/assets/common/mark-horizontal.svg" height="40"> | 군 마크 | 모든 포스터 아래쪽에 들어갑니다 |
| <img src="skills/bonghwagun-poster/assets/common/slogan-1line.svg" height="24"> | 군 슬로건 | 포스터 분위기에 따라 넣거나 뺍니다 |
| <img src="skills/bonghwagun-poster/assets/common/brand-forest-city.svg" height="50"> | 숲속도시 봉화 | 관광, 산림, 자연 홍보 |

## 설치하기

설치는 처음 한 번만 하면 됩니다. Claude 앱이나 [claude.ai](https://claude.ai)에 로그인한 뒤 따라 하세요. 그림의 빨간 네모를 누르고, 숫자가 있으면 숫자 순서대로 누릅니다.

### 1. 왼쪽 메뉴에서 플러그인을 누릅니다

<img src="docs/images/install-1.png" alt="왼쪽 메뉴의 플러그인" width="280">

### 2. 오른쪽 위 추가를 누르고, 마켓플레이스 추가를 누릅니다

<img src="docs/images/install-2.png" alt="추가 단추와 마켓플레이스 추가" width="420">

### 3. 저장소에서 추가를 누릅니다

<img src="docs/images/install-3.png" alt="저장소에서 추가" width="520">

### 4. 주소를 넣고 동기화를 누릅니다

1. URL 칸에 아래 글자를 복사해서 붙여 넣습니다.

   ```
   diopterme/bonghwagun-poster
   ```

2. 자동으로 동기화 스위치를 켭니다. 켜지면 파란색이 됩니다.
3. 동기화를 누릅니다.

<img src="docs/images/install-4.png" alt="URL 입력, 자동으로 동기화 켜기, 동기화" width="520">

### 5. 목록에 봉화군 포스터가 보이면 설치가 끝난 것입니다

<img src="docs/images/install-5.png" alt="봉화군 포스터가 목록에 보임" width="520">

## 사용하기

### 6. 새 대화에서 /bonghwagun-poster 뒤에 행사 내용을 써서 보냅니다

왼쪽 위 새로 만들기를 누르고, 입력 칸에 이렇게 씁니다.

```
/bonghwagun-poster 분천산타마을 포스터 봉숭이로 만들어 줘. 2026년 12월 19일(토)~27일(일), 소천면 분천산타마을 일원. 산타 우체통, 소망터널, 대형트리, 산타기차 소개
```

<img src="docs/images/install-6.png" alt="입력 칸에 /bonghwagun-poster 입력 후 보내기" width="560">

Claude가 더 물어보면 대답하면 됩니다. "알아서 해 줘"라고 해도 됩니다. 사진을 넣으려면 입력 칸 왼쪽의 + 단추로 함께 올립니다.

### 7. 받은 파일을 열고 인쇄합니다

1. 대화창에 나온 파일을 내려받습니다. 보통 다운로드 폴더에 저장됩니다.
2. 그 파일을 두 번 누르면 포스터가 열립니다.
3. Ctrl + P(맥은 ⌘ + P)를 누르고, 용지는 A4, 여백은 없음으로 고르고, 배경 그래픽에 체크한 뒤 인쇄합니다.

고치고 싶으면 같은 대화에서 "제목을 더 크게 해 줘"처럼 말합니다. PDF가 필요하면 인쇄 창에서 프린터를 PDF로 저장으로 바꿉니다.

## 안 될 때

| 이럴 때 | 이렇게 하세요 |
|---|---|
| 포스터 위에 빨간 띠가 떠요 | 글이 잘렸거나 그림에 가려졌다는 뜻입니다. 띠의 문장을 복사해 Claude에게 보내면 고쳐 줍니다. |
| 파일을 만들 수 없다고 해요 | [설정의 기능 화면](https://claude.ai/settings/capabilities)에서 코드 실행과 파일 만들기 스위치를 켜고, 새 대화에서 다시 합니다. |
| 포스터를 그림으로 그려요 | 맨 앞에 /bonghwagun-poster를 붙였는지 확인합니다. |
| 흰 테두리가 생겨요 | 사무실 프린터는 종이 가장자리를 찍지 못합니다. 고장이 아닙니다. |
| 새 판은 어떻게 받나요 | 4번에서 자동으로 동기화를 켰다면 저절로 들어옵니다. |
| 2~4번이 안 돼요 | [여기](https://github.com/diopterme/bonghwagun-poster/releases/latest)에서 zip 파일을 받아 설치할 수도 있습니다. 이렇게 설치하면 새 판이 저절로 들어오지 않습니다. |
| 그 밖에 | 이 도우미를 알려 준 담당자에게 물어보세요. |

## 사용 범위

군 마크, 슬로건, 캐릭터는 봉화군 저작물이라 봉화군청 홍보용으로만 쓸 수 있습니다.

<details>
<summary>개발자용 Claude Code 설치</summary>

```
/plugin marketplace add diopterme/bonghwagun-poster
/plugin install bonghwagun-poster@bonghwagun
```

새 판은 `/plugin marketplace update bonghwagun`으로 받습니다. 그림 추가 방법은 [docs/그림_추가.md](docs/그림_추가.md)에 있습니다.

</details>
