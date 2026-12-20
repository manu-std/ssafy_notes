# 4. 16기_파이썬_1201_Vue_Single_File_Components  (정밀 검토판)

> 검토 범위: 전체 108쪽 중 1~108쪽을 모두 넘겨 가며 확인함(표지·절 제목 슬라이드 포함). 쪽수는 뷰어의 "n / 108" 번호 기준(슬라이드 하단 인쇄 번호와 일치).
> 이 권부터 CDN이 아니라 **Vite 기반 SFC 프로젝트(`import ... from 'vue'`, `<script setup>`)** 방식이다.

## 한 줄 요약
컴포넌트를 `.vue` 파일 하나(`<template>` + `<script setup>` + `<style scoped>`)에 담는 SFC 방식과, 이를 빌드하는 도구(Vite, NPM, Node.js, 번들러)를 익히고, `npm create vue@latest`로 만든 프로젝트의 폴더 구조(`public`, `src`, `index.html`, `package.json`, `package-lock.json`, `node_modules`)와 자식 컴포넌트 등록·사용, Virtual DOM, Composition/Options API, Single Root Element, CSS scoped, Scaffolding, 패키지 관리 주의사항까지 다룬다.

## 전체 흐름 (쪽 순서)
| 쪽 | 내용 |
|---|---|
| 1 | 표지 (Vue Single File Components) |
| 2~3 | 목차 |
| 4~5 | 학습 시작(집 짓기 비유), 학습 목표 7개 |
| 6~12 | Single-File Components 장: Component 정의·특징·예시, SFC 정의, SFC 파일 예시 |
| 13~19 | SFC 구성요소: template / script setup / CDN vs script setup 표 / style scoped / 컴포넌트 사용하기(Playground) |
| 20~23 | SFC build tool 장 시작, Vite, Build |
| 24~26 | NPM, Node.js(TIP: 버전) |
| 27~35 | Vue Project 생성 1/7~7/7 (`npm create vue@latest` → 질문 → `npm install` → `npm run dev` → 디렉토리) |
| 36~42 | 모듈과 번들러: Module, 한계, node_modules 밈, Bundler, 역할, 흐름 |
| 43~54 | Vue Project 구조 > 기본 구조: public, src(assets/components/App.vue/main.js), index.html, 마운트 흐름, 기타 설정 파일 |
| 55~62 | 패키지 관리: package.json, package-lock.json, node_modules, 정리 |
| 63~70 | Vue Component 활용: 3단계(사전준비/파일 생성/등록), DevTools, 재사용, 이름 스타일 가이드 |
| 71~79 | 추가 주제 > Virtual DOM |
| 80~82 | Composition API & Options API |
| 83~90 | 참고: Single Root Element, CSS scoped |
| 91~93 | Scaffolding |
| 94~95 | 패키지 관리 주의사항 |
| 96 | 실습 목록 |
| 97~100 | 확인 문제 10개와 정답·해설 |
| 101~107 | 활동 정리 |
| 108 | 마무리(감사합니다) |

## 핵심 개념 (쪽수 포함)

### A. 학습 시작·목표 (4~5쪽)
- **학습 시작(4):** 애플리케이션을 "하나의 집을 짓는 것"에 비유. "모든 가구를 한 방에 넣는 것과 각 방을 용도에 맞게 설계하는 것 중 어느 쪽이 더 살기 좋을까요?" SFC는 구조·로직·디자인이 분리된 '방'을 제시.
  1. **독립성:** 각 방의 인테리어(`<style scoped>`)가 서로를 침범하지 않음
  2. **재사용성:** 잘 만든 방(컴포넌트)은 다른 집(프로젝트)에서도 그대로 쓸 수 있음
  3. **생산성:** 최신 건축 도구(Vite) 덕분에 설계 변경이 즉시 집에 반영됨
  - 마지막 줄: SFC 방식으로 체계적·효율적인 '집'을 짓는 방법을 학습.
- **학습 목표(5):** ① SFC의 `<template>`, `<script>`, `<style>` 구조를 안다 ② Vite와 NPM의 역할을 이해하고 프로젝트 개발에 활용 ③ `npm create vue@latest`로 Vue 프로젝트 생성 ④ `package.json`과 `package-lock.json`의 차이점을 안다 ⑤ 자식 컴포넌트를 부모 컴포넌트에 등록하고 사용 ⑥ `<style scoped>`로 컴포넌트의 스타일 범위 지정 ⑦ Virtual DOM의 개념과 효율적인 DOM 업데이트 원리를 안다.
- **목차(2~3):** Single-File Components(Component, SFC 구성요소) / SFC build tool(Vite, NPM, Vue Project, 모듈과 번들러) / Vue Project 구조(기본 구조, 패키지 관리) / Vue Component 활용 / 추가 주제(Virtual DOM, Composition API & Options API) / 참고(Single Root Element, CSS scoped, Scaffolding, 패키지 관리 주의사항).

### B. Component (7~10쪽)
- **정의(8):** 웹 페이지를 구성하는 **재사용 가능한 UI 로, "레고 블록"**처럼 독립적인 기능을 가짐. 블록들을 조립해 페이지를 만들므로 코드 재사용성이 높고 유지보수가 쉬움.
- **특징(9):** ① UI를 독립적이고 재사용 가능한 일부분으로 분할하고 각 부분을 개별적으로 다룰 수 있음 ② 자연스럽게 앱은 **중첩된 Component의 트리 형태**로 구성됨. 그림: `<Root>` 아래 `<Header>`, `<Main>`, `<Aside>`가 있고, `<Main>` 아래 `<Article>`(×2), `<Aside>` 아래 `<Item>`(×3)이 달리는 트리(앱 화면 와이어프레임에 영역 구분이 겹쳐 표시). 말풍선: UI(User Interface) = 사용자가 마주하는 화면의 시각적 디자인.
- **예시(10):** 웹 서비스는 여러 개의 Component로 이루어져 있음(음악 사이트·SNS 화면 캡처에 컴포넌트 영역을 빨간 박스로 표시).

### C. SFC 정의와 구성요소 (11~19쪽)
- **정의(11):** Single-File Components(SFC) = 컴포넌트의 **템플릿, 로직, 스타일을 하나의 파일로 묶어낸 특수한 파일 형식(`*.vue`)**. 한 `.vue` 파일 안에 HTML·JavaScript·CSS를 모두 담음. 화면 구조 `<template>`, 로직 `<script>`, 스타일 `<style>` 세 부분. 관련 코드가 한곳에 모여 컴포넌트 단위 개발·유지보수가 편함.
- **SFC 파일 예시(12):** Vue SFC는 HTML, CSS, JS를 단일 파일로 합친 것. `<template>`, `<script>`, `<style>` 블록이 한 파일에서 뷰·로직·스타일을 독립적으로 배치.
  ```vue
  <!-- MyComponent.vue -->
  <template>
    <div class="greeting">{{ msg }}</div>
  </template>

  <script setup>
  import { ref } from 'vue'
  const msg = ref('Hello World!')
  </script>

  <style scoped>
  .greeting {
    color: red;
  }
  </style>
  ```
  (localhost:5173 화면에 빨간 "Hello World!")
