# Vue 2단원 CBT — Basic Syntax 01 · 템플릿·v-bind·v-on·v-model (30문항)

> 출제 범위: [`../vue_02.md`](../vue_02.md) · 1~20번 기본, 21~30번 헷갈리기 쉬운 함정 문제
>
> 정답 위치는 문제를 쓰기 전에 시드 고정 난수로 먼저 정했다 — 기본(`20261220`) ①~④ 각 5개, 함정(`20261221`) 단원별 3·3·2·2개(10단원 합계 각 25개), 같은 번호 3연속 없음.

---

## 기본 문제 (1~20)

### 1. `v-` 접두사가 붙은 특수 속성으로, DOM 요소에 특정 반응형 동작을 적용하는 것은?

- ① 컴포넌트(Component)
- ② 인스턴스(Instance)
- ③ 디렉티브(Directive)
- ④ 이벤트 수식어(Modifier)

---

### 2. 콧수염 구문 `{{ msg }}`로 문자열 데이터를 출력할 때의 동작으로 옳은 것은?

- ① 문자열 속 HTML 태그를 해석해 실제 요소로 렌더링한다.
- ② 출력한 값이 자동으로 부모 요소의 속성 값에도 바인딩된다.
- ③ 일반 텍스트로 출력하고, `msg`가 바뀔 때마다 다시 갱신한다.
- ④ 처음 한 번만 출력되고, 이후 값이 바뀌어도 화면은 처음 값 그대로 유지된다.

---

### 3. `v-html`에 대한 설명으로 **옳지 않은** 것은?

- ① 받은 문자열을 실제 HTML로 해석해 출력한다.
- ② 사용자가 입력한 댓글을 그대로 보여 줄 때 쓰기 알맞다.
- ③ XSS 공격 위험이 있다.
- ④ 개발자 도구에서 보면 문자열 속 태그가 실제 요소로 들어가 있다.

---

### 4. `<div v-bind:id="dynamicId"></div>`에서 `dynamicId`의 값이 `null`이면 렌더링 결과는?

- ① `<div id="null"></div>`
- ② `<div></div>` — id 속성이 제거된다.
- ③ 렌더링 중 에러가 발생한다.
- ④ `<div id=""></div>` — 빈 문자열이 들어간다.

---

### 5. 템플릿 안에서 **동작하지 않는** 코드는?

- ① `{{ number + 1 }}`
- ② `{{ ok ? 'YES' : 'NO' }}`
- ③ `{{ message.split('').reverse().join('') }}`
- ④ `{{ const number = 1 }}`

---

### 6. `v-on:submit.prevent="onSubmit"`를 디렉티브 구성 요소로 나눈 것 중 **옳지 않은** 것은?

- ① Name(이름) — `v-on`
- ② Argument(전달 인자) — `submit`
- ③ Modifiers(수식어) — `.prevent`
- ④ Value(값) — `v-on:submit`

---

### 7. `v-bind`의 약어(shorthand)는?

- ① `@`
- ② `:`
- ③ `#`
- ④ `$`

---

### 8. Vue 3.4 이상에서 `<img :src>`라고만 쓰면 어떻게 해석되는가?

- ① src 속성을 요소에서 제거하라는 뜻이다.
- ② `<img :src="src">`와 같다.
- ③ src 속성에 `true`가 들어간다.
- ④ 값이 없으므로 템플릿 컴파일 에러가 난다.

---

### 9. 디렉티브의 인자(argument)를 **동적으로** 지정하는 코드로 옳은 것은?

- ① `<button :[key]="myValue"></button>`
- ② `<button v-bind.key="myValue"></button>`
- ③ `<button v-bind="key: myValue"></button>`
- ④ `<button v-bind[key]="myValue"></button>`

---

### 10. `isActive = ref(false)`, `hasInfo = ref(true)`일 때 다음 요소의 렌더링 결과는?

```html
<div class="static" :class="{ active: isActive, 'text-primary': hasInfo }">Text</div>
```

- ① `class="static active text-primary"`
- ② `class="active text-primary"`
- ③ `class="static text-primary"`
- ④ `class="text-primary"`

---

### 11. `activeClass = ref('active')`, `infoClass = ref('text-primary')`일 때 `<div :class="[activeClass, infoClass]">`의 결과는?

- ① `class="activeClass infoClass"`
- ② `class="active"`
- ③ `class="[active, text-primary]"`
- ④ `class="active text-primary"`

---

### 12. `:style` 바인딩에 대한 설명으로 **옳은** 것은?

