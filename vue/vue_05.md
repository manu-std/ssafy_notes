# 5. 16기_파이썬_1202_Vue_Component_State_Flow  (정밀 검토판)

> 검토 범위: 전체 83쪽 중 1~83쪽을 모두 한 쪽씩 넘겨 가며 확인함(표지·절 제목 슬라이드 포함). 쪽수는 뷰어의 "n / 83" 번호 기준(슬라이드 하단 인쇄 번호와 일치).
> 보강조사(재독): 1~83쪽을 처음부터 다시 한 쪽씩 읽어 36쪽 import 유무, 59쪽 ParentChild template, 79쪽 '사해' 오기 여부를 확정하고 18쪽 Parent 코드 등을 보완함.
> 교재 방식: SFC/Vite 프로젝트(`.vue` 파일), `<script setup>` + Composition API. CDN 방식이 아님.

## 한 줄 요약
부모-자식 컴포넌트가 협업하는 기본 원칙 "단방향 데이터 흐름"을 배운다. **부모 -> 자식은 Props**(`defineProps`, 읽기 전용, 정적/동적 props), **자식 -> 부모는 Emit**(`defineEmits`/`emit`, 부모는 `@이벤트`로 수신)이며, 컴포넌트 `v-model`(`defineModel`)은 이 둘을 한 번에 묶은 축약형이다.

## 전체 흐름 (쪽 순서)
| 쪽 | 내용 |
|---|---|
| 1 | 표지 (Vue Component State Flow, Python) |
| 2~3 | 목차 (Passing Props / Component Events / 참고) |
| 4~5 | 학습 시작(Todo List 질문), 학습 목표 7개 |
| 6~12 | [Passing Props] Props 개념: 같은 데이터 다른 컴포넌트, Pass Props & Emit event, Props 정의, 특징, One-Way Data Flow |
| 13~27 | Props 선언: 사전 준비(App>Parent>ParentChild), props 작성, defineProps(배열/객체), props 데이터 사용, 한 단계 더 내려 보내기(GrandChild) |
| 28~33 | Props 세부사항: 이름 컨벤션(kebab/camel), Static props vs Dynamic props |
| 34~37 | Props 활용: v-for와 함께 props 전달 |
| 38~42 | [Component Events] Emit 개념: `$emit()`, emit 메서드, `$` 표기 TIP |
| 43~46 | 이벤트 발신 및 수신 (`$emit` + `@some-event`) |
| 47~49 | emit 이벤트 선언 (`defineEmits`) |
| 50~54 | 이벤트 전달: 이벤트 인자(Event Arguments) |
| 55~56 | 이벤트 세부사항: Event Name Casing |
| 57~61 | emit 이벤트 활용: 최하단 GrandChild에서 Parent의 name 변경 실습 |
| 62 | 절 제목 "참고" |
| 63~64 | 정적 & 동적 props 주의사항 |
| 65~67 | Props & Emit 객체 선언 문법(유효성 검사) |
| 68~71 | 컴포넌트 v-model (`defineModel`) |
| 72 | 실습 목록 |
| 73~75 | 확인 문제 10개 |
| 76~77 | 정답 및 해설 |
| 78~82 | 활동 정리 (핵심 키워드 표, 요약, Todo List 질문 재확인) |
| 83 | 마무리 ("감사합니다") |

## 핵심 개념 (쪽수 포함)

### A. 학습 시작·목표 (4~5쪽)
- **학습 시작 질문(4):** "Todo List를 만든다고 상상해봅시다. 전체 목록은 부모가, 각 항목은 자식이 보여줍니다. 이 둘은 어떻게 협력할까요?"
  1. 부모는 자식에게 '오늘 할 일'의 내용이 무엇인지 [빈칸]로 알려줌.
  2. 자식 내 '삭제' 버튼이 눌리면, 그 사실을 부모에게 [빈칸]으로 알려주고, 실제 목록에서 해당 항목을 지우도록 요청해야 함.
  - 이번 시간에는 이처럼 컴포넌트 협업의 기본기를 학습.
  - 답은 82쪽에서 공개: 1번 **Props**, 2번 **Emit**.
- **학습 목표(5):** ① props로 부모에서 자식으로 데이터 전달 ② 자식 컴포넌트에서 `defineProps`로 props 선언 ③ `v-bind`로 부모의 동적 데이터를 props로 전달 ④ 자식에서 부모로 이벤트를 보내기 위해 emit 사용 ⑤ `defineEmits`로 이벤트를 선언하고 `emit` 함수로 발신 ⑥ 부모 컴포넌트에서 `v-on`으로 자식 이벤트 수신 ⑦ emit 이벤트 발신 시 부모 컴포넌트로 데이터 전달.

### B. Props 개념 (6~12쪽)
- **동일한 데이터, 하지만 다른 컴포넌트 1/2(8):** 같은 사진 데이터가 한 화면의 여러 위치에 출력되는 예(SNS 화면). 그 페이지를 구성하는 컴포넌트가 여러 개라면 각 컴포넌트가 개별적으로 같은 데이터를 관리해야 할까? 사진을 바꾸려면 모든 컴포넌트에 변경을 요청해야 함. => **"공통된 부모 컴포넌트에서 관리하자"**.
- **2/2(9):** 부모는 자식에게 데이터를 전달(**Pass Props**), 자식은 자신에게 일어난 일을 부모에게 알림(**Emit event**). 그림: Parent <-> Child 사이 "Pass Props"(아래로) / "Emit Events"(위로).
- **Props 정의(10):** (큰 제목 "Props" - "부모 컴포넌트로부터 자식 컴포넌트로 데이터를 전달하는데 사용되는 사용자 지정 특성") 부모 컴포넌트가 자식 컴포넌트에게 데이터를 전달할 때 사용하는 특별한 속성(사용자 지정 특성). 데이터는 부모에서 자식으로 **한 방향으로만** 흐르며, 자식은 전달받은 props를 **직접 수정해서는 안 됨(읽기 전용)**. 이 방식으로 재사용 가능한 컴포넌트를 만들고, 부모가 어떤 데이터를 전달하느냐에 따라 자식의 내용과 모습을 다르게 설정할 수 있음.
- **Props 특징(11):**
  - 부모 데이터가 업데이트되면 자식에게 전달되지만 **그 반대는 불가능**.
  - 부모 컴포넌트가 업데이트될 때마다 이를 사용하는 자식 컴포넌트의 **모든 props가 최신 값으로 업데이트**됨.
  - => 부모 컴포넌트에서만 변경하고, 이를 내려받는 자식 컴포넌트는 자연스럽게 갱신.
  - 자식 컴포넌트 내부에서 props를 재할당하면 **경고와 함께 무시**됨(읽기 전용).
  - **TIP:** 자식 쪽에서 부모 속성을 바꾸려면 props를 수정하지 말고, 이후 배울 **emit**을 이용해 부모에게 알려야 함. **객체/배열 props는 자식에서 내부 값을 바꾸면 부모의 원본도 바뀌므로 매우 주의**.
