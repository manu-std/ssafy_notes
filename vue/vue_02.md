# 2. 16기_파이썬_1130_오전_Vue_Basic_Syntax_01  (정밀 검토판)

> 검토 범위: 전체 94쪽 중 1~94쪽을 모두 넘겨 가며 확인함. 쪽수는 뷰어의 "n / 94" 번호 기준(슬라이드 하단 인쇄 번호와 일치).
> 이전 판은 목차·확인 문제·활동 정리만 보고 쓴 것이라 본문(6~83쪽)이 비어 있었음. 이 판은 본문 전체를 반영함.

## 한 줄 요약
Vue 템플릿 구문(`{{ }}`, `v-html`, 디렉티브)과 핵심 디렉티브 3종 — 속성/클래스/스타일을 동적으로 연결하는 `v-bind`, DOM 이벤트를 받는 `v-on`(수식어 포함), 폼 값을 양방향으로 묶는 `v-model` — 을 CDN 방식으로 익힌다. `v-model`은 `v-bind(:value) + v-on(@input)`의 축약형이라는 것이 핵심 연결고리.

## 전체 흐름 (쪽 순서)
| 쪽 | 내용 |
|---|---|
| 1 | 표지 (Vue Basic Syntax 1) |
| 2~3 | 목차 |
| 4~5 | 학습 시작 질문(v- 접두사의 의미), 학습 목표 7개 |
| 6~13 | Template Syntax: Text Interpolation, Raw HTML, Attribute Bindings, JavaScript Expressions, Expressions 주의사항 |
| 14~20 | Directive: 정의, 특징, 전체 구문(Name/Argument/Modifiers/Value), Arguments, Modifiers, Built-in Directives |
| 21~24 | Dynamically data binding / v-bind 소개 |
| 25~28 | v-bind: Attribute Bindings(약어 `:`, 동적 인자 `[ ]`) |
| 29~40 | v-bind: Class and Style Bindings(객체/배열 4종), v-bind 종합 |
| 41~44 | Event Handling / v-on 소개와 구성(`@`, handler 종류) |
| 45~50 | Inline handlers, Method handlers, 사용자 지정 인자, `$event` |
| 51~59 | Modifiers: Event Modifiers(.prevent .stop .self), 버블링 정리, Key Modifiers, v-on 종합 |
| 60~64 | Form Input Bindings: v-bind + v-on 방식과 양방향 흐름 |
| 65~74 | v-model: 정의, 다양한 입력 양식(checkbox/select), 수식어(.lazy .number .trim) |
| 75~82 | 참고: 접두어 `$`, IME, Ref Unwrap 주의사항 |
| 83 | 실습 목록 |
| 84~87 | 확인 문제 12개와 정답·해설 |
| 88~93 | 활동 정리 |
| 94 | 마무리 |

## 핵심 개념 (쪽수 포함)

### A. 학습 시작·목표 (4~5쪽)
- **학습 시작 질문(4):** "HTML 속성 앞에 붙는 `v-`라는 접두사는 무엇을 의미할까요?" 세 개의 빈칸 퀴즈.
  1. HTML 태그의 속성 값을 Vue의 데이터와 동적으로 연결 → ( )
  2. 버튼 클릭과 같은 사용자의 이벤트를 감지하고 지정된 함수를 실행 → ( )
  3. `<input>`과 같은 폼(Form) 요소의 값과 데이터를 실시간으로 동기화 → ( )
  - 답은 93쪽에서 공개: 1) `v-bind` 2) `v-on` 3) `v-model`.
- **학습 목표(5):** ① `v-` 접두사 디렉티브의 개념과 역할 이해 ② `v-bind`로 HTML 속성 동적 바인딩 ③ 객체·배열로 class와 style 동적 바인딩 ④ `v-on`으로 DOM 이벤트를 수신하고 메서드 실행 ⑤ `.prevent` 같은 이벤트 수식어로 이벤트 동작 제어 ⑥ `v-model`로 폼 요소 양방향 바인딩 ⑦ `v-model`이 `v-bind`와 `v-on`의 조합임을 이해.

### B. Template Syntax (6~13쪽)
- **정의(7):** Vue는 DOM을 컴포넌트 인스턴스의 데이터와 선언적으로 바인딩할 수 있는 **HTML 기반 템플릿 구문**을 사용. 박스 설명: '선언적 바인딩'은 화면이 **어떤 모습이어야 하는지만** HTML에 적어 두는 방식이고, 그 모습을 어떻게 바꿀지는 Vue가 알아서 처리. 템플릿 구문 = HTML에 Vue만의 특별한 문법을 추가해 쓰는 것. (말풍선) 데이터 바인딩 = 자바스크립트 데이터와 화면을 동기화하여 연결하는 것.
- **종류(8):** Text Interpolation / Raw HTML / Attribute Bindings / JavaScript Expressions 4가지.
- **1. Text Interpolation(9):** 데이터 바인딩의 가장 기본적인 형태. 이중 중괄호 구문(콧수염 구문) 사용. 해당 컴포넌트 인스턴스의 `msg` 속성 값으로 대체되고, `msg`가 바뀔 때마다 업데이트됨.
  ```html
  <p>Message: {{ msg }}</p>
  ```
  ```js
  const msg = ref('Hello')
  ```
- **2. Raw HTML(10):** 콧수염 구문은 데이터를 **일반 텍스트**로 해석하므로, 실제 HTML을 출력하려면 `v-html` 사용. `v-html`은 받은 문자열을 HTML로 그대로 실행하므로 **사용자가 입력한 내용에는 절대 사용하지 않음(XSS 공격 위험)**.
  ```html
  <div v-html="rawHtml"></div>
  ```
  ```js
  const rawHtml = ref('<span style="color:red">This should be red.</span>')
  ```
  → 화면에 빨간 글씨 "This should be red." 가 출력되고, 개발자 도구에서도 실제 `<span>` 요소로 들어가 있음.
- **3. Attribute Bindings(11):** 콧수염 구문은 HTML 속성 안에서 쓸 수 없으므로 `v-bind` 사용("이어지는 챕터에서 학습 예정"). HTML의 id 속성 값이 Vue의 `dynamicId`와 동기화됨. **바인딩 값이 `null`이나 `undefined`이면 해당 속성은 렌더링된 요소에서 제거됨.**
  ```html
  <div v-bind:id="dynamicId"></div>   →   <div id="my-id"></div>
  ```
  ```js
  const dynamicId = ref('my-id')
  ```
