# 10. 16기_파이썬_1209_오후_Vue_with_DRF_03_Auth_with_Vue_Custom_User  (정밀 검토판)

> 검토 범위: 전체 87쪽 중 1~87쪽을 모두 넘겨 가며 확인함. 쪽수는 뷰어의 "n / 87" 번호 기준(슬라이드 하단 인쇄 번호와 일치). 79쪽(정답·해설)은 scale 1로 다시 읽음.
> 이 교재는 **SFC/Vite 프로젝트 + Composition API(`<script setup>`) + Pinia + axios** 환경이므로 예제도 `import ... from 'vue'` 방식을 사용한다(CDN 방식 아님).

## 한 줄 요약
DRF(dj-rest-auth)가 발급하는 **Token 인증**을 Vue에서 완성한다. 회원가입/로그인 폼 -> Pinia `accountStore`(`signUp`, `logIn`, `logOut`, `token`, `isLogin`) -> 요청마다 `Authorization: Token <key>` 헤더 -> `router.beforeEach` 가드로 접근 제어. 이어서 User 모델에 `age` 필드를 추가하고 `CustomRegisterSerializer` + `REST_AUTH` 설정으로 회원가입에 반영한다.

## 전체 흐름 (쪽 순서)
| 쪽 | 내용 |
|---|---|
| 1 | 표지 (Vue with DRF 03 "Auth with Vue & Custom User") |
| 2~3 | 목차 |
| 4~5 | 학습 시작(401 문제), 학습 목표 7개 |
| 6 | 섹션: 인증 with Vue |
| 7~10 | 사전 준비, 시작하기 전에(1/2, 2/2), 오늘 만든 인증 흐름 다이어그램 |
| 11~20 | 섹션: 회원가입 / 회원가입 로직 구현 1/9~9/9 |
| 21~30 | 섹션: 로그인 / 로그인 로직 구현 1/9~9/9 |
| 31~37 | 섹션: 요청과 토큰 / 토큰 저장 로직 1/3~3/3, 토큰이 필요한 요청, 목록 조회·생성 with token |
| 38~44 | 섹션: 인증 여부 확인 / isLogin(computed), beforeEach 가드 |
| 45~54 | 섹션: User Customize / User Model 필드 추가, Vue 회원가입 수정, 가입 결과(age 누락), RegisterSerializer |
| 55~59 | 섹션: Customize RegisterSerializer / CustomRegisterSerializer, save 오버라이드, settings REST_AUTH, 결과 확인 |
| 60 | 섹션: 참고 |
| 61~63 | 섹션: 로그아웃 / 로그아웃 구현 1/2, 2/2 |
| 64~66 | 섹션: 기타 기능 구현 / 회원가입 후 자동 로그인 |
| 67~70 | 섹션: 환경 변수 / Vite 환경 변수, 노출 범위 |
| 71~72 | 섹션: Vue 참고 자료 / Awesome Vue.js, Vuetify |
| 73~74 | 섹션: 설치한 라이브러리 정리 |
| 75 | 실습 목록 |
| 76~79 | 확인 문제 10개와 정답·해설 |
| 80~86 | 활동 정리 (핵심 키워드, 요약 1/3~3/3, 접근 제어, User 커스터마이징, 학습 시작 재확인) |
| 87 | 마무리("감사합니다") |

## 핵심 개념 (쪽수 포함)

### A. 학습 시작·목표 (4~5쪽)
- **학습 시작(4):** 지난 시간 DRF에 권한 설정을 추가하자 게시글 조회가 **401 Unauthorized**로 막힘 -> 어떻게 해결? 인증 과정에서 Vue의 역할: ① Vue에서 로그인을 요청해 DRF로부터 **토큰**을 받는다 ② 이 토큰을 **Pinia에 저장**한 뒤, 모든 게시글 조회 요청에 토큰을 포함해 보낸다. 이 과정을 구현해 401을 해결하고 완전한 인증 시스템을 구축.
- **학습 목표(5):** ① DRF에 로그인 요청 후 Pinia store에 인증 토큰 저장 ② store의 토큰을 Authorization 헤더에 담아 요청 ③ store의 토큰 유무에 따라 `computed`로 로그인 상태 관리 ④ Navigation Guard로 인증 여부에 따라 접근 제어 ⑤ dj-rest-auth의 회원가입 Serializer 커스터마이징 ⑥ Vue에서 회원가입 form을 만들고 DRF 서버로 전송 ⑦ 로그아웃 요청 후 store의 토큰 정보 삭제.

### B. 사전 준비와 전체 흐름 (7~10쪽)
- **사전 준비(7):** DB 초기화(이전 수업 DB가 있으면 `db.sqlite3` 삭제) -> migration 재진행 -> 관리자 계정 생성 -> 관리자 페이지(`/admin`)에서 **게시글 1개 이상 작성**(기존 fixtures는 user 정보가 없어 사용 불가). **주의:** 게시글이 0개면 목록 조회 결과가 404(`get_list_or_404`)라서, 401이 해결됐는지 확인할 수 없으므로 게시글을 미리 만들어 둔다.
- **시작하기 전에(8~9):** 정상 작동하던 게시글 전체 조회가 안 됨. 콘솔에 `GET http://127.0.0.1:8000/api/v1/articles/ 401 (Unauthorized)`, `AxiosError: Request failed with status code 401`. 인증에 필요한 수단(token)을 보내지 않아서. 이번 시간 목표 = 회원가입/로그인에서 token을 발급받아 store에 저장하고, 인증이 필요한 요청마다 token을 함께 보내 401이 해결되고 게시글이 정상 출력되는 것을 확인.
- **오늘 만든 인증 흐름(10, 다이어그램):** 로그인으로 받은 key를 Pinia에 저장 -> 요청마다 헤더에 담아 보냄 -> 페이지 이동은 가드의 `isLogin`으로 검사.
  - 브라우저(Vue): 회원가입·로그인 화면(`SignUpView`/`LogInView`) -> `accountStore.signUp/logIn` / `accountStore`(Pinia): `token`(로그인 key), `isLogin`(token이 있으면 true), Local Storage에 저장(persist) / 게시글 화면: `getArticles`, `createArticle`이 store의 token을 헤더에 실음 / Router `beforeEach`: `isLogin` 검사.
  - Django(DRF): dj-rest-auth `accounts/signup/`, `accounts/login/`, `accounts/logout/` / DB `authtoken_token`(사용자별 토큰) / 게시글 API `api/v1/articles/`(`isAuthenticated`로 토큰 사용자 확인).
  - 순서(번호는 다이어그램 화살표 번호): ① 회원가입·로그인 요청 ② 응답 `{ key: '...' }` ③ 응답 key를 token에 저장(accountStore) ④ 요청 + `Token <key>` ⑤ 200~201 (무효하면 401) ⑥ (빨간 화살표) 로그아웃 + Authorization -> 서버 토큰 삭제 · store의 token = null.
  - Router beforeEach 박스(점선, 왼쪽): 페이지 이동마다 `isLogin` 검사 / 로그인 X => 로그인 페이지로 / 로그인 O => 회원가입·로그인 페이지 막기. 게시글 화면 박스: `getArticles · createArticle`, store의 token을 꺼내 요청 headers에 담기. accountStore 박스의 Local Storage: "새로고침해도 token 유지(persist)". DB 박스: `authtoken_token` 사용자별 토큰 보관. 게시글 API 박스: `api/v1/articles/`, `isAuthenticated`로 토큰 사용자 확인. (10쪽 재확인 완료)

