# Vue 시험 범위 단답형·서술형 연습

> 16기 10회차 Vue 과목평가 범위(1~6단원 본문). 단답형은 대소문자·특수문자(`:`, `@`, `/` 등)까지 정확히, 서술형은 30자 이상·정답과 오답을 섞지 않기.
>
> 객관식 모의고사는 [`vue_모의고사_시험범위.md`](vue_모의고사_시험범위.md). 원본: `cbt_web/written.txt`

---

## 단답형

### 1단원 · Introduction of Vue

**단답형 1.** Vue 애플리케이션 인스턴스를 생성하는 함수의 이름을 쓰시오.

- 형식: 함수 이름만 (괄호 제외, 대소문자 정확히)

<details><summary>정답 보기</summary>

- 정답: `createApp`
- 해설: 모든 Vue 앱은 createApp으로 Application instance를 만드는 것으로 시작하고, 인자로 Root 컴포넌트 객체를 넘긴다.

</details>

---

**단답형 2.** 앱 인스턴스를 HTML 요소에 탑재하도록 빈칸에 들어갈 메서드 이름을 쓰시오.

```js
app.____('#app')
```

- 형식: 메서드 이름만 (괄호 제외)

<details><summary>정답 보기</summary>

- 정답: `mount`
- 해설: 각 앱 인스턴스에서 mount()는 한 번만 호출할 수 있다. createApp은 생성, mount는 탑재(연결).

</details>

---

**단답형 3.** `const count = ref(0)`일 때, **스크립트**에서 count의 실제 값에 접근하려면 변수 뒤에 어떤 속성을 붙여야 하는지 쓰시오.

- 형식: 점(.)을 포함해 쓰기 (예: .length)

<details><summary>정답 보기</summary>

- 정답: `.value`
- 해설: ref는 값을 .value 속성을 가진 ref 객체로 감싸 반환한다. 템플릿에서는 자동 언래핑되므로 .value를 생략한다.

</details>

---

### 2단원 · Basic Syntax 01 · 템플릿·v-bind·v-on·v-model

**단답형 4.** `v-on` 디렉티브의 약어(shorthand) 기호를 쓰시오.

- 형식: 기호 1개

<details><summary>정답 보기</summary>

- 정답: `@`
- 해설: v-on:click="f"는 @click="f"로 줄여 쓴다. v-bind의 약어는 콜론(:).

</details>

---

**단답형 5.** `v-bind` 디렉티브의 약어(shorthand) 기호를 쓰시오.

- 형식: 기호 1개

<details><summary>정답 보기</summary>

- 정답: `:`
- 해설: v-bind:src="imageSrc"는 :src="imageSrc"로 줄여 쓴다. v-on의 약어는 @.

</details>

---

**단답형 6.** 인라인 핸들러에서 메서드에 원래 DOM 이벤트 객체를 함께 넘기려 한다. 빈칸에 들어갈 특별 변수의 이름을 쓰시오.

```html
<button @click="warning('경고입니다', ____)">Warning</button>
```

- 형식: 기호를 포함한 변수 이름

<details><summary>정답 보기</summary>

- 정답: `$event`
- 해설: 인라인 핸들러에서는 $event로 DOM 이벤트에 접근하며 넘기는 위치는 상관없다. $ 접두어는 Vue가 제공하는 내장 속성 표시.

</details>

---

**단답형 7.** form을 제출할 때 페이지 새로고침(브라우저 기본 동작)을 막도록 빈칸에 들어갈 이벤트 수식어를 쓰시오.

```html
<form @submit.____="onSubmit">
```

- 형식: 수식어 이름만 (앞의 점 제외)

<details><summary>정답 보기</summary>

- 정답: `prevent`
- 해설: .prevent는 event.preventDefault()를 호출한다. 이벤트 전파를 막는 .stop과 구분할 것.

</details>

---

### 3단원 · Basic Syntax 02 · computed·v-if·v-for·watch·lifecycle

