import json, sys, os

sys.path.insert(0, r"C:\Users\msgoogle\goldbach_research\goldbach-work\tools")
import goldbach

old_path = r"C:\Users\msgoogle\goldbach_research\tasks_all.json"
old = {}
if os.path.exists(old_path):
    old = {t["id"]: t for t in json.load(open(old_path, encoding="utf-8"))["tasks"]}

data = goldbach.list_tasks("goldbach", 1327)
new = {t["id"]: t for t in data["tasks"]}
json.dump(data, open(old_path, "w", encoding="utf-8"), ensure_ascii=False)

print("available now:", data.get("available"), "| cached:", len(old), "| fetched:", len(new))
fresh = [t for tid, t in new.items() if tid not in old]
print("NEW ids since cache:", len(fresh))
fresh.sort(key=lambda x: x["points"])
for t in fresh[:40]:
    ps = t.get("plain_statement") or {}
    en = (ps.get("en") or ps.get("zh") or "").replace("\n", " ")
    print("  {:>4} c{}/p{} {} {:<22} {}".format(
        t["points"], t["active_claims"], t["pending_verifications"],
        t["id"][-24:], str(t.get("track"))[:22], en[:100]))

gone = [tid for tid in old if tid not in new]
print("ids removed since cache (solved/claimed-out):", len(gone))