### C. 회원가입 구현 (11~20쪽)
- **1/9 라우터(12):** `router/index.js`의 SignUpView 관련 주석 해제.
  ```js
  import SignUpView from '@/views/SignUpView.vue'
  // routes: [ ..., { path: '/signup', name: 'SignUpView', component: SignUpView } ]
  ```
- **2/9 App.vue(13):** `<RouterLink :to="{ name: 'SignUpView' }">SignUpPage</RouterLink>` 를 nav에 추가(ArticleView 링크 옆, `|` 구분).
- **3/9 form 확인(14):** `views/SignUpView.vue` — `<h1>SignUp Page</h1>`, `<form>` 안에 username(text, id=username), password1(password), password2(label은 "password confirmation:"), `<input type="submit" value="signup">`.
- **4/9 v-model + ref(15):** 각 input에 `v-model.trim="username"` / `"password1"` / `"password2"`. 스크립트: `import { ref } from 'vue'`, `const username = ref(null)`, `password1`, `password2` 도 동일.
- **5/9 화면 확인(16):** `http://localhost:5173/signup`.
- **6/9 store 뼈대(17):** signUp 함수가 할 일 = ① 사용자 입력 데이터를 받아 ② 서버로 회원가입 요청을 보냄.
  ```js
  // stores/accounts.js
  export const useAccountStore = defineStore('account', () => {
    const API_URL = 'http://127.0.0.1:8000'
    const signUp = function () { }
    return { signUp }
  }, { persist: true })
  ```
  주석: `API_URL`은 요청을 보낼 Django 서버 주소(articles store와 같은 값).
- **7/9 컴포넌트에서 호출(18):**
  ```js
  // views/SignUpView.vue
  import { useAccountStore } from '@/stores/accounts'
  const accountStore = useAccountStore()
  const signUp = function () {
    const payload = {
      username: username.value,
      password1: password1.value,
      password2: password2.value
    }
    accountStore.signUp(payload)
  }
  ```
  ```html
  <form @submit.prevent="signUp"> ... </form>
  ```
- **8/9 실제 요청(19):**
  ```js
  // stores/accounts.js
  const signUp = function (payload) {
    const username = payload.username
    const password1 = payload.password1
    const password2 = payload.password2
    // const { username, password1, password2 } = payload
    axios({
      method: 'post',
      url: `${API_URL}/accounts/signup/`,
      data: { username, password1, password2 }
    })
      .then(res => { console.log('회원가입이 완료되었습니다.') })
      .catch(err => console.log(err))
  }
  ```
- **9/9 테스트(20):** 가입 후 콘솔에 "회원가입이 완료되었습니다."(accounts.js:24), Django DB의 `accounts_user` 테이블에 `admin` 외에 `test1` 행 추가(password는 해시로 저장).

### D. 로그인 구현 (21~30쪽)
- **1/9 라우터(22):** `import LogInView from '@/views/LogInView.vue'`, `{ path: '/login', name: 'LogInView', component: LogInView }`.
- **2/9 App.vue(23):** `<RouterLink :to="{ name: 'LogInView' }">LogInPage</RouterLink> ` (Articles | SignUpPage | LogInPage).
- **3/9 form(24):** `LogInView.vue` — `<h1>LogIn Page</h1>`, username(text id=username), password(password id=password), `<input type="submit" value="LogIn">`.
- **4/9(25):** `v-model.trim="username"`, `v-model.trim="password"`, `const username = ref(null)`, `const password = ref(null)`.
- **5/9(26):** `http://localhost:5173/login` 화면 확인.
- **6/9(27):** logIn 함수가 할 일 = ① 사용자 입력 데이터를 받아 ② 서버로 로그인 요청 및 응답 받은 **토큰 저장**. store: `const logIn = function () { }`, `return { signUp, logIn }`.
- **7/9(28):**
  ```js
  // views/LogInView.vue
  import { useAccountStore } from '@/stores/accounts.js'
  const accountStore = useAccountStore()
  const logIn = function () {
    const payload = { username: username.value, password: password.value }
    accountStore.logIn(payload)
  }
  ```
  `<form @submit.prevent="logIn">`
- **8/9(29):** store의 logIn.
  ```js
  const logIn = function (payload) {
    const username = payload.username
    const password = payload.password
    axios({
      method: 'post',
      url: `${API_URL}/accounts/login/`,
      data: { username, password }
    })
      .then(res => {
        console.log('로그인이 완료되었습니다.')
        console.log(res.data)
      })
      .catch(err => console.log(err))
  }
  ```
- **9/9(30):** 응답 객체 안에 Django가 발급한 **Token(`{ key: '...' }`)** 이 함께 옴(콘솔에 "로그인이 완료되었습니다." + `{key: 'ac2362...'}`). 이제 Token을 **store에 저장**하여 인증이 필요한 요청마다 함께 보내야 함.

### E. 요청과 토큰 (31~37쪽)
- **토큰 저장 로직 1/3(32):** 반응형 변수 `token` 선언 및 저장.
  ```js
  const token = ref(null)
  const logIn = function (payload) {
    ...
      .then(res => { token.value = res.data.key })
      .catch(err => console.log(err))
  }
  return { signUp, logIn, token }   // { persist: true }
  ```
- **2/3(33):** 다시 로그인 후 Vue devtools(Pinia 탭)에서 `account` store의 state에 `token`이 저장된 것을 확인.
- **3/3 자동 이동(34):** 로그인 성공 후 메인 페이지로 자동 이동.
  ```js
  import { useRouter } from 'vue-router'
  export const useAccountStore = defineStore('account', () => {
    const router = useRouter()
    const logIn = function (payload) {
      ...
        .then(res => {
          token.value = res.data.key
          router.push({ name: 'ArticleView' })
        })
    }
  })
  ```
  참고: **store 안에서도 `useRouter()` 사용 가능**(Pinia store가 앱 안에서 만들어지기 때문).
- **토큰이 필요한 요청(35):** ① 게시글 전체 목록 조회 ② 게시글 작성. 참고: 게시글 **상세 조회(`article_detail`)는 권한 설정이 없어(`AllowAny`) 토큰 없이도 조회됨** -> 토큰이 필요한지는 **Django view의 권한 설정이 결정**.
- **목록 조회 with token(36):** `stores/articles.js`에서 `import { useAccountStore } from './accounts'`, `const accountStore = useAccountStore()` 후 `getArticles`에 헤더 추가.
  ```js
  axios({
    method: 'get',
    url: `${API_URL}/api/v1/articles/`,
    headers: { Authorization: `Token ${accountStore.token}` }
  })
  ```
- **게시글 생성 with token(37):** `views/CreateView.vue`.
  ```js
  import { useAccountStore } from '@/stores/accounts'
  const accountStore = useAccountStore()
  const createArticle = function () {
    axios({
      method: 'post',
      url: `${store.API_URL}/api/v1/articles/`,
      data: { ... },
      headers: { Authorization: `Token ${accountStore.token}` }
    })
  }
  ```
  (오른쪽 캡처: nav `Articles | SignUpPage | LogInPage`, Article Page, `[CREATE]`, Article List에 글 1개(제목/내용입니다./`[DETAIL]`), Vue devtools Pinia 탭에 `article`, `account` 두 store, article state의 articles 배열에 생성한 글(id:1, title, content) 반영. 36쪽 오른쪽 캡처도 같은 화면(Articles | SignUpPage | LogInPage, Article Page, CREATE, Article List 1 / 제목 / 내용 / DETAIL).)
  - **import 경로 차이:** 36쪽 `stores/articles.js`는 `'./accounts'`, 37쪽 `CreateView.vue`는 `'@/stores/accounts'`. 37쪽 URL은 `${store.API_URL}/api/v1/articles/`(articles store의 API_URL 사용).

### F. 인증 여부 확인 (38~44쪽)
- **추가 기능(39):** ① 인증되지 않은 사용자는 메인 페이지 접근 제한 ② 인증된 사용자는 회원가입·로그인 페이지 접근 제한.
- **isLogin(40):** token 소유 여부로 로그인 상태를 나타낼 `isLogin` 변수를 `computed`로 작성(token 값이 변경될 때만 다시 계산). (말풍선) computed = 원본 데이터가 바뀔 때만 값을 알아서 다시 계산하는 ref.
  ```js
  import { ref, computed } from 'vue'
  const isLogin = computed(() => {
    return token.value ? true : false
  })
  return { signUp, logIn, token, isLogin }   // { persist: true }
  ```
  말풍선 원문 취지: "`computed` = 원본 데이터가 바뀔 때만, 값을 알아서 다시 계산하는 ref". 하단 주석 박스: "`isLogin`은 token이 '있는지'만 확인. 서버에서 무효가 된 토큰(DB 초기화 등)이어도 true -> 이때 요청은 401".
  참고: `isLogin`은 token이 **"있는지"만** 확인. 서버에서 무효가 된 토큰(DB 초기화 등)이어도 true -> 이때 요청은 401.
- **1. 인증 안 된 사용자 -> 메인 접근 제한 (41~42):** 전역 내비게이션 가드 `beforeEach`(모든 페이지 이동 직전에 수행)로 보호된 페이지로 이동하려는 비로그인 사용자를 로그인 페이지로 redirect.
  ```js
  // router/index.js
  import { useAccountStore } from '@/stores/accounts'
  const router = createRouter({ ... })
  router.beforeEach((to) => {
    const accountStore = useAccountStore()
    if (to.name === 'ArticleView' && !accountStore.isLogin) {
      window.alert('로그인이 필요합니다.')
      return { name: 'LogInView' }
    }
  })
  export default router
  ```
  - 42쪽(소제목 "1. 인증되지 않은 사용자는 메인 페이지 접근 제한 (2/2)", 불릿 "브라우저 local storage에서 token을 삭제 후 메인 페이지 접속 시도"): 브라우저 **Local Storage**(개발자도구 Application 탭, `http://localhost:5173`의 `account`, `article` 키; `account` 값 안에 token이 들어 있음)에서 token을 삭제하고 메인 접속을 시도하면 `localhost:5173 내용: 로그인이 필요합니다.` 알림창(확인 버튼). 41쪽 소제목은 "(1/2)", 보조 말풍선 "beforeEach = 모든 페이지 이동 직전에 수행", 불릿 "전역 내비게이션 가드 beforeEach를 활용하여, 인증되지 않은 사용자가 보호된 페이지(예: 메인 페이지)로 이동하려 할 때 로그인 페이지로 Redirect". (말풍선) local storage = 브라우저를 껐다 켜도 데이터가 사라지지 않는 저장 공간.
  - **TIP(42):** Local Storage는 같은 사이트의 JavaScript가 모두 읽을 수 있음 -> 다른 사람 PC에서는 반드시 로그아웃. 실제 서비스는 `HttpOnly` 쿠키 등 더 안전한 저장 방법도 함께 검토.
