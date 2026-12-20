# Vue 7단원 CBT — State Management · Pinia (30문항)

> 출제 범위: [`../vue_07.md`](../vue_07.md) · 1~20번 기본, 21~30번 헷갈리기 쉬운 함정 문제
>
> 정답 위치는 문제를 쓰기 전에 시드 고정 난수로 먼저 정했다 — 기본(`20261220`) ①~④ 각 5개, 함정(`20261221`) 단원별 3·3·2·2개(10단원 합계 각 25개), 같은 번호 3연속 없음.

---

## 기본 문제 (1~20)

### 1. Props와 Emit만으로 상태를 관리할 때의 문제점으로 가장 적절한 것은?

- ① 구조가 깊어질수록 전달 과정이 복잡해진다.
- ② 부모에서 자식으로 데이터를 전달하는 것 자체가 불가능하다.
- ③ 한 번 만든 컴포넌트를 다른 곳에서 재사용할 수 없게 된다.
- ④ 상태가 바뀌어도 Vue가 변경을 감지하지 못해 화면이 갱신되지 않는다.

---

### 2. Vue의 공식 상태 관리 라이브러리는?

- ① Vuex
- ② Pinia
- ③ Redux
- ④ Zustand

---

### 3. Pinia에서 중앙 저장소(store)를 정의하는 함수는?

- ① `createStore()`
- ② `defineStore()`
- ③ `useStore()`
- ④ `getStore()`

---

### 4. Vue 컴포넌트를 이루는 상태·뷰·기능에 대한 설명으로 **옳지 않은** 것은?

- ① 상태(State)는 앱 구동에 필요한 기본 데이터다.
- ② 뷰(View)는 상태를 선언적으로 매핑해 시각화한다.
- ③ 기능(Actions)은 사용자 입력에 반응해 상태를 변경하는 동작이다.
- ④ 세 요소는 정해진 방향 없이 서로 자유롭게 데이터를 주고받는다.

---

### 5. 단방향 데이터 흐름의 "단순성"이 무너지는 시점은?

- ① 컴포넌트가 App 하나뿐이라 상태를 주고받을 대상이 없을 때
- ② 상태를 전혀 쓰지 않고 고정된 내용만 보여 주는 페이지일 때
- ③ 한 컴포넌트 안에서만 쓰는 지역 상태를 그 컴포넌트가 직접 바꿀 때
- ④ 여러 컴포넌트가 같은 상태를 공유할 때

---

### 6. `defineStore()`에 대한 설명으로 **옳지 않은** 것은?

- ① 첫 번째 인자는 애플리케이션 전체에서 쓰는 store의 고유 ID다.
- ② 반환 값을 담는 변수 이름은 `use...Store` 패턴을 권장한다.
- ③ setup 함수 안에서 만든 ref는 return하지 않아도 state로 등록된다.
- ④ setup 함수 안에서 ref, computed, 함수를 선언해 store를 구성한다.

---

### 7. Pinia store 구성 요소와 Vue 기능의 짝으로 **옳은** 것은?

- ① state = computed, getters = ref, actions = 함수
- ② state = ref, getters = 함수, actions = computed
- ③ state = ref, getters = computed, actions = 함수
- ④ state = 함수, getters = ref, actions = computed

---

### 8. state를 기반으로 계산된 값을 만드는 store 구성 요소는?

- ① state
- ② actions
- ③ plugin
- ④ getters

---

### 9. state를 변경하는 로직을 정의하는 store 구성 요소는?

- ① getters
- ② actions
- ③ mutations
- ④ plugin

---

### 10. 컴포넌트에서 counter store의 state `count`에 접근하는 방법은?

- ① `store.state.count`
- ② `this.store.count`
- ③ `store.count`
- ④ `store.getCount()`

---

### 11. 컴포넌트에서 store의 action `increment`를 호출하는 방법은?

- ① `store.increment()`
- ② `store.increment`
- ③ `store.actions.increment()`
- ④ `store.dispatch('increment')`

---

### 12. actions와 getters의 차이로 **옳은** 것은?

- ① actions에서는 비동기 작업이나 API 호출도 할 수 있다.
- ② getters 안에서 axios로 서버에 요청하고 응답을 state에 저장한다.
- ③ actions는 계산 결과를 캐싱해 두었다가 값처럼 읽게 해 준다.
- ④ getters는 state를 직접 변경하는 용도로 쓴다.

---

### 13. 컴포넌트에서 store의 state를 사용하는 것에 대한 설명으로 **옳지 않은** 것은?

