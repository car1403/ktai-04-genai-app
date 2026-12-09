# VS Code에서 Git 협업 준비

[팀 협업 순서](GIT-TEAM-WORKFLOW.md) · [화면으로 먼저 연습](GIT-PRACTICE.md)

Git 작업은 VS Code의 화면으로 진행합니다. 메뉴 이름은 공식 문서의 영어 표시를 함께 적었습니다. ‘명령 팔레트’는 VS Code 메뉴를 검색하는 창이며 Terminal에 코드를 입력하는 곳이 아닙니다.

## 1. Git 설치와 화면 확인

[Git 설치 프로그램](https://git-scm.com/downloads)을 설치하고 VS Code를 다시 엽니다. 왼쪽 가지 모양의 **소스 제어(Source Control)** 아이콘을 누릅니다. Windows 단축키는 Ctrl+Shift+G입니다.

Git이 없다는 안내가 계속 나오면 설치 완료 여부와 VS Code 재시작을 확인합니다. 설치 후의 동작은 [공식 시작 안내](https://code.visualstudio.com/docs/sourcecontrol/quickstart)를 참고합니다.

## 2. 커밋 작성자 이름·이메일을 화면에서 설정

GitHub 로그인과 커밋 작성자 정보는 서로 다릅니다. 이미 설정되어 있으면 그대로 사용합니다. 설정이 필요하면 저장소를 초기화하거나 복제한 **뒤** VS Code에서 설정 파일을 편집할 수 있습니다.

1. File → Open File을 누릅니다.
2. 현재 프로젝트 폴더 안의 `.git/config` 파일을 엽니다. 탐색기에서 숨겨져 있으면 파일 선택 창에 전체 경로를 입력합니다. 예: C:\projects\my-project\.git\config
3. 기존 내용을 유지하고 아래 user 영역을 추가합니다. 이미 [user]가 있으면 그 name·email 값을 수정합니다.
4. 본인 정보로 바꿔 저장합니다. 이것은 로그인 비밀번호 설정이 아닙니다.

```ini
[user]
    name = 본인 이름
    email = 본인의 GitHub 등록 이메일
```

GitHub 비공개 이메일을 사용한다면 본인의 noreply 주소를 넣습니다. 기존 core·remote·branch 영역은 그대로 둡니다. 이 설정은 해당 저장소의 커밋에 사용됩니다. [.git/config 공식 설명](https://git-scm.com/docs/git-config)을 참고합니다.

## 3. 메뉴를 찾는 방법

View → Command Palette를 열고 기능 이름을 검색합니다. Windows는 Ctrl+Shift+P, macOS는 Command+Shift+P입니다. 목록에서 기능을 클릭합니다.

| 할 일 | VS Code에서 선택할 기능 |
|---|---|
| 프로젝트를 Git 저장소로 만들기 | Initialize Repository |
| 공동 저장소 받기 | Git: Clone |
| 새 브랜치 | 왼쪽 아래 브랜치 이름 → Create new branch |
| 브랜치 이동 | 왼쪽 아래 브랜치 이름 → 대상 선택 |
| 원격 정보 받기 | 소스 제어의 … → Fetch |
| 현재 브랜치 갱신 | 소스 제어의 … → Pull |
| 내 커밋 보내기 | 소스 제어의 … → Push |
| 브랜치 합치기 | 명령 팔레트 → Git: Merge… |

Pull·Push 대신 Sync Changes도 사용할 수 있지만, 이 교재는 받기와 보내기를 구분해 설명합니다. Sync Changes는 원격 내용을 받는 작업과 내 커밋을 보내는 작업을 함께 수행합니다. [공식 원격 저장소 안내](https://code.visualstudio.com/docs/sourcecontrol/repos-remotes)를 참고합니다.

## 4. GitHub가 필요한 부분

VS Code에서 저장소를 게시하거나 복제·Push할 때 GitHub 로그인 화면이 열릴 수 있습니다. 인증 후 VS Code로 돌아옵니다. 공동 저장소의 팀원 초대·쓰기 권한 설정은 GitHub의 저장소 설정에서 한 번 준비해야 합니다. VS Code 로그인만으로 다른 사람 저장소의 쓰기 권한이 생기지는 않습니다.

일상적인 브랜치·커밋·보내기·병합·충돌 해결은 아래 [팀 협업 안내](GIT-TEAM-WORKFLOW.md)대로 VS Code에서 수행합니다.
