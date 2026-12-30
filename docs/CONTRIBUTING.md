# Contributing Guide

## GitHub Flow
- main: 실행 및 테스트가 정상인 상태를 유지한다. 직접 push를 금지하고 PR을 통해서만 병합한다.
- feature/<이름>-<주제>: 작업별 브랜치를 생성하고 한 Issue 단위로 변경한다.
- GitHub Flow는 main을 안정화하고 병렬 작업을 가능하게 한다.
  PR 리뷰로 문제를 조기에 발견하고 변경의 이유와 이력을 추적할 수 있다.

## 브랜치 네이밍
- `feature/kang-mean`, `feature/kidong-word-count`, `feature/mijo-weekdays`
- 영문 소문자/하이픈, 개인별 작업 목적이 드러나게 작성한다.

## 커밋
- `feat: add validated mean function`, `fix: reject empty mean input`, `docs: record banner conflict resolution`, `test: cover leap day`, `refactor: simplify word counting`
- `update`, `fix`, `temp`, `wip`, `final`, `bug fix`, `edit file`처럼 대상/효과가 불명확한 메시지는 금지한다.

## Issue/PR
1. GitHub Issues에서 담당자가 Issue를 직접 생성한다. 목표, 수락 기준, 담당 파일을 기록한다.
2. main을 최신화하고 feature 브랜치에서 작업한다. `git status`와 `git diff`로 점검한다.
3. 테스트 후 커밋하고 feature 브랜치만 push한다.
4. PR 생성: base main, compare feature 브랜치. 본문에 `Closes #이슈번호`, What/Why/How 포함.
5. 본인 외 팀원 최소 1명에게 리뷰를 요청한다. 승인 1명 이상, 테스트 통과, 충돌/리뷰 대화 해결 이후 merge commit으로 병합한다.
6. 병합 후 main을 pull하고 다음 작업을 시작한다.

## 코드 리뷰
- LGTM/좋아요만 작성하지 않는다. 파일/라인에 대한 실제 질문, 오류 가능성, 테스트 제안, 대안을 제시한다.
- 예: `src/calculations.py`의 평균 함수: 빈 배열이면 0으로 나누지 않는지 테스트가 필요하다.
- 작성자는 답글과 수정 커밋 링크로 대응한다. 리뷰어는 재검토 후 Approve한다.
- 팀원별 PR 2개 병합, 타인의 PR 리뷰 2개 이상, 본인 PR 리뷰 반영 1회 이상을 기록한다.

## 충돌 대응
- 충돌 발생 시 팀 채널로 파일·브랜치·상황을 공유한다.
- feature 브랜치에서 `git fetch origin`, `git merge origin/main`을 실행한다.
- `git status`, `git diff`로 확인하고 마커 내부의 양쪽 의도를 검토한다.
- 합의된 의미로 수정하여 마커를 지운 후 테스트하고 `git add <파일>`, `git commit`으로 해결한다.
- `docs/conflict-resolution.md`에 참여자, 상황, 마커, 명령, 해결 이유, 결과, PR/커밋 링크를 남긴다.
- 공유 main/공유 브랜치를 강제 푸시하거나 합의 없이 rebase/reset하지 않는다. 이미 push한 커밋은 revert를 기본으로 한다.

## main 보호 설정(저장소 관리자)
Settings → Branches 또는 Rules → main 규칙을 추가한다.
- Require a pull request before merging
- Require approvals: 1
- 관리자에게도 적용(가능한 경우 bypass 없음), force push 금지, 삭제 금지.
- 팀원 계정 초대·수락 및 main 초기 커밋 후 설정한다.
- 실제 적용 여부는 화면과 함께 SUBMISSION.md에 기록한다.
