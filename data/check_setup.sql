-- schema.sql로 테이블을 만든 뒤 SQL Editor에서 확인합니다.
select tablename, rowsecurity
from pg_tables where schemaname='public'
  and tablename in ('learning_notes','ktai_chat_logs');

select table_name,column_name,data_type,column_default
from information_schema.columns where table_schema='public'
  and table_name in ('learning_notes','ktai_chat_logs')
order by table_name,ordinal_position;

-- 첫 설치 직후에는 두 count 모두 0이어도 정상입니다.
select 'learning_notes' as table_name,count(*) from public.learning_notes
union all
select 'ktai_chat_logs',count(*) from public.ktai_chat_logs;
