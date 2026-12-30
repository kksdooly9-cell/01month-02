# 3인 팀 수행계획

## 1. 역할 및 실습 순서
- 강관식: 팀장. 저장소 관리자, 통합 검증, 숫자 유틸리티, amend/reset 실습 및 제출물 취합.
- 김기동: 문자열 유틸리티와 테스트, 코드 품질 리뷰, revert 실습 및 첫 충돌 해결.
- 김미조: 날짜 유틸리티와 테스트, 테스트 결과/기록 관리, stash 실습 및 두 번째 충돌 해결.

예상 20시간: 공통 환경/규칙 합의 3시간 → 기능 PR 5시간 → 리뷰 및 수정 4시간 → 충돌 및 Git 실습 5시간 → 제출물 검증 3시간.

## 2. 팀원별 6개 Issue 및 PR 계획
각 Issue는 아래 내용을 참고해 해당 팀원 계정으로 직접 작성한다. 번호/링크는 생성 이후 SUBMISSION.md에 기록한다.

| 순서 | 담당 | Issue 제목 / 브랜치 | 수락 기준 |
|---|---|---|---|
| 1 | 강관식 | 평균 함수 추가 / feature/kang-mean | src/calculations.py에 mean(values), 빈 목록 ValueError, 음수·소수·비유한 입력 테스트 |
| 2 | 김기동 | 단어 수 함수 추가 / feature/kidong-word-count | src/text_utils.py에 word_count(text), 공백 정규화 후 계산, 빈 값/한글 테스트 |
| 3 | 김미조 | 평일 수 함수 추가 / feature/mijo-weekdays | src/date_utils.py에 weekday_count(start, end), 시작 포함·종료 제외, 역순 거부, 주말·윤년 테스트 |
| 4 | 강관식 | 공용 CLI 제목/안내 개선 + amend/reset / feature/kang-shared-guide | src/settings.py의 BANNER/GUIDE 변경, 2종 실습 증빙, 초기 3개 PR 리뷰 이후 작업 |
| 5 | 김기동 | 배너 개선 + revert / feature/kidong-banner | 같은 BANNER 줄을 다르게 수정, 충돌 해결 및 revert 증빙 |
| 6 | 김미조 | 안내 개선 + stash / feature/mijo-guide | 같은 GUIDE 줄을 다르게 수정, 충돌 해결 및 stash 증빙 |

PR1의 신규 함수는 docstring 사용 예시 및 테스트를 포함한다. CLI 확장은 보너스로 합의한다(여러 명이 한 파일을 동시에 수정할 경우 충돌 가능).

## 3. 리뷰 배정 (각자 최소 2회)
| PR 작성자 | 1차 PR 리뷰어 | 2차 PR 리뷰어 |
|---|---|---|
| 강관식 | 김기동 | 김미조 |
| 김기동 | 김미조 | 강관식 |
| 김미조 | 강관식 | 김기동 |

리뷰어는 구체적인 파일/라인 근거 코멘트를 남기고, 작성자는 각자의 첫 PR에서 최소 한 개 이상의 의견을 수정한 실제 커밋과 답글을 남긴다. 최종 코드 재검토 후 승인한다. 아래 문구는 **예시**이며 실제 리뷰는 작성자가 제출한 코드에 맞춰 작성한다.
- 평균: 입력 개수가 0일 때 오류 처리를 명확히 하는지 확인.
- 단어 수: 연속 공백과 줄바꿈을 정상 처리하는지 확인.
- 평일 수: 시작일/종료일 포함 기준 및 주말 경계를 테스트하는지 확인.

## 4. Windows에서 각자 작업
```powershell
git clone https://github.com/kksdooly9-cell/01month-02.git
cd 01month-02
git switch main
git pull --ff-only origin main
git switch -c feature/kang-mean
# 본인 브랜치명으로 변경하고 담당 코드를 작성한다.
python -m unittest discover -s tests -v
git status
git add src/calculations.py tests/test_utils.py
git commit -m "feat: add validated mean function"
git push -u origin feature/kang-mean
```
GitHub의 Compare & pull request 버튼으로 PR 작성. 다른 팀원의 브랜치명을 사용하지 않는다. 본인 GitHub에 연결된 이메일과 이름으로 작업한다.

## 5. 실제 충돌 2회
초기 기능 PR 3개 병합 후 동일한 main 커밋에서 세 사람 모두 2차 브랜치를 생성한다.
1. 강관식은 BANNER를 "3인 팀 학습 유틸리티", GUIDE를 "명령어와 필요한 값을 입력한다."로 수정.
2. 김기동은 같은 원본의 BANNER를 "친구와 함께 Python 실습"으로 수정.
3. 김미조는 같은 원본의 GUIDE를 "help 옵션으로 사용법을 확인한다."로 수정.
4. 세 사람 모두 자신의 브랜치에서 먼저 커밋/push한다. 강관식 PR이 먼저 승인·병합된다.
5. 김기동은 자기 브랜치에서 `git fetch origin` → `git merge origin/main`으로 BANNER 충돌을 확인한다. 의미를 통합한 문구로 해결하고 테스트, 충돌 로그, 커밋/push 후 PR 병합한다.
6. 김미조는 같은 방식으로 GUIDE 충돌을 해결한다. 충돌 마커 원문, 해결 문구, 테스트 결과 및 실제 PR/커밋 링크를 기록한다.
7. 서로의 기록 파일 편집 충돌이 추가 발생하면 기존 기록을 지우지 말고 두 기록을 통합한다.

**주의:** 두 충돌을 사전에 자동 해소하거나 동일한 내용을 복사하면 실제 충돌 경험의 증빙이 되지 않는다.

## 6. 트러블슈팅 배분
- 강관식: amend, reset --soft.
- 김기동: revert (자신의 feature 브랜치에만 push된 실습 커밋을 역커밋; main 손대지 않음).
- 김미조: stash/pop.
실제 명령 전후 결과를 [troubleshooting-log.md](troubleshooting-log.md)에 직접 기록한다.

## 7. 제출 준비
- 저장소 관리자: Collaborator 두 명 초대 및 수락 확인, main 보호 적용 확인.
- 각자 Issue/PR 생성, 최소 요건 충족 및 링크 기록.
- 실제 병합 후 `git log --oneline --graph --all` 실행하여 PowerShell에서:
```powershell
git log --oneline --graph --all | Out-File -Encoding utf8 logs/git-history.txt
```
- 마지막 문서 변경도 PR로 병합한다. 기록은 실제 팀 활동과 일치해야 한다.
