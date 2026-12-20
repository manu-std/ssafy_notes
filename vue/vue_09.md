# 9. 16기_파이썬_1209_오전_Vue_with_DRF_02_Auth_with_DRF  (정밀 검토판)

> 검토 범위: 전체 69쪽 중 1~69쪽을 모두 넘겨 가며 확인함. 쪽수는 뷰어의 "n / 69" 번호 기준(슬라이드 하단 인쇄 번호와 일치).
> 이 권은 Vue 코드가 아니라 **백엔드(Django REST Framework) 인증·권한 설정** 중심이다. 예제 코드는 Python/Django(교재 방식)로 쓴다. Vue 쪽은 "토큰을 저장해 Authorization 헤더로 보낸다"는 역할 설명과 58쪽의 401 확인 화면만 나온다.

## 한 줄 요약
DRF에서 **인증(누구인가: 401)** 과 **권한(해도 되는가: 403)** 을 구분하고, `TokenAuthentication` + `dj-rest-auth`(+`registration`)로 회원가입/로그인/로그아웃 API와 토큰(key)을 발급받아 `Authorization: Token <key>` 헤더로 보내며, `DEFAULT_PERMISSION_CLASSES` 또는 `@permission_classes`로 `IsAuthenticated` 등 권한을 설정하고 `serializer.save(user=request.user)`로 작성자를 연결한다.

## 전체 흐름 (쪽 순서)
| 쪽 | 내용 |
|---|---|
| 1 | 표지 (Vue with DRF 02 "Auth with DRF") |
| 2 | 목차 |
| 3~4 | 학습 시작 질문(Vue/DRF 역할 분담), 학습 목표 7개 |
| 5 | 섹션 제목: 인증 with DRF |
| 6~9 | 사전 준비 1~4/4 (User 외래키 주석 해제, read_only_fields, perform save(user=...), DB 초기화) |
| 10~14 | 인증: 복습(인증의 필요성), DRF에서의 인증, 401/403, 401 vs 403 판단 흐름 |
| 15~19 | 인증 정책 설정(전역/View별), DRF 인증 체계 4종 |
| 20 | TokenAuthentication 소개 |
| 21~25 | Token 인증 설정(적용 3단계, 전역 설정, INSTALLED_APPS, migrate, 토큰 인증 흐름 그림) |
| 26~33 | Dj-Rest-Auth 라이브러리(설치/URL, Registration 설정 4단계) |
| 34~42 | Token 발급 4단계, Token 활용(Postman), 헤더 형식, DB 확인 |
| 43~52 | 권한 with DRF: 권한 정책 설정(전역/View별), 권한 클래스 4종 |
| 53~58 | IsAuthenticated 설정, 권한 활용하기 1~4/4 |
| 59 | 실습 목록 |
| 60~63 | 확인 문제 10개와 정답·해설 |
| 64~68 | 활동 정리 |
| 69 | 마무리 ("감사합니다") |

## 핵심 개념 (쪽수 포함)

### A. 학습 시작·목표 (3~4쪽)
- **학습 시작 질문(3):** "사용자 인증을 구현할 때, 프론트엔드(Vue)와 백엔드(DRF)는 각각 어떤 역할을 나눠 맡아야 할까요?"
  1. **DRF(백엔드):** 사용자 정보를 검증하고, 안전한 토큰을 발급하며, 어떤 요청이 허가되는지 권한 규칙을 정함.
  2. **Vue(프론트엔드):** 로그인 폼을 제공하고, 발급받은 토큰을 저장하며, 보호된 요청을 보낼 때 토큰을 함께 전송함.
  - 이 역할을 이해하고 인증 과정을 학습하며, 더 나아가 인증 후 사용자별 권한을 확인하는 방법도 알아본다.
- **학습 목표(4):** ① DRF의 토큰 기반 인증 시스템 동작 방식 이해 ② dj-rest-auth로 인증 관련 API 엔드포인트 구성 ③ 로그인 API 요청으로 DRF가 발급하는 인증 토큰 받기 ④ 발급받은 토큰을 Authorization 헤더에 담아 요청 보내기 ⑤ DRF의 권한(Permission) 개념과 401, 403 에러 이해 ⑥ `@permission_classes`로 특정 view에 대한 접근 권한 설정 ⑦ 게시글 등 데이터를 생성할 때 현재 인증된 사용자와 연결.

### B. 사전 준비 (6~9쪽)
- **1/4 (6):** 인증 로직 진행을 위해 User 모델 관련 코드를 활성화. `articles/models.py`의 `user` ForeignKey 필드 주석 해제.
  ```python
  class Article(models.Model):
      user = models.ForeignKey(
          settings.AUTH_USER_MODEL, on_delete=models.CASCADE
      )
      title = models.CharField(max_length=100)
      content = models.TextField()
      created_at = models.DateTimeField(auto_now_add=True)
      updated_at = models.DateTimeField(auto_now=True)
  ```
- **2/4 (7):** serializers의 `read_only_fields` 주석 해제. 말풍선: `read_only_fields` = 사용자가 수정하면 안 되는 필드.
  ```python
  class ArticleSerializer(serializers.ModelSerializer):
      class Meta:
          model = Article
          fields = '__all__'
          read_only_fields = ('user',)
  ```
