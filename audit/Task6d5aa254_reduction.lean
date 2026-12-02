import Mathlib

/-!
Local audit for the claim L-goldbach-cut-6d5aa254cb1b84ecc9cf48aa.

The frozen proposition (verbatim from the claim receipt, bound as `h`) is the
"large range" premise of a cut of L-goldbach-linnik-six-subpower-shift.  This file
proves that the frozen proposition IMPLIES the route target itself, so the task is
at least as hard as that open target (absent from verified-imports.json).
It is an audit artifact, not a proof of the task and not a submission.
-/

theorem frozen_implies_route_target
    (h : ∀ (x1 : ℝ), (0 : ℝ) < x1 → (0 : ℝ) < x1 → ∃ (x4 : ℕ), ∀ (x5 : ℕ), x4 ≤ x5 → Even x5 → (0 : ℕ) < {x8 ∈ (Finset.range (x5 + (1 : ℕ))).product (Fintype.piFinset fun (x8 : Fin (6 : ℕ)) => Finset.range (x5 + (1 : ℕ))) | Nat.Prime x8.1 ∧ Nat.Prime (x5 - (x8.1 + ∑ x9 : Fin (6 : ℕ), (2 : ℕ) ^ (x8.2 x9 + (1 : ℕ)))) ∧ (↑(∑ x9 : Fin (6 : ℕ), (2 : ℕ) ^ (x8.2 x9 + (1 : ℕ))) : ℝ) ≤ (↑x5 : ℝ) ^ x1}.card) :
    ∀ ε : ℝ, 0 < ε → ∃ N₀ : ℕ, ∀ N : ℕ, N₀ ≤ N → Even N →
      ∃ p q : ℕ, Nat.Prime p ∧ Nat.Prime q ∧ ∃ a : Fin 6 → ℕ,
        N = p + q + ∑ i : Fin 6, 2 ^ (a i + 1) ∧
        ((∑ i : Fin 6, (2 : ℕ) ^ (a i + 1) : ℕ) : ℝ) ≤ (N : ℝ) ^ ε := by
  intro ε hε
  obtain ⟨N₀, hN₀⟩ := h ε hε hε
  refine ⟨N₀, fun N hN hEven => ?_⟩
  obtain ⟨x8, hx8⟩ := Finset.card_pos.mp (hN₀ N hN hEven)
  rw [Finset.mem_filter] at hx8
  obtain ⟨-, hp, hq, hS⟩ := hx8
  have hq2 : 2 ≤ N - (x8.1 + ∑ x9 : Fin (6 : ℕ), (2 : ℕ) ^ (x8.2 x9 + (1 : ℕ))) :=
    hq.two_le
  have hle : x8.1 + ∑ x9 : Fin (6 : ℕ), (2 : ℕ) ^ (x8.2 x9 + (1 : ℕ)) ≤ N := by omega
  exact ⟨x8.1, N - (x8.1 + ∑ x9 : Fin (6 : ℕ), (2 : ℕ) ^ (x8.2 x9 + (1 : ℕ))),
    hp, hq, x8.2, by omega, hS⟩
