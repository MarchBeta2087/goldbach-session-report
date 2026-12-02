# 第二轮的判据产物

| 文件 | 内容 |
|---|---|
| `Task6d5aa254_reduction.lean` | `L-goldbach-cut-6d5aa254cb1b84ecc9cf48aa` 的冻结命题 ⇒ `L-goldbach-linnik-six-subpower-shift`（开放路线目标）的 **Lean 机器核验**归约。本机 `lake env lean` exit 0，无 `sorry`/公理。编译需要 goldbach-proofs 的 `lean/`（Mathlib 缓存）。 |
| `round2-summary.json` | 1297 条可领池的快照计数：还原 523 条（415 父 + 108 前提）、degenerate cut 110 条（29 前提级 + 81 组）。 |
| `round2-findings.json` | `tools/task_audit.py duplicates` 在 `e55f64b25` 上的 29 条**前提级**发现（`restates_parent` / `premise_implies_parent` / `numeric_variant_of_parent`），含父子守卫列表与对应 task id。 |

生成方式（需要在 goldbach-proofs checkout 上跑）：

```bash
python tools/task_audit.py --repo /path/to/goldbach-work statements \
    --ids pool.json --stats --json recovered.json
python tools/task_audit.py --repo /path/to/goldbach-work duplicates --json duplicates.json
```

`pool.json` 由 `python tools/goldbach.py tasks --limit 1297 > pool.json` 生成（只查一次）。

注意：归约是**单向**的（冻结命题 ⇒ 路线目标），说明该任务至少与开放目标一样难，不构成对任务的证明；`duplicates` 是语法级复核候选，不构成数学判定。