- **2. 인증된 사용자 -> 회원가입/로그인 접근 제한 (43~44):** 이미 인증된 사용자가 다른 주소로 가입·로그인 페이지로 이동하면 메인으로 이동시킴.
  ```js
  router.beforeEach((to) => {
    const accountStore = useAccountStore()
    if (to.name === 'ArticleView' && !accountStore.isLogin) {
      window.alert('로그인이 필요합니다.')
      return { name: 'LogInView' }
    }
    if ((to.name === 'SignUpView' || to.name === 'LogInView') && accountStore.isLogin) {
      window.alert('이미 로그인 되어 있습니다.')
      return { name: 'ArticleView' }
    }
  })
  ```
  - 43쪽 소제목 "2. 인증된 사용자는 회원가입과 로그인 페이지에 접근 제한 (1/2)", 불릿 "다른 주소에서 회원가입 또는 로그인 페이지로 이동 시 이미 인증 된 사용자라면 메인 페이지로 이동시키기"(두 번째 `if` 블록이 빨간 박스).
  - 44쪽(2/2, "로그인 후 회원가입, 로그인 페이지 접속 시도"): 로그인 후 nav의 SignUpPage/LogInPage 링크(빨간 박스) 클릭 시 `localhost:5173 내용: 이미 로그인 되어 있습니다.` 알림(LogIn Page 화면, username `test1`).
  - **TIP(44):** 가드는 `to.name`에 작성한 페이지만 검사 -> 로그인하지 않고 `/create`로 들어가면 페이지는 열리고 글 작성 시 401. 로그인이 필요한 페이지(CreateView 등)가 늘어나면 조건에 함께 추가.

### G. User Customize (45~59쪽)
- **개요(46):** dj-rest-auth를 활용한 회원가입 시 User Model을 Customize. **사전 준비:** DB 초기화 없이 진행 — `age`는 비워 둘 수 있는 필드(`null=True`)이므로 기존 DB에 `makemigrations`, `migrate`로 추가. (DB를 지우면 브라우저에 남은 token도 무효 -> 로그인 페이지에 들어갈 수 없는 상태가 됨.)
- **1. User Model 필드 추가 (48~49):** `PositiveIntegerField`(음수가 될 수 없는 숫자) 주석 해제.
  ```python
  # accounts/models.py
  from django.db import models
  from django.contrib.auth.models import AbstractUser

  class User(AbstractUser):
      pass
      age = models.PositiveIntegerField(null=True, blank=True)
  ```
  참고: 스켈레톤의 age 필드 주석만 해제(`pass`는 그대로 두어도 됨). 이후 `python manage.py makemigrations`(-> `accounts/migrations/0002_user_age.py`, "Add field age to user") 와 `python manage.py migrate`("Applying accounts.0002_user_age... OK") 실행, DB `accounts_user` 테이블에 `age` 컬럼 확인.
- **2. Vue 회원가입 수정 (50~51):** age 입력 input·변수·payload 수정. (말풍선) payload data = 헤더·메타데이터를 제외한 전송 목적이 되는 데이터.
  ```html
  <label for="age">age: </label>
  <input type="number" id="age" v-model.number="age"><br>
  ```
  ```js
  const age = ref(0)
  const signUp = function () {
    const payload = { ..., age: age.value }
    accountStore.signUp(payload)
  }
  // stores/accounts.js signUp
  const age = payload.age
  // const { username, password1, password2, age } = payload
  axios({ method: 'post', url: `${API_URL}/accounts/signup/`, data: { username, password1, password2, age } })
  ```
