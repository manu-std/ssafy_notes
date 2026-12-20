# 3. 16기_파이썬_1130_오후_Vue_Basic_Syntax_02  (정밀 검토판)

> 검토 범위: 전체 103쪽 중 1~103쪽을 모두 넘겨 가며 확인함. 쪽수는 뷰어의 "n / 103" 번호 기준. 이전 초안(목차·퀴즈·요약만 읽은 판)은 폐기하고 본문 전체로 다시 씀.
> 이 교재는 CDN 방식이다(`const { createApp, ref, computed, watch, onMounted, onUpdated } = Vue`). `import ... from 'vue'`가 아님.

## 한 줄 요약
계산된 값을 캐싱하는 `computed`(와 method 비교), 조건부 렌더링 `v-if/v-else-if/v-else`·`v-show`, 목록 렌더링 `v-for`(+`:key`, v-if와 같이 쓰지 않기), 데이터 변화에 반응해 행동하는 `watch`, 생애 주기 훅 `onMounted/onUpdated`, Vue Style Guide 우선순위, 그리고 배열 필터링/정렬·Todo 앱까지.

## 전체 흐름 (쪽 순서)
| 쪽 | 내용 |
|---|---|
| 1~4 | 표지, 목차(2~4) |
| 5~6 | 학습 시작 질문, 학습 목표 7개 |
| 7~21 | Computed Properties: computed(), 없을 때/있을 때, 특징, Computed vs Methods(캐시 개념, 사용처, 정리) |
| 22~33 | Conditional Rendering: v-if / v-else / v-else-if / template, v-if vs v-show |
| 34~54 | List Rendering: v-for 구조·예시·중첩, key(특징·선택 기준·index 문제), v-for와 v-if 문제와 해결 2가지 |
| 55~63 | Watchers: watch 구조·기본 동작·예시·다중 source, computed vs watch |
| 64~70 | Lifecycle Hooks: 개요, 주요 훅, Mounting, Updated, Cat API 활용 |
| 71~74 | Vue Style Guide(우선순위 A~D) |
| 75~81 | 참고: computed 주의사항 2개, Lifecycle Hooks 주의사항(동기 작성) |
| 82~85 | 참고: v-for와 배열 "필터링/정렬"(computed / method) |
| 86~87 | 참고: 배열 변경 관련 메서드 |
| 88~89 | 참고: Todo 애플리케이션 구현 |
| 90 | 실습 목록 |
| 91~95 | 확인 문제 12개와 정답·해설(94~95) |
| 96~102 | 활동 정리 |
| 103 | 마무리 |