- **One-Way Data Flow(12):** 모든 props는 자식 속성과 부모 속성 사이에 **하향식 단방향 바인딩(one-way-down binding)**을 형성. 단방향인 이유: 하위 컴포넌트가 실수로 상위 컴포넌트의 상태를 변경하여 앱의 데이터 흐름을 이해하기 어렵게 만드는 것을 방지하기 위함(무한 루프, 디버깅 난이도 상승 등). 목표는 데이터 흐름의 **"일관성"**과 **"예측 가능성"**을 높이는 것.

### C. Props 선언 (13~27쪽)
- **사전 준비 1/4(14):**
  1. vue 프로젝트 생성 - 마지막 질문(Skip all example code ...?)에서 **Yes** 선택.
  2. 생성된 `main.js` 확인(CSS import, 예시 컴포넌트 없이 시작하므로 삭제 작업 불필요):
     ```js
     // main.js
     import { createApp } from 'vue'
     import App from './App.vue'

     createApp(App).mount('#app')
     ```
     - 참고(교재 박스): "Single File Components" 교재의 "프로젝트 생성 시 선택 가이드" 참고(마지막 질문만 Yes).
  3. `App.vue` 기존 내용을 지우고 **App > Parent > ParentChild** 컴포넌트 관계를 작성.
- **사전 준비 2/4(15) App.vue:**
  ```vue
  <!-- App.vue -->
  <template>
    <div>
      <Parent />
    </div>
  </template>

  <script setup>
  import Parent from '@/components/Parent.vue'
  </script>
  ```
- **3/4(16) Parent.vue:**
  ```vue
  <!-- Parent.vue -->
  <template>
    <div>
      <h1>Parent</h1>
      <ParentChild />
    </div>
  </template>

  <script setup>
  import ParentChild from '@/components/ParentChild.vue'
  </script>
  ```
- **4/4(17) ParentChild.vue:**
  ```vue
  <!-- ParentChild.vue -->
  <template>
    <div>
      <h2>ParentChild</h2>
    </div>
  </template>

  <script setup>
  </script>
  ```
- **Props 작성(18):** 부모 Parent에서 자식 ParentChild에 보낼 props 작성. 형식 `my-msg="message"` (왼쪽 `my-msg` = props 이름, 오른쪽 `"message"` = props 값).
  ```vue
  <!-- Parent.vue -->
  <template>
    <div>
      <h1>Parent</h1>
      <ParentChild my-msg="message" />
    </div>
  </template>
  ```
  (교재는 `my-msg="message"` 부분을 빨간 박스로 강조)
- **Props 선언(19):** 부모가 내려 보낸 props를 사용하려면 자식 컴포넌트에서 **명시적 props 선언이 필요**. `defineProps()`를 사용해 선언.
  ```vue
  <script setup>
  defineProps()
  </script>
  ```
  - **참고(교재 박스):** `defineProps()`, `defineEmits()`는 **import 없이 쓰는 컴파일러 매크로**(Vue가 빌드할 때 알아서 처리 -> import 문 불필요).
  - `defineProps()`에 전달하는 인자의 형태에 따라 선언 방식이 나뉨: ① "문자열 배열" 사용 ② "객체" 사용.
- **1. 문자열 배열 선언(20):** 배열의 문자열 요소로 props를 선언하고, 문자열 요소의 이름이 전달된 props의 이름.
  ```vue
  <!-- ParentChild.vue -->
  <script setup>
  defineProps(['myMsg'])
  </script>
  ```
- **2. 객체 선언(21):** 각 객체 속성의 **키**가 전달받은 props 이름이 되고, 객체 속성의 **값**은 해당 데이터 타입에 맞는 **생성자 함수**(String, Number 등)여야 함.
  ```vue
  <script setup>
  defineProps({
    myMsg: String
  })
  </script>
  ```
  - **TIP:** 가급적 **"객체를 사용한 선언"을 권장**: ① 각 prop에 대해 상세 규칙(유효성 검사)을 설정해 컴포넌트의 안정성을 높여줌 ② 객체 구문은 그 자체로 컴포넌트의 설명서 역할을 하며, 코드를 통해 명확히 의사소통 가능.
- **props 데이터 사용(22):** props 선언 후 **템플릿에서는 변수처럼**, **JS에서는 props 객체 또는 구조분해**로 접근 가능.
  ```vue
  <!-- ParentChild.vue -->
  <template>
    <div>
      <h2>ParentChild</h2>
      <!-- 템플릿에서 활용해야하는 경우 -->
      <p>{{ myMsg }}</p>
    </div>
  </template>

  <script setup>
  // js에서 props 데이터를 활용해야 하는 경우
  const props = defineProps({ myMsg: String })
  console.log(props.myMsg)

  // 또는 구조분해 할당으로 꺼내 쓰기 (반응형 유지)
  // const { myMsg } = defineProps({ myMsg: String })
  // console.log(myMsg)
  </script>
  ```
  ```vue
  <!-- Parent.vue -->
  <ParentChild my-msg="message" />
  ```
  (devtools 화면에서 ParentChild의 props가 `my-msg: "message"`로 보임)