- **SFC 구성요소(14):** 각 `*.vue` 파일은 세 가지 유형의 최상위 언어 블록 `<template>`, `<script>`, `<style>`로 구성. **작성 순서는 상관없으나 일반적으로 template → script → style 순서.**
- **`<template>` 블록(15):** 각 `*.vue` 파일은 최상위 `<template>` 블록을 **하나만** 포함할 수 있음.
- **`<script setup>` 블록(16):** 각 `*.vue` 파일은 `<script setup>` 블록을 **하나만** 포함(일반 `<script>`는 제외). 컴포넌트의 `setup()` 함수로 사용되며 **컴포넌트의 각 인스턴스에 대해 실행**됨. **변수 및 함수는 동일한 컴포넌트의 템플릿에서 자동으로 사용 가능.**
- **CDN 방식 vs `<script setup>`(17):** CDN에서는 `setup()` 안에서 선언한 값을 `return` 해야 템플릿에서 쓸 수 있었으나, `<script setup>`에서는 **선언만 하면 템플릿에서 바로 사용(return 생략)**.

  | 구분 | CDN 방식(지난 시간) | `<script setup>`(오늘부터) |
  |---|---|---|
  | 함수 가져오기 | `const { createApp, ref } = Vue` | `import { ref } from 'vue'` |
  | 상태 선언 위치 | `setup() {...}` 안 | `<script setup>` 바로 아래 |
  | 템플릿에 넘기기 | `return { msg }` 필수 | 선언만 하면 자동으로 사용 |
  | 앱 생성·마운트 | 같은 파일에서 `createApp().mount()` | `main.js`가 담당 |
  - 비유: `<script setup>`은 주방에서 만든 요리를 전부 자동으로 서빙대에 올려 주는 방식 → **return 누락 실수가 사라짐**.
  ```vue
  <template>
    <h1>{{ msg }}</h1>
  </template>

  <script setup>
  import { ref } from 'vue'
  // return 없이 템플릿에서 바로 사용
  const msg = ref('Hello vue!')
  </script>
  ```
  (보강 재확인: 교재 17쪽 코드는 실제로 `<h1>{{ msg }}</div>`처럼 여는 태그 `<h1>`과 닫는 태그 `</div>`가 어긋난 **교재 자체 오타**임을 scale 1로 확인. 올바른 코드는 `</h1>`. 주석 문구는 `// return 없이 템플릿에서 바로 사용`. 표 왼쪽 열 제목은 "CDN 방식(지난 시간)" / "<script setup>(오늘부터)".)
- **`<style scoped>` 블록(18):** `*.vue` 파일에는 **여러 `<style>` 태그**가 포함될 수 있음. `scoped`가 지정되면 CSS는 **현재 컴포넌트에만** 적용됨.
- **컴포넌트 사용하기(19):** https://play.vuejs.org/ 에서 Vue 컴포넌트 코드 작성·미리보기(Vue SFC Playground 캡처: 왼쪽 코드 편집, 오른쪽 "Hello World!" 빨간 글씨 미리보기). **Vue SFC는 일반적인 방법으로 실행할 수 없으며 컴파일러를 통해 컴파일된 후 빌드되어야 함** → 실제 프로젝트에서는 **Vite와 같은 공식 빌드(build) 도구**를 사용(이후 챕터에서 자세히). 말풍선: **빌드(build) = 개발자가 쓴 소스 코드를 실행 가능한 파일로 변환하는 과정.** 파란 말풍선: "바로 이후 챕터에서 자세히 진행"(빌드 도구는 다음 장에서 상세히 다룬다는 안내).

### D. Vite / Build (20~23쪽)
- **Vite(22):** (제목 옆 설명: "프론트 엔드 개발 도구로써 빠른 개발 환경을 위한 빌드 도구와 개발 서버를 제공") 프론트엔드 개발 도구로서 **빠른 개발 환경을 위한 빌드 도구 + 개발 서버**를 제공. Vue 프론트엔드 개발을 위한 **빌드** 도구. 개발 서버 시작 속도가 매우 빠르고 코드 수정이 실시간에 가깝게 즉각 반영돼 쾌적. **개발 시에는 파일을 필요할 때만 요청해 속도를 높이고, 배포 시에는 최적화된 파일로 묶어주는(번들링) 역할.** https://vite.dev/
- **Build(23):** 프로젝트의 소스 코드를 최적화하고 번들링하여 **배포할 수 있는 형식으로 변환하는 과정**. 개발 중 쓰이는 여러 소스 파일·리소스(JavaScript, CSS, 이미지 등)를 최적화된 형태로 조합해 최종 소프트웨어 제품을 생성하는 것. Vite는 이 빌드 프로세스를 수행하는 도구. 말풍선: **번들링 = 여러 개로 흩어진 코드 파일을 하나로 합쳐주는 작업.**

### E. NPM과 Node.js (24~26쪽)
- **NPM(25):** Node Package Manager. **Node.js의 기본 패키지 관리자.** 개발자들이 만든 JS 패키지를 모아 놓은 거대한 저장소이자, 그 패키지를 쉽게 설치·관리할 수 있게 해 주는 명령어 도구. `npm install` 명령어 하나로 간편하게 다운로드·사용. 프로젝트에 쓰인 모든 패키지의 목록과 버전을 `package.json`에 기록해 다른 사람과 협업하거나 다른 환경에서도 동일한 개발 환경을 쉽게 구축.
- **Node JS(26):** Chrome의 **V8 JavaScript 엔진 기반 Server-Side 실행 환경**(말풍선: Server-Side = 브라우저가 아닌 서버에서 로직을 처리하는 것). 브라우저 안에서만 동작하던 JS를 브라우저가 아닌 **서버 측에서도 실행**할 수 있게 함 → 프론트엔드와 백엔드에서 동일한 언어로 개발 가능. NPM을 활용해 수많은 오픈 소스 패키지·라이브러리를 제공, 코드 공유·재사용.
  - **TIP:** 우리 수업에서 Node.js는 **서버가 아니라 개발 도구(Vite, npm)를 실행하는 용도**. **서버는 계속 Django만** 쓴다. `node -v`로 버전 확인해야 하며 **22.18 이상 또는 24.12 이상**이 필요(낮으면 `npm run dev`에서 에러).

### F. Vue Project 생성 (27~35쪽)
- **1/7 (28):** Vue Project(Application) 생성(Vite 기반 빌드): `$ npm create vue@latest`
  - **TIP:** 문서·튜토리얼에서 코드가 `$`로 시작하면 터미널 또는 명령 프롬프트에 입력할 명령어라는 뜻. `latest`는 패키지의 가장 최신 안정적 버전(stable version)을 쓰겠다는 의미.
- **2/7 (29):** 프로젝트명 설정(Project name): 그대로 Enter 시 **기본값 `vue-project`** 사용 / 다른 이름은 입력 후 Enter. 터미널 출력: `Need to install the following packages: create-vue@3.24.0`, `Ok to proceed? (y) y`, `npx create-vue`, "Vue.js - The Progressive JavaScript Framework", `Project name (target directory): vue-project`.
- **3/7 (30):** 프로젝트 설정 선택(질문 4개): **TypeScript는 No**(화살표 키로 이동 후 Enter), 나머지 질문은 선택 없이 Enter(선택이 필요하면 Space bar). 화면의 질문 목록: Vue TypeScript? (Yes/No) / Select features to include in your project(↑/↓ navigate, space select, a toggle all, i invert, enter confirm): JSX Support, Router (SPA development), Pinia (state management), Vitest (unit testing), End-to-End Testing, Linter (error prevention), Prettier (code formatting) / Select experimental features to include in your project(같은 조작 안내): **Replace Prettier with Oxfmt**, **Vue 3.6 (beta)** 두 항목(보강 재확인) / Skip all example code and start with a blank Vue project? (Yes/No).
- **선택 가이드(31):**

  | 질문 | 기본값 | 수업에서 선택 |
  |---|---|---|
  | Project name | vue-project | 그대로 Enter |
  | Use TypeScript? | Yes | **No** (← 키로 이동 후 Enter) |
  | Select features to include | 선택 없음 | 그대로 Enter (Router·Pinia는 이후 수업에서 선택) |
  | Select experimental features | 선택 없음 | 그대로 Enter (**Vue 3.6 RC 선택 금지**) |
  | Skip all example code and start with a blank Vue project? | No | **No** (예시 코드 포함) |
  - 하단 주: 실수로 TypeScript를 선택했다면 폴더를 지우고 다시 생성하는 것이 가장 빠름.
