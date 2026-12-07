-- Part 05: 도움 됨으로 선택한 요금 상담을 최신순으로 최대 두 건 조회합니다.
-- 다른 유형은 아래 '요금'을 '배송' 또는 '계정'으로 바꿉니다.
select id, category, question, evidence, answer, created_at
from public.ktai_chat_logs
where category = '요금'
  and status = 'answered'
  and helpful = true
order by created_at desc, id desc
limit 2;
