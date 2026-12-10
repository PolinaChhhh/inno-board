create table if not exists public.members(
  user_id uuid primary key references auth.users on delete cascade,
  email text, name text,
  role text not null default 'viewer' check (role in ('editor','viewer')),
  created_at timestamptz default now());
create table if not exists public.clients(
  id text primary key,
  data jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now(),
  updated_by uuid);
create or replace function public.is_member() returns boolean language sql stable security definer set search_path=public as
$$ select exists(select 1 from members where user_id=auth.uid()) $$;
create or replace function public.is_editor() returns boolean language sql stable security definer set search_path=public as
$$ select exists(select 1 from members where user_id=auth.uid() and role='editor') $$;
alter table public.members enable row level security;
alter table public.clients enable row level security;
drop policy if exists m_sel on public.members; create policy m_sel on public.members for select to authenticated using (user_id=auth.uid() or public.is_editor());
drop policy if exists c_sel on public.clients; create policy c_sel on public.clients for select to authenticated using (public.is_member());
drop policy if exists c_ins on public.clients; create policy c_ins on public.clients for insert to authenticated with check (public.is_editor());
drop policy if exists c_upd on public.clients; create policy c_upd on public.clients for update to authenticated using (public.is_editor()) with check (public.is_editor());
drop policy if exists c_del on public.clients; create policy c_del on public.clients for delete to authenticated using (public.is_editor());
create or replace function public.patch_client(cid text, patch jsonb) returns void language sql security invoker set search_path=public as
$$ update clients set data = data || patch, updated_at=now(), updated_by=auth.uid() where id=cid $$;
revoke all on function public.patch_client(text,jsonb) from anon;
do $$ begin
  if not exists (select 1 from pg_publication_tables where pubname='supabase_realtime' and tablename='clients') then
    alter publication supabase_realtime add table public.clients; end if; end $$;
