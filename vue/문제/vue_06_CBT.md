# Vue 6단원 CBT — Router (30문항)

> 출제 범위: [`../vue_06.md`](../vue_06.md) · 1~20번 기본, 21~30번 헷갈리기 쉬운 함정 문제
>
> 정답 위치는 문제를 쓰기 전에 시드 고정 난수로 먼저 정했다 — 기본(`20261220`) ①~④ 각 5개, 함정(`20261221`) 단원별 3·3·2·2개(10단원 합계 각 25개), 같은 번호 3연속 없음.

---

## 기본 문제 (1~20)

### 1. SPA에서 URL 주소에 따라 다른 컴포넌트를 보여 주는 기술은?

- ① 렌더링(Rendering)
- ② 컴포넌트(Component)
- ③ 디렉티브(Directive)
- ④ 라우팅(Routing)

---

### 2. CSR에서의 라우팅에 대한 설명으로 **옳은** 것은?

- ① 서버가 URL마다 새 HTML을 만들어 보내고 브라우저는 전체 페이지를 다시 로드한다.
- ② 링크를 클릭할 때마다 서버에 새 HTML을 요청해 화면 전체를 바꾼다.
- ③ 브라우저에서 수행되며 전체 페이지를 다시 로드하지 않는다.
- ④ 페이지가 하나뿐이므로 라우팅이라는 개념이 필요하지 않다.

---

### 3. SPA에 라우팅이 없을 때 생기는 문제로 **옳지 않은** 것은?

- ① 사용자가 URL로 페이지의 변화를 알 수 없다.
- ② 새로고침하면 처음 페이지로 돌아가고, 링크를 공유해도 첫 페이지만 공유된다.
- ③ 브라우저의 뒤로 가기 기능을 사용할 수 없다.
- ④ 서버가 요청마다 HTML 전체를 다시 만들어 보내 서버 부하가 커진다.

---

### 4. 페이지를 새로고침하지 않고 URL을 바꾸는 링크를 만드는 컴포넌트는?

- ① `<RouterView />`
- ② `<a href="...">`
- ③ `<RouterLink />`
- ④ `<Link />`

---

### 5. 현재 URL에 해당하는 컴포넌트가 렌더링되는 자리는?

- ① `<RouterLink />`
- ② `<template>`
- ③ `<component />`
- ④ `<RouterView />`

---

### 6. Router를 포함해 프로젝트를 만들면 main.js에서 라우터를 앱에 등록하는 코드는?

- ① `app.use(router)`
- ② `app.mount(router)`
- ③ `createApp(router)`
- ④ `app.router = router`

---

### 7. `views` 폴더에 대한 설명으로 **옳은** 것은?

- ① components 폴더와 기능이 달라서, views 안의 컴포넌트만 RouterView에 표시할 수 있다.
- ② RouterView에 띄울 컴포넌트를 모은 분류용 폴더다.
- ③ 경로와 컴포넌트를 연결하는 라우터 설정 파일이 들어 있는 폴더다.
- ④ 빌드할 때 그대로 복사되는 정적 파일을 두는 폴더다.

---

### 8. `createWebHistory`에 대한 설명으로 **옳은** 것은?

- ① 주소에 항상 `#`이 붙어 `/#/about` 형태가 된다.
- ② `#` 없는 주소를 쓰며, 배포 서버에선 새로고침 시 404가 날 수 있다.
- ③ Vite 개발 서버에서는 동작하지 않고 배포 서버에서만 동작한다.
- ④ 서버 설정과 관계없이 어떤 환경에서도 새로고침이 항상 안전하다.

---

### 9. Lazy Loading Routes에 대한 설명으로 **옳은** 것은?

- ① 해당 경로에 처음 방문할 때 그 컴포넌트 파일을 내려받는다.
- ② 앱을 처음 열 때 모든 페이지의 코드를 한꺼번에 내려받는다.
- ③ 한 번 방문한 페이지도 다시 들어갈 때마다 파일을 새로 내려받는다.
- ④ 일반 import보다 첫 화면에서 받아야 하는 파일이 더 무거워진다.

---

### 10. 경로(path) 대신 이름(name)으로 라우트를 연결하는 Named Routes의 장점은?

- ① 라우터가 경로를 미리 계산해 두어 페이지 전환 성능이 향상된다.
- ② 이름으로 연결하면 첫 화면의 초기 로딩 속도가 빨라진다.
- ③ 경로가 바뀌어도 링크를 고칠 필요가 없어 유지보수가 쉽다.
- ④ RouterView 없이도 컴포넌트를 화면에 표시할 수 있다.

---

### 11. Named Route로 이동하는 RouterLink 코드로 **옳은** 것은?