- **4/7 (32):** 프로젝트 생성 완료. 출력: `Scaffolding project in C:\Users\SSAFY\Desktop\vue-project...` / `Done. Now run:` `cd vue-project`, `npm install`, `npm run dev` / `Optional: Initialize Git in your project directory with:` `git init && git add -A && git commit -m "initial commit"` / npm notice(새 메이저 버전 11.19.0 → 12.2.1 안내, `npm install -g npm@12.2.1`).
- **5/7 (33):** 프로젝트 폴더 이동 `$ cd vue-project`, 패키지 설치 `$ npm install`. **`npm install`은 반드시 `package.json`이 있는 프로젝트 루트 디렉터리에서 실행**해야 하고, 인터넷에서 패키지를 내려받는 과정이므로 **네트워크가 연결**되어 있어야 함. 출력 예: `added 117 packages, and audited 118 packages in 10s`, `30 packages are looking for funding`, `found 0 vulnerabilities`.
- **6/7 (34):** Vue 프로젝트 서버 실행 `$ npm run dev`. 출력: `VITE v6.3.5 ready in 1568 ms`, `Local: http://localhost:5173/`, `Network: use --host to expose`, Vue DevTools 안내(`Open http://localhost:5173/__devtools__/ as a separate window` / `Press Alt(⌥)+Shift(⇧)+D in App to toggle the Vue DevTools`), `press h + enter to show help`. 첫 줄들: `> vue-project@0.0.0 dev` `> vite`. 이어서 "Local: http://localhost:5173/", "Network: use --host to expose". 브라우저에 "You did it!" 화면("You've successfully created a project with Vite + Vue 3").
- **7/7 (35):** 디렉토리 구조: `vue-project/` 아래 `node_modules`, `public`, `src`, `.gitignore`, `index.html`, `jsconfig.json`, `package-lock.json`, `package.json`, `README.md`, `vite.config.js`.

### G. 모듈과 번들러 (36~42쪽)
- **Module(37):** 프로그램을 구성하는 독립적인 코드 블록(`*.js` 파일). 앱이 커지고 복잡해지며 파일 하나에 모든 기능을 담기 어려워져 파일을 여러 개로 분리 → 그 분리된 각 파일이 모듈(`*.js` 파일 하나가 하나의 모듈).
- **Module의 한계(38):** 앱이 발전할수록 JS 모듈 수가 극적으로 증가 → 성능 병목, 모듈 간 **의존성(연결성)**이 깊어져 문제가 어떤 모듈 간의 문제인지 파악하기 어려워짐 → 복잡하고 깊은 의존성 문제를 해결할 도구 = **Bundler**. 말풍선: 의존성 = 코드가 작동하기 위해 필요한 외부 라이브러리와의 관계.
- **p37 부가:** 제목 옆 설명 "프로그램을 구성하는 독립적인 코드 블록(`*.js` 파일)". 분리된 각 파일이 바로 **모듈(module)**(빨간 강조).
- **node_modules의 의존성 깊이(39):** 밈 그림(Sun / Neutron star / Black hole / node_modules → "HEAVIEST OBJECTS IN THE UNIVERSE", node_modules가 가장 깊은 중력 우물). 말풍선: **node_modules = `npm install`로 설치한 모든 패키지가 모여 있는 저장소.**
- **Bundler(40):** 제목 옆 설명: "여러 모듈과 파일을 하나(혹은 여러 개)의 번들로 **묶고** 최적화하여 사용할 수 있게 만들어주는 도구"(묶고 = 빨간 강조). 여러 모듈과 파일을 하나(혹은 여러 개)의 번들로 **묶고 최적화**해 사용할 수 있게 만드는 도구. 여러 JS 모듈 파일을 하나의 파일로 합침. 브라우저가 수많은 파일을 각각 요청하며 생기는 네트워크 부담을 줄이고, 코드를 브라우저가 이해할 수 있는 형태로 변환. 최종적으로 로딩 속도와 성능 최적화.
- **Bundler의 역할(41):** 의존성 관리, 코드 최적화, 리소스 관리 등. Bundler가 하는 작업 = **Bundling**. **Vite는 Rolldown이라는 Bundler를 사용**하며 개발자가 별도 환경설정에 신경 쓰지 않도록 모두 설정해 둠.
  - **TIP:** 번들링의 핵심 목표는 여러 파일을 하나로 묶어 **HTTP 요청을 줄여 로딩 속도 개선**. JS뿐 아니라 CSS·이미지 등 모든 정적 자원도 처리·최적화. **import하지 않은 코드는 '트리 쉐이킹'으로 최종 번들에서 자동 제거.**
- **모듈·번들러·번들 흐름(42):** 여러 모듈을 의존성 그래프로 분석해 브라우저용 파일로 묶음(`npm run build` → `dist/`).
  - 모듈(`App.vue`, `components/*.vue`, `main.js`·`utils.js`, `node_modules/vue ...`) —import 관계 분석→ **번들러(Vite)**: 의존성 그래프 작성, `.vue` ⇒ JS 변환, 사용 안 하는 코드 제거, 압축(`npm run build`) —하나로 묶기→ **번들(`dist/`)**: `index.html`, `assets/index-xxxx.js`, `assets/index-xxxx.css`.
  - 비유: 모듈 = 낱개 부품 / 번들러 = 조립 공장 / 번들 = 포장된 완제품. 개발 중(`npm run dev`)은 묶지 않고 바로 제공 ⇒ 빠른 서버 시작(하단 작은 글씨).

### H. Vue Project 기본 구조 (43~54쪽)
- **기본 구조 목록(45):** 1. public 디렉토리 2. src 디렉토리 3. index.html 4. 기타 설정 파일 5. 패키지 관리 파일(package.json, package-lock.json, node_modules).
- **1. public (46):** 주로 **정적 파일**을 둠: 소스코드에서 참조되지 않는 파일(예: `favicon.ico`, `robots.txt`) / 항상 같은 이름을 갖는 파일 / `import` 할 필요 없는 파일. **항상 root 절대 경로로 참조**: `public/icon.png`가 있다면 `/icon.png`로 참조. https://vite.dev/guide/assets.html#the-public-directory
- **2. src (47):** 프로젝트의 주요 소스 코드. 실제로 작업하는 대부분의 코드가 위치. 컴포넌트·스타일·라우팅 등 **핵심 코드를 관리**. 하위: `assets`, `components`, `App.vue`, `main.js`.
  - **2.1 src/assets (48):** 프로젝트 내에서 쓰이는 **정적 자원(이미지, 폰트, 스타일 시트 등)**을 관리. 컴포넌트에서 import해서 쓰는 파일을 저장. 빌드 시 **Vite가 최적화하고 파일명에 해시**를 붙임. (예시 파일: `base.css`, `logo.svg`, `main.css`)

    | 구분 | `public/` | `src/assets/` |
    |---|---|---|
    | 빌드 시 | 그대로 복사 | 최적화 + 파일명에 해시 추가 |
    | 사용법 | `/favicon.ico` (절대 경로) | `import logo from '@/assets/logo.svg'` |
    | 예시 | 파비콘, robots.txt | 컴포넌트에서 쓰는 이미지, CSS |
    - (비유) public은 택배를 뜯지 않고 그대로 전달, assets는 물류센터에서 재포장(압축·이름표 부착) 후 전달.
  - **2.2 src/components (49):** **재사용할 컴포넌트(.vue 파일)**를 모아 두는 폴더. `App.vue`나 다른 컴포넌트에서 import해서 사용. **페이지 단위 컴포넌트는 Router 교재에서 `views` 폴더로 따로 분리.** (예시 파일: `icons`, `HelloWorld.vue`, `TheWelcome.vue`, `WelcomeItem.vue`)
  - **2.3 src/App.vue (50):** Vue 앱의 **Root 컴포넌트**. 다른 하위 컴포넌트를 포함. 앱 전체의 레이아웃과 공통 요소를 정의.
  - **2.4 src/main.js (51):** Vue 앱을 **초기화하고 `App.vue`를 DOM에 마운트하는 시작점**. 필요한 라이브러리를 import하고 전역 설정을 수행.
