# Vue 10단원 CBT — Vue with DRF 03 · Auth with Vue·Custom User (30문항)

> 출제 범위: [`../vue_10.md`](../vue_10.md) · 1~20번 기본, 21~30번 헷갈리기 쉬운 함정 문제
>
> 정답 위치는 문제를 쓰기 전에 시드 고정 난수로 먼저 정했다 — 기본(`20261220`) ①~④ 각 5개, 함정(`20261221`) 단원별 3·3·2·2개(10단원 합계 각 25개), 같은 번호 3연속 없음.

---

## 기본 문제 (1~20)

### 1. 로그인 성공 후 DRF가 보내 준 토큰을 저장하는 곳으로 수업에서 사용한 것은?

- ① 로그인 컴포넌트 안의 지역 변수
- ② 브라우저 쿠키
- ③ 자식 컴포넌트에 넘기는 props
- ④ Pinia store의 state

---

### 2. 인증이 필요한 요청을 보낼 때 토큰을 담는 위치는?

- ① Axios 요청의 headers
- ② 요청 URL의 쿼리 파라미터 부분
- ③ Axios 요청의 data(본문) 안의 token 키
- ④ Pinia getters에 넣어 두면 자동으로 함께 전송

---

### 3. 로그인 응답에서 토큰을 state에 저장하는 코드는? (`token = ref(null)`)

- ① `token.value = res.data`
- ② `token.value = res.data.key`
- ③ `token = res.key`
- ④ `token.value = res.headers.token`

---

### 4. Pinia store에서 로그인 여부를 판단하는 가장 좋은 방법은?

- ① `ref`로 만든 변수에 직접 true/false 저장
- ② `computed`로 만든 속성
- ③ `watch`로 token을 감시하는 감시자
- ④ actions에 판단 함수 작성

---

### 5. 로그인 여부에 따라 페이지 접근을 제어하는 기능은?

- ① 내비게이션 가드
- ② Props와 Emit
- ③ 라이프사이클 훅
- ④ v-if 디렉티브

---

### 6. Vue에서 회원가입을 요청하는 axios 설정으로 **옳은** 것은?

- ① `GET` `${API_URL}/accounts/signup/` + data `{ username, password1, password2 }`
- ② `POST` `${API_URL}/accounts/login/` + data `{ username, password1, password2 }`
- ③ `POST` `${API_URL}/accounts/signup/` + data `{ username, password1, password2 }`
- ④ `POST` `${API_URL}/api/v1/accounts/signup/` + data `{ username, password1, password2 }`

---

### 7. accountStore의 logIn에서 로그인 성공 후 메인 페이지로 이동하는 방법으로 **옳은** 것은?

- ① store 안에서는 router를 쓸 수 없어 반드시 컴포넌트에서 이동해야 한다.
- ② store에서 `useRouter()`로 얻은 router로 이동한다.
- ③ `window.location`에 경로 문자열을 대입해 새로고침하며 이동한다.
- ④ `useRoute().push({ name: 'ArticleView' })`를 호출한다.

---

### 8. getArticles에서 토큰을 함께 보내는 axios 설정으로 **옳은** 것은?

- ① `headers: { Authorization: accountStore.token }`
- ② ``params: { Authorization: `Token ${accountStore.token}` }``
- ③ ``headers: { Authorization: `Token ${accountStore.token}` }``
- ④ ``headers: { 'X-Auth-Token': `Token ${accountStore.token}` }``

---

### 9. 권한을 설정한 뒤에도 게시글 **상세 조회**는 토큰 없이 되는 이유는?

- ① Vue가 상세 페이지 요청에만 토큰을 자동으로 붙여 주기 때문에
- ② article_detail에 권한 설정이 없어(AllowAny) 그렇다.
- ③ GET 요청은 원래 인증 없이 항상 허용되기 때문에
- ④ 상세 데이터는 서버가 아니라 Local Storage에 저장된 값을 읽기 때문에

---

### 10. accountStore의 `isLogin`을 정의하는 코드로 알맞은 것은?

- ① `const isLogin = ref(token.value ? true : false)`
- ② `const isLogin = function () { return token.value ? true : false }`
- ③ `const isLogin = computed(() => token.value ? true : false)`
- ④ `watch(token, (v) => { isLogin = !!v })`

---

### 11. User 모델에 새 필드(age)를 추가한 뒤 해야 할 일은?