## 핵심 개념 (쪽별 정리 — 교재 본문 순서 그대로)
- **2~4쪽** 목차: Computed Property(Computed, Computed vs. Methods) / Conditional Rendering(v-if, v-if vs. v-show) / List Rendering(v-for, v-for with key, v-for with v-if) / Watchers(watch, computed vs. watch) / Lifecycle Hooks(Lifecycle Hooks 활용) / Vue Style Guide / 참고: computed 주의사항, Lifecycle Hooks 주의사항, v-for와 배열을 활용한 "필터링/정렬", 배열 변경 관련 메서드, Todo 애플리케이션 구현
- **5쪽** 학습 시작: Vue의 다양한 기능들은 어떤 역할을 할까요? 1. 조건에 따라 요소를 DOM에서 완전히 제거 → [ ] 2. 조건에 따라 요소를 보이거나 숨기기만 함 → [ ] 3. 배열 데이터를 기반으로 목록을 반복하여 렌더링 → [ ] 4. 데이터가 바뀔 때마다 새로운 값을 계산하고 결과를 기억(캐싱) → [ ] 5. 데이터가 바뀔 때마다 특정 행동(Side Effect)을 수행 → [ ]. "이번 시간을 통해 Vue의 다양한 기능들을 학습하고, 위 퀴즈를 풀어봅시다."
- **6쪽** 학습 목표: computed를 사용해 캐싱되는 계산된 속성을 만들 수 있다 / v-if와 v-show의 차이를 알고 조건부 렌더링을 구현한다 / v-for 디렉티브를 key와 함께 사용해 목록을 렌더링한다 / computed 속성을 활용하여 v-for 렌더링 목록을 필터링한다 / watch를 사용해 데이터 변경을 감지하고 특정 작업을 수행한다 / computed와 watch의 차이점을 알고 상황에 맞게 사용한다 / onMounted 같은 라이프사이클 훅을 사용해 코드를 실행한다
- **7쪽** Computed Properties 절표지, 8 Computed 절표지
- **9쪽** computed(): "계산된 속성"을 정의하는 함수. 미리 계산된 속성을 만들어 템플릿의 표현식을 단순하게 하고, 불필요한 반복 연산을 줄여줍니다. 한 번 계산된 값은 캐싱(임시 저장)되어, 의존하는 데이터가 바뀌기 전까지는 다시 계산하지 않으므로 성능에 매우 유리합니다.
- **10쪽** Computed가 없는 경우: 할 일이 남았는지 여부에 따라 다른 메시지를 출력하기. <!-- computed.html --> const todos = ref([{ text: 'Vue 실습' }, { text: '자격증 공부' }, { text: 'TIL 작성' }]) / <h2>남은 할 일</h2> <p>{{ todos.length > 0 ? '아직 남았다' : '퇴근!' }}</p>. ➤ 템플릿이 복잡해지면 todos에 따라 계산을 수행하게 됨 ➤ 만약 이 계산을 템플릿에 여러 번 사용하는 경우에는 매번 계산이 발생
- **11쪽** Computed를 사용하는 경우: 반응형 데이터를 포함하는 복잡한 로직의 경우 computed를 활용하여 미리 값을 계산하여 계산된 값을 사용. 여러 곳에서 사용해야 한다면, computed로 정의된 restOfTodos를 필요한 곳마다 재사용하면 됨. const { createApp, ref, computed } = Vue / const restOfTodos = computed(() => { return todos.value.length > 0 ? '아직 남았다' : '퇴근!' }) / <h2>남은 할 일</h2> <p>{{ restOfTodos }}</p>
- **12쪽** Computed 특징: 반환되는 값은 계산된 ref(computed ref)이며, 일반 ref와 유사하게 계산된 결과를 .value로 참조 가능(템플릿에서는 .value 생략 가능). computed 속성은 의존된 반응형 데이터를 자동으로 추적. 의존하는 반응형 데이터가 변경될 때만 재평가. const restOfTodos = computed(() => { return todos.value.length > 0 ? '아직 남았다' : '퇴근!' }). restOfTodos는 todos에 의존하고 있음 → 따라서 todos가 변경될 때만 restOfTodos가 업데이트 됨. 말풍선: ref = 값(모든 타입)을 반응형으로 만드는 Vue 함수 / computed ref = 원본 데이터가 바뀔 때만, 값을 알아서 다시 계산하는 ref
- **13쪽** Computed vs. Methods 절표지
- **14쪽** computed와 동일한 로직을 처리할 수 있는 method: computed 속성 대신 method로도 동일한 기능을 정의할 수 있음. <!-- computed 예시--> const { createApp, ref, computed } = Vue; const restOfTodos = computed(() => { return todos.value.length > 0 ? '아직 남았다' : '퇴근!' }) / <h2>남은 할 일</h2> <p>{{ restOfTodos }}</p>. <!-- method 예시--> const getRestOfTodos = function () { return todos.value.length > 0 ? '아직 남았다' : '퇴근!' } / <p>{{ getRestOfTodos() }}</p>
- **15쪽** computed와 method 차이: computed 속성은 의존하는 반응형 데이터를 기반으로 그 결과를 캐시(cached)함. 의존하는 데이터가 변경된 경우에만 재평가됨. 의존하는 데이터가 변경되지 않는 한, 해당 computed 속성에 여러 번 접근해도 함수를 다시 실행하지 않고 캐시된 결과를 즉시 반환. 반면, method 호출은 다시 렌더링이 발생할 때마다 항상 함수를 실행. 말풍선: 캐시(cached) = 데이터를 임시로 저장하여 다음에 같은 데이터 요청 시 더 빠르게 접근할 수 있도록 하는 기술이나 저장 공간. TIP: 템플릿에서 computed는 괄호 없이, method는 괄호를 붙여 호출합니다. / 계산에 인자가 필요하다면, computed가 아닌 method를 사용해야 합니다. (계산에 외부의 값이 필요한지 여부를 판단)
- **16쪽** computed 캐싱 직접 확인하기: todos와 상관없는 count를 바꿔 화면을 다시 그린 뒤, 콘솔에서 실행 횟수 비교. method는 다시 그릴 때마다 실행, computed는 처음 한 번만 실행(캐시 사용). <!-- computed.html --> const count = ref(0); const restOfTodos = computed(() => { console.log('computed 실행'); return todos.value.length > 0 ? '아직 남았다' : '퇴근!' }) / <button @click="count++">+1</button> <p>{{ restOfTodos }}</p>. <!-- method 예시--> const getRestOfTodos = function () { console.log('method 실행'); return ... } / <p>{{ getRestOfTodos() }}</p>
- **17쪽** 캐시 (Cache): 데이터나 결과를 일시적으로 저장해두는 임시 저장소. 캐시는 자주 꺼내 먹는 식재료를 넣어두는 '냉장고'와 같은 임시 저장 공간입니다. 요리할 때마다 매번 마트(원본 데이터)에 갈 필요 없이, 냉장고에서 바로 재료를 꺼내 쓰니 시간을 크게 절약할 수 있습니다. 마찬가지로 데이터를 요청할 때 먼저 캐시를 확인하고, 없을 경우에만 원본 데이터에 접근하여 가져온 뒤 캐시에 저장합니다.
- **18쪽** Cache 예시: 웹 페이지의 캐시 데이터 — 과거 방문한 적이 있는 페이지에 다시 접속할 경우, 페이지 일부 데이터를 브라우저가 캐시에 저장 후 같은 페이지에 다시 요청 시 모든 데이터를 다시 응답 받는 것이 아닌 일부 캐시 된 데이터를 사용하여 더 빠르게 웹 페이지를 렌더링 (개발자 도구 Network 탭 캡처)
- **19쪽** computed와 method의 적절한 사용처: computed — 의존하는 데이터가 바뀔 때만 다시 계산(결과를 기억해 둠), 동일한 의존성을 가진 여러 곳에서 사용할 때 계산 결과를 캐싱하여 중복 계산 방지. method — 단순히 특정 동작을 수행하는 함수를 정의할 때 사용, 호출될 때마다 실행 – 인자가 필요한 계산, 버튼 클릭 같은 동작 처리에 사용. 핵심: 차이는 결과가 같은지가 아니라 언제 실행되는지입니다.
- **20쪽** computed와 method 실행 시점 비교: computed는 의존 데이터가 바뀔 때만 재계산, method는 호출할 때마다 실행. 그림: computed(캐싱) 템플릿에 3번 사용 {{ restOfTodos }} ×3 → 1회 계산 ⇒ 결과 저장 ⇒ 나머지 2회 저장된 결과 재사용, todos가 바뀔 때만 계산 / method(호출마다 실행) 템플릿에 3번 호출 {{ getRestOfTodos() }} ×3 → 3회 계산, 다른 데이터 변경으로 화면이 다시 그려져도 또 실행. 하단: 계산 결과를 "보여 줄 때" => computed | 인자가 필요하거나 "실행"할 때 => method
- **21쪽** computed와 method 정리: computed — 의존된 데이터가 변경되면 자동으로 업데이트 / method — 호출해야만 실행됨. ➤ 무조건 computed만 사용하는 것이 아니라 사용 목적과 상황에 맞게 computed와 method를 적절히 조합하여 사용
- **22쪽** Conditional Rendering 절표지, 23 v-if 절표지
- **24쪽** v-if (표현식 값의 true/false를 기반으로 요소를 조건부로 렌더링): v-if는 특정 조건이 참(true)일 때만 HTML 요소를 화면에 보여주도록 하는 Directive 입니다. 조건이 거짓(false)이면, 해당 요소는 DOM(문서 구조)에서 완전히 제거되어 보이지 않게 됩니다. 주로 사용자의 로그인 상태에 따라 다른 메뉴를 보여주거나, 특정 상황에만 경고 메시지를 표시하는 등 조건부 렌더링에 사용됩니다.
- **25쪽** v-if: v-if Directive를 사용하여 조건부로 블록을 렌더링. <!-- conditional_rendering.html --> const isSeen = ref(true) / <p v-if="isSeen">true일때 보여요</p> + 토글 버튼 (말풍선: Directive = 'v-' 접두사가 있는 특수 속성). 토글을 눌러서 isSeen이 True가 된 경우 → 화면에 "true일때 보여요" 표시
- **26쪽** v-else: v-else Directive를 사용하여 조건부로 렌더링. const isSeen = ref(true) / <p v-if="isSeen">true일때 보여요</p> <p v-else>false일때 보여요</p> <button @click="isSeen = !isSeen">토글</button> (화면: 토글 누르면 true일때 보여요 ↔ false일때 보여요)
- **27쪽** v-else-if: v-else-if directive를 사용하여 v-if에 대한 else if 블록을 나타낼 수 있음. name에 할당된 값을 바꾸면 조건에 맞는 태그가 보임. const name = ref('Cathy') / <div v-if="name === 'Alice'">Alice입니다</div> <div v-else-if="name === 'Bella'">Bella입니다</div> <div v-else-if="name === 'Cathy'">Cathy입니다</div> <div v-else>아무도 아닙니다.</div>
- **28쪽** 여러 요소에 대한 v-if 적용: <template> 요소에 v-if를 사용하면, 여러 요소를 하나의 조건부 블록으로 묶을 수 있음 (v-else, v-else-if 모두 적용 가능). const name = ref('Cathy') / <template v-if="name === 'Cathy'"> <div>Cathy입니다</div> <div>나이는 30살입니다</div> </template> → 렌더링 결과 <div>Cathy입니다</div> <div>나이는 30살입니다</div> (template 태그는 출력되지 않음). TIP: HTML template element — 페이지가 로드 될 때 렌더링 되지 않지만 JavaScript를 사용하여 나중에 문서에 사용할 수 있도록 하는 HTML을 보유하기 위한 메커니즘입니다. / 보이지 않는 wrapper 역할을 합니다.
- **29쪽** v-if vs v-show 절표지
- **30쪽** v-show (표현식 값의 true/false를 기반으로 요소의 가시성을 전환): v-show는 v-if와 비슷하게 특정 조건에 따라 HTML 요소를 보여주거나 숨기는 Directive 입니다. 하지만 DOM에서 요소를 완전히 제거하는 v-if와 달리, v-show는 CSS의 display 속성을 none으로 바꿔 화면에서만 보이지 않게 숨깁니다. 요소를 자주 보여주고 숨겨야 할 경우, 렌더링 비용이 높은 v-if보다 성능적으로 유리합니다.
- **31쪽** v-show 예시: v-show를 사용한 요소는 조건과 관계없이 항상 DOM에 렌더링 됨. CSS display 속성만 전환하기 때문 (none 속성으로 변환). const isShow = ref(false) / <div v-show="isShow">v-show</div> → <div style="display: none;">v-show</div>. 말풍선: CSS display = 요소를 블록, 인라인, 플렉스 등 어떤 방식으로 배치할 것인지 정의 / none = 요소를 화면에서 아예 없애, 공간조차 차지하지 않게 만듦
- **32쪽** v-if와 v-show의 적절한 사용처: v-if (Cheap initial load, expensive toggle) — 초기 조건이 false인 경우 아무 작업도 수행하지 않음 / 토글 비용이 높음. v-show (Expensive initial load, cheap toggle) — 초기 조건에 관계없이 항상 렌더링 / 초기 렌더링 비용이 더 높음 / <template>에 쓸 수 없고 v-else와 함께 쓸 수 없음. (말풍선: 렌더링 = 코드를 보고 실제 화면을 만드는 과정). TIP: 콘텐츠를 매우 자주 전환해야 하는 경우에는 v-show를, 실행 중에 조건이 변경되지 않는 경우에는 v-if를 권장합니다. 웹 메뉴·드롭다운(자주 열고 닫음) ➔ v-show / 로그인 여부에 따른 메뉴(거의 안 바뀜) ➔ v-if
- **33쪽** v-if와 v-show 동작 비교: v-if는 DOM에서 제거, v-show는 display: none으로 숨김. 그림 — v-if="false": <div> <!--v-if--> ← 요소 자체가 없음 </div> / DOM에서 제거(true일 때 다시 새로 생성), 초기 비용 ↓, 토글 비용 ↑ ==> 조건이 거의 바뀌지 않을 때. v-show="false": <div> <p style="display: none;">...</p> </div> / DOM에 남아 있음, CSS로만 숨김, 초기 비용 ↑(항상 렌더링), 토글 비용 ↓ ==> 자주 켰다 끌 때(토글 메뉴). 하단 팁: 비유 — v-if는 가구를 창고로 치우기, v-show는 가구에 천을 덮어 두기 (작은 글씨라 요지만 [확인 필요: 33쪽 하단 비유 문구])
- **34쪽** List Rendering 절표지, 35 v-for 절표지
- **36쪽** v-for (소스 데이터를 기반으로 요소 또는 템플릿 블록을 반복 렌더링; 소스 데이터 타입: Array, Object, Number, String, Iterable): v-for는 배열(Array)이나 객체(Object)의 데이터를 렌더링하는 반복문 Directive 입니다. 게시글, 할 일, 상품 목록 등 동일한 구조의 요소를 여러 번 반복해서 화면에 표시할 때 사용됩니다.
- **37쪽** v-for 구조: v-for는 alias in expression 형식의 특별한 구문을 사용. <div v-for="item in items"> {{ item.text }} </div>. 객체는 key-value 쌍으로 이루어져 있어, 값(value), 키(key), 인덱스(index)를 조합하여 순회할 수 있음: <!-- 가장 기본적인 구조--> <div v-for="(item, index) in arr"></div> / <!-- 값만 순회 --> <div v-for="value in object"></div> / <!-- 값과 키를 순회--> <div v-for="(value, key) in object"></div> / <!-- 값과 키, 인덱스를 순회--> <div v-for="(value, key, index) in object"></div>
- **38쪽** v-for 예시 (1/3): 숫자를 반복하는 예시. <!-- list_rendering.html --> <div v-for="number in 5"> {{ number }} </div> → 1 2 3 4 5 출력. 주의: 0부터가 아니니 주의(1부터 시작)
- **39쪽** (2/3): 배열을 반복하는 예시. const myArr = ref([ { name: 'Alice', age: 20 }, { name: 'Bella', age: 21 } ]) / <div v-for="(item, index) in myArr"> {{ index }} / {{ item.name }} </div> → "0 / Alice", "1 / Bella"
- **40쪽** (3/3): 객체를 반복하는 예시. const myObj = ref({ name: 'Cathy', age: 30 }) / <div v-for="(value, key, index) in myObj"> {{ index }} / {{ key }} / {{ value }} </div> → "0 / name / Cathy", "1 / age / 30"
- **41쪽** 여러 요소에 대한 v-for 적용: HTML template 요소에 v-for를 사용하여 하나 이상의 요소에 대해 반복 렌더링 할 수 있음. <ul> <template v-for="item in myArr"> <li>{{ item.name }}</li> <li>{{ item.age }}</li> <hr> </template> </ul> → Alice / 20 / (선) / Bella / 21 / (선)
- **42쪽** 중첩된 v-for: 각 v-for의 하위 영역(scope)은 상위 영역에 접근 할 수 있음. const myInfo = ref([ { name: 'Alice', age: 20, friends: ['Bella', 'Cathy', 'Dan'] }, { name: 'Bella', age: 21, friends: ['Alice', 'Cathy'] } ]) / <ul v-for="item in myInfo"> <li v-for="friend in item.friends"> {{ item.name }} - {{ friend }} </li> </ul> → Alice - Bella, Alice - Cathy, Alice - Dan, Bella - Alice, Bella - Cathy
- **43쪽** v-for with key 절표지
- **44쪽** v-for와 key: v-for 구문은 각 요소를 Key를 활용하여 고유한 값으로 식별할 수 있음. key는 각 항목을 고유하게 식별할 수 있는 문자열이나 숫자여야 함. <!-- v_for_with_key.html --> let id = 0 / const items = ref([ { id: id++, name: 'Alice' }, { id: id++, name: 'Bella' } ]) / <div v-for="item in items" :key="item.id"> {{ item.name }} </div> → Alice, Bella
- **45쪽** 내장 특수 속성 'key'의 특징: 각 항목이 서로 구분되는 고유 식별자 역할. number 혹은 string으로만 사용해야 함. Vue의 내부 가상 DOM 알고리즘이 이전 목록과 새 노드 목록을 비교할 때 각 node를 식별하는 용도로 사용. key를 통해 "이 항목은 이 데이터에 해당한다"는 힌트를 줌으로써 변경 시에도 올바른 항목만 효율적으로 업데이트할 수 있음. ➤ "반드시 v-for와 key를 함께 사용한다". TIP: 왜 v-for를 사용할 때는 key를 함께 사용해야 하나요? • 내부 컴포넌트의 상태를 일관 되게 하여 데이터의 예측 가능한 행동을 유지하기 위합니다. • key라는 이름표가 있어야 다른 요소와 헷갈리지 않고 정확하고 효율적으로 업데이트할 수 있습니다. (출처 링크 https://vuejs.org/api/built-in-special-attributes.html#key)
- **46쪽** 올바른 key 선택 기준: 권장되는 key 값 — 데이터베이스의 고유 ID / 항목 고유 식별자 (예: UUID). 피해야 할 key 값 — 배열 인덱스(index) / 객체 자체. 말풍선: UUID = 중복되지 않는 아주 긴 고유 식별 번호
- **47쪽** index를 key로 쓰면 생기는 문제: index는 '자리 번호'라서 삭제·정렬 시 다른 항목에 같은 번호가 붙음 ➔ Vue가 엉뚱한 요소를 재사용. key=index: 이름은 한 칸씩 당겨지는데 input에 입력한 값은 제자리 ➔ Alice가 지워졌는데 Bella 옆에 "Alice"가 남음. key=id: 이름과 입력 값이 함께 사라짐. 코드: <button @click="items.shift()">맨 앞 삭제</button> <!-- key=index --> <div v-for="(item, index) in items" :key="index"> {{ item.name }} <input> </div> <!-- key=id --> <div v-for="item in items" :key="item.id"> {{ item.name }} <input> </div>. TIP: index는 좌석 번호, id는 주민등록번호. 앞사람이 나가 한 칸씩 당겨 앉으면 좌석 번호로는 누가 누군지 알 수 없습니다.
- **48쪽** index를 key로 쓸 때의 문제: 항목 추가·삭제 시 index가 밀려 상태가 다른 항목에 붙음 ➔ 고유 id 사용. 그림 2칸 — :key="index"(맨 앞에 항목 추가: 전 [0]..,[1].. → 후 한 칸씩 밀림; Vue: "key 0번 자리는 그대로 재사용" => 체크 상태(입력)가 엉뚱한 항목에 붙음, 모든 항목을 내용만 바꿔 다시 그림) vs :key="item.id"(새 id만 새로 생성 => 상태 유지 + 최소 업데이트). 하단 비유: index = 좌석 번호(앉는 사람이 바뀌면 다른 사람) / id = 학번(자리를 옮겨도 같은 사람) [확인 필요: 48쪽 그림 세부와 하단 비유 문구, 글씨 작음]
- **49쪽** v-for with v-if 절표지
- **50쪽** v-for와 v-if 문제 상황 (1/2): todo 데이터 중 아직 완료하지 않은(isCompleted === false) todo 만 출력하기. <!-- v_for_with_v_if.html --> let id = 0 / const todos = ref([ { id: id++, name: '복습', isCompleted: true }, { id: id++, name: '예습', isCompleted: false }, { id: id++, name: '저녁식사', isCompleted: true }, { id: id++, name: '노래방', isCompleted: false } ]) / <ul> <li v-for="todo in todos" v-if="!todo.isCompleted" :key="todo.id"> {{ todo.name }} </li> </ul>
- **51쪽** (2/2): 위 코드 실행 시 오류: "Uncaught TypeError: Cannot read properties of undefined (reading 'isComplete')". ➤ v-if가 더 높은 우선순위를 가지므로 v-for 범위의 todo 데이터를 v-if에서 사용할 수 없음. ➤ 동일 요소에서 v-for와 v-if는 같은 요소에 함께 쓰지 않음: • 동일한 요소에서 v-if가 v-for보다 우선순위가 더 높기 때문 • Vue 2는 반대로 v-for가 더 높았으니 레거시 코드에 주의할 것 • v-if 에서의 조건은 v-for 범위의 변수에 접근할 수 없음
- **52쪽** v-for와 v-if 해결법 2가지: 1. computed 활용 2. v-for와 <template> 요소 활용
- **53쪽** 해결법 1: computed 활용 — computed를 활용해 이미 필터링 된 목록을 반환하여 반복하도록 설정. const incompleteTodos = computed(() => { return todos.value.filter((todo) => !todo.isCompleted) }) / <ul> <li v-for="todo in incompleteTodos" :key="todo.id"> {{ todo.name }} </li> </ul>. 말풍선: computed = 원본 데이터가 바뀔 때만, 값을 알아서 다시 계산하는 ref
- **54쪽** 해결법 2: v-for와 <template> 요소 활용 — v-for와 template 요소를 사용하여 v-if 위치를 이동. <ul> <template v-for="todo in todos" :key="todo.id"> <li v-if="!todo.isCompleted"> {{ todo.name }} </li> </template> </ul>
- **55쪽** Watchers 절표지, 56 watch 절표지
- **57쪽** watch() (하나 이상의 반응형 데이터를 감시하고, 감시하는 데이터가 변경되면 콜백 함수를 호출): watch는 데이터(ref)의 변화를 지켜보다가, 값이 바뀔 때마다 지정된 콜백 함수를 실행하는 기능입니다. 새로운 값을 계산하는 computed와 달리, watch는 데이터가 바뀔 때 특정 행동(Side Effect)을 수행하기 위해 사용됩니다.
- **58쪽** watch 구조: 1. 첫번째 인자(source): watch가 감시하는 대상(반응형 변수, 값을 반환하는 함수 등) 2. 두번째 인자(callback function): source가 변경될 때 호출되는 콜백 함수 — 1. newValue: 감시하는 대상이 변화된 값 / 2. oldValue (optional): 감시하는 대상의 기존(변화 전) 값. 코드: watch(source, (newValue, oldValue) => { // do something })
- **59쪽** watch 기본 동작: count 반응형 데이터가 변경될 때마다, 그 변화를 감지하여 특정 작업을 수행. 버튼을 누를 때마다 count 값이 바뀌고, watch는 그 변화를 "감시"하고 있다가 즉시 콜백함수를 실행. <!-- watcher.html --> <button @click="count++">Add 1</button> <p>Count: {{ count }}</p> / const count = ref(0) / watch(count, (newValue, oldValue) => { console.log(`newValue: ${newValue}, oldValue: ${oldValue}`) }) → 콘솔: newValue: 1, oldValue: 0 / newValue: 2, oldValue: 1 / newValue: 3, oldValue: 2
- **60쪽** watch 예시: 감시하는 변수에 변화가 생겼을 때 연관 데이터 업데이트하기. <input v-model="message"> <p>Message length: {{ messageLength }}</p> / const message = ref(''); const messageLength = ref(0); watch(message, (newValue) => { messageLength.value = newValue.length }) → 입력 "hello!" → Message length: 6
- **61쪽** 여러 source를 감시할 수도 있는 watch: 배열을 활용하여 여러 대상을 감시할 수 있음. watch([foo, bar], ([newFoo, newBar], [prevFoo, prevBar]) => { /* ... */ }). TIP: 여러 소스를 감시할 때, 콜백의 인자(새 값, 이전 값)도 같은 순서의 '배열'로 전달됩니다. / ref로 만든 배열·객체의 내부 변경(push, 속성 변경)까지 감시하려면 { deep: true }를 설정해야 합니다.
- **62쪽** computed vs watch 절표지
- **63쪽** computed와 watch 표: 공통점(둘 다): 데이터의 변화를 감지하고 처리. 동작 — Computed: 의존하는 데이터 속성의 계산된 값을 반환 / Watchers: 특정 데이터 속성의 변화를 감시하고 작업을 수행(side-effects). 사용 목적 — Computed: 계산한 값을 캐싱하여 재사용, 중복 계산 방지 / Watchers: 데이터 변화에 따른 특정 작업을 수행. 사용 예시 — Computed: 연산 된 길이, 필터링 된 목록 계산 등 / Watchers: localStorage 저장, API 요청, 로그 기록 등. 결론: computed는 값을 만들고, watch는 변화에 반응해 행동한다.
- **64쪽** Lifecycle Hooks 절표지
- **65쪽** Lifecycle Hooks: Vue 컴포넌트가 생성되고, DOM에 마운트되고, 업데이트되고, 소멸되는 각 생애 주기 단계에서 실행되도록 제공되는 함수. Lifecycle Hooks Diagram: 컴포넌트의 생애 주기 중간 중간에 함수를 제공. ※ 개발자는 컴포넌트의 특정 시점에 원하는 로직을 실행할 수 있음. (오른쪽 생애 주기 다이어그램 이미지, 출처 https://vuejs.org/guide/essentials/lifecycle.html#lifecycle-diagram, 다이어그램 세부는 작아서 생략)
- **66쪽** 주요 Lifecycle Hooks: 생성 단계 / 마운트 단계 / 업데이트 단계 / 소멸 단계 등 다양한 단계 존재. 가장 일반적으로 사용되는 것은 onMounted, onUpdated, onUnmounted. (공식 문서 Composition API: Lifecycle Hooks 캡처, Usage Note: All APIs listed on this page must be called synchronously during the setup() phase of a component. 출처 https://vuejs.org/api/composition-api-lifecycle.html)
- **67쪽** Lifecycle Hooks 1: Mounting — Vue 컴포넌트 인스턴스가 초기 렌더링 및 DOM 요소 생성이 완료된 후 특정 로직을 수행하기. <!-- lifecycle_hooks.html --> const { createApp, ref, onMounted } = Vue / setup() { onMounted(() => { console.log('mounted') }) } → 콘솔 mounted
- **68쪽** Lifecycle Hooks 2: Updated — 반응형 데이터 변경으로 DOM 갱신이 끝난 직후 실행 – 갱신된 결과를 확인하는 용도로 사용. <button @click="count++">Add 1</button> <p>Count: {{ count }}</p> / const { createApp, ref, onMounted, onUpdated } = Vue / const count = ref(0); onUpdated(() => { console.log('updated! count:', count.value) }) → 콘솔 updated! count: 1. 주의: onUpdated 안에서 반응형 데이터를 바꾸면 '변경 ➔ 업데이트 ➔ 변경…'이 반복될 수 있음. 데이터 변화에 반응해 무언가 하려면 watch 사용.
- **69쪽** Lifecycle Hooks 활용 절표지
- **70쪽** Lifecycle hooks with Cat API: Mount 시점에 Cat api에 요청을 보내고 애플리케이션 시작하기. HTML: <div id="app"> <button @click="getCatImage">냥냥이 짜!</button> <!-- [데이터 초기 확인] imgUrl(ref) 값이 존재할 때만 <img> 태그가 DOM에 렌더링됨 - v-if: imgUrl에 값이 있을 때만 요소를 생성 (조건부 렌더링) - :src (v-bind:src): imgUrl의 값을 src 속성에 바인딩 --> <div v-if="imgUrl"> <img :src="imgUrl" alt="랜덤 고양이 이미지"> </div> </div>. JS: const API_URL = 'https://api.thecatapi.com/v1/images/search'; const app = createApp({ setup() { const imgUrl = ref(null); const getCatImage = function () { axios({ method: 'get', url: API_URL, }).then((response) => { imgUrl.value = response.data[0].url }).catch((error) => { console.log('실패했다옹', error) }) }; onMounted(() => { getCatImage() }); return { imgUrl, getCatImage } } }); app.mount('#app'). [확인 필요: 70쪽 HTML 주석 첫 줄 표현, axios CDN 로드 여부는 화면에 안 보임]
- **71쪽** Vue Style Guide 절표지
- **72쪽** Vue Style Guide: Vue의 스타일 가이드 규칙은 우선순위에 따라 4가지 범주로 나뉨. 규칙 범주: 우선순위 A: 필수(Essential) / 우선순위 B: 적극 권장(Strongly Recommended) / 우선순위 C: 권장(Recommended) / 우선순위 D: 주의 필요(Use with Caution). (https://vuejs.org/style-guide/)
- **73쪽** 우선순위 별 특징: A: 필수 (Essential) — 오류를 방지하는 데 도움이 되므로 어떤 경우에도 규칙을 학습하고 준수. B: 적극 권장 (Strongly Recommended) — 가독성과 개발자 경험을 향상시킴 / 규칙을 어겨도 코드는 여전히 실행되겠지만, 정당한 사유가 있어야 규칙을 위반할 수 있음. C: 권장 (Recommended) — 일관성을 보장하도록 임의의 선택을 할 수 있음. D: 주의 필요 (Use with Caution) — 잠재적 위험 특성을 고려함.
- **74쪽** 우선순위 A였던 금일 학습 내용: 1. v-for에 key 작성하기 2. 동일 요소에 v-if와 v-for 함께 사용하지 않기. (공식 스타일 가이드 캡처 2장: "Use keyed v-for — key with v-for is always required on components, in order to maintain internal component state down the subtree. Even for elements though, it's a good practice to maintain predictable behavior, such as object constancy in animations." / "Avoid v-if with v-for — Never use v-if on the same element as v-for. There are two common cases where this can be tempting: (1) filtering items in a list → use a computed property, (2) avoiding rendering a list if it should be hidden → move the v-if to a container element")
- **75쪽** 참고 절표지, 76 computed 주의사항 절표지
- **77쪽** computed 주의 1. computed의 반환 값은 변경하지 말 것: computed의 반환 값은 의존하는 데이터의 파생된 값 / 이미 의존하는 데이터에 의해 계산이 완료된 값 / 일종의 snapshot이며 의존하는 데이터가 변경될 때만 새 snapshot이 생성됨 / 계산된 값은 읽기 전용으로 취급되어야 하며 변경되어서는 안됨 / 대신 새 값을 얻기 위해서는 의존하는 데이터를 업데이트 해야 함. TIP: computed 값에 직접 값을 할당하면, 기본적으로 경고가 발생하며 값이 변경되지 않습니다.
- **78쪽** computed 주의 2. computed 사용 시 원본 배열 변경하지 말 것: computed에서 reverse()나 sort()처럼 원본 배열을 변경하는 메서드를 사용할 때는, 반드시 원본 배열의 복사본을 만들어 처리해야 함. 옳지 않은 예: return numbers.value.reverse() / 좋은 예: return [...numbers.value].reverse(). TIP: reverse(), sort()는 원본 배열을 직접 바꾸는 메서드입니다. / computed 안에서 원본을 바꾸면, 같은 원본을 쓰는 다른 화면까지 뒤집힙니다. / ES2023의 toReversed(), toSorted()는 복사본을 반환하므로 [...] 없이도 쓸 수 있습니다.
- **79쪽** Lifecycle Hooks 주의사항 절표지
- **80쪽** Lifecycle Hooks 주의사항 (1/2): Lifecycle Hooks는 반드시 동기적으로 작성해야 함. Vue는 컴포넌트가 초기화될 때 모든 Hooks를 한 번에 스캔하고 준비하기 때문. 만약 비동기로(예: setTimeout) 훅을 등록하려고 하면, 이미 라이프사이클 단계가 지나간 후에 hooks를 설정하는 상황이 발생. 말풍선: 동기 = 하나의 작업이 끝날 때까지 기다린 후, 다음 작업을 순서대로 실행하는 방식 / 비동기 = 하나의 작업이 끝날 때까지 기다리지 않고, 다른 작업을 실행. 코드: // 비동기적으로 작성한 lifecycle hook 예시 — setTimeout(() => { onMounted(() => { console.log('이 코드는 실행되지 않습니다!') }) }, 100)
- **81쪽** (2/2): 비동기로 작성할 경우 Vue는 해당 훅을 인식하지 못하며, 원래 의도한 타이밍에 실행되지 않게 됨. Lifecycle Hooks는 컴포넌트 로딩 과정에서 동기적으로 정의함으로써, Vue가 올바른 타이밍에 해당 로직을 수행할 수 있도록 보장해야 함. (같은 setTimeout 예시 코드)
- **82쪽** v-for와 배열을 활용한 "필터링/정렬" 절표지
- **83쪽** "필터링/정렬" 활용 (1/3): 원본 데이터를 수정하거나 교체하지 않고 필터링하거나 정렬된 새로운 데이터를 표시하는 방법. 1. computed 활용 2. method 활용 (computed가 불가능한 중첩된 v-for의 경우 사용)
- **84쪽** (2/3) 1. computed 활용 — 원본 기반으로 필터링 된 새로운 결과를 생성. const numbers = ref([1, 2, 3, 4, 5]); const evenNumbers = computed(() => { return numbers.value.filter((number) => number % 2 === 0) }) / <li v-for="number in evenNumbers"> {{ number }} </li> → 2, 4
- **85쪽** (3/3) 2. method 활용 — computed가 불가능한 중첩된 v-for의 경우 / 매개변수가 필요한 경우. const numberSets = ref([ [1, 2, 3, 4, 5], [6, 7, 8, 9, 10] ]); const evenNumbers = function (numbers) { return numbers.filter((number) => number % 2 === 0) } / <ul v-for="numbers in numberSets"> <li v-for="num in evenNumbers(numbers)">{{ num }}</li> </ul> → 2, 4 / 6, 8, 10
86 배열 변경 관련 메서드 절표지
87 배열 변경 관련 메서드: v-for와 배열을 함께 사용 시 배열의 메서드를 주의해서 사용해야 함. 1. 변화 메서드 — 호출하는 원본 배열을 변경: push(), pop(), shift(), unshift(), splice(), sort(), reverse(). 2. 배열 교체 — 원본 배열을 수정하지 않고 항상 새 배열을 반환: filter(), concat(), slice()
88 Todo 애플리케이션 구현 절표지
89 Todo 애플리케이션 구현: v-model, v-on, v-bind, v-for를 활용. 코드(읽은 대로): <form @submit.prevent="addTodo"> <input v-model.trim="newTodo"> <button>Add Todo</button> </form> <ul> <li v-for="todo in todos" :key="todo.id"> {{ todo.text }} <button @click="removeTodo(todo)">X</button> </li> </ul> / let id = 0; const newTodo = ref(null); const todos = ref([ { id: id++, text: 'Learn HTML' }, { id: id++, text: 'Learn JS' }, { id: id++, text: 'Learn Vue' } ]); // 새로운 Todo 항목을 추가하는 함수 const addTodo = function () { if (!newTodo.value) return; // todos 배열에 새로운 Todo 객체 추가 todos.value.push({ id: id++, text: newTodo.value }); // 입력 필드 초기화 newTodo.value = null }; // 선택한 Todo 항목을 삭제하는 함수 const removeTodo = function (selectedTodo) { // filter를 사용하여 선택한 Todo를 제외한 새로운 배열 생성 todos.value = todos.value.filter((todo) => todo !== selectedTodo) }. 화면: CODING 입력 + Add Todo 버튼, 목록 Learn HTML / Learn JS / Learn Vue / SSAFY 각각 X 버튼. [확인 필요: 89쪽 코드 세부 한두 글자]
90 실습 목록: Computed — 2810 전시 정보 페이지 만들기 - 조건부 데이터 입력 / v-if — 2811 전시 정보 페이지 만들기 - 스타일 부여, 2812 전시 정보 페이지 만들기 - 다양한 상황의 조건 / v-for — 3098 Todo 애플리케이션 만들기 - Todo 생성 및 삭제, 3099 Todo 애플리케이션 만들기 - Todo 목록 필터링 / Watchers — 2813 전시 정보 페이지 만들기 - watch 활용하기

## 확인 문제 원문 (91~93쪽, 총 12문항)
**91쪽**
1. computed 속성의 가장 큰 특징은? a) 항상 메서드를 호출함 b) 데이터를 직접 수정함 c) 의존된 데이터를 캐싱함 d) 비동기 로직을 처리함
2. computed 대신 메서드를 사용해야 하는 경우는? a) 데이터 캐싱이 필요할 때 b) 템플릿을 간결하게 할 때 c) 계산에 인자가 필요할 때 d) 반응형 데이터가 없을 때
3. v-if 디렉티브의 설명으로 올바른 것은? a) CSS display 속성을 변경한다. b) 조건이 거짓이면 DOM에서 제거된다. c) 항상 DOM에 렌더링된다. d) 토글 비용이 매우 저렴하다.
4. v-if와 v-show 중 자주 토글할 때 더 효율적인 것은? a) v-if b) v-show c) 둘 다 동일함 d) 상황에 따라 다름