- **3. index.html (52):** Vue 앱의 기본 HTML 파일. `main.js`에서 `App.vue`를 렌더링하고 index.html의 특정 위치를 **마운트** → **Vue 앱이 SPA인 이유**. 필요한 스타일 시트·스크립트 등 외부 리소스를 로드할 수 있음(예: bootstrap CDN). 말풍선: 마운트 = 만들어진 앱을 HTML에 보여주는 것 / SPA = 하나의 페이지 안에서 내용만 바꿔가며 보여주는 웹 앱. 주: **Vite 프로젝트의 index.html은 public이 아니라 프로젝트 최상위**에 있고, `<script type="module" src="/src/main.js">`로 앱이 시작됨.
- **Vue 앱 마운트 흐름(53):** index.html이 main.js를 불러오고, main.js가 App.vue를 `#app`에 장착. 그림 "Vue 앱이 화면에 뜨기까지: index.html ← main.js ← App.vue":
  1. index.html 카드: `<div id="app"></div>`, `<script type="module" src="/src/main.js">` — ① 브라우저가 처음 받는 유일한 HTML
  2. 화살표 라벨 "② main.js 실행"(index.html → main.js), "④ 루트 컴포넌트"(App.vue → main.js 방향)
  3. main.js: `import App from './App.vue'`, `createApp(App).mount('#app')` — ③ 앱 생성 ⇒ `#app`에 장착
  4. ④ 루트 컴포넌트 → App.vue: ⑤ 하위 컴포넌트를 모아 `#app` 안에 채움
  - 비유: index.html = 빈 액자, main.js = 액자에 거는 사람, App.vue = 그림.
- **4. 기타 설정 파일(54):**
  - `jsconfig.json`: VS Code가 **`@/` 경로 별칭(alias)**을 이해하도록 돕는 **편집기 설정(빌드에는 영향 없음)**.
  - `vite.config.js`: Vite 프로젝트 설정 파일. 플러그인, 빌드 옵션, 개발 서버 설정 등. **`@`를 `src`로 바꿔 주는 alias 설정도 여기에 있음.**
  - 말풍선: 경로 별칭(alias) = 긴 경로를 짧은 이름(`@`)으로 바꿔 부르는 설정 / 플러그인 = 기존 프로그램에 새로운 기능을 추가하는 확장 프로그램.

### I. 패키지 관리 (55~62쪽)
- **5.1 package.json (56):** 프로젝트에 관한 기본 정보와 **패키지 의존성을 정의하는 "설계도"** 파일(메타데이터 파일). 프로젝트가 어떤 패키지를 쓰고 어떤 스크립트를 실행할 수 있는지 명시. `npm install` 시 이를 참조해 패키지를 설치 → 어떤 패키지를 설치할지 결정하는 기준. 말풍선: 메타데이터 = 데이터를 설명해주는 데이터.
- **package.json 특징(57):** 프로젝트 메타데이터(이름, 버전, 스크립트 명령, 패키지 의존성 등). **의존성(Dependencies)** 목록: 어떤 패키지를 쓰고 어떤 버전 범위를 허용하는지 기록. 예) `"vue": "^3.5.42"` → 3.x.x 중 3.5.42 이상(3.6.0 O, 4.0.0 X). 설치 시점마다 실제 버전이 달라질 수 있음 → **실제 버전을 고정하는 것이 `package-lock.json`.** 비유: "집을 짓기 전에 필요한 재료 목록과 건축 계획서"(필요한 재료(패키지)와 대략적 규격(버전 범위)을 알려주는 문서).
- **5.2 package-lock.json (58):** `package.json`을 기반으로 **실제 설치된 패키지들의 "정확한 버전 정보"**를 기록하는 파일. 실제로 어느 버전이 설치되었는지 확정·기록. 다른 환경에서도 동일한 패키지 구성을 재현 가능.
  - **TIP:** VS Code 탐색기에서 `package-lock.json`이 안 보이면 `package.json` 왼쪽 ▸를 펼칠 것. create-vue가 만든 `.vscode/settings.json`의 **파일 중첩 설정** 때문(`jsconfig.json`도 `vite.config.js` 아래로 접힘).
- **package-lock.json 특징(59):** ① **정확한 버전 고정**(설치 시 실제 설치된 버전을 기록) ② **빌드 안정성 보장**(협업·배포 환경에서 모든 개발자가 동일한 패키지 버전 사용) ③ **자동 관리**(`npm install` 결과가 반영돼 매번 자동 업데이트). 비유: "장바구니에 담긴 물건들의 정확한 브랜드와 생산일자가 적힌 구매 내역서"(실제 구매된 물건(패키지)의 구체적 스펙).
- **5.3 node_modules (60):** `package.json`과 `package-lock.json`에 따라 **실제로 설치된 모든 패키지가 저장되는 곳**. 실행에 필요한 모든 라이브러리·코드 파일 보관. 앱 구동 시 참조되는 실제 데이터 저장소.
- **node_modules 특징(61):** `npm install`로 설치된 모든 패키지(모듈)가 실제로 저장 / 개발 시 직접 수정 불필요, `npm install` 시 자동 관리 / 직접 수정하지 않고 필요하면 `npm install`로 언제든 **재생성 가능**. 용량이 매우 크고 협업 시 일반적으로 **Git으로 추적하지 않음(`.gitignore`에 포함)**. 비유: "계획서와 내역서대로 확보한 실제 건축 자재들이 쌓여 있는 창고".
  - **TIP:** 과제·프로젝트를 zip으로 제출·공유할 때는 **`node_modules`를 빼고 압축**. 받은 사람은 `npm install`로 다시 만들 수 있음(용량 수백 MB → 수십 KB).
- **정리(62):** `package.json` = 어떤 패키지가 필요하고 어떤 버전 범위를 허용할지 정의하는 "설계도" / `package-lock.json` = 실제로 설치한 패키지의 정확한 버전을 기록하는 "상세 내역서" / `node_modules` = 이 설계도와 내역서에 따라 내려받은 실제 패키지 "자재 창고".

### J. Vue Component 활용 — 컴포넌트 사용 3단계 (63~70쪽)
- **3단계(64):** 1. 사전준비 2. 컴포넌트 파일 생성 3. 컴포넌트 등록(import)
- **1. 사전 준비(65):** 초기에 생성된 **모든 컴포넌트 삭제(App.vue 제외)**, App.vue 코드 초기화.
  ```vue
  <!-- App.vue -->
  <template>
    <h1>App.vue</h1>
  </template>

  <script setup>
  </script>
  ```
- **2. 컴포넌트 파일 생성(66):** `components` 폴더 하위에 `MyComponent.vue` 생성.
  ```vue
  <!-- components/MyComponent.vue -->
  <template>
    <div>
      <h2>MyComponent</h2>
    </div>
  </template>

  <script setup>
  </script>
  ```