- **한 단계 더 props 내려 보내기(23~27):**
  - 1/5(23): ParentChild를 부모로 갖는 **ParentGrandChild** 컴포넌트 생성(`<template><div></div></template>`, 빈 `<script setup>`).
  - 2/5(24): ParentChild에 ParentGrandChild 등록.
    ```vue
    <!-- ParentChild.vue -->
    <template>
      <div>
        <h2>ParentChild</h2>
        <p>{{ myMsg }}</p>
        <ParentGrandChild />
      </div>
    </template>

    <script setup>
    import ParentGrandChild from '@/components/ParentGrandChild.vue'
    defineProps({
      myMsg: String,
    })
    </script>
    ```
  - 3/5(25): ParentChild가 Parent로부터 받은 props인 `myMsg`를 ParentGrandChild에게 전달 -> `<ParentGrandChild :my-msg="myMsg" />`. (교재 메모: v-bind를 사용한 동적 props - 이어지는 챕터에서 진행)
  - 4/5(26): ParentChild에서 ParentGrandChild로 전달한 `my-msg`를 props 선언 후 접근.
    ```vue
    <!-- ParentGrandChild.vue -->
    <template>
      <div>
        <p>{{ myMsg }}</p>
      </div>
    </template>

    <script setup>
    defineProps({
      myMsg: String,
    })
    </script>
    ```
  - 5/5(27) 출력 결과 확인: ParentGrandChild가 받아서 출력하는 props는 **Parent에 정의되어 있는 props**이며, **Parent가 props를 변경할 경우 이를 전달받고 있는 ParentChild, ParentGrandChild에서도 모두 업데이트**됨. (화면: "message", "message" 두 줄, devtools props `myMsg: "message"`)

### D. Props 세부사항 (28~33쪽)
- **목차(29):** 1. Props Name Casing(Props 이름 컨벤션) 2. Static Props와 Dynamic Props.
- **1. Props Name Casing(30):**
  - 부모 템플릿에서 **전달**할 때(HTML 속성) -> **kebab-case** (`my-msg`): `<ParentChild my-msg="message" />`
  - 자식 스크립트에서 **선언**할 때(JavaScript) -> **camelCase** (`myMsg`): `defineProps({ myMsg: String })`, 템플릿에서는 `{{ myMsg }}`
- **2. Static props & Dynamic props 1/3(31):** 지금까지 작성한 것은 **Static(정적) props**. `v-bind`를 사용하여 **동적으로 할당된 props**를 사용할 수 있음. (우측 상자: v-bind = 하나 이상의 속성 또는 컴포넌트 데이터를 표현식에 동적으로 바인딩)
  - **TIP "동적 할당이 뭔가요?":** 고정된 값을 전달하는 것이 아니라 **바뀌는 데이터를 연결**하는 것. 곧 부모의 데이터와 자식의 속성을 **실시간으로 연결**하는 것을 의미.
- **2/3(32):** Parent 컴포넌트에 Dynamic props를 정의하고, ParentChild 컴포넌트에 선언 및 출력.
  ```vue
  <!-- Parent.vue -->
  <template>
    <div>
      <ParentChild
        my-msg="message"
        :dynamic-props="name"
      />
    </div>
  </template>

  <script setup>
  import { ref } from 'vue'
  const name = ref('Alice')
  </script>
  ```
  ```vue
  <!-- ParentChild.vue -->
  <template>
    <div>
      <p>{{ myMsg }}</p>
      <p>{{ dynamicProps }}</p>
    </div>
  </template>

  <script setup>
  defineProps({
    myMsg: String,
    dynamicProps: String,
  })
  </script>
  ```
  (교재 그림의 번호 순서: ① `name` 정의 -> ② `:dynamic-props="name"` 전달 -> ③ 자식에서 선언·출력)
- **3/3(33):** Dynamic props 출력 확인. 화면에 `message`, `message`, `Alice`가 출력되고 devtools에 `dynamicProps: "Alice"`, `myMsg: "message"`가 보임.

### E. Props 활용: v-for와 함께 (34~37쪽)
- **1/3(35):** `ParentItem` 컴포넌트를 생성(빈 template/script)하고 Parent의 하위 컴포넌트로 등록 (`import ParentItem from '@/components/ParentItem.vue'`, `<ParentItem />`).
- **2/3(36):** 데이터 정의 및 `v-for` 디렉티브의 반복 요소로 활용 -> **각 반복 요소를 props로 내려 보내기**.
  ```vue
  <!-- Parent.vue -->
  <script setup>
  const items = ref([
    { id: 1, name: '사과' },
    { id: 2, name: '바나나' },
    { id: 3, name: '딸기' },
  ])
  </script>

  <template>
    <div>
      <ParentItem
        v-for="item in items"
        :key="item.id"
        :my-prop="item"
      />
    </div>
  </template>
  ```
  ```vue
  <!-- ParentItem.vue -->
  <template>
    <div>
      <p>{{ myProp.id }}</p>
      <p>{{ myProp.name }}</p>
    </div>
  </template>

  <script setup>
  defineProps({
    myProp: Object
  })
  </script>
  ```
  - **[보강 확인: 36쪽]** 교재 36쪽 Parent.vue 코드에는 `import { ref } from 'vue'` 줄이 **실제로 없음**(script에 `const items = ref([...])`만 있고, 순서도 script가 template보다 앞). 교재 원문 그대로는 `ref is not defined`가 나므로 실행하려면 `<script setup>` 맨 위에 `import { ref } from 'vue'`를 `[보충]`으로 추가해야 함(32쪽 코드에는 import가 있음). 35쪽에는 Parent가 `<ParentItem />` 한 개와 `import ParentItem from '@/components/ParentItem.vue'`만 있는 단순화된 상태.
- **3/3(37):** props 선언 및 출력 결과 확인: 화면에 `message`, `Alice`, `message`(앞의 ParentChild 출력들)에 이어 `1 사과 2 바나나 3 딸기`가 출력. devtools: Parent의 setup에 `items: Array[3] (Ref)`, `name: "Alice" (Ref)`, ParentItem 3개(key 0,1,2 형태).

### F. Component Events / Emit 개념 (38~42쪽)
- **Emit(40):** 9쪽과 같은 그림 재등장 - 부모는 자식에게 데이터를 전달(Pass Props), 자식은 자신에게 일어난 일을 부모에게 알림(**Emit** event). (트리 그림에서 `$emit` 화살표가 위로, `props` 화살표가 아래로)
- **`$emit()`(41):** 자식 컴포넌트가 이벤트를 발생시켜 부모 컴포넌트로 데이터를 전달하는 메서드.
  - emit은 자식 컴포넌트가 부모 컴포넌트에게 특정 이벤트가 발생했음을 알리고 데이터를 전달하는 기능.
  - '내려가는' 데이터 흐름인 Props와 반대로 **'올라가는' 이벤트**를 만들어, 컴포넌트 간의 완전한 상호작용을 가능하게 함.
  - **비유(교재 박스):** Props는 부모가 보낸 **택배** - 열어서 쓸 수만 있고, 내용을 바꾸려면 보낸 사람(부모)에게 요청해야 함. Emit은 자식이 부모에게 거는 **전화** - "이름 바꿔 주세요"라고 요청만 하고, 실제로 바꾸는 건 부모.
