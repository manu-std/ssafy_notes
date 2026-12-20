# 8. 16기_파이썬_1208_Vue_with_DRF_01_CORS_Article_CR  (정밀 검토판)

> 검토 범위: 전체 98쪽 중 1~98쪽을 모두 넘겨 가며 확인함. 쪽수는 뷰어의 "n / 98" 번호 기준(슬라이드 하단 인쇄 번호와 일치).
> 이 교재는 4번 이후 계열처럼 SFC/Vite 프로젝트(`<script setup>`, `import ... from 'vue'`, Pinia setup store, Axios)로 진행하며, DRF(Django 백엔드)와 Vue(프론트엔드)를 처음 연결한다.

## 한 줄 요약
Vue(포트 5173)에서 DRF(포트 8000)로 Axios 요청을 보내면 서버는 200으로 정상 응답하지만 **브라우저가 SOP(동일 출처 정책) 때문에 응답을 JS에 넘기지 않아** 막힌다. 해결은 Vue가 아니라 **Django 서버가 `Access-Control-Allow-Origin` 헤더를 붙이는 것**(`django-cors-headers`, `CORS_ALLOWED_ORIGINS`, `CorsMiddleware`). 그 위에서 Pinia action(`getArticles`)으로 전체 조회 → `RouterLink`/`useRoute`로 단일 조회 → `v-model` + Axios POST + `router.push`로 게시글 생성(CR)을 구현한다.

## 전체 흐름 (쪽 순서)
| 쪽 | 내용 |
|---|---|
| 1 | 표지 (Vue with DRF 01 "CORS & Article CR") |
| 2~3 | 목차 |
| 4 | 학습 시작: 게시글 목록 보기 클릭 시 데이터 흐름 빈칸 4개 |
| 5 | 학습 목표 7개 |
| 6~7 | 섹션 '프로젝트 개요' / 앞으로 진행할 프로젝트 3가지 |
| 8~20 | DRF 프로젝트 안내 (Skeleton code 1~11/11: models, urls, serializers, views, settings, fixtures, venv, migrate/loaddata, runserver) |
| 21~31 | Vue 프로젝트 안내 (1/2, 2/2 구조) + Skeleton code 1~8/8 (App, views, ArticleList, router, store, main.js, npm) |
| 32~33 | 섹션 '메인 페이지 구현' / 시작하기 전에 |
| 34~40 | 게시글 목록 출력 1~6/6 (임시 데이터로 렌더링) |
| 41~50 | DRF와의 요청과 응답: 흐름도, axios 설치, getArticles, onMounted, CORS 에러 발생과 원인 |
| 51~62 | CORS Policy: SOP, Origin, CORS 개념, 적용 방법, 정리 |
| 63~67 | CORS Headers 설정 (django-cors-headers 1~4/4) |
| 68~71 | 섹션 '게시글 생성/조회 구현', 전체 게시글 조회 (저장 및 출력) |
| 72~77 | 단일 게시글 조회 (1~5/5) |
| 78~86 | 게시글 작성 (1~7/7) + Preflight 요청 흐름 |
| 87 | 실습 목록 |
| 88~91 | 확인 문제 10개와 정답·해설 |
| 92~97 | 활동 정리 |
| 98 | 감사합니다 |

## 핵심 개념 (쪽수 포함)

### A. 목차·학습 시작·학습 목표 (2~5쪽)
- **목차(2~3):** 프로젝트 개요(DRF 프로젝트 안내, Vue 프로젝트 안내) / 메인 페이지 구현(게시글 목록 출력, DRF와의 요청과 응답) / CORS Policy(CORS Headers 설정) / 게시글 생성/조회 구현(전체 게시글 조회, 단일 게시글 조회, 게시글 작성).
- **학습 시작(4):** "'게시글 목록 보기' 버튼을 클릭하면, 데이터는 어떤 과정을 거쳐 화면에 나타날까요?" 빈칸 4개.
  1. Vue에서 시작해 [ ]를 통해 DRF 서버로 전달된다.
  2. 이때 [ ]라는 보안 확인 절차를 거친다.
  3. DRF는 요청받은 데이터를 처리 후 [ ] 형태로 응답한다.
  4. [ ]가 응답받은 데이터를 중앙 저장소(store)에 저장하고, 컴포넌트는 이 데이터를 화면에 렌더링한다.
  - 전체 과정을 직접 작성해 보며 서비스를 완성하고, 각 과정에 필요한 기술을 살펴본다고 안내. **답은 97쪽에서 공개: 1) Axios 2) CORS 3) JSON 4) Pinia.**
- **학습 목표(5):** ① CORS 정책 이해, Django 서버의 허용 출처 설정 ② Pinia action 안에서 Axios로 DRF API에 데이터 요청 ③ Pinia store 데이터를 컴포넌트에서 렌더링 ④ `RouterLink`로 동적 경로 상세 페이지 이동 ⑤ `useRoute`로 ID를 얻어 DRF에서 단일 데이터 조회 ⑥ `v-model`로 게시글 생성용 form 작성 ⑦ Axios POST로 DRF 서버에 새 데이터 생성.

### B. 프로젝트 개요 (6~7쪽)
- **앞으로 진행할 프로젝트(7):** 1. Vue와 DRF 간 기본적인 요청과 응답 2. Vue와 DRF에서의 인증 시스템 3. User 커스터마이징. 참고 박스: **DRF(Django REST Framework)** = 장고(Django)로 API 서버를 쉽게 만들도록 도와주는 도구.

### C. DRF 프로젝트 안내 (8~20쪽)
- **(9)** 스켈레톤 프로젝트 `django-pjt` 제공. 외부 패키지·라이브러리는 `requirements.txt`에 작성돼 있음. DRF 프로젝트는 **제공된 스켈레톤 코드의 주석을 해제**하며 진행(빨강 강조).
- **Skeleton 1/11 Model(10):**
  ```python
  # articles/models.py
  class Article(models.Model):
      # user = models.ForeignKey(
      #     settings.AUTH_USER_MODEL, on_delete=models.CASCADE
      # )          <- 3줄 모두 주석 처리 상태(주석 해제 대상 아님: 이번 권은 user 연결 없이 진행)
      title = models.CharField(max_length=100)
      content = models.TextField()
      created_at = models.DateTimeField(auto_now_add=True)
      updated_at = models.DateTimeField(auto_now=True)

  # accounts/models.py
  class User(AbstractUser):
      pass
  ```