- ① `npm install`로 패키지 재설치
- ② `makemigrations`와 `migrate`
- ③ `collectstatic`으로 정적 파일 수집
- ④ `createsuperuser`로 관리자 다시 생성

---

### 12. 회원가입 때 추가된 필드(age)를 처리하려면 무엇을 커스터마이징해야 하는가?

- ① dj-rest-auth의 RegisterSerializer
- ② User 모델에 필드만 추가하면 회원가입 API에도 자동으로 반영된다
- ③ settings.py의 AUTH_USER_MODEL
- ④ urls.py의 회원가입 경로

---

### 13. Vite 프로젝트에서 클라이언트 코드에 노출할 환경 변수 이름의 접두사는?

- ① `VUE_APP_`
- ② `APP_`
- ③ `ENV_`
- ④ `VITE_`

---

### 14. dj-rest-auth가 회원가입에 커스텀 Serializer를 사용하도록 하는 settings.py 설정은?

- ① `SERIALIZER_CLASSES`
- ② `REST_FRAMEWORK`
- ③ `REST_AUTH`
- ④ `CUSTOM_SERIALIZERS`

---

### 15. 로그아웃할 때 Vue에서 가장 중요한 처리는?

- ① 페이지를 새로고침한다.
- ② 브라우저 쿠키를 모두 삭제한다.
- ③ Pinia store의 token을 null로 바꾼다.
- ④ DRF에 로그아웃 요청만 보내고 Vue 쪽 상태는 그대로 둔다.

---

### 16. 회원가입 성공 후 바로 로그인까지 시키는 방법은?

- ① signUp 액션의 `.then`에서 logIn 액션을 호출한다.
- ② 회원가입이 끝나면 로그인 페이지로 이동시켜 다시 입력하게 한다.
- ③ 회원가입 응답에 담긴 username만 store에 저장해 둔다.
- ④ localStorage에 임의의 토큰 문자열을 직접 넣어 둔다.

---

### 17. 브라우저 Local Storage에서 token을 지운 뒤 메인 페이지(ArticleView)에 접속하면?

- ① 목록이 정상적으로 보인다.
- ② 404 페이지가 나온다.
- ③ "이미 로그인 되어 있습니다." 알림 후 메인에 남는다.
- ④ "로그인이 필요합니다." 알림 후 로그인 페이지로 간다.

---

### 18. 로그인한 상태에서 nav의 LogInPage 링크를 누르면?

- ① 로그인 페이지가 그대로 열린다.
- ② 자동으로 로그아웃 처리된 뒤 로그인 페이지가 새로 열린다.
- ③ 토큰이 있어서 서버가 401을 응답한다.
- ④ "이미 로그인 되어 있습니다." 알림 후 메인으로 간다.

---

### 19. `accounts/models.py`의 User에 age를 추가하는 필드 정의로 교재와 같은 것은?

- ① `models.PositiveIntegerField(null=True, blank=True)`
- ② `models.IntegerField(min_value=0, required=False)`
- ③ `serializers.IntegerField(min_value=0)`
- ④ `models.CharField(max_length=3, null=True, blank=True)`

---

### 20. Vue 회원가입 폼에서 age를 숫자로 바인딩하는 코드로 교재와 같은 것은?

- ① `<input type="text" v-model.trim="age">`
- ② `<input type="number" v-model.lazy="age">`
- ③ `<input type="number" :value="age" @change="age">`
- ④ `<input type="number" v-model.number="age">`

---

## 함정 문제 (21~30)

### 21. `isLogin`에 대한 설명으로 **옳은** 것은?

- ① 서버에 요청해 토큰이 유효한지까지 확인한 결과다.
- ② 토큰이 만료되면 isLogin이 자동으로 false로 바뀐다.
- ③ 토큰이 "있는지"만 보므로 무효 토큰이어도 true다.
- ④ isLogin이 true면 모든 요청이 성공한다.

---

### 22. 가드가 `to.name === 'ArticleView'`만 검사할 때, 로그인하지 않고 주소창에 `/create`를 입력하면?

- ① 가드가 로그인 페이지로 redirect한다.
- ② 라우트가 없어 404 화면이 나온다.
- ③ Router가 CreateView 진입을 자동으로 막는다.
- ④ 페이지는 열리지만 글 작성 요청이 401이 된다.

---

### 23. 로그아웃 요청(`accounts/logout/`)에도 Authorization 헤더를 보내야 하는 이유는?

