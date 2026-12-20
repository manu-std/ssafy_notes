# Vue 시험 범위 모의고사 — 객관식 30문항

> 16기 10회차 Vue 과목평가 범위(1~6단원 본문, 각 교재 '참고'·SFC '추가 주제' 제외)에서 단원별 최중요 5문항. 선정 목록: `cbt_web/mock.json`
>
> 단답형·서술형 연습은 [`vue_단답서술.md`](vue_단답서술.md).
>
> 문항 옆 `[N단원 n번]`은 단원별 CBT(`vue_NN_CBT.md`)의 원래 번호.

---

## 1단원 · Introduction of Vue

### 1. [1단원 3번] SPA(Single Page Application)에 대한 설명으로 **옳은** 것은?

- ① 페이지를 이동할 때마다 해당 페이지의 HTML 파일을 서버에서 새로 받아 온다.
- ② 링크를 누를 때마다 전체 페이지가 새로고침된다.
- ③ 하나의 HTML 위에서 필요한 부분만 JS로 바꿔 가며 동작한다.
- ④ 서버가 모든 페이지를 미리 렌더링해 둔다.

---

### 2. [1단원 9번] Vue의 2가지 핵심 기능으로 바르게 묶은 것은?

- ① 컴포넌트, 라우팅
- ② 가상 DOM, 서버 사이드 렌더링
- ③ 절차적 렌더링, 반응성
- ④ 선언적 렌더링, 반응성

---

### 3. [1단원 14번] `mount()`에 대한 설명으로 **옳은** 것은?

- ① 앱 인스턴스를 HTML 요소에 탑재하며, 앱 인스턴스마다 한 번만 호출할 수 있다.
- ② 컴포넌트 안에서 숫자·문자열 같은 반응형 상태를 선언할 때 쓰는 함수다.
- ③ 새 앱 인스턴스를 만드는 함수로, 모든 Vue 앱은 mount로 시작한다.
- ④ 한 앱 인스턴스에 여러 번 호출하면 여러 요소에 동시에 연결되어 같은 화면이 반복된다.

---

### 4. [1단원 23번] setup에서 `const greeting = ref('hi')`를 만들고 return 객체에 greeting을 **빠뜨린 채** 템플릿에 `{{ greeting }}`을 쓰면?

- ① Vue가 setup 안의 변수를 자동으로 찾아 'hi'를 출력한다.
- ② 템플릿에 `greeting`이라는 글자가 그대로 출력된다.
- ③ 아무것도 표시되지 않고 콘솔에 경고가 뜬다.
- ④ 앱 전체가 마운트되지 않고 빈 화면이 된다.

---

### 5. [1단원 24번] CSR 방식의 **단점이 아닌** 것은?

- ① 느린 초기 로드 속도
- ② 서버 부하 감소
- ③ SEO 문제가 생길 가능성
- ④ JS가 실행되기 전까지 페이지가 비어 있을 수 있음

---

## 2단원 · Basic Syntax 01 · 템플릿·v-bind·v-on·v-model

### 6. [2단원 9번] 디렉티브의 인자(argument)를 **동적으로** 지정하는 코드로 옳은 것은?

- ① `<button :[key]="myValue"></button>`
- ② `<button v-bind.key="myValue"></button>`
- ③ `<button v-bind="key: myValue"></button>`
- ④ `<button v-bind[key]="myValue"></button>`

---

### 7. [2단원 10번] `isActive = ref(false)`, `hasInfo = ref(true)`일 때 다음 요소의 렌더링 결과는?

```html
<div class="static" :class="{ active: isActive, 'text-primary': hasInfo }">Text</div>
```

- ① `class="static active text-primary"`
- ② `class="active text-primary"`
- ③ `class="static text-primary"`
- ④ `class="text-primary"`

---

### 8. [2단원 16번] Inline handler에서 사용자 지정 인자와 함께 **원래 DOM 이벤트**를 메서드로 넘기는 코드는?

- ① `@click="warning('경고', event)"`
- ② `@click="warning('경고', $event)"`
- ③ `@click="warning('경고', this.event)"`
- ④ `@click="warning('경고', Event)"`

---

