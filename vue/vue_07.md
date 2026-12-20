# 7. 16기_파이썬_1207_Vue_State_Management  (정밀 검토판)

> 검토 범위: 전체 93쪽 중 1~93쪽을 모두 넘겨 가며 확인함. 쪽수는 뷰어의 "n / 93" 번호(슬라이드 하단 인쇄 번호)와 일치.
> 이 교재는 SFC/Vite 프로젝트(`create-vue`) 기반이며 `<script setup>` + Composition API(setup store) 방식이다. 따라서 `import ... from 'vue'` 형태가 맞다.

## 한 줄 요약
props/emit만으로는 컴포넌트 계층이 깊어질수록 상태 공유가 복잡해지므로, Vue 공식 상태 관리 라이브러리 **Pinia**의 중앙 저장소(store)를 쓴다. store는 `defineStore()`로 만들고 구성 요소는 state(`ref`) / getters(`computed`) / actions(함수) / 반환 값 / plugin 6가지다. Todo CRUD + 완료 개수 카운팅을 실습하고, `pinia-plugin-persistedstate`로 Local Storage에 상태를 유지한다.

## 전체 흐름 (쪽 순서)
| 쪽 | 내용 |
|---|---|
| 1 | 표지 (Vue State Management, Python) |
| 2~3 | 목차 |
| 4~5 | 학습 시작(Props 5단계 이상 깊어지면?), 학습 목표 |
| 6~13 | 절 State Management: Vue 컴포넌트 구조(State/View/Actions), 단방향 흐름이 무너지는 시점(props 끌어올리기·emit), 해결 방법(Pinia) |
| 14~18 | 절 State management library (Pinia): Pinia 소개, 설치, 설치 후 프로젝트 구조 |
| 19~27 | Pinia 구성요소 6가지: store, state, getters, actions, 반환 값, plugin |
| 28~35 | Pinia 구성 요소 활용: 사전 준비, state, getters, actions, storeToRefs, devtools, `store.count` vs `storeToRefs` 비교 |
| 36~37 | 절 제목 "Pinia 실습"(36), Todo 프로젝트 소개·컴포넌트 트리(37) |
| 38~41 | 제목 "사전 준비"(38), 사전 준비 1/3~3/3(39~41, 컴포넌트 작성·등록) |
| 42~45 | 제목(42), Todo 조회(Read) 1/3~3/3(43~45) |
| 46~52 | 제목(46), Todo 생성(Create) 1/6~6/6(47~52) |
| 53~58 | 제목(53), Todo 삭제(Delete) 1/5~5/5(54~58) |
| 59~66 | 제목(59), Todo 수정(Update) 1/7~7/7(60~66) |
| 67~68 | 제목(67), 수정과 삭제 구현에 대한 2가지 관점(68) |
| 69~71 | 제목(69), Todo 카운팅 — doneTodosCount getter(70~71) |
| 72~79 | 제목 "Local Storage"(72), Local Storage(73~74), pinia-plugin-persistedstate 소개(75)·설정 1/3~3/3(76~78)·persist 동작 흐름(79) |
| 80~83 | 제목 "참고"(80), 제목 "Pinia 활용 시점"(81), 활용 시점 2장(82~83) |
| 84 | 실습 목록 |
| 85~88 | 확인 문제 10개와 정답·해설 |
| 89~92 | 활동 정리 |
| 93 | 마무리(감사합니다) |

## 핵심 개념 (쪽수 포함)

### A. 학습 시작·목표 (2~5쪽)
- **목차(2~3):** State Management / State management library (Pinia): Pinia, Pinia 구조, Pinia 구성 요소 활용 / Pinia 실습: 사전준비, Todo 조회(Read), 생성(Create), 삭제(Delete), 수정(Update), 수정과 삭제 구현 방식, Todo 카운팅, Local Storage / 참고: Pinia 활용 시점.
- **학습 시작(4):** "Props는 훌륭한 도구지만, 컴포넌트 구조가 5단계 이상 깊어진다면 어떨까요?" 데이터를 전달하려고 모든 중간 컴포넌트를 거쳐야 하는 건 너무 복잡. (1) 여러 컴포넌트를 거쳐 데이터를 전달하는 방식은 코드를 **복잡**하게 만든다. (2) 멀리 떨어진 컴포넌트 간 통신은 수많은 emit 이벤트를 낳아 **유지보수를 어렵게** 한다. 이번 시간에는 이 문제 해결을 위해 모든 컴포넌트가 공유하는 중앙 데이터 저장소(store)를 만드는 Pinia 상태 관리 기법을 배운다.
- **학습 목표(5):** ① Props와 Emit 방식의 상태 관리 문제점 설명 ② Pinia의 state, getters, actions 역할 이해 ③ `defineStore` 함수로 중앙 저장소(store) 정의 ④ 컴포넌트에서 Pinia store를 호출해 상태 사용 ⑤ 컴포넌트에서 store의 action을 호출해 state 변경 ⑥ store의 getters로 계산된 값 얻기 ⑦ Pinia 플러그인으로 상태를 Local Storage에 저장.

### B. State Management 이론 (6~13쪽)
- **Vue 컴포넌트 구조 (7~8):** 상태(State), 뷰(View), 기능(Actions)이 **단방향 데이터 흐름**으로 상호작용. 상태 = 앱 구동에 필요한 기본 데이터, 뷰 = 상태를 선언적으로 매핑해 시각화, 기능 = 뷰에서 사용자 입력에 대해 반응적으로 상태를 변경할 수 있게 정의한 동작. (8쪽 그림: 기능 → 상태 → 뷰 순환.)
  ```vue
  <template>
    <!-- 뷰(View) -->
    <div>{{ count }}</div>
  </template>
  <script setup>
  import { ref } from 'vue'
  // 상태(State)
  const count = ref(0)
  // 기능(Actions)
  const increment = function () { count.value++ }
  </script>
  ```
- **단순성(단방향 흐름)이 무너지는 시점 (9~11):** 여러 컴포넌트가 상태를 공유할 때 — (1) 여러 뷰가 동일한 상태에 종속되는 경우 (2) 서로 다른 뷰의 기능이 동일한 상태를 변경시켜야 하는 경우.
  - **(1) 10쪽:** 공유 상태를 공통 조상 컴포넌트로 "끌어올린" 뒤 `props`로 여러 컴포넌트에 전달하는 방법이 있지만, 계층 구조가 깊어질수록 비효율적이고 관리가 어려움. (말풍선: props = 부모 컴포넌트가 자식 컴포넌트에게 데이터를 전달하는 통로.)
  - **(2) 11쪽:** 발신(`emit`)된 이벤트를 통해 상태의 여러 복사본을 변경·동기화하는 방식 → 마찬가지로 관리 패턴이 깨지기 쉽고 유지 관리 못 할 코드가 됨. (말풍선: emit = 자식 컴포넌트가 부모에게 알리는 신호.)
- **해결 방법 (12~13):** 각 컴포넌트의 공유 상태를 추출해 **전역에서 참조할 수 있는 저장소**에서 관리. 이 저장소 역할을 하는 것이 **Pinia**(마스코트 파인애플, 그림에서 "중앙 저장소"=창고). 비유 박스: props-emit은 "목걸이 릴레이"(중간 친구를 모두 거쳐야 함), Pinia는 "교실 게시판"(누구든 직접 가서 보고, 정해진 방법(actions)으로 고침). "Pinia"는 **Vue의 공식 상태 관리 라이브러리**이고, 컴포넌트 트리는 하나의 큰 View가 되어 모든 컴포넌트가 트리 계층 구조에 관계없이 상태에 접근하거나 기능을 사용할 수 있다.

### C. Pinia 소개·설치 (14~18쪽)
- **정의(16):** 여러 컴포넌트가 함께 사용해야 하는 공통 데이터를 **중앙 저장소에서 통합 관리**하도록 돕는 Vue 공식 상태 관리 라이브러리. props나 emit으로 복잡하게 전달할 필요 없이 어떤 컴포넌트든 중앙 저장소에 직접 접근해 데이터를 읽거나 수정.
- **설치(17):** `create-vue`로 프로젝트 생성 시 Pinia를 추가한다.
  ```
  npm create vue@latest
  → Project name (target directory): vue-project
  → Select features to include in your project: (↑/↓ to navigate, space to select, a to toggle all, enter to confirm)
     TypeScript / JSX Support / Router (SPA development) / Pinia (state management) / Vitest / End-to-End Testing / ESLint / Prettier
  ```
  - 기능 선택(Select features)에서 Pinia는 **space로 체크해야 선택됨**(enter만 누르면 Pinia 없이 생성).
  - 마지막 질문(Skip all example code ...?)은 **Yes**(stores/counter.js 예시는 그대로 남음).
- **설치 후 구조(18):** `src/` 아래에 **`stores/` 폴더가 새로 생성**되고 그 안에 `counter.js`가 있음. (나머지: public, App.vue, main.js, .gitignore, index.html, jsconfig.json, package.json, README.md, vite.config.js)

### D. Pinia 구성 요소 6가지 (19~27쪽)
- **(20)** 구성 요소: 1. store 2. state 3. getters 4. actions 5. 반환 값 6. plugin
- **store 구조 한눈에(21):** `state = ref`, `getters = computed`, `actions = function / return` 한 것만 컴포넌트에서 사용. 해부도: `defineStore('counter', () => { ... })` 안에 state(`const count = ref(0)`), getters(`const double = computed(...)`), actions(`function increment() {}`), `return { count, double, increment }` ← **반환한 것만 공개**. `useCounterStore()`로 꺼내 ComponentA(`store.count`, `store.increment()`), ComponentB(깊이 무관, `store.double`)가 **같은 store 인스턴스를 공유** → 한 곳에서 바꾸면 모두 갱신.
- **1. store(22):** 공통 데이터를 관리하는 중앙 저장소. 모든 컴포넌트가 공유하는 상태와 기능이 작성됨.
  - `defineStore()`의 **반환 값**(store를 꺼내는 함수)을 담는 변수 이름은 **`use...Store`** 패턴 권장(예: `useCounterStore`).
  - `defineStore()`의 **첫 번째 인자**는 애플리케이션 전체에 걸쳐 사용하는 **store의 고유 ID**.
  - 참고: 생성된 코드의 `function` 선언문과 수업의 `const` 함수 표현식(`const increment = function () {}`)은 동작이 같음. 수업에서는 `const` 방식 사용.
  ```js
  // stores/counter.js
  import { ref, computed } from 'vue'
  import { defineStore } from 'pinia'

  export const useCounterStore = defineStore('counter', () => {
    const count = ref(0)
    const doubleCount = computed(() => count.value * 2)
    function increment() { count.value++ }
    return { count, doubleCount, increment }
  })
  ```
- **2. state(23):** 중앙 저장소에 저장되는 **반응형 상태(데이터)**. 값(`count`)을 변경하면 이 데이터를 사용하는 모든 컴포넌트의 화면이 알아서 업데이트. **`ref()`와 같은 역할.** (말풍선: ref() = 값(모든 타입)을 반응형으로 만드는 Vue 함수.)
- **3. getters(24):** 계산된 값. state를 기반으로 파생된 값을 정의. **`computed()`와 똑같은 역할.** (말풍선: computed() = 원본 데이터가 바뀔 때만 값을 알아서 다시 계산하는 ref.) 예: `const doubleCount = computed(() => count.value * 2)`
- **4. actions(25):** state를 변경하는 역할. **`methods`와 같은 역할.** (말풍선: methods = 클릭 같은 이벤트에 반응해 특정 로직을 실행시키는 함수.) 예: `function increment() { count.value++ }`
- **5. 반환 값(26):** pinia의 상태들을 사용하려면 **반드시 반환**해야 함. **반환하지 않은 ref는 Pinia의 state가 아님**(DevTools 표시·persist 저장 대상에서 빠짐). 예: `return { count, doubleCount, increment }`
- **6. plugin(27):** 애플리케이션의 상태 관리에 필요한 추가 기능을 제공하거나 확장하는 도구/모듈. 상태 관리를 더 간편하고 유연하게 해 주며 패키지 매니저로 설치한 뒤 별도 설정을 통해 추가. 예) 모든 스토어의 상태를 자동으로 `localStorage`에 저장하고 복원해 주는 플러그인 — 등록하면 스토어 state 값이 변경될 때마다 브라우저 localStorage에 자동 저장되어, 페이지를 새로고침해도 값이 초기화되지 않고 유지. ("마지막 챕터에서 학습 예정" 표시.)