- ① camelCase 키를 권장하지만 `'font-size'` 같은 문자열 키도 지원한다.
- ② 실제 CSS와 똑같이 kebab-case 키만 쓸 수 있고, camelCase로 쓴 키는 무시된다.
- ③ `:style`에는 객체를 줄 수 없고 CSS 문자열만 줄 수 있다.
- ④ 배열로 여러 스타일 객체를 넘기면, 같은 속성이 겹칠 때 앞에 오는 객체의 값이 우선한다.

---

### 13. `v-on`의 약어(shorthand)는?

- ① `:`
- ② `#`
- ③ `&`
- ④ `@`

---

### 14. Inline handler와 Method handler에 대한 설명으로 **옳지 않은** 것은?

- ① Inline handler는 `count++`처럼 간단한 로직에 주로 쓴다.
- ② Method handler는 setup에 정의한 메서드 이름을 연결한다.
- ③ Inline handler에 복잡한 로직을 넣어도 재사용과 유지보수가 쉽다.
- ④ 로직이 복잡하면 메서드로 분리해야 템플릿이 간결해진다.

---

### 15. `@click="myFunc"`처럼 **괄호 없이** 메서드 이름만 연결하면, `myFunc`의 첫 번째 인자로 무엇이 전달되는가?

- ① DOM의 event 객체
- ② 아무것도 전달되지 않아 `undefined`
- ③ 클릭한 요소의 텍스트 문자열
- ④ 현재 컴포넌트의 setup 반환 객체

---

### 16. Inline handler에서 사용자 지정 인자와 함께 **원래 DOM 이벤트**를 메서드로 넘기는 코드는?

- ① `@click="warning('경고', event)"`
- ② `@click="warning('경고', $event)"`
- ③ `@click="warning('경고', this.event)"`
- ④ `@click="warning('경고', Event)"`

---

### 17. 이벤트 수식어 `.prevent`의 동작은?

- ① `event.preventDefault()`를 호출해 브라우저 기본 동작을 취소한다.
- ② `event.stopPropagation()`을 호출해 부모로 퍼지는 것을 막는다.
- ③ 이벤트가 자식 요소가 아니라 요소 자기 자신에서 발생했을 때만 핸들러를 실행한다.
- ④ 핸들러를 처음 한 번만 실행하고 이후에는 무시한다.

---

### 18. input에서 **Enter 키를 눌렀을 때만** `onSubmit`을 호출하는 코드는?

- ① `<input @keyup.enter="onSubmit">`
- ② `<input @enter="onSubmit">`
- ③ `<input :keyup.enter="onSubmit">`
- ④ `<input @keyup="onSubmit.enter">`

---

### 19. 텍스트 input에서 `<input v-model="text">`와 **같은 동작**을 하는 코드는? (`onInput`은 입력값을 `text`에 저장하는 메서드)

- ① `<input :value="text">`
- ② `<input @input="onInput">`
- ③ `<input v-bind:model="text" v-on:model="text">`
- ④ `<input :value="text" @input="onInput">`

---

### 20. `v-model`이 요소 종류에 따라 연결하는 속성과 감지하는 이벤트의 짝으로 **옳은** 것은?

- ① text input — `checked` / `change`
- ② checkbox — `value` / `input`
- ③ select — `value` / `change`
- ④ textarea — `checked` / `input`

---

## 함정 문제 (21~30)

### 21. `.stop`과 `.prevent`에 대한 설명으로 **옳은** 것은?

- ① `.stop`은 브라우저 기본 동작을 취소하고, `.prevent`는 부모로 퍼지는 이벤트 전파를 막는다.
- ② 둘은 같은 동작이고 이름만 다르다.
- ③ `.stop`은 전파 차단, `.prevent`는 기본 동작 취소로 서로 다른 개념이다.
- ④ `.prevent`를 쓰면 버블링도 함께 멈춘다.

---

### 22. 다음에서 링크를 클릭했을 때 콘솔 출력과 페이지 이동 여부는? (`detectBubble`은 'detectBubble', `onLink`는 'onLink'를 출력)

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

### 23. `@click.prevent.self`와 `@click.self.prevent`에 대한 설명으로 **옳은** 것은?

- ① 수식어 순서는 상관없어 두 코드는 같다.
- ② `.prevent.self`는 자기 자신을 클릭했을 때만 기본 동작을 막는다.
- ③ 한 디렉티브에는 수식어를 하나만 붙일 수 있다.
- ④ `.self.prevent`는 자기 자신을 클릭했을 때만 기본 동작을 막는다.

---

### 24. 한글 입력과 `v-model`에 대한 설명으로 **옳은** 것은?