- **emit 메서드(42):** 형식 `$emit(event, ...args)`. 자식 컴포넌트가 이벤트를 발생시켜 부모 컴포넌트에게 신호를 보내고 데이터를 전달하는 기능.
  - `event`: 커스텀 이벤트 이름
  - `args`: 추가 인자
  - **TIP "'$' 표기":** Vue가 템플릿에 미리 넣어 둔 **내장 속성·메서드**를 가리킴. 예) Basic Syntax에서 쓴 `$event`, 오늘 배우는 `$emit`, 다음에 배울 `$route`.

### G. 이벤트 발신 및 수신 (43~46쪽)
- **개요(44):** ① `$emit`을 사용하여 **템플릿 표현식에서 직접** 사용자 정의 이벤트를 발신 ② 부모 컴포넌트에서는 `v-on`(또는 `@`)을 사용하여 이벤트를 수신할 수 있음.
  ```vue
  <!-- 자식 컴포넌트 -->
  <button @click="$emit('someEvent')">클릭</button>

  <!-- 부모 컴포넌트 -->
  <ParentComp @some-event="someCallback" />
  ```
- **발신 1/2(45):** ParentChild에서 `someEvent`라는 이름의 사용자 정의 이벤트를 발신.
  ```vue
  <!-- ParentChild.vue -->
  <template>
    <div>
      <button @click="$emit('someEvent')">클릭</button>
    </div>
  </template>
  ```
- **수신 2/2(46):** ParentChild의 부모 Parent는 `v-on`을 사용해 발신된 이벤트를 수신하고, 수신 후 처리할 **콜백 함수**를 호출.
  ```vue
  <!-- Parent.vue -->
  <template>
    <div>
      <ParentChild
        @some-event="someCallback"
        my-msg="message"
        :dynamic-props="name"
      />
    </div>
  </template>

  <script setup>
  const someCallback = function () {
    console.log('ParentChild가 발신한 이벤트를 수신했어요.')
  }
  </script>
  ```
  (화면: message / message / Alice / [클릭] 버튼. 클릭하면 콘솔에 "ParentChild가 발신한 이벤트를 수신했어요." 출력)

### H. emit 이벤트 선언 (47~49쪽)
- **emit 이벤트 선언(48):** `defineEmits()`를 사용하여 발신할 이벤트를 선언.
  - props와 마찬가지로 `defineEmits()`에 작성하는 인자의 데이터 타입에 따라 선언 방식이 나뉨: ① **배열(기본)** ② **객체**(이벤트 인자를 검사하고 싶을 때 - 교재 67쪽 참고).
  - `defineEmits()`는 `<script setup>` 내에서 이벤트를 발신하기 위한 **`emit` 함수를 반환**. (템플릿의 `$emit`과 달리 `<script setup>`에서는 직접 접근할 수 없기 때문)
- **활용(49):** 이벤트 선언 방식으로 추가 버튼을 작성하고 결과 확인.
  ```vue
  <!-- ParentChild.vue -->
  <template>
    <div>
      <button @click="buttonClick">클릭</button>
    </div>
  </template>

  <script setup>
  // emit 이벤트 선언 (배열방식)
  const emit = defineEmits(['someEvent'])

  const buttonClick = function () {
    emit('someEvent')
  }
  </script>
  ```
  ```vue
  <!-- Parent.vue -->
  <template>
    <div>
      <ParentChild
        @some-event="someCallback"
        my-msg="message"
        :dynamic-props="name"
      />
    </div>
  </template>

  <script setup>
  const someCallback = function () {
    console.log('ParentChild가 발신한 이벤트를 수신했어요.')
  }
  </script>
  ```

### I. 이벤트 전달: Event Arguments (50~54쪽)
- **이벤트 인자(51):**
  1. ParentChild에서 이벤트를 발신하여 Parent로 **추가 인자** 전달하기:
     ```js
     // 자식 컴포넌트
     const emit = defineEmits(['emitArgs'])

     const emitArgs = function () {
       emit('emitArgs', 1, 2, 3)
     }
     ```
  2. ParentChild에서 발신한 이벤트를 Parent에서 수신:
     ```js
     // 부모 컴포넌트
     const getNumbers = function (...args) {
       console.log(args)
       console.log(`ParentChild가 전달한 추가인자 ${args}를 수신했어요.`)
     }
     ```
- **활용 1/3(52) 자식:**
  ```vue
  <!-- ParentChild.vue -->
  <template>
    <div>
      <button @click="emitArgs">추가 인자 전달</button>
    </div>
  </template>

  <script setup>
  const emit = defineEmits(['emitArgs'])

  const emitArgs = function () {
    emit('emitArgs', 1, 2, 3)
  }
  </script>
  ```
- **2/3(53) 부모:**
  ```vue
  <!-- Parent.vue -->
  <template>
    <div>
      <ParentChild
        @emit-args="getNumbers"
      />
    </div>
  </template>

  <script setup>
  import { ref } from 'vue'
  import ParentChild from '@/components/ParentChild.vue'

  const getNumbers = function (...args) {
    console.log(args)
    console.log(`ParentChild가 전달한 추가인자 ${args}를 수신했어요.`)
  }
  </script>
  ```
- **3/3(54) 결과 확인:** 화면에 message / message / Alice와 버튼 3개([클릭] [클릭] [추가 인자 전달]). "추가 인자 전달" 클릭 시 콘솔: `(3) [1, 2, 3]`, `ParentChild가 전달한 추가인자 1,2,3을 수신했어요.`

### J. 이벤트 세부사항: Event Name Casing (55~56쪽)
- **(56):** **선언 및 발신** 시 -> **camelCase**, **부모에서 수신** 시 -> **kebab-case**.
  ```vue
  <button @click="$emit('someEvent')">클릭</button>

  <script setup>
    const emit = defineEmits(['someEvent'])

    emit('someEvent')
  </script>
  ```
  ```vue
  <ParentChild @some-event="..." />
  ```
  (props 이름 컨벤션 30쪽과 같은 규칙: 부모 템플릿은 kebab-case, 자식 JS는 camelCase)