- **회원 가입 성공? (52~53):** 52쪽(1/2, "회원가입 요청 후, 응답 결과 확인"): username `test2`, age 17 입력, 콘솔 "회원가입이 완료되었습니다."(accounts.js:27). 53쪽(2/2, "요청 보낸 유저 명으로 잘 생성 되었으나, age 정보는 누락되었음"): DB 뷰어에서 admin·test1·test2 행의 age 열이 모두 NULL(test2 NULL 빨간 박스). 즉 가입은 성공하지만 **DB의 age가 NULL**(누락). 참고: **RegisterSerializer는 모르는 필드(age)를 에러 없이 버림** -> 저장하려면 Serializer에 age를 알려줘야 함(54쪽부터).
- **RegisterSerializer 확인(54):** dj-rest-auth 7.2.0의 `RegisterSerializer`에는 `username, email, password1, password2` 필드만 정의.
  ```python
  class RegisterSerializer(serializers.Serializer):
      username = serializers.CharField(
          max_length=get_username_max_length(),
          min_length=allauth_account_settings.USERNAME_MIN_LENGTH,
          required=_signup_field_required('username'),
      )
      email = serializers.EmailField(required=_signup_field_required('email'))
      password1 = serializers.CharField(write_only=True)
      password2 = serializers.CharField(write_only=True)
  ```
  (출처 표기: github.com/iMerica/dj-rest-auth/blob/7.2.0/dj_rest_auth/registration/serializers.py#L233)
- **Customize RegisterSerializer (55~58):**
  - **1/3(56):** `CustomRegisterSerializer` 주석 해제(`RegisterSerializer` 상속), `age` 필드 추가(필요하면 `first_name` 등 기본 제공 필드도 추가 가능).
    ```python
    # accounts/serializers.py
    from dj_rest_auth.registration.serializers import RegisterSerializer
    from rest_framework import serializers

    class CustomRegisterSerializer(RegisterSerializer):
        age = serializers.IntegerField(min_value=0)
    ```
    참고: `min_value=0` — 음수 age는 Serializer에서 **400**으로 거절(없으면 DB의 `PositiveIntegerField` 제약에서 막혀 **500** 에러).
  - **2/3(57):** `save` 함수를 **오버라이드**하여 기본 정보 저장 후 추가 필드(age)도 저장. 왼쪽에는 dj-rest-auth 원본 `save`(adapter로 user 생성·저장, 비밀번호 검증, `user.save()`, `custom_signup`, `setup_user_email` 후 `return user`, 출처 `.../7.2.0/dj_rest_auth/registration/serializers.py#L274`)가 참고로 실려 있음.
    ```python
    class CustomRegisterSerializer(RegisterSerializer):
        age = serializers.IntegerField(min_value=0)

        def save(self, request):
            user = super().save(request)
            user.age = self.validated_data.get('age')
            user.save()
            return user
    ```
    참고(파란 박스): dj-rest-auth의 save는 username, email, password만 저장 -> `super().save()`로 기본 저장을 마친 뒤 age를 넣고 다시 저장.
    왼쪽 원본 `save`(7.2.0, #L274, 57쪽 재확인):
    ```python
    def save(self, request):
        adapter = get_adapter()
        user = adapter.new_user(request)
        self.cleaned_data = self.get_cleaned_data()
        user = adapter.save_user(request, user, self, commit=False)
        if "password1" in self.cleaned_data:
            try:
                adapter.clean_password(self.cleaned_data['password1'], user=user)
            except DjangoValidationError as exc:
                raise serializers.ValidationError(
                    detail=serializers.as_serializer_error(exc)
                )
        user.save()
        self.custom_signup(request, user)
        setup_user_email(request, user, [])
        return user
    ```
  - **3/3(58):** dj-rest-auth가 이 Serializer를 쓰도록 `settings.py`에 설정(`REST_AUTH` 주석 해제).
    ```python
    # my_api/settings.py
    REST_AUTH = {
        'REGISTER_SERIALIZER': 'accounts.serializers.CustomRegisterSerializer',
    }
    ```
- **결과 확인(59, "회원 가입 요청 및 결과 확인"):** 이전과 달리 정상적으로 age 정보가 기입된 것을 확인(`test3`, age 20, 콘솔 "회원가입이 완료되었습니다."(accounts.js:27) -> DB `age` 열에 20, admin/test1/test2는 NULL 그대로).

### H. 참고 절 (60~74쪽)
- **로그아웃(62~63):** `logOut` 작성. 로그아웃도 **토큰을 헤더에 담아 보내야** 서버가 그 토큰을 삭제(헤더가 없으면 200 응답이 와도 DB에 토큰이 남음).
  ```js
  const logOut = function () {
    axios({
      method: 'post',
      url: `${API_URL}/accounts/logout/`,
      headers: { Authorization: `Token ${token.value}` }
    })
      .then(res => {
        token.value = null
        router.push({ name: 'LogInView' })
      })
      .catch(err => {
        // 이미 무효가 된 토큰(401)이어도 Vue의 로그아웃은 진행
        console.log(err)
        token.value = null
        router.push({ name: 'LogInView' })
      })
  }
  return { signUp, logIn, token, isLogin, logOut }   // { persist: true }
  ```
  참고: 이미 무효가 된 토큰(401)이어도 `catch`에서 token을 비우고 로그인 페이지로 이동 -> 로그아웃이 막히지 않음.
  - 63쪽 App.vue: `<form @submit.prevent="logOut"><input type="submit" value="Logout"></form>` (nav 안), 스크립트 `import { useAccountStore } from '@/stores/accounts'`, `const accountStore = useAccountStore()`, `const logOut = function () { accountStore.logOut() }`.
- **기타 기능: 회원가입 후 자동 로그인(64~66):** 64쪽 = 절 제목 슬라이드("기타 기능 구현"), 65쪽 = "자연스러운 흐름을 위한 기타 기능 구현 / 회원가입 성공 후 자동으로 로그인까지 진행하기"(문장만 있는 쪽), 66쪽 = 코드(제목 "회원가입 성공 후 자동으로 로그인까지 진행하기", `// stores/accounts.js`, `const signUp = function (payload) { ... .then(res => {...}) .catch(err => console.log(err)) }`, 빨간 박스가 `const password = password1` + `logIn({ username, password })`). signUp의 `.then`에서 로그인까지 이어 호출. (`logIn`은 `{ username, password }` 키 이름을 받으므로 `password1` 값을 `password`라는 이름으로 넘김.)
  ```js
  .then(res => {
    const password = password1
    logIn({ username, password })
  })
  .catch(err => console.log(err))
  ```
- **환경 변수(68~70):** 애플리케이션 설정·동작을 제어하는 변수. 개발/테스트/프로덕션에서 다르게 설정해야 하는 값이나 **민감한 정보(ex. API key)** 를 포함. 환경 변수로 설정을 관리하면 다양한 환경에서 일관된 동작을 유지하면서 필요에 따라 쉽게 변경할 수 있고, 보안 이슈를 피하며 여러 환경에 쉽게 대응.
  - **Vite에서(69):** `.env.local` 파일을 만들어 작성. **변수명은 반드시 `VITE_` 접두어**. 변수명과 값은 `=`로 연결(`VITE_API_URL=http://...`, 공백 없이 쓰는 것이 관례). 코드에서는 `const API_KEY = import.meta.env.VITE_TMDB_API_KEY`. (출처 표기 https://vite.dev/guide/env-and-mode.html). 69쪽 캡처: VS Code에서 프로젝트 루트(vue-project)에 `.env.local` 파일(node_modules, public, src와 같은 위치) 생성, 내용 `VITE_TMDB_API_KEY=eyJhbGciOiJ...`(키 값은 잘려 보임, 판독 불필요). 사용 코드 `const API_KEY = import.meta.env.VITE_TMDB_API_KEY`.
  - **참고(69):** `VITE_` 변수는 빌드된 JS에 그대로 들어가 브라우저에서 누구나 볼 수 있음 -> **공개돼도 되는 값만**(API 주소, 공개용 키). 비밀 키는 서버(Django)의 환경 변수로.
  - **노출 범위(70):** `VITE_` 변수만 클라이언트 코드에 포함 -> 빌드 결과에서 누구나 확인 가능. 다이어그램: `.env.local`(`VITE_API_URL=http://127.0.0.1:8000`, `SECRET_KEY=abc123`) -> `npm run dev / build` -> Vite(`VITE_`로 시작하는 변수만 `import.meta.env`에 넣음, `SECRET_KEY`는 제외) -> 브라우저(번들에 포함, 개발자도구로 누구나 확인 가능). 하단: VITE_ 변수 = "공개해도 되는 설정"(API 주소, 공개용 키), 비밀 키는 Django 서버의 환경 변수로 관리.
- **Vue 참고 자료(72):** Awesome Vue.js(Vue 관련 유용한 자료를 엄선해 아카이빙·관리하는 프로젝트; github.com/vuejs/awesome-vue, next.awesome-vue.js.org), Vuetify(Vue를 위한 UI 라이브러리, ex. Bootstrap; vuetifyjs.com/en/).
- **설치한 라이브러리 정리(74):**

| 라이브러리 | 설명 |
|---|---|
| `pinia-plugin-persistedstate` | Pinia의 상태를 브라우저 localStorage에 자동 저장해 주는 플러그인 |
| `axios` | Vue가 Django 서버와 데이터를 주고받기 위해 쓰는 HTTP 통신 라이브러리 |
| `djangorestframework` | Django로 REST API를 구축하기 위한 핵심 프레임워크 |
| `django-cors-headers` | CORS(교차 출처 리소스 공유) 헤더를 처리해 주는 라이브러리 |
| `dj-rest-auth` | Django 기본 인증 시스템 기반으로 로그인, 로그아웃, 비밀번호 변경 등을 API 엔드포인트로 제공 |
| `'dj-rest-auth[with-social]'` | 기본 dj-rest-auth 기능에 더해 API 구현에 필요한 django-allauth 라이브러리를 함께 설치 |

### I. 실습 목록 (75쪽, "인증 - Vue")
2783. Vue3와 DRF 연동하기 - 인증 시스템 1 / 2786. 개인 블로그 만들기 - 회원 가입 / 로그인 / 3115. TODO 애플리케이션 만들기 - 회원 가입 및 로그인 페이지 구현 / 3116. TODO 애플리케이션 만들기 - pinia를 활용한 인증 기능 수정

### J-1. 확인 문제 원문 (76~78쪽, 총 10문항)
**76쪽**
1. 로그인 성공 후, DRF가 보내준 토큰을 저장하는 곳은? a) 로컬 변수 b) Pinia store의 state c) 브라우저 쿠키 d) 컴포넌트 props
2. 인증이 필요한 요청 시, 토큰을 보내는 방법은? a) URL 파라미터에 포함 b) Axios 요청 data에 포함 c) Axios 요청 headers에 포함 d) Pinia getters에 포함
3. Pinia store에서 로그인 여부를 판단하는 가장 좋은 방법은? a) ref를 사용한 변수 b) computed를 사용한 속성 c) watch를 사용한 감시자 d) actions에 함수 작성
4. 로그인 여부에 따라 페이지 접근을 제어하는 기능은? a) Props와 Emit b) 라이프사이클 훅 c) 내비게이션 가드 d) v-if 디렉티브

