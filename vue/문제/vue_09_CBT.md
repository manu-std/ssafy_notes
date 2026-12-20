# Vue 9단원 CBT — Vue with DRF 02 · Auth with DRF (30문항)

> 출제 범위: [`../vue_09.md`](../vue_09.md) · 1~20번 기본, 21~30번 헷갈리기 쉬운 함정 문제
>
> 정답 위치는 문제를 쓰기 전에 시드 고정 난수로 먼저 정했다 — 기본(`20261220`) ①~④ 각 5개, 함정(`20261221`) 단원별 3·3·2·2개(10단원 합계 각 25개), 같은 번호 3연속 없음.

---

## 기본 문제 (1~20)

### 1. 요청에 유효한 인증 자격 증명이 없어 사용자를 식별할 수 없을 때 DRF가 응답하는 상태 코드는?

- ① 400 Bad Request
- ② 403 Forbidden
- ③ 404 Not Found
- ④ 401 Unauthorized

---

### 2. 서버가 사용자가 누구인지는 알지만, 해당 요청에 대한 권한이 없어 거부할 때의 상태 코드는?

- ① 401 Unauthorized
- ② 403 Forbidden
- ③ 400 Bad Request
- ④ 404 Not Found

---

### 3. DRF에서의 인증(Authentication)에 대한 설명으로 **옳은** 것은?

- ① 인증 단계에서 요청의 허용과 거부가 모두 최종 결정된다.
- ② view 함수의 코드가 모두 실행된 뒤에 마지막으로 실행된다.
- ③ 권한 검사를 통과한 요청에 대해서만 이어서 실행된다.
- ④ 요청의 자격 증명을 식별할 뿐, 허용·거부는 하지 않는다.

---

### 4. DRF가 요청을 검사하는 순서로 **옳은** 것은?

- ① 권한 → 인증 → view
- ② view → 인증 → 권한
- ③ 인증 → 권한 → view
- ④ 인증 → view → 권한

---

### 5. DRF에서 토큰 기반 인증을 사용하도록 설정하는 인증 클래스는?

- ① `SessionAuthentication`
- ② `BasicAuthentication`
- ③ `RemoteUserAuthentication`
- ④ `TokenAuthentication`

---

### 6. `DEFAULT_AUTHENTICATION_CLASSES`를 따로 설정하지 않았을 때의 기본값은?

- ① SessionAuthentication + BasicAuthentication
- ② TokenAuthentication + BasicAuthentication
- ③ TokenAuthentication + SessionAuthentication
- ④ RemoteUserAuthentication + TokenAuthentication

---

### 7. TokenAuthentication을 쓰기 위해 INSTALLED_APPS에 추가하고 migrate해야 하는 앱은?

- ① `'dj_rest_auth'`
- ② `'corsheaders'`
- ③ `'rest_framework.authtoken'`
- ④ `'django.contrib.sites'`

---

### 8. dj-rest-auth 라이브러리의 주된 역할은?

- ① 회원가입·로그인 같은 인증 API 제공
- ② 모델 인스턴스를 JSON으로 바꾸는 데이터 직렬화
- ③ 다른 출처의 요청을 허용하는 CORS 정책 관리
- ④ 시간이 오래 걸리는 작업을 처리하는 비동기 작업 큐

---

### 9. `accounts/login/`으로 로그인에 성공했을 때 dj-rest-auth가 응답하는 것은?

- ① 브라우저에 저장할 sessionid 쿠키와 CSRF 토큰
- ② `{"key": "..."}` 형태의 인증 토큰
- ③ 확인용으로 다시 돌려주는 사용자 비밀번호 원문
- ④ 성공 여부만 알리는 메시지 문자열

---

### 10. 발급받은 토큰을 요청에 담는 헤더와 형식으로 **옳은** 것은?

- ① `Content-Type: Token <key>`
- ② `Authorization: Token <key>`
- ③ `X-CSRFToken: <key>`
- ④ `Accept: Token <key>`

---

### 11. 특정 view 함수에만 권한을 설정하는 데코레이터는?

- ① `@api_view`
- ② `@authentication_classes`
- ③ `@permission_classes`
- ④ `@action`

---

### 12. 인증된(로그인한) 사용자만 접근을 허용하는 권한 클래스는?

- ① `IsAuthenticated`
- ② `AllowAny`
- ③ `IsAdminUser`
- ④ `IsAuthenticatedOrReadOnly`

---

### 13. 비인증 사용자는 읽기만, 인증된 사용자는 모든 작업을 허용하는 권한 클래스는?

