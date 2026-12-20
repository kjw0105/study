# 120854 — 배열 원소의 길이

- 난이도: Lv.0
- [문제](https://school.programmers.co.kr/learn/courses/30/lessons/120854)
- 언어: Python
- 학습일: 2026-12-20

## 풀이
리스트의 각 문자열을 순회하며 len(strlist[i])로 길이를 구해 answer에 append한다.

## 오답 및 학습 내용
- range()에는 정수가 필요하므로 range('\0')은 TypeError가 발생한다.
- Python 문자열은 C 문자열처럼 종료 문자 '\0'을 자동으로 포함하지 않는다.
- isalpha()로 검사하면 특수문자의 길이가 누락될 수 있다.
- 빈 리스트에는 인덱스 대입이 불가능하다. append()로 원소를 추가한다.
- len(strlist)는 리스트 원소의 개수, len(strlist[i])는 해당 문자열의 길이이다.
- 문자열의 길이를 len()으로 구할 수 있으므로 중첩 반복문과 수동 카운터는 필요 없다.

## 복잡도
- N: 리스트의 원소 수.
- 시간: O(N).
- 공간: 결과 리스트 O(N), 보조 공간 O(1).

## 확인할 사례
- ["a", "hello", "!"] → [1, 5, 1]
- ["abc!", "Python"] → [4, 6]