- **3/4 (8):** `article_list` view에서 게시글 생성 시 user 정보도 저장되도록 주석 해제. `# serializer.save()`는 주석 처리하고 `serializer.save(user=request.user)`를 활성화. (이 슬라이드에서 `# @permission_classes([IsAuthenticated])`는 아직 주석 상태.)
  ```python
  @api_view(['GET', 'POST'])
  # @permission_classes([IsAuthenticated])
  def article_list(request):
      ...
      elif request.method == 'POST':
          serializer = ArticleSerializer(data=request.data)
          if serializer.is_valid(raise_exception=True):
              # serializer.save()
              serializer.save(user=request.user)
              return Response(serializer.data, status=status.HTTP_201_CREATED)
  ```
- **4/4 (9): DB 초기화** — 1) `db.sqlite3` 삭제(그리고 migrations 파일 삭제, 스크린샷에서 `accounts/migrations/0001_initial.py`와 articles 쪽 파일이 강조됨) 2) Migration 과정 재진행 3) fixtures의 `articles.json`은 user 정보가 없으므로 `loaddata` 불가.
  - 노트: 기존 게시글에는 작성자(user)가 없음 → user는 비워 둘 수 없어 `makemigrations`에서 기본값을 요구 → DB를 새로 만들어 진행.
  - 노트: 초기화 후 게시글이 0개라 목록 조회 시 404(`get_list_or_404`) → 게시글 작성(39쪽) 후 확인.

### C. 인증 (10~14쪽)
- **[복습] 인증의 필요성 (11):** 클라이언트와 서버 간의 상태 정보를 유지하기 위해서 쿠키와 세션을 사용. 하지만 클라이언트와 서버는 사용자를 식별하지 못하고 있는 상태 → 사용자를 식별하기 위해 필요한 과정이 **인증(Authentication)**. 다양한 인증이 존재: 아이디와 비밀번호, 소셜 로그인(OAuth), 생체인증. Django는 사용자 인증과 관련된 가장 중요하고 기본적인 뼈대(Django Authentication System)를 제공.
- **DRF에서의 인증 (12):**
  - 인증은 **항상 view 함수 시작 시, 다른 코드의 진행이 허용되기 전에 실행**됨.
  - 수신 요청을 해당 요청의 사용자 또는 해당 요청이 서명된 토큰(token)과 같은 자격 증명 자료와 연결.
  - 이후 인증이 완료된 해당 자격 증명을 사용하여 **권한 및 제한 정책을 확인**하고, 요청을 허용해야 하는지를 결정.
  - 박스: **권한(permissions)** = 요청에 대한 접근 허용 또는 거부 여부를 결정.
  - **TIP:** 인증 자체로는 들어오는 요청을 허용하거나 거부할 수 없고, 단순히 요청에 사용된 자격 증명을 식별한다는 점에 유의.
  - 참고 URL: https://www.django-rest-framework.org/api-guide/authentication/
- **승인되지 않은 응답 및 금지된 응답 (13):** 인증되지 않은 요청이 권한을 거부하는 경우 두 가지 오류 코드로 응답.
  1. **HTTP 401 Unauthorized:** "요청에 유효한 인증 자격 증명(Authentication Credentials)이 없어 사용자를 식별할 수 없음"을 의미(누구인지를 증명할 자료가 없음).
  2. **HTTP 403 Forbidden (Permission Denied):** 서버에 요청이 전달되었지만, 권한 때문에 거부되었다는 것을 의미. 401과 다른 점은 서버는 클라이언트가 누구인지 알고 있음.
  - 노트: 이 수업은 **Token 인증 → 로그인하지 않은 요청은 401**. **Session 인증만 쓰는 프로젝트는 로그인하지 않은 요청도 403**으로 응답(인증 방식에 따라 달라짐).
- **401 vs 403 판단 흐름 (14):** 요청은 **인증 → 권한 → view 순서**로 검사. 토큰이 없으면 익명 사용자로 통과하고, 거부는 권한 단계가 결정.

| 요청 | ① 인증 단계(누구인가?) | ② 권한 단계(해도 되나?) | 결과 |
|---|---|---|---|
| Authorization 헤더 없음 | 거부하지 않음, 익명 사용자로 통과 | `IsAuthenticated`: 로그인 안 함 ⇒ 거부 | **401** Unauthorized |
| 잘못된 토큰(`Token 1234...`) | 토큰 검증 실패, 그 자리에서 바로 거부 | (권한 단계까지 가지 않음) | **401** Invalid token |
| 올바른 토큰(일반 사용자) | `request.user` = 토큰 주인 | `IsAdminUser`: 관리자가 아님 ⇒ 거부 | **403** Forbidden |
| 올바른 토큰(일반 사용자) | `request.user` = 토큰 주인 | `IsAuthenticated`: 로그인 됨 ⇒ 통과 | view 실행 (200/201) |
  - 하단 "회사 출입" 비유: **401 = 출입증이 없거나 위조**, **403 = 출입증은 확인, 서비스 권한 없음**.
  - 노트: IsAdminUser 실습(56쪽)에서 로그인한 일반 사용자는 403, 헤더를 빼면 401이 나오는 이유를 확인.

### D. 인증 정책 설정 (15~20쪽)
- **방법 2가지 (16):** 1. 전역 설정 2. View 함수 별 설정.
- **1. 전역 설정 (17):** 프로젝트 전체에 적용되는 기본 인증 방식을 정의. `DEFAULT_AUTHENTICATION_CLASSES` 사용. **기본값: `SessionAuthentication`과 `BasicAuthentication`**.
  ```python
  REST_FRAMEWORK = {
      'DEFAULT_AUTHENTICATION_CLASSES': [
          'rest_framework.authentication.BasicAuthentication',
          'rest_framework.authentication.TokenAuthentication',
      ],
  }
  ```
  - **TIP:** 기본값 Session은 브라우저 쿠키(sessionid)로 인증 → POST 등에는 CSRF 토큰도 함께 보내야 함. 이 수업은 Token(23쪽에서 설정): 헤더에 직접 담아 보냄 → 쿠키/CSRF 처리 불필요, Vue(5173)와 Django(8000)처럼 출처가 서로 다른 프로젝트에 적합.
