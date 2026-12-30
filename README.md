# 미션 2-2 — 친구와 함께

**팀원:** 강관식 · 김기동 · 김미조  
**저장소:** https://github.com/kksdooly9-cell/01month-02

Python 유틸리티를 개발하며 GitHub Flow, Issue, PR, 코드 리뷰, 충돌 해결, Git 트러블슈팅을 실습한다. 과제의 핵심은 실제 팀원 각자의 GitHub 협업 기록이다.

> 이 저장소의 초기 코드와 문서는 팀 협업 시작을 위한 준비본이다. 아직 각 팀원의 실제 Issue/PR/리뷰/승인/기여/충돌 해결 기록을 대체하지 않는다. 진행 상태는 [SUBMISSION.md](SUBMISSION.md)에 실제 링크로 갱신한다.

## 팀원 역할 및 6개 작업

| 팀원 | 담당 영역 | PR 1 (코드) | PR 2 (협업/공용 코드) |
|---|---|---|---|
| 강관식 (팀장·통합) | 숫자 계산, 통합 | 평균 함수·검증·테스트 | 공용 문구 2개 개선, amend/reset 실습 기록 및 제출물 정리 |
| 김기동 (기능·리뷰) | 문자열 처리 | 단어 수 함수·테스트 | 배너 문구 개선(충돌 1), revert 실습 기록 |
| 김미조 (검증·문서) | 날짜 처리 | 평일 수 함수·테스트 | 안내 문구 개선(충돌 2), stash 실습 기록 |

각 작업은 담당자가 직접 Issue를 생성하고 feature 브랜치를 만들어 커밋하며, 본인 계정으로 PR을 생성한다. 각자 최소 2개 PR 병합, 다른 사람 PR 리뷰 2개 이상, 본인 PR에서 적어도 1회 리뷰 반영이 필요하다. 상세 절차는 [팀 수행계획](docs/team-workflow.md) 참고.

## 실행 방법 (Python 3.10 이상, 외부 패키지 없음)

저장소 최상위 폴더에서 실행한다.

```powershell
python --version
python -m src --help
python -m src sum 10 20 30
python -m src normalize "  친구와   함께  "
python -m src days 2026-12-30 2027-01-02
python -m unittest discover -s tests -v
```

예상 출력은 순서대로 합계 60.0, 공백 정리 후 "친구와 함께", 날짜 차이 3이다. days는 종료일 - 시작일로 역순이면 음수이다.

| 파일 | 기능(초기 예시) |
|---|---|
| src/calculations.py | total(values): 합계 |
| src/text_utils.py | normalize_space(text): 공백 정리 |
| src/date_utils.py | parse_date(text), days_between(start, end): 날짜 검증 및 날짜 차이 |
| src/settings.py | CLI 제목과 안내 문구(충돌 실습 대상) |
| tests/test_utils.py | 초기 함수 및 CLI 자동 테스트 |

위 초기 함수는 실습용 공용 예제이며, 팀원 본인의 기여는 각자 신규 함수/테스트/문구를 별도 PR로 추가해야 인정된다.

## 협업 규칙

GitHub Flow는 작업을 feature 브랜치로 분리하여 main을 안정적으로 유지한다. PR 검토와 테스트를 통해 병합 전에 문제를 발견한다. Issue를 연결하여 변경 이유와 진행 과정을 추적한다.

- [협업 가이드](docs/CONTRIBUTING.md)
- [팀 수행계획 및 체크리스트](docs/team-workflow.md)
- [충돌 해결 기록](docs/conflict-resolution.md)
- [트러블슈팅 기록](docs/troubleshooting-log.md)
- [제출물 인덱스](SUBMISSION.md)
- [초기 자동 테스트 결과](logs/test-results.txt)
- [격리 Git 실습 재현 로그](logs/git-lab-evidence.txt)

## 격리 실습
```powershell
python scripts/git_lab.py
```
임시 디렉터리에서 실제 Git 명령으로 2건의 충돌과 amend/reset/revert/stash를 자동 재현한다. 실제 저장소 및 계정의 히스토리를 변경하지 않는다. 그 결과는 사전 실습 결과이며 팀원들이 직접 수행할 협업 증빙과는 구분한다.
