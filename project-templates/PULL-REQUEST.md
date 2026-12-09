# VS Code에서 PR 만들고 팀장이 병합하기

[기본 팀 협업](GIT-TEAM-WORKFLOW.md)

기본 Git 협업은 VS Code의 소스 제어로 할 수 있습니다. 변경 검토와 합치기 요청을 PR로 남길 팀은 이 방식을 사용합니다. 이 경우 기본 안내의 직접 main 병합 대신 PR 병합을 사용합니다.

## 1. 확장과 로그인

1. 왼쪽 Extensions를 엽니다. Windows는 Ctrl+Shift+X입니다.
2. **GitHub Pull Requests and Issues**를 검색해 GitHub 제공 확장을 설치합니다.
3. GitHub 보기에서 Sign In을 선택하고 인증 후 VS Code로 돌아옵니다.

GitHub Repositories 확장과는 다른 기능입니다. 기존 로컬 clone을 열고 작업합니다. [공식 GitHub 연동 안내](https://code.visualstudio.com/docs/sourcecontrol/github)를 참고합니다.

## 2. 팀원: PR 만들기

1. 자기 기능 브랜치에서 수정·스테이지·Commit 후 Publish Branch 또는 Push합니다.
2. GitHub Pull Requests 보기의 Create Pull Request를 누릅니다. 보이지 않으면 명령 팔레트의 GitHub Pull Requests: Create Pull Request를 선택합니다.
3. base는 공동 저장소의 main, 변경 브랜치는 자신의 feature 브랜치인지 봅니다.
4. 제목과 아래 양식을 채우고 Create를 누릅니다.
5. Reviewers에 팀장을 지정할 수 있으면 지정합니다. 자신의 계정·권한에 따라 표시되는 항목은 다를 수 있습니다.

수정 요청이 오면 같은 기능 브랜치에서 고쳐 커밋·Push합니다. 같은 PR에 반영됩니다.

## 3. 팀장: 읽고 실행한 뒤 합치기

1. Pull Requests 보기에서 해당 PR을 열고 Description·변경 파일을 읽습니다.
2. 현재 로컬 작업을 커밋·정리한 뒤 Checkout으로 PR 코드를 받아 실행합니다.
3. 최신 main과의 통합 확인이 필요하면 Fetch 후 명령 팔레트의 Git: Create Branch From…으로 origin의 해당 기능 브랜치에서 review/pr-3 같은 **새 로컬 확인 브랜치**를 만듭니다.
4. 그 확인 브랜치에서 Git: Merge…로 origin/main을 합치고 실행합니다. 확인 브랜치는 원격으로 보내지 않습니다.
5. 충돌이나 문제가 있으면 기능 작성자에게 알리고 작업 브랜치에서 반영하도록 합니다. PR에 수정 커밋이 올라오면 새 상태를 확인합니다.
6. 문제가 해결되면 PR의 Description에 있는 Merge Pull Request 또는 Merge 동작으로 합칩니다. 표시되는 병합 방식과 확인 화면을 읽습니다. 권한·저장소 규칙에 따라 병합 버튼이 제한될 수 있습니다.
7. 모두 main으로 이동해 Pull합니다. 다음 PR은 최신 main을 기준으로 다시 확인합니다.

이 교재는 merge 방식으로 확인합니다. 리뷰 뒤 다른 PR이 먼저 합쳐졌다면 최신 상태로 다시 확인합니다. 충돌 처리와 파일별 Complete Merge·전체 Commit의 차이는 [기본 협업 안내](GIT-TEAM-WORKFLOW.md#9-충돌-해결도-vs-code에서)를 따릅니다.

## PR 본문 양식

아래를 PR 설명란에 붙여 넣고 채웁니다.

### 기능과 변경

- 관련 기능 ID·작업 브랜치·담당자:
- 사용자에게 달라진 동작:
- 바꾼 파일·함수:

### 실행 확인

| 실행 순서·입력 | 기대 결과 | 실제 결과 |
|---|---|---|
| 작성 | 작성 | 작성 |

- 캡처·확인 기록 위치:
- 아직 확인하지 못한 항목:

### 함께 적용할 것

- DB 변경·SQL 파일·실행 대상·순서:
- API 입력·응답과 화면 영향:
- 패키지·설정 변수 변경 (실제 키는 적지 않음):

### 팀장 확인

- 확인한 커밋·main 기준:
- 실행 결과·수정 요청:
- 병합과 DB 적용 결과:
