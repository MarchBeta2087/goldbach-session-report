import math
from fractions import Fraction as F

L0 = F(46755389909332266, 10 ** 16)
SH = F(1, 2)
RAW = [
    ("0.0000000000000000", "0.0000000000000000", 0),
    ("0.0000000000000000", "2.6755315227781047", 0),
    ("0.0000000000000000", "3.6755389909332270", 0),
    ("1.0000008688617834", "3.6755389909332270", 0),
    ("1.8473248398366033", "0.0000000000000000", 0),
    ("2.6617145214217546", "3.6755389909332270", 0),
    ("3.6755380924375394", "3.6755389909332270", 0),
    ("3.6755380924375394", "2.6755378679362884", 0),
    ("3.6755380924375394", "1.5620779956940087", 0),
    ("3.6755380924375394", "0.0000000000000000", 0),
    ("2.7450846468924719", "0.8030208635110467", 1),
    ("2.5271311108445103", "2.0650137825521684", 2),
    ("1.8176733839134585", "2.7757155957220658", 2),
    ("1.7886247981373979", "1.3787193621490645", 2),
    ("1.0755090294321699", "2.0851007078799766", 2),
    ("0.9360434551231871", "0.7874870545544742", 2),
    ("0.2042024707381843", "1.4713287663142702", 2),
]
ANG = [0.0, 0.6393848787276846, 0.8760638127044440]

def rat_cs(alpha, maxden=10 ** 8):
    if alpha == 0.0:
        return F(1), F(0)
    t = F(math.tan(alpha / 2)).limit_denominator(maxden)
    return (1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)

CS = [rat_cs(a) for a in ANG]
tiles = [(F(x) + SH, F(y) + SH, k) for (x, y, k) in RAW]
LW, LD = 46756, 10000
L = F(LW, LD)
DELTA = F(10, 1000000)
DEN = 10 ** 7
tau = (L - L0) / 2
half = L / 2
centres = []
for (x, y, k) in tiles:
    nx = half + (1 + DELTA) * (x + tau - half)
    ny = half + (1 + DELTA) * (y + tau - half)
    centres.append((F(round(nx * DEN), DEN), F(round(ny * DEN), DEN)))

CXv = [c[0] for c in centres]
CYv = [c[1] for c in centres]
CAv = [CS[t[2]][0] for t in tiles]
CBv = [CS[t[2]][1] for t in tiles]

def lr(q):
    if q.denominator == 1:
        return f"({q.numerator} : \u211d)"
    return f"(({q.numerator} : \u211d) / {q.denominator})"

def match_def(name, values):
    rows = "\n".join(f"  | {i} => {lr(v)}" for i, v in enumerate(values))
    return (f"private noncomputable def {name} (i : Fin 17) : \u211d :=\n"
            f"  match i.val with\n{rows}\n  | _ => 0\n")

# pick the best separating axis for every pair
def pick_axis(i, j):
    ci, cj = centres[i], centres[j]
    ai, bi = CAv[i], CBv[i]
    aj, bj = CAv[j], CBv[j]
    best = None
    for n in ((ai, bi), (-bi, ai), (aj, bj), (-bj, aj)):
        d = abs(n[0] * (cj[0] - ci[0]) + n[1] * (cj[1] - ci[1]))
        hi = (abs(n[0] * ai + n[1] * bi) + abs(n[0] * (-bi) + n[1] * ai)) / 2
        hj = (abs(n[0] * aj + n[1] * bj) + abs(n[0] * (-bj) + n[1] * aj)) / 2
        m = d - (hi + hj)
        if best is None or m > best[0]:
            best = (m, n)
    return best