- **3. 컴포넌트 등록(67):** App 컴포넌트에 MyComponent를 등록 → **App(부모) - MyComponent(자식) 관계** 형성. **`@` = `src/` 경로를 뜻하는 약어.**
  ```vue
  <!-- App.vue -->
  <template>
    <h1>App.vue</h1>
    <MyComponent />
  </template>

  <script setup>
  // import MyComponent from './components/MyComponent.vue'
  import MyComponent from '@/components/MyComponent.vue'
  </script>
  ```
  (교재는 첫 줄 상대경로 import를 주석으로, 두 번째 `@/` 방식을 실제 코드로 강조 표시)
- **결과 확인(68):** **Vue DevTools**로 컴포넌트 관계 확인(두 가지 중 선택). 화면: `<App>` 아래 `<MyComponent>`.
  - 브라우저 확장: Chrome 웹 스토어에서 Vue.js devtools 설치 → 개발자 도구(F12)의 **Vue 탭**
  - 프로젝트 내장: `npm run dev` 화면 하단 **Vue 로고 버튼** 또는 **Alt + Shift + D**
- **추가 하위 컴포넌트 등록 후 활용(69):** `MyComponentItem.vue` 생성. MyComponentItem은 MyComponent의 자식. "**컴포넌트의 재사용성 확인하기**".
  ```vue
  <!-- MyComponentItem.vue -->
  <template>
    <p>MyComponentItem</p>
  </template>

  <!-- MyComponent.vue -->
  <template>
    <div>
      <h2>MyComponent</h2>
      <MyComponentItem />
      <MyComponentItem />
      <MyComponentItem />
    </div>
  </template>

  <script setup>
  import MyComponentItem from '@/components/MyComponentItem.vue'
  </script>
  ```
  (보강: 68쪽 DevTools 화면에서 `<App>` 옆에 **`fragment`** 배지가 보임 — App.vue 템플릿에 `<h1>`과 `<MyComponent />` 두 루트가 있기 때문 [보충]. 68쪽 캡처 좌측 텍스트: "App.vue / MyComponent". DevTools에 MyComponentItem 3개가 MyComponent 아래 표시됨. components 폴더에는 MyComponent.vue, MyComponentItem.vue, 옆에 App.vue.)
