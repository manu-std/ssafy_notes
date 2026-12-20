# Vue 8단원 CBT — Vue with DRF 01 · CORS·게시글 CR (30문항)

> 출제 범위: [`../vue_08.md`](../vue_08.md) · 1~20번 기본, 21~30번 헷갈리기 쉬운 함정 문제
>
> 정답 위치는 문제를 쓰기 전에 시드 고정 난수로 먼저 정했다 — 기본(`20261220`) ①~④ 각 5개, 함정(`20261221`) 단원별 3·3·2·2개(10단원 합계 각 25개), 같은 번호 3연속 없음.

---

## 기본 문제 (1~20)

### 1. 다른 출처에서 받은 응답을 스크립트가 읽지 못하도록 막는 웹 브라우저의 기본 보안 정책은?

- ① SOP
- ② CORS
- ③ API
- ④ JSON

---

### 2. SOP의 제한을 완화해, 서버가 허용한 출처에 한해 리소스 공유를 허용하는 정책은?

- ① SOP
- ② CORS
- ③ DRF
- ④ DOM

---

### 3. 출처(Origin)를 이루는 요소로 바르게 묶은 것은?

- ① Protocol + Host + Port
- ② Protocol + Host + Path
- ③ Host + Port + Query
- ④ Host + Path + Query

---

### 4. `http://localhost:3000/articles/3/`과 **동일 출처**인 URL은?

- ① `https://localhost:3000/articles/3/`
- ② `http://localhost:80/articles/3/`
- ③ `http://yahuua:3000/articles/3/`
- ④ `http://localhost:3000/comments/3/`

---

### 5. Django에서 응답에 CORS 헤더를 손쉽게 붙이기 위해 사용하는 라이브러리는?

- ① `django-rest-framework`
- ② `django-cors-headers`
- ③ `django-axios`
- ④ `django-vue`

---

### 6. Django에서 CORS를 허용할 출처(Vue 서버 주소)를 등록하는 설정은?

- ① `ALLOWED_HOSTS`
- ② `CSRF_TRUSTED_ORIGINS`
- ③ `CORS_ALLOWED_ORIGINS`
- ④ `INSTALLED_APPS`

---

### 7. `corsheaders.middleware.CorsMiddleware`를 MIDDLEWARE에 등록하는 위치로 알맞은 것은?

- ① CommonMiddleware보다 위
- ② MIDDLEWARE 목록의 맨 마지막, 다른 미들웨어가 모두 끝난 뒤
- ③ MIDDLEWARE가 아니라 INSTALLED_APPS 목록 안
- ④ 순서와 무관하므로 목록 어디에 두어도 결과가 같다

---

### 8. DRF 서버에 비동기 요청을 보내고 응답을 state에 저장하는 Pinia 구성 요소는?

- ① state
- ② actions
- ③ getters
- ④ plugins

---

### 9. Axios에 대한 설명으로 **옳은** 것은?

- ① Django 서버에서 다른 서버로 요청을 보내는 Python 라이브러리
- ② DRF가 JSON을 만들 때 쓰는 응답 클래스
- ③ Vue에 기본 내장되어 있어 설치할 필요가 없는 기능
- ④ Promise 기반 HTTP 클라이언트 라이브러리

---

### 10. DRF view에서 serializer 데이터를 JSON으로 응답할 때 사용하는 것은?

- ① `render()`
- ② `Response()`
- ③ `redirect()`
- ④ `HttpResponse()`

---

### 11. ArticleView가 화면에 그려질 때마다 최신 게시글 목록을 불러오기 위해 `store.getArticles()`를 호출하는 훅은?

- ① `onUpdated`
- ② `onCreated`
- ③ `onBeforeMount`
- ④ `onMounted`

---

### 12. 상세 페이지(DetailView)에서 URL의 id 값을 가져오는 방법은?

- ① `useRoute().params.id`
- ② `useRouter().params.id`
- ③ `defineProps().id`
- ④ `this.$route.id`

---

### 13. 게시글을 생성할 때 DRF 서버에 보내는 HTTP 메서드는?

- ① GET
- ② PUT
- ③ POST
- ④ DELETE

---

### 14. 게시글 생성 성공 후 목록 페이지로 이동하는 코드는? (`router = useRouter()`)

- ① `route.push({ name: 'ArticleView' })`
- ② `location.href = '/'`
- ③ `router.push({ name: 'ArticleView' })`
- ④ `window.reload()`