- **2. View 함수 별 설정 (18):** `authentication_classes` 데코레이터로 개별 view에 지정하여 재정의. 박스: 데코레이터 = 기존 함수를 감싸 특별한 기능을 추가하는 함수.
  ```python
  from rest_framework.decorators import authentication_classes
  from rest_framework.authentication import TokenAuthentication, BasicAuthentication

  @api_view(['GET', 'POST'])
  @authentication_classes([TokenAuthentication, BasicAuthentication])
  def article_list(request):
      pass
  ```
- **DRF가 제공하는 인증 체계 4종 (19):**
  1. **BasicAuthentication:** 요청마다 사용자 이름과 비밀번호를 Base64로 인코딩하여 Authorization 헤더에 담아 보내는 방식.
  2. **TokenAuthentication** (슬라이드에서 강조·체크 표시): 로그인 시 발급받은 고유한 토큰(Token)을 Authorization 헤더에 담아 요청함으로써 사용자를 인증하는 방식.
  3. **SessionAuthentication:** 장고의 기본 세션 시스템을 활용하여, 브라우저가 보내는 sessionid 쿠키를 통해 사용자를 인증하는 방식.
  4. **RemoteUserAuthentication:** 웹 서버 등 외부 시스템이 이미 처리한 인증 결과를 신뢰하고, 전달받은 사용자 이름으로 사용자를 인증하는 방식.
- **TokenAuthentication (20):** token 기반 HTTP 인증 체계. 로그인 시 발급받은 고유한 토큰을 Authorization 헤더에 담아 요청함으로써 사용자를 인증하는 방식. 기본 데스크톱 및 모바일 클라이언트와 같은 클라이언트-서버 설정에 적합. 서버가 인증된 사용자에게 토큰을 발급하고, 사용자는 **매 요청마다** 발급받은 토큰을 요청과 함께 보내 인증 과정을 거침. 박스: **token** = 인증 후 발급되는, 사용자의 신원이나 권한을 증명하는 값. 참고 URL: `.../api-guide/authentication/#tokenauthentication`.

### E. Token 인증 설정 (21~25쪽)
- **적용 과정 3단계 (22):** 1. 인증 클래스 설정 2. `INSTALLED_APPS` 추가 3. Migrate 진행.
- **1. 인증 클래스 설정 (23):** TokenAuthentication 활성화 코드 주석 해제 → 전역 인증 정책을 Token 방식으로 설정.
  ```python
  # my_api/settings.py
  REST_FRAMEWORK = {
      # Authentication
      'DEFAULT_AUTHENTICATION_CLASSES': [
          'rest_framework.authentication.TokenAuthentication',
      ],
      # permission
      # 'DEFAULT_PERMISSION_CLASSES': [
      #     'rest_framework.permissions.AllowAny',
      # ],
  }
  ```
- **2. INSTALLED_APPS 추가 (24):** `rest_framework.authtoken` 주석 해제.
  ```python
  INSTALLED_APPS = [
      'articles',
      'accounts',
      'rest_framework',
      'rest_framework.authtoken',
      ...
  ]
  ```
- **3. Migrate 진행 (24):** `$ python manage.py migrate`. 출력: `Apply all migrations: accounts, admin, articles, auth, authtoken, contenttypes, sessions`, `authtoken.0001_initial`, `0002_auto_20160226_1747`, `0003_tokenproxy`, `0004_alter_tokenproxy_options` 모두 OK.
- **토큰 인증 방식 과정 정리 (25) 그림:** 1. 사용자 로그인(브라우저→Django) 2. 사용자 확인(Django↔DB) 3. Token 발급 4. 응답(+Token) 5. 데이터 요청(+Token) 6. Token 검증 7. 응답(+요청 데이터).

### F. Dj-Rest-Auth 라이브러리 (26~33쪽)
- **Dj-Rest-Auth (27):** 회원가입, 로그인/로그아웃, 비밀번호 재설정, 소셜 로그인 등 다양한 인증 관련 기능을 API 엔드포인트로 제공하는 라이브러리. `dj-rest-auth`는 `django.contrib.auth`를 **대체하는 것이 아니라**, 그 위에 만들어져 기능을 확장. 인증 기능을 **RESTful API로 제공**. 문서: https://dj-rest-auth.readthedocs.io/en/latest/
- **설치 및 적용 1/2 (28):** 설치(사전에 설치되어 있음) `$ pip install dj-rest-auth`. 추가 App 주석 해제:
  ```python
  INSTALLED_APPS = [
      'articles', 'accounts', 'rest_framework',
      'rest_framework.authtoken',
      'dj_rest_auth',
      ...
  ]
  ```
- **2/2 (29):** 추가 URL 주석 해제.
  ```python
  # my_api/urls.py
  urlpatterns = [
      path('admin/', admin.site.urls),
      path('api/v1/', include('articles.urls')),
      path('accounts/', include('dj_rest_auth.urls')),
      # path('accounts/signup/', include('dj_rest_auth.registration.urls')),
  ]
  ```
