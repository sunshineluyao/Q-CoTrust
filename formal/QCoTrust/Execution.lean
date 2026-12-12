import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

/-! Section 3, execution lemma. The probabilistic assumptions are encoded by
the four product weights for independent implementation errors. Zero or two
flips preserve a correct parity, and a single flip repairs an incorrect one. -/
namespace QCoTrust
noncomputable section

def executed (p a b : ℝ) : ℝ :=
  p * (a*b + (1-a)*(1-b)) + (1-p) * (a*(1-b) + (1-a)*b)

theorem execution_lemma (p a b : ℝ) :
    executed p a b = 1/2 + (p - 1/2) * (2*a - 1) * (2*b - 1) := by
  unfold executed
  ring

/-- Both routes must have the same two independent reliabilities. -/
theorem execution_margin (B pQ pC a b : ℝ) :
    B * (executed pQ a b - executed pC a b) =
    B * (pQ - pC) * (2*a - 1) * (2*b - 1) := by
  rw [execution_lemma, execution_lemma]
  ring

theorem chance_executor (p b : ℝ) : executed p (1/2) b = 1/2 := by
  rw [execution_lemma]
  ring

end
end QCoTrust
