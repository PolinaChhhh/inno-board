"""Завести человека в доску: почта, роль (работа/просмотр), пароль. Пароль вводится вручную и нигде не сохраняется."""
import sys, json, getpass, urllib.request, urllib.error
sys.path.insert(0, __file__.rsplit("\\",1)[0].rsplit("/",1)[0]); import sbenv
e = sbenv.load(); U = e["SUPABASE_URL"]; K = e["SUPABASE_SERVICE"]
H = {"apikey": K, "Authorization": "Bearer " + K, "Content-Type": "application/json"}
def call(path, body, method="POST", extra=None):
    req = urllib.request.Request(U + path, data=json.dumps(body).encode(), method=method, headers={**H, **(extra or {})})
    try: return urllib.request.urlopen(req).read()
    except urllib.error.HTTPError as x: print("ошибка:", x.code, x.read().decode()[:300]); sys.exit(1)
email = input("почта: ").strip().lower()
name = input("имя (для себя): ").strip()
r = input("роль: 1 — работа (правит), 2 — просмотр: ").strip()
role = "editor" if r == "1" else "viewer"
pw = getpass.getpass("пароль (не показывается при вводе, минимум 8 символов): ")
if len(pw) < 8: print("пароль короче 8 символов"); sys.exit(1)
call("/rest/v1/invites?on_conflict=email", {"email": email, "role": role, "name": name}, extra={"Prefer": "resolution=merge-duplicates"})
call("/auth/v1/admin/users", {"email": email, "password": pw, "email_confirm": True})
print("готово:", email, "—", "работа" if role == "editor" else "просмотр")