### K. emit 이벤트 활용 실습: GrandChild에서 Parent의 name 바꾸기 (57~61쪽)
- **목표(58):** **최하단 컴포넌트 ParentGrandChild에서 Parent 컴포넌트의 `name` 변수 변경 요청하기**. 그림: App > Parent > ParentChild > ParentGrandChild, emit 화살표가 GrandChild에서 Child로.
- **실습 1/4(58):** ParentGrandChild에서 이름 변경을 요청하는 이벤트 발신.
  ```vue
  <!-- ParentGrandChild.vue -->
  <template>
    <div>
      <button @click="updateName">이름 변경</button>
    </div>
  </template>

  <script setup>
  const emit = defineEmits(['updateName'])
  const updateName = function () {
    emit('updateName')
  }
  </script>
  ```
- **2/4(59):** ParentChild가 이벤트를 수신한 뒤 **한 번 더 위로 발신**(릴레이).
  ```vue
  <!-- ParentChild.vue -->
  <template>
    <div>
      <ParentGrandChild :my-msg="myMsg" @update-name="updateName" />
    </div>
  </template>

  <script setup>
  import ParentGrandChild from '@/components/ParentGrandChild.vue'

  const emit = defineEmits(['someEvent', 'emitArgs', 'updateName'])

  const updateName = function () {
    emit('updateName')
  }
  </script>
  ```
  - **교재 박스:** ParentChild는 이벤트를 직접 쓰지 않고 **위로 전달만 함(릴레이)**. 단계가 깊어질수록 늘어나는 이 코드는 **State Management(Pinia) 수업에서 해결**한다고 안내.
  - **[보강 확인: 59쪽]** 확대해 다시 확인: ParentChild.vue의 template은 `<div>` 안에 `<ParentGrandChild :my-msg="myMsg" @update-name="updateName" />` **한 줄뿐**(h2/p 없음). script에는 `import ParentGrandChild ...`, `const emit = defineEmits(['someEvent', 'emitArgs', 'updateName'])`, `updateName` 함수만 있고 **`defineProps`는 이 쪽 코드에 나오지 않음**(그대로면 `myMsg`는 템플릿에서 미선언 상태이므로 실제로는 앞쪽의 `defineProps({ myMsg: String })`이 유지되어야 함 `[보충]`). 박스 문구 원문: "ParentChild는 이벤트를 직접 쓰지 않고 위로 전달만 함 (릴레이) -> 단계가 깊어질수록 늘어나는 이 코드는 State Management(Pinia) 수업에서 해결".
- **3/4(60):** Parent가 이벤트를 수신해 **이름 변수 변경 메서드 호출** (해당 변수를 props로 받는 모든 곳에서 자동 업데이트).
  ```vue
  <!-- Parent.vue -->
  <template>
    <div>
      <ParentChild @update-name="updateName" :dynamic-props="name" />
    </div>
  </template>

  <script setup>
  import { ref } from 'vue'
  import ParentChild from '@/components/ParentChild.vue'

  const name = ref('Alice')
  const updateName = function () {
    name.value = 'Bella'
  }
  </script>
  ```
- **4/4(61):** 버튼 클릭 후 결과 확인: 화면의 [이름 변경] 버튼을 누르면 `Alice`가 `Bella`로 바뀜(빨간 박스로 강조).

### L. 참고 - 정적 & 동적 props 주의사항 (62~64쪽)
- **(64):** 첫 번째는 정적 props로 **문자열 "1"**을 전달, 두 번째는 동적 props로 **숫자 1**을 전달.
  ```vue
  <!-- 1 -->
  <SomeComponent num-props="1" />

  <!-- 2 -->
  <SomeComponent :num-props="1" />

  <!-- 3: 문자열 "false" (참으로 취급) -->
  <SomeComponent is-done="false" />

  <!-- 4: boolean false -->
  <SomeComponent :is-done="false" />
  ```
  - **교재 메모:** boolean도 마찬가지 - 문자열 `"false"`는 **비어 있지 않은 문자열이라 if문에서 참(true)**. **숫자·boolean·배열·객체를 넘길 때는 반드시 `:`(v-bind) 사용.** Boolean 타입으로 선언한 props는 `<SomeComponent is-done />`처럼 **값 없이 쓰면 true**.

### M. 참고 - Props & Emit 객체 선언 문법 (65~67쪽)
- **Props 선언 시 "객체 선언 문법"을 권장하는 이유(66):** 컴포넌트의 의도를 명확히 하여 가독성을 높이고, 다른 개발자가 잘못된 타입의 데이터를 전달했을 때 콘솔에 경고를 출력하여 실수를 방지. 추가로 props에 대한 **유효성 검사**로도 활용 가능.
  ```js
  defineProps({
    // 여러 타입 허용
    propB: [String, Number],
    // 문자열 필수
    propC: {
      type: String,
      required: true
    },
    // 기본 값을 가지는 숫자형
    propD: {
      type: Number,
      default: 10
    },
    ...
  })
  ```
  - 출처 링크(교재 표기): https://vuejs.org/guide/components/props.html#prop-validation
- **emit 이벤트도 "객체 선언 문법"으로 작성 가능(67):** emit 이벤트 또한 객체 구문으로 선언된 경우 **유효성을 검사**할 수 있음.
  ```js
  const emit = defineEmits({
    // 유효성 검사 없음
    click: null,

    // (교재는 앞줄 `click: null,` 끝에 주석 "// submit 이벤트 유효성 검사"를 붙여 둠)
    submit: ({ email, password }) => {
      if (email && password) {
        return true
      } else {
        console.warn('submit 이벤트가 옳지 않음')
        return false
      }
    }
  })

  const submitForm = function (email, password) {
    emit('submit', { email, password })
  }
  ```
  - 출처 링크(교재 표기): https://vuejs.org/guide/components/events.html#events-validation