- ① `AllowAny`
- ② `IsAdminUser`
- ③ `IsAuthenticated`
- ④ `IsAuthenticatedOrReadOnly`

---

### 14. `DEFAULT_PERMISSION_CLASSES`를 따로 설정하지 않았을 때의 기본값은?

- ① `AllowAny`
- ② `IsAuthenticated`
- ③ `IsAdminUser`
- ④ `IsAuthenticatedOrReadOnly`

---

### 15. 게시글 생성 시 작성자를 현재 로그인한 사용자로 저장하는 코드는?

- ① `serializer.save()`
- ② `serializer.save(user=request.user)`
- ③ `serializer.save(user=user.pk)`
- ④ `serializer.create(user=request.user)`

---

### 16. ArticleSerializer에 `read_only_fields = ('user',)`를 두는 이유로 가장 적절한 것은?

- ① 응답 JSON에서 user 필드를 아예 빼고 보내기 위해서
- ② user를 요청 데이터에서 반드시 입력해야 하는 필수 값으로 만들기 위해서
- ③ 게시글을 삭제할 때 user도 함께 삭제되도록 하기 위해서
- ④ user는 클라이언트가 보내지 않는 읽기 전용 필드라서

---

### 17. `IsAdminUser` 권한에 대한 설명으로 옳은 것은?

- ① 로그인한 사용자라면 누구든 모든 요청을 허용한다.
- ② 비인증 사용자에게는 읽기 요청만 허용한다.
- ③ `is_staff=True`인 관리자만 허용한다.
- ④ 인증 여부와 관계없이 모든 사용자의 모든 요청을 허용한다.

---

### 18. `IsAuthenticatedOrReadOnly`에서 비인증 사용자도 무조건 허용되는 HTTP 메서드는?

- ① GET, HEAD, OPTIONS
- ② GET, POST
- ③ POST, PUT
- ④ 모든 메서드

---

### 19. dj-rest-auth의 회원가입(Registration) 기능을 쓰기 위한 설정이 **아닌** 것은?

- ① `'allauth'`, `'allauth.account'`, `'dj_rest_auth.registration'` 등 앱 추가
- ② `'corsheaders'` 앱 추가와 `CORS_ALLOWED_ORIGINS` 등록
- ③ `SITE_ID = 1` 설정
- ④ `AccountMiddleware` 추가와 `accounts/signup/` URL 연결

---

### 20. 토큰 인증 방식의 흐름으로 **옳은** 것은?

- ① Token 발급 → 사용자 로그인 → 사용자 확인 → Token 검증 → 데이터 요청·응답
- ② 데이터 요청 → Token 발급 → 사용자 로그인 → 사용자 확인 → Token 검증
- ③ 로그인 → 사용자 확인 → Token 발급 → Token 담아 요청 → Token 검증
- ④ 사용자 확인 → Token 검증 → 사용자 로그인 → Token 발급 → 데이터 요청

---

## 함정 문제 (21~30)

### 21. `IsAuthenticated` view에 `Authorization: Token9944b0...`처럼 **공백 없이** 토큰을 보냈다. 결과는?

- ① 토큰이 정상적으로 인식되어 요청이 성공한다.
- ② 토큰 없는 요청으로 처리되어 401이 난다.
- ③ 토큰 주인은 확인되지만 권한이 없어 403이 난다.
- ④ 헤더 형식 오류로 서버가 500을 낸다.

---

### 22. `IsAuthenticated`가 걸린 view에 Authorization 헤더 **없이** 요청했을 때의 판단 과정은?

- ① 익명으로 통과한 뒤 권한 단계에서 거부되어 401이 된다.
- ② 인증 단계에서 바로 거부되어 403이 된다.
- ③ 헤더가 없으면 인증·권한 검사를 모두 건너뛰고 view가 실행된다.
- ④ 권한 단계는 통과하고 view 안에서 500이 난다.

---

### 23. `@permission_classes([IsAdminUser])` view에 **일반 사용자의 올바른 토큰**으로 요청하면?

- ① 401 Unauthorized
- ② 200 OK
- ③ 403 Forbidden
- ④ 404 Not Found

---

### 24. 존재하지 않는 잘못된 토큰(`Token 1234...`)으로 요청하면?

- ① 익명 사용자로 통과한 뒤 권한 단계에서 403이 난다.
- ② 인증 단계에서 토큰 검증에 실패해 바로 401이 난다.
- ③ 토큰이 무시되어 AllowAny처럼 200이 난다.
- ④ DB에서 토큰을 찾다가 500 에러가 난다.