- ① 컴포넌트 깊이와 관계없이 store 인스턴스로 state에 접근할 수 있다.
- ② `store.count++`처럼 state를 직접 바꾸는 것도 가능하다.
- ③ state가 바뀌면 그 state를 쓰는 모든 컴포넌트 화면이 갱신된다.
- ④ store에 없는 state도 컴포넌트에서 `store.newValue = 1`로 새로 추가할 수 있다.

---

### 14. create-vue에서 Pinia를 선택해 프로젝트를 만들면 새로 생기는 것은?

- ① `src/views` 폴더와 HomeView.vue
- ② `src/stores` 폴더와 counter.js
- ③ `src/router` 폴더와 index.js
- ④ `public/pinia` 폴더와 store.json

---

### 15. TodoList에서 store의 `todos`를 TodoListItem에 하나씩 전달하는 코드로 **옳은** 것은? (`store = useTodoStore()`)

- ① `<TodoListItem v-for="todo in store.todos" :key="todo.id" :todo="todo" />`
- ② `<TodoListItem v-for="todo in todos" :key="todo.id" :todo="todo" />`
- ③ `<TodoListItem v-for="todo in store.todos" :key="todo.id" :todo="store.todos" />`
- ④ `<TodoListItem v-for="todo in store.todos" :key="todo.id" @todo="todo" />`

---

### 16. Todo의 id로 `Date.now()`를 쓰는 이유는?

- ① todo를 만든 시각 순서대로 자동 정렬하기 위해서
- ② 새로고침해도 겹치지 않는 id를 만들기 위해서
- ③ Pinia store는 숫자 형태의 id만 허용하기 때문에
- ④ 화면에 todo를 만든 날짜를 함께 표시하기 위해서

---

### 17. TodoForm에서 store의 `addTodo`를 템플릿에서 직접 부르지 않고 `createTodo` 메서드를 따로 만드는 이유는?

- ① addTodo 호출 전후에 추가 로직을 넣을 수 있어서
- ② store의 action은 템플릿에서 호출할 수 없도록 막혀 있어서
- ③ 메서드를 거쳐야 Pinia가 state 변경을 감지할 수 있어서
- ④ `@submit.prevent`에는 store 함수를 연결할 수 없어서

---

### 18. Todo 삭제 구현 방식에 대한 설명으로 **옳지 않은** 것은?

- ① `findIndex` + `splice`는 하나만 찾아 그 자리에서 제거하는 In-place 방식이다.
- ② `filter`는 남길 항목만 모아 새 배열을 만든 뒤 재할당한다.
- ③ 두 방식 모두 쓸 수 있으며 의도를 알고 선택하는 것이 중요하다.
- ④ `filter`는 원본 배열에서 해당 항목만 제자리에서 지운다.

---

### 19. 완료된 todo 개수를 반환하는 getter로 알맞은 것은?

- ① `ref(todos.value.filter((t) => t.isDone).length)`
- ② `let count = todos.value.filter((t) => t.isDone).length`
- ③ `computed(() => todos.value.filter((t) => t.isDone).length)`
- ④ `watch(todos, (t) => t.filter((x) => x.isDone).length)`

---

### 20. Local Storage에 대한 설명으로 **옳지 않은** 것은?

- ① 브라우저 안에 key-value 쌍으로 데이터를 저장한다.
- ② 새로고침하거나 브라우저를 다시 실행해도 데이터가 유지된다.
- ③ 쿠키처럼 네트워크 요청 때마다 서버로 함께 전송된다.
- ④ 같은 사이트의 JS는 누구나 읽을 수 있어 민감 정보는 저장하지 않는다.

---

## 함정 문제 (21~30)

### 21. 다음처럼 store를 그냥 구조분해하면 어떻게 되는가?

```js
const store = useCounterStore()
const { count, doubleCount } = store
```

- ① 두 값 모두 반응형이 유지되어 화면이 갱신된다.
- ② Pinia는 구조분해를 막고 있어 에러가 난다.
- ③ count만 반응형이 유지되고 doubleCount는 끊긴다.
- ④ 값만 복사되어 원본이 바뀌어도 화면은 그대로다.

---

### 22. `storeToRefs`에 대한 설명으로 **옳지 않은** 것은?

- ① state와 getters를 반응형을 유지한 채 구조분해할 때 쓴다.
- ② actions(함수)는 storeToRefs 없이 그냥 구조분해해도 된다.
- ③ 꺼낸 값은 ref라서 스크립트에서는 `.value`가 필요하다.
- ④ `store.count` 방식보다 항상 성능이 좋아 반드시 써야 한다.

---

### 23. `const { count } = storeToRefs(store)`로 꺼낸 뒤 **스크립트**에서 count를 1 늘리는 코드는?

- ① `count++`
- ② `store.count.value++`
- ③ `count.value++`
- ④ `storeToRefs(count)++`

---

