"""Сменить роль или закрыть доступ: python set_role.py почта editor|viewer|off"""
import sys, json, urllib.request
sys.path.insert(0, __file__.rsplit("\\",1)[0].rsplit("/",1)[0]); import sbenv
e = sbenv.load(); U = e["SUPABASE_URL"]; K = e["SUPABASE_SERVICE"]
H = {"apikey": K, "Authorization": "Bearer " + K, "Content-Type": "application/json"}
email, role = sys.argv[1].lower(), sys.argv[2]
q = "?email=eq." + urllib.parse.quote(email)
if role == "off":
    urllib.request.urlopen(urllib.request.Request(U + "/rest/v1/members" + q, method="DELETE", headers=H))
else:
    for t in ("members", "invites"):
        urllib.request.urlopen(urllib.request.Request(U + "/rest/v1/" + t + q, data=json.dumps({"role": role}).encode(), method="PATCH", headers=H))
print("ок")
