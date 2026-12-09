# DB 생성 자료

DB와 SQL이 처음이면 [처음부터 따라 하는 준비 안내](../DATABASE-SETUP.md)를 먼저 읽습니다.

챕터 실습에서는 [04단원 메모 SQL](../part-02/04-supabase-setup/sql/01-learning-notes.sql)과 [11단원 상담 SQL](../part-04/11-answer-and-save/sql/02-chat-logs.sql)을 Supabase SQL Editor에서 실행합니다. Part 복습 때는 같은 내용을 my-app/sql에 직접 정리합니다.

schema.sql은 기존 프로젝트와 전체 구조를 비교하는 합본입니다. 기존 테이블을 삭제하지 않습니다. CREATE TABLE IF NOT EXISTS는 기존 열을 바꾸지 않으므로 열이 다르면 구조를 먼저 비교하세요.