**77쪽**
5. DRF User 모델에 새 필드를 추가한 후 해야 할 일은? a) npm install b) makemigrations & migrate c) collectstatic d) createsuperuser
6. 회원가입 시 추가된 필드를 처리하기 위해 수정하여야 할 것은? a) User 모델 b) dj-rest-auth의 RegisterSerializer c) settings.py의 AUTH_USER_MODEL d) urls.py의 회원가입 경로
7. Vite 프로젝트에서 환경 변수 이름에 필요한 접두사는? a) VUE_APP_ b) VITE_ c) APP_ d) ENV_
8. DRF가 커스텀 Serializer를 사용하게 하는 설정은? a) SERIALIZER_CLASSES b) CUSTOM_SERIALIZERS c) REST_FRAMEWORK d) REST_AUTH

**78쪽**
9. 로그아웃 시 Vue에서 가장 중요한 처리 로직은? a) Pinia store의 토큰을 null로 변경 b) DRF에 로그아웃 요청만 보내기 c) 브라우저 쿠키 삭제 d) 페이지를 새로고침
10. 회원가입 성공 후 바로 로그인 시키는 방법은? a) 회원가입 응답의 username을 저장한다. b) 로그인 페이지로 이동시킨다. c) 회원가입 액션에서 로그인 액션을 호출한다. d) localStorage에 직접 토큰을 저장한다.

### J-2. 정답과 해설 (79쪽)
정답 요약 줄: 1. b) 2. c) 3. b) 4. c) 5. b) 6. b) 7. b) 8. d) 9. a) 10. c)

| 번호 | 정답 | 해설 (교재 해설을 풀어 쓴 것) |
|---|---|---|
| 1 | b) Pinia store의 state | 여러 컴포넌트에서 공유하고 상태를 유지하기 위해 Pinia 중앙 저장소에 토큰을 저장 |
| 2 | c) Axios 요청 headers에 포함 | Authorization 헤더에 Token "key" 형식으로 토큰을 담아 서버에 전송해야 함 |
| 3 | b) computed를 사용한 속성 | 토큰의 존재 여부에 따라 로그인 상태를 계산하는 computed 속성을 만드는 것이 효율적 |
| 4 | c) 내비게이션 가드 | Vue Router의 beforeEach 같은 내비게이션 가드를 사용하여 페이지 접근 권한을 제어 |
| 5 | b) makemigrations & migrate | 모델의 변경 사항을 데이터베이스 스키마에 반영하기 위해 마이그레이션을 진행해야 함 |
| 6 | b) dj-rest-auth의 RegisterSerializer | 기본 RegisterSerializer를 상속받아, 추가된 필드를 처리하도록 커스터마이징해야 함 |
| 7 | b) VITE_ | Vite는 보안을 위해 VITE_ 접두사가 붙은 환경 변수만 클라이언트 측 코드에 노출 |
| 8 | d) REST_AUTH | settings.py의 REST_AUTH 딕셔너리에서 REGISTER_SERIALIZER를 지정 |
| 9 | a) Pinia store의 토큰을 null로 변경 | DRF 로그아웃 요청 후, 클라이언트의 로그인 상태를 관리하는 Pinia의 토큰을 반드시 제거해야 함 |
| 10 | c) 회원가입 액션에서 로그인 액션을 호출 | 회원가입 성공 후, 해당 정보로 로그인 액션을 호출하여 토큰을 발급받는 것이 일반적 |

### K. 활동 정리 (80~86쪽)
- **핵심 키워드(80):**