- ① `<RouterLink to="{ name: 'home' }">Home</RouterLink>`
- ② `<RouterLink :to="{ name: 'home' }">Home</RouterLink>`
- ③ `<RouterLink name="home">Home</RouterLink>`
- ④ `<RouterLink @to="home">Home</RouterLink>`

---

### 12. 동적 경로 매칭에서 URL의 일부를 매개변수로 표시하는 기호는?

- ① `@`
- ② `:`
- ③ `$`
- ④ `#`

---

### 13. 라우트가 `path: '/user/:id', name: 'user'`일 때 이동 링크로 **옳은** 것은? (`userId = ref(1)`)

- ① `<RouterLink :to="{ name: 'user', query: { id: userId } }">`
- ② `<RouterLink :to="{ name: 'user', params: { userId: userId } }">`
- ③ `<RouterLink :to="{ name: 'user', params: { id: userId } }">`
- ④ `<RouterLink :to="{ name: 'user', id: userId }">`

---

### 14. UserView 템플릿에서 현재 URL의 id를 출력하는 코드는?

- ① `{{ $router.params.id }}`
- ② `{{ $route.params.id }}`
- ③ `{{ route.id }}`
- ④ `{{ params.id }}`

---

### 15. 컴포넌트의 **스크립트**에서 현재 라우트의 파라미터 값을 얻을 때 쓰는 함수는?

- ① `useRoute()`
- ② `useRouter()`
- ③ `defineProps()`
- ④ `ref()`

---

### 16. 라우터 설정에서 중첩된 라우트를 정의하는 속성은?

- ① `children`
- ② `nested`
- ③ `routes`
- ④ `components`

---

### 17. 중첩 라우팅(Nested Routes)에 대한 설명으로 **옳지 않은** 것은?

- ① 컴포넌트 부모-자식 관계가 아니라 URL의 중첩 관계를 표현하는 관점으로 본다.
- ② 부모 레이아웃은 유지하고 일부 영역만 바꾸는 대시보드형 UI에 유용하다.
- ③ 부모 라우트의 파라미터(`:id`)는 자식 컴포넌트에서도 바로 접근할 수 있다.
- ④ 자식 path는 `'/profile'`처럼 `/`로 시작해야 부모 경로 뒤에 붙는다.

---

### 18. JavaScript 코드로 페이지를 이동할 때 라우터 인스턴스를 얻는 함수는?

- ① `useRoute()`
- ② `navigateTo()`
- ③ `goPage()`
- ④ `useRouter()`

---

### 19. 뒤로 가기 기록을 남기지 않고(현재 기록을 교체하며) 이동하는 메서드는?

- ① `router.replace()`
- ② `router.push()`
- ③ `router.go()`
- ④ `router.back()`

---

### 20. 특정 URL로 이동하기 전후에 실행되어 이동을 허용·취소하거나 다른 곳으로 redirect하는 기능은?

- ① 라우트 필터
- ② 접근 제어 목록
- ③ 내비게이션 가드
- ④ URL 방화벽

---

## 함정 문제 (21~30)

### 21. `/` → `/user/1`로 이동한 뒤 `router.replace({ name: 'home' })`로 홈으로 갔다. 여기서 뒤로 가기를 누르면?

- ① `/user/1`로 돌아간다.
- ② `/home`에 그대로 머문다.
- ③ `/`로 돌아간다.
- ④ 기록이 없어 에러가 난다.

---

### 22. `useRoute()`와 `useRouter()`의 비교로 **옳은** 것은?

- ① `useRoute()`가 반환한 객체로 `push()`를 호출해 페이지를 이동한다.
- ② useRoute는 현재 경로 정보 읽기, useRouter는 이동·제어용이다.
- ③ 이름만 다를 뿐 같은 객체를 반환하므로 어느 쪽을 써도 된다.
- ④ `useRouter()`로 params를 읽고 `useRoute()`로 replace를 호출한다.

---

### 23. UserView에서 `/user/1` → `/user/100`으로 이동했을 때 `{{ userId }}`에 보이는 값은?

```js
const route = useRoute()
const userId = ref(route.params.id)
```

- ① 100으로 자동 갱신된다.
- ② undefined가 된다.
- ③ 에러가 나며 렌더링이 멈춘다.
- ④ 1 그대로다.

---

### 24. 위 문제(`ref(route.params.id)`가 갱신되지 않음)의 해결책이 **아닌** 것은?

- ① `onBeforeRouteUpdate`에서 `userId.value = to.params.id`로 직접 갱신한다.
- ② 템플릿에서 `{{ route.params.id }}`를 직접 사용한다.
- ③ `const userId = computed(() => route.params.id)`로 만든다.
- ④ ref 대신 `let userId = route.params.id`로 일반 변수에 담는다.