**92쪽**
5. v-for 사용 시 함께 작성해야 하는 속성은? a) id b) class c) key d) index
6. v-for와 v-if를 같은 요소에 쓰면 안 되는 이유는? a) v-for의 우선순위가 더 높아서 b) v-if의 우선순위가 더 높아서 c) 성능이 크게 저하되어서 d) 에러가 발생하지 않아서
7. v-for로 렌더링할 목록을 필터링하는 가장 좋은 방법은? a) v-if를 함께 사용 b) computed 속성 사용 c) watch 함수 사용 d) methods에 함수 작성
8. watch 함수의 주된 용도는 무엇인가요? a) 데이터 값을 계산하고 반환 b) 데이터 변경 시 특정 작업 수행 c) 템플릿의 가독성 향상 d) DOM 요소를 직접 조작

**93쪽**
9. computed와 watch의 가장 큰 차이점은? a) 템플릿에서 사용할 수 있는지 여부 b) 반환 값 유무 c) 비동기 처리 가능 여부 d) 의존 데이터 개수
10. 컴포넌트가 DOM에 마운트된 후 호출되는 훅은? a) onCreated b) onUpdated c) onMounted d) onBeforeMount
11. 라이프사이클 훅은 어떻게 작성해야 하나요? a) 비동기적으로 작성 b) 동기적으로 작성 c) setTimeout 안에 작성 d) watch 안에 작성
12. computed에서 원본 배열을 정렬할 때 주의할 점은? a) 원본 배열을 직접 수정해야 함 b) 복사본을 만들어 수정해야 함 c) watch를 대신 사용해야 함 d) 정렬은 불가능함

