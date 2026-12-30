# Troubleshooting Log

[격리 Git 실습 로그](../logs/git-lab-evidence.txt)는 임시 저장소에서 명령을 실제 실행한 사전 재현 결과이다. 아래는 팀원 각자가 직접 연습하여 작성할 기록 양식이다. 실습은 개인 feature 브랜치에서만 실시한다.

## 1. git commit --amend (강관식)
- 상황: 아직 push하지 않은 최근 커밋 메시지를 구체적으로 바꾸어야 한다.
- 명령: `git log -1 --oneline`, `git commit --amend -m "docs: clarify team exercise guide"`, `git log -1 --oneline`
- 왜: 수정된 메세지를 가진 새 커밋으로 기존 로컬 커밋을 대체한다. SHA가 바뀌므로 이미 공유된 커밋에는 사용하지 않는다.
- 실제 입력/출력·전후 SHA·참여자·증빙: 작성 예정

## 2. git reset --soft HEAD~1 (강관식)
- 상황: push 전 최근 커밋을 취소하되 변경은 유지한다.
- 명령: `git reset --soft HEAD~1`, `git status`, `git diff --cached`, `git commit -m "docs: record staged changes after soft reset"`
- 왜: HEAD만 이동하고 변경은 스테이징에 남아 재커밋 가능하다. 공유 브랜치에서 사용하지 않는다.
- 실제 입력/출력·전후 SHA·참여자·증빙: 작성 예정

## 3. git revert (김기동)
- 상황: feature 브랜치에 이미 push된 임시 변경을 취소한다.
- 명령: `git log --oneline`, `git revert <취소할 SHA>`, `git push origin feature/kidong-banner`, `git log --oneline`
- 왜: 기존 공유 이력을 재작성하지 않고 반대 변경을 새 커밋으로 추가한다.
- 실제 입력/출력·전후 SHA·참여자·증빙: 작성 예정

## 4. git stash / git stash pop (김미조)
- 상황: 아직 커밋하지 않은 추적 파일 변경을 보관하고 다른 브랜치의 코드를 확인한다.
- 명령: `git status`, `git stash push -m "draft: guide text"`, `git stash list`, `git switch main`, `git switch feature/mijo-guide`, `git stash pop`, `git status`
- 왜: 커밋하기 어려운 미완성 작업을 임시 저장하고 나중에 복원한다. 새 파일까지 저장하려면 -u 옵션이 필요하며 pop 충돌을 확인한다.
- 실제 입력/출력·전후 상태·참여자·증빙: 작성 예정