- **Registration(등록) 기능 추가 설정 1/4 (30):** 이전에 설치한 dj-rest-auth는 API 인터페이스를 제공하는 역할을 담당하며, **실제 로직 실행을 담당할 라이브러리를 추가로 설치**. 패키지 추가 설치(사전에 설치되어 있음): `$ pip install 'dj-rest-auth[with-social]'`. 참고: `.../getting-started/installation/#registration-optional`
- **2/4 (31):** 추가 App 주석 해제 + `SITE_ID = 1`.
  ```python
  INSTALLED_APPS = [
      ...
      'django.contrib.sites',
      'allauth',
      'allauth.account',
      'allauth.socialaccount',
      'dj_rest_auth.registration',
      ...
  ]
  SITE_ID = 1
  ```
  - **TIP (SITE_ID):** 사이트의 주소 정보를 찾는 데 사용하며, DB의 Site 테이블에서 설정한 ID 값에 매치되는 주소를 사용. `INSTALLED_APPS` 목록의 `'django.contrib.sites'`가 `django_site` 테이블을 자동으로 생성.
- **3/4 (32):** 관련 설정 코드 주석 해제.
  ```python
  MIDDLEWARE = [
      ...
      'allauth.account.middleware.AccountMiddleware',
  ]
  ```
- **4/4 (33):** 추가 URL 주석 해제 후 Migrate.
  ```python
  urlpatterns = [
      ...
      path('accounts/signup/', include('dj_rest_auth.registration.urls')),
  ]
  ```
  `$ python manage.py migrate` (출력: `Operations to perform: Apply all migrations: account, accounts, admin, articles, auth, authtoken, contenttypes, sessions, sites, socialaccount`, `Running migrations:` 아래 모두 OK). 작은 로그에서 읽은 마이그레이션 이름(근사): `account.0001_initial`, `0002_email_max_length`, `0003_alter_emailaddress_create_unique_verified_email`, `0004_alter_emailaddress_drop_unique_email`, `0005_emailaddress_idx_upper_email`, `0006_emailaddress_lower`, `0007_emailaddress_idx_email`, `0008_emailaddress_unique_primary_email_fixup`, `0009_emailaddress_unique_primary_email`, `sites.0001_initial`, `sites.0002_alter_domain_unique`, `socialaccount.0001_initial`, `0002_token_max_length`, `0003_extra_data_default_dict`, `0004_app_provider_id_settings`, `0005_socialtoken_nullable_app`, `0006_alter_socialaccount_extra_data` …

### G. Token 발급 및 활용 (34~42쪽)
- **Token 발급 1/4 (35):** 회원 가입 및 로그인을 진행하여 토큰 발급 테스트. "라이브러리 설치로 인해 추가 된 URL 목록 확인": `http://127.0.0.1:8000/accounts/` → "Page not found (404)" 화면(Request Method: GET, Request URL: http://127.0.0.1:8000/accounts/)의 "Using the URLconf defined in my_api.urls, Django tried these URL patterns, in this order:" 목록에서 확인. 목록 순서: 1 `admin/`, 2 `api/v1/`, 그다음 **빨간 박스로 강조된 6개** = `accounts/ password/reset/$ [name='rest_password_reset']`, `accounts/ password/reset/confirm/$ [name='rest_password_reset_confirm']`, `accounts/ login/$ [name='rest_login']`, `accounts/ logout/$ [name='rest_logout']`, `accounts/ user/$ [name='rest_user_details']`, `accounts/ password/change/$ [name='rest_password_change']`, 박스 밖 마지막 줄 `accounts/signup/`. 하단 "The current path, accounts/, didn't match any of these." 및 DEBUG=True 안내문. 그림 캡션 "[그림3_Vue_Vue with DRF 02_라이브러리 설치 후 추가된 URL]" (캡션은 작은 글씨라 근사). (스크린샷이 작아 `$` 표기 등 세부 글자는 근사 판독.)
- **2/4 (36):** 회원 가입 진행(DRF 페이지 하단 회원 가입 form 사용) `http://127.0.0.1:8000/accounts/signup/` (Register 화면, 필드: Username, Email, Password1, Password2).
- **3/4 (37):** 로그인 진행(DRF 페이지 하단 로그인 form 사용) `http://127.0.0.1:8000/accounts/login/` (Login 화면, 필드: Username, Email, Password).
- **4/4 (38):** 로그인 성공 후 DRF로부터 발급받은 Token 확인(응답 `HTTP 200 OK`, `{"key": "..."}`). **이제 이 Token을 Vue에서 별도로 저장하여 매 요청마다 함께 보내야 함**(빨간 글씨).
  - **TIP:** DRF 기본 Token은 **만료 기간이 없음** → 로그아웃 전까지 계속 유효. 로그아웃(`accounts/logout/`)하면 DB에서 Token 삭제 → 같은 토큰으로 요청하면 401 (Invalid token). 토큰은 비밀번호와 같으므로 실제 서비스는 **HTTPS로만** 전송.
- **Token 활용 1/2 (39):** 게시글 작성 과정을 통해 Token 사용 방법 익히기. Postman으로 게시글 작성 요청: `http://127.0.0.1:8000/api/v1/articles/`, Body → form-data에 게시글 제목(title)과 내용(content) 입력.
  - 노트: **Headers 없이 먼저 보내면 500 에러** — 익명 사용자는 작성자(user)로 저장될 수 없기 때문(`Cannot assign "AnonymousUser": "Article.user" ...`). → 로그인한 사용자만 작성하도록 막는 것이 권한 설정. 슬라이드 원문 표기는 "(43번 페이지)"(재확인함). 실제 43쪽은 "권한 with DRF" 섹션 제목 쪽이고 권한 설정 본문은 45~47쪽이므로 교재 쪽수 표기 오차로 보임. Postman 요청 화면: POST, URL `http://127.0.0.1:8000/api/v1/articles/`, Body > form-data에 key `title`(값 "제목"류), `content` 입력 행 2개.
- **Token 활용 2/2 (40):** Headers에 발급받은 Token 작성 후 요청 성공 확인. **Key: `"Authorization"`, Value: `"Token 토큰 값"`**(빨간 글씨). Postman Headers 탭에 추가한 화면과 성공 응답.
- **클라이언트가 Token으로 인증 받는 방법 (41):** 1. `"Authorization"` HTTP Header에 포함 2. 키 앞에는 문자열 `"Token"`이 와야 하며 **"공백"으로 두 문자열을 구분**해야 함. DRF 문서 인용 화면: `Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b` (공백 필수 표시).
  - 노트: **공백이 없으면 토큰으로 인식하지 못해 토큰 없는 요청(익명 사용자)으로 처리**됨 → 권한 설정 후에는 401 `"Authentication credentials were not provided."` / 토큰을 넣었는데 이 메시지가 보이면 공백부터 확인.
  - 참고: `.../api-guide/authentication/#tokenauthentication`
- **Token 데이터 확인 (42):** Django DB → `authtoken_token` 테이블 확인(DB Browser for SQLite 화면: 컬럼 `key`, `created`, `user_id`; 1행, user_id=1). 좌측 테이블 목록에 `account_emailaddress`, `account_emailconfirmation`, `accounts_user`, `accounts_user_groups`, `accounts_user_user_permissions`, `articles_article`, `auth_group`, `auth_group_permissions`, `auth_permission`, `authtoken_token`, `django_admin_log`, `django_content_type`, `django_migrations` 등(20 tables)이 보임. **발급 받은 Token을 인증이 필요한 요청마다 함께 보내야 함을 기억.**

### H. 권한 with DRF (43~52쪽)
- **권한 정책 설정 2가지 (45):** 1. 전역 설정 2. View 함수 별 설정.
- **1. 전역 설정 (46):** 프로젝트 전체에 적용되는 기본 권한 방식을 정의. `DEFAULT_PERMISSION_CLASSES` 사용. **기본값: `rest_framework.permissions.AllowAny`**.
  ```python
  REST_FRAMEWORK = {
      'DEFAULT_PERMISSION_CLASSES': [
          'rest_framework.permissions.IsAuthenticated',
      ],
  }
  ```
- **2. View 함수 별 설정 (47):** `permission_classes` 데코레이터 사용, 개별 view에 지정하여 재정의.
  ```python
  from rest_framework.decorators import permission_classes
  from rest_framework.permissions import IsAuthenticated

  @api_view(['GET', 'POST'])
  @permission_classes([IsAuthenticated])
  def article_list(request):
      pass
  ```
- **DRF가 제공하는 권한 정책 (48):** 1. `IsAuthenticated`: 인증된(로그인한) 사용자만 접근 허용 2. `IsAdminUser`: 스태프 권한(`is_staff=True`)을 가진 관리자 사용자만 접근 허용 3. `IsAuthenticatedOrReadOnly`: 인증된 사용자는 모든 요청(읽기/쓰기) 허용, 비인증 사용자는 읽기 전용 요청만 허용 4. `AllowAny`: 아무런 제한 없이 모든 사용자의 접근 허용 5. `…` (말줄임, 그 외 클래스 더 있음 — 교재는 나열 생략) 참고: `https://www.django-rest-framework.org/api-guide/permissions/#api-reference`

| 클래스 | 개념 | 특징·적합한 곳 (쪽) |
|---|---|---|
| `IsAuthenticated` | 인증된 사용자만 접근 허용, 인증되지 않은 사용자의 모든 요청 거부 | `request.user`가 존재하고 인증된 상태인지 확인. 회원 전용 페이지, 결제, 프로필 수정 등 보호할 중요 리소스 (49) |
| `IsAdminUser` | 관리자(`is_staff=True`)만 접근 허용, 일반 사용자와 비인증 사용자의 모든 요청 거부 | `request.user.is_staff`가 `True`인지 확인. 회원 목록 조회, 데이터 통계 등 관리자에게만 노출할 민감한 API (50) |
| `IsAuthenticatedOrReadOnly` | 비인증 사용자는 읽기만, 인증된 사용자는 모든 요청(읽기/쓰기) 허용 | 요청 메서드가 `GET`, `HEAD`, `OPTIONS`(안전한 메서드)면 무조건 허용, 그 외(`POST`, `PUT` 등)는 인증 여부 확인. 게시글 목록처럼 누구나 보지만 작성/수정은 회원만 가능한 API (51) |
| `AllowAny` | 모든 요청을 무조건 허용(인증 여부 무관) | 권한 검사(Authorization) 로직을 전혀 수행하지 않음. API 엔드포인트를 완전히 공개할 때. 보안이 필요한 리소스에는 부적합, 회원가입·로그인·공개 게시글 조회 등 공개 API에 주로 적용 (52) |

### I. IsAuthenticated 설정 (53~58쪽)
- **권한 설정 (54):** `DEFAULT_PERMISSION_CLASSES` 주석 해제 → **기본적으로 모든 View 함수에 대한 접근을 허용(`AllowAny`)**. 슬라이드 코드:
  ```python
  REST_FRAMEWORK = {
      # Authentication
      'DEFAULT_AUTHENTICATION_CLASSES': [
          'rest_framework.authentication.TokenAuthentication',
      ],
      # permission
      'DEFAULT_PERMISSION_CLASSES': [
          'rest_framework.permissions.AllowAny',
      ],
  }
  ```
- **권한 활용하기 1/4 (55):** 만약 관리자만 전체 게시글 조회가 가능한 권한이 설정되었을 때, 인증된 일반 사용자가 조회 요청을 할 경우 어떻게 되는지 응답 확인. 테스트를 위해 **임시로** 관리자 관련 권한 클래스 `IsAdminUser`로 진행.
  ```python
  from rest_framework.decorators import permission_classes
  from rest_framework.permissions import IsAuthenticated, IsAdminUser

  @api_view(['GET', 'POST'])
  @permission_classes([IsAdminUser])
  def article_list(request):
      pass
  ```
- **2/4 (56):** 전체 게시글 조회 요청 `http://127.0.0.1:8000/api/v1/articles/`. **403 Forbidden / 401 Unauthorized(Headers의 Authorization 체크 해제 후)** 응답 확인(Postman 스크린샷 2개: 왼쪽 403 — 본문 `"detail": "You do not have permission to perform this action."`, 오른쪽 401 — `"detail": "Authentication credentials were not provided."` [작은 글씨 근사 판독]. 캡션 "[그림]_403 Forbidden", "_401 Unauthorized").
- **3/4 (57):** `IsAdminUser` 삭제 후 `IsAuthenticated` 권한으로 복구.
  ```python
  from rest_framework.permissions import IsAuthenticated, IsAdminUser

  @api_view(['GET', 'POST'])
  @permission_classes([IsAuthenticated])
  def article_list(request):
      pass
  ```
- **4/4 (58):** Vue 서버를 켜서 메인 페이지 확인(`http://localhost:5173`). 정상 작동하던 **게시글 전체 조회가 작동하지 않음 → 401 status code 확인!** 게시글 조회 요청 시 인증에 필요한 수단(token)을 보내고 있지 않으므로 조회가 불가능해진 것. 콘솔: `Failed to load resource: the server responded with a status of 401 (Unauthorized)` (`127.0.0.1:8000/api/v1/articles/`), `AxiosError: Request failed with status code 401` (`articles.js` 줄 번호는 화면상 20으로 보이나 작아서 불확실). 화면: "Article Page" 제목, 상단 Articles 링크, [CREATE] 링크, "Article List"만 있고 목록 비어 있음. **다음 수업에서 token을 Vue에 저장하고 요청 headers의 Authorization에 담아 게시글 조회를 진행할 예정.**

### J. 실습 목록 (59쪽)
"인증과 권한 - Django": 2785. 개인 블로그 만들기 - back / 2788. 개인 블로그 만들기 - CRUD 권한 / 3117. TODO 애플리케이션 만들기 - 인증 상태에 따른 페이지 접근 설정.

## 문법·API 표
| 이름 | 용도 | 교재 근거 / 주의점 |
|---|---|---|
| `DEFAULT_AUTHENTICATION_CLASSES` | 전역 인증 방식 | 17, 23쪽. 기본값 Session+Basic. 수업에서는 `TokenAuthentication`만 지정 |
| `@authentication_classes([...])` | view별 인증 방식 재정의 | 18쪽 |
| `rest_framework.authentication.TokenAuthentication` | 토큰 인증 | 19~20쪽. `rest_framework.authtoken`을 INSTALLED_APPS에 넣고 migrate 필요 |
| `DEFAULT_PERMISSION_CLASSES` | 전역 권한 | 46, 54쪽. 기본값 `AllowAny` |
| `@permission_classes([...])` | view별 권한 | 47, 57쪽 |
| `IsAuthenticated` / `IsAdminUser` / `IsAuthenticatedOrReadOnly` / `AllowAny` | 권한 클래스 | 48~52쪽 |
| `serializer.save(user=request.user)` | 작성자 연결 | 8쪽, 확인 문제 10번 |
| `read_only_fields = ('user',)` | user를 입력받지 않고 읽기 전용 | 7쪽 |
| `path('accounts/', include('dj_rest_auth.urls'))` | 로그인/로그아웃/유저정보/비번 API | 29쪽 |
| `path('accounts/signup/', include('dj_rest_auth.registration.urls'))` | 회원가입 API | 33쪽 |
| `django.contrib.sites`, `allauth`, `allauth.account`, `allauth.socialaccount`, `dj_rest_auth.registration`, `SITE_ID = 1`, `allauth.account.middleware.AccountMiddleware` | registration 동작에 필요한 설정 | 31~32쪽 |
| `pip install dj-rest-auth`, `pip install 'dj-rest-auth[with-social]'` | 설치 | 28, 30쪽(사전 설치됨) |
| `Authorization: Token <key>` | 토큰 전송 형식(공백 필수) | 40~41쪽 |
| HTTP 401 / 403 | 인증 실패 / 권한 거부 | 13~14쪽 |

## 직접 만든 예제 (Django/DRF — 교재 방식에 맞춤) [보충]
교재 코드(8, 47, 57쪽)와 같은 구조로 합친 예. 이 권에는 Vue(CDN/SFC) 코드가 새로 나오지 않으므로 Python으로 작성.
```python
# my_api/settings.py  (교재 23, 46쪽 방식)
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
}

# articles/views.py
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework import status

@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])      # 로그인한 사용자만
def article_list(request):
    if request.method == 'POST':
        serializer = ArticleSerializer(data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save(user=request.user)   # 작성자 = 토큰 주인
            return Response(serializer.data, status=status.HTTP_201_CREATED)
```
```text
# 호출 예 (Postman Headers 탭 / 교재 40~41쪽 형식)
POST http://127.0.0.1:8000/api/v1/articles/
Authorization: Token <로그인 응답의 key>      # "Token" 뒤에 공백 1칸
```

## 헷갈리기 쉬운 점
- **인증 vs 권한:** 인증은 "누구인지 식별"(자체로는 허용/거부 못 함, 12쪽 TIP), 권한은 "해도 되는지 결정". 검사 순서는 인증 → 권한 → view(14쪽).
- **401 vs 403:** 자격 증명이 없거나 잘못됨 = 401, 누구인지는 알지만 권한 없음 = 403(13쪽). 이 수업(Token 인증)에서 로그인 안 한 요청은 401, Session만 쓰면 403일 수 있음.
- **헤더가 없을 때:** 토큰이 없으면 인증 단계에서는 익명 사용자로 통과하고, 권한 단계(`IsAuthenticated`)에서 401로 거부됨. 잘못된 토큰은 인증 단계에서 바로 401(14쪽).
- **`Token` 뒤 공백:** 공백이 없으면 토큰 없는 요청으로 처리되어 "Authentication credentials were not provided." (41쪽).
- **전역 vs View별:** `DEFAULT_*_CLASSES`는 프로젝트 전체, 데코레이터는 개별 view를 재정의(17~18, 46~47쪽). 기본값은 인증 Session+Basic, 권한 AllowAny.
- **토큰 만료/로그아웃:** DRF 기본 Token은 만료가 없고, 로그아웃하면 DB에서 삭제되어 같은 토큰은 401(38쪽).
- **dj-rest-auth와 registration:** `dj_rest_auth.urls`는 로그인/로그아웃 등, 회원가입은 `dj_rest_auth.registration.urls`와 allauth 계열 앱·`SITE_ID`·미들웨어가 추가로 필요(29~33쪽).
- **게시글 작성 500 에러:** 토큰 없이 POST하면 익명 사용자를 user에 넣으려다 500(39쪽). 권한(IsAuthenticated)을 걸면 401로 정리됨.
- **fixtures:** `articles.json`에 user 정보가 없어 DB 초기화 후 `loaddata` 불가(9쪽).
- **Vue 쪽:** 권한을 켜면 기존 Vue 목록 조회가 401로 깨짐(58쪽). 토큰 저장 및 헤더 전송은 다음 수업.

## 확인 문제 원문 (60~62쪽, 총 10문항)
**60쪽**
1. 유효한 자격 증명이 없을 때 발생하는 에러는? a) 400 Bad Request b) 401 Unauthorized c) 403 Forbidden d) 404 Not Found
2. 인증은 되었지만 접근 권한이 없을 때 발생하는 에러는? a) 400 Bad Request b) 401 Unauthorized c) 403 Forbidden d) 404 Not Found
3. DRF에서 토큰 기반 인증을 활성화하는 설정은? a) SessionAuthentication b) BasicAuthentication c) TokenAuthentication d) RemoteUserAuthentication
4. dj-rest-auth 라이브러리의 주된 역할은? a) 데이터 직렬화 b) 인증 API 엔드포인트 제공 c) CORS 정책 관리 d) 비동기 작업 처리