## 정답과 해설 (94~95쪽)
정답 요약: 1. c) 2. c) 3. b) 4. b) 5. c) 6. b) 7. b) 8. b) 9. b) 10. c) 11. b) 12. b)

| 번호 | 정답 | 해설 (교재) |
|---|---|---|
| 1 | c) 의존된 데이터를 캐싱함 | 의존하는 데이터가 바뀌기 전까지 계산된 결과를 저장(캐싱)하여 성능을 향상시킨다 |
| 2 | c) 계산에 인자가 필요할 때 | computed는 인자를 받을 수 없으므로, 계산에 외부 값이 필요하면 메서드를 사용해야 한다 |
| 3 | b) 조건이 거짓이면 DOM에서 제거된다 | v-if는 조건이 거짓일 경우, 해당 요소를 DOM 트리에서 완전히 제거하여 렌더링하지 않는다 |
| 4 | b) v-show | v-show는 CSS display 속성만 바꾸므로, 자주 변경될 때 렌더링 비용이 더 저렴하다 |
| 5 | c) key | key는 각 노드를 고유하게 식별하여 효율적으로 업데이트하기 위해 반드시 필요하다 |
| 6 | b) v-if의 우선순위가 더 높아서 | v-if가 먼저 평가되므로, v-for의 변수에 접근할 수 없어 에러가 발생할 수 있다 |
| 7 | b) computed 속성 사용 | computed를 사용하여 미리 필터링된 배열을 만들면 템플릿이 간결하고 효율적이다 |
| 8 | b) 데이터 변경 시 특정 작업 수행 | 데이터 변경에 대한 반응으로 비동기 요청이나 다른 부수 효과(side effect)를 수행할 때 사용한다 |
| 9 | b) 반환 값 유무 | computed는 계산된 값을 반환하지만, watch는 특정 작업을 수행하며 값을 반환하지 않는다 |
| 10 | c) onMounted | onMounted는 컴포넌트의 초기 렌더링 및 DOM 노드 생성이 완료된 후에 실행된다 |
| 11 | b) 동기적으로 작성 | 라이프사이클 훅은 setup 실행 중에 동기적으로 등록해야 한다. (setTimeout 안이나 await 이후에 등록하면 동작하지 않음) |
| 12 | b) 복사본을 만들어 수정해야 함 | sort()나 reverse()는 원본을 변경하므로, 복사본을 만들어 사용해야 부수 효과를 방지한다 |

