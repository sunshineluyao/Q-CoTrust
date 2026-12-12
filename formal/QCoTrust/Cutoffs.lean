import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Section 2, eligible case with a ready pair and identical other costs.
Results hold algebraically over the reals. In the application, intersect prices
with [0,∞) and probabilities with [0,1]. -/
namespace QCoTrust
noncomputable section

/-- B = V + L, the value of turning a failure into success. -/
def payoff (B L probability cost : ℝ) : ℝ := B * probability - L - cost

def wins (B L pC pQ h cP cR : ℝ) : Prop :=
  max (payoff B L pC 0) (payoff B L h cR) < payoff B L pQ cP

def capPrice (B pC pQ h cR : ℝ) : ℝ :=
  min (B * (pQ - pC)) (cR + B * (pQ - h))

variable (B L pC pQ h cP cR : ℝ)

/-- Theorem 1a. Compare to both local action and expert review. -/
theorem theorem1a : wins B L pC pQ h cP cR ↔ cP < capPrice B pC pQ h cR := by
  unfold wins payoff capPrice
  rw [max_lt_iff, lt_min_iff]
  constructor <;> rintro ⟨hl, hr⟩ <;> constructor <;> linarith

/-- The nonnegative part of the price region is nonempty exactly in this case. -/
theorem price_exists :
    (∃ x : ℝ, 0 ≤ x ∧ wins B L pC pQ h x cR) ↔
      0 < B * (pQ - pC) ∧ B * (h - pQ) < cR := by
  constructor
  · rintro ⟨x, hx, hw⟩
    rw [theorem1a, capPrice, lt_min_iff] at hw
    constructor <;> linarith [hw.1, hw.2]
  · rintro ⟨hl, hr⟩
    refine ⟨0, le_rfl, ?_⟩
    rw [theorem1a, capPrice, lt_min_iff]
    exact ⟨hl, by linarith⟩

/-- Theorem 1b. A price too high for the local comparison rules out any fee. -/
theorem theorem1b :
    wins B L pC pQ h cP cR ↔
      cP < B * (pQ - pC) ∧ cP + B * (h - pQ) < cR := by
  rw [theorem1a, capPrice, lt_min_iff]
  constructor <;> rintro ⟨hl, hr⟩ <;> exact ⟨hl, by linarith⟩

/-- Theorem 1c. Expert accuracy is conditional on referral. -/
theorem theorem1c (hB : 0 < B) :
    wins B L pC pQ h cP cR ↔
      cP < B * (pQ - pC) ∧ h < pQ + (cR - cP) / B := by
  rw [theorem1b]
  have equiv : h < pQ + (cR - cP) / B ↔ h - pQ < (cR - cP) / B := by
    constructor <;> intro hx <;> linarith
  rw [equiv, lt_div_iff₀ hB]
  constructor <;> rintro ⟨hl, hr⟩ <;> exact ⟨hl, by linarith⟩

/-- At the exact price ceiling the pair only ties the best alternative. -/
theorem ceiling_tie :
    payoff B L pQ (capPrice B pC pQ h cR) =
      max (payoff B L pC 0) (payoff B L h cR) := by
  unfold payoff capPrice
  rcases le_total (B * (pQ - pC)) (cR + B * (pQ - h)) with hl | hr
  · rw [min_eq_left hl, max_eq_left (by linarith)]
    linarith
  · rw [min_eq_right hr, max_eq_right (by linarith)]
    linarith

/-- Exact witness shared with scripts/counterexample_tie.smt2. -/
theorem tie_counterexample :
    (1:ℝ) / 4 ≤ capPrice 4 (3/4) (7/8) (15/16) (1/2) ∧
    ¬ wins 4 1 (3/4) (7/8) (15/16) (1/4) (1/2) := by
  norm_num [theorem1a, capPrice, le_min_iff, lt_min_iff]

end
end QCoTrust