---

### 15. `getArticles`에서 응답받은 게시글 목록을 store의 state에 저장하는 코드는? (`articles = ref([])`)

- ① `articles.value = res`
- ② `articles = res.data`
- ③ `articles.value = res.json()`
- ④ `articles.value = res.data`

---

### 16. ArticleListItem에서 해당 게시글의 상세 페이지로 가는 링크로 **옳은** 것은? (라우트: `/articles/:id`, name `DetailView`)

- ① `<RouterLink :to="{ name: 'DetailView', id: article.id }">`
- ② `<RouterLink :to="{ name: 'DetailView', params: { id: article.id } }">`
- ③ `<RouterLink to="/articles/:id">`
- ④ `<RouterLink :to="{ name: 'DetailView', query: { id: article.id } }">`

---

### 17. DetailView에서 `const article = ref(null)`로 시작하고 템플릿을 `<div v-if="article">`로 감싸는 이유는?

- ① 응답이 오기 전 null 상태에서 속성에 접근하는 오류를 막으려고
- ② article이 없으면 Vue Router가 자동으로 404 페이지를 보여 주게 하려고
- ③ v-if가 있어야 onMounted 안의 axios 요청이 실제로 전송되기 때문에
- ④ article 값을 Local Storage에 자동으로 저장하기 위해서

---

### 18. CreateView에서 `v-model.trim="title"`의 역할은?

- ① 입력값을 숫자로 변환해 저장한다.
- ② 입력을 마치고 포커스가 빠질 때만 반영한다.
- ③ 양방향 바인딩하면서 앞뒤 공백을 제거한다.
- ④ 입력값에 들어 있는 HTML 태그를 지운다.

---

### 19. 폼을 제출할 때 새로고침을 막고 `createArticle`을 호출하는 코드는?

- ① `<form @submit="createArticle">`
- ② `<form :submit.prevent="createArticle">`
- ③ `<form @submit.prevent="createArticle">`
- ④ `<form @click.stop="createArticle">`

---

### 20. "게시글 목록 보기" 데이터 흐름의 빈칸을 순서대로 채운 것은?

Vue에서 [ ]를 통해 DRF로 전달 → [ ] 보안 확인 → DRF가 [ ] 형태로 응답 → [ ]가 응답을 store에 저장

- ① Pinia, CORS, JSON, Axios
- ② Axios, SOP, HTML, Pinia
- ③ Router, CORS, JSON, Pinia
- ④ Axios, CORS, JSON, Pinia

---

## 함정 문제 (21~30)

### 21. Vue에서 요청했을 때 콘솔에는 CORS 에러가 났지만 DRF 서버 로그에는 `"GET /api/v1/articles/ HTTP/1.1" 200`이 찍혔다. 옳은 해석은?

- ① 요청이 서버까지 도착하지 못하고 브라우저에서 바로 막혔다.
- ② 서버가 권한 없는 출처라고 판단해 403으로 거절했다.
- ③ Vue의 axios 코드에 문법 오류가 있어 응답을 해석하지 못했다.
- ④ 서버는 정상 응답했지만 브라우저가 응답을 JS에 넘기지 않았다.

---

### 22. 위 CORS 문제를 해결해야 하는 곳은?

- ① Vue의 axios 요청에 허용 헤더를 직접 추가한다.
- ② 브라우저의 보안 설정을 꺼서 SOP 검사를 끈다.
- ③ Django 서버가 CORS 헤더를 붙여 응답하게 한다.
- ④ Vue 프로젝트를 다시 만들어 서버를 재실행한다.

---

### 23. 같은 API가 Postman이나 주소창에서는 잘 조회되는데 Vue의 axios에서만 실패하는 이유는?

- ① CORS는 브라우저 안의 JS 요청에만 적용되는 규칙이라서
- ② Postman은 Django와 같은 서버에서 실행되기 때문에
- ③ 주소창 접속은 GET이 아니라 POST로 요청하기 때문에
- ④ axios는 JSON 응답을 해석하지 못하기 때문에

---

### 24. `CORS_ALLOWED_ORIGINS`에 `'http://localhost:5173'`만 등록했는데, Vue를 `http://127.0.0.1:5173`으로 열었다. 결과는?