## 활동 정리 (96~102쪽)
- **핵심 키워드 표(96):** computed 속성 — 의존 데이터를 기반으로 캐싱되는 값 — `const c = computed(() => {})` / v-if 디렉티브 — 조건에 따라 요소를 렌더링/제거 — `<p v-if="isSeen">Hi</p>` / v-show 디렉티브 — 조건에 따라 CSS display 전환 — `<p v-show="isShow">Hi</p>` / v-for 디렉티브 — 데이터를 기반으로 목록을 렌더링 — `<li v-for="i in items">` / key 속성 — v-for 각 노드를 식별하는 고유 값 — `<li :key="item.id">` / watch 함수 — 데이터 변경을 감지하고 콜백 실행 — `watch(count, (newV) => {})` / 라이프사이클 훅 — 컴포넌트 생애 주기 특정 시점 실행 함수 — `onMounted(() => {})`
- **97쪽 computed():** 반응형 데이터를 기반으로 하는 계산된 속성을 만드는 함수, 템플릿 안의 표현식이 너무 복잡해지는 것을 방지하고 재사용성을 높임, 가장 큰 특징은 캐싱(caching), 의존하는 반응형 데이터가 변경될 때만 값을 다시 계산하고 그렇지 않으면 이전에 계산된 값을 즉시 반환하여 성능을 향상, 메서드(Methods)는 호출될 때마다 항상 함수를 실행하지만 computed는 의존 데이터가 바뀔 때만 실행된다는 점에서 차이.
- **98쪽:** v-if — 조건이 true일 때만 블록을 렌더링하고, 조건이 false이면 해당 요소는 DOM에서 완전히 제거, v-else·v-else-if와 함께 사용 가능 / v-show — 조건에 따라 요소의 가시성을 전환하지만 항상 DOM에 렌더링된 상태를 유지, 단순히 CSS display 속성을 none으로 변경하여 숨김 / v-if vs v-show — 자주 토글해야 하는 요소에는 v-show가 더 효율적, 런타임 중에 조건이 거의 바뀌지 않는다면 v-if가 더 적합.
- **99쪽:** v-for — 배열이나 객체를 기반으로 목록을 반복해서 렌더링하는 디렉티브 / key 속성 — v-for를 사용할 때는 각 항목을 고유하게 식별할 수 있는 key를 반드시 함께 제공해야 함, Vue는 이 key를 사용해 변경된 항목을 효율적으로 추적하고 업데이트 / v-for와 v-if — v-if의 우선순위가 더 높기 때문에 두 디렉티브를 같은 요소에 함께 사용하면 안 됨. 해결책: computed 속성으로 미리 필터링된 배열을 생성 / <template> 태그를 사용해 v-if의 위치를 조정.
- **100쪽 watch:** 특정 반응형 데이터를 감시하고, 데이터가 변경될 때마다 지정된 콜백 함수를 실행하는 기능 / computed가 데이터 변경에 따라 새로운 값을 계산하는 데 사용되지만 watch는 데이터 변경에 대한 반응으로 비동기 요청이나 다른 특정 작업(side effect)을 수행할 때 주로 사용.
- **101쪽 Lifecycle Hooks:** Vue 컴포넌트가 생성되고, DOM에 추가되고, 업데이트되고, 제거되는 각 생애 주기 단계에서 특정 로직을 실행할 수 있도록 제공되는 함수 / onMounted — 컴포넌트가 DOM에 마운트된 직후에 호출되는 훅, 보통 서버에서 초기 데이터를 가져오는 등의 작업에 사용 / onUpdated — 반응형 데이터의 변경으로 인해 컴포넌트의 DOM이 업데이트된 후 특정 로직을 수행.
- **102쪽:** 학습 시작 질문 정답 — 1. 조건에 따라 요소를 DOM에서 완전히 제거 → **v-if** 2. 조건에 따라 요소를 보이거나 숨기기만 함 → **v-show** 3. 배열 데이터를 기반으로 목록을 반복하여 렌더링 → **v-for** 4. 데이터가 바뀔 때마다 새로운 값을 계산하고 결과를 기억(캐싱) → **computed** 5. 데이터가 바뀔 때마다 특정 행동(Side Effect)을 수행 → **watch**
- **103쪽:** 감사합니다.