- **4. JavaScript Expressions(12):** 모든 데이터 바인딩 안에서 JS 표현식의 모든 기능을 지원. 표현식을 쓸 수 있는 위치는 ① 콧수염 구문 내부 ② 모든 디렉티브의 속성 값(`v-`로 시작하는 특수 속성). (말풍선) JS 표현식 = 하나의 값으로 평가(계산)될 수 있는 모든 코드 조각.
  ```html
  {{ number + 1 }}
  {{ ok ? 'YES' : 'NO' }}
  {{ message.split('').reverse().join('') }}
  <div v-bind:id="`list-${id}`"></div>
  ```
- **Expressions 주의사항(13):** 각 바인딩에는 **하나의 단일 표현식만** 포함 가능. 표현식 = 값으로 평가될 수 있는 코드 조각(`return` 뒤에 쓸 수 있는 코드). 작동하지 않는 예:
  ```html
  <!-- 표현식이 아닌 문(statement) -->
  {{ const number = 1 }}
  <!-- 제어문은 삼항 표현식을 사용해야 함 -->
  {{ if (ok) { return message } }}
  ```

### C. Directive (14~20쪽)
- **정의(15):** `v-` 접두사가 있는 특수 속성. DOM 요소에 특정 **반응형 동작**을 적용하는 명령어. `v-if`는 조건에 따라 렌더링, `v-for`는 배열을 반복 출력하는 등 다양한 반응형 동작을 연결. JS 로직을 HTML 템플릿 안에서 선언적으로 사용하게 해 코드를 깔끔하고 직관적으로 유지하게 도와주는 도구.
- **특징(16):** 디렉티브의 속성 값은 **단일 JS 표현식**이어야 함(단, `v-for`, `v-on`, `v-slot`은 예외). 표현식 값(예: `"seen"`)이 바뀌면 DOM에 반응적으로 업데이트가 적용됨. **`v-on`이 예외인 이유:** `count++; log()`처럼 문(statement)도 쓸 수 있기 때문. 예: `<p v-if="seen">Hi There</p>`.
  - **TIP:** 디렉티브 안에는 `if`문 같은 문장을 쓸 수 없고, 하나의 값으로 귀결되는 표현식만 가능. 문자열 리터럴을 값으로 주려면 `"'문자열'"`처럼 따옴표로 한 번 더 감싸야 함.
- **전체 구문(17):** `v-on:submit.prevent="onSubmit"` 를 예로 4요소 분해.