- **Component 이름 지정 스타일 가이드(70):** Vue 공식 스타일 가이드 "Priority B Rules: Strongly Recommended"(# Component files 항목) 캡처를 살펴보기. https://vuejs.org/style-guide/rules-strongly-recommended.html. 보강 재확인: 캡처에는 제목 "Priority B Rules: Strongly Recommended", 노란 Note("This Vue.js Style Guide is outdated and needs to be reviewed…"), 소개문("These rules have been found to improve readability and/or developer experience in most projects. Your code will still run if you violate them, but violations should be rare and well-justified.")과 `# Component files` 소제목까지만 보이며 구체적 규칙 본문은 교재에 없음.

### K. Virtual DOM (71~79쪽)
- **직접 DOM 접근 비권장(73):** Vue에서는 DOM에 **직접 접근하지 않을 것을 권장**. `querySelector`, `createElement`, `addEventListener` 등 JS의 DOM 접근 메서드 사용 금지. 대신 Vue의 **`ref()`와 Lifecycle Hooks**로 **간접적으로** 접근·조작. 이유는 **성능과 코드의 예측 가능성 극대화**. 이를 가능하게 하는 것이 **'가상돔(Virtual DOM)'**.
- **Virtual DOM(74):** 가상의 DOM을 메모리에 저장하고 실제 DOM과 동기화하는 프로그래밍 개념. 실제 DOM의 모습을 그대로 복사한, **메모리상에만 존재하는 '가상 설계도'**. 데이터가 바뀌면 Vue는 실제 DOM을 바로 건드리지 않고 가상 설계도 위에서 변경을 미리 시뮬레이션해 **차이점을 계산**. 계산된 **최소한의 변경 사항만 실제 DOM에 딱 한 번 적용**해 불필요한 렌더링을 줄이고 성능을 크게 향상.
- **Virtual DOM 설명(75):** 실제 DOM과의 변경 사항 비교로 **변경된 부분만 실제 DOM에 적용**하는 방식 / 웹 앱 성능 향상을 위한 **Vue의 내부 렌더링 기술**. 코드: `index.html`의 `<div id="app"></div>` 부분을 "Vue의 영역(Virtual DOM)"으로 표시(`<script type="module" src="/src/main.js"></script>`).
- **내부 렌더링 과정(76):** ① 작성한 HTML **템플릿**을 Virtual DOM을 그려내는 설계도(**렌더 함수 코드**)로 변환 ② 렌더 함수 코드를 바탕으로 **Virtual DOM 생성** ③ Virtual DOM을 **실제 DOM에 마운트** ④ 컴포넌트의 데이터(**반응형 상태**)가 바뀔 때마다 **새로운 가상돔을 만들어 이전과 비교**하고, 바뀐 부분만 효율적으로 찾아 실제 DOM 업데이트. (그림: 템플릿 → 렌더 함수 코드 → 가상 DOM 트리 → 실제 DOM, 그리고 컴포넌트 반응형 상태에서 ④로 되돌아가는 화살표. 그림 박스: 템플릿(초록) → 렌더 함수 코드(노랑) → 가상 DOM 트리(보라) → 실제 DOM(파랑), 아래에 컴포넌트 반응형 상태(빨강). 화살표 위 작은 라벨은 ① "변환", ③ "마운트/패치", 되돌아가는 점선에 "다시 렌더 실행"과 "종속성 추적"으로 읽힘(②번 화살표 라벨은 글씨가 작아 판독 불확실). [확인 필요: 76쪽 ② 화살표 라벨])
- **장점(77):** 1. **효율성:** 실제 DOM 조작을 최소화, 변경된 부분만 업데이트하여 성능 향상 2. **반응성:** 데이터 변경을 감지하고 Virtual DOM을 효율적으로 갱신해 UI 자동 업데이트 3. **추상화:** 개발자는 실제 DOM 조작을 Vue에 맡기고 컴포넌트·템플릿을 활용하는 추상화된 방식으로 UI 구조를 구성·관리.
- **주의사항(78):** **실제 DOM에 직접 접근하지 말 것.** DOM 접근 메서드(`querySelector`, `createElement`, …) 사용 금지. 아래의 예측 불가능한 문제가 생길 수 있음: 1. 데이터와 화면의 불일치(상태 불일치) 2. 예측 불가능한 렌더링 3. 코드의 복잡성 증가. ⇒ Vue의 `ref()`와 Lifecycle Hooks로 **간접적으로** 접근·조작.
- **직접 DOM 엘리먼트에 접근해야 하는 경우(79):** **`ref` 속성과 `useTemplateRef()`**로 DOM 엘리먼트를 직접 참조(**Vue 3.5+**).
  ```vue
  <!-- TemplateRefInput.vue -->
  <template>
    <input ref="my-input" placeholder="새로고침하면 자동으로 포커스">
  </template>

  <script setup>
  import { useTemplateRef, onMounted } from 'vue'

  // 템플릿의 ref 이름(문자열)과 연결
  const input = useTemplateRef('my-input')

  onMounted(() => {
    console.log(input.value) // <input>
  })
  </script>
  ```

### L. Composition API & Options API (80~82쪽)
- **Vue를 작성하는 2가지 스타일(81):**
  - **Composition API:** `import`해서 가져온 API 함수들을 사용해 컴포넌트 로직을 정의. **Vue3에서의 권장 방식.**
    ```vue
    <template>
      <button @click="increment">{{ count }}</button>
    </template>

    <script setup>
    import { ref, onMounted } from 'vue'

    const count = ref(0)
    const increment = function () { count.value++ }

    onMounted(() => {
      console.log(`숫자 세기의 초기값은 ${count.value}`)
    })
    </script>
    ```
  - **Options API:** `data`, `methods`, `mounted` 같은 **객체**를 사용해 컴포넌트 로직을 정의. **Vue2의 작성 방식(Vue3에서도 지원).**
    ```vue
    <template>
      <button @click="increment">{{ count }}</button>
    </template>

    <script>
    export default {
      data() { return { count: 0 } },
      methods: {
        increment() { this.count++ }
      },
      mounted() {
        console.log(`숫자 세기의 초기값은 ${this.count}`)
      }
    }
    </script>
    ```
- **API 별 권장 사항(82):** **Composition API + SFC:** 규모가 있는 앱 전체를 구축하려는 경우(공식 FAQ "Why Composition API?" 캡처) / **Options API:** 빌드 도구를 쓰지 않거나 복잡성이 낮은 프로젝트에서 사용하려는 경우. https://vuejs.org/guide/extras/composition-api-faq.html

### M. 참고: Single Root Element · CSS scoped (83~90쪽)
- **Single Root Element(85):** 가독성·스타일링·명확한 컴포넌트 구조를 위해 **각 컴포넌트에는 최상단 HTML 요소를 작성**하는 것을 권장("Single Root Element, **Vue 3는 여러 루트도 허용**").
  ```vue
  <!-- bad -->
  <template>
    <h2>Heading</h2>
    <p>Paragraph</p>
    <p>Paragraph</p>
  </template>

  <!-- good -->
  <template>
    <div>
      <h2>Heading</h2>
      <p>Paragraph</p>
      <p>Paragraph</p>
    </div>
  </template>
  ```
  - 주: **루트가 하나여야 부모가 준 class·style과 부모의 scoped 스타일이 붙을 위치가 명확**함(CSS scoped 참고).
- **CSS scoped 속성(87):** `<style scoped>`를 쓰면 **해당 컴포넌트 내부의 스타일이 현재 컴포넌트 내부 요소에게만 적용**되도록 범위를 제한. 스타일이 컴포넌트 밖으로 새거나 다른 컴포넌트의 스타일이 현재 컴포넌트를 침범하지 않도록 막아 줌.
  - **scoped를 쓰지 않으면?** `<style>`에 scoped를 붙이지 않으면 해당 스타일은 **전역(모든 컴포넌트)**에 영향을 미침. 예: 다른 컴포넌트에서도 `div` 태그를 썼다면 그 스타일이 함께 적용됨.
- **부모-자식 스타일 전파 1/2 (88):** 일반적으로 부모의 scoped 스타일은 자식 컴포넌트에 영향을 주지 않음. **하지만 예외적으로 자식 컴포넌트의 "최상위 요소(root element)"에는 부모의 scoped 스타일도 영향**을 줄 수 있음. 부모가 자식 컴포넌트를 레이아웃할 때 필요한 경우가 있기 때문(예: 자식 컴포넌트의 외곽 박스 크기나 마진 조정). 즉 자식의 가장 바깥쪽을 감싸는 요소에 한해 **부모의 scoped 스타일 적용이 의도적으로 허용**됨.
- **부모-자식 스타일 전파 2/2 (89):** App(부모)에 scoped가 작성되어 있어도 MyComponent(자식)의 최상위 요소(`div`)는 부모와 본인의 CSS 모두의 영향을 받으므로 부모 스타일이 적용됨.
  ```vue
  <!-- App.vue -->
  <template>
    <h1>App.vue</h1>
    <MyComponent />
  </template>

  <style scoped>
  div {
    color: red;
  }
  </style>

  <!-- MyComponent.vue -->
  <template>
    <div>
      <h2>MyComponent</h2>
    </div>
  </template>
  ```
  - 화면(보강 재확인): "App.vue"는 검정(`h1`에는 `div` 스타일 미적용), "MyComponent"는 빨강(자식 최상위 `div`에 부모의 `div { color: red; }` 적용). 상단 설명: "MyComponent(자식)의 최상위 요소(div)는 부모와 본인의 CSS 모두의 영향을 받기 때문에 부모 컴포넌트에 지정한 스타일이 적용됨".
  - 주: scoped를 붙이면 Vue가 요소에 **`data-v-xxxx` 속성**을 붙이고, 선택자도 **`div[data-v-xxxx]`**로 바뀜 → 개발자 도구 Elements 탭에서 직접 확인.
- **CSS scoped를 적용한 이유(90):** Vue는 부모 컴포넌트가 자식 컴포넌트의 **최상위 요소 스타일을 제어**할 수 있어야 레이아웃(배치) 목적을 쉽게 달성할 수 있다고 판단. 그 결과 자식의 root element는 부모·자식 모두의 scoped 스타일 영향을 받을 수 있음. ⇒ **최상위 App 컴포넌트에서는 레이아웃 스타일을 전역적으로 구성할 수 있지만, 다른 모든 컴포넌트는 범위가 지정된 스타일(scoped)을 사용하는 것을 권장.** https://vuejs.org/style-guide/rules-essential.html#use-component-scoped-styling

### N. Scaffolding (91~93쪽)
- **스캐폴딩(92):** 새로운 프로젝트나 모듈을 시작할 때 **초기 구조와 코드를 자동으로 생성하는 과정**. 새 건물의 뼈대처럼 프로젝트 시작 시 필요한 기본 파일·폴더 구조를 자동 생성. `npm create vue@latest` 같은 명령어로 필요한 초기 파일·코드가 자동으로 만들어짐 → 초기 설정에 시간을 쓰지 않고 곧바로 개발에 집중.
- **관심사항의 분리 ≠ 파일 유형의 분리(93):** "HTML/CSS/JS를 한 파일에 혼합하는 게 괜찮을까?" → 프론트엔드 앱의 목적이 점점 복잡해지므로 **단순 파일 유형으로만 분리**하면 프로젝트 목표 달성에 도움이 안 됨. 그림: **"파일 타입"에 따른 결합**(HTML/CSS/JS 아이콘) → **"사용 목적"에 따른 결합**(상자 묶음).

### O. 패키지 관리 주의사항 (94~95쪽)
1. **`npm install`을 입력하는 위치:** 항상 프로젝트 **루트 디렉토리**(프로젝트를 생성한 폴더)에서 실행.
2. **`node_modules` 폴더 관리 주의:** 필요할 때마다 `npm install`로 재생성 가능하므로 **직접 수정하거나 Git으로 관리할 필요 없음.**
3. **`package.json`과 `package-lock.json` 직접 편집 자제:** `npm install 패키지명` 명령으로 자동 업데이트하는 것이 안전.
4. **문제 발생 시 재설치 고려:** 패키지 버전 충돌이나 이상 동작이 의심되면 `node_modules` 폴더를 삭제한 뒤 다시 `npm install`.

### P. 실습 목록 (96쪽)
- **Vite:** 2747 Vite 활용하기 1 / 2748 Vite 활용하기 2 / 2749 가수 정보 페이지 만들기 - Hello, SFC
- **Vue Project:** 3100 갤러리 페이지 만들기 - 프로젝트 구성 / 3101 갤러리 페이지 만들기 - 스타일링

## 문법·API·명령어 표
| 이름 | 용도 | 교재 근거 / 주의점 |
|---|---|---|
| `<template>` | 컴포넌트 HTML 구조(파일당 하나) | 14~15쪽 |
| `<script setup>` | 컴포넌트 로직·반응형 데이터(파일당 하나, 일반 `<script>` 제외). 선언만 하면 템플릿에서 사용 | 16~17쪽 |
| `<style scoped>` | 현재 컴포넌트에만 적용되는 CSS(여러 `<style>` 가능) | 18, 87~90쪽 |
| `import { ref } from 'vue'` | `<script setup>`에서 API 가져오기 | 17쪽 |
| `npm create vue@latest` | Vue 프로젝트 스캐폴딩(Vite 기반) | 28~31, 92쪽 |
| `npm install` | `package.json` 기준 패키지 설치(루트에서, 네트워크 필요) | 33, 95쪽 |
| `npm run dev` | 개발 서버 실행(localhost:5173) | 34쪽 |
| `npm run build` | 번들링해 `dist/` 생성 | 42쪽 |
| `node -v` | Node 버전 확인(22.18+ 또는 24.12+) | 26쪽 |
| `@/` | `src/` 경로 별칭(`vite.config.js`에 설정, `jsconfig.json`은 편집기용) | 54, 67쪽 |
| `<MyComponent />` | 등록한 자식 컴포넌트 사용 | 67, 69쪽 |
| `ref="이름"` + `useTemplateRef('이름')` | DOM 요소 직접 참조(Vue 3.5+) | 79쪽 |
| `onMounted` | 마운트 후 실행되는 Lifecycle Hook | 79, 81쪽 |
| `createApp(App).mount('#app')` | 앱 생성·마운트(main.js) | 53쪽 |

## 직접 만든 예제 (SFC/Vite 프로젝트 방식)
```
vue-project/
├─ index.html              # <div id="app"></div> + <script type="module" src="/src/main.js">
└─ src/
   ├─ main.js
   ├─ App.vue
   └─ components/
      ├─ MyComponent.vue
      └─ MyComponentItem.vue
```
```js
// src/main.js  [보충: 53쪽 흐름 그림을 코드로 옮긴 것]
import { createApp } from 'vue'
import App from './App.vue'

createApp(App).mount('#app')
```
```vue
<!-- src/App.vue -->
<template>
  <h1>우리 집 거실</h1>
  <MyComponent />
</template>

<script setup>
import MyComponent from '@/components/MyComponent.vue'
</script>

<style scoped>
h1 { color: royalblue; }
</style>
```
```vue
<!-- src/components/MyComponent.vue -->
<template>
  <div class="room">
    <h2>{{ title }}</h2>
    <MyComponentItem />
    <MyComponentItem />
  </div>
</template>

<script setup>
import { ref } from 'vue'
import MyComponentItem from '@/components/MyComponentItem.vue'

const title = ref('여기는 침실입니다.')
</script>

<style scoped>
.room { border: 1px solid gray; padding: 8px; }
</style>
```
```vue
<!-- src/components/MyComponentItem.vue -->
<template>
  <p>MyComponentItem</p>
</template>
```
- 실행 순서: `npm create vue@latest`(TypeScript는 No, 나머지 Enter) → `cd vue-project` → `npm install` → `npm run dev`. [보충: 위 코드는 교재 65~69, 107쪽 예제를 합쳐 만든 것]

## 헷갈리기 쉬운 점
- **CDN vs `<script setup>`:** CDN은 `setup()` + `return` + `createApp().mount()`, SFC는 `import { ref } from 'vue'`만 쓰고 return 불필요, 앱 생성·마운트는 `main.js`(17쪽).
- **`<script setup>`/`<template>`는 파일당 하나**, `<style>`은 여러 개 가능(15, 16, 18쪽).
- **빌드 없이 `.vue` 실행 불가:** 컴파일·빌드 도구(Vite) 필요(19쪽).
- **Node.js의 용도:** 서버가 아니라 Vite·npm을 돌리는 개발 도구. 서버는 Django(26쪽 TIP). 버전 22.18+/24.12+.
- **package.json vs package-lock.json vs node_modules:** 설계도(버전 범위) / 상세 내역서(정확한 버전) / 자재 창고(실제 파일)(62쪽). `^3.5.42` = 3.x.x 중 3.5.42 이상(57쪽).
- **node_modules:** 직접 수정·Git 추적 금지, 제출 시 빼고 압축, 문제 시 삭제 후 `npm install`(61, 95쪽).
- **public vs src/assets:** public은 그대로 복사·절대 경로(`/favicon.ico`), assets는 import 후 최적화·해시(48쪽).
- **index.html 위치:** Vite에서는 public이 아니라 프로젝트 최상위(52쪽).
- **jsconfig.json vs vite.config.js:** 전자는 VS Code 편집기용(빌드 무관), 후자는 실제 Vite 설정(alias 포함)(54쪽).
- **`@`:** `src/`를 가리키는 alias(67쪽).
- **scoped의 예외:** 자식의 최상위(root) 요소에는 부모 scoped 스타일도 적용됨(88~89쪽). 그래서 Single Root Element 권장(85쪽).
- **직접 DOM 조작 금지:** `querySelector` 등 대신 `ref()`/Lifecycle Hooks, 꼭 필요하면 `useTemplateRef`(73, 78, 79쪽).
- **Composition vs Options API:** Vue3 권장은 Composition(`<script setup>`), Options(`data/methods/mounted`)는 Vue2 방식이나 Vue3에서도 지원(81쪽).
- **Vue 3.6 RC(experimental) 선택 금지**(31쪽). TypeScript를 잘못 선택하면 폴더 삭제 후 재생성(31쪽).

## 확인 문제 원문 (97~99쪽, 총 10문항)
**97쪽**
1. .vue 파일의 세 가지 주요 구성 요소가 아닌 것은? a) `<template>` b) `<script>` c) `<style>` d) `<component>`
2. `<script setup>`에 대한 설명으로 올바른 것은? a) 컴포넌트의 HTML 구조를 정의한다. b) 컴포넌트의 스타일을 정의한다. c) 컴포넌트의 로직과 데이터를 정의한다. d) 여러 개를 작성할 수 있다.
3. `<style scoped>` 속성의 역할은? a) 모든 컴포넌트에 스타일을 적용한다. b) 해당 컴포넌트에만 스타일을 적용한다. c) JavaScript에서 스타일을 조작한다. d) 스타일의 우선순위를 높인다.
4. Vite의 역할로 가장 적절한 것은? a) JavaScript 런타임 환경 b) 프론트엔드 빌드 도구 c) JavaScript 패키지 관리자 d) 상태 관리 라이브러리