## 문법·API 표
| 이름 | 용도 | 교재 근거 / 주의점 |
|---|---|---|
| `computed(() => ...)` | 의존 데이터가 바뀔 때만 재계산, 캐싱 | 9~12, 15쪽. 템플릿에서 괄호 없이 사용, 인자 불가, 반환값 변경 금지(77쪽) |
| method | 호출마다 실행 | 14~15쪽. 템플릿에서 `fn()`, 인자 필요 시 사용 |
| `v-if / v-else-if / v-else` | DOM에서 제거/생성 | 24~27쪽. `<template v-if>`로 묶기(28쪽) |
| `v-show` | display: none 전환 | 30~31쪽. template·v-else 불가(32쪽) |
| `v-for="item in items"`, `(item, index)`, `(value, key, index) in obj`, `n in 5` | 반복 렌더링 | 36~42쪽 (숫자는 1부터) |
| `:key="item.id"` | 노드 식별 | 44~48쪽. number/string만, index·객체 금지 |
| `watch(source, (newV, oldV) => {})` | 변화에 반응하는 부수 효과 | 57~61쪽. 배열 source `[a, b]`, 내부 변경은 `{ deep: true }` |
| `onMounted`, `onUpdated`, `onUnmounted` | 생애 주기 훅 | 65~68, 80~81쪽. setup 안에서 동기적으로 등록 |