| 요소 | 의미 | 예에서 |
|---|---|---|
| Name(이름) | 핵심 이름, 어떤 종류의 기능을 수행할지 | `v-on` (v-로 시작, 약어를 쓰면 생략 가능) |
| Argument(전달 인자) | 디렉티브가 '무엇에 대해' 동작할지 알려주는 구체적 대상 | `submit` (콜론 또는 약어 기호 뒤) |
| Modifiers(수식어) | 점(.)으로 표시되는 특별한 접미사, 디렉티브의 기본 동작을 수정 | `.prevent` (앞에 점) |
| Value(값) | 디렉티브에 연결될 JS 표현식 | `"onSubmit"` |
- **Arguments(18):** 일부 디렉티브는 디렉티브 뒤에 콜론(`:`)으로 표시되는 인자를 사용. `<a v-bind:href="myUrl">Link</a>`에서 `href`는 a 요소의 href 속성 값을 myUrl에 바인딩하게 하는 v-bind의 인자. `<button v-on:click="doSomething">Button</button>`에서 `click`은 수신할 이벤트 이름을 쓰는 v-on의 인자.
- **Modifiers(19):** 점(`.`)으로 표시되는 특수 접미사로, 디렉티브가 특별한 방식으로 바인딩되어야 함을 나타냄. `.prevent`는 발생한 이벤트에서 `event.preventDefault()`를 호출하라고 v-on에 지시. `<form v-on:submit.prevent="onSubmit"><input type="submit"></form>`. **TIP:** 한 디렉티브에 여러 수식어를 이어 붙일 수 있음(예: `@click.stop.prevent`).
- **Built-in Directives(20):** v-text, v-show, v-if, v-for, … (공식 문서 https://vuejs.org/api/built-in-directives.html). 이번 교재에서 다루는 것은 v-html(10쪽)·v-bind·v-on·v-model.

### D. v-bind (21~40쪽)
- **정의(23):** 하나 이상의 속성 또는 컴포넌트 데이터를 표현식에 동적으로 바인딩. HTML 태그의 속성을 Vue 데이터와 실시간 연결해 동적으로 제어하는 디렉티브. 데이터 값에 따라 이미지, 스타일, 클래스 등을 자유롭게 변경 가능. 24쪽 목차: ① Attribute Bindings ② Class and Style Bindings.
- **Attribute Bindings(26):** HTML 속성 값을 Vue 상태 값과 동기화.
  ```html
  <!-- v_bind.html -->
  <img v-bind:src="imageSrc">
  <a v-bind:href="myUrl">Move to url</a>
  ```
  - **약어:** `:` (콜론) → `<img :src="imageSrc">`, `<a :href="myUrl">Move to url</a>`
  - **TIP (Vue 3.4+):** 속성 이름과 변수 이름이 같으면 값 생략 가능 → `<img :src>` == `<img :src="src">`
- **Dynamic attribute name(동적 인자 이름, 27):** 대괄호 `[ ]`로 감싸 directive argument 자리에 JS 표현식을 쓸 수 있음. 표현식이 평가된 값이 최종 argument로 사용됨. `<button :[key]="myValue"></button>`. **주의:** 대괄호 안 이름은 반드시 **소문자**로 작성(HTML 파일에 템플릿을 직접 쓸 때의 제약, `.vue` 파일에서는 제약 없음). **TIP:** 대괄호 안의 값이 `null`이면 해당 속성이나 이벤트 리스너가 아예 제거됨. 대괄호 안에는 띄어쓰기나 따옴표를 쓸 수 없음.
- **Attribute Bindings 예시(28):**
  ```html
  <img v-bind:src="imageSrc">
  <a v-bind:href="myUrl">Move to url</a>
  <img :src="imageSrc">
  <a :href="myUrl">Move to url</a>
  <p :[dynamicattr]="dynamicValue">…</p>
  ```
  ```js
  const app = createApp({
    setup() {
      const imageSrc = ref('https://picsum.photos/200')
      const myUrl = ref('https://www.google.co.kr/')
      const dynamicattr = ref('title')
      const dynamicValue = ref('Hello Vue.js')
      return { imageSrc, myUrl, dynamicattr, dynamicValue }
    }
  })
  app.mount('#app')
  ```
  (화면에는 이미지 두 개가 나오고 개발자 도구에서 `src`, `href`, `title="Hello Vue.js"`가 채워진 것을 보여 줌.)
- **Class and Style Bindings 개요(30):** `class`와 `style`도 HTML 속성이므로 `v-bind`로 문자열 값을 동적 할당 가능. 다만 Vue는 이 두 속성을 `v-bind`로 쓸 때 **객체 또는 배열**로 작성하도록 지원함(문자열 연결은 번거롭고 오류 나기 쉬워서). 가능한 경우 4가지: Binding HTML Classes(1.1 Objects, 1.2 Arrays) / Binding Inline Styles(2.1 Objects, 2.2 Arrays).
- **1.1 Classes — Objects 1/3 (31):** 객체를 `:class`에 전달해 클래스를 동적으로 전환. `isActive`의 Boolean 값이 `active` 클래스의 존재를 결정.
  ```js
  const isActive = ref(true)
  ```
  ```html
  <div :class="{ active: isActive }">Text</div>   →   <div class="active">Text</div>
  ```
- **Objects 2/3 (32):** 객체에 필드를 더 넣어 여러 클래스를 전환. `:class`는 일반 `class` 속성과 함께 사용 가능.
  ```js
  const isActive = ref(false)
  const hasInfo = ref(true)
  ```
  ```html
  <div class="static" :class="{ active: isActive, 'text-primary': hasInfo }">Text</div>
  → <div class="static text-primary">Text</div>
  ```
- **Objects 3/3 (33):** inline이 아닌 반응형 변수로 객체를 한 번에 작성. 코드 주석: "ref 안에 넣은 ref(isActive)는 꺼낼 때 `.value` 없이 자동으로 풀림".
  ```js
  const isActive = ref(false)
  const hasInfo = ref(true)
  const classObj = ref({ active: isActive, 'text-primary': hasInfo })
  ```
  ```html
  <div class="static" :class="classObj">Text</div>   →   <div class="static text-primary">Text</div>
  ```
- **1.2 Classes — Arrays 1/2 (34):** `:class`를 배열에 바인딩해 클래스 목록 적용.
  ```js
  const activeClass = ref('active')
  const infoClass = ref('text-primary')
  ```
  ```html
  <div :class="[activeClass, infoClass]">Text</div>   →   <div class="active text-primary">Text</div>
  ```
- **Arrays 2/2 (35):** 배열 구문 안에서 객체 구문 사용.
  ```js
  const isActive = ref(false)
  const infoClass = ref('text-primary')
  ```
  ```html
  <div :class="[{ active: isActive }, infoClass]">Text</div>   →   <div class="text-primary">Text</div>
  ```
  (isActive가 false이므로 active는 빠지고 text-primary만 남음)
- **2.1 Styles — Objects 1/3 (36):** `:style`은 HTML `style` 속성에 JS 객체를 바인딩.
  ```js
  const activeColor = ref('crimson')
  const fontSize = ref(50)
  ```
  ```html
  <div :style="{ color: activeColor, fontSize: fontSize + 'px' }">Text</div>
  → <div style="color: crimson; font-size: 50px;">Text</div>
  ```
- **Objects 2/3 (37):** 실제 CSS처럼 `:style`은 **kebab-cased 키 문자열**도 지원(단, **camelCase 작성을 권장**).
  ```html
  <div :style="{ color: activeColor, 'font-size': fontSize + 'px' }">Text</div>
  ```
- **Objects 3/3 (38):** inline이 아닌 반응형 변수로 객체를 한 번에 작성.
  ```js
  const activeColor = ref('crimson')
  const fontSize = ref(50)
  const styleObj = ref({
    color: activeColor,
    fontSize: fontSize.value + 'px'
  })
  ```
  ```html
  <div :style="styleObj">Text</div>
  ```
  - **TIP:** `.value`로 꺼낸 값은 **그 순간의 복사본**. 다른 값에 따라 계속 다시 계산되어야 하는 객체는 다음 시간에 배울 `computed`로 만든다.
  - (참고: 위 코드에서 `activeColor`는 ref 그대로 넣었고 `fontSize`는 `.value + 'px'`라서 복사본이 됨 — 교재가 두 방식을 함께 보여 준다.)
- **2.2 Styles — Arrays (39):** 여러 스타일 객체를 배열로 작성해 `:style`에 바인딩. 객체들이 병합되어 같은 요소에 적용되며, **같은 속성이 겹치면 뒤에 오는 객체가 우선**.
  ```js
  const styleObj2 = ref({ color: 'blue', border: '1px solid black' })
  ```
  ```html
  <div :style="[styleObj, styleObj2]">Text</div>
  → style="color: blue; font-size: 50px; border: 1px solid black;"
  ```
- **v-bind 종합(40):** 공식 문서(https://vuejs.org/api/built-in-directives.html#v-bind) 화면 캡처.

### E. v-on / Event Handling (41~59쪽)
- **정의(43):** DOM 요소에 이벤트 리스너를 연결 및 수신하는 디렉티브. 버튼 클릭, 키보드 입력 등 사용자의 이벤트를 감지하고 지정된 코드를 실행. "버튼을 누르면 A를 실행하세요."와 같은 로직을 구현.
- **구성(44):** `v-on:event="handler"`. 약어는 `@` → `@event="handler"`. handler 종류 2가지: **Inline handlers**(이벤트가 트리거될 때 실행될 JS 코드), **Method handlers**(컴포넌트에 정의된 메서드 이름).
- **1. Inline handlers(45):** 주로 간단한 로직에 사용. 복잡한 표현식이 들어가면 템플릿에서 이해하기 어렵고, 재사용이 불가능해 유지보수가 어려움.
  ```js
  const count = ref(0)
  ```
  ```html
  <button @click="count++">Add 1</button>
  <p>Count: {{ count }}</p>
  ```
- **2. Method Handlers 1/2 (46):** `setup`에 정의된 메서드를 호출하는 방식. 로직이 복잡하면 메서드로 분리하면 템플릿이 간결해지고 재사용하기 좋음. Inline handlers로 불가능한 대부분의 상황에서 사용.
  ```js
  const increase = function () { count.value += 1 }
  ```
  ```html
  <button @click="increase">Hello</button>
  ```
  (화면: "Count: 4" 와 Hello 버튼)
- **Method Handlers 2/2 (47):** `@click="myFunc"`처럼 **괄호 없이** 메서드 이름만 연결하면, 핸들러의 **첫 번째 인자로 DOM의 `event` 객체가 자동 전달**됨. (말풍선) event 객체 = 이벤트 발생 시 이벤트 상세 정보를 담아 전달되는 객체.
  ```js
  const name = ref('Alice')
  const myFunc = function (event) {
    console.log(event)
    console.log(event.currentTarget)
    console.log(`Hello ${name.value}!`)
  }
  ```
  ```html
  <button @click="myFunc">Hello</button>
  ```
  → 콘솔: `PointerEvent {isTrusted: true, ...}`, `<button>Hello</button>`, `Hello Alice!`
  - **TIP:** `currentTarget` → 이벤트 리스너가 붙어 있는 요소 / `target` → 실제로 클릭된 요소.
- **사용자 지정 인자 전달(48):** 기본 이벤트 대신 사용자 지정 인자를 전달할 수도 있음.
  ```js
  const greeting = function (message) { console.log(message) }
  ```
  ```html
  <button @click="greeting('hello')">Say hello</button>
  <button @click="greeting('bye')">Say bye</button>
  ```
  → 콘솔에 hello / bye. 이어지는 질문: "event 객체도 인자로 같이 받고 싶을 때는 어떻게 할까?"
- **Inline Handlers에서의 event 인자 접근 1/2 (49):** Inline handler에서 원래 DOM 이벤트에 접근하려면 **`$event` 변수**를 메서드에 전달.
  ```js
  const warning = function (message, event) {
    console.log(message)
    console.log(event)
  }
  ```
  ```html
  <button @click="warning('경고입니다', $event)">Warning</button>
  ```
  → 콘솔: 경고입니다 / PointerEvent {...}
- **2/2 (50):** `$event`를 전달하는 **위치는 상관 없음**.
  ```js
  const danger = function (msg1, event, msg2) {
    console.log(msg1); console.log(event); console.log(msg2)
  }
  ```
  ```html
  <button @click="danger('위험', $event, '합니다')">Danger</button>
  ```
  → 콘솔: 위험 / PointerEvent / 합니다
- **Event Modifiers(52):** Vue는 `event.preventDefault()` 같은 코드를 메서드 안에 직접 쓰지 않도록 Event Modifiers를 제공(`stop`, `prevent`, `self` 등). 목적: 메서드 로직을 **순수하게 데이터 관련 처리에만 집중**시키기 위함.
  ```html
  <form @submit.prevent="onSubmit">...</form>
  <a @click.stop.prevent="onLink">...</a>
  ```
  - (말풍선) Modifiers = 디렉티브 뒤에 점(`.`)으로 붙여 특별한 동작을 추가하는 기능.
  - **주의:** Modifiers는 chained(연쇄)로 쓸 수 있고, **작성한 순서대로 실행**되므로 순서에 유의.

| 코드 | 동작 |
|---|---|
| `@click.prevent.self` | 자기 자신과 **자식 요소 클릭의 기본 동작까지 모두** 막음 |
| `@click.self.prevent` | **자기 자신을 클릭했을 때만** 기본 동작을 막음 |
- **Event Modifiers 예시1(53):** form에서 submit 이벤트가 발생하면 기본 동작(새로고침)을 취소하고 `onSubmit` 호출.
  ```html
  <form @submit.prevent="onSubmit">
    <input type="submit">
  </form>
  ```
  ```js
  const onSubmit = function () { console.log('onSubmit') }
  ```
- **예시2 (54~56쪽):** 버블링 + `.prevent` + `.stop` 비교. (말풍선) **버블링 = 한 요소의 이벤트가 부모·조상 요소로 퍼져나가는 현상.**
  ```html
  <div v-on:click="detectBubble">
    <a href="https://www.google.com/">onLink</a><br>
    <a @click.prevent="onLink" href="https://www.google.com/">onLink</a><br>
    <a @click.stop.prevent="onLink" href="https://www.google.com/">onLink</a>
  </div>
  ```
  ```js
  const detectBubble = function () { console.log('detectBubble') }
  const onLink = function () { console.log('onLink') }
  ```

| 클릭한 a 태그 | 결과 (쪽) |
|---|---|
| 첫 번째 (수식어 없음) | 버블링으로 부모 div의 `detectBubble` 호출, google 페이지로 이동 (54) |
| 두 번째 (`.prevent`) | `onLink` 호출 후 버블링으로 `detectBubble`도 호출. prevent로 기본 동작(링크 이동)은 취소 → 콘솔 `onLink`, `detectBubble` (55) |
| 세 번째 (`.stop.prevent`) | `onLink`만 호출. stop으로 버블링 중단 → `detectBubble` 호출 안 됨, prevent로 이동도 안 함 → 콘솔 `onLink` (56) |
- **버블링과 .stop / .prevent 정리(57):** `stop`은 이벤트 **전파 차단**, `prevent`는 브라우저 **기본 동작 취소** ➔ **서로 다른 개념**. 그림 3칸 요약:
  - 버블링(기본 동작): `div @click="outer"` 안에 `button @click="inner"` → inner 실행 → 부모로 전파 → outer 실행. 출력: inner, outer
  - `@click.stop="inner"`: `event.stopPropagation()`. inner 실행 후 부모 전파 차단. 출력: inner ("이 클릭은 여기서 끝")
  - `@submit.prevent`: `event.preventDefault()`. 브라우저 기본 동작 취소(form 제출 → 새로고침 X, a 태그 → 이동 X). **전파와 무관, 둘은 다른 개념**
- **Key Modifiers(58):** 키보드 이벤트를 수신할 때 특정 키에 대한 별도 수식어를 사용 가능.
  - 예시1: Enter 키가 눌렸을 때만 `onSubmit` 호출 → `<input @keyup.enter="onSubmit">`
  - 예시2: Ctrl + Enter로 댓글 등록 → `<textarea @keydown.ctrl.enter="submitComment"></textarea>`
- **v-on 종합(59):** 공식 문서(…built-in-directives.html#v-on) 캡처. 수식어 목록(.stop, .prevent, .capture, .self, .once, .passive 등)이 보이나 글씨가 작아 세부는 읽지 못함 [확인 필요: 59쪽 원본].

### F. Form Input Bindings (60~64쪽)
- **정의(61):** form을 처리할 때 사용자가 input에 입력하는 값을 실시간으로 JS 상태에 동기화해야 하는 경우 = **양방향 바인딩**. 방법 2가지: ① `v-bind`와 `v-on`을 함께 사용 ② `v-model` 사용.
- **v-bind와 v-on을 함께 사용(63):** ① `v-bind`로 input 요소의 `value` 속성을 반응형 변수에 연결 ② `v-on`으로 `input` 이벤트가 발생할 때마다 input의 현재 값을 반응형 변수에 저장.
  ```js
  // form_input_bindings.html
  const inputText1 = ref('')
  const onInput = function (event) {
    inputText1.value = event.currentTarget.value
  }
  ```
  ```html
  <p>{{ inputText1 }}</p>
  <input :value="inputText1" @input="onInput">
  ```
- **양방향 흐름(64):** `:value`는 데이터 ➔ 화면, `@input`은 화면 ➔ 데이터. 이 두 방향을 합친 축약형이 `v-model`. 그림: 데이터(`const inputText = ref('')`) —`:value="inputText"`(데이터⇒화면)→ input 요소(사용자 입력 "안녕", 이벤트 객체의 `event.target.value`) —`@input`(화면⇒데이터)→ 데이터. 하단 식:
  `<input :value="inputText" @input="onInput">` == `<input v-model="inputText">`
  (하단 작은 주석은 한글(IME) 입력과 관련된 내용으로 보이나 판독 불가 [확인 필요: 64쪽 하단 주석].)

### G. v-model (65~74쪽)
- **정의(66):** form input 요소 또는 컴포넌트에서 **양방향 바인딩**을 만듦. input 같은 폼 요소의 값과 Vue 데이터를 실시간 동기화. 사용자의 입력이 즉시 데이터에 반영되고, 데이터의 변경이 즉시 화면에 반영됨. "이 input의 값은 항상 이 데이터와 같아야 한다"는 동기화 규칙을 구현.
- **기본 사용(67):**
  ```js
  const inputText2 = ref('')
  ```
  ```html
  <p>{{ inputText2 }}</p>
  <input v-model="inputText2">
  ```
  - **TIP:** 한글처럼 글자를 **조합하는 중에는 v-model이 업데이트되지 않음**(마지막 글자 조합이 끝나야 반영). 검색창 자동완성처럼 **한 글자마다 반응해야 하는 기능**에서는 v-bind + v-on 방법을 사용.
- **다양한 입력 양식(69):** v-model은 Text input 외에 Checkbox, Select, Radio, textarea 등과 함께 사용 가능.

| 요소 | 연결하는 속성 | 감지하는 이벤트 |
|---|---|---|
| text input, textarea | value | input |
| checkbox, radio | checked | change |
| select | value | change |
- **Checkbox 1/2 — 단일 체크박스와 boolean (70):**
  ```js
  // v_model.html
  const checked = ref(false)
  ```
  ```html
  <input type="checkbox" id="checkbox" v-model="checked">
  <label for="checkbox">{{ checked }}</label>
  ```
  (체크하면 true, 해제하면 false 표시)
- **Checkbox 2/2 — 여러 체크박스와 배열 (71):** 초기 반응형 변수를 **배열**로 초기화. 그 배열에 현재 선택된 체크박스의 `value`가 담김.
  ```js
  const checkedNames = ref([])
  ```
  ```html
  <div>Checked names: {{ checkedNames }}</div>
  <input type="checkbox" id="alice" value="Alice" v-model="checkedNames">
  <label for="alice">Alice</label>
  <input type="checkbox" id="bella" value="Bella" v-model="checkedNames">
  <label for="bella">Bella</label>
  ```
  → 아무것도 선택 안 하면 `[]`, 둘 다 선택하면 `[ "Alice", "Bella" ]`
- **Select(72):** `select`에서 v-model 표현식의 초기 값이 어떤 `option`과도 일치하지 않으면 select 요소는 "선택되지 않은(unselected)" 상태로 렌더링됨.
  ```js
  const selected = ref('')
  ```
  ```html
  <div>Selected: {{ selected }}</div>
  <select v-model="selected">
    <option disabled value="">Please select one</option>
    <option>Alice</option>
    <option>Bella</option>
    <option>Cathy</option>
  </select>
  ```
  (화면: 처음 "Selected: "(빈 값) → Cathy 선택 시 "Selected: Cathy")
- **v-model 수식어(73):**

| 수식어 | 동작 | 이런 때 사용 |
|---|---|---|
| `.lazy` | `input` 대신 `change` 시점에 반영(입력을 마치고 포커스를 옮길 때) | 입력 중간값이 필요 없을 때 |
| `.number` | 입력값을 숫자로 변환(`parseFloat` 실패 시 문자열 그대로) | 나이, 수량 |
| `.trim` | 앞뒤 공백 제거 | 아이디, 제목 |
  ```html
  <input v-model.lazy="msg">
  <input v-model.number="age">
  <input v-model.trim="title">
  ```
  - `type="number"`인 input에는 `.number`가 **자동 적용**됨.
  - 수식어는 `v-on`처럼 이어 붙일 수 있음(예: `v-model.trim.lazy`).
- **v-model 종합(74):** 공식 문서(…built-in-directives.html#v-model) 캡처. 수식어 .lazy / .number / .trim 설명 포함.

### H. 참고 (75~82쪽)
- **접두어 `$` (77):** `$` 접두어가 붙은 변수는 Vue 인스턴스 안에서 쓸 수 있도록 **Vue가 제공하는 공용 프로퍼티**. 사용자가 지정한 반응형 변수·메서드와 구분하기 위함. 주로 Vue 인스턴스 내부 상태를 다룰 때 사용(예: `$event`). **TIP:** 내가 만드는 데이터와 메서드 이름에는 `$` 나 `_` 접두사를 쓰지 않는 것이 좋음. `_`로 시작하는 속성은 내부용이라 직접 사용하면 안 되고, 예고 없이 변경될 수 있음. [확인 필요: 77쪽 TIP 따옴표 안 두 번째 문자가 `_`로 보이나 글씨 작음]
- **IME (79):** Input Method Editor. 사용자가 입력 장치에서 기본적으로 쓸 수 없는 문자(비영어권 언어)를 입력할 수 있도록 하는 운영 체제 구성 프로그램. 보통 키보드 키보다 자모가 많은 언어에서 사용. IME가 활성화된 상태(예: 한글 조합 중)에서는 input 이벤트가 발생하는 방식과 v-model의 업데이트 방식이 충돌해 의도치 않은 동작이 생길 수 있음.
  - **TIP 1:** v-model에 `.lazy`를 붙이면 문제를 해결할 수 있으나 데이터가 실시간 반영되지 않고, 입력을 마친 뒤 다른 곳을 클릭하는 등 포커스를 잃었을 때 한 번에 반영됨.
  - **TIP 2:** 한글 입력 중 Enter로 무언가를 실행하면 **두 번 실행**되는 경우가 있음. 이때는 `event.isComposing`이 `true`인 이벤트를 무시.
- **Ref Unwrap 주의사항 (81~82):** 템플릿에서의 unwrap은 ref가 **`setup`에서 반환된 객체의 최상위 속성**일 때만 적용됨.
  ```js
  const object = { id: ref(0) }
  ```
  ```html
  {{ object.id + 1 }}   <!-- [object Object]1 -->
  ```
  - `[object Object]`가 나오는 이유: `object`는 최상위 속성이지만 `object.id`는 아님. 표현식 평가 때 `object.id`가 unwrap되지 않고 **ref 객체로 남아 있기** 때문.
  - **해결:** `id`를 객체에서 **분해**하여 최상위 속성으로 만든다.
    ```js
    const object = { id: ref(0) }
    const { id } = object
    ```
    ```html
    {{ id + 1 }}   <!-- 1 -->
    ```
  - 단, ref가 `{{ }}`의 **최종 평가 값**인 경우는 unwrap됨:
    ```html
    {{ object.id }}         <!-- 0 -->
    ===
    {{ object.id.value }}   <!-- 0 -->
    ```

### I. 실습 목록 (83쪽)
- **Vue directive:** 2800 다양한 directive 연습하기 - 1 / 2801 다양한 directive 연습하기 - 2
- **Dynamically data binding:** 2802 전시 정보 페이지 만들기 - 기본 정보 입력 / 3094 동적 데이터 바인딩과 이벤트 핸들링 / 3095 양방향 데이터 바인딩

### J-1. 확인 문제 원문 (84~86쪽, 총 12문항)
**84쪽**
1. v- 접두사가 붙는 Vue의 특수 속성은? a) 함수 b) 컴포넌트 c) 디렉티브 d) 이벤트
2. HTML 속성을 데이터와 동적으로 연결하는 디렉티브는? a) v-on b) v-model c) v-if d) v-bind
3. v-bind 디렉티브의 약어(shorthand)는? a) @ b) # c) $ d) :
4. 클래스를 동적으로 적용하는 방법은? a) `class="{{ isActive ? 'active' : '' }}"` b) `:class="{ active: isActive }"` c) `v-bind:class="isActive"` d) `class="=isActive"`