### E. Pinia 구성 요소 활용 (28~35쪽)
- **사전 준비(29):** `src/components` 폴더를 만들고 `CounterExample.vue` 작성 → `App.vue`의 기존 내용을 지우고 `CounterExample`을 등록 → 이후 코드는 모두 `CounterExample.vue`에 작성.
  ```vue
  <!-- CounterExample.vue -->
  <template><div><h2>Pinia 구성 요소 활용</h2></div></template>
  <script setup></script>

  <!-- App.vue -->
  <template><CounterExample /></template>
  <script setup>
  import CounterExample from '@/components/CounterExample.vue'
  </script>
  ```
- **state 활용(30):** 각 컴포넌트 깊이에 관계없이 **store 인스턴스로 state에 접근**해 직접 읽고 쓸 수 있음. **store에 state를 정의하지 않았다면 컴포넌트에서 새로 추가할 수 없음.**
  ```js
  // CounterExample.vue
  import { useCounterStore } from '@/stores/counter'
  const store = useCounterStore()
  // state 참조 및 변경
  console.log(store.count)
  const newNumber = store.count + 1
  store.count++   // 직접 변경도 가능
  ```
  ```html
  <p>state : {{ store.count }}</p>
  ```
- **getters 활용(31):** store의 모든 getters도 state처럼 직접 접근. `console.log(store.doubleCount)` / `<p>getters : {{ store.doubleCount }}</p>`
- **actions 활용(32):** store의 모든 actions도 직접 접근·호출. `store.increment()` / `<button @click="store.increment()">+++</button>`. 참고: **getters와 달리 state 조작, 비동기, API 호출이나 다른 로직을 진행할 수 있음.** 추후 actions 안에서 axios로 Django 서버에 요청하고 응답을 state에 저장하게 됨.
- **storeToRefs(33):** store를 그냥 **구조분해하면 값만 복사되어 반응형이 끊김**(원본이 바뀌어도 그대로). 구조분해하려면 `storeToRefs()`로 꺼낸다(**actions는 그냥 구조분해**해도 됨).
  ```js
  import { storeToRefs } from 'pinia'
  import { useCounterStore } from '@/stores/counter'
  const store = useCounterStore()

  // (X) 값만 복사됨 => count가 바뀌어도 화면 그대로
  // const { count, doubleCount } = store

  // (O) state-getters는 storeToRefs로 꺼내기 (반응형 유지)
  const { count, doubleCount } = storeToRefs(store)

  // (O) actions(함수)는 그냥 구조분해해도 됨
  const { increment } = store
  ```
  ```html
  <p>{{ count }} / {{ doubleCount }}</p>
  <button @click="increment">+++</button>
  ```
  참고: Router 교재의 "route 값을 사용하는 3가지 방법"과 같은 원리 — 반응형 객체에서 값을 꺼내 복사하면 연결이 끊김.
- **Vue devtools 확인(34):** 화면에 `state : 1`, `getters : 2`, `+++` 버튼. devtools의 **Pinia 탭** → Pinia (root) → `counter` store: state에 `counter: Reactive / count: 1 (Ref)`, getters에 `counter: Object / doubleCount: 2`. (캡처 기준 App 1 · Vue 3.3.4.)
- **`store.count` vs `storeToRefs` 비교(35):** 두 방식 모두 반응형이 유지됨 — 어느 쪽이 더 좋은 것이 아니라 **쓰임새가 다름.**

  | 구분 | `store.count` | `storeToRefs(store)` |
  |---|---|---|
  | 출처 | 바로 보임(공유 state임이 명확) | count만 보여 지역 변수와 헷갈릴 수 있음 |
  | 템플릿 | `{{ store.count }}` | `{{ count }}` (짧음) |
  | 스크립트 | `store.count++` (.value 없음) | `count.value++` (.value 필요) |
  | 준비 코드 | 없음 | import + 구조분해 한 줄 |
  | store 여러 개 | `todoStore.todos`처럼 구분이 쉬움 | 이름이 겹치면 별칭 필요 |
  | 어울리는 상황 | 대부분의 컴포넌트 | 같은 store 값을 여러 번 쓸 때 |

  **주의:** `storeToRefs`로 꺼낸 값은 ref → 스크립트에서 `.value` 필요(`store.count`는 Pinia가 풀어 주므로 `.value` 없음). **TIP:** 수업 실습은 `store.`으로 접근(출처가 분명하고 `.value`를 신경 쓰지 않아도 됨), 구조분해하고 싶을 때만 `storeToRefs` 사용.

### F. Pinia 실습: Todo 프로젝트 (36~71쪽)
- **개요(37):** Pinia를 활용한 Todo 프로젝트 — 1. Todo CRUD 구현 2. Todo 개수 계산(완료된 Todo 개수). 컴포넌트 트리: `App` → `TodoForm`, `TodoList` → `TodoListItem`. 화면: "Todo Project / 완료된 Todo 개수 : 1 / 항목들(체크박스+삭제 버튼) / 입력창+추가".
- **사전 준비 (38~41):**
  - (39) `TodoListItem`, `TodoList` 컴포넌트 작성 후 `TodoListItem`을 `TodoList`에 등록. (TodoListItem.vue는 `<div>TodoListItem</div>`, TodoList.vue는 `<TodoListItem />`을 import해 사용.)
  - (40) `TodoForm` 컴포넌트 작성, `App`에 `TodoList`, `TodoForm` 등록. App.vue 템플릿은 `<div>` 안에 (생략 `…`) `<hr>` `<h1>Todo Project</h1>` `<TodoList />` `<TodoForm />` 순이고, script에서 `TodoForm`, `TodoList`를 `@/components/...vue`에서 import. (TodoForm.vue는 우선 `<div>TodoForm</div>`.) 이 단계 화면: "Todo Project / TodoListItem / TodoForm" 텍스트만 보임.
  - (41) 컴포넌트 구성 확인: devtools Components에 `<App>` → `<TodoList>`(→ `<TodoListItem>`), `<TodoForm>`.
