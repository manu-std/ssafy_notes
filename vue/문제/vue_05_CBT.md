# Vue 5단원 CBT — Component State Flow · props·emit (30문항)

> 출제 범위: [`../vue_05.md`](../vue_05.md) · 1~20번 기본, 21~30번 헷갈리기 쉬운 함정 문제
>
> 정답 위치는 문제를 쓰기 전에 시드 고정 난수로 먼저 정했다 — 기본(`20261220`) ①~④ 각 5개, 함정(`20261221`) 단원별 3·3·2·2개(10단원 합계 각 25개), 같은 번호 3연속 없음.

---

## 기본 문제 (1~20)

### 1. Props에 대한 설명으로 가장 옳은 것은?

- ① 자식 컴포넌트에서 부모 컴포넌트로 데이터를 올려 보내는 속성
- ② 부모에서 자식으로 데이터를 전달하는 속성
- ③ 부모와 자식이 서로의 값을 자유롭게 바꿀 수 있는 양방향 속성
- ④ 다른 컴포넌트와 공유하지 않고 컴포넌트 내부에서만 쓰는 지역 데이터

---

### 2. 자식 컴포넌트의 `<script setup>`에서 props를 선언하는 함수는?

- ① `getProps()`
- ② `setProps()`
- ③ `defineProps()`
- ④ `defineEmits()`

---

### 3. 부모의 **반응형 데이터**를 자식에게 동적으로 전달하는 코드는?

- ① `<Child my-prop="data" />`
- ② `<Child v-on:my-prop="data" />`
- ③ `<Child @my-prop="data" />`
- ④ `<Child :my-prop="data" />`

---

### 4. Props 이름 컨벤션으로 **옳은** 것은?

- ① 부모에서 전달할 때도 자식에서 선언할 때도 kebab-case(`my-msg`)를 쓴다.
- ② 전달할 때는 camelCase, 선언할 때는 kebab-case를 쓴다.
- ③ 전달은 kebab-case(`my-msg`), 선언은 camelCase(`myMsg`)
- ④ 전달할 때는 PascalCase, 선언할 때는 camelCase를 쓴다.

---

### 5. 자식 컴포넌트가 전달받은 props를 직접 수정하면 안 되는 이유로 가장 적절한 것은?

- ① props를 수정하면 렌더링 성능이 크게 떨어지기 때문에
- ② props는 항상 문자열이라 다른 값으로 바꿀 수 없기 때문에
- ③ 단방향 데이터 흐름 원칙을 깨 흐름을 예측하기 어려워지기 때문에
- ④ 부모 컴포넌트가 바뀐 값을 알 방법이 전혀 없기 때문에

---

### 6. 자식 컴포넌트 내부에서 props를 재할당하면 어떻게 되는가?

- ① 경고와 함께 무시된다.
- ② 부모의 원본 데이터도 함께 바뀐다.
- ③ 자식 화면만 바뀌고 부모 데이터는 그대로 남는다.
- ④ 컴파일 에러가 나며 앱이 실행되지 않는다.

---

### 7. `defineProps()` 선언 방식에 대한 설명으로 **옳지 않은** 것은?

- ① `defineProps(['myMsg'])`처럼 문자열 배열로 선언할 수 있다.
- ② 객체 선언에서 키는 props 이름, 값은 `String` 같은 생성자 함수다.
- ③ 객체 선언은 유효성 검사와 설명서 역할을 하므로 권장된다.
- ④ `import { defineProps } from 'vue'`가 필요하다.

---

### 8. 자식 컴포넌트의 **스크립트**에서 props 값 `myMsg`를 사용하는 방법으로 옳은 것은?

- ① `const props = defineProps({...})` 후 `props.myMsg`
- ② Options API처럼 `this.myMsg`로 접근한다.
- ③ 선언 없이 `myMsg.value`로 바로 읽는다.
- ④ `defineProps()`를 쓰지 않고 `myMsg`라는 변수를 선언 없이 그대로 쓴다.

---

### 9. Parent → ParentChild → ParentGrandChild 순서로 `myMsg`를 전달하고 있다. Parent가 값을 바꾸면?

- ① ParentChild와 ParentGrandChild 모두 업데이트된다.
- ② props를 직접 받은 ParentChild만 업데이트되고 GrandChild는 그대로다.
- ③ GrandChild는 복사본을 받았으므로 처음 값이 유지된다.
- ④ 새로고침해야 자식들에게 반영된다.

---

### 10. ParentChild가 받은 props `myMsg`를 자식 ParentGrandChild에게 그대로 넘기는 코드는?

