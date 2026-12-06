-- 评论系统建表脚本
-- 用法：Supabase 控制台 → SQL Editor → 新建查询 → 粘贴全部 → Run

-- 1. 评论表
create table if not exists public.comments (
  id uuid primary key default gen_random_uuid(),
  post_slug text not null,
  parent_id uuid references public.comments(id) on delete cascade,
  user_id uuid not null references auth.users(id) on delete cascade,
  author_name text not null,
  content text not null check (char_length(content) between 1 and 2000),
  created_at timestamptz not null default now()
);

create index if not exists comments_post_slug_idx
  on public.comments (post_slug, created_at);

-- 2. 开启行级安全
alter table public.comments enable row level security;

-- 3. 任何人都能读评论
drop policy if exists "comments readable by all" on public.comments;
create policy "comments readable by all"
  on public.comments for select
  using (true);

-- 4. 登录用户只能以自己的身份发评论
drop policy if exists "authed users can insert own comments" on public.comments;
create policy "authed users can insert own comments"
  on public.comments for insert
  to authenticated
  with check (auth.uid() = user_id);

-- 5. 只能删除自己的评论
drop policy if exists "users delete own comments" on public.comments;
create policy "users delete own comments"
  on public.comments for delete
  to authenticated
  using (auth.uid() = user_id);

-- 6. 只能修改自己的评论
drop policy if exists "users update own comments" on public.comments;
create policy "users update own comments"
  on public.comments for update
  to authenticated
  using (auth.uid() = user_id)
  with check (auth.uid() = user_id);
