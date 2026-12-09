# VS Code 화면으로 브랜치·병합·충돌 연습

[팀 협업 순서](GIT-TEAM-WORKFLOW.md) · [준비·작성자 설정](GIT-SETUP-VSCODE.md)

GitHub 없이 한 PC의 새 연습 저장소에서 팀원 A·B·팀장 역할을 번갈아 수행합니다. Terminal Git 명령은 사용하지 않습니다. 실제 프로젝트와 분리된 빈 폴더를 사용합니다.

## 1. 연습 저장소 만들기

1. Windows 탐색기에서 git-team-practice 같은 새 빈 폴더를 만듭니다. 기존 Git 저장소 안쪽은 피합니다.
2. VS Code의 File → Open Folder로 엽니다.
3. 소스 제어 → Initialize Repository를 누릅니다.
4. [작성자 설정](GIT-SETUP-VSCODE.md)을 따라 이름·이메일을 준비합니다.
5. 탐색기에서 TEAM-NOTE.md를 만들고 아래 한 줄을 저장합니다.

```text
# 팀 프로젝트
```

6. 소스 제어에서 파일 옆 + → 메시지 ‘연습 시작’ → Commit을 누릅니다.
7. 왼쪽 아래 기본 브랜치가 main인지 확인합니다. 다르면 명령 팔레트의 Git: Rename Branch로 main으로 정합니다.

## 2. 팀원 A 역할: 메뉴 브랜치

1. main에서 왼쪽 아래 브랜치 이름 → Create new branch를 누릅니다.
2. feature/a-menu를 입력합니다.
3. TEAM-NOTE.md 첫 줄을 아래처럼 바꾸고 저장합니다.

```text
# 메뉴를 추가한 팀 프로젝트
```

4. 파일 옆 + → 메시지 ‘메뉴 제목 추가’ → Commit을 누릅니다.
5. 이 연습은 원격이 없으므로 Publish Branch나 Sync Changes는 누르지 않습니다.

## 3. 팀원 B 역할: 초기 main에서 시작

1. 왼쪽 아래에서 main을 선택합니다. 파일 내용이 원래 ‘팀 프로젝트’로 돌아오는지 봅니다.
2. main에서 새 브랜치 feature/b-llm을 만듭니다.
3. 같은 파일의 첫 줄을 아래처럼 바꿔 저장합니다.

```text
# LLM을 추가한 팀 프로젝트
```

4. + → 메시지 ‘LLM 제목 추가’ → Commit을 누릅니다.

## 4. 팀장 역할: A 먼저 합치기

1. main으로 이동합니다.
2. 명령 팔레트 → Git: Merge… → feature/a-menu를 선택합니다.
3. main에서 제목이 A의 문장으로 바뀌는지 확인합니다. 이 단계는 자동으로 이어지는 병합이라 별도 병합 커밋이 없어도 정상입니다.

## 5. 팀장 역할: B 합치면서 충돌 경험

main을 유지한 상태에서 Git: Merge… → feature/b-llm을 선택합니다. 두 브랜치가 같은 첫 줄을 다르게 바꿔서 충돌이 발생합니다.

1. Merge Changes의 TEAM-NOTE.md를 우클릭 → Open in Merge Editor로 엽니다.
2. Current는 지금 main의 A 제목, Incoming은 B의 LLM 제목인지 확인합니다.
3. Result에 최종적으로 아래 한 줄을 남깁니다. 양쪽 제목 두 개를 그대로 이어 두지 않습니다.

```text
# 메뉴와 LLM을 추가한 팀 프로젝트
```

4. 미해결 충돌이 없는지 확인하고 Complete Merge를 누릅니다.
5. 소스 제어에서 필요한 스테이지 상태를 확인하고 메시지 ‘메뉴와 LLM 제목 통합’ → Commit으로 저장소 병합을 마칩니다.

## 6. 결과 확인

- [ ] 현재 main의 파일 내용이 최종 제목 한 줄임
- [ ] 소스 제어에 미해결 Merge Changes가 없음
- [ ] Graph에 A·B의 커밋과 합쳐진 이력이 보임
- [ ] A·B 브랜치로 이동하면 각자 작업한 내용도 확인할 수 있음
- [ ] main으로 돌아와 다음 기능 브랜치를 만들 수 있음

이 연습은 한 폴더에서 브랜치 동작을 익히는 과정입니다. 실제 팀은 각자 PC에서 같은 원격 저장소를 복제하고 [팀 협업 안내](GIT-TEAM-WORKFLOW.md)의 게시·Fetch·Pull·Push 절차를 사용합니다.