---

### 25. 다음 전역 가드를 적용하면 어떻게 되는가?

```js
router.beforeEach((to, from) => {
  const isAuthenticated = false
  if (!isAuthenticated) {
    return { name: 'login' }
  }
})
```

- ① 모든 이동이 로그인 페이지로 한 번 이동한 뒤 정상 동작한다.
- ② 조건과 관계없이 모든 이동이 그대로 허용된다.
- ③ login으로 가는 이동도 막혀 반복되다 경고 후 중단된다.
- ④ 로그인 페이지 대신 home으로 redirect된다.

---

### 26. `beforeEach` 콜백의 반환값에 대한 설명으로 **옳은** 것은?

- ① 아무것도 반환하지 않으면 to의 경로로 그대로 이동한다.
- ② `false`를 반환하면 내비게이션이 확정되어 to로 이동한다.
- ③ `{ name: 'about' }`처럼 route 위치를 반환하면 무시된다.
- ④ 이동을 허용하려면 반드시 `true`를 반환해야 한다.

---

### 27. `afterEach` 가드에 대한 설명으로 **옳은** 것은?

- ① 이동 확정 직후 호출되어 로깅·제목 변경 같은 후처리에 쓴다.
- ② 이동 직전에 호출되며 `return false`로 이동을 취소할 수 있다.
- ③ 특정 route에 진입할 때만 실행되도록 routes 안에 작성한다.
- ④ 컴포넌트를 떠나기 전에 확인 창을 띄우는 데 쓴다.

---

### 28. Per-route Guard인 `beforeEnter`에 대한 설명으로 **옳지 않은** 것은?

- ① index.js의 각 routes 객체 안에 작성한다.
- ② 특정 route에 진입할 때만 실행된다.
- ③ 다른 URL에서 탐색해 들어올 때 실행된다.
- ④ `/user/1` → `/user/2`처럼 params만 바뀌어도 매번 실행된다.

---

### 29. `/user/1`(UserView)에서 `/login`으로 이동할 때 가드가 실행되는 순서는?

- ① beforeEach → beforeEnter → onBeforeRouteLeave → beforeResolve → afterEach
- ② onBeforeRouteLeave → beforeEach → beforeEnter → beforeResolve → afterEach
- ③ beforeEnter → beforeEach → beforeResolve → onBeforeRouteLeave → afterEach
- ④ afterEach → beforeResolve → beforeEnter → beforeEach → onBeforeRouteLeave

---

### 30. 중첩 Named Routes에서 공식적으로 권장하는 이름 지정 방법은?

- ① 부모 라우트(`/user/:id`)에만 이름을 주고 자식에는 주지 않는다.
- ② 부모와 빈 경로 자식에 같은 이름 `'user'`를 함께 준다.
- ③ 이름은 자식에게만 주고, 빈 경로 자식에 `'user'`를 준다.
- ④ 중첩 라우트에서는 name을 쓰지 말고 path로만 이동한다.

---

## 정답 및 해설

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| ④ | ③ | ④ | ③ | ④ | ① | ② | ② | ① | ③ |

| 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|
| ② | ② | ③ | ② | ① | ① | ④ | ④ | ① | ③ |

| 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 |
|---|---|---|---|---|---|---|---|---|---|
| ③ | ② | ④ | ④ | ③ | ① | ① | ④ | ② | ③ |