### N. 참고 - 컴포넌트 v-model (68~71쪽)
- **컴포넌트 v-model 1/2(69):** 컴포넌트에도 `v-model` 사용 가능 - 자식은 **`defineModel()`**로 부모의 값과 바로 연결.
  ```vue
  <!-- Parent.vue -->
  <template>
    <div>
      <p>Parent : {{ searchText }}</p>
      <ParentInput v-model="searchText" />
    </div>
  </template>

  <script setup>
  import { ref } from 'vue'
  import ParentInput from '@/components/ParentInput.vue'

  const searchText = ref('')
  </script>
  ```
  ```vue
  <!-- ParentInput.vue -->
  <template>
    <div>
      <p>ParentInput : {{ model }}</p>
      <input v-model="model">
    </div>
  </template>

  <script setup>
  // 부모의 v-model과 연결된 ref
  const model = defineModel()
  </script>
  ```
  - 교재 박스: 자식에서 `model` 값이 바뀌면 부모의 `searchText`도 변경(양방향). `defineModel()`도 import 없이 쓰는 매크로.
- **컴포넌트 v-model 2/2(70):** 컴포넌트 v-model은 오늘 배운 **props(아래로) + emit(위로)를 한 번에 연결하는 축약형**.

| 위치 | 작성하는 코드 | 실제로 하는 일 |
|---|---|---|
| 부모 | `v-model="searchText"` | `:model-value="searchText"`(props 내려 주기) + `@update:model-value="..."`(emit 받기) |
| 자식 | `const model = defineModel()` | `modelValue` props 선언 + `update:modelValue` emit 선언을 한 줄로 처리 |
  - 교재 박스: Basic Syntax 01의 **"v-model = v-bind + v-on"**과 같은 원리(컴포넌트에서는 props + emit).
  - 출처 링크(교재 표기): https://vuejs.org/guide/components/v-model.html
- **컴포넌트 v-model 데이터 흐름(71):** 부모 -> 자식은 props(`modelValue`), 자식 -> 부모는 emit(`update:modelValue`). 다이어그램:
  - Parent.vue: `const searchText = ref('')`, `<ParentInput v-model="searchText" />`
  - 화살표(아래): `:model-value="searchText"` (props)
  - 화살표(위): `@update:model-value` (emit)
  - ParentInput.vue: `const model = defineModel()`, `<input v-model="model">`, "입력 => model 변경 => 부모로 emit"
  - 하단 요약: Basic Syntax `v-model = :value + @input` => 컴포넌트 `v-model = :model-value + @update:model-value`

### O. 실습 목록 (72쪽)
- **Props:** 3103. 쇼핑 애플리케이션 만들기 - 상품 목록 출력 1 / 3104. 쇼핑 애플리케이션 만들기 - 상품 목록 출력 2 / 2754. 컴포넌트간 데이터 전송하기 1 / 2758. 명함 관리 서비스 만들기 - 명함 삭제 기능
- **Emit:** 3105. 쇼핑 애플리케이션 만들기 - 장바구니 추가 및 삭제 / 2755. 컴포넌트간 데이터 전송하기 2 / 2760. 명함 관리 서비스 만들기 - 명함 생성 컴포넌트

## 문법·API 표
| 이름 | 용도 | 교재 근거 / 주의점 |
|---|---|---|
| `<Child my-msg="값" />` | 정적 props 전달(문자열) | 18, 31쪽. 부모 템플릿은 kebab-case |
| `<Child :my-msg="변수" />` | 동적 props 전달(v-bind) | 31~32쪽. 숫자·boolean·배열·객체는 반드시 `:` 사용(64쪽) |
| `defineProps(['myMsg'])` | props 선언(문자열 배열) | 20쪽. 매크로, import 불필요(19쪽) |
| `defineProps({ myMsg: String })` | props 선언(객체, 권장) | 21쪽. 키=props 이름, 값=생성자(String, Number 등) |
| `const props = defineProps(...)` / 구조분해 | JS에서 props 접근 | 22쪽. 템플릿에서는 변수명 그대로 |
| `{ type, required, default }` / `[String, Number]` | props 유효성 검사 | 66쪽 |
| `$emit('eventName', ...args)` | 템플릿에서 이벤트 발신 | 42, 44쪽 |
| `const emit = defineEmits(['eventName'])` | `<script setup>`에서 emit 함수 얻기(배열) | 48~49쪽 |
| `defineEmits({ submit: (payload) => boolean })` | emit 유효성 검사(객체) | 48, 67쪽 |
| `emit('eventName', a, b, c)` | 추가 인자와 함께 발신 | 51쪽 |
| `<Child @event-name="handler" />` | 부모에서 이벤트 수신 | 44, 46쪽. 부모는 kebab-case |
| `const handler = function (...args) {}` | 추가 인자 수신 | 51, 53쪽 |
| `<Child v-model="x" />` + `const model = defineModel()` | 컴포넌트 v-model | 69~71쪽. `:model-value` + `@update:model-value`와 동일 |

## 직접 만든 예제 (SFC/Vite 프로젝트, 교재와 같은 `<script setup>` 방식)
Todo List 질문(4, 82쪽)에 맞춰 부모가 목록을 관리하고 자식이 항목을 보여 주며 삭제를 요청하는 예 `[보충]`.

```vue
<!-- App.vue -->
<template>
  <TodoList />
</template>

<script setup>
import TodoList from '@/components/TodoList.vue'
</script>
```

```vue
<!-- components/TodoList.vue  (부모: 데이터 소유, 삭제 처리) -->
<template>
  <div>
    <h1>Todo ({{ todos.length }})</h1>
    <TodoItem
      v-for="todo in todos"
      :key="todo.id"
      :todo="todo"
      @remove-todo="removeTodo"
    />
  </div>
</template>

<script setup>
import { ref } from 'vue'
import TodoItem from '@/components/TodoItem.vue'

const todos = ref([
  { id: 1, text: '빨래하기' },
  { id: 2, text: '알고리즘 1문제' },
])

// 자식이 emit한 id를 받아 부모가 직접 목록을 바꾼다.
const removeTodo = function (id) {
  todos.value = todos.value.filter((t) => t.id !== id)
}
</script>
```

```vue
<!-- components/TodoItem.vue  (자식: props로 받고 emit으로 요청) -->
<template>
  <div>
    <span>{{ todo.text }}</span>
    <button @click="onRemove">삭제</button>
  </div>
</template>

<script setup>
const props = defineProps({
  todo: {
    type: Object,
    required: true,
  },
})

const emit = defineEmits(['removeTodo'])

const onRemove = function () {
  // props.todo는 직접 수정하지 않고, 부모에게 "지워 주세요"만 알린다.
  emit('removeTodo', props.todo.id)
}
</script>
```