**단답형 8.** 의존하는 반응형 데이터가 바뀔 때만 다시 계산하고 결과를 캐싱하는 "계산된 속성"을 만드는 함수의 이름을 쓰시오.

- 형식: 함수 이름만 (괄호 제외)

<details><summary>정답 보기</summary>

- 정답: `computed`
- 해설: 템플릿에서는 괄호 없이 값처럼 쓴다. 계산에 인자가 필요하면 computed 대신 method.

</details>

---

**단답형 9.** v-for를 사용할 때 각 항목을 고유하게 식별하기 위해 반드시 함께 작성하는 특수 속성의 이름을 쓰시오.

- 형식: 속성 이름만 (앞의 콜론 제외)

<details><summary>정답 보기</summary>

- 정답: `key`
- 해설: :key="item.id"처럼 number나 string 고유 값을 준다. 배열 index나 객체 자체는 피한다.

</details>

---

**단답형 10.** 컴포넌트의 초기 렌더링과 DOM 요소 생성이 끝난 직후 실행되는 라이프사이클 훅 함수의 이름을 쓰시오.

- 형식: 함수 이름만 (괄호 제외, 대소문자 정확히)

<details><summary>정답 보기</summary>

- 정답: `onMounted`
- 해설: 서버에서 초기 데이터를 가져오는 작업 등에 쓴다. 훅은 setup 안에서 동기적으로 등록해야 한다.

</details>

---

### 4단원 · Single File Components · Vite

**단답형 11.** Vite 기반 Vue 프로젝트를 생성(스캐폴딩)하는 명령어를 쓰시오.

- 형식: 명령어 전체 (앞의 $ 제외, 띄어쓰기와 @ 정확히)

<details><summary>정답 보기</summary>

- 정답: `npm create vue@latest`
- 해설: 생성 후 cd 프로젝트폴더 → npm install → npm run dev 순서로 실행한다.

</details>

---

**단답형 12.** 실제로 설치된 패키지의 정확한 버전을 기록해, 다른 환경에서도 같은 버전으로 설치되도록 보장하는 파일의 이름을 쓰시오.

- 형식: 확장자를 포함한 파일 이름

<details><summary>정답 보기</summary>

- 정답: `package-lock.json`
- 해설: package.json은 패키지 목록과 허용 버전 범위(설계도), package-lock.json은 실제 설치된 정확한 버전(상세 내역서).

</details>

---

**단답형 13.** Vite 프로젝트에서 Vue 앱 인스턴스를 생성하고 App.vue를 DOM에 마운트하는 시작점 파일의 이름을 쓰시오.

- 형식: 확장자를 포함한 파일 이름

<details><summary>정답 보기</summary>

- 정답: `main.js`
- 해설: main.js에서 createApp(App).mount('#app')을 실행한다. App.vue는 루트 컴포넌트, index.html은 앱이 장착되는 HTML.

</details>

---

### 5단원 · Component State Flow · props·emit

**단답형 14.** 자식 컴포넌트의 `<script setup>`에서 부모가 내려준 props를 선언할 때 쓰는 함수(컴파일러 매크로)의 이름을 쓰시오.

- 형식: 함수 이름만 (괄호 제외, 대소문자 정확히)

<details><summary>정답 보기</summary>

- 정답: `defineProps`
- 해설: import 없이 쓰는 매크로다. defineProps(['myMsg'])처럼 배열로, 또는 { myMsg: String }처럼 객체로(권장) 선언한다.

</details>

---

**단답형 15.** `<script setup>`에서 발신할 이벤트를 선언하고 emit 함수를 반환하는 함수의 이름을 쓰시오.

- 형식: 함수 이름만 (괄호 제외, 대소문자 정확히)

<details><summary>정답 보기</summary>

- 정답: `defineEmits`
- 해설: const emit = defineEmits(['someEvent']) 후 emit('someEvent', 데이터). 템플릿에서는 $emit을 직접 쓸 수 있다.

</details>

---

**단답형 16.** 자식 ParentChild에 `myMsg`라는 이름의 props로 부모의 반응형 변수 `name`을 **동적으로** 전달하려 한다. 빈칸에 들어갈 속성 부분을 쓰시오.

```html
<ParentChild ____="name" />
```

- 형식: 기호와 props 이름까지 (부모 템플릿의 이름 규칙 지키기)

<details><summary>정답 보기</summary>

- 정답: `:my-msg` 또는 `v-bind:my-msg`
- 해설: 부모 템플릿에서는 kebab-case(my-msg)로 쓰고, 변수를 연결하려면 v-bind(:)가 필요하다. 자식에서 선언할 때는 camelCase(myMsg).

</details>

---

### 6단원 · Router

**단답형 17.** 현재 URL 경로와 일치하는 컴포넌트가 렌더링될 위치에 두는 Vue Router 컴포넌트의 이름을 쓰시오.

- 형식: 컴포넌트 이름만 (< > / 제외, 대소문자 정확히)

<details><summary>정답 보기</summary>

- 정답: `RouterView`
- 해설: RouterView는 TV 화면, RouterLink는 리모컨 채널 버튼. 페이지 이동 링크는 RouterLink.

</details>

---

**단답형 18.** 동적 경로 `/user/:id`의 id 값을 컴포넌트 **스크립트**에서 읽기 위해 route 객체를 가져오는 함수의 이름을 쓰시오.

- 형식: 함수 이름만 (괄호 제외)

<details><summary>정답 보기</summary>

- 정답: `useRoute`
- 해설: const route = useRoute() 후 route.params.id. 페이지 이동용 router 인스턴스는 useRouter.

</details>

---

**단답형 19.** 라우터 설정에서 중첩된 라우트(Nested Routes)를 정의할 때 사용하는 옵션의 이름을 쓰시오.

- 형식: 옵션 이름만

<details><summary>정답 보기</summary>

- 정답: `children`
- 해설: children은 배열이고, 자식 path는 / 없이 쓴다(예: 'profile' → /user/1/profile).

</details>

---

**단답형 20.** 다른 URL로 이동하기 직전, 모든 라우트 이동에 대해 실행되는 전역 내비게이션 가드 메서드의 이름을 쓰시오.

- 형식: 메서드 이름만 (router. 와 괄호 제외)

<details><summary>정답 보기</summary>

- 정답: `beforeEach`
- 해설: router.beforeEach((to, from) => { ... }). false를 반환하면 취소, route 위치를 반환하면 redirect, 반환하지 않으면 to로 이동.

</details>

---

## 서술형

### 1단원 · Introduction of Vue

**서술형 1.** CSR(Client Side Rendering) 방식의 장점과 단점을 각각 한 가지 이상 서술하시오.

<details><summary>정답 보기</summary>

- 모범 답안: CSR은 처음 로드한 뒤에는 필요한 데이터만 받아 화면의 일부만 다시 그리므로 페이지 전환이 빠르고 서버 부하가 줄어드는 장점이 있다. 반면 JS를 내려받아 실행할 때까지 화면이 비어 있어 초기 로딩이 느리고, 콘텐츠를 나중에 그리기 때문에 검색 엔진 최적화(SEO)에 불리하다.
- 핵심어: 전환, 부하 / 서버, 초기, SEO / 검색
- 해설: 장점(빠른 페이지 전환, 서버 부하 감소, 앱 같은 UX, 프론트·백 분리)과 단점(느린 초기 로드, SEO 문제)을 섞지 말 것. "서버 부하 감소"나 "빠른 초기 로딩"을 단점·장점 자리를 바꿔 쓰면 오답.

</details>

---

**서술형 2.** ref로 선언한 반응형 변수를 **스크립트**와 **템플릿**에서 사용하는 방법의 차이를 서술하시오.

<details><summary>정답 보기</summary>

- 모범 답안: 스크립트에서는 ref 객체의 .value 속성으로 값을 읽고 바꿔야 하지만, 템플릿에서는 ref가 자동으로 언래핑되므로 .value 없이 변수 이름만 써서 사용한다.
- 핵심어: .value, 템플릿, 언래핑 / 자동
- 해설: 방향을 반대로 쓰면(템플릿에 .value가 필요하다) 오답.