HEAD = """import Mathlib

/-- Open interior of the unit square with centre `(x, y)` and first edge direction `(a, b)`. -/
def inside (x y a b X Y : \u211d) : Prop :=
  |a * (X - x) + b * (Y - y)| < 1 / 2 \u2227 |(-b) * (X - x) + a * (Y - y)| < 1 / 2

/-- Seventeen unit squares fit in a square of side `s`. -/
def fits (n : \u2115) (s : \u211d) : Prop :=
  0 \u2264 s \u2227 \u2203 x y a b : Fin n \u2192 \u211d,
    (\u2200 i, a i ^ 2 + b i ^ 2 = 1 \u2227 |a i| + |b i| \u2264 2 * x i \u2227 |a i| + |b i| \u2264 2 * (s - x i) \u2227
      |a i| + |b i| \u2264 2 * y i \u2227 |a i| + |b i| \u2264 2 * (s - y i)) \u2227
    (\u2200 i j, i \u2260 j \u2192 \u2200 X Y : \u211d,
      inside (x i) (y i) (a i) (b i) X Y \u2192 \u00ac inside (x j) (y j) (a j) (b j) X Y)

/-- Projection bound for a point of a rotated unit square. -/
private lemma proj_bound {cx cy a b X Y n1 n2 : \u211d} (hframe : a ^ 2 + b ^ 2 = 1)
    (h : inside cx cy a b X Y) :
    |n1 * (X - cx) + n2 * (Y - cy)|
      \u2264 (|n1 * a + n2 * b| + |n1 * (-b) + n2 * a|) / 2 := by
  obtain \u27e8h1, h2\u27e9 := h
  have hd1 : (n1 * a + n2 * b) * a + (n1 * (-b) + n2 * a) * (-b) = n1 := by
    linear_combination n1 * hframe
  have hd2 : (n1 * a + n2 * b) * b + (n1 * (-b) + n2 * a) * a = n2 := by
    linear_combination n2 * hframe
  have e : n1 * (X - cx) + n2 * (Y - cy)
      = (n1 * a + n2 * b) * (a * (X - cx) + b * (Y - cy))
        + (n1 * (-b) + n2 * a) * ((-b) * (X - cx) + a * (Y - cy)) := by
    linear_combination -((X - cx) * hd1 + (Y - cy) * hd2)
  rw [e]
  have hstep : |(n1 * a + n2 * b) * (a * (X - cx) + b * (Y - cy))
        + (n1 * (-b) + n2 * a) * ((-b) * (X - cx) + a * (Y - cy))|
      \u2264 |n1 * a + n2 * b| * |a * (X - cx) + b * (Y - cy)|
        + |n1 * (-b) + n2 * a| * |(-b) * (X - cx) + a * (Y - cy)| := by
    refine (abs_add_le _ _).trans_eq ?_
    rw [abs_mul, abs_mul]
  have hA : |n1 * a + n2 * b| * |a * (X - cx) + b * (Y - cy)|
      \u2264 |n1 * a + n2 * b| * (1 / 2) :=
    mul_le_mul_of_nonneg_left h1.le (abs_nonneg _)
  have hB : |n1 * (-b) + n2 * a| * |(-b) * (X - cx) + a * (Y - cy)|
      \u2264 |n1 * (-b) + n2 * a| * (1 / 2) :=
    mul_le_mul_of_nonneg_left h2.le (abs_nonneg _)
  linarith

/-- Two rotated unit squares separated along `n` cannot share an interior point. -/
private lemma sep_contra {cx1 cy1 a1 b1 cx2 cy2 a2 b2 n1 n2 X Y : \u211d}
    (h1 : a1 ^ 2 + b1 ^ 2 = 1) (h2 : a2 ^ 2 + b2 ^ 2 = 1)
    (hsep : (|n1 * a1 + n2 * b1| + |n1 * (-b1) + n2 * a1|) / 2
      + (|n1 * a2 + n2 * b2| + |n1 * (-b2) + n2 * a2|) / 2
      < |n1 * (cx2 - cx1) + n2 * (cy2 - cy1)|)
    (hi : inside cx1 cy1 a1 b1 X Y) (hj : inside cx2 cy2 a2 b2 X Y) : False := by
  set A : \u211d := n1 * (X - cx2) + n2 * (Y - cy2) with hA
  set B : \u211d := n1 * (X - cx1) + n2 * (Y - cy1) with hB
  have eA : |A| \u2264 (|n1 * a2 + n2 * b2| + |n1 * (-b2) + n2 * a2|) / 2 := by
    rw [hA]
    exact proj_bound (n1 := n1) (n2 := n2) h2 hj
  have eB : |B| \u2264 (|n1 * a1 + n2 * b1| + |n1 * (-b1) + n2 * a1|) / 2 := by
    rw [hB]
    exact proj_bound (n1 := n1) (n2 := n2) h1 hi
  have htri : |B - A| \u2264 |B| + |A| := by
    simpa [sub_eq_add_neg] using abs_add_le B (-A)
  have hBA : n1 * (cx2 - cx1) + n2 * (cy2 - cy1) = B - A := by
    rw [hA, hB]
    ring
  rw [hBA] at hsep
  linarith [eA, eB, htri, hsep]

"""