- **Skeleton 2/11 URL(11):**
  ```python
  # my_api/urls.py
  urlpatterns = [
      path('admin/', admin.site.urls),
      path('api/v1/', include('articles.urls')),
      # path('accounts/', include('dj_rest_auth.urls')),
      # path('accounts/signup/', include('dj_rest_auth.registration.urls')),
  ]
  # articles/urls.py
  urlpatterns = [
      path('articles/', views.article_list),
      path('articles/<int:article_pk>/', views.article_detail),
  ]
  ```
- **Skeleton 3/11 Serializers(12):**
  ```python
  class ArticleListSerializer(serializers.ModelSerializer):
      class Meta:
          model = Article
          fields = ('id', 'title', 'content')

  class ArticleSerializer(serializers.ModelSerializer):
      class Meta:
          model = Article
          fields = '__all__'
          # read_only_fields = ('user',)   (주석)
  ```
- **Skeleton 4/11 views import(13):**
  ```python
  from rest_framework.response import Response
  from rest_framework.decorators import api_view
  from rest_framework import status

  # permission Decorators  (아래 두 줄은 주석)
  # from rest_framework.decorators import permission_classes
  # from rest_framework.permissions import IsAuthenticated

  from django.shortcuts import get_object_or_404, get_list_or_404
  from .serializers import ArticleListSerializer, ArticleSerializer
  from .models import Article
  ```
- **Skeleton 5/11 View 함수(14):**
  ```python
  @api_view(['GET', 'POST'])
  # @permission_classes([IsAuthenticated])
  def article_list(request):
      if request.method == 'GET':
          articles = get_list_or_404(Article)
          serializer = ArticleListSerializer(articles, many=True)
          return Response(serializer.data)
      elif request.method == 'POST':
          serializer = ArticleSerializer(data=request.data)
          if serializer.is_valid(raise_exception=True):
              serializer.save()
              # serializer.save(user=request.user)   (주석)
              return Response(serializer.data, status=status.HTTP_201_CREATED)

  @api_view(['GET'])
  def article_detail(request, article_pk):
      article = get_object_or_404(Article, pk=article_pk)
      if request.method == 'GET':
          serializer = ArticleSerializer(article)
          print(serializer.data)
          return Response(serializer.data)
  ```
- **Skeleton 6/11 settings.py 1/2(15):** `INSTALLED_APPS`에 `'articles'`, `'accounts'`, `'rest_framework'`는 활성. 아래는 **주석 상태**: `'rest_framework.authtoken'`, `'dj_rest_auth'`, `'corsheaders'`, `'django.contrib.sites'`, `'allauth'`, `'allauth.account'`, `'allauth.socialaccount'`, `'dj_rest_auth.registration'`. 이어 기본 앱(admin, auth, contenttypes, sessions, messages, staticfiles). 오른쪽에는 `REST_FRAMEWORK = { # Authentication 'DEFAULT_AUTHENTICATION_CLASSES': ['rest_framework.authentication.TokenAuthentication'], # permission 'DEFAULT_PERMISSION_CLASSES': ['rest_framework.permissions.AllowAny'] }` 전체가 주석.
- **Skeleton 7/11 settings.py 2/2(16):** `MIDDLEWARE`: SecurityMiddleware, SessionMiddleware, **`# 'corsheaders.middleware.CorsMiddleware',` (주석)**, CommonMiddleware, CsrfViewMiddleware, AuthenticationMiddleware, MessageMiddleware, XFrameOptionsMiddleware, `# 'allauth.account.middleware.AccountMiddleware'`(주석). 그 아래 `# CORS_ALLOWED_ORIGINS = [ 'http://127.0.0.1:5173', 'http://localhost:5173', ]` 도 주석.
- **Skeleton 8/11 Fixtures(17):** `articles/fixtures/articles.json` 존재. 스크린샷 왼쪽은 파일 트리(`django-pjt` > `accounts`, `articles`(`__pycache__`, `fixtures/articles.json`(빨간 박스), `migrations`, `__init__.py`, `admin.py`, `apps.py`, `models.py`, `serializers.py`, `tests.py`, `urls.py`, `views.py`), `my_api`, `manage.py`, `requirements.txt`, 그리고 옆 폴더 `vue-project`), 오른쪽은 JSON: `"model": "articles.article"`, pk 1~3, fields에 `title`/`content`/`created_at`/`updated_at`(2023-07-04 날짜). pk1은 title "title"/content "content", pk2·3은 "제목"/"내용".
- **Skeleton 9/11 가상환경·패키지(18):** `$ python -m venv venv` → `$ source venv/Scripts/activate` → `$ pip install -r requirements.txt`.
- **Skeleton 10/11 Migration·Fixtures(19):** `$ python manage.py makemigrations` → `$ python manage.py migrate` → Fixtures 로드 `$ python manage.py loaddata articles.json`.
- **Skeleton 11/11 서버 실행(20):** `$ python manage.py runserver` 후 전체 게시글 조회 요청 `http://127.0.0.1:8000/api/v1/articles/`. 스크린샷 2장: 브라우저(DRF browsable API의 "Article List" 화면), Postman 결과. (48쪽에서 "Postman은 20쪽에서 확인"이라고 다시 언급)

### D. Vue 프로젝트 안내 (21~31쪽)
- **1/2(22):** 스켈레톤 `vue-pjt` 제공. `create-vue`로 생성할 때 **Router, Pinia를 선택**한 프로젝트. `pinia-plugin-persistedstate`가 설치·등록되어 있음(**axios는 직접 설치 필요**). Vue 프로젝트는 스켈레톤 위에 **직접 코드를 작성**하며 진행(빨강).
- **2/2 구조(23):** 컴포넌트 트리: `App` 아래 Router가 관리하는 View 5개 `ArticleView, DetailView, CreateView, SignUpView, LogInView`; `ArticleView` → `ArticleList` → `ArticleListItem`. 트리 최상위 폴더명은 `vue-project`(그림: `public/favicon.ico`, `src`, …). 폴더: `src/components/(ArticleList.vue, ArticleListItem.vue)`, `src/router/index.js`, `src/stores/articles.js`, `src/views/(ArticleView.vue, CreateView.vue, DetailView.vue, LogInView.vue, SignUpView.vue)`, `App.vue`, `main.js`, 루트에 `index.html, jsconfig.json, package.json, vite.config.js` 등.
- **Skeleton 1/8 App.vue(24):**
  ```vue
  <template>
    <header><nav></nav></header>
    <RouterView />
  </template>
  <script setup>
  import { RouterView } from 'vue-router'
  </script>
  <style scoped></style>
  ```