- **Todo 조회(Read) (42~45):**
  - (43) `stores/todo.js`를 만들고 임시 `todos` 목록 state 정의. (`counter.js`는 구성 요소 학습용 예시, Todo는 `todo.js` / `useTodoStore`로 새로 작성.)
    ```js
    // stores/todo.js
    import { ref, computed } from 'vue'
    import { defineStore } from 'pinia'

    export const useTodoStore = defineStore('todo', () => {
      const todos = ref([
        { id: 1, text: '할 일 1', isDone: false },
        { id: 2, text: '할 일 2', isDone: false }
      ])
      return { todos }
    })
    ```
  - (44) store의 `todos` state를 참조하고 하위 컴포넌트 `TodoListItem`을 **반복(`v-for`)**하면서 개별 todo를 props로 전달. (말풍선: v-for = 배열 형태의 특정 HTML 요소를 반복해서 그리는 방법.)
    ```vue
    <!-- TodoList.vue -->
    <script setup>
    import TodoListItem from '@/components/TodoListItem.vue'
    import { useTodoStore } from '@/stores/todo'
    const store = useTodoStore()
    </script>
    <template>
      <div>
        <TodoListItem v-for="todo in store.todos" :key="todo.id" :todo="todo" />
      </div>
    </template>
    ```
  - (45) props 정의 후 출력 확인. 참고: `label`의 `for`는 체크박스의 `id`를 가리킴 → todo마다 다른 id를 만들어 label을 눌러도 체크되도록 작성.
    ```vue
    <!-- TodoListItem.vue -->
    <template>
      <div>
        <input type="checkbox" :id="`todo-${todo.id}`">
        <label :for="`todo-${todo.id}`">{{ todo.text }}</label>
        <button>삭제</button>
      </div>
    </template>
    <script setup>
    defineProps({ todo: Object })
    </script>
    ```
- **Todo 생성(Create) (46~52):**
  - (47) `addTodo` 액션 정의. 참고: `Date.now()` = 현재 시각(밀리초) → 새로고침해도 겹치지 않는 id. `let id = 0` 방식은 새로고침하면 0부터 다시 시작 → **Local Storage에 저장된 todo와 id가 겹침.**
    ```js
    // stores/todo.js
    const addTodo = function (todoText) {
      todos.value.push({ id: Date.now(), text: todoText, isDone: false })
    }
    return { todos, addTodo }
    ```
  - (48) `TodoForm`에서 입력값을 **양방향 바인딩(`v-model`)**으로 반응형 변수에 할당. (말풍선: v-model = 폼 요소와 데이터를 양방향으로 묶어 실시간으로 동기화.) `const todoText = ref('')`, `<form><input type="text" v-model="todoText"><input type="submit"></form>`
  - (49) `submit` 이벤트 발생 시 입력값(`todoText.value`)을 store의 `addTodo`에 전달해 호출. `<form @submit.prevent="createTodo">`, `const createTodo = function () { store.addTodo(todoText.value) }`
  - (50) todo 추가 후 `todoText`를 빈 문자열로 초기화(**v-model이 input도 함께 비움**): `todoText.value = ''` // 데이터를 비우면 v-model이 화면도 비움.
  - (51) 결과 확인: Todo Project 화면에 항목 4개(할 일1, 할 일2, Vue 공부, Vue 복습)와 삭제 버튼, 입력창+추가 버튼. devtools에서 `todoText: ""`(Ref), Pinia state의 `todos: Array[4]` 확인.
  - (52) `<form @submit.prevent="store.addTodo(todoText)">`처럼 store의 `addTodo`를 **직접 호출해도 되지만, 굳이 `createTodo`를 만들어 호출하는 이유 = addTodo 호출 전후로 추가 로직을 작성할 수 있기 때문.**
    ```js
    const createTodo = function () {
      if (todoText.value.trim() === '') return   // 호출 전: 빈 입력 막기
      store.addTodo(todoText.value)
      todoText.value = ''                        // 호출 후: 입력창 비우기
    }
    ```
- **Todo 삭제(Delete) (53~58):**
  - (54) 특정 todo를 삭제하는 `deleteTodo` 액션 정의(처음엔 `console.log('delete')`만 출력, `return { todos, addTodo, deleteTodo }`).
  - (55) 각 todo의 버튼 클릭 시 선택된 todo의 **id를 인자로 전달**해 컴포넌트의 `deleteTodo` 메서드 호출 → 이 메서드가 전달받은 인자를 store의 `deleteTodo`에 넘겨 호출. `<button @click="deleteTodo(todo.id)">삭제</button>`, `const deleteTodo = function (selectedId) { store.deleteTodo(selectedId) }`
  - (56) 삭제 로직 구현의 두 방법: **방법 1 `findIndex`로 하나만 찾아서 삭제**, **방법 2 `filter`로 삭제하지 않아도 되는 것들만 모아서 재생성.** → 위 방법 중 하나로 구현한 뒤 결과 확인.
  - (57) 방법 1: 인덱스를 찾은 뒤 해당 위치에서 1개만 제거.
    ```js
    const deleteTodo = function (selectedId) {
      const index = todos.value.findIndex((todo) => todo.id === selectedId)
      todos.value.splice(index, 1)
    }
    ```
  - (58) 방법 2: `todos.value = todos.value.filter((todo) => todo.id !== selectedId)`
- **Todo 수정(Update) (59~66):**
  - (60) 목표 1: 각 todo 상태의 `isDone` 속성을 변경해 완료 유무 처리. 목표 2: 완료된 todo에 취소선 스타일 적용. `updateTodo` 액션 정의(처음엔 `console.log('update')`, `return { todos, addTodo, deleteTodo, updateTodo }`).
  - (61) 체크박스 클릭(`change`) → `updateTodo(todo.id)` → `store.updateTodo` 호출. `:checked="todo.isDone"`, `@change="updateTodo(todo.id)"`. 참고: 삭제 버튼과 같은 패턴(이벤트 → store의 action 호출). **`:checked`는 화면에 보여 주기만 하고, 실제 변경은 store가 담당.**
  - (62) **왜 체크박스에 `v-model`을 쓰지 않을까?** `todo`는 부모에게 받은 props → 자식에서 직접 바꾸면 안 됨(읽기 전용). 객체 props라 `v-model="todo.isDone"`도 경고 없이 동작하지만 store의 원본을 컴포넌트가 몰래 바꾸는 셈. 보여 주기는 `:checked`, 변경은 store의 action → 체크 상태를 store 한 곳에서만 관리.
    ```html
    <!-- (X) props 객체를 컴포넌트에서 직접 변경 -->
    <input type="checkbox" v-model="todo.isDone">
    <!-- (O) 보여 주기는 :checked, 변경은 action -->
    <input type="checkbox" :checked="todo.isDone" @change="updateTodo(todo.id)">
    ```
    참고: Component State Flow 교재의 "객체 props는 내부 값을 바꾸면 부모 원본도 바뀜"(Props 특징 TIP)과 같은 원리.
  - (63) 수정 로직 구현: **방법 1 `forEach`로 하나만 찾아서 수정**, **방법 2 `map`으로 수정해야 하는 항목을 찾아 수정하고 수정한 객체를 사용.**
  - (64) 방법 1: 순회 도중 일치 항목을 찾으면 직접 속성 변경.
    ```js
    const updateTodo = function (selectedId) {
      todos.value.forEach((todo) => {
        if (todo.id === selectedId) { todo.isDone = !todo.isDone }
      })
    }
    ```
  - (65) 방법 2: `map`으로 **새 배열**을 만들고, 수정할 항목은 **전개 구문(`...`)으로 새 객체**를 만들어 사용. 모든 항목을 순회하며 ID가 일치하면 새 객체를 리턴.
    ```js
    const updateTodo = function (selectedId) {
      todos.value = todos.value.map((todo) => {
        if (todo.id === selectedId) {
          return { ...todo, isDone: !todo.isDone }   // 새 객체
        }
        return todo
      })
    }
    ```
  - (66) todo 객체의 `isDone` 값에 따라 **스타일 바인딩**: `<style scoped> .is-done { text-decoration: line-through; } </style>`, `<label :for="`todo-${todo.id}`" :class="{ 'is-done': todo.isDone }">{{ todo.text }}</label>`. devtools에서 해당 todo의 `isDone: true` 확인.
- **수정과 삭제 구현에 대한 2가지 관점 (67~68):** 1. **In-place 방식**(하나만 수정/삭제): 배열 전체를 재생성하지 않고 필요한 항목만 바로 수정 또는 제거. 2. **전체 배열 재생성 방식**: 배열을 순회하면서 특정 조건을 만족하지 않으면 누락하거나, 필요한 변경을 반영해 새 배열을 만든 뒤 기존 배열에 재할당. → 두 접근 모두 성능·가독성 면에서 큰 차이가 없는 경우가 많지만 프로젝트나 팀 컨벤션에 따라 달라질 수 있음. → 중요한 것은 **무엇을 의도하는지(단일 항목 수정/삭제 vs 전체 재생성)를 명확히 알고 선택**하는 것. (대응: 삭제의 findIndex+splice / 수정의 forEach = In-place, 삭제의 filter / 수정의 map = 재생성.)
- **Todo 카운팅 (69~71):**
  - (70) 완료된 todo의 개수를 반환하는 getter `doneTodosCount`(computed):
    ```js
    const doneTodosCount = computed(() => {
      const doneTodos = todos.value.filter((todo) => todo.isDone)
      return doneTodos.length
    })
    return { todos, addTodo, deleteTodo, updateTodo, doneTodosCount }
    ```
  - (71) `App` 컴포넌트에서 getter 참조: `import { useTodoStore } from '@/stores/todo'`, `const store = useTodoStore()`, `<h2>완료된 Todo 개수 : {{ store.doneTodosCount }}</h2>`. 화면: "완료된 Todo 개수 : 1".

### G. Local Storage (72~79쪽)
- **Local Storage(73):** 브라우저 내에 **key-value 쌍을 저장하는 웹 스토리지 객체.** 웹 브라우저에 데이터를 영구적으로 저장할 수 있는 '개인 하드디스크' 같은 공간. 사용자가 직접 삭제하지 않는 한 브라우저를 껐다 켜거나 컴퓨터를 재부팅해도 데이터가 남음. 주로 사용자의 설정(다크 모드, 언어 등)처럼 서버와 상관없이 브라우저에만 기억해두면 되는 정보를 저장하는 데 사용.
- **특징(74):** 페이지를 새로 고침하고 브라우저를 다시 실행해도 데이터 유지 / **쿠키와 다르게 네트워크 요청 시 서버로 전송되지 않음** / 여러 탭이나 창 간에 데이터 공유 가능. **주의:** 같은 사이트의 JavaScript라면 누구나 읽을 수 있음 → **비밀번호 같은 민감 정보는 저장하지 않기.** (말풍선: 쿠키 = 서버가 사용자를 기억하려고 브라우저에 남기는 정보.) **사용 목적:** 사용자 설정, 상태 정보, 캐시 데이터 등을 클라이언트 측에서 보관해 웹사이트 성능을 높이고 사용자 경험을 개선하기 위함.
- **pinia-plugin-persistedstate(75):** Pinia의 플러그인 중 하나. 웹 애플리케이션의 상태(state)를 브라우저의 local storage나 session storage에 영구적으로 저장하고 복원하는 기능 제공. 공식 문서: https://prazdevs.github.io/pinia-plugin-persistedstate/
- **설정 1/3 — npm 설치 및 등록(76):** `$ npm i pinia-plugin-persistedstate`
  ```js
  // main.js
  import piniaPluginPersistedstate from 'pinia-plugin-persistedstate'

  const app = createApp(App)
  const pinia = createPinia()
  pinia.use(piniaPluginPersistedstate)

  // app.use(createPinia())   ← 기존 방식은 주석 처리
  app.use(pinia)
  app.mount('#app')
  ```
- **설정 2/3(77):** `defineStore()`의 **3번째 인자**로 관련 객체 추가.
  ```js
  // stores/todo.js
  export const useTodoStore = defineStore('todo', () => {
    …
    return { todos, addTodo, deleteTodo, updateTodo, doneTodosCount }
  }, { persist: true })
  ```
- **설정 3/3(78):** (화면 왼쪽: "완료된 Todo 개수 : 2", 체크박스 항목 5개(2개 체크, 일부 글자는 판독 불가) + 입력창. 오른쪽 devtools에서 Application 탭 → Local Storage → `http://localhost:5173` 선택, `todo` 키 행과 아래쪽 값 미리보기(todos 배열 각 항목 `{id, text, isDone}`)가 빨간 박스로 강조됨.) 적용 결과는 개발자도구 → Application → Local Storage에서 확인. 브라우저의 Local Storage에 저장되는 `todos` state를 확인(localhost:5173 아래 key `todo`, 값이 todos 배열 JSON).
- **persist 동작 흐름(79):** state 변경 시 Local Storage에 **자동 저장**, 새로고침 시 store 생성과 함께 **복원**. ① store state(`todos = [ ... ]`)의 값 변경(addTodo 등) → ② 자동 저장: 플러그인이 `{ persist: true }`인 store만 JSON 문자열로 변환 → Local Storage(`key: todo`, `value: {"todos":[...]}`). 새로고침 시 메모리의 state는 초기화(`ref([])`) 상태로 다시 생성 → ③ 복원: store 생성 시 플러그인이 Local Storage 값을 읽어 state에 다시 채움 ⇒ 화면 유지.

### H. 참고: Pinia 활용 시점 (80~83쪽)
- **이제 모든 데이터를 store에서 관리해야 할까?(82):** Pinia를 쓴다고 모든 데이터를 state에 넣어야 하는 것은 아님. 컴포넌트 내부에서만 쓰는 데이터까지 Pinia로 관리하면 **코드가 불필요하게 복잡해짐.** pass props, emit event를 함께 사용해 앱을 구성해야 함. 단순한 부모-자식 데이터 전달은 Pinia보다 props가 더 간단하고 직관적. → 상황에 따라 적절히 사용.
- **그러면 Pinia, 언제 사용해야 할까?(83):** Pinia는 공유된 상태 관리에 유용하지만 구조적 개념을 이해하고 시작하는 비용이 큼. 앱이 **단순하다면 Pinia가 없는 것이 더 효율적**일 수 있음. 그러나 **중대형 규모의 SPA**를 구축하는 경우 Pinia는 자연스럽게 선택할 수 있는 단계가 옴. 결과적으로 적절한 상황에서 활용했을 때 효용을 극대화. (말풍선: SPA = 하나의 페이지 안에서 내용만 바꿔가며 보여주는 웹 앱.)

### I. 실습 목록 (84쪽)
- Pinia: 2768. Pinia를 활용한 상태 관리하기 1 / 2769. Pinia를 활용한 상태 관리하기 2 / 3109. 재고 관리 애플리케이션 만들기 – 상품 목록 관리 / 3110. 재고 관리 애플리케이션 만들기 – 상품 개수 관리 및 상품 삭제
- Local Storage: 2774. 쇼핑 카트 기능 구현하기 – local storage 활용하기

## 문법·API 표
| 항목 | 설명 | 쪽 |
|---|---|---|
| `defineStore(id, setupFn, options?)` | store 정의. 1번째 인자=store 고유 ID, 2번째=setup 함수(ref/computed/function 선언 후 return), 3번째=옵션 객체(예 `{ persist: true }`) | 22, 77 |
| `useXxxStore()` | `defineStore` 반환 함수. `use...Store` 이름 권장. 호출하면 store 인스턴스 | 22, 30 |
| state = `ref()` | 반응형 상태. `store.count`로 접근·직접 변경 가능. 반환(return)해야 state로 인정 | 23, 26, 30 |
| getters = `computed()` | state 기반 계산값. `store.doubleCount`로 접근 | 24, 31 |
| actions = 함수 | state 변경, 비동기·API 호출 등 로직 가능. `store.increment()`로 호출 | 25, 32 |
| `return { ... }` | 반환하지 않으면 Pinia state가 아님(DevTools·persist 제외) | 26 |
| `storeToRefs(store)` | state/getters를 반응형 유지한 채 구조분해(스크립트에서 `.value` 필요). actions는 그냥 구조분해 | 33, 35 |
| `pinia.use(plugin)` | 플러그인 등록(main.js). `app.use(pinia)` | 76 |
| `pinia-plugin-persistedstate` | `npm i`, `persist: true`로 Local Storage 자동 저장/복원 | 75~79 |
| `Date.now()` | todo id로 사용(새로고침해도 겹치지 않음) | 47 |
| 배열 메서드 | 삭제: `findIndex`+`splice` / `filter`. 수정: `forEach` / `map`+전개 구문. 카운팅: `filter(...).length` | 57~58, 64~65, 70 |