- ① 헤더가 있어야 서버가 그 토큰을 DB에서 지운다.
- ② CORS 설정 때문에 POST 요청에는 항상 헤더가 필요해서
- ③ 헤더가 없으면 dj-rest-auth가 회원 탈퇴로 처리해서
- ④ 로그아웃 응답으로 새 토큰을 발급받기 위해서

---

### 24. logOut의 `.catch`에서도 `token.value = null`과 `router.push`를 실행하는 이유는?

- ① 이미 무효인 토큰(401)이어도 Vue 로그아웃은 되게 하려고
- ② catch 블록은 then과 상관없이 항상 함께 실행되기 때문에
- ③ 에러가 나면 서버가 대신 토큰을 비워 주지 않기 때문에
- ④ catch에서 token을 비우지 않으면 axios가 요청을 반복하기 때문에

---

### 25. User 모델에 age를 추가하고 Vue 폼도 수정해 가입했는데 DB의 age가 NULL이다. 원인은?

- ① Vue가 age를 문자열로 보내서 서버가 무시했기 때문에
- ② makemigrations만 하고 migrate를 하지 않았기 때문에
- ③ 기본 RegisterSerializer가 모르는 필드를 에러 없이 버려서
- ④ PositiveIntegerField는 NULL만 저장할 수 있기 때문에

---

### 26. CustomRegisterSerializer의 save 오버라이드에 대한 설명으로 **옳은** 것은?

- ① `super().save()` 없이 age만 저장해도 username·password가 자동으로 저장된다.
- ② age 값은 `request.data`에서 직접 꺼내 검증 없이 저장한다.
- ③ age 필드만 선언하면 save를 고치지 않아도 자동으로 저장된다.
- ④ `super().save(request)` 후 age를 넣고 다시 save한다.

---

### 27. `age = serializers.IntegerField(min_value=0)`에서 `min_value=0`을 두는 이유는?

- ① 없어도 결과가 완전히 같으며 단순한 관례일 뿐이다.
- ② 음수를 Serializer에서 400으로 거절하려고
- ③ age를 회원가입 때 반드시 입력해야 하는 값으로 만들기 위해
- ④ age를 입력하지 않으면 기본값 0이 들어가게 하기 위해

---

### 28. Vite 환경 변수에 대한 설명으로 **옳은** 것은?

- ① `.env.local`에 적은 모든 변수가 브라우저 코드에 들어간다.
- ② `VITE_` 변수만 노출되며 빌드 결과에서 누구나 볼 수 있다.
- ③ `VITE_` 변수는 암호화되므로 비밀 키를 넣어도 안전하다.
- ④ 코드에서는 `process.env.VITE_API_URL`로 읽는다.

---

### 29. 가입 후 자동 로그인 코드에서 `const password = password1` 후 `logIn({ username, password })`로 넘기는 이유는?

- ① logIn이 `password`라는 키 이름으로 값을 받기 때문에
- ② password1은 서버에서 해시된 값이라 다시 써야 하기 때문에
- ③ password2와 비교해 일치할 때만 로그인하기 위해서
- ④ 로그인 API는 password1이라는 이름만 받기 때문에

---

### 30. 로그인한 상태에서 Django DB를 초기화했다. 브라우저에 남은 token은 어떻게 되는가?

- ① 서버가 자동으로 새 토큰을 발급해 교체해 준다.
- ② DB와 상관없이 여전히 유효하다.
- ③ 무효가 되지만 isLogin은 true라 요청이 401이 된다.
- ④ Local Storage의 token도 함께 자동으로 지워진다.

---

## 정답 및 해설

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| ④ | ① | ② | ② | ① | ③ | ② | ③ | ② | ③ |

| 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|
| ② | ① | ④ | ③ | ③ | ① | ④ | ④ | ① | ④ |

| 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 |
|---|---|---|---|---|---|---|---|---|---|
| ③ | ④ | ① | ① | ③ | ④ | ② | ② | ① | ③ |