### 24. TodoListItem의 체크박스에서 `v-model="todo.isDone"` 대신 `:checked` + `@change`로 action을 호출하는 이유는?

- ① props로 받은 원본을 몰래 바꾸지 않고 변경을 store에서만 하려고
- ② 체크박스에는 v-model을 문법적으로 사용할 수 없어서
- ③ :checked가 v-model보다 렌더링 속도가 빨라서
- ④ v-model을 쓰면 객체 props라서 곧바로 에러가 나서

---

### 25. `pinia-plugin-persistedstate`를 store에 적용하는 방법은?

- ① `createApp(App, { persist: true })`처럼 앱 생성 옵션에 넣는다.
- ② `defineStore()`의 세 번째 인자로 `{ persist: true }`를 넘긴다.
- ③ main.js에서 `app.persist()`를 호출한다.
- ④ 컴포넌트에서 `useTodoStore({ persist: true })`로 호출한다.

---

### 26. main.js에서 persistedstate 플러그인을 등록하는 순서로 **옳은** 것은?

- ① `app.use(piniaPluginPersistedstate)`만 호출하면 된다.
- ② `createPinia()` → `pinia.use(플러그인)` → `app.use(pinia)`
- ③ `createApp(App, piniaPluginPersistedstate)`로 앱을 만든다.
- ④ 각 store 파일 안에서 `defineStore.use(플러그인)`을 호출한다.

---

### 27. 플러그인 없이 Pinia state가 저장되는 곳과 새로고침했을 때의 결과는?

- ① Local Storage에 자동 저장되어 새로고침해도 유지된다.
- ② 쿠키에 저장되어 서버와 함께 유지된다.
- ③ 메모리에 저장되어 새로고침하면 초기화된다.
- ④ 서버 데이터베이스에 저장되어 어느 기기에서나 유지된다.

---

### 28. store에서 `const todos = ref([])`를 만들고 `return { addTodo }`처럼 todos를 **빠뜨리면**?

- ① todos는 state가 아니어서 DevTools와 persist 대상에서 빠진다.
- ② Pinia가 store 안의 ref를 찾아 자동으로 state에 포함한다.
- ③ store 정의 단계에서 에러가 나 앱이 실행되지 않는다.
- ④ todos는 getters로 바뀌어 읽기만 가능해진다.

---

### 29. Pinia 활용 시점에 대한 설명으로 **옳지 않은** 것은?

- ① 컴포넌트 안에서만 쓰는 데이터까지 store에 넣으면 코드가 불필요하게 복잡해진다.
- ② 단순한 부모-자식 데이터 전달은 Pinia보다 props가 더 간단하다.
- ③ 중대형 규모의 SPA를 만들면 Pinia를 자연스럽게 선택하게 된다.
- ④ Pinia를 도입하면 props·emit은 쓰지 않고 모든 데이터를 store에 둔다.

---

### 30. 다음 updateTodo 구현에서 `return { ...todo, isDone: !todo.isDone }`가 하는 일은?

```js
todos.value = todos.value.map((todo) => {
  if (todo.id === selectedId) {
    return { ...todo, isDone: !todo.isDone }
  }
  return todo
})
```

- ① 원본 todo 객체의 isDone 값을 그 자리에서 뒤집는다.
- ② 기존 속성을 복사한 새 객체를 만들고 isDone만 뒤집는다.
- ③ 선택한 todo를 배열에서 제거한다.
- ④ todos 배열을 빈 배열로 초기화한다.

---

## 정답 및 해설

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| ① | ② | ② | ④ | ④ | ③ | ③ | ④ | ② | ③ |

| 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|
| ① | ① | ④ | ② | ① | ② | ① | ④ | ③ | ③ |

| 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 |
|---|---|---|---|---|---|---|---|---|---|
| ④ | ④ | ③ | ① | ② | ② | ③ | ① | ④ | ② |