## 직접 만든 예제 (교재와 같은 CDN 방식)
```html
<!DOCTYPE html>
<html>
<body>
  <div id="app">
    <input v-model.trim="newTodo" @keyup.enter="addTodo">
    <button @click="addTodo">추가</button>
    <p v-if="todos.length === 0">할 일이 없어요</p>
    <ul v-else>
      <li v-for="todo in todos" :key="todo.id">
        <input type="checkbox" v-model="todo.done"> {{ todo.text }}
        <button @click="removeTodo(todo)">X</button>
      </li>
    </ul>
    <p>남은 일: {{ remaining }}개 / 기록 길이: {{ log.length }}</p>
  </div>

  <script src="https://unpkg.com/vue@3/dist/vue.global.js"></script>
  <script>
    const { createApp, ref, computed, watch, onMounted } = Vue

    createApp({
      setup() {
        let id = 0
        const newTodo = ref('')
        const todos = ref([{ id: id++, text: 'Vue 실습', done: false }])
        const log = ref([])

        const remaining = computed(() => todos.value.filter((t) => !t.done).length)

        const addTodo = function () {
          if (!newTodo.value) return
          todos.value.push({ id: id++, text: newTodo.value, done: false })
          newTodo.value = ''
        }
        const removeTodo = function (selected) {
          todos.value = todos.value.filter((t) => t !== selected)
        }

        watch(todos, () => { log.value.push('changed') }, { deep: true })
        onMounted(() => { console.log('mounted') })

        return { newTodo, todos, log, remaining, addTodo, removeTodo }
      }
    }).mount('#app')
  </script>
</body>
</html>
```
([보충] 위 예는 교재 개념을 합친 것. `{ deep: true }`는 61쪽 TIP, `computed`+`filter`는 53·84쪽 방식.)

