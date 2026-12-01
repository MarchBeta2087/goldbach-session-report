import hashlib, json, os, re

repo = r"C:\Users\msgoogle\goldbach_research\goldbach-work"
cuts_dir = os.path.join(repo, "lean", "Conjectures", "Cuts")

tasks = json.load(open(r"C:\Users\msgoogle\goldbach_research\tasks_all.json", encoding="utf-8"))["tasks"]
avail = {t["id"][-24:]: t for t in tasks}


def key_of(stmt):
    return hashlib.sha256(("goldbach\n" + stmt).encode()).hexdigest()[:24]


def depth0_groups(text, end):
    groups = []
    depth = 0
    start = -1
    for i in range(end):
        c = text[i]
        if c == "(":
            if depth == 0:
                start = i
            depth += 1
        elif c == ")":
            depth -= 1
            if depth == 0 and start >= 0:
                groups.append((start, i))
                start = -1
    return groups


proven = {}
provided = {}
hyp = []

files = sorted(os.listdir(cuts_dir))
parsed = 0
for fn in files:
    if not fn.endswith(".lean") or not (fn.startswith("Task") or fn.startswith("Cut")):
        continue
    path = os.path.join(cuts_dir, fn)
    try:
        text = open(path, encoding="utf-8").read().replace("\r\n", "\n")
    except (OSError, UnicodeDecodeError):
        continue
    m = re.search(r"^theorem (\S+)", text, re.M)
    if not m:
        continue
    by = text.find(":= by", m.end())
    if by < 0:
        continue
    groups = depth0_groups(text, by)
    if not groups:
        continue
    s, e = groups[-1]
    conclusion = text[s + 1:e]
    parsed += 1
    if fn.startswith("Task"):
        proven[key_of(conclusion)] = (fn, conclusion)
    else:
        provided[key_of(conclusion)] = (fn, conclusion)
    for (gs, ge) in groups[:-1]:
        stmt = text[gs + 1:ge]
        if " : " in stmt:
            hyp.append((fn, stmt))

print("files parsed:", parsed, "| proven:", len(proven), "| cut conclusions:", len(provided), "| hyp:", len(hyp), flush=True)

hits = {}
for fn, stmt in hyp:
    k = key_of(stmt)
    if k in avail:
        hits.setdefault(k, (fn, stmt))
print("recovered available statements:", len(hits), flush=True)

# also: available ids whose statement equals a cut conclusion (means it is published premise == conclusion?)
print()
print("=== strip trailing trivial conjuncts -> check against proven statements ===")
TRIV = re.compile(r"^\(?\s*0\s*(?::\s*\u2115)?\s*\)?\s*\u2264\s*x\d+\s*$")
found = 0
for k, (fn, stmt) in hits.items():
    cur = stmt.strip()
    for _ in range(4):
        idx = cur.rfind(" \u2227 ")
        if idx < 0:
            break
        head, tail = cur[:idx].strip(), cur[idx + 3:].strip()
        trivial = bool(TRIV.match(tail))
        kk = key_of(head)
        if trivial:
            status = "PROVEN" if kk in proven else ("CUT_CONCL" if kk in provided else "unproven")
            print(f"{k}: strip {tail!r} -> {kk} {status}")
            found += 1
        cur = head

print("strip-hits:", found)
json.dump({k: v[1] for k, v in hits.items()}, open(r"C:\Users\msgoogle\goldbach_research\recovered.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# extra: among recovered statements, which have a matching proven statement in the *other* direction
print()
print("=== recovered statements whose key has a Task file but no avail (already proven) ===")
n = 0
for k, (fn, stmt) in hits.items():
    if k in proven:
        print("PROVEN-but-listed:", k, fn)
        n += 1
print("count:", n)
