# 봉화군 포스터 도우미

**Claude(인공지능)에게 말만 하면 봉화군 마크가 들어간 A4 포스터를 만들어 줍니다.**

<img src="docs/images/예시_포스터.jpg" alt="도우미로 만든 포스터 예시" width="300">

- 군 마크·슬로건·캐릭터(솔봉이·솔향이·봉숭이) **진짜 원본 그림**이 들어갑니다.
- 글자가 깨지지 않고, 날짜·전화번호도 알려 준 그대로 들어갑니다.
- 설치는 **처음 한 번만** 하면 됩니다.

---

## 설치하기 (5분)

Claude 앱이나 [claude.ai](https://claude.ai)를 열고 **로그인**한 뒤 따라 하세요.
**빨간 네모**를 누르면 됩니다. 숫자가 있으면 숫자 순서대로 누릅니다.

### 1. 왼쪽에서 「플러그인」을 누릅니다

<img src="docs/images/install-1.png" alt="왼쪽 메뉴의 플러그인" width="280">

### 2. 오른쪽 위 「추가」 → 「마켓플레이스 추가」를 누릅니다

<img src="docs/images/install-2.png" alt="추가 단추와 마켓플레이스 추가" width="420">

### 3. 「저장소에서 추가」를 누릅니다

<img src="docs/images/install-3.png" alt="저장소에서 추가" width="520">

### 4. 주소를 넣고 「동기화」를 누릅니다

① URL 칸에 아래 글자를 **복사해서 붙여 넣습니다.**

```
diopterme/bonghwagun-poster
```

② 「자동으로 동기화」 스위치를 **켭니다** (파랗게).
③ 「동기화」를 누릅니다.

<img src="docs/images/install-4.png" alt="URL 입력, 자동으로 동기화 켜기, 동기화" width="520">

### 5. 「봉화군 포스터」가 보이면 설치 끝 🎉

<img src="docs/images/install-5.png" alt="봉화군 포스터가 목록에 보임" width="520">

---

## 사용하기

### 6. 새 대화에서 `/bonghwagun-poster`를 입력하고 보냅니다

왼쪽 위 **「새로 만들기」** 를 누른 뒤, 입력 칸에 아래처럼 씁니다.

```
/bonghwagun-poster 사과 직거래 장터 포스터 만들어 줘. 10월 23일(토) 10시~16시, 봉화읍 내성천 둔치, 문의 농식품유통과 054-679-0000
```

<img src="docs/images/install-6.png" alt="입력 칸에 /bonghwagun-poster 입력 후 보내기" width="560">

- Claude가 더 물어보면 대답합니다. "알아서 해 줘"라고 해도 됩니다.
- 사진을 넣고 싶으면 입력 칸 왼쪽 **＋** 로 사진을 같이 올립니다.

### 7. 받은 파일을 열고 인쇄합니다

1. 대화창에 나온 **파일을 내려받습니다** (보통 **다운로드** 폴더에 저장됨).
2. 그 파일을 **두 번 누르면** 포스터가 열립니다.
3. **Ctrl + P** (맥은 **⌘ + P**) → 용지 **A4**, 여백 **없음**, **배경 그래픽** 체크 → 인쇄.

**고치고 싶으면** 같은 대화에서 "제목을 더 크게 해 줘"처럼 말하면 됩니다.
**PDF가 필요하면** 인쇄 창에서 프린터를 **PDF로 저장**으로 바꿉니다.

---

## 안 될 때

| 이럴 때 | 이렇게 하세요 |
|---|---|
| 포스터 위에 **빨간 띠**가 떠요 | 글이 잘렸거나 가려졌다는 뜻입니다. 띠의 문장을 복사해서 Claude에게 보내면 고쳐 줍니다. |
| "파일을 만들 수 없다"고 해요 | [설정 → 기능](https://claude.ai/settings/capabilities)에서 **코드 실행·파일 만들기** 스위치를 켜고 새 대화에서 다시 합니다. |
| Claude가 포스터를 그림으로 그려요 | 맨 앞에 `/bonghwagun-poster`를 붙였는지 확인합니다. |
| 흰 테두리가 생겨요 | 사무실 프린터가 종이 가장자리를 못 찍는 것입니다. 고장이 아닙니다. |
| 새 판(새 버전)은요? | 4번에서 「자동으로 동기화」를 켰다면 저절로 들어옵니다. |
| 그 밖에 | 이 도우미를 알려 준 담당자에게 물어보세요. |

<details>
<summary>2~4번 단계가 안 될 때: zip 파일로 설치하기</summary>

1. [여기](https://github.com/diopterme/bonghwagun-poster/releases/latest)를 눌러 **Assets** 아래 `bonghwagun-poster-claude.zip`을 내려받습니다. **압축을 풀지 마세요.**
2. 「플러그인」 화면에서 **Skills** 탭 → 추가 → 내려받은 zip 파일을 고릅니다.

이 방법은 새 판이 저절로 들어오지 않습니다. 새 판이 나오면 지우고 새 zip으로 다시 설치합니다.

</details>

---

## 사용 범위

군 마크·슬로건·캐릭터는 봉화군 저작물입니다. **봉화군청 홍보용으로만** 쓸 수 있습니다.

<details>
<summary>개발자용: Claude Code에서 쓰기</summary>

```
/plugin marketplace add diopterme/bonghwagun-poster
/plugin install bonghwagun-poster@bonghwagun
```

새 판: `/plugin marketplace update bonghwagun`.
그림 추가 방법은 [docs/그림_추가.md](docs/그림_추가.md)에 있습니다.

</details>