- **1. ④** 여러 컴포넌트가 공유하고 상태를 유지해야 하므로 accountStore의 `token`(ref)에 저장한다. persist로 새로고침해도 유지된다.
- **2. ①** ``headers: { Authorization: `Token ${token}` }`` 형식으로 보낸다. 요청 data나 URL에 넣지 않는다.
- **3. ②** 로그인 응답 본문은 `{ key: '...' }` 형태라서 `res.data.key`를 저장한다.
- **4. ②** token 유무로 로그인 상태를 계산하는 computed(`isLogin`)가 효율적이다. token이 바뀔 때만 다시 계산된다.
- **5. ①** `router.beforeEach`로 페이지 이동 직전에 isLogin을 검사해 redirect한다.
- **6. ③** dj-rest-auth의 회원가입 엔드포인트는 `accounts/signup/`이고 POST로 보낸다. 로그인은 `accounts/login/`에 `{ username, password }`.
- **7. ②** Pinia store도 앱 안에서 만들어지기 때문에 store 안에서 useRouter()를 사용할 수 있다.
- **8. ③** 헤더 이름은 Authorization, 값은 `Token` + 공백 + key. ①은 "Token " 접두사가 없고, ②는 URL 쿼리로 들어간다.
- **9. ②** 토큰이 필요한지는 Django view의 권한 설정이 결정한다. 수업에서 토큰이 필요한 요청은 게시글 목록 조회와 게시글 작성.
- **10. ③** computed는 token이 바뀔 때마다 다시 계산된다. ①은 처음 값만 복사되어 로그인 후에도 갱신되지 않는다.
- **11. ②** 모델 변경을 DB 스키마에 반영해야 한다. age는 `null=True`라 DB 초기화 없이 기존 DB에 바로 추가할 수 있다.
- **12. ①** RegisterSerializer를 상속한 CustomRegisterSerializer에 age 필드를 추가하고 save를 오버라이드한다.
- **13. ④** `.env.local`에 `VITE_API_URL=...`처럼 쓰고 코드에서는 `import.meta.env.VITE_API_URL`로 읽는다.
- **14. ③** `REST_AUTH = { 'REGISTER_SERIALIZER': 'accounts.serializers.CustomRegisterSerializer' }`.
- **15. ③** 서버에 로그아웃을 요청한 뒤 클라이언트의 로그인 상태를 관리하는 token을 반드시 비워야 isLogin이 false가 된다.
- **16. ①** 가입 정보로 logIn을 호출해 토큰을 발급받는다. `const password = password1` 후 `logIn({ username, password })`.
- **17. ④** beforeEach 가드가 `to.name === 'ArticleView' && !accountStore.isLogin`이면 `{ name: 'LogInView' }`로 redirect한다.
- **18. ④** 가드의 두 번째 조건: SignUpView나 LogInView로 가는데 isLogin이 true면 ArticleView로 보낸다.
- **19. ①** PositiveIntegerField는 음수가 될 수 없는 숫자 필드다. 비워 둘 수 있게(null=True) 해서 DB 초기화 없이 migrate한다. ③은 Serializer에 쓰는 필드.
- **20. ④** `const age = ref(0)`과 함께 쓰고 payload에 `age: age.value`를 추가한다. store의 signUp data에도 age를 넣는다.
- **21. ③** DB 초기화 등으로 서버에서 무효가 된 토큰이어도 store에 남아 있으면 true이고, 이때 요청은 401이 된다.
- **22. ④** 가드는 to.name에 적은 페이지만 검사한다. 로그인이 필요한 페이지(CreateView 등)가 늘면 조건에 함께 추가한다.
- **23. ①** 헤더가 없으면 200 응답이 와도 DB에 토큰이 남는다. 토큰을 담아 보내야 서버가 그 토큰을 삭제한다.
- **24. ①** 서버에서 이미 무효가 된 토큰이라도 클라이언트 상태를 비우고 로그인 페이지로 보내 로그아웃이 막히지 않게 한다.
- **25. ③** dj-rest-auth의 RegisterSerializer에는 username, email, password1, password2만 있다. Serializer에 age를 알려 줘야 저장된다.
- **26. ④** 기본 save는 username, email, password만 저장한다. 그래서 기본 저장 뒤 `user.age = self.validated_data.get('age')`, `user.save()`.
- **27. ②** min_value가 없으면 음수가 DB의 PositiveIntegerField 제약에서 막혀 500 에러가 난다.
- **28. ②** `VITE_` 변수는 공개해도 되는 설정(API 주소, 공개용 키)만 둔다. 비밀 키는 Django 서버의 환경 변수로 관리한다.
- **29. ①** logIn 액션은 `payload.username`, `payload.password`를 꺼내 쓰므로 키 이름을 맞춰 준다.
- **30. ③** isLogin은 token이 있는지만 보므로 가드가 로그인 페이지 진입까지 막는다. 그래서 User Customize 단계는 DB를 초기화하지 않고 migrate로 진행한다.
