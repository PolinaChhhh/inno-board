create table if not exists public.invites(
  email text primary key,
  role text not null default 'viewer' check (role in ('editor','viewer')),
  name text);
alter table public.invites enable row level security;
create or replace function public.guard_signup() returns trigger language plpgsql security definer set search_path=public as $$
begin
  if not exists (select 1 from public.invites where lower(email)=lower(new.email)) then
    raise exception 'signup not allowed';
  end if;
  return new;
end $$;
create or replace function public.add_member() returns trigger language plpgsql security definer set search_path=public as $$
begin
  insert into public.members(user_id,email,name,role)
  select new.id, new.email, i.name, i.role from public.invites i where lower(i.email)=lower(new.email)
  on conflict (user_id) do update set role=excluded.role, name=excluded.name;
  return new;
end $$;
drop trigger if exists guard_signup on auth.users;
create trigger guard_signup before insert on auth.users for each row execute function public.guard_signup();
drop trigger if exists add_member on auth.users;
create trigger add_member after insert on auth.users for each row execute function public.add_member();
create or replace function public.my_role() returns text language sql stable security definer set search_path=public as
$$ select role from members where user_id=auth.uid() $$;
