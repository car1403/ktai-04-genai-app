# 내 상담 앱: Part별 챕터 실습을 마친 뒤 이 파일에 직접 작성합니다.
# 이 파일은 작성 위치를 안내하는 주석 틀입니다. 아직 실행되는 서버는 아닙니다.
# 먼저 Part 01만 작성하고 실행한 뒤, 다음 Part에서 필요한 부분을 추가합니다.
# 자세한 순서: my-app/README.md와 각 part의 REVIEW.md

# [1] import: 사용할 도구를 파일 맨 위에 모읍니다.
# Part 01: FastAPI, HTTPException, BaseModel, Field, UUID, uuid4
# Part 03: import db, Query, JSONResponse, ConfigDict, field_validator
# Part 04: Literal, StrictBool, ask_llm, import chat_store
# Part 05: import few_shot / 선택 웹: Path, FileResponse
# 아직 배우지 않은 Part의 import는 미리 추가하지 않습니다.


# [2] Part 01: 앱 객체와 첫 주소
# 여기에 app = FastAPI(...)를 작성합니다. 앱 객체는 한 번만 만듭니다.
# @app.get("/health")와 health 함수를 작성해 {"status": "ok"}를 반환합니다.
# 확인: 서버 실행 → /health → /docs. app:app은 이 파일과 app 객체를 뜻합니다.
# 참고: part-01/01-create-server/app.py


# [3] Part 01: 단일 자료 CRUD
# ItemInput은 요청에서 받을 name을 정의합니다.
# item = None은 현재 자료가 없다는 뜻입니다.
# create_item, read_item, update_item, delete_item을 여기에 작성합니다.
# 생성·수정 함수가 바깥 item을 바꾸므로 global item을 사용합니다.
# 확인: POST /item → GET → PUT → DELETE → 다시 GET은 404
# 참고: part-01/02-basic-crud/app.py


# [4] Part 01: 메모리 메모 CRUD → Part 03에서 DB 버전으로 교체
# NoteInput에는 title과 content를 정의합니다.
# 처음에는 notes = {}와 /notes 다섯 함수를 작성합니다.
# Part 01의 메모 ID는 uuid4()로 만들고 문자열로 바꿔 딕셔너리의 키로 씁니다.
# 확인: 메모 생성 ID를 상세·수정·삭제 주소의 note_id에 넣습니다.
# 참고: part-01/03-memory-notes/app.py
#
# Part 03에 도달하면:
# 1. notes = {}와 메모리 /notes 다섯 함수를 지웁니다.
# 2. 같은 위치에 db.create_note 등 내 db.py를 호출하는 함수를 작성합니다.
# 3. NoteInput을 검증 기능이 있는 정의로 교체합니다.
# /item·/health는 유지하고 같은 주소의 함수를 중복해서 남기지 않습니다.
# DB 메모 ID는 DB가 자동 생성하므로 새 API에서 uuid4()로 다시 만들지 않습니다.
# 확인: 서버를 재시작해도 DB 메모가 남는지 확인합니다.
# 참고: part-03/09-input-and-errors/app.py


# [5] Part 03: 오류를 HTTP 응답으로 바꾸기
# missing_record: DB 함수의 LookupError를 404로 바꿉니다.
# database_error: DBError를 503으로 바꿉니다.
# 입력 모델 검사 실패는 FastAPI가 422로 응답합니다.
# 두 예외 처리 함수는 한 번씩만 작성합니다.


# [6] Part 04: 질문·실제 모델·대화 저장 연결
# QuestionInput은 question, category, provider, evidence, save를 받습니다.
# answer_question의 순서: 프롬프트 → ask_llm → make_record → 선택 저장 → 응답
# save=False여도 모델은 호출합니다. save는 DB에 저장할지 고르는 값입니다.
# 모델 요청 실패는 502, 모델 성공 뒤 저장만 실패하면 답변과 storage_error를 반환합니다.
# 참고: part-04/11-answer-and-save/app.py


# [7] Part 04: 기록 조회·예제 선택·저장 재시도
# ChatRecord와 FeedbackInput을 정의하고 /api/logs·/api/feedback을 작성합니다.
# GET /api/logs는 DB 목록 조회, POST /api/logs는 이미 받은 대화 저장 재시도입니다.
# /api/feedback에는 메모 ID가 아닌 상담의 record_id와 helpful을 보냅니다.
# helpful=True는 다음 질문의 예제로 선택, False는 선택 해제입니다.
# 이 세 작업은 모델을 다시 호출하지 않습니다.
# 참고: part-04/12-history-and-selection/app.py


# [8] Part 05: DB Few-shot 연결
# 기존 QuestionInput에 few_shot: StrictBool = False를 추가합니다.
# 기존 answer_question 전체를 예제 조회·build_prompt를 사용하는 버전으로 교체합니다.
# 예제가 0건이면 현재 질문으로 진행하고, DB 조회 실패는 503으로 구분합니다.
# /api/examples 주소도 추가합니다. 사용 예제 수는 응답의 few_shot.used_count입니다.
# 참고: part-05/15-integrated-app/app.py


# [9] Part 06: 화면 이동과 서버 연결
# Part 06의 REVIEW.md를 보며 my-app/web 폴더에 HTML·CSS·JS를 준비합니다.
# app.py 맨 위에 Path·FileResponse·StaticFiles import를 합칩니다.
# app 객체 아래에 WEB 경로와 app.mount("/static", ...)를 한 번 작성합니다.
# home·memo_page·chat_page·history_page 함수로 /·/memo·/chat·/history를 연결합니다.
# 기존 /notes·/api/*는 JSON API로 유지합니다. 화면 주소와 구분합니다.
# 이전에 GET /의 page를 작성했다면 새 home으로 교체해 중복 주소를 없앱니다.
# HTML은 화면 틀, JS는 클릭·요청·결과 표시, Python은 HTML·API 제공을 담당합니다.
# HTML을 직접 열지 말고 http://127.0.0.1:8000 에 접속합니다.
# 참고: part-06/19-history-and-few-shot/app.py와 web 파일들

# [프로젝트 응용] my-app/PROJECT-PRACTICE.md의 작성 순서로 확장합니다.
# 제목 30자 제한은 NoteInput과 HTML을 함께 바꿉니다.
# answer_length를 추가할 때는 기존 record·saved·storage_error·few_shot 응답을 유지합니다.

# [Render 배포] 실제 app 객체와 함수가 실행된 뒤 my-app/RENDER-DEPLOY.md를 따릅니다.
# 배포 서버는 0.0.0.0과 Render의 PORT로 시작하고, 비밀값은 서비스 Environment에 둡니다.