### 9. [2단원 19번] 텍스트 input에서 `<input v-model="text">`와 **같은 동작**을 하는 코드는? (`onInput`은 입력값을 `text`에 저장하는 메서드)

- ① `<input :value="text">`
- ② `<input @input="onInput">`
- ③ `<input v-bind:model="text" v-on:model="text">`
- ④ `<input :value="text" @input="onInput">`

---

### 10. [2단원 22번] 다음에서 링크를 클릭했을 때 콘솔 출력과 페이지 이동 여부는? (`detectBubble`은 'detectBubble', `onLink`는 'onLink'를 출력)

```html
<div @click="detectBubble">
  <a @click.prevent="onLink" href="https://www.google.com/">onLink</a>
</div>
```

- ① onLink → detectBubble 출력, 이동하지 않음
- ② onLink만 출력, 이동하지 않음
- ③ onLink → detectBubble 출력, google로 이동
- ④ detectBubble만 출력, google로 이동

---

## 3단원 · Basic Syntax 02 · computed·v-if·v-for·watch·lifecycle

### 11. [3단원 2번] computed 대신 method를 사용해야 하는 경우는?

- ① 같은 계산 결과를 템플릿 여러 곳에서 재사용할 때
- ② 템플릿 안의 복잡한 표현식을 간결하게 만들고 싶을 때
- ③ 계산에 인자가 필요할 때
- ④ 의존 데이터가 바뀔 때만 다시 계산하게 하고 싶을 때

---

### 12. [3단원 10번] 사용자가 자주 열고 닫는 드롭다운 메뉴에 더 적합한 디렉티브와 그 이유는?

- ① v-if — 초기 조건이 false면 아무 작업도 하지 않아서
- ② v-if — 조건이 바뀔 때마다 요소를 새로 만들어 토글 비용이 낮아서
- ③ v-show — 처음 렌더링하는 비용이 v-if보다 낮아서
- ④ v-show — CSS display만 바꾸므로 토글 비용이 낮아서

---

### 13. [3단원 14번] v-for의 key로 쓰기에 가장 **권장되는** 값은?

- ① 배열 인덱스(index)
- ② 데이터베이스의 고유 ID
- ③ 항목 객체 자체
- ④ 화면에 표시되는 순서 번호

---

### 14. [3단원 18번] computed와 watch의 비교로 **옳지 않은** 것은?

- ① 둘 다 데이터의 변화를 감지하고 처리한다.
- ② computed는 계산된 값을 반환하고 캐싱해 중복 계산을 막는다.
- ③ watch는 localStorage 저장, API 요청, 로그 기록 같은 작업에 쓴다.
- ④ watch는 계산 결과를 캐싱해 두었다가 템플릿에서 값처럼 읽게 해 준다.

---

### 15. [3단원 20번] Vue Style Guide 우선순위 A(필수)에 해당하며 이번 단원에서 배운 규칙은?

- ① v-for에 key를 작성하고, 같은 요소에 v-if와 v-for를 함께 쓰지 않는다.
- ② 계산이 필요한 곳에는 캐싱 문제를 피하려고 computed 대신 method를 우선 사용한다.
- ③ 모든 조건부 렌더링에는 v-if 대신 v-show를 사용한다.
- ④ watch를 쓸 때는 항상 `{ deep: true }`를 설정한다.

---

## 4단원 · Single File Components · Vite

### 16. [4단원 13번] Vue 앱 인스턴스를 생성하고 App.vue를 DOM에 마운트하는 시작점 파일은?

- ① `index.html`
- ② `App.vue`
- ③ `main.js`
- ④ `vite.config.js`

---

### 17. [4단원 15번] Vite 프로젝트의 `index.html`에 대한 설명으로 **옳은** 것은?

- ① 정적 파일이므로 `public/` 폴더 안에 있다.
- ② 소스 코드이므로 `src/` 폴더 안에 있다.
- ③ SPA이긴 하지만 라우트(페이지)마다 index.html을 하나씩 만들어 둔다.
- ④ 프로젝트 최상위에 있고 `/src/main.js`를 불러온다.

---

### 18. [4단원 18번] `package-lock.json`에 대한 설명으로 **옳지 않은** 것은?

- ① 실제 설치된 패키지의 정확한 버전을 기록한다.
- ② 협업·배포 환경에서 모두가 같은 패키지 버전을 쓰도록 보장한다.
- ③ 버전 범위(`^`)만 기록하므로 설치할 때마다 버전이 달라진다.
- ④ npm install 결과가 반영되어 자동으로 관리된다.

---

### 19. [4단원 21번] CDN 방식과 `<script setup>` 방식의 비교로 **옳지 않은** 것은?

- ① CDN은 `const { ref } = Vue`, script setup은 `import { ref } from 'vue'`로 가져온다.
- ② script setup에서도 템플릿에 쓰려면 변수를 return해야 한다.
- ③ CDN은 `setup() {}` 안에, script setup은 블록 바로 아래에 상태를 선언한다.
- ④ script setup 방식에서 앱 생성·마운트는 main.js가 맡는다.

---

### 20. [4단원 22번] package.json에 `"vue": "^3.5.42"`라고 적혀 있을 때 허용되는 버전 범위는?

- ① 3.5.42 이상 4.0.0 미만 (3.6.0은 O, 4.0.0은 X)
- ② 정확히 3.5.42 한 버전만
- ③ 3.5.x 범위만 (3.6.0은 X)
- ④ 3.5.42 이상의 모든 버전 (4.0.0도 O)

---

## 5단원 · Component State Flow · props·emit

### 21. [5단원 4번] Props 이름 컨벤션으로 **옳은** 것은?

- ① 부모에서 전달할 때도 자식에서 선언할 때도 kebab-case(`my-msg`)를 쓴다.
- ② 전달할 때는 camelCase, 선언할 때는 kebab-case를 쓴다.
- ③ 전달은 kebab-case(`my-msg`), 선언은 camelCase(`myMsg`)
- ④ 전달할 때는 PascalCase, 선언할 때는 camelCase를 쓴다.

---

### 22. [5단원 6번] 자식 컴포넌트 내부에서 props를 재할당하면 어떻게 되는가?

- ① 경고와 함께 무시된다.
- ② 부모의 원본 데이터도 함께 바뀐다.
- ③ 자식 화면만 바뀌고 부모 데이터는 그대로 남는다.
- ④ 컴파일 에러가 나며 앱이 실행되지 않는다.

---

### 23. [5단원 11번] v-for로 여러 자식 컴포넌트를 렌더링할 때 각 항목의 데이터를 전달하는 방법은?

- ① `my-prop="item"` 같은 정적 props
- ② `:my-prop="item"` 같은 동적 props
- ③ 자식이 emit으로 부모에게 항목을 요청
- ④ `v-model="item"`으로 부모와 자식을 양방향 연결

---

### 24. [5단원 15번] 자식이 부모에게 데이터를 함께 전달하는 코드로 옳은 것은?

- ① `emit('myEvent', data)`
- ② `emit('myEvent').data`
- ③ `props.myEvent = data`
- ④ `emit(data, 'myEvent')`

---

### 25. [5단원 16번] 자식이 `emit('emitArgs', 1, 2, 3)`을 호출하고, 부모가 `@emit-args="getNumbers"`로 받는다. 콘솔 출력은?

```js
const getNumbers = function (...args) {
  console.log(args)
}
```

- ① `1`
- ② `[1]`
- ③ `undefined`
- ④ `[1, 2, 3]`

---

## 6단원 · Router

### 26. [6단원 11번] Named Route로 이동하는 RouterLink 코드로 **옳은** 것은?

- ① `<RouterLink to="{ name: 'home' }">Home</RouterLink>`
- ② `<RouterLink :to="{ name: 'home' }">Home</RouterLink>`
- ③ `<RouterLink name="home">Home</RouterLink>`
- ④ `<RouterLink @to="home">Home</RouterLink>`

---

### 27. [6단원 21번] `/` → `/user/1`로 이동한 뒤 `router.replace({ name: 'home' })`로 홈으로 갔다. 여기서 뒤로 가기를 누르면?

- ① `/user/1`로 돌아간다.
- ② `/home`에 그대로 머문다.
- ③ `/`로 돌아간다.
- ④ 기록이 없어 에러가 난다.

---

### 28. [6단원 22번] `useRoute()`와 `useRouter()`의 비교로 **옳은** 것은?

- ① `useRoute()`가 반환한 객체로 `push()`를 호출해 페이지를 이동한다.
- ② useRoute는 현재 경로 정보 읽기, useRouter는 이동·제어용이다.
- ③ 이름만 다를 뿐 같은 객체를 반환하므로 어느 쪽을 써도 된다.
- ④ `useRouter()`로 params를 읽고 `useRoute()`로 replace를 호출한다.

---

### 29. [6단원 23번] UserView에서 `/user/1` → `/user/100`으로 이동했을 때 `{{ userId }}`에 보이는 값은?

```js
const route = useRoute()
const userId = ref(route.params.id)
```

- ① 100으로 자동 갱신된다.
- ② undefined가 된다.
- ③ 에러가 나며 렌더링이 멈춘다.
- ④ 1 그대로다.

---

### 30. [6단원 26번] `beforeEach` 콜백의 반환값에 대한 설명으로 **옳은** 것은?

- ① 아무것도 반환하지 않으면 to의 경로로 그대로 이동한다.
- ② `false`를 반환하면 내비게이션이 확정되어 to로 이동한다.
- ③ `{ name: 'about' }`처럼 route 위치를 반환하면 무시된다.
- ④ 이동을 허용하려면 반드시 `true`를 반환해야 한다.

---

## 정답 및 해설

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| ③ | ④ | ① | ③ | ② | ① | ③ | ② | ④ | ① |

| 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|
| ③ | ④ | ② | ④ | ① | ③ | ④ | ③ | ② | ① |

| 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 |
|---|---|---|---|---|---|---|---|---|---|
| ③ | ① | ② | ① | ④ | ② | ③ | ② | ④ | ① |

- **1. ③** (1단원 3번) 최초 로드 때 주요 리소스를 받고, 이후엔 필요한 데이터만 비동기로 받아 화면 일부만 갱신한다. "하나의 무대에서 배우와 배경만 바꾸는 연극" 비유.
- **2. ④** (1단원 9번) 템플릿 구문으로 상태 기반 HTML을 선언하는 선언적 렌더링(Declarative Rendering)과, 상태 변경을 추적해 DOM을 자동 갱신하는 반응성(Reactivity).
- **3. ①** (1단원 14번) `app.mount('#app')`. 앱 생성은 createApp, 반응형 상태 선언은 ref의 역할이다. mount는 인스턴스당 한 번만 호출할 수 있다.
- **4. ③** (1단원 23번) return(서빙대)에 올린 것만 템플릿(홀)에서 쓸 수 있다. 빠뜨린 변수는 화면에 표시되지 않고 콘솔에 경고가 나온다(교재 43~44쪽 TIP).
- **5. ②** (1단원 24번) 서버가 HTML 대신 필요한 데이터(JSON)만 보내 서버 부하가 줄어드는 것은 장점이다. 장점을 단점 목록에 섞은 강의 확인문제의 대표 함정.
- **6. ①** (2단원 9번) 대괄호 `[ ]`로 감싸면 JS 표현식이 평가된 값이 최종 인자가 된다. 정식으로는 `v-bind:[key]`이고, 약어로 `:[key]`.
- **7. ③** (2단원 10번) 객체 구문에서는 값이 true인 키만 클래스로 붙는다. `:class`는 일반 `class` 속성과 함께 쓸 수 있어 static은 그대로 남는다.
- **8. ②** (2단원 16번) 인라인 핸들러에서는 특별 변수 `$event`로 DOM 이벤트에 접근한다. `$event`를 넣는 위치는 상관없다.
- **9. ④** (2단원 19번) `:value`는 데이터 → 화면, `@input`은 화면 → 데이터. 두 방향을 합친 축약형이 v-model이다. 하나만 쓰면 단방향.
- **10. ①** (2단원 22번) `.prevent`는 링크 이동만 막고 전파는 막지 않는다. 그래서 버블링으로 부모의 detectBubble도 호출된다. 부모 호출까지 막으려면 `.stop.prevent`.
- **11. ③** (3단원 2번) computed는 인자를 받을 수 없다. 계산에 외부 값(인자)이 필요하거나 버튼 클릭처럼 "실행"하는 동작이면 method.
- **12. ④** (3단원 10번) 자주 전환하면 v-show, 실행 중 조건이 거의 바뀌지 않으면(로그인 여부에 따른 메뉴) v-if를 권장한다.
- **13. ②** (3단원 14번) 권장: DB 고유 ID, UUID 같은 고유 식별자. 피해야 할 것: 배열 인덱스, 객체 자체. 순서 번호도 결국 자리 번호라 index와 같은 문제가 생긴다.
- **14. ④** (3단원 18번) computed는 값을 만들고, watch는 변화에 반응해 행동한다. 가장 큰 차이는 반환 값의 유무.
- **15. ①** (3단원 20번) 우선순위 A(필수)는 오류 방지를 위해 어떤 경우에도 지킨다. B 적극 권장, C 권장, D 주의 필요.
- **16. ③** (4단원 13번) main.js가 `createApp(App).mount('#app')`을 수행한다. 비유: index.html = 빈 액자, main.js = 액자에 거는 사람, App.vue = 그림.
- **17. ④** (4단원 15번) 브라우저가 처음 받는 유일한 HTML이고 `<div id="app">` 한 곳에 앱이 마운트된다. 이것이 Vue 앱이 SPA인 이유.
- **18. ③** (4단원 18번) 버전 범위를 적는 것은 package.json이다. lock 파일은 확정된 버전을 기록해 다른 환경에서도 같은 구성을 재현한다("상세 내역서").
- **19. ②** (4단원 21번) `<script setup>`에서는 선언만 하면 템플릿에서 자동으로 쓸 수 있다. 요리를 자동으로 서빙대에 올려 주는 방식이라 return 누락 실수가 사라진다.
- **20. ①** (4단원 22번) `^`는 3.x.x 중 3.5.42 이상을 허용한다. 설치 시점마다 실제 버전이 달라질 수 있어서 package-lock.json이 실제 버전을 고정한다.
- **21. ③** (5단원 4번) 부모 템플릿(HTML 속성)에서는 kebab-case, 자식 스크립트(JavaScript)에서는 camelCase로 쓴다.
- **22. ①** (5단원 6번) props는 읽기 전용이라 재할당은 경고와 함께 무시된다. 부모가 업데이트되면 자식의 props는 항상 최신 값으로 갱신된다.
- **23. ②** (5단원 11번) `<ParentItem v-for="item in items" :key="item.id" :my-prop="item" />`처럼 반복 요소를 동적 props로 내려 보낸다.
- **24. ①** (5단원 15번) 첫 번째 인자는 이벤트 이름, 두 번째부터는 전달할 데이터를 순서대로 쓴다. 형식: `$emit(event, ...args)`.
- **25. ④** (5단원 16번) emit의 추가 인자들은 부모 핸들러의 매개변수로 전달된다. 나머지 매개변수 `...args`로 받으면 배열 `[1, 2, 3]`.
- **26. ②** (6단원 11번) 객체를 넘기려면 v-bind(`:`)가 필요하다. ①은 `{ name: 'home' }`이라는 문자열이 그대로 경로가 된다.
- **27. ③** (6단원 21번) replace는 `/user/1` 자리를 `/home`으로 교체한다. 그래서 그 이전 페이지 `/`로 간다. push였다면 `/user/1`로 돌아간다.
- **28. ②** (6단원 22번) route 객체는 읽기 전용·반응형으로 params, query, name을 담는다. router 객체는 push·replace, 가드 등록 같은 제어를 맡는다.
- **29. ④** (6단원 23번) 같은 라우트 안의 이동은 컴포넌트를 재사용해 setup이 다시 실행되지 않는다. ref에는 처음 값만 복사되어 연결이 끊겨 있다.
- **30. ①** (6단원 26번) `false` = 이동 취소(URL이 바뀌었다면 from으로 재설정), route 위치 = 그곳으로 redirect, 반환 없음 = to로 이동.