</details>

---

### 2단원 · Basic Syntax 01 · 템플릿·v-bind·v-on·v-model

**서술형 3.** 텍스트 input에서 `v-model`이 내부적으로 어떤 두 디렉티브의 조합인지, 각각의 역할과 함께 서술하시오.

<details><summary>정답 보기</summary>

- 모범 답안: v-model은 v-bind로 input의 value 속성을 반응형 데이터에 연결해 데이터를 화면에 반영하고(:value), v-on으로 input 이벤트를 받아 입력값을 데이터에 저장하는(@input) 두 동작을 합친 양방향 바인딩의 축약형이다.
- 핵심어: v-bind / :value, v-on / @input, 양방향
- 해설: 두 디렉티브 이름(v-bind, v-on)과 방향(데이터 → 화면, 화면 → 데이터)이 핵심. v-if, v-for 등 다른 디렉티브를 쓰면 오답.

</details>

---

**서술형 4.** 이벤트 수식어 `.stop`과 `.prevent`의 차이를 서술하시오.

<details><summary>정답 보기</summary>

- 모범 답안: .stop은 event.stopPropagation()을 호출해 이벤트가 부모 요소로 퍼지는 전파(버블링)를 막고, .prevent는 event.preventDefault()를 호출해 폼 제출 시 새로고침이나 링크 이동 같은 브라우저의 기본 동작을 취소한다. 둘은 서로 다른 개념이다.
- 핵심어: 전파 / 버블링, 기본 동작, stopPropagation / preventDefault
- 해설: 두 역할을 바꿔 쓰면 오답. ".prevent를 쓰면 버블링도 멈춘다"처럼 섞어 쓰면 오답.

</details>

---

### 3단원 · Basic Syntax 02 · computed·v-if·v-for·watch·lifecycle

**서술형 5.** `v-if`와 `v-show`의 차이를 동작 방식과 적합한 상황을 포함해 서술하시오.

<details><summary>정답 보기</summary>

- 모범 답안: v-if는 조건이 거짓이면 요소를 DOM에서 완전히 제거하므로 초기 비용은 낮지만 토글 비용이 높아 조건이 거의 바뀌지 않을 때 적합하다. v-show는 조건과 관계없이 항상 렌더링한 뒤 CSS display 속성만 none으로 바꾸므로 초기 비용은 높지만 토글 비용이 낮아 자주 전환할 때 적합하다.
- 핵심어: 제거 / DOM, display, 자주 / 토글
- 해설: 동작(DOM 제거 vs display 전환)과 상황(거의 안 바뀜 vs 자주 바뀜)을 모두 써야 한다. 둘을 바꿔 쓰면 오답.

</details>

---

**서술형 6.** computed와 method의 차이를 서술하시오.

<details><summary>정답 보기</summary>

- 모범 답안: computed는 의존하는 반응형 데이터를 기반으로 결과를 캐싱해 두고, 의존 데이터가 바뀔 때만 다시 계산한다. method는 호출될 때마다(다시 렌더링될 때마다) 항상 함수를 실행한다. 그래서 계산 결과를 보여 줄 때는 computed, 인자가 필요하거나 동작을 실행할 때는 method를 쓴다.
- 핵심어: 캐싱 / 캐시, 의존, 호출 / 매번 / 항상
- 해설: 핵심은 결과가 같은지가 아니라 "언제 실행되는지"(캐싱 여부). computed가 매번 실행된다고 쓰면 오답.

</details>

---

### 4단원 · Single File Components · Vite

**서술형 7.** SFC(Single-File Component)가 무엇인지, 파일을 구성하는 세 블록과 함께 서술하시오.

<details><summary>정답 보기</summary>