- ① 같은 컴퓨터를 가리키므로 정상 동작한다.
- ② Host가 달라 다른 출처이므로 CORS 에러가 난다.
- ③ Path만 다르므로 같은 출처로 처리된다.
- ④ Port가 달라 다른 출처이므로 CORS 에러가 난다.

---

### 25. CORS 설정을 마쳤는데 Vue 서버를 실수로 두 번 실행해 `http://localhost:5174`로 열렸다. 어떻게 되는가?

- ① 같은 localhost이므로 자동으로 허용된다.
- ② 포트는 출처와 무관하므로 문제가 없다.
- ③ Django가 새 포트를 감지해 허용 목록에 자동으로 추가한다.
- ④ 등록한 출처와 포트가 달라 CORS 에러가 다시 난다.

---

### 26. 게시글을 작성하면 Network 탭에 `articles/` 요청이 OPTIONS → POST 순서로 두 번 보인다. 이유는?

- ① axios가 오류로 같은 요청을 두 번 보냈기 때문이다.
- ② JSON POST 전에 브라우저가 Preflight로 허용 여부를 먼저 물어서
- ③ POST 전에 목록을 다시 받기 위해 GET을 먼저 보내기 때문이다.
- ④ Django가 POST 요청을 다른 주소로 리다이렉트했기 때문이다.

---

### 27. Preflight 요청에 대한 설명으로 **옳지 않은** 것은?

- ① 본 요청 전에 브라우저가 OPTIONS로 허용 여부를 묻는다.
- ② django-cors-headers가 view까지 가지 않고 자동으로 응답한다.
- ③ 단순한 GET 요청도 항상 Preflight를 먼저 보낸다.
- ④ `Content-Type: application/json`인 POST에서 발생한다.

---

### 28. `{ persist: true }`가 적용된 article store에서 목록 페이지를 새로고침하면?

- ① 저장된 목록이 먼저 보이고, 요청이 끝나면 서버 목록으로 바뀐다.
- ② Local Storage에 값이 있으므로 서버에는 요청하지 않는다.
- ③ persist는 새로고침 때 state를 지우므로 목록이 비어 있게 된다.
- ④ Local Storage 목록과 서버 목록이 합쳐져 중복으로 보인다.

---

### 29. 제목을 비우고 게시글 작성 요청을 보냈을 때 `.catch(err => console.log(err.response.data))`에 출력되는 것은?

- ① `{"id": 4, "title": null, "content": "world"}`
- ② `{"title": ["This field may not be null."]}`
- ③ `Access to XMLHttpRequest ... blocked by CORS policy`
- ④ `201 Created`

---

### 30. 수업에서 제공한 Vue 스켈레톤 프로젝트(vue-pjt)에 대한 설명으로 **옳은** 것은?

- ① axios를 포함해 필요한 패키지가 모두 설치되어 있어 바로 요청할 수 있다.
- ② Router만 선택해 만든 프로젝트라 Pinia는 직접 추가해야 한다.
- ③ Router·Pinia와 persistedstate가 준비돼 있고 axios는 직접 설치한다.
- ④ DRF 스켈레톤처럼 주석을 해제하며 진행한다.

---

## 정답 및 해설

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| ① | ② | ① | ④ | ② | ③ | ① | ② | ④ | ② |

| 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|
| ④ | ① | ③ | ③ | ④ | ② | ① | ③ | ③ | ④ |

| 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 |
|---|---|---|---|---|---|---|---|---|---|
| ④ | ③ | ① | ② | ④ | ② | ③ | ① | ② | ③ |

