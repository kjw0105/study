# 151137 — 자동차 종류 별 특정 옵션이 포함된 자동차 수 구하기

- 난이도: Lv.2
- [문제](https://school.programmers.co.kr/learn/courses/30/lessons/151137)
- 언어: SQL
- 학습일: 2026-12-20

## 풀이 및 학습 내용
- LIKE와 와일드카드 %로 옵션 문자열의 포함 여부를 확인한다.
- OR로 조건 중 하나 이상을 만족하는 행을 필터링한다.
- GROUP BY car_type으로 자동차 종류별로 묶고 COUNT(car_type)으로 집계한다.
- COUNT(컬럼)은 NULL이 아닌 값을 세는 반면 COUNT(*)는 행 수를 센다.
- ORDER BY로 결과를 정렬한다.