- ① `<ParentGrandChild my-msg="myMsg" />`
- ② `<ParentGrandChild :my-msg="myMsg" />`
- ③ `<ParentGrandChild @my-msg="myMsg" />`
- ④ `<ParentGrandChild v-model="myMsg" />`

---

### 11. v-for로 여러 자식 컴포넌트를 렌더링할 때 각 항목의 데이터를 전달하는 방법은?

- ① `my-prop="item"` 같은 정적 props
- ② `:my-prop="item"` 같은 동적 props
- ③ 자식이 emit으로 부모에게 항목을 요청
- ④ `v-model="item"`으로 부모와 자식을 양방향 연결

---

### 12. 자식 컴포넌트가 부모에게 "어떤 일이 일어났다"고 알리는 방법은?

- ① Props
- ② Watch
- ③ Computed
- ④ Emit

---

### 13. `<script setup>`에서 발신할 이벤트를 선언하고 emit 함수를 얻는 코드는?

- ① `const emit = defineProps(['someEvent'])`
- ② `const emit = createEmit('someEvent')`
- ③ `const emit = defineEmits(['someEvent'])`
- ④ `const emit = $emit(['someEvent'])`

---

### 14. 부모 컴포넌트에서 자식이 발신한 이벤트를 수신할 때 쓰는 디렉티브는?

- ① `v-bind`
- ② `v-on`
- ③ `v-if`
- ④ `v-model`

---

### 15. 자식이 부모에게 데이터를 함께 전달하는 코드로 옳은 것은?

- ① `emit('myEvent', data)`
- ② `emit('myEvent').data`
- ③ `props.myEvent = data`
- ④ `emit(data, 'myEvent')`

---

### 16. 자식이 `emit('emitArgs', 1, 2, 3)`을 호출하고, 부모가 `@emit-args="getNumbers"`로 받는다. 콘솔 출력은?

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

### 17. defineEmits 없이 **템플릿 표현식에서 바로** 사용자 정의 이벤트를 발신하는 코드는?

- ① `<button @click="emitEvent('someEvent')">`
- ② `<button @click="this.emit('someEvent')">`
- ③ `<button @click="$event('someEvent')">`
- ④ `<button @click="$emit('someEvent')">`

---

### 18. 사용자 정의 이벤트의 이름 컨벤션으로 **옳은** 것은?

- ① 선언·발신은 kebab-case, 부모에서 수신할 때는 camelCase
- ② 선언·발신은 camelCase, 수신은 kebab-case
- ③ 선언·발신·수신 모두 PascalCase(`SomeEvent`)로 통일
- ④ 선언·발신·수신 모두 snake_case(`some_event`)로 통일

---

### 19. `$event`, `$emit`, `$route`처럼 이름 앞에 붙는 `$`가 뜻하는 것은?

- ① Vue가 템플릿에 미리 넣어 둔 내장 속성·메서드
- ② 개발자가 직접 만든 반응형 변수라는 표시
- ③ 모든 컴포넌트에서 공통으로 쓸 수 있는 전역 CSS 변수
- ④ jQuery 문법을 함께 쓰고 있다는 표시

---

### 20. Vue가 단방향 데이터 흐름(One-Way Data Flow)을 사용하는 이유로 가장 적절한 것은?

- ① props 전달 횟수를 줄여 렌더링 속도를 최대한 끌어올리기 위해서
- ② 서버로 보내는 요청 수를 줄여 네트워크 부담을 덜기 위해서
- ③ 자식이 실수로 부모 상태를 바꾸지 못하게 해 흐름을 예측 가능하게 하려고
- ④ 부모와 자식이 항상 서로 다른 데이터를 갖도록 강제해 충돌을 막기 위해서

---

## 함정 문제 (21~30)

### 21. 두 코드가 자식에게 전달하는 값의 타입으로 옳은 것은?

```html
<SomeComponent num-props="1" />
<SomeComponent :num-props="1" />
```

- ① 첫째는 문자열 "1", 둘째는 숫자 1
- ② 둘 다 숫자 1
- ③ 둘 다 문자열 "1"
- ④ 첫째는 숫자 1, 둘째는 문자열 "1"

---

### 22. 부모가 `<SomeComponent is-done="false" />`로 넘겼다. 자식에서 `if (isDone)` 조건은 어떻게 평가되는가?

- ① false로 평가되어 if 블록이 실행되지 않는다.
- ② undefined가 되어 if 블록이 실행되지 않는다.
- ③ 타입이 맞지 않아 에러가 난다.
- ④ 문자열 "false"라 참으로 평가된다.

---

### 23. Boolean 타입으로 선언한 props를 `<SomeComponent is-done />`처럼 **값 없이** 쓰면 자식이 받는 값은?