- **1. ①** SOP(Same-origin policy, 동일 출처 정책)는 같은 출처의 응답만 스크립트가 읽도록 허용한다. 악의적인 사이트가 개인 정보를 가져가는 것을 막는다.
- **2. ②** CORS(Cross-Origin Resource Sharing)는 서버가 발급하는 "허가증" 같은 정책이다. 서버가 응답 헤더로 브라우저에 허용 여부를 알린다.
- **3. ①** 세 요소가 모두 같아야 동일 출처다. Path(`/posts/3`)는 출처에 포함되지 않는다.
- **4. ④** Path만 다른 것은 같은 출처다. ①은 Protocol, ②는 Port, ③은 Host가 달라 다른 출처.
- **5. ②** `pip install django-cors-headers` 후 INSTALLED_APPS에 `'corsheaders'`, MIDDLEWARE에 CorsMiddleware를 등록한다.
- **6. ③** `CORS_ALLOWED_ORIGINS = ['http://127.0.0.1:5173', 'http://localhost:5173']`. 등록한 출처의 요청에만 CORS 헤더를 붙여 응답한다.
- **7. ①** 응답이 나가기 전에 CORS 헤더를 붙여야 하므로 가능한 한 위쪽, CommonMiddleware보다 위에 둔다.
- **8. ②** actions 안에서 axios로 요청하고 `.then`에서 `articles.value = res.data`처럼 저장한다(예: getArticles).
- **9. ④** Promise는 비동기 작업의 결과를 나타내는 객체다. 스켈레톤에는 axios가 없어서 `npm install axios`로 직접 설치한다.
- **10. ②** `return Response(serializer.data)`. DRF의 Response가 요청에 맞는 형식(JSON 등)으로 변환한다.
- **11. ④** onMounted는 컴포넌트가 DOM에 렌더링된 직후 실행되어 초기 데이터 로드에 적합하다.
- **12. ①** useRoute는 현재 경로 정보(params, query 등)를 읽는다. useRouter는 이동(push)용.
- **13. ③** 새 리소스를 만들 때는 POST로 데이터를 전송한다. 성공하면 DRF는 201 Created로 응답한다.
- **14. ③** useRouter로 얻은 router 인스턴스의 push로 프로그래밍 방식 이동을 한다. route(useRoute)에는 push가 없다.
- **15. ④** 서버 응답 본문은 `res.data`에 들어 있다. ref이므로 스크립트에서는 `.value`에 대입한다(`articles = ...`는 const라 불가).
- **16. ②** 동적 경로 값은 params 객체로, key는 라우트의 `:id`와 같은 이름으로 넘긴다. query는 `?id=1`이 되어 `/articles/:id`와 맞지 않는다.
- **17. ①** 요청은 비동기라 처음 렌더링 때 article은 null이다. `article.title` 같은 접근이 에러가 나지 않게 값이 생긴 뒤에만 그린다.
- **18. ③** `.trim` 수식어는 입력의 앞뒤 공백을 없앤다. 입력값은 title·content ref에 실시간으로 저장된다.
- **19. ③** submit 이벤트에 `.prevent` 수식어를 붙여 기본 동작(새로고침)을 취소한다. `:`는 v-bind라 이벤트를 받지 못한다.
- **20. ④** 요청은 Axios, 보안 확인은 CORS, 응답은 JSON, 저장은 Pinia(store)가 맡고 컴포넌트가 화면에 렌더링한다.
- **21. ④** 요청도 응답도 정상이다. 응답 헤더에 Access-Control-Allow-Origin이 없어서 브라우저(SOP)가 JavaScript에 응답을 넘기지 않은 것이다.
- **22. ③** 해결책은 Vue가 아니라 서버다. 택배(응답)를 집(JS)까지 올리려면 보내는 쪽(서버)이 서명(Access-Control-Allow-Origin)을 붙여야 한다.
- **23. ①** 주소창 직접 접속이나 Postman에는 CORS가 적용되지 않는다. 브라우저에서 실행되는 스크립트의 교차 출처 요청에만 적용된다.
- **24. ②** localhost와 127.0.0.1은 서로 다른 Host다. 그래서 교재는 두 주소를 모두 등록한다.
- **25. ④** CORS 에러가 다시 나면 먼저 Vue 주소창의 포트를 확인한다. 등록한 출처와 프로토콜·호스트·포트가 모두 같아야 한다.
- **26. ②** Preflight(OPTIONS)는 본 요청 전 "이 요청을 보내도 되나요?"를 묻는 사전 확인이다. django-cors-headers가 view까지 가지 않고 자동으로 응답한다.
- **27. ③** 단순한 GET은 Preflight 없이 바로 요청한다. 그래서 게시글 목록 조회 때는 OPTIONS가 보이지 않는다.
- **28. ①** onMounted에서 getArticles가 다시 요청해 `articles.value = res.data`로 교체한다. 기준은 항상 서버다.
- **29. ②** 서버는 400과 함께 실패 이유를 담은 응답을 보낸다. Django Form의 `form.errors`와 같은 역할이다.
- **30. ③** DRF 스켈레톤은 주석을 해제하며, Vue 스켈레톤은 직접 코드를 작성하며 진행한다. axios는 `npm install axios`(Vue 서버 종료 후 설치·재실행).