**85쪽**
5. DOM 이벤트를 수신하는 디렉티브는? a) v-on b) v-bind c) v-model d) v-for
6. v-on 디렉티브의 약어(shorthand)는? a) : b) @ c) & d) !
7. 이벤트의 기본 동작을 막는 수식어(modifier)는? a) .stop b) .capture c) .prevent d) .self
8. 인라인 핸들러에서 event 객체에 접근하는 방법은? a) event b) this.event c) $event d) Event

**86쪽**
9. 폼 요소에 양방향 바인딩을 만드는 디렉티브는? a) v-text b) v-bind c) v-on d) v-model
10. v-model은 내부적으로 어떤 디렉티브들의 조합인가요? a) v-if와 v-else b) v-for와 v-bind c) v-bind와 v-on d) v-show와 v-text
11. 태그 내용(텍스트) 자리에 데이터를 표시하는 '구문(문법)'은? a) v-show b) `{{ }}` c) v-html d) v-bind
12. 디렉티브의 인자를 동적으로 지정하는 방법은? a) `:[dynamicArg]="value"` b) `v-bind.dynamicArg="value"` c) `v-bind="dynamicArg: value"` d) `v-bind[dynamicArg]="value"`

### J-2. 정답과 해설 (87쪽)
정답 요약 줄: 1. c) 2. d) 3. d) 4. b) 5. a) 6. b) 7. c) 8. c) 9. d) 10. c) 11. b) 12. a)