- **1. ①** 5단계 이상 깊어지면 모든 중간 컴포넌트를 거쳐 props를 내리고 emit을 올려야 한다(Props drilling). 코드가 복잡해지고 유지보수가 어렵다.
- **2. ②** Pinia는 Vue 팀이 공식 권장하는 상태 관리 라이브러리로, 공유 상태를 중앙 저장소(store)에서 관리한다. 마스코트는 파인애플.
- **3. ②** `defineStore('counter', () => { ... })`처럼 고유 ID와 함께 store를 정의한다. 반환된 함수(useCounterStore)를 호출하면 store 인스턴스를 얻는다.
- **4. ④** 세 요소는 단방향 데이터 흐름(기능 → 상태 → 뷰)으로 상호작용한다.
- **5. ④** 여러 뷰가 같은 상태에 종속되거나, 서로 다른 뷰의 기능이 같은 상태를 바꿔야 하는 경우다. 해결책은 공유 상태를 전역 저장소로 빼는 것.
- **6. ③** 반환하지 않은 ref는 Pinia의 state가 아니다. DevTools 표시와 persist 저장 대상에서도 빠진다.
- **7. ③** state는 ref(반응형 데이터), getters는 computed(계산된 값), actions는 methods처럼 state를 바꾸는 함수다.
- **8. ④** getters는 computed처럼 state에 의존해 계산된 값을 반환하고 캐싱한다. 예: `const doubleCount = computed(() => count.value * 2)`.
- **9. ②** actions는 state를 바꾸는 함수다. Pinia에는 mutations가 없다(Vuex의 개념).
- **10. ③** `const store = useCounterStore()`로 인스턴스를 얻은 뒤 state·getters·actions에 직접 접근한다.
- **11. ①** actions에 정의된 함수는 store 인스턴스의 메서드처럼 직접 호출한다. 템플릿에서는 `@click="store.increment()"`.
- **12. ①** getters와 달리 actions에서는 state 조작, 비동기, API 호출 같은 로직을 진행할 수 있다. 이후 Django 서버 요청도 actions에서 한다.
- **13. ④** store에 state를 정의하지 않았다면 컴포넌트에서 새로 추가할 수 없다. 공유할 state는 store에 정의하고 return한다.
- **14. ②** 기능 선택에서 Pinia를 space로 체크해야 하고, 생성 후 `src/stores/counter.js` 예시 store가 만들어진다.
- **15. ①** store의 state는 `store.todos`로 접근하고, 반복 요소 하나(todo)를 동적 props로 내려 보낸다. ②의 todos는 컴포넌트에 정의되지 않았다.
- **16. ②** `let id = 0`은 새로고침하면 0부터 다시 시작해 Local Storage에 저장된 todo와 id가 겹친다. Date.now()는 현재 시각(밀리초)이다.
- **17. ①** 호출 전에는 빈 입력을 막고(`trim() === ''`이면 return), 호출 후에는 `todoText.value = ''`로 입력창을 비운다.
- **18. ④** filter는 새 배열을 반환하므로 `todos.value = todos.value.filter(...)`처럼 재할당한다(전체 배열 재생성 방식).
- **19. ③** getters는 computed로 정의한다. todos가 바뀔 때만 다시 계산된다. ①②는 처음 값만 복사되어 갱신되지 않는다.
- **20. ③** 쿠키와 달리 Local Storage는 서버로 전송되지 않는다. 다크 모드·언어 같은 설정처럼 브라우저에만 기억하면 되는 정보에 쓴다.
- **21. ④** state·getters를 구조분해하려면 `storeToRefs(store)`를 써야 반응형이 유지된다. 반응형 객체에서 값을 꺼내 복사하면 연결이 끊긴다.
- **22. ④** 두 방식 모두 반응형이 유지되고 쓰임새만 다르다. 수업은 출처가 분명한 `store.` 접근을 쓰고, 구조분해하고 싶을 때만 storeToRefs를 쓴다.
- **23. ③** storeToRefs로 꺼낸 값은 ref라 `.value`가 필요하다. 반대로 `store.count`는 Pinia가 풀어 주므로 `.value` 없이 `store.count++`.
- **24. ①** todo는 props(읽기 전용)다. 객체 props라 v-model도 경고 없이 동작하지만 store 원본을 컴포넌트가 직접 바꾸는 셈이다. 보여 주기는 :checked, 변경은 action.
- **25. ②** 플러그인 설치·등록 후, 상태를 유지하고 싶은 store의 defineStore 세 번째 인자로 옵션 객체를 넘긴다. 그 store만 저장된다.
- **26. ②** 플러그인은 pinia 인스턴스에 등록하고, 그 pinia를 앱에 등록한다. 기존 `app.use(createPinia())`는 주석 처리한다. 설치는 `npm i pinia-plugin-persistedstate`.
- **27. ③** 그래서 persist 플러그인으로 state 변경 시 Local Storage에 JSON으로 자동 저장하고, 새로고침해 store가 생성될 때 다시 채워 넣는다.
- **28. ①** Pinia의 상태를 쓰려면 반드시 return해야 한다. 반환한 것만 공개되고, 반환하지 않은 ref는 Pinia의 state로 인정되지 않는다.
- **29. ④** Pinia를 쓰더라도 props와 emit을 함께 사용해 앱을 구성한다. 앱이 단순하면 Pinia가 없는 편이 더 효율적일 수 있다.
- **30. ②** map + 전개 구문으로 새 배열과 새 객체를 만들어 재할당하는 "전체 배열 재생성" 방식이다. forEach로 직접 바꾸는 것은 In-place 방식.