**98쪽**
5. `npm create vue@latest` 명령어의 역할은? a) Vue 패키지를 설치한다. b) Vue 프로젝트 서버를 실행한다. c) Vue 프로젝트의 기본 구조를 생성한다. d) 설치된 패키지를 업데이트한다.
6. 프로젝트의 의존성과 정보를 기록하는 파일은? a) package.json b) package-lock.json c) vite.config.js d) node_modules
7. 실제 설치된 패키지의 정확한 버전을 기록하는 파일은? a) package.json b) package-lock.json c) README.md d) index.html
8. Vue 앱 인스턴스를 생성하고 DOM에 마운트하는 파일은? a) index.html b) App.vue c) main.js d) vite.config.js

**99쪽**
9. 모든 컴포넌트를 포함하는 최상위 컴포넌트는? a) main.js b) index.html c) MyComponent.vue d) App.vue
10. Virtual DOM을 사용하는 가장 큰 이유는? a) 코드의 양을 줄이기 위해 b) 성능 향상을 위해 c) SEO를 최적화하기 위해 d) 직접 DOM에 접근하기 위해

## 정답과 해설 (100쪽, scale 1로 읽음)
정답 요약 줄: 1. d) `<component>` 2. c) 컴포넌트의 로직과 데이터를 정의합니다. 3. b) 해당 컴포넌트에만 스타일을 적용합니다. 4. b) 프론트엔드 빌드 도구 5. c) Vue 프로젝트의 기본 구조를 생성합니다. 6. a) package.json 7. b) package-lock.json 8. c) main.js 9. d) App.vue 10. b) 성능 향상을 위해