- 모범 답안: SFC는 컴포넌트의 템플릿, 로직, 스타일을 하나의 .vue 파일에 묶은 특수한 파일 형식이다. HTML 구조를 담는 template 블록, 로직과 반응형 데이터를 담는 script(script setup) 블록, 스타일을 담는 style 블록으로 구성된다.
- 핵심어: .vue, template, script, style
- 해설: 세 블록을 모두 써야 한다. <component> 같은 없는 블록을 쓰면 오답.

</details>

---

**서술형 8.** package.json과 package-lock.json의 차이를 서술하시오.

<details><summary>정답 보기</summary>

- 모범 답안: package.json은 프로젝트 정보와 필요한 패키지 목록, 허용하는 버전 범위를 정의하는 설계도 역할을 한다. package-lock.json은 실제로 설치된 패키지의 정확한 버전을 기록해 다른 환경에서도 같은 버전의 패키지가 설치되도록 보장한다.
- 핵심어: 범위, 정확, 설치
- 해설: 두 파일의 역할(버전 범위 vs 정확한 버전)을 바꿔 쓰면 오답.

</details>

---

### 5단원 · Component State Flow · props·emit

**서술형 9.** Props의 단방향 데이터 흐름이 무엇인지와, 자식 컴포넌트가 props를 직접 수정하면 안 되는 이유를 서술하시오.

<details><summary>정답 보기</summary>

- 모범 답안: props는 부모에서 자식으로만 데이터가 흐르는 단방향 데이터 흐름을 따른다. 자식이 부모의 상태를 직접 바꾸면 데이터 흐름을 예측하기 어려워지므로 props는 읽기 전용으로 사용하고, 값을 바꿔야 하면 emit으로 부모에게 알려 부모가 직접 변경하게 한다.
- 핵심어: 단방향, 읽기 전용, emit
- 해설: 방향(부모 → 자식)을 반대로 쓰거나, "자식이 수정하면 부모도 함께 바뀐다"처럼 쓰면 오답.

</details>

---

**서술형 10.** 정적(Static) props와 동적(Dynamic) props의 차이를 작성 방법과 함께 서술하시오.

<details><summary>정답 보기</summary>

- 모범 답안: 정적 props는 my-msg="message"처럼 고정된 문자열 값을 그대로 전달한다. 동적 props는 :my-msg="name"처럼 v-bind를 사용해 부모의 반응형 데이터를 연결하므로, 부모의 데이터가 바뀌면 자식에게 전달되는 값도 함께 갱신된다.
- 핵심어: v-bind / :, 고정 / 문자열, 반응형 / 바뀌 / 갱신
- 해설: 동적 props의 핵심은 v-bind(:) 사용. 두 방식의 예시나 설명을 바꿔 쓰면 오답.

</details>

---

### 6단원 · Router

**서술형 11.** `router.push()`와 `router.replace()`의 차이를 서술하시오.

<details><summary>정답 보기</summary>

- 모범 답안: router.push는 history stack에 새 기록을 추가하며 이동하므로 뒤로 가기를 누르면 이전 페이지로 돌아갈 수 있다. router.replace는 새 기록을 쌓지 않고 현재 기록을 새 주소로 교체하므로 뒤로 가기를 눌러도 이동 전 페이지로 돌아오지 않는다.
- 핵심어: 기록 / history, 뒤로 가기, 교체
- 해설: push = 기록 추가, replace = 기록 교체. 둘을 바꿔 쓰면 오답.

</details>

---

**서술형 12.** `useRoute()`와 `useRouter()`의 차이를 서술하시오.

<details><summary>정답 보기</summary>

- 모범 답안: useRoute는 현재 경로의 params, query, name 같은 정보를 읽는 route 객체를 반환하고, useRouter는 push, replace 등으로 페이지를 이동시키고 라우팅을 제어하는 router 인스턴스를 반환한다.
- 핵심어: params / 정보 / 읽, 이동 / push, router
- 해설: 읽기(현재 상태)는 useRoute, 이동(제어)은 useRouter. 이름이 한 글자 차이이므로 바꿔 쓰지 않게 주의.

</details>

---

