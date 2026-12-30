# 혜택레이더 (BenefitRadar)

**한국 생일·청년·공공 혜택과 무료 공모·경품 마감을 한 화면에서 찾고 챙기는 무서버 초경량 PWA**

*A tiny serverless PWA that gathers Korean birthday perks, youth/welfare programs and free contest deadlines into one searchable, saveable screen.*

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![No build](https://img.shields.io/badge/build-none-brightgreen.svg)](#-기술-스택)
[![Vanilla JS](https://img.shields.io/badge/vanilla-JS-yellow.svg)](#-기술-스택)
[![Validate: 0 errors](https://img.shields.io/badge/validate-0%20errors-success.svg)](#-로컬에서-실행하기)
[![GitHub Pages](https://img.shields.io/badge/demo-GitHub%20Pages-3182F6.svg)](https://lasesed-hub.github.io/benefit-radar-kr/)

**라이브 데모:** https://lasesed-hub.github.io/benefit-radar-kr/

**핵심 3줄 · Key features**
- 생일 혜택 19개 브랜드 · 지원금 7건 · 공모·경품 18건을 한 화면에서 검색·저장·체크
- 마감·발표·신청·생일 D-day 통합 타임라인 + Google 캘린더 일정 추가
- 서버·빌드·트래킹 0 — 정적 파일 PWA, 데이터는 `localStorage`에만 저장, 오프라인 지원

**복붙 퀵스타트 · Quick start (30초)**
```bash
git clone https://github.com/lasesed-hub/benefit-radar-kr.git && cd benefit-radar-kr
python3 -m http.server 8080     # 브라우저에서 http://localhost:8080 열기
python3 tools/validate.py       # 정적 검증: 오류 0
```

---

## 한눈에 보기 (한국어)

혜택레이더는 서버·유료 API·빌드 도구 없이 **정적 파일만으로 동작하는 모바일 퍼스트 PWA**입니다.
생일 혜택(19개 브랜드), 청년·공공 지원금 체크리스트(7건), 무료 공모·경품 마감 캘린더(18건)를 한 앱에서 검색·저장·체크할 수 있고, 데이터는 `data.js` 한 파일에서 누구나 PR로 갱신할 수 있습니다. 생일 입력·즐겨찾기·챙김 표시는 **이용자 기기의 `localStorage`에만** 저장되며 서버로 전송되지 않습니다.

### At a glance (English)

**BenefitRadar** is a tiny, serverless, mobile-first PWA that gathers Korean birthday perks (19 brands), public youth/welfare benefit programs (7), and free contests & giveaways (18) in one searchable, saveable, checkable screen. It is plain HTML/CSS/JavaScript with **no build step, no external libraries, and no tracking**; all data lives in `data.js`, and user state (birthday, favorites, checked items) stays in the browser's `localStorage`. A service worker provides offline support and home-screen installation.

---

## 미리보기

| 홈 | 생일 혜택 | 공모·경품 캘린더 |
|---|---|---|
| <img src="screenshots/br_01_home_light.png" width="240" alt="홈 화면(라이트)"> | <img src="screenshots/br_02_birthday_light.png" width="240" alt="생일 혜택 화면"> | <img src="screenshots/br_04_contest_light.png" width="240" alt="공모·경품 캘린더 화면"> |

| 보관함 · 내 정보·백업 | 홈(다크 모드) |
|---|---|
| <img src="screenshots/br_06_my_info_light.png" width="240" alt="보관함 내 정보·백업 화면"> | <img src="screenshots/br_08_home_dark.png" width="240" alt="홈 화면(다크 모드)"> |

---

## ✨ 주요 기능

| 구분 | 내용 |
|---|---|
| **홈** | 오늘 날짜·인사, 이번 주 마감 개수 / 생일 D-day / 보관함 개수 요약, 다가오는 일정(마감·발표·신청·생일 D-day 통합 타임라인), 오늘의 추천 혜택, 이번 주 마감 공모 |
| **생일** | 검증된 **19개 브랜드 생일 혜택**, 카테고리(카페·외식·영화·쇼핑) 필터, `누구나` / `무료 증정` 토글, 상세 펼침(혜택·시기·조건·방법·확인일·공식 링크), 챙김 체크·진행률 |
| **지원금·정책** | **7개 지원금 체크리스트**(국민취업지원제도, 국민내일배움카드, 근로장려금, 청년미래적금, 경기청년 역량강화 기회지원, 경기도 청년 복지포인트, 경기도 청년 노동자 통장) — 상태 배지·D-day·대상·신청 방법·공식 링크 |
| **공모·경품 캘린더** | **18개 공모·경품**(퀴즈·설문·공모전·투표·댓글) — 마감 D-day, 발표일, 경품, 유형 필터, `진행 중만` 토글, **Google 캘린더에 일정 추가** 링크 |
| **보관함** | 즐겨찾기·챙긴 것 모아보기, 생일 입력(기기 저장), JSON 백업 내보내기/불러오기, 저장 데이터 초기화 |
| **검색** | 상단 검색창에서 생일 혜택·지원금·공모를 한 번에 검색, 결과 클릭 시 해당 탭으로 이동해 상세 펼침 |
| **PWA** | `manifest.json` + `sw.js`로 홈 화면 추가(설치)와 오프라인 동작 지원, 앱 바로가기(생일 혜택 / 지원금·공모) |
| **테마·접근성** | 라이트/다크 자동 대응(`prefers-color-scheme`), 안전영역(`safe-area-inset`) 대응, 시맨틱 버튼·`aria-expanded`·`aria-pressed`·`aria-current`, 본문 건너뛰기 링크, 키보드 포커스 링 |

> **데이터 기준일:** 2026-12-30 (생일 혜택은 2026-10-24 ~ 2026-12-28 확인분). 모든 항목에 확인일(`verified`)이 표시되며, 기준일이 30일 넘게 지나면 홈에 안내 배너가 뜹니다.

---

## 🧱 기술 스택

- **순수 HTML / CSS / JavaScript** — 프레임워크·번들러·외부 라이브러리 0개
- **저장:** 브라우저 `localStorage` (서버 없음)
- **오프라인:** Service Worker (`sw.js`) — stale-while-revalidate + 오프라인 폴백
- **PWA:** `manifest.json` (아이콘 3종, 바로가기 2개, standalone)
- **검증:** `tools/validate.py` (Python 3 + `lxml`, 선택적으로 `Pillow`·`esprima`)

---

## 📁 파일 구조

```
benefit-radar-kr/
├── index.html                 메인 앱 (UI + CSS + 로직 인라인)
├── data.js                    ★ 목록 데이터 (생일 19 · 지원금 7 · 공모 18) — 수동 갱신은 이 파일만
├── manifest.json              PWA 매니페스트 (이름·아이콘·바로가기)
├── sw.js                      Service Worker (앱 껍데기 캐시 + 오프라인)
├── privacy.html               개인정보처리방침 페이지
├── icons/
│   ├── icon-192.png           PWA 아이콘
│   ├── icon-512.png           PWA 아이콘
│   ├── icon-maskable-512.png  마스커블(적응형) 아이콘
│   ├── icon-180.png           애플 터치 아이콘
│   └── favicon-32.png / favicon-64.png
├── screenshots/               README용 스크린샷
├── tools/
│   └── validate.py            정적 검증 스크립트 (python3)
├── LICENSE                    MIT
└── README.md
```

---

## 🚀 로컬에서 실행하기

```bash
git clone https://github.com/lasesed-hub/benefit-radar-kr.git
cd benefit-radar-kr
python3 -m http.server 8080
```

브라우저에서 `http://localhost:8080` 접속 → 개발자도구 모바일 뷰(예: iPhone 14 Pro 390×844)로 보면 실제 모바일 화면과 같습니다.

- **중요:** `file://`로 `index.html`을 직접 열면 Service Worker가 등록되지 않습니다(PWA 기능만 빠짐). 반드시 `http://localhost` 또는 HTTPS로 실행하세요.
- 정적 검증:

```bash
python3 tools/validate.py
# 기대 출력: 모든 검증 통과 (오류 0)
```

---

## 🌐 라이브 데모 · 배포

- **라이브 데모 (GitHub Pages):** https://lasesed-hub.github.io/benefit-radar-kr/
- 앱은 상대경로(`./...`)만 사용하므로 하위 경로에서도 그대로 동작합니다.
- **휴대폰 설치:** Android Chrome → 메뉴 **앱 설치**(또는 홈 화면에 추가) / iPhone Safari → **공유 → 홈 화면에 추가**
- 데이터를 수정한 뒤 배포했는데 화면이 예전 그대로라면 `sw.js`의 `CACHE_VERSION`을 올리고, 기기에서 한 번 새로고침하세요.
- **배포 브랜치:** 현재 GitHub Pages는 `gh-pages` 브랜치(`/` 루트)에서 배포되며 `main`과 같은 내용입니다. `main`을 수정한 뒤에는 `git push origin main:gh-pages`로 배포 브랜치도 함께 갱신하거나, 저장소 **Settings → Pages → Branch**를 `main`으로 바꾸세요.

---

## 🗂 데이터 갱신 방법

모든 목록은 **`data.js` 한 파일**에 있습니다.

```js
window.BR_DATA = {
  meta: { updatedAt: "2026-12-30", ... },
  birthday: [ /* 생일 혜택 19개 */ ],
  benefits: [ /* 지원금·정책 7개 */ ],
  contests: [ /* 공모·경품 18개 */ ]
};
```

1. `meta.updatedAt`을 오늘 날짜(`YYYY-MM-DD`)로 바꿉니다.
2. `birthday` 항목: `{ id, cat(cafe|food|movie|shop), icon, brand, short, detail, timing, any(누구나), free(무료여부), tierText, how, verified(YYYY-MM-DD), url }`
3. `benefits` 항목: `{ id, cat(job|edu|tax|asset|region), catLabel, icon, title, org, status(always|soon|wait|paused), statusLabel, dday?(YYYY-MM-DD), ddayLabel?, amount, summary, target, how, when, note?, verified, url }`
4. `contests` 항목: `{ id, type(quiz|survey|contest|vote|comment), org, title, prize, deadline(YYYY-MM-DD), announce(YYYY-MM-DD 또는 YYYY-MM, 없으면 ""), url, note?, verified }`
   - 마감일이 지난 공모는 자동으로 **마감** 처리되고, `진행 중만`을 끄면 아래에 정렬됩니다.
   - `announce`가 빈 문자열이면 화면에 `미정`으로 표시됩니다.
5. `sw.js`의 `CACHE_VERSION`을 올립니다 (예: `benefitradar-v1.0.1`).
6. `python3 tools/validate.py`로 검증합니다.

> **정직한 표기 원칙:** 모든 항목에 `verified`(확인일)가 있고 상세 화면에 표시됩니다. 확인하지 못한 기간·금액은 지어내지 말고 "공고 확인" 또는 빈 값(미정)으로 두세요.

---

## 🤝 기여하기 (Contributing)

새 혜택 제보, 마감·조건 변경, 오타 수정, UI 개선 모두 환영합니다.
**버그·정보 수정 제보:** [GitHub Issues](https://github.com/lasesed-hub/benefit-radar-kr/issues)

### PR로 새 혜택 추가하는 법

1. 저장소를 **Fork**하고 작업 브랜치를 만듭니다. (`git checkout -b add-benefit-xxx`)
2. `data.js`의 해당 배열(`birthday` / `benefits` / `contests`)에 항목을 추가합니다.
   - `id`는 영문 소문자·숫자·밑줄로 된 **고유 값**이어야 합니다. (예: `my_brand_2027`)
   - `url`은 **공식 페이지의 `https://` 링크**만 넣습니다. (개인 블로그·제휴 링크·단축 링크 금지)
   - `verified`는 **직접 공식 페이지를 확인한 날짜**(`YYYY-MM-DD`)를 적습니다.
   - 조건·기간·금액은 공식 안내에 적힌 사실만 적고, 확인하지 못한 값은 지어내지 말고 비워 둡니다.
   - `any`(누구나) / `free`(무료 증정)는 불리언(`true`/`false`)으로 정확히 적습니다.
3. `data.js`의 `meta.updatedAt`을 오늘 날짜로 바꾸고, `sw.js`의 `CACHE_VERSION`을 올립니다.
4. `python3 tools/validate.py`를 실행해 **오류 0**을 확인합니다.
5. 커밋 후 PR을 엽니다. PR 본문에 **공식 출처 링크**와 **확인일**, 바뀐 파일을 적어 주세요. UI 변경이면 스크린샷도 함께 첨부해 주세요.

### 기여 규칙

- 공개된 공식 정보만 다룹니다. **개인정보(이름·전화번호·이메일·생일·주소 등)나 비공식·유료·제휴 링크를 넣지 마세요.**
- 혜택 조건을 과장하거나 없는 혜택을 만들지 않습니다. 만료된 항목은 삭제하거나 `verified` 갱신과 함께 상태를 정확히 표시합니다.
- 한 PR에는 논리적으로 묶이는 변경만 담고, 기존 `id`는 가능한 한 유지합니다(즐겨찾기 호환).
- 참여 전에 각 이벤트·브랜드의 이용약관을 존중합니다.

---

## 🔒 개인정보 및 면책

- **서버 없음:** 회원가입·로그인·결제·분석 도구가 없으며, 운영자는 이용자의 개인정보를 수집하지 않습니다.
- **기기 저장만:** 생일(선택)·즐겨찾기·챙김 표시는 이용자 브라우저의 `localStorage`에만 저장되고 외부로 전송되지 않습니다. 언제든 보관함에서 내보내기(JSON)·삭제가 가능합니다.
- **안내 도구:** 혜택레이더는 공개된 혜택 정보를 정리해 보여주는 도구로, 지원금 신청·당첨·지급을 보장하지 않으며 어떤 브랜드·기관과도 제휴 관계가 없습니다. 조건·기간은 바뀔 수 있으니 신청·방문 전에 **공식 안내를 꼭 확인**하세요.
- 자세한 내용은 [`privacy.html`](privacy.html)을 참고하세요.

---

## 📄 라이선스

[MIT License](LICENSE) © BenefitRadar contributors


---

## 🧰 More tools from @lasesed-hub

무의존성(MIT) AI 생산성 툴 시리즈입니다. 하나가 도움이 됐다면 다른 툴도 둘러보고 ⭐를 눌러 주세요 — 해외 사용자를 위해 모든 README는 영문 + 한국어입니다.

| Repo | What it does |
|---|---|
| [benefit-radar-kr](https://github.com/lasesed-hub/benefit-radar-kr) **(this repo)** | Korean birthday perks, welfare programs & free contest deadlines in one PWA — [live demo](https://lasesed-hub.github.io/benefit-radar-kr/) |
| [multi-ai-hub](https://github.com/lasesed-hub/multi-ai-hub) | Quota, task log & prompt handoff hub for ChatGPT / Claude / Gemini / Ollama (CLI + local dashboard) |
| [handoff-at-14](https://github.com/lasesed-hub/handoff-at-14) | Writes a ready-to-paste `HANDOFF.md` when your AI budget hits 14% (Claude Code skill + CLI) |
| [ai-quota-queue](https://github.com/lasesed-hub/ai-quota-queue) | Auto-pause → sequential queue scheduler that stops parallel AI calls from burning quota |
| [thermal-governor-ai](https://github.com/lasesed-hub/thermal-governor-ai) | CPU/GPU thermal guardian: warn → throttle → pause → auto-resume (dry-run by default) |
| [ps-agent-runner](https://github.com/lasesed-hub/ps-agent-runner) | Guarded PowerShell batch runner for isolated environments (dry-run by default) |
| [human-ai-desk](https://github.com/lasesed-hub/human-ai-desk) | Emergency input-lock killswitch + human desk ↔ AI workspace separation launcher & HUD |
| [hallu-guard-testbed](https://github.com/lasesed-hub/hallu-guard-testbed) | Hallucination taxonomy, zero-trust claim verifier, replay detection, rollback & freeze |
| [path-anchor-a](https://github.com/lasesed-hub/path-anchor-a) | Freezes project paths into `WORKSPACE_MAP.md` once so AI sessions stop hunting folders |

If one of these saves you time, a ⭐ on the repo helps others find it.
