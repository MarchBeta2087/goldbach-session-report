import json, collections, re

t = json.load(open(r"C:\Users\msgoogle\goldbach_research\tasks_all.json", encoding="utf-8"))["tasks"]
for x in t:
    ps = x.get("plain_statement") or {}
    x["_en"] = (ps.get("en") or ps.get("zh") or "").replace("\n", " ")

print("总可领:", len(t))
c0 = [x for x in t if x["active_claims"] == 0 and x["pending_verifications"] == 0]
print("无竞争 (active_claims=0 且 pending=0):", len(c0))
print()

print("=== 按 track ===")
by = collections.defaultdict(list)
for x in t:
    by[str(x.get("track"))].append(x)
for tr, xs in sorted(by.items(), key=lambda kv: -len(kv[1])):
    u = sum(1 for x in xs if x in c0)
    mn = min(x["points"] for x in xs)
    print(f"  {tr:<32} 可领 {len(xs):>4} | 无竞争 {u:>4} | 最新 {mn} 分")

print()
print("=== 结构型/可复用型家族（在无竞争题里） ===")
fams = [
    ("切题前提（不透明）", r"Premise \d+/\d+ of a cut"),
    ("冗余条件变体", r"redundant"),
    ("两半相加合成", r"Adding the two"),
    ("Child/区间拆分", r"^(Child \d|Left half|Right half|Left segment|Right segment|Upper segment|Lower segment)"),
    ("同一界换区间/同结论", r"the same (bound|lower bound|conclusion|representation|count)"),
    ("小范围/大范围尾巴", r"(Small|Large) range.*remaining conditions"),
    ("整构造落地", r"^(The whole construction|Exact-constant exclusion)"),
]
for name, pat in fams:
    hits = [x for x in t if re.search(pat, x["_en"], re.I)]
    hu = [x for x in hits if x in c0]
    print(f"  {name:<20} 共 {len(hits):>4} | 无竞争 {len(hu):>4}")
    for x in sorted(hits, key=lambda y: y["points"])[:3]:
        print(f"      {x['points']:>5} {x['id'][-24:]} {'(无竞争)' if x in c0 else '(有认领)'} {x['_en'][:88]}")

print()
print("=== 最新 10 条（不论竞争） ===")
for x in sorted(t, key=lambda y: y["points"])[:10]:
    print(f"  {x['points']:>4} c{x['active_claims']}/p{x['pending_verifications']} {x['id'][-24:]} {x['_en'][:95]}")

print()
print("=== 无竞争里最新的 12 条 ===")
for x in sorted(c0, key=lambda y: y["points"])[:12]:
    print(f"  {x['points']:>4} {x['id'][-24:]} [{str(x.get('track'))[:22]}] {x['_en'][:90]}")