parts = [HEAD]
parts.append(match_def("cx", CXv)); parts.append("\n")
parts.append(match_def("cy", CYv)); parts.append("\n")
parts.append(match_def("ca", CAv)); parts.append("\n")
parts.append(match_def("cb", CBv)); parts.append("\n")

# per-pair lemmas with explicit numbers
for i in range(17):
    for j in range(i):
        m, (n1, n2) = pick_axis(i, j)
        assert m > 0, (i, j, m)
        parts.append(
            f"private lemma nd_{i}_{j} (X Y : \u211d) :\n"
            f"    \u00ac (inside {lr(CXv[i])} {lr(CYv[i])} {lr(CAv[i])} {lr(CBv[i])} X Y \u2227 "
            f"inside {lr(CXv[j])} {lr(CYv[j])} {lr(CAv[j])} {lr(CBv[j])} X Y) := by\n"
            f"  rintro \u27e8h1, h2\u27e9\n"
            f"  exact sep_contra (n1 := {lr(n1)}) (n2 := {lr(n2)})\n"
            f"    (by norm_num) (by norm_num) (by norm_num) h1 h2\n\n")

SAT = "\u27e8h1, h2\u27e9"
pair_lines = []
for i in range(17):
    pair_lines.append("    \u00b7 fin_cases j")
    for j in range(17):
        if i == j:
            pair_lines.append("      \u00b7 exact absurd rfl hij")
        elif j < i:
            pair_lines.append(f"      \u00b7 exact nd_{i}_{j} X Y \u27e8hi, hj\u27e9")
        else:
            pair_lines.append(f"      \u00b7 exact nd_{j}_{i} X Y \u27e8hj, hi\u27e9")

body = "\n".join(pair_lines)
parts.append(f"""/-- A packing that fits an `s`-square fits every larger side. -/
theorem fits_mono {{n : \u2115}} {{s s' : \u211d}} (h : fits n s) (hss : s \u2264 s') : fits n s' := by
  obtain \u27e8hs, x, y, a, b, hbox, hdisj\u27e9 := h
  refine \u27e8le_trans hs hss, x, y, a, b, ?_, hdisj\u27e9
  intro i
  obtain \u27e8h1, h2, h3, h4, h5\u27e9 := hbox i
  exact \u27e8h1, h2, by linarith, h4, by linarith\u27e9

set_option maxHeartbeats 1000000 in
theorem seventeen_fits_46756 : fits 17 ({LW} / {LD}) := by
  refine \u27e8by norm_num, cx, cy, ca, cb, ?_, ?_\u27e9
  \u00b7 intro i
    fin_cases i <;>
      refine \u27e8?_, ?_, ?_, ?_, ?_\u27e9 <;>
      simp only [ca, cb, cx, cy] <;> norm_num
  \u00b7 intro i j hij X Y hi hj
    fin_cases i
{body}
""")

src = "".join(parts)
path = r"C:\Users\msgoogle\goldbach_research\goldbach-work\lean\.lake\scratch\Seventeen.lean"
with open(path, "w", encoding="utf-8") as f:
    f.write(src)
print("written", len(src), "bytes;", 17 * 16 // 2, "pair lemmas")