- **2/8 views/*.vue(25):** route에 등록된 컴포넌트(Article, Create, Detail, LogIn, SignUp)는 모두 빈 `<template><div></div></template>`, 빈 `<script setup>`, 빈 `<style>`.
- **3/8 ArticleList(26):** `<div><h3>Article List</h3><ArticleListItem /></div>`, `import ArticleListItem from '@/components/ArticleListItem.vue'`.
- **4/8 ArticleListItem(27):** 빈 template(`<div></div>`) + 빈 `<script setup>`.
- **5/8 router/index.js(28) [수정: 코드 끝에 `…`로 생략 표시]:** `import { createRouter, createWebHistory } from 'vue-router'`, 5개 View import와 `routes`의 첫 항목(`path:'/', name:'ArticleView', component: ArticleView`)이 **주석 처리** 상태. `history: createWebHistory(import.meta.env.BASE_URL)`.
- **6/8 store(29):**
  ```js
  // stores/articles.js
  import { ref, computed } from 'vue'
  import { defineStore } from 'pinia'
  export const useArticleStore = defineStore('article', () => {
    return { }
  }, { persist: true })
  ```
- **7/8 main.js(30):** `import piniaPluginPersistedstate from 'pinia-plugin-persistedstate'`, `createApp`, `createPinia`, `App`, `router` import. `const app = createApp(App)`, `const pinia = createPinia()`, `pinia.use(piniaPluginPersistedstate)`, (`// app.use(createPinia())` 주석), `app.use(pinia)`, `app.use(router)`, `app.mount('#app')`.
- **8/8(31):** 패키지 설치 `$ npm install`, 서버 실행 `$ npm run dev`.

### E. 메인 페이지 구현: 게시글 목록 출력 (32~40쪽)
- **시작하기 전에(33):** 완벽한 프로젝트가 목표가 아니다. 프론트엔드·백엔드 프레임워크 간 요청/응답, 그 과정에서 마주치는 새 개념과 문제를 해결하며 **하나의 웹 애플리케이션을 완성하는 과정**(빨강)에 집중.
- **1/6(35):** `router/index.js`에서 `import ArticleView from '@/views/ArticleView.vue'`와 `{ path: '/', name: 'ArticleView', component: ArticleView }` 주석 해제.
- **2/6(36):** `App.vue`에 `<RouterLink :to="{ name: 'ArticleView' }">Articles</RouterLink>` 추가(`<nav>` 안), `import { RouterView, RouterLink } from 'vue-router'`.
- **3/6(37):** `views/ArticleView.vue`: `<h1>Article Page</h1><ArticleList />` + `import ArticleList from '@/components/ArticleList.vue'`.
- **4/6(38):** store에 **임시 데이터** `articles` 배열:
  ```js
  const articles = ref([
    { id: 1, title: 'Article 1', content: 'Content of article 1' },
    { id: 2, title: 'Article 2', content: 'Content of article 2' }
  ])
  return { articles }
  ```
- **5/6(39):** ArticleList에서 store의 `articles` 참조, `v-for`로 하위 컴포넌트에 **단일 article 객체를 props로 전달**:
  ```vue
  <ArticleListItem v-for="article in store.articles" :key="article.id" :article="article" />
  ```
  ```js
  import { useArticleStore } from '@/stores/articles'
  const store = useArticleStore()
  ```
- **6/6(40):** ArticleListItem은 `defineProps({ article: Object })`로 props 정의, `<h5>{{ article.id }}</h5><p>{{ article.title }}</p><p>{{ article.content }}</p><hr>` 출력. 스크린샷은 Article Page > Article List 두 개 항목과 Vue devtools 컴포넌트 트리(App > RouterLink / RouterView > ArticleView > ArticleList > ArticleListItem ×2).

### F. DRF와의 요청과 응답 (41~50쪽)
- **흐름도(42) "게시글 목록이 화면에 나타나기까지":** 이번 챕터에서 구현할 ①~⑦ 흐름 / ⑤ CORS 검사에서 막히는 이유는 CORS Policy 챕터에서 확인.
  ① ArticleView `onMounted`에서 `store.getArticles()` → ② Pinia action: `axios GET /api/v1/articles/` → ③ 요청 → ④ Django(DRF): ORM 조회 => Serializer => JSON 응답 + CORS 헤더 → ⑤ 브라우저 CORS 검사: 허용 출처 헤더 있음 => 통과, 없음 => **JS가 응답을 못 읽음** → ⑥ `store.articles`: `articles.value = res.data` (persist => Local Storage) → ⑦ ArticleList / Item: `v-for` + props로 렌더링.
- **응답 받기 개요(43):** 임시 데이터를 쓰던 부분을 DRF 서버에 요청해 받은 데이터를 store에 저장 후 출력하도록 변경.
- **1/6 axios 설치(44):** `$ npm install axios` (※ Vue 서버 종료 → 설치 → 서버 재실행). store에 `import axios from 'axios'`, `const articles = ref([])`, `const API_URL = 'http://127.0.0.1:8000'`, `return { articles, API_URL }`. 박스: **Axios** = Promise 기반 HTTP 클라이언트 라이브러리, **Promise** = JavaScript에서 비동기 작업의 결과를 나타내는 객체.
- **2/6 getArticles(45):**
  ```js
  const getArticles = function () {
    axios({
      method: 'get',
      url: `${API_URL}/api/v1/articles/`
    })
      .then(res => {
        console.log(res)
        console.log(res.data)
      })
      .catch(err => console.log(err))
  }
  return { articles, API_URL, getArticles }
  ```
- **3/6 onMounted(46):** ArticleView가 마운트될 때 `getArticles`가 실행되게 함. 이유: 해당 컴포넌트가 렌더링될 때 **항상 최신 게시글 목록**을 불러오기 위해.
  ```vue
  <script setup>
  import { onMounted } from 'vue'
  import { useArticleStore } from '@/stores/articles'
  import ArticleList from '@/components/ArticleList.vue'
  const store = useArticleStore()
  onMounted(() => { store.getArticles() })
  </script>
  ```
- **4/6 에러 발생(47):** Vue와 DRF를 모두 실행하고 확인하면 에러. 콘솔: `Access to XMLHttpRequest at 'http://127.0.0.1:8000/api/v1/articles/' from origin 'http://localhost:5173' has been blocked by CORS policy: No 'Access-Control-Allow-Origin' header is present on the requested resource.` + `AxiosError: Network Error`, `GET ... net::ERR_FAILED 200 (OK)`.
- **5/6(48):** 그런데 DRF 서버 로그는 `"GET /api/v1/articles/ HTTP/1.1" 200 216`(문제 없이 200 OK 응답). 즉 **서버는 응답했으나 브라우저 측에서 거절**한 것. 참고: **CORS는 브라우저 안의 JavaScript 요청에만 적용되는 규칙**. 주소창 직접 접속, Postman(20쪽에서 확인)에는 적용되지 않아서 문제없이 조회됐음.
- **6/6 브라우저가 거절한 이유(49):** `localhost:5173`에서 `127.0.0.1:8000/api/v1/articles/`로의 `XMLHttpRequest` 접근이 CORS policy에 의해 차단(스크린샷: 콘솔 에러, `articles.js:21`, `:13`).
- **CORS 차단 흐름 정리(50):** "요청도 응답도 정상 - 응답을 읽지 못하게 막은 것은 '브라우저'". 도식: 브라우저(Chrome) 안의 Vue(axios, localhost:5173)가 ① `GET /api/v1/articles/` (요청은 서버에 도착) → Django(DRF, 127.0.0.1:8000)가 정상 처리해 `200 OK` + 게시글 JSON 응답(CORS 헤더는 아직 설정 전이라 붙이지 않음) → ② `200 OK + JSON` → 브라우저의 **보안 검사(SOP)**: "응답 헤더에 `Access-Control-Allow-Origin`이 있나?" **없음 => JavaScript에 응답을 넘겨주지 않음** → ③ 브라우저가 응답 읽기를 차단(콘솔: CORS policy: No 'Access-Control-Allow-Origin' header ...). 결론: **해결책은 Vue가 아니라 서버(Django)가 "읽어도 된다"는 CORS 헤더를 붙여 응답하는 것.**

### G. CORS Policy (51~62쪽)
- **웹 브라우저의 동일 출처 정책과 보안(52):** 기본적으로 웹 브라우저는 같은 출처의 응답만 스크립트가 읽도록 허용. 다른 출처 응답을 스크립트가 읽는 것은 보안상 차단(**요청 자체는 서버에 도착함**). 이는 **SOP(동일 출처 정책)** 때문에 다른 출처 리소스와의 상호작용이 기본적으로 제한되는 것.
- **SOP(53):** Same-origin policy / 동일 출처 정책. "같은 출처에서만 리소스를 자유롭게 공유할 수 있다"는 웹 브라우저의 가장 기본적인 보안 규칙. 한 출처에서 실행된 스크립트가 다른 출처의 데이터를 마음대로 읽어오지 못하게 막아, 악의적인 사이트가 내 개인 정보를 탈취하는 것을 방지.
- **SOP 정의(54):** 어떤 출처(Origin)에서 불러온 문서나 스크립트가 다른 출처에서 가져온 리소스와 상호작용하는 것을 제한하는 보안 방식. ➤ "다른 곳에서 가져온 자료는 일단 못 읽게 막는다." ➤ 웹 애플리케이션의 도메인이 다른 도메인 리소스에 접근하는 것을 제어해 사용자 개인 정보와 데이터를 보호하고 잠재적 보안 위협을 방지 ➤ 잠재적으로 해로울 수 있는 문서를 분리함으로써 공격받을 수 있는 경로를 줄임. (참고 링크: MDN Same-origin_policy)
- **Origin 1/2(55):** URL의 **Protocol, Host, Port**를 모두 포함해 "출처"라 부름. **세 영역이 모두 일치할 때만** 동일 출처(Same-origin). 그림: `http://localhost:3000/posts/3` → Scheme/Protocol=`http`, Host=`localhost`, Port=`3000`, Path=`/posts/3` (Path는 출처에 포함되지 않음).
- **Origin 2/2(56):** `http://localhost:3000/articles/3/` 기준 비교표.
  | URL | 결과 | 이유 |
  |---|---|---|
  | `http://localhost:3000/articles/` | 성공 | Path만 다름 |
  | `http://localhost:3000/comments/3/` | 성공 | Path만 다름 |
  | `https://localhost:3000/articles/3/` | 실패 | Protocol 다름 |
  | `http://localhost:80/articles/3/` | 실패 | Port 다름 |
  | `http://yahuua:3000/articles/3/` | 실패 | Host 다름 |
- **CORS Policy의 등장(57):** (52쪽과 같은 SOP 설명) 그러나 현대 웹 애플리케이션은 다양한 출처로부터 리소스를 요청하는 경우가 많아 **CORS 정책이 필요**해짐. ➤ CORS는 웹 서버가 리소스에 대한 **서로 다른 출처 간 접근을 허용하도록 선택**할 수 있는 기능을 제공.
- **CORS(58):** Cross-Origin Resource Sharing / 교차 출처 리소스 공유. 다른 출처의 자원 공유를 허용하기 위해 **서버가 발급하는 '허가증'** 같은 정책. 서버가 자신의 응답에 "이 출처에서 온 요청은 내 데이터를 읽어가도 좋아"라고 브라우저에 알려 주며, 이를 통해 SOP를 안전하게 우회하고 서로 다른 서버 간 통신을 가능하게 함.
- **CORS 정의(59):** 특정 출처에서 실행 중인 웹 애플리케이션이 **다른 출처의 자원에 접근할 수 있는 권한을 부여**하도록 브라우저에 알려주는 체제. ➤ 다른 출처 리소스를 가져오려면 이를 제공하는 서버가 브라우저에게 "다른 출처지만 접근해도 된다"는 사실을 알려야 함 ➤ 이것이 "CORS policy(교차 출처 공유 정책)".
- **CORS Policy(60):** 다른 출처에서 온 리소스를 공유하는 것에 대한 정책. **서버에서 설정**(빨강)되며, 브라우저가 이 정책을 확인해 응답을 읽어도 되는지 결정. ➤ 다른 출처 리소스를 불러오려면 그 출처에서 **올바른 CORS header를 포함한 응답을 반환**(빨강)해야 함. (참고 링크: MDN HTTP/CORS)
- **CORS 적용 방법(61):** Server(도메인 B): HTTP Header에 `Access-Control-Allow-Origin: 도메인A`가 포함되면 이제 도메인 A에서의 요청은 서버 자원에 접근 가능. Browser(도메인 A): Server(도메인 B)에 등록됐기 때문에 안전하게 B의 데이터를 사용 가능. 그림: Browser(도메인 A) → 요청 → Server(도메인 B), Server → 응답 + "HTTP Response Header"(`Access-Control-Allow-Origin`).
- **CORS policy 정리(62):** 웹 애플리케이션이 다른 도메인의 리소스에 안전하게 접근하도록 **허용 또는 차단하는 보안 메커니즘**. 서버가 약속된 CORS Header를 포함해 응답하면 브라우저는 요청을 허용. ➤ **서버에서 CORS Header를 만들어야 한다.** 비유 박스: 택배(응답)는 아파트(브라우저)에 도착했지만, 경비실은 "이 집에서 받아도 된다"는 서명(`Access-Control-Allow-Origin`)이 없으면 집(JavaScript)까지 올려 보내지 않음 ➜ 서명은 보내는 쪽(서버)이 붙여야 함.

### H. CORS Headers 설정 (63~67쪽)
- **1/4(64):** Django에서는 **`django-cors-headers`** 라이브러리 활용(빨강). 손쉽게 응답 객체에 CORS header를 추가해 주는 라이브러리. 설치 `$ pip install django-cors-headers` (requirements.txt로 이미 설치돼 있음). (참고 링크: github.com/adamchainz/django-cors-headers)
- **2/4(65):** 스켈레톤의 django-cors-headers 관련 주석 해제 + CORS를 허용할 Vue 프로젝트 Domain 등록.
  ```python
  # settings.py
  INSTALLED_APPS = [
      …,
      'corsheaders',
      …,
  ]
  MIDDLEWARE = [
      …
      'corsheaders.middleware.CorsMiddleware',
      …
  ]
  CORS_ALLOWED_ORIGINS = [
      'http://127.0.0.1:5173',
      'http://localhost:5173',
  ]
  ```
  - 참고: **`CorsMiddleware`는 `CommonMiddleware`보다 위에 작성**(응답이 나가기 전에 CORS 헤더를 붙여야 하므로 가능한 한 위쪽 권장).
  - **TIP:** CORS 에러가 다시 나면 먼저 **Vue 주소창의 포트 확인**. Vue 서버를 두 번 실행하면 5174 등 다른 포트로 실행됨 ➤ 등록한 출처와 프로토콜·호스트·포트가 **모두 같아야** 함.
- **3/4(66):** 메인 페이지에서 DRF 응답 데이터 재확인. 콘솔에 `console.log(res)`(`{data: Array(3), status: 200, statusText: 'OK', headers: AxiosHeaders, config, request ...}`; 펼치면 `config`, `data: (3) [{…},{…},{…}]`, `duration`, `headers: AxiosHeaders {content-length: '136', content-type: 'application/json'}`, `request: XMLHttpRequest`, `status: 200`, `statusText: "OK"`)와 `console.log(res.data)`(`(3) [{…}, {…}, {…}]`, 각 `{id, title, content}`)가 출력됨. 출력 위치는 `articles.js:18`(res), `:19`(res.data). 오른쪽에는 `console.log(res)`, `console.log(res.data)` 두 줄이 빨강/파랑 박스로 강조된 getArticles 코드.
- **4/4(67):** 응답 객체에서 `Access-Control-Allow-Origin` Header 확인: 개발자도구 ① Network 탭 ② Fetch/XHR 필터 ③ `articles/` 요청 선택 ④ Headers > Response Headers에서 `Access-Control-Allow-Origin: http://localhost:5173` 확인.

### I. 전체 게시글 조회 (68~71쪽)
- **1/2(70):** 응답받은 데이터에서 각 게시글의 구성 확인(`id`, `title`, `content`). `res.data`는 `[{id:1,title:'title',content:'content'}, {id:2,title:'제목',content:'내용'}, {id:3,title:'제목',content:'내용'}]` (length 3).
- **2/2(71):** store에 저장 후 출력 확인. `.then(res => { articles.value = res.data })`. `pinia-plugin-persistedstate`에 의해 **브라우저 Local Storage에 저장**됨(Application > Local storage > `http://localhost:5173`의 `article` 키). 박스: 새로고침하면 Local Storage의 목록이 먼저 보이고, `onMounted` 요청이 끝나면 **서버의 최신 목록으로 교체**됨(기준은 항상 서버).

### J. 단일 게시글 조회 (72~77쪽)
- **1/5(73) route:** `import DetailView from '@/views/DetailView.vue'`, `{ path: '/articles/:id', name: 'DetailView', component: DetailView }` 주석 해제.
- **2/5(74) 이동 링크:** `ArticleListItem`에 상세로 가는 RouterLink 추가:
  ```vue
  <RouterLink :to="{ name: 'DetailView', params: { id: article.id } }">
    [DETAIL]
  </RouterLink>
  ```
  `import { RouterLink } from 'vue-router'`.
- **3/5(75) DetailView 마운트 시 AJAX:** (확인 URL `http://localhost:5173/articles/1/`)
  ```js
  import axios from 'axios'
  import { onMounted } from 'vue'
  import { useRoute } from 'vue-router'
  import { useArticleStore } from '@/stores/articles'
  const store = useArticleStore()
  const route = useRoute()
  onMounted(() => {
    axios({
      method: 'get',
      url: `${store.API_URL}/api/v1/articles/${route.params.id}/`,
    })
      .then((res) => { console.log(res.data) })
      .catch(err => console.log(err))
  })
  ```
- **4/5(76) 응답 저장 후 출력:** `import { onMounted, ref } from 'vue'`(ref 강조), `const article = ref(null)`, `.then((res) => { article.value = res.data })`.
  ```vue
  <h1>Detail</h1>
  <div v-if="article">
    <p>글 번호 : {{ article.id }}</p>
    <p>제목 : {{ article.title }}</p>
    <p>내용 : {{ article.content }}</p>
    <p>작성시간 : {{ article.created_at }}</p>
    <p>수정시간 : {{ article.updated_at }}</p>
  </div>
  ```
  (`v-if="article"`은 응답 도착 전 `null` 상태에서 속성 접근 오류를 막기 위한 것 [보충])
- **5/5(77) 결과:** `localhost:5173/articles/1` 화면에 Articles 링크, "Detail", 글 번호: 1, 제목: title, 내용: content, 작성시간/수정시간 표시.

### K. 게시글 작성 (78~86쪽)
- **1/7(79) route:** `import CreateView from '@/views/CreateView.vue'`, `{ path: '/create', name: 'CreateView', component: CreateView }` 주석 해제.
- **2/7(80) 이동 링크:** ArticleView에 `<RouterLink :to="{ name: 'CreateView' }">[CREATE]</RouterLink>` 추가(`<h1>Article Page</h1>` 아래, `<hr>` 뒤 `<ArticleList />`), `import { RouterLink } from 'vue-router'`.
- **3/7(81) v-model 양방향 바인딩:** `v-model`로 사용자 입력 데이터를 양방향 바인딩, `v-model`의 **`.trim` 수식어**로 입력 공백 제거.
  ```vue
  <h1>게시글 작성</h1>
  <form>
    <label for="title">제목 : </label>
    <input type="text" id="title" v-model.trim="title"><br>
    <label for="content">내용 : </label>
    <textarea id="content" v-model.trim="content"></textarea><br>
    <input type="submit">
  </form>
  ```
  ```js
  import { ref } from 'vue'
  const title = ref(null)
  const content = ref(null)
  ```
- **4/7(82):** 양방향 바인딩 입력 확인(Vue devtools의 CreateView setup에 `title: hello(Ref)`, `content: world(Ref)`).
- **5/7(83) createArticle:** 게시글 생성 요청을 담당하는 함수. 성공하면 ArticleView로 이동.
  ```js
  import axios from 'axios'
  import { useArticleStore } from '@/stores/articles'
  import { useRouter } from 'vue-router'
  const store = useArticleStore()
  const router = useRouter()

  const createArticle = function () {
    axios({
      method: 'post',
      url: `${store.API_URL}/api/v1/articles/`,
      data: {
        title: title.value,
        content: content.value
      },
    })
      .then(() => {
        router.push({ name: 'ArticleView' })
      })
      .catch(err => console.log(err.response.data))
  }
  ```
  참고 박스(83쪽 왼쪽 아래, 확대 재확인 완료): "`err.response.data`: 실패 이유를 담은 응답 데이터. 제목을 비우고 작성하면 `400`과 함께 `{"title": ["This field may not be null."], ...}` (Django Form 교재의 `form.errors`와 같은 역할)". 코드 왼쪽 칸은 import(axios, useArticleStore, useRouter)와 `const store = useArticleStore()`, `const router = useRouter()`, 오른쪽 칸은 `createArticle` 함수(`router.push({name: 'ArticleView'})` 빨간 박스 강조).
- **6/7(84):** `submit` 이벤트가 발생하면 `createArticle` 호출, `v-on`의 `prevent` 수식어로 submit 기본 동작 취소: `<form @submit.prevent="createArticle">`.
- **7/7(85) 결과·DB 확인:** 생성 후 Article Page에 새 게시글(Pinia devtools: store `article` > `articles: Array[4]` > 3번 Object에 `content: world, id: 4, title: hello`) 표시, Django DB(DB 브라우저의 `articles_article` 테이블)에도 id 4, title hello, content world 행이 추가됨(빨간 박스, 확인 완료. created_at 등 시각 값은 흐려서 미판독). 박스: **Network 탭에 `articles/` 요청이 두 번(OPTIONS → POST) 보임.** JSON을 보내는 POST는 먼저 "보내도 되나요?"를 묻는 OPTIONS 요청(Preflight)을 보냄 → `django-cors-headers`가 자동으로 응답.
- **Preflight 요청 흐름(86):** JSON을 보내는 POST는 `OPTIONS`로 허용 여부를 먼저 확인한 뒤 실제 요청 전송. 박스: **Preflight** = 본 요청을 보내기 전, 브라우저가 서버에 "이 요청을 보내도 되나요?"를 OPTIONS로 먼저 묻는 사전 확인 요청.
  도식 "Preflight: JSON을 보내는 POST는 먼저 '보내도 되나요?'": 브라우저(localhost:5173, axios POST, Content-Type: application/json) ① `OPTIONS /api/v1/articles/` "POST, JSON 보내도 되나요?" → ② `200 + Access-Control-Allow-...` "허용된 출처·메서드·헤더" → ③ 실제 POST(게시글 데이터) → ④ `201 Created + CORS 헤더`. Django(127.0.0.1:8000): ①② 요청은 `django-cors-headers`가 **view까지 가지 않고 자동 응답**, ③ 요청만 view에서 처리. 하단 팁: 단순한 GET은 Preflight 없이 바로 요청 => Network 탭에서 `articles/`가 두 번(OPTIONS, POST) 보이는 이유.

### L. 실습 목록 (87쪽)
- **프로젝트 구현:** 2777 개인 블로그 만들기 - back / 2778 개인 블로그 만들기 - front / 2780 개인 블로그 만들기 - CR / 2781 개인 블로그 만들기 - UD
- **CORS Policy:** 2775 Vue3와 DRF 연동하기 - CORS / 2779 개인 블로그 만들기 - CORS

## 문법·API 표
| 항목 | 설명 | 예시 | 쪽 |
|---|---|---|---|
| `axios({ method, url, data })` | Promise 기반 HTTP 요청. `.then(res => …)`, `.catch(err => …)` | `axios({ method:'get', url:`${API_URL}/api/v1/articles/` })` | 44~45, 83 |
| `res.data` | 서버 응답 본문(JSON을 파싱한 JS 객체/배열) | `articles.value = res.data` | 45, 71 |
| `err.response.data` | 실패 응답(예: 400)의 본문 | `.catch(err => console.log(err.response.data))` | 83 |
| `defineStore('article', () => {...}, { persist: true })` | Pinia setup store + 영속 저장(Local Storage) | `useArticleStore` | 29, 71 |
| `onMounted(() => {...})` | 컴포넌트 DOM 마운트 직후 실행 → API 호출 | `onMounted(() => { store.getArticles() })` | 46 |
| `RouterLink :to="{ name, params }"` | 이름 있는 라우트로 이동 링크 | `{ name:'DetailView', params:{ id: article.id } }` | 36, 74, 80 |
| 동적 경로 `/articles/:id` | 경로 변수 | `path:'/articles/:id'` | 73 |
| `useRoute()` | 현재 라우트 정보. `route.params.id` | `route.params.id` | 75 |
| `useRouter()` | 라우터 인스턴스. `router.push({ name })` | `router.push({ name:'ArticleView' })` | 83 |
| `v-model.trim` | 양방향 바인딩 + 앞뒤 공백 제거 | `v-model.trim="title"` | 81 |
| `@submit.prevent="fn"` | submit 기본 동작 취소 후 함수 호출 | `<form @submit.prevent="createArticle">` | 84 |
| `defineProps({ article: Object })` | 부모가 내려준 props 정의 | ArticleListItem | 40 |
| `CORS_ALLOWED_ORIGINS` | Django에서 허용할 출처 목록(프로토콜+호스트+포트) | `'http://localhost:5173'` | 65 |
| `'corsheaders'` / `CorsMiddleware` | INSTALLED_APPS 등록 / CommonMiddleware보다 위에 | `'corsheaders.middleware.CorsMiddleware'` | 65 |
| `Access-Control-Allow-Origin` | 서버가 응답에 붙이는 CORS 허가 헤더 | `Access-Control-Allow-Origin: http://localhost:5173` | 61, 67 |
| Preflight(`OPTIONS`) | 본 요청 전 사전 허용 확인 | JSON POST 전 자동 발생 | 85~86 |
| 개발 명령 | `python -m venv venv`, `source venv/Scripts/activate`, `pip install -r requirements.txt`, `python manage.py makemigrations/migrate/loaddata articles.json/runserver`, `npm install`, `npm install axios`, `npm run dev` | | 18~20, 31, 44 |

## 직접 만든 예제 [보충]
교재 흐름을 한 번에 요약한 최소 예. (교재와 같은 SFC/Pinia setup store 방식)
```js
// stores/articles.js
import { ref } from 'vue'
import { defineStore } from 'pinia'
import axios from 'axios'

export const useArticleStore = defineStore('article', () => {
  const articles = ref([])
  const API_URL = 'http://127.0.0.1:8000'

  const getArticles = function () {
    axios({ method: 'get', url: `${API_URL}/api/v1/articles/` })
      .then(res => { articles.value = res.data })
      .catch(err => console.log(err))
  }
  return { articles, API_URL, getArticles }
}, { persist: true })
```
```python
# Django settings.py (CORS 해결 3종 세트)
INSTALLED_APPS = [..., 'corsheaders', ...]
MIDDLEWARE = ['django.middleware.security.SecurityMiddleware',
              'django.contrib.sessions.middleware.SessionMiddleware',
              'corsheaders.middleware.CorsMiddleware',      # CommonMiddleware보다 위
              'django.middleware.common.CommonMiddleware', ...]
CORS_ALLOWED_ORIGINS = ['http://127.0.0.1:5173', 'http://localhost:5173']
```

## 헷갈리기 쉬운 점
1. **CORS 에러는 서버 장애가 아니다.** DRF는 200으로 정상 응답했고(48쪽), 응답을 JS에 넘기지 않은 것은 브라우저(50쪽). 그래서 Postman·주소창에서는 잘 되는데 Vue(axios)에서만 실패한다.
2. **해결 위치는 Vue가 아니라 Django(서버).** 서버가 `Access-Control-Allow-Origin`을 붙여야 한다(62쪽).
3. **출처 = Protocol + Host + Port.** Path는 무관. `localhost`와 `127.0.0.1`은 서로 다른 Host이므로 둘 다 `CORS_ALLOWED_ORIGINS`에 등록(65쪽). 포트가 5174로 바뀌면 다시 에러(TIP).
4. **`CorsMiddleware` 위치**: `CommonMiddleware`보다 위.
5. **`articles/` 요청이 두 번(OPTIONS → POST)** 보이는 것은 정상(Preflight). GET만 쓸 때는 보이지 않는다.
6. **`useRoute` vs `useRouter`**: `useRoute()` = 현재 경로 정보(`params.id`), `useRouter()` = 이동(`push`). 확인 문제 8번·10번이 이를 묻는다.
7. **영속 저장(persist)**: 새로고침 시 Local Storage 값이 먼저 보이지만 `onMounted` 요청 후 서버 값으로 교체되므로 기준은 항상 서버(71쪽).
8. **`ref(null)` + `v-if`**: 단일 조회 데이터는 응답 도착 전 `null`이므로 `v-if="article"`로 감싼다(76쪽).
9. 스켈레톤은 **주석 해제 방식**(DRF)과 **직접 작성 방식**(Vue)이 다르다(9, 22쪽).

## 확인 문제 원문 (88~90쪽)
머리글: "각 문제에 올바른 답안을 생각해봅시다"
1. (88쪽) 다른 출처의 리소스 공유를 막는 브라우저 보안 정책은? — a) CORS b) SOP c) API d) JSON
2. (88쪽) SOP 제한을 완화하여 다른 출처 간 리소스 공유를 허용하는 정책은? — a) CORS b) SOP c) DRF d) DOM
3. (88쪽) Django에서 CORS 설정을 위해 등록해야 하는 앱은? — a) django-cors-headers b) django-rest-framework c) django-axios d) django-vue
4. (88쪽) DRF 서버에 비동기 요청을 보내는 Pinia의 구성 요소는? — a) state b) getters c) actions d) plugins
5. (89쪽) DRF view에서 JSON 데이터를 응답하기 위해 사용하는 것은? — a) render() b) redirect() c) HttpResponse() d) Response()
6. (89쪽) Django에서 CORS를 허용할 출처를 등록하는 설정은? — a) ALLOWED_HOSTS b) CORS_ALLOWED_ORIGINS c) INSTALLED_APPS d) CSRF_TRUSTED_ORIGINS
7. (89쪽) 컴포넌트가 마운트될 때 API 요청을 보내는 훅은? — a) onUpdated b) onCreated c) onMounted d) onBeforeMount
8. (89쪽) 상세 페이지에서 URL의 id 값을 가져오는 방법은? — a) useRouter().params.id b) useRoute().params.id c) defineProps().id d) this.$route.id
9. (90쪽) 게시글 생성 시 DRF 서버에 보내는 HTTP 메서드는? — a) GET b) POST c) PUT d) DELETE
10. (90쪽) 게시글 생성 성공 후, 목록 페이지로 이동하는 방법은? — a) router.push({ name: 'ArticleView' }) b) route.push({ name: 'ArticleView' }) c) location.href = '/' d) window.reload()

## 정답과 해설 (91쪽)
요약 줄: 1. b) SOP 2. a) CORS 3. a) django-cors-headers 4. c) actions 5. d) Response() 6. b) CORS_ALLOWED_ORIGINS 7. c) onMounted 8. b) useRoute().params.id 9. b) POST 10. a) router.push({ name: 'ArticleView' })

| 번호 | 정답 | 해설(교재 요지) |
|---|---|---|
| 1 | b) SOP | 동일 출처 정책(SOP)은 다른 출처에서 받은 응답을 스크립트가 읽지 못하도록 막는 보안 정책 |
| 2 | a) CORS | CORS(교차 출처 리소스 공유)는 서버가 허용한 출처에 한해 리소스 접근을 허용하는 정책 |
| 3 | a) django-cors-headers | django-cors-headers 라이브러리를 설치하고 앱과 미들웨어에 등록하여 사용 |
| 4 | c) actions | actions 내에서 Axios 같은 HTTP 클라이언트를 사용해 외부 API에 비동기 요청을 보냄 |
| 5 | d) Response() | DRF의 Response는 serializer 데이터를 요청에 맞는 형식(JSON 등)으로 변환하여 응답 |
| 6 | b) CORS_ALLOWED_ORIGINS | 이 설정에 등록한 출처(프로토콜·호스트·포트)의 요청에만 CORS 헤더를 붙여 응답 |
| 7 | c) onMounted | onMounted 훅은 컴포넌트가 DOM에 렌더링된 직후 실행되며 초기 데이터 로드에 적합 |
| 8 | b) useRoute().params.id | useRoute 함수는 현재 경로의 파라미터 등 라우트 정보에 접근할 수 있게 해줌 |
| 9 | b) POST | 새로운 리소스를 생성하기 위해서는 서버에 POST 메서드로 데이터를 전송해야 함 |
| 10 | a) router.push({ name: 'ArticleView' }) | useRouter로 가져온 router 인스턴스의 push 메서드를 사용하여 프로그래밍 방식으로 이동 |

## 활동 정리 (92~97쪽)
- **핵심 키워드 표(92):**
  | 개념 | 설명 | 예시 |
  |---|---|---|
  | CORS | 다른 출처의 리소스 공유를 허용 | Django corsheaders 설정 |
  | SOP | 동일 출처의 응답만 스크립트가 읽도록 허용 | 다른 출처 API 응답 읽기 차단 |
  | Response | DRF view에서 데이터를 응답 | `return Response(serializer.data)` |
  | axios | Promise 기반 HTTP 요청 라이브러리 | `axios({ method: 'get', url })` |
  | onMounted | 컴포넌트가 화면에 그려진 뒤 실행 | `onMounted(() => store.getArticles())` |
  | Pinia action | Axios로 DRF 서버에 데이터 요청 | `store.getArticles()` |
  | 동적 세그먼트 | `useRoute`로 URL 파라미터 조회 | `route.params.id` |
- **요약 및 정리 1(93):** 동일 출처 정책(SOP) = 웹 브라우저의 기본 보안 정책, 한 출처(Origin)에서 로드된 문서·스크립트가 다른 출처 리소스와 상호작용하는 것을 제한. '출처'는 프로토콜·호스트·포트 번호의 조합. CORS = SOP 제한을 완화하기 위한 정책으로 서버가 특정 출처의 요청을 허용하도록 설정. 서버가 응답 헤더에 `Access-Control-Allow-Origin` 같은 정보를 포함해 브라우저에게 다른 출처의 요청을 허용한다고 알리는 정책.
- **전체 게시글 조회(94):** ArticleView가 마운트될 때 `getArticles` 액션을 호출해 모든 게시글 데이터 받기 / ArticleList 컴포넌트는 store의 `articles` 배열을 `v-for`로 순회 / 각 게시글 데이터를 ArticleListItem 자식 컴포넌트에 props로 전달해 목록 출력.
- **단일 게시글 조회(95):** 동적 라우팅: `router/index.js`에 `/articles/:id` 같은 동적 경로 설정. 페이지 이동: ArticleListItem에서 각 게시글의 고유 id를 포함한 RouterLink를 만들어 상세 페이지 이동 링크 생성. 데이터 조회: DetailView가 마운트되면 `useRoute()`로 URL의 id 파라미터 값을 가져오고, 이 id로 DRF 서버에 특정 게시글 하나의 데이터를 요청해 받아와 화면에 렌더링.
- **게시글 작성(96):** 폼 작성: CreateView에서 `v-model`로 `<input>`과 `<textarea>` 값을 반응형 변수와 양방향 바인딩. 데이터 전송: form을 제출(`@submit.prevent`)하면 `createArticle` 함수가 호출, 이 함수는 axios로 title과 content를 담아 DRF 서버에 POST 요청. 페이지 이동: 생성이 성공하면 `useRouter()`의 `push` 메서드로 사용자를 게시글 목록 페이지로 이동.
- **학습 시작 질문 정답(97):** "'게시글 목록 보기' 버튼을 클릭하면, 데이터는 어떤 과정을 거쳐 화면에 나타날까요?" — 1. Vue에서 시작해 **Axios**를 통해 DRF 서버로 전달 2. 이때 **CORS**라는 보안 확인 절차 3. DRF는 요청받은 데이터를 처리 후 **JSON** 형태로 응답 4. **Pinia**가 응답받은 데이터를 중앙 저장소(store)에 저장하고, 컴포넌트는 이 데이터를 화면에 렌더링. 각 과정을 직접 구현하며 필요한 기술을 학습했고, 프론트엔드(Vue)와 백엔드(Django)를 연결해 하나의 완전한 웹 애플리케이션을 만들었다.
- **마무리(98):** "감사합니다" 슬라이드.

## 한계·신뢰도
- 모든 쪽을 스크린샷(708x400 영역)으로 읽음. 코드가 작은 스크린샷 내부 이미지(Postman 화면, devtools 콘솔의 세부 문자열, fixtures JSON 세부 값, DB 테이블 내용)는 해상도 한계로 세부 값은 개략만 확인함.
- [보강조사 결과] 85쪽 DB 화면의 hello/world/id 4 행, 83쪽 `err.response.data` 박스 문장은 재확인으로 확정함. 85쪽 DB 테이블의 시각(created_at/updated_at) 값, 77쪽 작성시간·수정시간(원본이 흐림 처리), 20쪽 Postman 화면의 작은 글씨, 48쪽 서버 로그의 IP·시각(원본이 모자이크 처리)은 교재 자체가 판독 불가라 기록하지 않음.
- 이번 보강조사에서 1~98쪽을 다시 한 쪽씩 넘겨 기존 노트와 대조했고, 본문·코드·퀴즈는 기존 기록이 거의 정확했음. 수정한 것은 10쪽 model의 `user = models.ForeignKey(` 줄이 실제로는 `#` 주석이라는 점, 17·23쪽의 폴더 트리 세부, 28쪽 `…` 표시, 66·70쪽 콘솔 출력 세부, 83·85쪽 박스·화면 세부.
- `[보충]` 표시 외의 내용은 모두 교재 본문. 예제 코드는 교재 코드를 그대로 따르되 주석 처리 표기는 괄호 설명으로 대체함.

## 읽은 쪽
읽은 쪽: 1~98 전부 (1차 조사 + 보강조사에서 1~98쪽을 순서대로 하나씩 다시 넘기며 확인. 코드·퀴즈·정답 쪽은 scale 1로 재확인. 남은 [확인 필요] 없음).
