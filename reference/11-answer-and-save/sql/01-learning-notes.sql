-- 수강생 개인 Supabase 프로젝트의 SQL Editor에서 한 번 실행합니다.
create table if not exists public.learning_notes (
    id uuid primary key default gen_random_uuid(),
    title text not null check (length(trim(title)) between 1 and 100),
    content text not null check (length(trim(content)) between 1 and 2000),
    created_at timestamptz not null default now()
);
alter table public.learning_notes enable row level security;
revoke all on public.learning_notes from anon, authenticated;
grant select, insert, update, delete on public.learning_notes to service_role;