---

### 25. 권한을 설정하기 전(AllowAny) 토큰 없이 게시글 작성 POST를 보내면 어떻게 되는가? (view는 `save(user=request.user)`)

- ① 201 Created로 생성되고 작성자 칸만 빈 값으로 저장된다.
- ② 401로 거부된다.
- ③ 403으로 거부된다.
- ④ 익명 사용자를 작성자로 저장할 수 없어 500이 난다.

---

### 26. DRF 기본 Token에 대한 설명으로 **옳은** 것은?

- ① 만료 기간이 없고, 로그아웃하면 DB에서 삭제된다.
- ② 발급 후 1시간이 지나면 자동으로 만료된다.
- ③ 로그아웃해도 DB에 남아 같은 토큰을 계속 쓸 수 있다.
- ④ 비밀번호와 달리 HTTP로 보내도 안전하다.

---

### 27. 이 수업에서 Session 대신 Token 인증을 쓰는 이유로 가장 적절한 것은?

- ① Token 방식이 Session 방식보다 항상 처리 속도가 빨라서
- ② DRF는 Session 인증을 지원하지 않아서
- ③ 쿠키·CSRF 처리 없이 헤더로 보내 출처가 다른 구조에 맞아서
- ④ Token은 만료 시간이 짧아 탈취되어도 안전해서

---

### 28. dj-rest-auth와 `django.contrib.auth`의 관계로 **옳은** 것은?

- ① 그 위에 만들어져 인증 기능을 RESTful API로 확장한다.
- ② django.contrib.auth를 완전히 대체하므로 함께 쓰지 않는다.
- ③ 두 라이브러리는 서로 관계가 없고 별도의 User를 쓴다.
- ④ dj-rest-auth를 설치하면 Django의 User 모델을 쓸 수 없다.

---

### 29. 인증 실습을 위해 DB를 초기화한 뒤 fixtures의 `articles.json`을 loaddata 할 수 없는 이유는?

- ① JSON 파일 형식이 깨져 있어서
- ② SITE_ID가 설정되지 않아서
- ③ authtoken_token 테이블에 토큰이 먼저 채워져 있어야 해서
- ④ user 필드가 생겼는데 fixtures에 user 정보가 없어서

---

### 30. article_list에 `IsAuthenticated`를 적용한 뒤 Vue 메인 페이지(게시글 목록)를 열면 어떻게 되는가?

- ① 이전과 같이 목록이 정상적으로 보인다.
- ② 로그인한 상태로 인식되지만 권한이 부족해 403이 난다.
- ③ Vue가 토큰을 보내지 않아 401이 나고 목록이 보이지 않는다.
- ④ 권한 설정이 CORS 응답 헤더까지 지워 버려 CORS 에러가 난다.

---

## 정답 및 해설

| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|
| ④ | ② | ④ | ③ | ④ | ① | ③ | ① | ② | ② |

| 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|
| ③ | ① | ④ | ① | ② | ④ | ③ | ① | ② | ③ |

| 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 |
|---|---|---|---|---|---|---|---|---|---|
| ② | ① | ③ | ② | ④ | ① | ③ | ① | ④ | ③ |