| 개념 | 설명 | 예시 |
|---|---|---|
| 토큰 인증 | 발급된 토큰으로 사용자를 인증 | `Authorization: Token <key>` |
| dj-rest-auth | DRF 인증 기능 제공 라이브러리 | 회원가입, 로그인 API 제공 |
| Pinia에 토큰 저장 | 로그인 성공 시 응답 토큰을 저장 | `token.value = res.data.key` |
| 인증된 요청 | 요청 헤더에 토큰을 포함하여 전송 | `headers: { Authorization }` |
| 내비게이션 가드 | 인증 여부에 따라 페이지 접근 제어 | `router.beforeEach((to, from) => {})` |
- **요약 DRF 인증과 Vue 연동 1/3(81):** DRF 서버의 토큰 기반 인증을 Vue 앱과 연동해 회원가입·로그인·로그아웃 구현. 회원가입 = Vue에서 폼 만들고 `v-model`로 입력 받기 -> 제출 시 Pinia `signUp` 액션 호출 -> `signUp`이 axios로 DRF 회원가입 API(`/accounts/signup/`)에 POST.
- **2/3(82) 로그인 및 토큰 관리:** 폼 + v-model -> Pinia `logIn` 액션 호출 -> axios로 `/accounts/login/`에 POST -> 성공하면 DRF가 응답으로 인증 토큰(Token)을 주고, Pinia state에 token을 저장해 로그인 상태 유지.
- **3/3(83) 인증된 요청 보내기:** 게시글 조회처럼 인증이 필요한 API를 요청할 때는 Pinia에 저장된 토큰을 axios 요청 헤더에 포함. 헤더 형식은 `headers: { 'Authorization': Token ${token} }` 와 같이 구성.
- **인증 여부에 따른 접근 제어(84):** 로그인 상태 확인 = Pinia store에서 token 존재 여부에 따라 true/false를 반환하는 computed 속성(`isLogin`)을 만들어 로그인 상태를 쉽게 확인. 내비게이션 가드 활용 = Vue Router의 전역 가드(`beforeEach`)로 접근 제어: 로그인이 필요한 페이지에 비로그인 사용자가 접근하면 로그인 페이지로 리다이렉트 / 로그인된 사용자가 회원가입이나 로그인 페이지에 접근하면 메인 페이지로 리다이렉트.
- **DRF User 모델 커스터마이징(85):** dj-rest-auth 기본 회원가입에 age 같은 추가 필드를 포함시키려고 Serializer를 커스터마이징. ① Django 모델 수정: `accounts/models.py`의 User 모델에 age 필드를 추가하고 makemigrations·migrate 실행 ② 커스텀 Serializer 생성: dj-rest-auth의 RegisterSerializer를 상속받는 `CustomRegisterSerializer`를 만들고 age 필드를 추가, `save` 메서드를 오버라이딩하여 age 데이터를 저장하도록 수정 ③ Django 설정: `settings.py`에서 dj-rest-auth가 이 커스텀 Serializer를 사용하도록 `REST_AUTH` 설정 추가 ④ Vue 폼 수정: Vue 회원가입 폼에도 age를 입력받는 `<input>` 필드를 추가.
- **학습 시작 질문 재확인(86, 코드 주석 원문 취지):** 코드 박스 1 주석 "1. 로그인 요청 후, 응답받은 토큰을 state에 저장합니다." / 코드 박스 2 주석 "2. 인증이 필요한 요청 시, 저장된 토큰을 헤더에 담아 보냅니다."(박스 2는 `method: 'get'`, `url: API_URL`). 본문 불릿: "인증 과정 중에서 프론트엔드(Vue)의 역할을 알아봤습니다." / "로그인을 통해 DRF로부터 토큰을 발급받아 Pinia에 저장했고, 이후 모든 요청 헤더에 토큰을 담아 보내면서 권한 문제를 해결했습니다." "지난 시간 401 오류... 어떻게 해결?" -> 인증 과정에서 Vue의 역할을 알아봤고, 로그인을 통해 DRF로부터 토큰을 발급받아 Pinia에 저장했으며 이후 모든 요청 헤더에 토큰을 담아 보내 권한 문제를 해결했다. 코드 두 칸:
  ```js
  // 1. 로그인 요청 후, 응답받은 토큰을 state에 저장합니다.
  export const useAccountStore = defineStore('account', () => {
    const token = ref(null)
    const logIn = function (payload) {
      ...
        .then(res => { token.value = res.data.key })
        .catch(err => console.log(err))
    }
    return { signUp, logIn, token }
  }, { persist: true })

  // 2. 인증이 필요한 요청 시, 저장된 토큰을 헤더에 담아 보냅니다.
  axios({
    method: 'get',
    url: API_URL,
    headers: { Authorization: `Token ${accountStore.token}` }
  })
  ```
- **87쪽:** "감사합니다" 마무리 슬라이드.

## 문법·API 표
| 이름 | 용도 | 교재 근거 / 주의점 |
|---|---|---|
| `POST {API_URL}/accounts/signup/` | 회원가입(data: username, password1, password2, [age]) | 19, 51쪽 |
| `POST {API_URL}/accounts/login/` | 로그인, 응답 `{ key }` | 29~30쪽 |
| `POST {API_URL}/accounts/logout/` | 로그아웃(헤더에 토큰 필수) | 62쪽 |
| `headers: { Authorization: \`Token ${token}\` }` | 인증 요청 헤더 | 36, 37, 62, 83쪽. `Token` 뒤 공백 한 칸 |
| `ref(null)` / `token.value = res.data.key` | 토큰 저장 | 32쪽 |
| `computed(() => token.value ? true : false)` | `isLogin` | 40쪽. 토큰이 "있는지"만 확인 |
| `useRouter()` in store + `router.push({ name })` | store에서 페이지 이동 | 34쪽 |
| `router.beforeEach((to) => {...})` | 전역 가드, 반환값 `{ name: '...' }`이 redirect | 41, 43쪽 |
| `defineStore(..., { persist: true })` | Pinia 상태를 localStorage에 저장 | 17쪽, 74쪽(pinia-plugin-persistedstate) |
| `models.PositiveIntegerField(null=True, blank=True)` | User의 age | 48쪽 |
| `class CustomRegisterSerializer(RegisterSerializer)` + `save()` override | age 저장 | 56~57쪽 |
| `REST_AUTH = { 'REGISTER_SERIALIZER': '...' }` | 커스텀 Serializer 지정 | 58쪽 |
| `VITE_` 접두어, `import.meta.env.VITE_*`, `.env.local` | Vite 환경 변수 | 69~70쪽 |