**61쪽**
5. 로그인 성공 시 dj-rest-auth가 반환하는 것은? a) 세션 ID b) 사용자 정보 c) 인증 토큰 d) 성공 메시지
6. 발급받은 토큰을 요청 시 어떤 헤더에 담는가? a) Content-Type b) X-CSRFToken c) Accept d) Authorization
7. View 함수에 특정 권한을 설정하는 데코레이터는? a) @api_view b) @permission_classes c) @authentication_classes d) @action
8. 인증된 사용자만 접근을 허용하는 권한 클래스는? a) AllowAny b) IsAdminUser c) IsAuthenticatedOrReadOnly d) IsAuthenticated

**62쪽**
9. 비인증 사용자는 읽기만, 인증 사용자는 모든 작업을 허용하는 권한은? a) AllowAny b) IsAdminUser c) IsAuthenticatedOrReadOnly d) IsAuthenticated
10. 게시글 생성 시 작성자를 현재 로그인한 유저로 저장하는 방법은? a) serializer.save() b) serializer.save(user=user.pk) c) serializer.save(user=request.user) d) serializer.create(user=request.user)

## 정답과 해설 (63쪽)
정답 요약 줄: 1. b) 2. c) 3. c) 4. b) 5. c) 6. d) 7. b) 8. d) 9. c) 10. c)