## 헷갈리기 쉬운 점
- **computed vs method:** 결과가 같은지가 아니라 **언제 실행되는지**의 차이(19쪽). computed는 의존 데이터가 바뀔 때만, method는 렌더링마다. 템플릿 호출은 computed `{{ x }}`, method `{{ x() }}`. 인자가 필요하면 method.
- **computed 반환값을 수정하지 않기**(읽기 전용, 대입하면 경고·변경 안 됨). 원본 배열을 바꾸는 `reverse()/sort()`는 `[...arr]` 복사 후(또는 ES2023 `toReversed()/toSorted()`).
- **v-if vs v-show:** v-if는 DOM 제거(초기 비용↓ 토글 비용↑), v-show는 display만(초기 비용↑ 토글 비용↓). v-show는 template·v-else 불가. 확인 문제 3, 4번.
- **v-for 숫자 범위:** `v-for="n in 5"`는 1~5(0부터 아님).
- **v-for + :key:** key는 number/string, index나 객체 금지. index를 key로 쓰면 항목 삭제·추가 시 입력 상태가 엉뚱한 항목에 남음(47쪽).
- **v-for와 v-if는 같은 요소에 금지:** v-if 우선순위가 더 높아 v-for 변수를 못 씀(Vue 2는 반대). 해결: computed로 미리 필터링 또는 `<template v-for>` 안에 v-if.
- **watch vs computed:** computed는 값을 만들고(반환), watch는 변화에 반응해 행동(부수 효과). watch 다중 source는 인자도 배열. 내부 변경까지 보려면 `{ deep: true }`.
- **onUpdated 안에서 상태 변경 금지**(무한 반복 가능). 변화에 반응하려면 watch.
- **라이프사이클 훅은 동기적으로** setup 안에서 등록(setTimeout/await 뒤 등록하면 동작 안 함).

## 이 노트의 한계 / 신뢰도
- 1~103쪽 전부 읽음. 작은 글씨의 그림(생애 주기 다이어그램 65쪽, 48쪽 비교 그림, 33쪽 하단 비유 문구, 89쪽 Todo 코드 세부, 70쪽 주석 첫 줄)은 `[확인 필요]`로 표기.
- 94쪽 정답·해설은 확대해서 읽었고, 95쪽은 일반 배율로 읽음(내용은 선명).
- 확인 문제 12개는 원문·보기·정답·해설을 모두 옮김.

## 읽은 쪽
- 1~103쪽 전부 (표지·절 제목 슬라이드 포함).