## 직접 만든 예제 (Vite + Composition API, 교재 방식과 동일)
```js
// stores/accounts.js  — 교재 구조 그대로, [보충]로 finally만 사용
import { ref, computed } from 'vue'
import { defineStore } from 'pinia'
import { useRouter } from 'vue-router'
import axios from 'axios'

export const useAccountStore = defineStore('account', () => {
  const API_URL = 'http://127.0.0.1:8000'
  const router = useRouter()
  const token = ref(null)
  const isLogin = computed(() => (token.value ? true : false))

  const logIn = function (payload) {
    const { username, password } = payload
    axios({ method: 'post', url: `${API_URL}/accounts/login/`, data: { username, password } })
      .then(res => {
        token.value = res.data.key
        router.push({ name: 'ArticleView' })
      })
      .catch(err => console.log(err))
  }

  const signUp = function (payload) {
    const { username, password1, password2, age } = payload
    axios({ method: 'post', url: `${API_URL}/accounts/signup/`, data: { username, password1, password2, age } })
      .then(() => logIn({ username, password: password1 }))   // 66쪽: 가입 후 자동 로그인
      .catch(err => console.log(err))
  }

  const logOut = function () {
    axios({ method: 'post', url: `${API_URL}/accounts/logout/`, headers: { Authorization: `Token ${token.value}` } })
      .catch(err => console.log(err))
      .finally(() => {            // [보충] 교재는 then/catch 양쪽에 같은 코드를 씀
        token.value = null
        router.push({ name: 'LogInView' })
      })
  }

  return { signUp, logIn, logOut, token, isLogin }
}, { persist: true })
```
```js
// router/index.js 가드
router.beforeEach((to) => {
  const accountStore = useAccountStore()
  if (to.name === 'ArticleView' && !accountStore.isLogin) {
    window.alert('로그인이 필요합니다.')
    return { name: 'LogInView' }
  }
  if ((to.name === 'SignUpView' || to.name === 'LogInView') && accountStore.isLogin) {
    window.alert('이미 로그인 되어 있습니다.')
    return { name: 'ArticleView' }
  }
})
```
```python
# accounts/serializers.py (교재와 동일 구조)
from dj_rest_auth.registration.serializers import RegisterSerializer
from rest_framework import serializers

class CustomRegisterSerializer(RegisterSerializer):
    age = serializers.IntegerField(min_value=0)

    def save(self, request):
        user = super().save(request)
        user.age = self.validated_data.get('age')
        user.save()
        return user
```

## 헷갈리기 쉬운 점
- **401 vs 404:** 게시글이 0개면 `get_list_or_404` 때문에 404가 나와 401 해결 여부를 확인할 수 없음(7쪽).
- **헤더 형식:** `Authorization: Token <key>` — `Bearer`가 아니라 `Token`(DRF TokenAuthentication). 요청 `data`나 URL 파라미터에 넣지 않음(확인 문제 2번).
- **`isLogin`의 한계:** 토큰이 "있는지"만 확인하므로 서버에서 무효가 된 토큰이어도 true -> 요청은 401(40쪽).
- **가드는 `to.name`에 쓴 페이지만 검사:** `/create`로 직접 들어가면 열림 -> 보호할 페이지를 조건에 추가(44쪽).
- **로그아웃 요청에도 토큰 헤더 필요:** 없으면 200이어도 DB 토큰이 남음. 401이어도 클라이언트 쪽 token 삭제·redirect는 진행(62쪽, 확인 문제 9번).
- **age가 NULL로 저장되는 이유:** RegisterSerializer가 모르는 필드를 에러 없이 버림. 모델 필드만 추가해선 부족, Serializer 확장 + `REST_AUTH` 설정 필요(53, 58쪽).
- **`min_value=0`:** 없으면 음수가 DB `PositiveIntegerField`에서 500 에러, 있으면 Serializer에서 400(56쪽).
- **`super().save(request)` 먼저:** 기본 저장(username/email/password)은 상위 클래스가 하고 그 뒤 age를 넣어 다시 save(57쪽).
- **store 안의 `useRouter()`:** Pinia store도 앱 안에서 만들어져 사용 가능(34쪽).
- **Local Storage 보안:** 같은 사이트 JS가 읽을 수 있음, 실서비스는 HttpOnly 쿠키 등 검토(42쪽).
- **`VITE_` 변수는 공개됨:** 비밀 키를 넣지 말 것(69~70쪽, 확인 문제 7번).
- **DB 초기화 여부:** 1단계(인증)는 DB 초기화, 2단계(User Customize)는 초기화 없이 migrate(7, 46쪽). 초기화하면 브라우저에 남은 token은 무효.
- **form submit:** 모든 폼에 `@submit.prevent`(새로고침 방지) 사용(18, 28, 63쪽).

## 이 노트의 한계 / 신뢰도
- 1~87쪽을 모두 넘겨 가며 읽었고(표지·절 제목 슬라이드 포함), 코드는 화면 판독 기준으로 옮김. 그림·화면 캡처(devtools, DB 뷰어)는 핵심 내용만 반영.
- 확인 문제 10개는 원문·보기·정답·해설을 모두 옮겼고, 79쪽은 확대해서 다시 읽음.
- 보강조사(2차): 기존 노트를 기준으로 10, 36, 37, 40, 56, 57, 61~66, 69, 70, 74, 76~79쪽을 scale 1~0.9로 다시 읽어 대조함. 기존 내용은 모두 맞았고, 10쪽 다이어그램(⑥ 로그아웃 화살표·가드 설명), 57쪽 원본 `save` 코드 전체, 36~37쪽 캡처 내용, 40쪽 말풍선, 69쪽 `.env.local` 캡처를 보강. 나머지 쪽은 1차 전수 판독 결과를 유지.
- 남은 판독 불완전: `.env.local` 캡처의 키 값 `eyJhbGciOiJ...`는 화면에서 잘려 있어 전체 값 확인 불가(학습상 불필요).
- 퀴즈 76~79쪽은 원문·보기·정답·해설을 재대조해 일치 확인.
- 보강조사(3차): 1~87쪽을 한 쪽씩 처음부터 끝까지 다시 열람해 기존 노트와 대조(76~79쪽 scale 1). 틀린 코드·용어는 발견되지 않았고, 42·43·44쪽(알림창 문구·소제목), 52·53·59쪽(DB 화면 결과), 65쪽(문장만 있는 쪽, 64는 절 제목), 86쪽(코드 주석·불릿)의 세부를 보강. 쪽 구분 정정: 64쪽 = 절 제목, 65쪽 = 소개, 66쪽 = 코드.
- `[보충]`: "직접 만든 예제"의 `finally` 사용은 교재에 없음.

## 읽은 쪽
- 1~87쪽 전부 (표지·절 제목 슬라이드 포함).