- ① 조합 중에는 반영되지 않으므로, 글자마다 반응하려면 `:value` + `@input`을 쓴다.
- ② 한글도 자음·모음을 누를 때마다 즉시 데이터에 반영된다.
- ③ IME가 필요한 한국어·일본어 같은 언어에서는 v-model을 아예 사용할 수 없다.
- ④ `.number` 수식어를 붙이면 조합 중인 한글도 한 글자마다 바로 데이터에 반영된다.

---

### 25. setup이 `object`를 반환했을 때 템플릿 `{{ object.id + 1 }}`의 출력은?

```js
const object = { id: ref(0) }
return { object }
```

- ① `1`
- ② `[object Object]1`
- ③ `01`
- ④ 렌더링 에러

---

### 26. Ref unwrap 주의사항에 대한 설명으로 **옳지 않은** 것은?

- ① 템플릿에서 unwrap은 setup이 반환한 객체의 최상위 속성인 ref에만 적용된다.
- ② `const { id } = object`로 분해해서 반환하면 `{{ id + 1 }}`의 결과는 1이 된다.
- ③ `{{ object.id }}`처럼 ref가 최종 평가 값이면 unwrap되어 0이 출력된다.
- ④ `object.id`도 setup이 반환한 객체 안에 있으므로 어떤 표현식에서든 자동 unwrap된다.

---

### 27. `checkedNames = ref([])`에 다음 두 체크박스를 연결하고 둘 다 체크했을 때 `checkedNames`의 값은?

```html
<input type="checkbox" value="Alice" v-model="checkedNames">
<input type="checkbox" value="Bella" v-model="checkedNames">
```

- ① `["Alice", "Bella"]`
- ② `true`
- ③ `"Bella"`
- ④ `[true, true]`

---

### 28. `v-model` 수식어에 대한 설명으로 **옳지 않은** 것은?

- ① `.lazy` — input 대신 change 시점(입력을 마치고 포커스를 옮길 때)에 반영한다.
- ② `.number` — 입력값을 숫자로 바꾸고, parseFloat에 실패하면 문자열 그대로 둔다.
- ③ `.trim` — 입력값의 앞뒤 공백을 제거한다.
- ④ `type="number"`인 input도 `.number`를 직접 붙여야 숫자로 변환된다.

---

### 29. "디렉티브의 속성 값은 단일 JS 표현식이어야 한다"는 규칙의 **예외가 아닌** 디렉티브는?

- ① `v-for`
- ② `v-on`
- ③ `v-bind`
- ④ `v-slot`

---

### 30. 다음 코드에서 나중에 `fontSize.value = 30`으로 바꾸면 `<div :style="styleObj">`의 글자 크기는?

```js
const activeColor = ref('crimson')
const fontSize = ref(50)
const styleObj = ref({
  color: activeColor,
  fontSize: fontSize.value + 'px'
})
```

- ① 30px로 자동 갱신된다.
- ② 만들 때 꺼낸 값의 복사본이라 50px 그대로다.
- ③ styleObj 전체가 초기화되어 스타일이 사라진다.
- ④ ref 안에 객체를 넣었으므로 에러가 난다.

---

## 정답 및 해설

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| ③ | ③ | ② | ② | ④ | ④ | ② | ② | ① | ③ |

| 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|
| ④ | ① | ④ | ③ | ① | ② | ① | ① | ④ | ③ |

| 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 |
|---|---|---|---|---|---|---|---|---|---|
| ③ | ① | ④ | ① | ② | ④ | ① | ④ | ③ | ② |