| 번호 | 정답 | 해설 (교재 해설을 풀어 쓴 것) |
|---|---|---|
| 1 | c) 디렉티브 | 디렉티브는 `v-` 접두사를 가진 특수 속성으로, DOM에 특정 반응형 동작을 적용하는 명령어 |
| 2 | d) v-bind | `v-bind`는 HTML 태그의 속성 값을 Vue의 데이터와 동적으로 연결(바인딩)하는 역할 |
| 3 | d) `:` | `v-bind`는 콜론(`:`) 기호를 사용하여 `:src="imageSrc"`와 같이 짧게 표현 가능 |
| 4 | b) `:class="{ active: isActive }"` | 객체 구문을 사용하면 데이터의 참/거짓 값에 따라 클래스를 동적으로 적용하거나 제거할 수 있음 |
| 5 | a) v-on | `v-on`은 클릭, 입력 등 DOM 이벤트가 발생했을 때 지정된 JavaScript 코드를 실행 |
| 6 | b) `@` | `v-on`은 `@` 기호를 사용하여 `@click="myFunc"`와 같이 짧게 표현 가능 |
| 7 | c) .prevent | `.prevent` 수식어는 `event.preventDefault()`를 호출하여 form 제출 등의 기본 동작을 막음 |
| 8 | c) `$event` | 인라인 핸들러에서 메서드에 인자를 전달할 때, 특별 변수인 `$event`를 사용해 DOM 이벤트를 전달할 수 있음 |
| 9 | d) v-model | `v-model`은 사용자의 입력과 Vue 데이터를 실시간으로 동기화하는 양방향 바인딩을 생성 |
| 10 | c) v-bind와 v-on | `v-model`은 `:value`로 데이터를 연결하고 `@input`으로 데이터 변경을 감지하는 축약형 (텍스트 입력 기준) |
| 11 | b) `{{ }}` | 콧수염 구문(`{{ }}`)은 데이터 바인딩의 가장 기본적인 형태로, 데이터를 일반 텍스트로 표시 |
| 12 | a) `:[dynamicArg]="value"` | 대괄호(`[]`)를 사용하여 JavaScript 표현식의 결과값을 디렉티브의 인자로 사용할 수 있음 |