| 번호 | 정답 | 해설 (교재 해설을 풀어 쓴 것) |
|---|---|---|
| 1 | d) `<component>` | SFC는 컴포넌트의 구조(`<template>`), 로직(`<script>`), 스타일(`<style>`)을 하나의 파일에서 관리 |
| 2 | c) 컴포넌트의 로직과 데이터를 정의 | `<script setup>`은 컴포넌트의 `setup()` 함수 역할을 하며 반응형 상태와 메서드 등을 정의 |
| 3 | b) 해당 컴포넌트에만 스타일 적용 | scoped 속성은 CSS가 현재 컴포넌트의 요소에만 적용되도록 범위를 제한해 스타일 충돌을 방지 |
| 4 | b) 프론트엔드 빌드 도구 | Vite는 빠른 개발 서버와 최적화된 빌드 기능을 제공하는 프론트엔드 빌드 도구로, Vue 공식 프로젝트 생성 도구(create-vue)가 사용 |
| 5 | c) 프로젝트 기본 구조 생성 | 이 명령어는 Vue 프로젝트를 시작하는 데 필요한 초기 파일과 폴더 구조(스캐폴딩)를 자동으로 만들어 줌 |
| 6 | a) package.json | 프로젝트가 어떤 패키지에 의존하는지, 어떤 스크립트를 실행할 수 있는지 등을 명시 |
| 7 | b) package-lock.json | 다른 환경에서도 동일한 버전의 패키지를 설치하도록 보장하는 역할(교재 해설 원문: "…패키지를 설치하도록 보장하는 역할입니다") |
| 8 | c) main.js | main.js에서 Vue 앱 인스턴스를 생성하고 루트 컴포넌트(App.vue)를 DOM에 마운트 |
| 9 | d) App.vue | App.vue는 다른 모든 하위 컴포넌트를 포함하는 루트(최상위) 컴포넌트 |
| 10 | b) 성능 향상을 위해 | 변경 사항을 메모리에서 미리 계산하고 바뀐 부분만 실제 DOM에 반영해 DOM 조작을 최소화 |

## 활동 정리 (101~107쪽)
- **핵심 키워드 표(101):**

  | 개념 | 설명 | 예시 |
  |---|---|---|
  | 컴포넌트 | 재사용 가능한 독립적인 UI 조각 | `<TheHeader />`, `<ArticleList />` |
  | SFC | `.vue` 확장자를 가진 단일 파일 컴포넌트 | `<template>`, `<script>`, `<style>` |
  | Vite | 빠른 속도의 프론트엔드 빌드 도구 | `npm run dev`로 개발 서버 실행 |
  | NPM | JS 패키지 관리자 및 저장소 | `npm install <package-name>` |
  | package.json | 프로젝트 의존성 및 정보 명세 파일 | 패키지 목록, 버전 범위 기록 |
- **요약 1(102):** SFC = Vue에서 쓰는 특별한 파일 형식(`.vue`)으로, 컴포넌트 하나를 구성하는 HTML·JS·CSS를 한 파일에 담아 관리. 구조: `<template>`(HTML 구조) / `<script setup>`(반응형 데이터와 로직) / `<style scoped>`(CSS).
- **요약 2(103):** SFC 개발 환경 — `.vue`는 브라우저가 직접 이해할 수 없으므로 실행 가능한 코드로 변환하는 **빌드(build)** 필요 / Vite: Vue의 공식 빌드 도구, 빠른 개발 서버와 최적화된 빌드 / NPM: Vue, Vite 등 필요한 외부 패키지를 설치·관리 / 모듈과 번들러: 모듈 = 기능을 기준으로 분리된 각각의 `.js` 파일, 번들러 = 여러 모듈 파일을 브라우저가 효율적으로 로드하도록 하나(또는 여러 개의 파일)로 묶어주는 도구.
- **요약 3(104) Vue 프로젝트 1/2:** 프로젝트 생성 = 터미널에서 `npm create vue@latest`로 기본 구조(scaffolding) 자동 생성. 패키지 관리 = `package.json`(이름·버전·필요한 패키지 목록(의존성)을 기록하는 설계도) / `package-lock.json`(실제 설치된 패키지의 정확한 버전을 기록, 다른 환경에서도 동일한 개발 환경 보장) / `node_modules`(설치된 모든 패키지 파일이 실제로 저장되는 폴더).
- **요약 4(105) Vue 프로젝트 2/2:** 주요 구조 — `src/main.js`: Vue 앱 인스턴스를 생성하고 DOM에 마운트하는 시작점 / `src/App.vue`: 모든 컴포넌트를 감싸는 최상위 루트 컴포넌트 / `src/components/`: 재사용할 자식 컴포넌트를 저장하는 폴더.
- **요약 5(106) 가상돔:** 실제 DOM 구조를 복사한 가상의 DOM을 메모리에 저장해 두는 개념 / 데이터가 바뀌면 실제 DOM을 직접 수정하는 대신 가상 DOM에서 변경 사항을 먼저 계산 / 최소한의 변경만 실제 DOM에 딱 한 번 적용해 불필요한 렌더링을 줄이고 성능 향상.
- **마무리 코드(107):** '집 짓기' 비유로 학습을 시작했고, 이제 SFC라는 '방'들을 조립해 하나의 '집'을 완성하는 방법을 안다.
  ```vue
  <!-- MyComponent.vue -->
  <template>
    <div><h2>여기는 침실입니다.</h2></div>
  </template>

  <!-- App.vue -->
  <template>
    <h1>우리 집 거실</h1>
    <MyComponent />
  </template>

  <script setup>
  import MyComponent from '@/components/MyComponent.vue'
  </script>
  ```
- **108쪽:** "감사합니다" 마무리 슬라이드.

## 이 노트의 한계 / 신뢰도
- 1~108쪽을 모두 넘겨 가며 읽음. 본문은 scale 0.65~0.85 캡처로 판독했고 확인 문제(98~100쪽)와 활동 정리(101~102쪽)는 scale 1로 읽음.
- 그림·화면 캡처(음악 사이트/SNS 캡처, DevTools, 공식 문서 캡처, 터미널 출력)는 핵심 문구만 옮김.
- 보강조사(재독): 1~108쪽을 처음부터 다시 한 쪽씩 읽고 기존 노트와 대조. 17쪽 `</div>`는 교재 오타로 확정, 70쪽 캡처 범위 확정, 89쪽 색상 확정, 30쪽 experimental features 두 항목 확정.
- `[확인 필요]`(남은 것): 76쪽 그림에서 ② 화살표의 작은 라벨, 그리고 ①·③·④ 라벨도 글씨가 작아 판독 신뢰도 중간.
- 터미널 출력의 버전 숫자(create-vue@3.24.0, VITE v6.3.5, npm 11.19.0→12.2.1)는 화면 판독 기준.

## 읽은 쪽
- 1~108쪽 전부 (표지·절 제목 슬라이드 포함). 자체 점검: 보강조사 때 1→108쪽을 다음 쪽 버튼으로 연속으로 다시 넘김(점프 없음; 17, 76쪽만 번호 입력으로 재확인). 스크래치: `vue4_boan_raw.md`.
