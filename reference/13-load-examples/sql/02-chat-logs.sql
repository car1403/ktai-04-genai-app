create table if not exists public.ktai_chat_logs (
    id uuid primary key,
    question text not null,
    category text not null check (category in ('요금', '배송', '계정')),
    provider text not null,
    model text,
    evidence text not null default '',
    answer text,
    status text not null check (status in ('answered', 'error', 'sample')),
    error_message text,
    elapsed_seconds double precision check (elapsed_seconds >= 0),
    helpful boolean,
    created_at timestamptz not null default now(),
    constraint valid_result check (
        (status = 'answered' and answer is not null and length(trim(answer)) > 0)
        or (status = 'error' and answer is null and error_message is not null)
        or status = 'sample'
    )
);
alter table public.ktai_chat_logs enable row level security;
revoke all on public.ktai_chat_logs from anon, authenticated;
grant select, insert, update on public.ktai_chat_logs to service_role;