- **1. ③** 디렉티브는 `v-` 접두사가 있는 특수 속성이다. `v-if`는 조건부 렌더링, `v-for`는 반복 출력처럼 JS 로직을 템플릿 안에서 선언적으로 쓰게 해 준다.
- **2. ③** Text Interpolation은 데이터 바인딩의 가장 기본 형태다. 데이터를 일반 텍스트로 해석하며, 값이 바뀌면 자동으로 업데이트된다.
- **3. ②** `v-html`은 문자열을 HTML로 그대로 실행하므로 사용자가 입력한 내용에는 절대 쓰지 않는다(XSS 위험).
- **4. ②** 바인딩 값이 `null`이나 `undefined`이면 해당 속성은 렌더링된 요소에서 제거된다.
- **5. ④** 바인딩에는 하나의 단일 표현식만 쓸 수 있다. `const` 선언이나 `if` 같은 문(statement)은 안 되고, 조건은 삼항 표현식으로 쓴다.
- **6. ④** Value는 디렉티브에 연결될 JS 표현식, 즉 `"onSubmit"`이다. Argument는 콜론 뒤 대상(`submit`), Modifiers는 점으로 붙는 접미사(`.prevent`).
- **7. ②** `v-bind:src="imageSrc"`는 `:src="imageSrc"`로 줄여 쓴다. `@`는 v-on의 약어다.
- **8. ②** Vue 3.4+에서는 속성 이름과 변수 이름이 같으면 값을 생략할 수 있다.
- **9. ①** 대괄호 `[ ]`로 감싸면 JS 표현식이 평가된 값이 최종 인자가 된다. 정식으로는 `v-bind:[key]`이고, 약어로 `:[key]`.
- **10. ③** 객체 구문에서는 값이 true인 키만 클래스로 붙는다. `:class`는 일반 `class` 속성과 함께 쓸 수 있어 static은 그대로 남는다.
- **11. ④** 배열 구문은 배열 안 변수의 값들을 클래스 목록으로 적용한다.
- **12. ①** `{ fontSize: ... }`(권장)와 `{ 'font-size': ... }` 모두 된다. 배열로 병합하면 같은 속성은 뒤에 오는 객체가 우선이다.
- **13. ④** `v-on:click="handler"`는 `@click="handler"`로 줄여 쓴다.
- **14. ③** 인라인에 복잡한 표현식을 넣으면 템플릿을 이해하기 어렵고 재사용이 불가능해 유지보수가 어렵다. 그래서 메서드로 분리한다.
- **15. ①** 괄호 없이 연결하면 이벤트 발생 시 event 객체가 첫 번째 인자로 자동 전달된다. `event.currentTarget`은 리스너가 붙은 요소다.
- **16. ②** 인라인 핸들러에서는 특별 변수 `$event`로 DOM 이벤트에 접근한다. `$event`를 넣는 위치는 상관없다.
- **17. ①** form 제출 시 새로고침, a 태그 클릭 시 이동 같은 기본 동작을 막는다. ②는 `.stop`, ③은 `.self` 설명.
- **18. ①** 키보드 이벤트에 Key Modifier를 붙인다. Ctrl+Enter는 `@keydown.ctrl.enter`. `:`는 v-bind라 이벤트를 받을 수 없다.
- **19. ④** `:value`는 데이터 → 화면, `@input`은 화면 → 데이터. 두 방향을 합친 축약형이 v-model이다. 하나만 쓰면 단방향.
- **20. ③** text·textarea는 value + input, checkbox·radio는 checked + change, select는 value + change.
- **21. ③** stop = `stopPropagation()`(전파 차단), prevent = `preventDefault()`(기본 동작 취소). 전파와 기본 동작은 무관하다(교재 57쪽).
- **22. ①** `.prevent`는 링크 이동만 막고 전파는 막지 않는다. 그래서 버블링으로 부모의 detectBubble도 호출된다. 부모 호출까지 막으려면 `.stop.prevent`.
- **23. ④** 수식어는 작성한 순서대로 실행된다. `.prevent.self`는 자신과 자식 요소 클릭의 기본 동작까지 모두 막고, `.self.prevent`는 자신을 클릭했을 때만 막는다.
- **24. ①** IME 조합 중에는 v-model이 업데이트되지 않고 마지막 글자 조합이 끝나야 반영된다. 검색 자동완성처럼 실시간이 필요하면 v-bind + v-on 방식을 쓴다.
- **25. ②** 템플릿 unwrap은 setup이 반환한 객체의 **최상위 속성**에만 적용된다. `object.id`는 ref 객체로 남아 문자열 연결이 일어난다.
- **26. ④** 중첩된 ref는 표현식 계산 중에는 풀리지 않는다. 다만 `{{ object.id }}`처럼 최종 평가 값일 때만 unwrap되어 `{{ object.id.value }}`와 같다.
- **27. ①** 여러 체크박스를 하나의 배열에 연결하면 선택된 체크박스의 value가 배열에 담긴다. 단일 체크박스를 boolean에 연결하면 true/false.
- **28. ④** `type="number"` input에는 `.number`가 자동 적용된다. 수식어는 `v-model.trim.lazy`처럼 이어 붙일 수 있다.
- **29. ③** 예외는 v-for, v-on, v-slot이다. v-on은 `count++; log()`처럼 문(statement)도 쓸 수 있다. v-bind는 단일 표현식만 쓴다.
- **30. ②** `.value`로 꺼낸 값은 그 순간의 복사본이다. ref 그대로 넣은 activeColor는 자동으로 풀려 반응하지만, 다른 값에 따라 계속 다시 계산돼야 하면 computed를 쓴다.