## 직접 만든 예제 (교재와 같은 SFC / `<script setup>` / Vite 방식)
> [보충] 교재 내용을 바탕으로 정리한 최소 예제. 교재 코드와 같은 구조이며 파일명은 교재 기준.
```js
// src/stores/todo.js
import { ref, computed } from 'vue'
import { defineStore } from 'pinia'

export const useTodoStore = defineStore('todo', () => {
  const todos = ref([])
  const addTodo = function (text) {
    todos.value.push({ id: Date.now(), text, isDone: false })
  }
  const deleteTodo = function (id) {
    todos.value = todos.value.filter((t) => t.id !== id)
  }
  const updateTodo = function (id) {
    todos.value = todos.value.map((t) => t.id === id ? { ...t, isDone: !t.isDone } : t)
  }
  const doneTodosCount = computed(() => todos.value.filter((t) => t.isDone).length)
  return { todos, addTodo, deleteTodo, updateTodo, doneTodosCount }
}, { persist: true })
```
```vue
<!-- 컴포넌트에서 사용 -->
<script setup>
import { storeToRefs } from 'pinia'
import { useTodoStore } from '@/stores/todo'
const store = useTodoStore()
const { doneTodosCount } = storeToRefs(store)   // getter는 storeToRefs
const { addTodo } = store                       // action은 그냥 구조분해
</script>
<template>
  <p>완료: {{ doneTodosCount }} / {{ store.todos.length }}</p>
  <button @click="addTodo('새 할 일')">추가</button>
</template>
```

## 헷갈리기 쉬운 점
- state / getters / actions = 각각 `ref` / `computed` / `methods`(함수)와 같은 역할. 세 가지 모두 **`return`에 넣어야** 컴포넌트에서 쓰고 persist·DevTools 대상이 됨(26쪽).
- store를 그냥 구조분해하면 반응형이 끊김. state/getters는 `storeToRefs`, actions는 그냥 구조분해(33쪽). `storeToRefs` 값은 스크립트에서 `.value`, `store.count`는 `.value` 없음(35쪽).
- `store`에 정의하지 않은 state는 컴포넌트에서 새로 추가할 수 없음(30쪽).
- 체크박스 상태 변경은 `v-model="todo.isDone"`이 아니라 `:checked` + `@change`로 action 호출(props 원본 직접 수정 금지, 62쪽).
- `todo.id`는 `Date.now()` 사용 — `let id = 0`은 새로고침·Local Storage 복원 시 id가 겹침(47쪽).
- Local Storage는 서버로 전송되지 않지만 같은 사이트 JS가 읽을 수 있으므로 민감 정보 저장 금지(74쪽).
- `persist: true`는 `defineStore()`의 **3번째 인자**이고, 플러그인 등록은 `main.js`에서 `pinia.use()` 후 `app.use(pinia)`(76~77쪽). `app.use(createPinia())`는 주석 처리.
- Pinia에는 `mutations`가 없음(확인 문제 6번 보기 d는 오답 보기).
- 모든 데이터를 store에 넣을 필요는 없음. 컴포넌트 내부 데이터·단순 부모-자식 전달은 props(82쪽).

## 확인 문제 원문 (85~87쪽, 10문항)
(배너: "각 문제에 올바른 답안을 생각해봅시다". 85쪽 1~4번, 86쪽 5~8번, 87쪽 9~10번.)
1. (85쪽) Props와 Emit만 쓸 때의 문제점은? a) 데이터 전달이 불가능함 b) 컴포넌트 재사용이 어려움 c) 구조가 깊어지면 관리가 복잡함 d) 상태 변경을 감지할 수 없음
2. (85쪽) Vue의 공식 상태 관리 라이브러리는 무엇인가요? a) Vuex b) Pinia c) Redux d) Zustand
3. (85쪽) Pinia에서 중앙 저장소를 정의하는 함수는? a) createStore() b) useStore() c) defineStore() d) getStore()
4. (85쪽) 중앙 저장소에 저장되는 반응형 데이터는 무엇인가요? a) state b) getters c) actions d) plugin
5. (86쪽) state를 기반으로 계산된 값을 만드는 것은? a) state b) getters c) actions d) methods
6. (86쪽) state를 변경하는 메서드는 무엇인가요? a) state b) getters c) actions d) mutations
7. (86쪽) 컴포넌트에서 store의 state에 접근하는 방법은? a) store.state.count b) store.count c) store.getCount() d) this.store.count
8. (86쪽) 컴포넌트에서 store의 actions를 호출하는 방법은? a) store.increment b) store.increment() c) store.actions.increment() d) store.dispatch('increment')
9. (87쪽) Pinia의 상태를 브라우저를 껐다 켜도 유지하는 방법은? a) 쿠키(Cookie)에 저장 b) 세션 스토리지(Session Storage)에 저장 c) 로컬 스토리지(Local Storage)에 저장 d) 서버 데이터베이스에 저장
10. (87쪽) pinia-plugin-persistedstate를 적용하는 방법은? a) defineStore의 옵션으로 persist: true 추가 b) createApp의 옵션으로 persist: true 추가 c) main.js에서 app.persist() 호출 d) useStore 호출 시 인자로 persist 전달

## 정답과 해설 (88쪽)
| 번호 | 정답 | 해설(교재) |
|---|---|---|
| 1 | c) 구조가 깊어지면 관리가 복잡함 | 여러 컴포넌트를 거쳐 데이터를 전달(Props drilling)하는 것은 비효율적이고 코드를 복잡하게 만든다. |
| 2 | b) Pinia | Pinia는 Vue 팀에서 공식적으로 권장하는 상태 관리 라이브러리로, 여러 컴포넌트의 상태를 중앙에서 관리한다. |
| 3 | c) defineStore() | `defineStore()` 함수를 사용하여 고유 ID와 함께 새로운 중앙 저장소(store)를 정의한다. |
| 4 | a) state | state는 `ref()`로 정의되며, 여러 컴포넌트가 공유하는 핵심 원본 데이터이다. |
| 5 | b) getters | getters는 `computed()`와 같이 state 값에 의존하여 계산된 값을 반환하며, 캐싱 기능을 가진다. |
| 6 | c) actions | actions는 state를 변경하는 로직을 함수 형태로 정의하며, 비동기 로직도 포함할 수 있다. |
| 7 | b) store.count | `useCounterStore()`처럼 `defineStore`가 반환한 함수로 가져온 store 인스턴스를 통해 state, getters, actions에 직접 접근할 수 있다. |
| 8 | b) store.increment() | actions에 정의된 함수는 store 인스턴스의 메서드처럼 직접 호출하여 사용한다. |
| 9 | c) 로컬 스토리지(Local Storage)에 저장 | `pinia-plugin-persistedstate` 플러그인을 사용하여 Pinia 상태를 로컬 스토리지에 영구적으로 저장할 수 있다. |
| 10 | a) defineStore의 옵션으로 persist: true 추가 | 플러그인 설치 후, 상태를 유지하고 싶은 `defineStore`의 세 번째 인자로 `{ persist: true }`를 전달한다. |