| 번호 | 정답 | 해설 (교재 해설을 풀어 쓴 것) |
|---|---|---|
| 1 | b) 401 Unauthorized | 401 에러는 요청에 유효한 인증 자격 증명이 없어 사용자를 식별할 수 없음을 의미 |
| 2 | c) 403 Forbidden | 403 에러는 사용자가 누구인지는 알지만, 해당 리소스에 접근할 권한이 없음을 의미 |
| 3 | c) TokenAuthentication | settings.py의 `DEFAULT_AUTHENTICATION_CLASSES`에 설정하여 토큰 인증을 사용 |
| 4 | b) 인증 API 엔드포인트 제공 | 회원가입, 로그인, 로그아웃 등 인증 관련 API를 간편하게 구현할 수 있도록 도와줌 |
| 5 | c) 인증 토큰 | 로그인 API는 인증 성공의 증표로 고유한 토큰 키(key)를 JSON 형태로 반환 |
| 6 | d) Authorization | Authorization 헤더에 Token "key" 형식으로 토큰을 담아 인증 요청을 보냄 |
| 7 | b) @permission_classes | 이 데코레이터를 사용하여 특정 View 함수에만 적용될 권한 클래스를 지정할 수 있음 |
| 8 | d) IsAuthenticated | 요청을 보낸 사용자가 인증(로그인)된 상태인지 확인 |
| 9 | c) IsAuthenticatedOrReadOnly | 비인증 사용자에게는 읽기만 허용하고, 인증된 사용자에게는 모든 작업을 허용 |
| 10 | c) serializer.save(user=request.user) | `save()` 메서드에 추가 인자로 `user=request.user`를 전달하여 작성자를 연결 |