- 컴포넌트 v-model 예 `[보충]`(교재 69쪽과 같은 구조):
```vue
<!-- Parent.vue -->
<template>
  <p>Parent : {{ searchText }}</p>
  <ParentInput v-model="searchText" />
</template>
<script setup>
import { ref } from 'vue'
import ParentInput from '@/components/ParentInput.vue'
const searchText = ref('')
</script>

<!-- ParentInput.vue -->
<template>
  <input v-model="model">
</template>
<script setup>
const model = defineModel()
</script>
```

## 헷갈리기 쉬운 점
- **방향:** Props는 위 -> 아래(부모 -> 자식), Emit은 아래 -> 위(자식 -> 부모). 부모의 데이터를 바꾸는 주체는 항상 부모(택배/전화 비유, 41쪽).
- **props는 읽기 전용:** 자식에서 재할당하면 경고와 함께 무시. 바꾸고 싶으면 emit으로 부모에게 요청(11, 12쪽). 단, **객체/배열 props는 내부 값을 바꾸면 부모 원본도 바뀌므로 주의**(11쪽 TIP).
- **이름 컨벤션:** props는 전달(부모 템플릿) kebab-case `my-msg` / 선언·사용(자식 JS) camelCase `myMsg`(30쪽). 이벤트도 선언·발신은 camelCase `someEvent`, 수신은 kebab-case `@some-event`(56쪽).
- **정적 vs 동적:** `num-props="1"`은 문자열 "1", `:num-props="1"`은 숫자 1. `is-done="false"`는 문자열이라 참 취급, `:is-done="false"`가 진짜 boolean false(64쪽).
- **`$emit` vs `emit`:** 템플릿 안에서는 `$emit(...)`, `<script setup>` 안에서는 `defineEmits`가 반환한 `emit(...)`(48쪽).
- **매크로:** `defineProps`, `defineEmits`, `defineModel`은 import 없이 사용(19, 69쪽).
- **props 선언 안 하면:** 부모가 내려 보낸 props를 쓰려면 자식에서 명시적으로 선언해야 함(19쪽).
- **중간 컴포넌트 릴레이:** 깊은 컴포넌트의 이벤트는 중간 컴포넌트가 `@update-name`으로 받아 다시 `emit`해야 하는 번거로움이 있음(59쪽) -> 이후 Pinia에서 해결.
- **v-model 컴포넌트:** 부모 `v-model` = `:model-value` + `@update:model-value`, 자식 `defineModel()`이 props 선언 + emit 선언을 한 줄로 처리(70쪽).
- **어느 쪽이 호출하나:** props는 부모가 자식 태그에 속성으로 "주고", emit은 자식이 "호출"하고 부모가 `@이벤트`로 "받는다".

## 확인 문제 원문 (73~75쪽, 총 10문항)
**73쪽**
1. Props에 대한 설명으로 가장 올바른 것은? a) 자식에서 부모로 데이터를 전달하는 속성 b) 부모에서 자식으로 데이터를 전달하는 속성 c) 컴포넌트 간 양방향 데이터 전달 속성 d) 컴포넌트 내부에서만 사용하는 데이터
2. 자식 컴포넌트의 `<script setup>`에서 props를 선언하는 함수는? a) defineProps() b) getProps() c) setProps() d) defineEmits()
3. 부모의 반응형 데이터를 자식에게 동적으로 전달하는 방법은? a) static-prop="data" b) v-on:prop="data" c) v-bind:prop="data" d) v-model:prop="data"
4. Props 이름 컨벤션으로 올바른 것은? a) 전달(kebab-case), 선언(kebab-case) b) 전달(camelCase), 선언(kebab-case) c) 전달(PascalCase), 선언(camelCase) d) 전달(kebab-case), 선언(camelCase)

**74쪽**
5. 자식 컴포넌트가 전달받은 props를 직접 수정하면 안 되는 이유는? a) 성능이 저하되기 때문에 b) 단방향 데이터 흐름 원칙에 위배되기 때문에 c) 에러가 발생하지 않기 때문에 d) 부모 컴포넌트가 알 수 없기 때문에
6. 자식 컴포넌트가 부모에게 이벤트를 알리는 방법은? a) Props b) Emit c) Watch d) Computed
7. `<script setup>`에서 발신할 이벤트를 선언하는 함수는? a) defineProps() b) createEmit() c) defineEmits() d) sendEvent()
8. 부모 컴포넌트에서 자식의 이벤트를 수신하는 디렉티브는? a) v-bind b) v-on c) v-if d) v-model

**75쪽**
9. 자식이 부모에게 데이터를 함께 전달하는 방법으로 올바른 것은? a) emit('myEvent', data) b) emit('myEvent').data c) props.myEvent = data d) emit(data, 'myEvent')
10. v-for를 사용하여 여러 자식 컴포넌트를 렌더링할 때, 각 항목의 데이터를 어떻게 전달해야 하나요? a) v-model을 사용한다. b) 동적 props를 사용한다. c) 정적 props를 사용한다. d) emit을 사용한다.

## 정답과 해설 (76~77쪽, 정답·해설 쪽은 확대해서 읽음)
정답 요약 줄: 1. b) 2. a) 3. c) 4. d) 5. b) 6. b) (76쪽) / 7. c) 8. b) 9. a) 10. b) (77쪽)

| 번호 | 정답 | 해설 (교재 해설을 풀어 쓴 것) |
|---|---|---|
| 1 | b) 부모에서 자식으로 데이터를 전달하는 속성 | Props는 부모 컴포넌트가 자식에게 데이터를 전달하는 단방향 데이터 흐름의 핵심 |
| 2 | a) defineProps() | `defineProps()` 매크로를 사용해 부모로부터 전달받을 props를 명시적으로 선언해야 함 |
| 3 | c) v-bind:prop="data" | `v-bind`(또는 약어 `:`)를 사용해야 부모의 동적인 데이터를 props로 전달할 수 있음 |
| 4 | d) 전달(kebab-case), 선언(camelCase) | HTML 속성에서는 kebab-case(`my-msg`), JavaScript에서는 camelCase(`myMsg`)로 작성 |
| 5 | b) 단방향 데이터 흐름 원칙에 위배되기 때문에 | 데이터 흐름을 예측하기 어렵게 만드는 것을 방지하기 위해 props는 읽기 전용으로 사용해야 함 |
| 6 | b) Emit | 자식은 emit을 통해 특정 이벤트가 발생했음을 부모에게 알리고 데이터를 전달할 수 있음 |
| 7 | c) defineEmits() | `defineEmits()`는 컴포넌트가 발신할 이벤트를 명시적으로 선언하고, emit 함수를 반환함 |
| 8 | b) v-on | `v-on`(또는 약어 `@`) 디렉티브를 사용하여 자식 컴포넌트가 발신한 이벤트를 수신하고 처리함 |
| 9 | a) emit('myEvent', data) | emit 함수의 첫 번째 인자는 이벤트 이름, 두 번째부터는 전달할 데이터를 순서대로 작성 |
| 10 | b) 동적 props를 사용한다. | `v-for`의 각 반복 아이템을 `:my-prop="item"`과 같이 동적 props로 전달해야 함 |

