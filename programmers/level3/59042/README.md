# 59042 — 없어진 기록 찾기

- 난이도: Lv.3
- [문제](https://school.programmers.co.kr/learn/courses/30/lessons/59042)
- 언어: SQL
- 학습일: 2026-12-20

## 풀이 및 학습 내용
- 입양 기록에서 보호소 입소 기록에 존재하지 않는 동물 ID를 NOT IN 서브쿼리로 조회한다.
- 서브쿼리에서 정렬하는 것이 아니라 최종 조회문에서 ORDER BY를 사용해야 최종 결과의 순서가 보장된다.
- NOT IN 비교에서 서브쿼리 결과에 NULL이 포함되면 예상과 다른 결과가 나올 수 있으므로 주의한다. 상황에 따라 NOT EXISTS 또는 OUTER JOIN도 사용할 수 있다.
