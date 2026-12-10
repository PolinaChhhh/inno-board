"""Разовый перенос клиентов из JSON-выгрузки в таблицу clients (upsert)."""
import json, sys, urllib.request
sys.path.insert(0, __file__.rsplit("\\",1)[0].rsplit("/",1)[0]); import sbenv
e = sbenv.load(); src = sys.argv[1]
rows = json.load(open(src, encoding="utf-8"))
body = json.dumps([{"id": r["id"], "data": r["data"]} for r in rows], ensure_ascii=False).encode()
req = urllib.request.Request(e["SUPABASE_URL"] + "/rest/v1/clients?on_conflict=id", data=body, method="POST",
    headers={"apikey": e["SUPABASE_SERVICE"], "Authorization": "Bearer " + e["SUPABASE_SERVICE"],
             "Content-Type": "application/json", "Prefer": "resolution=merge-duplicates,return=minimal"})
print(urllib.request.urlopen(req).status, len(rows))