- **1. ④** 401은 누구인지 증명할 자료가 없거나 잘못되었다는 뜻이다. 비유: 출입증이 없거나 위조.
- **2. ②** 403 Forbidden(Permission Denied)은 요청이 서버에 전달되었지만 권한 때문에 거부된 것이다. 출입증은 확인했지만 서비스 권한이 없는 상황.
- **3. ④** 인증은 view 함수 시작 시 다른 코드보다 먼저 실행되어 요청을 사용자나 토큰과 연결한다. 허용 여부는 이후 권한 단계가 결정한다.
- **4. ③** 먼저 "누구인가(인증)"를 확인하고, 그다음 "해도 되는가(권한)"를 확인한 뒤 view가 실행된다.
- **5. ④** settings.py의 `DEFAULT_AUTHENTICATION_CLASSES`에 `rest_framework.authentication.TokenAuthentication`을 지정한다.
- **6. ①** 기본 Session 인증은 sessionid 쿠키로 인증하고 POST 등에 CSRF 토큰도 필요하다. 수업은 이를 TokenAuthentication으로 바꾼다.
- **7. ③** 적용 3단계: ① 인증 클래스 설정 ② `rest_framework.authtoken` 추가 ③ migrate. 토큰은 `authtoken_token` 테이블에 저장된다.
- **8. ①** 회원가입, 로그인/로그아웃, 비밀번호 재설정 등 인증 기능을 API 엔드포인트로 제공한다. django.contrib.auth를 대체하는 것이 아니라 그 위에서 확장한다.
- **9. ②** 로그인 API는 인증 성공의 증표로 토큰 키(key)를 JSON으로 반환한다. 이 토큰을 Vue가 저장했다가 매 요청마다 함께 보낸다.
- **10. ②** Authorization 헤더에 문자열 `Token`과 키를 공백으로 구분해 담는다. Postman에서는 Headers 탭에 Key `Authorization`, Value `Token 토큰값`.
- **11. ③** `@permission_classes([IsAuthenticated])`처럼 쓴다. `@authentication_classes`는 view별 인증 방식을 재정의할 때 쓴다.
- **12. ①** request.user가 존재하고 인증된 상태인지 확인한다. 회원 전용 페이지, 결제, 프로필 수정처럼 보호할 리소스에 적합하다.
- **13. ④** 게시글 목록처럼 누구나 보지만 작성·수정은 회원만 가능한 API에 적합하다.
- **14. ①** 기본적으로 모든 view에 대한 접근을 허용한다. 전역 설정은 DEFAULT_PERMISSION_CLASSES, view별 재정의는 @permission_classes.
- **15. ②** save()에 추가 인자로 `user=request.user`를 넘긴다. Token 인증을 통과하면 request.user가 토큰의 주인이다.
- **16. ④** 사용자가 수정하면 안 되는 필드라 입력 데이터의 유효성 검사에서 빠진다. 작성자는 view에서 `save(user=request.user)`로 넣는다.
- **17. ③** request.user.is_staff가 True인지 확인한다. 회원 목록, 데이터 통계처럼 관리자에게만 노출할 민감한 API에 쓴다.
- **18. ①** 안전한 메서드(GET, HEAD, OPTIONS)는 무조건 허용하고, 그 외(POST, PUT 등)는 인증 여부를 확인한다.
- **19. ②** corsheaders는 CORS 설정(이전 단원)이다. Registration은 실제 로직을 담당하는 allauth 계열 앱, sites 앱과 SITE_ID, 미들웨어, signup URL이 필요하다.
- **20. ③** 로그인하면 서버가 DB로 사용자를 확인해 Token을 발급하고, 이후 클라이언트는 매 요청에 Token을 담아 보내며 서버가 이를 검증해 응답한다.
- **21. ②** 공백이 없으면 토큰으로 인식하지 못해 익명 사용자 요청이 된다. 응답은 "Authentication credentials were not provided." 토큰을 넣었는데 이 메시지가 보이면 공백부터 확인한다.
- **22. ①** 토큰이 없으면 인증 단계는 거부하지 않고 익명 사용자로 넘긴다. 거부는 권한 단계(IsAuthenticated)가 결정한다.
- **23. ③** 토큰이 올바르므로 request.user는 토큰 주인으로 식별된다. 하지만 관리자가 아니라 권한 단계에서 거부된다. 헤더를 빼면 401.
- **24. ②** 잘못된 토큰은 인증 단계에서 그 자리에서 거부되고 권한 단계까지 가지 않는다(401 Invalid token).
- **25. ④** `Cannot assign "AnonymousUser": "Article.user"`. 그래서 로그인한 사용자만 작성하도록 권한(IsAuthenticated)을 설정한다. 그러면 401로 정리된다.
- **26. ①** 로그아웃 후 같은 토큰으로 요청하면 401(Invalid token)이다. 토큰은 비밀번호와 같으므로 실제 서비스는 HTTPS로만 전송한다.
- **27. ③** Vue(5173)와 Django(8000)처럼 출처가 다른 프로젝트에 적합하다. Session은 sessionid 쿠키와 CSRF 토큰이 필요하다.
- **28. ①** dj-rest-auth는 Django 인증 시스템을 대체하지 않고, 그 위에서 회원가입·로그인 등을 API 엔드포인트로 제공한다.
- **29. ④** user는 비워 둘 수 없는 외래키라 기존 데이터(작성자 없음)를 넣을 수 없다. 초기화 후 게시글이 0개라 목록 조회는 404가 나고, 게시글을 작성한 뒤 확인한다.
- **30. ③** 콘솔에 `AxiosError: Request failed with status code 401`. 다음 수업에서 토큰을 Vue에 저장하고 Authorization 헤더에 담아 요청한다.