(76쪽 상단 답 요약 줄 원문: "1. b) 부모에서 자식으로 데이터를 전달하는 속성 2. a) defineProps() 3. c) v-bind:prop="data" 4. d) 전달(kebab-case), 선언(camelCase) 5. b) 단방향 데이터 흐름 원칙에 위배되기 때문에 6. b) Emit". 77쪽 상단: "7. c) defineEmits() 8. b) v-on 9. a) emit('myEvent', data) 10. b) 동적 props를 사용한다.")

## 활동 정리 (78~82쪽)
- **핵심 키워드 표(78):**

| 개념 | 설명 | 예시 |
|---|---|---|
| props | 부모가 자식에게 데이터를 전달하는 속성 | `<ParentChild :my-msg="parentData">` |
| 단방향 데이터 흐름 | 데이터는 부모에서 자식으로만 흐름 | Props는 자식에게 읽기 전용으로 전달됨 |
| defineProps | 자식에서 전달받은 props를 선언 | `defineProps({ myMsg: String })` |
| 동적 props | v-bind로 반응형 데이터를 전달 | `<ParentItem :my-prop="item">` |
| `$emit` | 자식이 부모에게 이벤트를 발신 | `<button @click="$emit('event')">` |
| defineEmits | 발신할 이벤트를 script에서 선언 | `const emit = defineEmits(['myEvent'])` |
| 이벤트 전달 | emit으로 부모에게 데이터를 전달 | `emit('myEvent', data)` |
- **요약 Props 1/2(79):** 부모 컴포넌트가 자식 컴포넌트에게 데이터를 전달할 때 사용하는 특별한 속성 / 자식 컴포넌트는 전달받은 props를 직접 수정할 수 없으며, 읽기 전용으로 사용하는 것을 권장 / 자식 컴포넌트: `defineProps()` 매크로를 사용해 전달받을 props를 선언, 문자열 배열 `['myMsg']` 또는 객체 `{ myMsg: String }` 형태로 선언, 유효성 검사를 위해 객체 형식이 권장.
- **요약 Props 2/2(80):** 부모 컴포넌트 - 자식 컴포넌트 태그에 속성처럼 props를 전달 / Props 이름 컨벤션 - HTML 템플릿에서는 kebab-case(`my-msg`)로, JavaScript 스크립트에서는 camelCase(`myMsg`)로 작성 / 정적 vs 동적 Props - 정적 Props: 고정된 문자열 값을 전달(`my-msg="hello"`), 동적 Props: `v-bind`(또는 약어 `:`)를 사용하여 부모의 반응형 데이터를 전달(`:my-msg="parentData"`).
- **요약 Emit(81):** 자식 컴포넌트가 부모 컴포넌트에게 특정 이벤트가 발생했음을 알리고 데이터를 함께 전달하는 기능 / 자식 컴포넌트: `<script setup>` 안에서 `defineEmits()` 매크로를 사용해 발신할 이벤트를 선언, `defineEmits()`는 emit 함수를 반환하며 이 함수를 호출해 이벤트를 발신(`emit('eventName', data)`) / 부모 컴포넌트: `v-on`(또는 약어 `@`) 디렉티브를 사용해 자식이 발신한 이벤트를 수신(`@event-name="handlerMethod"`), 자식이 emit으로 전달한 데이터는 부모의 핸들러 메서드에서 매개변수로 받을 수 있음.
- **학습 시작 질문 재확인(82):** "Todo List를 만든다고 상상해봅시다. 전체 목록은 부모가, 각 항목은 자식이 보여줍니다. 이 둘은 어떻게 협력할까요?" 1. 부모는 자식에게 '오늘 할 일'의 내용이 무엇인지 **Props**로 알려줌. 2. 자식 내의 '삭제' 버튼이 눌리면 그 사실을 부모에게 **Emit**으로 알려주고, 실제 목록에서 해당 항목을 지우도록 요청해야 함. 이처럼 **Props는 위에서 아래로, Emit은 아래에서 위로 흐르는 '단방향 데이터 흐름'**은 Vue를 예측 가능하고 안정적으로 만드는 핵심 원칙. 이제 우리는 이 원칙을 사용해 컴포넌트들을 체계적으로 조립할 수 있음.
- **83쪽:** "감사합니다" 마무리 슬라이드.

## 이 노트의 한계 / 신뢰도
- 1~83쪽을 모두 한 쪽씩 넘겨 읽었고, 코드와 문장은 화면 판독 기준으로 옮김. 화면 캡처(devtools 스크린샷 등)는 설명용이라 핵심 값만 반영.
- 확인 문제 10개는 원문·보기·정답·해설을 모두 옮김(73~77쪽은 확대 캡처로 읽음).
- 작은 글씨로 완전히 확신하지 못한 곳:
  - (보강조사로 해소) 36쪽: `import { ref } from 'vue'`는 교재 코드에 **없음**(확정, 본문 36쪽 항목 참조). 59쪽: ParentChild template은 ParentGrandChild 한 줄뿐(확정). 79쪽: 교재 원문은 "defineProps() 매크로를 **사용해** 전달받을 props를 선언"이며 '사해'는 오기였음(본 노트 이전 판의 판독 오류, 수정함).
  - 남은 [확인 필요]: 없음. (devtools 스크린샷 안의 작은 글씨 값은 핵심만 반영.)
- 교재에 없는 내용은 `[보충]`으로 표시함(Todo List 예제, 컴포넌트 v-model 예제).

## 읽은 쪽
- 1~83쪽 전부 (표지·절 제목 슬라이드 포함).