(정답 요약줄: 1. c  2. b  3. c  4. a  5. b  6. c  7. b  8. b  9. c  10. a)

## 활동 정리 (89~92쪽)
- **핵심 키워드 표(89):**

  | 개념 | 설명 | 예시 |
  |---|---|---|
  | 상태 관리 | 여러 컴포넌트의 공유 상태를 관리 | Props, emit 혹은 중앙 저장소 사용 |
  | Pinia | Vue의 공식 상태 관리 라이브러리 | 중앙 저장소(store)를 제공 |
  | defineStore | 중앙 저장소(store)를 정의하는 함수 | `defineStore('counter', () => {})` |
  | state | 중앙 저장소의 반응형 데이터 | `const count = ref(0)` |
  | getters | state를 기반으로 한 계산된 속성 | `const double = computed(() => {})` |
  | actions | state를 변경하는 메서드 | `function increment() {}` |
  | 상태 유지 (Pinia) | Pinia 상태를 Local Storage에 저장 | `{ persist: true }` 옵션 사용 |
- **오늘 공부한 내용 요약 및 정리(90~91):**
  - Pinia: Vue의 공식 상태 관리 라이브러리로, 컴포넌트들이 공유하는 상태를 관리하기 위한 중앙 저장소(store)를 제공. Pinia를 쓰면 어떤 컴포넌트든 props나 emit 없이 중앙 저장소에 직접 접근해 상태를 읽거나 변경 가능. `defineStore()`로 store를 정의하며, store는 세 가지 핵심 요소로 구성.
    - state: `ref()`로 정의된 반응형 데이터로, 여러 컴포넌트가 공유하는 상태의 원본.
    - getters: `computed()`로 정의되며, state 기반 계산된 값으로 state 원본에 의존하기 때문에 **캐싱(caching) 기능**이 존재.
    - actions: `function`으로 정의되며 state를 변경하는 메서드. 비동기 로직을 포함 가능.
  - State Persistence: Pinia의 상태는 기본적으로 **메모리에 저장**되므로 페이지를 새로고침하면 초기화.
    - pinia-plugin-persistedstate: Pinia 상태를 브라우저의 Local Storage에 자동 저장하여 새로고침해도 데이터가 유지되도록 하는 플러그인.
    - Local Storage: 브라우저를 닫았다 열어도 데이터가 사라지지 않는 영구적인 웹 스토리지 객체. 플러그인을 설치하고 main.js에 등록한 후, defineStore의 세 번째 인자로 `{ persist: true }` 옵션을 추가하면 해당 store의 상태가 자동으로 Local Storage에 저장.
- **마무리 질문(92):** "Props는 훌륭한 도구지만, 컴포넌트 구조가 5단계 이상 깊어진다면 어떨까요?" → 데이터를 전달하려고 모든 중간 컴포넌트를 거쳐야 하는 건 너무나 복잡. 우리는 Pinia라는 중앙 저장소를 활용해 문제 해결 방법을 학습했고, 이로써 컴포넌트 구조에 얽매이지 않고 앱 전체의 상태를 일관되고 효율적으로 관리하는 방법을 배웠다.
  ```js
  import { useCounterStore } from '@/stores/counter'
  const store = useCounterStore()
  // 이제 store.count, store.increment() 등으로 직접 접근!
  ```
- **93쪽:** "감사합니다" 마무리 슬라이드.

## 이 노트의 한계 / 신뢰도
- 모든 쪽(1~93)을 스크린샷으로 순서대로 읽음. 코드 중 작은 글씨 부분(예: 45·61·62쪽의 템플릿 코드, 51·66·78쪽의 devtools 캡처)은 교재 캡처 해상도 때문에 일부 세부 값(devtools 내부 값 등)만 대략적으로 옮김.
- [확인 필요: 78쪽] Local Storage 캡처 하단 콘솔 로그의 문구는 scale을 올려 재확인했으나 캡처 자체 해상도가 낮아 읽을 수 없음(본문 설명에는 영향 없음).
- [확인 필요: 51쪽, 66쪽] devtools 캡처 안의 세부 수치(배열 항목 상세)는 해상도 때문에 요약만 기록(51쪽: todos Array[4], 66쪽: 해당 todo `isDone: true` 빨간 박스).
- 보강조사(2차): 1~93쪽을 다시 한 쪽씩 읽어 쪽 번호 매핑(절 제목 슬라이드 위치), App.vue의 `<hr>`, 78쪽 화면 내용, 확인 문제 배너 등을 보정. 퀴즈 원문·보기·정답·해설은 88쪽 원문과 재대조해 일치 확인.
- 노트의 직접 만든 예제는 [보충]이며, 교재 코드에 있는 패턴만 조합.

## 읽은 쪽
1~93쪽 전부(표지, 목차 2쪽, 절 제목 슬라이드 6·14·15·19·28·36·38·42·46·53·59·67·69·72·80·81 포함, 확인 문제·정답 해설·활동 정리·마무리까지). 확인 문제 10개 전부 + 정답·해설 전부 반영. 쪽 번호는 뷰어 "n / 93"과 일치.