- **1. ④** 라우팅은 접속한 URL에 맞는 페이지(컴포넌트)로 연결해 주는 과정이다. `/home`은 Home 컴포넌트, `/about`은 About 컴포넌트처럼.
- **2. ③** CSR에서는 클라이언트 JS가 필요한 데이터를 동적으로 가져와 화면을 바꾼다. ①②는 SSR에서의 라우팅(서버가 수행) 설명.
- **3. ④** SPA는 URL이 1개라 상태를 알 수 없는 것이 문제다. 그래서 페이지는 1개지만 주소에 따라 여러 컴포넌트를 렌더링해 여러 페이지처럼 보이게 한다.
- **4. ③** RouterLink는 `<a>` 태그로 렌더링되지만 페이지를 다시 로드하지 않는다. 비유: RouterLink는 리모컨 채널 버튼.
- **5. ④** RouterView는 현재 경로와 일치하는 컴포넌트를 표시하는 자리 표시자다(TV 화면). 원하는 곳에 배치해 레이아웃을 구성할 수 있다.
- **6. ①** `import router from './router'` 후 `app.use(router)`로 라우터 플러그인을 등록한다. 함께 router/index.js와 views 폴더가 생긴다.
- **7. ②** 기존 components와 기능상 차이는 없고 단순 분류다. 일반 컴포넌트와 구분하려고 이름을 View로 끝나게(HomeView) 짓는 것을 권장한다.
- **8. ②** HTML5 History API를 써서 `/about`처럼 깔끔한 주소를 만든다. 배포 시에는 서버가 모든 경로를 index.html로 보내도록 설정해야 한다.
- **9. ①** `component: () => import('../views/AboutView.vue')`처럼 쓰면 빌드 시 별도 파일로 분리된다. 첫 화면이 가벼워지고, 이후 방문에는 다시 받지 않는다.
- **10. ③** path를 하드 코딩하면 경로가 바뀔 때 사용한 모든 파일을 고쳐야 한다. 이름을 쓰면 오타도 방지된다.
- **11. ②** 객체를 넘기려면 v-bind(`:`)가 필요하다. ①은 `{ name: 'home' }`이라는 문자열이 그대로 경로가 된다.
- **12. ②** `path: '/user/:id'`처럼 콜론으로 매개변수를 표기한다. `/user/1`, `/user/2` 같은 URL을 하나의 라우트로 처리한다.
- **13. ③** 매개변수는 params 객체로 전달하고, key 이름은 라우트에 지정한 매개변수 이름(`id`)과 같아야 한다. query는 `?id=1` 형태.
- **14. ②** 경로가 일치하면 매개변수는 `$route.params`로 참조한다. `$router`는 라우터 인스턴스(이동용)다.
- **15. ①** `const route = useRoute()` 후 `route.params.id`. 템플릿에서 `$route`를 쓰는 것과 같다. setup(또는 script setup) 최상단에서만 호출한다.
- **16. ①** 부모 라우트 객체의 children 배열 안에 자식 라우트를 정의한다. 자식 컴포넌트는 부모 컴포넌트의 `<RouterView>` 안에 렌더링된다.
- **17. ④** 자식 라우트의 path는 `/` 없이(`'profile'`) 써야 부모 경로 뒤에 자동으로 연결되어 `/user/1/profile`이 된다.
- **18. ④** `const router = useRouter()` 후 `router.push({ name: 'home' })`. RouterLink를 클릭하는 것은 내부적으로 router.push()를 호출하는 것과 같다.
- **19. ①** push는 history stack에 새 항목을 쌓고, replace는 현재 항목을 교체한다. 선언적 표현은 `<RouterLink :to="..." replace>`.
- **20. ③** 내비게이션 가드는 주로 로그인하지 않은 사용자가 마이페이지에 들어가는 것을 막고 로그인 페이지로 보내는 데 쓴다.
- **21. ③** replace는 `/user/1` 자리를 `/home`으로 교체한다. 그래서 그 이전 페이지 `/`로 간다. push였다면 `/user/1`로 돌아간다.
- **22. ②** route 객체는 읽기 전용·반응형으로 params, query, name을 담는다. router 객체는 push·replace, 가드 등록 같은 제어를 맡는다.
- **23. ④** 같은 라우트 안의 이동은 컴포넌트를 재사용해 setup이 다시 실행되지 않는다. ref에는 처음 값만 복사되어 연결이 끊겨 있다.
- **24. ④** 일반 변수도 처음 값을 복사할 뿐이다. route 객체는 반응형이므로 직접 쓰거나 computed로 연결하거나, 가드로 직접 갱신한다.
- **25. ③** `to.name !== 'login'` 조건이 있어야 login으로 가는 이동은 통과시킬 수 있다. 없으면 무한 redirect가 된다.
- **26. ①** `false` = 이동 취소(URL이 바뀌었다면 from으로 재설정), route 위치 = 그곳으로 redirect, 반환 없음 = to로 이동.
- **27. ①** afterEach는 이미 이동이 확정된 뒤라 중단·변경할 수 없다. `document.title` 변경, 이동 기록 로깅 등에 적합하다.
- **28. ④** 매개변수나 쿼리만 바뀔 때는 beforeEnter가 실행되지 않는다. 같은 route에서 params만 바뀌면 onBeforeRouteUpdate가 실행된다.
- **29. ②** 떠나는 컴포넌트 가드 → 전역 → 들어갈 route → 확정 직전 → 확정 후 → 화면 갱신. 앞의 4개까지는 취소나 redirect를 할 수 있다.
- **30. ③** 부모에 이름을 두면 그 이름으로 이동할 때 빈 경로(`''`) 자식이 렌더링되지 않는다(콘솔 경고). 하위 경로에만 이름을 두면 `/user/:id`로 갈 때 바로 자식이 보인다.