## 활동 정리 (64~68쪽)
- **핵심 키워드 표 (64):**

| 개념 | 설명 | 예시 |
|---|---|---|
| 인증 (Authentication) | 요청 사용자의 자격 증명을 식별 | 401: 인증 실패 (자격 증명 없음) |
| 권한 (Permission) | 인증된 사용자의 요청 허용/거부 결정 | 403: 권한 없음 (접근 거부) |
| 토큰 인증 | 발급된 토큰으로 사용자를 인증 | `rest_framework.authtoken` |
| dj-rest-auth | DRF 인증 관련 기능 제공 라이브러리 | 로그인, 회원가입 API 엔드포인트 제공 |
| Authorization 헤더 | 인증 토큰을 담아 서버에 전송 | `Authorization: Token <key>` |
| `@permission_classes` | View 함수에 특정 권한을 설정 | `@permission_classes([IsAuthenticated])` |
| IsAuthenticated | 인증된 사용자만 접근을 허용 | 비인증 사용자 요청은 401 반환 |
- **요약 1 (65):** 인증(Authentication) = 요청을 보낸 사용자가 누구인지 식별하는 과정이며, 인증 자체는 접근을 허용하거나 거부하지 않음. 권한(Permission) = 인증된 사용자가 특정 요청을 보낼 자격이 있는지 결정하는 과정. HTTP 응답 코드: 401 Unauthorized = 유효한 인증 정보가 없어 요청이 실패했음을 의미(로그인되지 않은 상태), 403 Forbidden = 인증은 성공했지만 해당 요청에 대한 권한이 없음을 의미.
- **요약 2 (66):** DRF 토큰 기반 인증 — 사용자가 로그인하면 서버는 고유한 토큰(Token)을 발급 / 클라이언트(Vue)는 이 토큰을 저장 / 이후 서버에 데이터를 요청할 때마다 헤더의 Authorization 필드에 `Token <key>` 형식으로 토큰을 담아 보냄 / 서버는 이 토큰을 검증하여 사용자를 식별하고 인증. dj-rest-auth 라이브러리 — DRF에서 회원가입, 로그인 등 인증 관련 API 엔드포인트를 쉽게 구현할 수 있도록 도와주는 라이브러리 / settings.py에서 `DEFAULT_AUTHENTICATION_CLASSES`를 `TokenAuthentication`으로 설정하여 프로젝트 전반에 토큰 인증을 적용.
- **요약 3 (67):** DRF 권한 설정 — 전역 설정: settings.py의 `DEFAULT_PERMISSION_CLASSES`에서 프로젝트의 기본 권한 설정 / View별 설정: `@permission_classes` 데코레이터로 특정 View 함수에만 다른 권한 적용 / 주요 권한 클래스: IsAuthenticated(인증된 사용자에게만 접근 허용), IsAuthenticatedOrReadOnly(비인증 사용자에게는 읽기만 허용, 인증된 사용자에게는 모든 작업 허용), AllowAny(모든 사용자에게 접근 허용).
- **학습 시작 질문 재확인 (68):** "사용자 인증을 구현할 때, 프론트엔드(Vue)와 백엔드(DRF)는 각각 어떤 역할을 나눠 맡아야 할까요?" → 백엔드에서의 인증 과정을 이해하고, dj-rest-auth를 활용했습니다. 코드 예:
  ```python
  # '인증된 사용자만 통과'라는 규칙을 설정
  @api_view(['POST'])
  @permission_classes([IsAuthenticated])
  def article_create(request):
      pass
  ```
  다음 시간에는 프론트엔드에서의 인증 과정을 살펴보겠습니다.
- **69쪽:** "감사합니다" 마무리 슬라이드.

## 이 노트의 한계 / 신뢰도
- 보강조사(2차)에서 1~69쪽을 처음부터 다시 한 쪽씩 읽고 기존 노트와 대조함(코드·표·퀴즈 원문은 기존 내용이 정확했음). 스크린샷(Postman, DB Browser, 404 화면, 설치 로그)은 핵심 내용 위주.
- 남은 불확실: 35쪽 URL 목록과 33쪽 migrate 로그는 작은 스크린샷이라 `$` 표기·일부 마이그레이션 이름이 근사 판독 [확인 필요: 35·33쪽 세부 글자]. 58쪽 `articles.js` 줄 번호(20 vs 28) 불확실 [확인 필요: 58쪽]. 39쪽 슬라이드의 "(43번 페이지)" 표기는 교재 원문 그대로(실제 권한 설정 본문은 45~47쪽, 쪽수 표기 오차로 보임). 54쪽 코드는 `DEFAULT_PERMISSION_CLASSES`가 `AllowAny`(본문 설명도 AllowAny)로 원문과 일치.
- 확인 문제 10개는 원문·보기·정답·해설을 모두 옮겼고, 60~63쪽은 scale 1로 읽음.
- Vue 코드는 이 권에 새로 나오지 않음(58쪽 콘솔 화면 정도).

## 읽은 쪽
- 1~69쪽 전부 (표지·절 제목 슬라이드 포함).
