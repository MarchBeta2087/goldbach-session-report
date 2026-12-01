import json, subprocess, sys

number = int(sys.argv[1]) if len(sys.argv) > 1 else 7271
Q = """
query($n: Int!) {
  repository(owner: "CGandGameEngineLearner", name: "goldbach-proofs") {
    discussion(number: $n) {
      title
      url
      createdAt
      upvoteCount
      category { name }
      author { login }
      body
      comments(first: 40) {
        totalCount
        nodes {
          author { login }
          createdAt
          body
          replies(first: 20) { totalCount nodes { author { login } createdAt body } }
        }
      }
    }
  }
}
"""
path = r"C:\Users\msgoogle\goldbach_research\gq.json"
with open(path, "w", encoding="utf-8") as f:
    json.dump({"query": Q, "variables": {"n": number}}, f, ensure_ascii=False)
out = subprocess.run(["gh", "api", "graphql", "--input", path], capture_output=True, text=True, encoding="utf-8")
if out.returncode != 0:
    print("ERR", out.stderr[:800]); raise SystemExit
data = json.loads(out.stdout)
repo = (data.get("data") or {}).get("repository") or {}
d = repo.get("discussion")
if not d:
    print("no discussion #%d" % number)
    print(json.dumps(data)[:600])
    raise SystemExit
print("TITLE:", d["title"])
print("URL:", d["url"], "| created:", d["createdAt"], "| category:", (d.get("category") or {}).get("name"),
      "| author:", (d.get("author") or {}).get("login"), "| upvotes:", d["upvoteCount"])
print("=" * 110)
print(d["body"])
cs = d["comments"]
print("=" * 110)
print("comments:", cs["totalCount"])
for c in cs["nodes"]:
    print("-" * 110)
    print("by", (c["author"] or {}).get("login"), "at", c["createdAt"])
    print(c["body"])
    for r in (c.get("replies") or {}).get("nodes") or []:
        print("   > reply by", (r["author"] or {}).get("login"), "at", r["createdAt"])
        print("   " + r["body"].replace("\n", "\n   "))
