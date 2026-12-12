# 우리은행 신입행원 시험대비 퀴즈

`main`에 푸시하면 GitHub Actions가 두 사이트를 Firebase Hosting에 자동 배포한다.

| 사이트 | 주소 | 소스 |
|---|---|---|
| 내부용 | https://woori-quiz.web.app | `site/public/index.html` |
| 조원용 핵심 150 | https://woori-quiz-core.web.app | `site/public/index.html` + `core150/picks.json` → CI에서 `core150/build_core.py`로 생성 (현재 12/15 3차·12/08 2차 탭, 각 150문항) |

## 수정하는 법
- 문제/해설을 고칠 때는 `site/public/index.html`만 고친다. 조원용은 배포할 때 자동으로 다시 만들어진다.
- 조원용 문항 구성을 바꿀 때는 `core150/picks.json`을 고친다. 맨 위 키가 시험(탭) ID이고, 적힌 순서대로 탭이 나온다(왼쪽이 최신). 새 시험 탭을 조원용에 넣으려면 내부 사이트의 시험 ID로 묶음을 하나 더 적으면 된다. ID가 내부 사이트에 없으면 배포가 멈추고 Actions 로그에 ID가 찍힌다.
- 수동 재배포: Actions 탭 → Deploy to Firebase Hosting → Run workflow.

## 인증
저장소 Secret `FIREBASE_SERVICE_ACCOUNT`에 Firebase 서비스 계정 JSON 전체를 넣어 둔다.
