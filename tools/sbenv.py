"""Читает ключи Supabase из C:/Users/Andrey/Desktop/Polina/.env (ключи в репозиторий не попадают)."""
ENV = r"C:\Users\Andrey\Desktop\Polina\.env"
def load():
    e = {}
    for l in open(ENV, encoding="utf-8-sig"):
        if "=" in l and not l.lstrip().startswith("#"):
            k, v = l.strip().split("=", 1); e[k] = v
    return e