- ① `false`
- ② `true`
- ③ 빈 문자열 `""`
- ④ `undefined`

---

### 24. 객체·배열을 props로 받을 때의 주의사항으로 **옳은** 것은?

- ① 자식에서 내부 값을 바꿔도 부모 원본에는 아무 영향이 없다.
- ② 객체와 배열은 props로 넘길 수 없고 문자열만 넘길 수 있다.
- ③ 배열 props는 자동으로 복사되어 넘어오므로 마음대로 바꿔도 안전하다.
- ④ 자식에서 내부 값을 바꾸면 부모 원본도 바뀌므로 매우 주의해야 한다.

---

### 25. `defineEmits()`가 emit 함수를 **반환**하는 이유로 옳은 것은?

- ① 템플릿 안에서는 `$emit`을 사용할 수 없기 때문에
- ② `<script setup>`에서는 `$emit`을 직접 못 써서
- ③ 부모 컴포넌트가 그 함수를 받아 이벤트를 대신 발신하기 때문에
- ④ emit 함수가 props의 유효성 검사를 함께 담당하기 때문에

---

### 26. 최하단 ParentGrandChild에서 Parent의 `name`을 바꾸는 실습에서 중간의 ParentChild가 하는 일은?

- ① `@update-name`으로 받아 다시 emit해 위로 전달한다.
- ② GrandChild 대신 Parent의 name 값을 직접 바꿔 준다.
- ③ 아무 코드가 없어도 이벤트가 DOM 이벤트처럼 Parent까지 버블링된다.
- ④ name을 props로 받아 GrandChild 대신 수정한 뒤 다시 내려보낸다.

---

### 27. 다음 props 선언에 대한 설명으로 **옳지 않은** 것은?

```js
defineProps({
  propB: [String, Number],
  propC: { type: String, required: true },
  propD: { type: Number, default: 10 }
})
```

- ① propB는 문자열과 숫자를 모두 허용한다.
- ② propC는 반드시 전달해야 하는 문자열이다.
- ③ propD를 전달하지 않으면 undefined가 된다.
- ④ 잘못된 타입이 전달되면 콘솔에 경고가 출력된다.

---

### 28. 부모의 `<ParentInput v-model="searchText" />`가 실제로 하는 일은?

- ① `:model-value="searchText"` + `@update:model-value="..."`
- ② `:value="searchText"` + `@input="..."`
- ③ `:search-text="searchText"` + `@search-text="searchText = $event"`
- ④ `v-bind="searchText"` 하나만 적용

---

### 29. `defineModel()`에 대한 설명으로 **옳지 않은** 것은?

- ① import 없이 쓰는 매크로다.
- ② modelValue props 선언과 update:modelValue emit 선언을 한 줄로 처리한다.
- ③ 자식에서 model 값을 바꿔도 부모의 searchText는 바뀌지 않는다.
- ④ 자식은 `<input v-model="model">`처럼 받은 model을 다시 연결할 수 있다.

---

### 30. 다음 emit 객체 선언에 대한 설명으로 **옳은** 것은?

```js
const emit = defineEmits({
  click: null,
  submit: ({ email, password }) => {
    if (email && password) {
      return true
    } else {
      console.warn('submit 이벤트가 옳지 않음')
      return false
    }
  }
})
```

- ① submit 이벤트는 부모 컴포넌트에서 수신할 수 없게 된다.
- ② submit 이벤트의 인자를 검사해 조건이 맞지 않으면 경고한다.
- ③ `click: null`은 click 이벤트의 발신을 금지한다는 뜻이다.
- ④ 객체로 선언하면 defineEmits가 emit 함수를 반환하지 않는다.

---

## 정답 및 해설

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| ② | ③ | ④ | ③ | ③ | ① | ④ | ① | ① | ② |

| 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|
| ② | ④ | ③ | ② | ① | ④ | ④ | ② | ① | ③ |

| 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 |
|---|---|---|---|---|---|---|---|---|---|
| ① | ④ | ② | ④ | ② | ① | ③ | ① | ③ | ② |

