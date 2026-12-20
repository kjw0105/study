# Study

**Algorithms · Data Structures · Computer Science**

C언어를 시작으로 문제 해결 능력과 컴퓨터공학의 기초를 체계적으로 기록하는 학습 저장소입니다.

## Learning roadmap

| Area | Contents |
| --- | --- |
| [Baekjoon](baekjoon/) | 난이도별 문제 풀이 및 오답 분석 |
| [Programmers](programmers/) | 레벨별 코딩 테스트 연습 |
| [Data structures](data-structures/) | 배열, 연결 리스트, 스택, 큐, 트리, 그래프 |
| [Algorithms](algorithms/) | 정렬, 탐색, DFS/BFS, DP 등 |
| [CS notes](cs-notes/) | 운영체제, 네트워크, 데이터베이스, 컴퓨터 구조, 보안 |
| [Templates](templates/) | 문제 풀이 및 개념 정리 양식 |

## Study workflow

1. 문제를 읽고 입력·출력 및 제약조건을 정리한다.
2. 먼저 직접 접근법을 생각하고 구현한다.
3. 반례와 경계값을 테스트한다.
4. 틀린 이유와 수정 과정을 기록한다.
5. 시간·공간 복잡도를 분석한다.

## Repository convention

문제 번호별 폴더에 풀이 코드와 설명을 함께 기록합니다.

```text
baekjoon/
  bronze/
    <problem-id>/
      solution.c
      README.md
```

다른 언어로 다시 풀 경우 `solution.py`, `Main.java` 등을 같은 폴더에 추가합니다.

## Compile & run

C (GCC):

```bash
gcc -std=c11 -Wall -Wextra solution.c -o solution
./solution
```

Windows PowerShell에서는 `gcc -std=c11 -Wall -Wextra solution.c -o solution.exe` 후 `.\solution.exe`로 실행합니다.

## Commit convention

- `solve: BOJ <problem-id>` — 문제 풀이 추가
- `fix: BOJ <problem-id>` — 풀이 수정
- `docs: explain <topic>` — 개념 및 오답 정리
- `refactor: improve <problem-id>` — 코드 개선

## Progress

| Problem | Difficulty | Language | Date |
| --- | --- | --- | --- |
| [10808 — 알파벳 개수](baekjoon/bronze/10808/) | Bronze IV | C | 2026-12-12 |
| [10809 — 알파벳 찾기](baekjoon/bronze/10809/) | Bronze II | C | 2026-12-12 |
| [10988 — 팰린드롬인지 확인하기](baekjoon/bronze/10988/) | Bronze II | C | 2026-12-12 |
| [1157 — 단어 공부](baekjoon/bronze/1157/) | Bronze I | C | 2026-12-13 |
| [12916 — 문자열 내 p와 y의 개수](programmers/level1/12916/) | Lv.1 | Python | 2026-12-16 |
| [12918 — 문자열 다루기 기본](programmers/level1/12918/) | Lv.1 | Python | 2026-12-17 |
| [12930 — 이상한 문자 만들기](programmers/level1/12930/) | Lv.1 | Python | 2026-12-17 |
| [12926 — 시저 암호](programmers/level1/12926/) | Lv.1 | Python | 2026-12-18 |
| [68644 — 두 개 뽑아서 더하기](programmers/level1/68644/) | Lv.1 | Python | 2026-12-18 |
| [42576 — 완주하지 못한 선수](programmers/level1/42576/) | Lv.1 | Python | 2026-12-18 |
| [120854 — 배열 원소의 길이](programmers/level0/120854/) | Lv.0 | Python | 2026-12-20 |
| [1845 — 폰켓몬](programmers/level1/1845/) | Lv.1 | Python | 2026-12-20 |
| [12906 — 같은 숫자는 싫어](programmers/level1/12906/) | Lv.1 | Python | 2026-12-20 |
| [12909 — 올바른 괄호](programmers/level2/12909/) | Lv.2 | Python | 2026-12-20 |
| [151137 — 자동차 종류 별 특정 옵션이 포함된 자동차 수 구하기](programmers/level2/151137/) | Lv.2 | SQL | 2026-12-20 |
| [144855 — 카테고리 별 도서 판매량 집계하기](programmers/level3/144855/) | Lv.3 | SQL | 2026-12-20 |
| [59042 — 없어진 기록 찾기](programmers/level3/59042/) | Lv.3 | SQL | 2026-12-20 |

등록한 풀이: 17개

문제 원문 전체나 다른 사람의 풀이를 무단 복제하지 않고, 출처 링크와 직접 작성한 코드·설명을 중심으로 기록합니다.