### K. 활동 정리 (88~93쪽)
- **핵심 키워드 표(88):**

| 개념 | 설명 | 예시 |
|---|---|---|
| 템플릿 구문 | HTML 기반의 Vue 전용 구문 | `{{ msg }}`, `<div v-if>` |
| 디렉티브 (Directive) | `v-` 접두사가 있는 특수 속성 | `<p v-if="seen">` |
| v-bind | HTML 속성을 동적으로 바인딩 | `<img :src="imageSrc">` |
| v-on | DOM 이벤트 수신 및 핸들러 연결 | `<button @click="myFunc">` |
| 이벤트 수식어 | 이벤트 동작을 제어하는 특별 접미사 | `@submit.prevent="onSubmit"` |
| v-model | 폼 요소에 양방향 바인딩 설정 | `<input v-model="message">` |
| 데이터 바인딩 | JS 데이터와 HTML 화면을 동기화 | `{{ msg }}` |
- **요약 1(89):** 템플릿 구문(Vue가 HTML을 기반으로 사용하는 특별한 문법, 이를 통해 DOM과 Vue 인스턴스의 데이터를 선언적으로 연결(바인딩) 가능) / 디렉티브(`v-` 접두사가 붙은 특수 속성으로 DOM 요소에 특정 반응형 동작을 적용하는 명령어, 디렉티브의 값으로는 단일 JavaScript 표현식만 사용 가능)
- **요약 2 — v-bind(90):** HTML 태그의 속성 값을 Vue의 데이터와 동적으로 연결하는 디렉티브, 약어는 콜론(`:`), 데이터 값의 변경에 따라 src, href 같은 HTML 속성을 실시간으로 업데이트 가능. 클래스와 스타일 바인딩: class와 style에 v-bind를 사용하면 객체나 배열을 활용해 여러 클래스와 스타일을 조건부로 동적 적용할 수 있어 편리.
- **요약 3 — v-on(91):** click, submit과 같은 DOM 이벤트가 발생했을 때 지정된 JavaScript 코드를 실행하는 디렉티브, 약어는 `@` 기호. 이벤트 수식어(Modifiers): `.prevent`(기본 동작 방지), `.stop`(이벤트 전파 중단)과 같이 디렉티브 뒤에 점(`.`)으로 붙여 이벤트의 동작을 제어하는 특별한 접미사.
- **요약 4 — v-model(92):** 폼 입력 양방향 바인딩. `<input>`, `<textarea>`, `<select>` 같은 폼 요소에서 사용하며 사용자의 입력과 Vue 데이터를 실시간으로 동기화하는 양방향 바인딩을 생성. 사용자가 입력 필드에 값을 입력하면 연결된 데이터가 즉시 업데이트되고, 데이터 값이 변경되면 입력 필드의 값도 자동으로 변경. 사실 v-model은 v-bind로 값을 연결하고 v-on으로 입력 이벤트를 감지하여 값을 변경하는 두 동작을 합친 축약형.
- **학습 시작 질문 재확인(93):** 1. HTML 태그의 속성 값을 Vue의 데이터와 동적으로 연결 → **v-bind** 2. 버튼 클릭 같은 사용자 이벤트를 감지하고 지정된 함수를 실행 → **v-on** 3. `<input>` 같은 폼 요소의 값과 데이터를 실시간으로 동기화 → **v-model**
- **94쪽:** "감사합니다" 마무리 슬라이드.