- **1. ②** Props는 부모가 자식에게 데이터를 전달하는 사용자 지정 특성이다. 흐름은 한 방향(부모 → 자식)뿐이고 자식에게는 읽기 전용이다.
- **2. ③** 부모가 내려 보낸 props를 쓰려면 자식에서 `defineProps()`로 명시적으로 선언해야 한다. defineEmits는 이벤트 선언용.
- **3. ④** `v-bind`(약어 `:`)를 써야 부모 데이터와 자식 속성이 실시간으로 연결된다. ①은 문자열 "data"를 그대로 넘기는 정적 props.
- **4. ③** 부모 템플릿(HTML 속성)에서는 kebab-case, 자식 스크립트(JavaScript)에서는 camelCase로 쓴다.
- **5. ③** props는 하향식 단방향 바인딩을 만든다. 자식이 바꾸고 싶으면 emit으로 부모에게 요청하고, 실제 변경은 부모가 한다.
- **6. ①** props는 읽기 전용이라 재할당은 경고와 함께 무시된다. 부모가 업데이트되면 자식의 props는 항상 최신 값으로 갱신된다.
- **7. ④** defineProps, defineEmits는 import 없이 쓰는 컴파일러 매크로다. Vue가 빌드할 때 알아서 처리한다.
- **8. ①** 템플릿에서는 `{{ myMsg }}`처럼 변수처럼 쓰고, JS에서는 defineProps가 반환한 props 객체나 구조분해로 접근한다.
- **9. ①** GrandChild가 출력하는 값도 결국 Parent에 정의된 데이터다. 부모가 바꾸면 이를 전달받는 모든 하위 컴포넌트가 갱신된다.
- **10. ②** 변수 값을 넘기려면 v-bind(`:`)가 필요하다. ①은 "myMsg"라는 글자 자체를 넘기는 정적 props다.
- **11. ②** `<ParentItem v-for="item in items" :key="item.id" :my-prop="item" />`처럼 반복 요소를 동적 props로 내려 보낸다.
- **12. ④** Props가 부모가 보낸 "택배"라면 Emit은 자식이 부모에게 거는 "전화"다. 요청만 하고 실제 변경은 부모가 한다.
- **13. ③** defineEmits는 발신할 이벤트를 선언하고 emit 함수를 반환한다. 배열(기본) 또는 객체(유효성 검사)로 선언한다.
- **14. ②** `<ParentChild @some-event="someCallback" />`처럼 v-on(약어 `@`)으로 받고, 처리할 콜백을 연결한다.
- **15. ①** 첫 번째 인자는 이벤트 이름, 두 번째부터는 전달할 데이터를 순서대로 쓴다. 형식: `$emit(event, ...args)`.
- **16. ④** emit의 추가 인자들은 부모 핸들러의 매개변수로 전달된다. 나머지 매개변수 `...args`로 받으면 배열 `[1, 2, 3]`.
- **17. ④** 템플릿에서는 Vue가 제공하는 `$emit`을 직접 쓸 수 있다. `$event`는 DOM 이벤트 객체다.
- **18. ②** props와 같은 규칙이다. JS에서는 camelCase, 부모 템플릿(HTML 속성)에서는 kebab-case.
- **19. ①** `$` 표기는 Vue가 제공하는 공용 프로퍼티를 사용자 변수와 구분하기 위한 것이다.
- **20. ③** 하위 컴포넌트가 상위 상태를 바꾸면 무한 루프나 디버깅 난이도 상승이 생긴다. 목표는 데이터 흐름의 일관성과 예측 가능성.
- **21. ①** 정적 props는 항상 문자열이다. 숫자·boolean·배열·객체를 넘길 때는 반드시 `:`(v-bind)를 쓴다.
- **22. ④** 비어 있지 않은 문자열은 참이다. 진짜 boolean false를 넘기려면 `:is-done="false"`.
- **23. ②** Boolean으로 선언한 props는 값 없이 속성만 쓰면 true로 처리된다(교재 64쪽 메모).
- **24. ④** 재할당은 막히지만 객체/배열의 내부 값 변경은 원본을 바꾼다. 부모 데이터를 바꾸려면 emit으로 요청한다.
- **25. ②** 템플릿에서는 `$emit(...)`, `<script setup>`에서는 defineEmits가 반환한 `emit(...)`을 쓴다.
- **26. ①** 컴포넌트 이벤트는 바로 위 부모만 받으므로 중간 컴포넌트가 릴레이해야 한다. 단계가 깊어질수록 늘어나는 이 코드는 Pinia(State Management)에서 해결한다.
- **27. ③** propD는 default가 10이라 전달하지 않으면 10이 된다. 객체 선언은 유효성 검사로 실수를 막아 주므로 권장된다.
- **28. ①** 컴포넌트 v-model은 props(아래로) + emit(위로)을 한 번에 묶은 축약형이다. 폼 요소의 `v-model = :value + @input`과 같은 원리.
- **29. ③** 자식에서 model이 바뀌면 update:modelValue가 emit되어 부모의 searchText도 바뀐다(양방향).
- **30. ②** emit도 객체 구문으로 선언하면 이벤트 인자의 유효성을 검사할 수 있다. `click: null`은 유효성 검사 없음.
