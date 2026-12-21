# study 저장소 작업 규칙

아이 학습지 모음 사이트(GitHub Pages: https://ebuzi67.github.io/study/)예요.
사용자는 개발자가 아니에요. 터미널 작업은 단계마다 무엇을 하는지 쉬운 말로 알려 주고 진행해요.

## 학습지를 새로 만들거나 고칠 때
- 파일은 과목 폴더에 둬요: `math/concept-notes/`, `math/screen/`, `math/problems/`, `english/screen/`, `english/print/`, `history/`.
- 파일 이름: `학년-학기_단원_제목.확장자`. 한글 이름 그대로 써도 돼요.
- 수학 학습지는 화면용 HTML과 A4 인쇄용 PDF 두 가지로 만드는 게 기본이에요.
- 만든 뒤에는 꼭 `index.html`의 `ITEMS`에 항목을 추가해요. 목록에 없으면 사용자가 못 찾아요.
- 앱(PWA)으로 설치돼서 쓰여요. 파일을 추가·수정하면 `sw.js`의 `VERSION`을 하나 올리고, 화면용 HTML은 `sw.js`의 `FILES`에도 넣어요 (인터넷 없이도 열리게).
- 아이콘은 `python3 tools/make_icons.py`로 만들어요 (`icons/`).
- 개념노트·백지테스트는 `node tools/concept-notes/build.js [단원]`으로 만들어요 (결과: `math/concept-notes/`).
- 화면용 HTML은 파일 하나로 끝나게 만들고, 외부 서버나 Claude 전용 기능에 기대지 않아요.

## 넣지 않는 것
- 공개 저장소예요. 아이 이름, 점수, 오답 기록, 학원 이름 같은 개인 정보는 넣지 않아요.
- 시중 교재 스캔본·정답지는 올리지 않아요 (구글 드라이브에 둠).
- 강사용 수업 자료는 `class-quiz` 저장소에 둬요. 이 저장소는 우리 집 학습용이에요.