## 문법·API 표
| 이름 | 용도 | 교재 근거 / 주의점 |
|---|---|---|
| `{{ 표현식 }}` | 텍스트 보간(일반 텍스트로 출력) | 9, 12~13쪽. 단일 표현식만, 문(`const`, `if`) 불가 |
| `v-html="문자열"` | 문자열을 HTML로 출력 | 10쪽. XSS 위험 → 사용자 입력에 사용 금지 |
| `v-bind:속성="값"` / `:속성="값"` | 속성을 데이터에 동기화 | 26쪽. null/undefined면 속성 제거. Vue 3.4+는 `:src`처럼 이름 같으면 값 생략 가능 |
| `:[인자]="값"` | 동적 인자 | 27쪽. 대괄호 안 소문자(HTML 파일 템플릿), 공백·따옴표 불가, null이면 제거 |
| `:class="{ a: cond }"` | 객체로 클래스 토글 | 31~33쪽 |
| `:class="[a, b]"` / `[{ a: cond }, b]` | 배열로 클래스 목록 | 34~35쪽 |
| `:style="{ color: c, fontSize: n + 'px' }"` | 객체로 인라인 스타일 | 36~38쪽. camelCase 권장, kebab은 문자열 키로 |
| `:style="[obj1, obj2]"` | 스타일 객체 병합 | 39쪽. 겹치면 뒤 객체 우선 |
| `v-on:이벤트="핸들러"` / `@이벤트="핸들러"` | 이벤트 수신 | 44쪽. 핸들러는 Inline 또는 Method |
| `@click="f"` | 메서드 핸들러 | 47쪽. 괄호 없으면 event 자동 전달 |
| `@click="f('a', $event)"` | 인자 + event | 49~50쪽. `$event` 위치 자유 |
| `.prevent` / `.stop` / `.self` | 이벤트 수식어 | 52~57쪽. chain 순서대로 실행 |
| `@keyup.enter`, `@keydown.ctrl.enter` | 키 수식어 | 58쪽 |
| `v-model="변수"` | 양방향 바인딩 | 66~67쪽. text→value+input, checkbox/radio→checked+change, select→value+change (69쪽) |
| `v-model.lazy / .number / .trim` | v-model 수식어 | 73쪽 |

## 직접 만든 예제 (교재와 같은 CDN 방식)
```html
<!DOCTYPE html>
<html>
<head>
  <style>
    .active { font-weight: bold; }
    .text-primary { color: royalblue; }
  </style>
</head>
<body>
  <div id="app">
    <!-- 텍스트 보간 + 표현식 -->
    <p>{{ name }} / {{ name.split('').reverse().join('') }}</p>

    <!-- v-bind: 속성, 클래스, 스타일 -->
    <a :href="url">링크</a>
    <p :class="{ active: isActive, 'text-primary': hasInfo }" :style="{ fontSize: size + 'px' }">
      클래스·스타일 바인딩
    </p>

    <!-- v-on: 인라인 / 메서드 / $event / 수식어 -->
    <button @click="isActive = !isActive">active 토글</button>
    <button @click="greet('안녕')">인자 전달</button>
    <button @click="show('경고', $event)">event 같이 받기</button>
    <form @submit.prevent="onSubmit">
      <button type="submit">제출(새로고침 없음)</button>
    </form>

    <!-- v-model: 입력 / 체크박스 배열 / select / 수식어 -->
    <input v-model.trim="name">
    <input type="number" v-model.number="age">
    <p>나이: {{ age }}</p>
    <label><input type="checkbox" value="Alice" v-model="checkedNames">Alice</label>
    <label><input type="checkbox" value="Bella" v-model="checkedNames">Bella</label>
    <p>선택: {{ checkedNames }}</p>
    <select v-model="selected">
      <option disabled value="">골라 주세요</option>
      <option>Alice</option>
      <option>Bella</option>
    </select>
    <p>선택값: {{ selected }}</p>
  </div>

  <script src="https://unpkg.com/vue@3/dist/vue.global.js"></script>
  <script>
    const { createApp, ref } = Vue

    createApp({
      setup() {
        const name = ref('Vue')
        const url = ref('https://vuejs.org/')
        const isActive = ref(true)
        const hasInfo = ref(true)
        const size = ref(20)
        const age = ref(20)
        const checkedNames = ref([])
        const selected = ref('')

        const greet = function (message) { console.log(message) }
        const show = function (message, event) {
          console.log(message, event.currentTarget)
        }
        const onSubmit = function () { console.log('onSubmit') }

        return { name, url, isActive, hasInfo, size, age, checkedNames, selected, greet, show, onSubmit }
      }
    }).mount('#app')
  </script>
</body>
</html>
```
- v-bind + v-on 직접 구현 vs v-model 비교:
```html
<input :value="text" @input="text = $event.target.value">   <!-- 한 글자마다 반영 -->
<input v-model="text">                                        <!-- 한글 조합 중에는 반영 지연 -->
```
(교재 63쪽은 `event.currentTarget.value`를 쓴 `onInput` 메서드로 작성. 위 inline 형태는 [보충].)

## 헷갈리기 쉬운 점
- **`{{ }}` vs `v-bind`:** 콧수염은 **텍스트 자리**에만, 속성 안에서는 `v-bind`(약어 `:`). `:src="{{ x }}"`처럼 섞어 쓰지 않는다(11쪽).
- **`{{ }}` vs `v-html`:** `{{ }}`는 항상 일반 텍스트. HTML을 해석하려면 `v-html`이지만 사용자 입력에는 금지(XSS).
- **표현식 vs 문:** 디렉티브·`{{ }}` 안에는 값 하나로 귀결되는 표현식만. `if`/`const`는 불가 → 삼항 연산자. `v-on`만 문(`count++; log()`) 허용.
- **문자열 리터럴 따옴표:** 디렉티브 값에 문자열을 직접 주려면 `"'문자열'"`.
- **`@click="f"` vs `@click="f()"`:** 괄호 없으면 event 자동 전달, 괄호 있으면 직접 준 인자만(필요하면 `$event`를 명시).
- **`currentTarget` vs `target`:** 리스너가 붙은 요소 vs 실제 클릭된 요소(47쪽 TIP).
- **`.stop` vs `.prevent`:** 전파(버블링) 차단 vs 브라우저 기본 동작 취소. 서로 무관(57쪽, 확인 문제 7번).
- **수식어 순서:** `.prevent.self`와 `.self.prevent`는 다르게 동작(52쪽).
- **ref를 객체/배열에 넣을 때:** `ref({ a: someRef })`는 자동으로 풀리지만 `.value`로 꺼내 넣으면 복사본(33, 38쪽). 계속 계산돼야 하면 `computed`(다음 시간).
- **v-model과 한글:** 조합 중에는 반영되지 않음. 실시간 반응이 필요하면 `:value` + `@input`, 입력 후 반영이면 `.lazy`(67, 79쪽).
- **Ref unwrap:** 템플릿에서는 setup이 반환한 **최상위** ref만 자동으로 풀림. `object.id + 1`은 `[object Object]1`(81쪽).
- **동적 인자 이름:** 대괄호 안은 소문자·공백 없음·따옴표 없음(27쪽).
- **v-model 대상별 속성:** text는 value+input, checkbox/radio는 checked+change, select는 value+change(69쪽).

## 이 노트의 한계 / 신뢰도
- 1~94쪽을 모두 넘겨 가며 읽었고, 코드와 문장은 화면 판독 기준으로 옮김. 그림·화면 캡처(개발자 도구 스크린샷, 공식 문서 캡처)는 설명용이라 핵심 문구만 반영.
- 작은 글씨로 확신하지 못한 곳: 59쪽(v-on 공식 문서 캡처), 64쪽 하단 주석, 77쪽 TIP의 `_` 문자 → 각각 `[확인 필요]`로 표기.
- 확인 문제 12개는 원문·보기·정답·해설을 모두 옮겼고, 정답·해설 쪽(87쪽)은 확대해서 읽음.
- 38쪽 `styleObj` 코드는 교재가 `fontSize: fontSize.value + 'px'`처럼 보여 그대로 옮김(복사본이 되는 점은 같은 쪽 TIP의 설명).

## 읽은 쪽
- 1~94쪽 전부 (표지·절 제목 슬라이드 포함).
