import Mathlib.Data.Finset.Max
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Section 2. At a fixed environment η a policy has a fixed score before
pair and review fees and fixed expected numbers of uses per submitted case. -/
namespace QCoTrust
noncomputable section

structure Policy where
  base : ℝ
  pairs : ℝ
  reviews : ℝ
  pairs_nonneg : 0 ≤ pairs
  reviews_nonneg : 0 ≤ reviews

/-- Adding access retains all conventional choices and adds no new zero-pair policy. -/
structure Menu where
  conventional : Finset Policy
  available : Finset Policy
  baseline : conventional.Nonempty
  retains : conventional ⊆ available
  sameRights : ∀ p ∈ available, p.pairs = 0 ↔ p ∈ conventional

def score (p : Policy) (price fee : ℝ) : ℝ :=
  p.base - p.pairs * price - p.reviews * fee

/-- A maximum of realized scores, attained by a policy in the original menu. -/
def best (s : Finset Policy) (hs : s.Nonempty) (f : Policy → ℝ) : ℝ :=
  (s.image f).max' (hs.image f)

theorem attains (s : Finset Policy) (hs : s.Nonempty) (f : Policy → ℝ) :
    ∃ p ∈ s, f p = best s hs f :=
  Finset.mem_image.mp (Finset.max'_mem (s.image f) (hs.image f))

theorem belowBest {s : Finset Policy} (hs : s.Nonempty) (f : Policy → ℝ)
    {p : Policy} (hp : p ∈ s) : f p ≤ best s hs f :=
  Finset.le_max' (s.image f) (f p) (Finset.mem_image_of_mem f hp)

namespace Menu
variable (m : Menu)

theorem available_nonempty : m.available.Nonempty :=
  m.baseline.mono m.retains

def classicalValue (fee : ℝ) : ℝ :=
  best m.conventional m.baseline (fun r => r.base - r.reviews * fee)

def accessValue (price fee : ℝ) : ℝ :=
  best m.available m.available_nonempty (fun p => score p price fee)

def gain (price fee : ℝ) : ℝ := m.accessValue price fee - m.classicalValue fee

theorem conventional_score {r : Policy} (hr : r ∈ m.conventional) (price fee : ℝ) :
    score r price fee = r.base - r.reviews * fee := by
  have hz := (m.sameRights r (m.retains hr)).mpr hr
  simp [score, hz]

/-- A team can decline the pair, so optimized access cannot hurt. -/
theorem gain_nonneg (price fee : ℝ) : 0 ≤ m.gain price fee := by
  obtain ⟨r, hr, hval⟩ := attains _ m.baseline (fun r => r.base - r.reviews * fee)
  apply sub_nonneg.mpr
  calc
    m.classicalValue fee = r.base - r.reviews * fee := hval.symm
    _ = score r price fee := (m.conventional_score hr price fee).symm
    _ ≤ m.accessValue price fee := belowBest m.available_nonempty (fun q => score q price fee) (m.retains hr)

/-- The existential witness must actually consume pairs. -/
theorem gain_iff_witness (price fee : ℝ) :
    0 < m.gain price fee ↔ ∃ p ∈ m.available,
      0 < p.pairs ∧ m.classicalValue fee < score p price fee := by
  unfold gain
  rw [sub_pos]
  constructor
  · intro h
    obtain ⟨p, hp, hv⟩ := attains _ m.available_nonempty (fun p => score p price fee)
    change score p price fee = m.accessValue price fee at hv
    have wins : m.classicalValue fee < score p price fee := hv.symm ▸ h
    refine ⟨p, hp, ?_, wins⟩
    by_contra hn
    have hz := le_antisymm (le_of_not_gt hn) p.pairs_nonneg
    have hc := (m.sameRights p hp).mp hz
    rw [m.conventional_score hc] at wins
    exact (not_lt_of_ge (belowBest m.baseline (fun r => r.base - r.reviews * fee) hc)) wins
  · rintro ⟨p, hp, _, h⟩
    exact lt_of_lt_of_le h (belowBest m.available_nonempty (fun q => score q price fee) hp)

/-- Theorem 1. One policy must satisfy every comparison simultaneously. -/
theorem theorem1 (price fee : ℝ) :
    0 < m.gain price fee ↔ ∃ p ∈ m.available, 0 < p.pairs ∧
      ∀ r ∈ m.conventional,
        p.pairs * price + (p.reviews - r.reviews) * fee < p.base - r.base := by
  rw [m.gain_iff_witness]
  constructor
  · rintro ⟨p, hp, hc, h⟩
    refine ⟨p, hp, hc, ?_⟩
    intro r hr
    have hb : r.base - r.reviews * fee ≤ m.classicalValue fee :=
      belowBest m.baseline (fun q => q.base - q.reviews * fee) hr
    unfold score at h
    linarith
  · rintro ⟨p, hp, hc, h⟩
    refine ⟨p, hp, hc, ?_⟩
    obtain ⟨r, hr, hv⟩ := attains _ m.baseline (fun r => r.base - r.reviews * fee)
    change r.base - r.reviews * fee = m.classicalValue fee at hv
    rw [← hv]
    unfold score
    linarith [h r hr]

/-- Equation 2 maximizes only over policies with positive expected usage. -/
def consuming : Finset Policy := m.available.filter (fun p => 0 < p.pairs)

def breakEven (fee : ℝ) (p : Policy) : ℝ :=
  (p.base - p.reviews * fee - m.classicalValue fee) / p.pairs

def ceiling (h : m.consuming.Nonempty) (fee : ℝ) : ℝ :=
  best m.consuming h (m.breakEven fee)

/-- No maximization over an empty set is needed. -/
theorem no_pair (he : ¬ m.consuming.Nonempty) (price fee : ℝ) :
    m.gain price fee = 0 := by
  refine le_antisymm (le_of_not_gt ?_) (m.gain_nonneg price fee)
  intro hg
  obtain ⟨p, hp, hn, _⟩ := (m.gain_iff_witness price fee).mp hg
  exact he ⟨p, Finset.mem_filter.mpr ⟨hp, hn⟩⟩

theorem beats_iff {p : Policy} (hp : 0 < p.pairs) (price fee : ℝ) :
    m.classicalValue fee < score p price fee ↔ price < m.breakEven fee p := by
  unfold score breakEven
  rw [lt_div_iff₀ hp]
  constructor <;> intro hx <;> linarith

/-- Theorem 1, price slice. Each inequality is strict. -/
theorem price_region (h : m.consuming.Nonempty) (price fee : ℝ) :
    0 < m.gain price fee ↔ price < m.ceiling h fee := by
  rw [m.gain_iff_witness]
  constructor
  · rintro ⟨p, hp, hn, hw⟩
    have hc : p ∈ m.consuming := Finset.mem_filter.mpr ⟨hp, hn⟩
    exact lt_of_lt_of_le ((m.beats_iff hn price fee).mp hw)
      (belowBest h (m.breakEven fee) hc)
  · intro hx
    obtain ⟨p, hp, hv⟩ := attains _ h (m.breakEven fee)
    obtain ⟨ha, hn⟩ := Finset.mem_filter.mp hp
    change m.breakEven fee p = m.ceiling h fee at hv
    exact ⟨p, ha, hn, (m.beats_iff hn price fee).mpr (lt_of_lt_of_eq hx hv.symm)⟩

theorem feasible_price (h : m.consuming.Nonempty) (fee : ℝ) :
    (∃ price : ℝ, 0 ≤ price ∧ 0 < m.gain price fee) ↔ 0 < m.ceiling h fee := by
  constructor
  · rintro ⟨price, hprice, hg⟩
    exact lt_of_le_of_lt hprice ((m.price_region h price fee).mp hg)
  · intro ht
    exact ⟨0, le_rfl, (m.price_region h 0 fee).mpr ht⟩

/-- At the ceiling, a consuming policy and the best conventional policy tie. -/
theorem boundary (h : m.consuming.Nonempty) (fee : ℝ) :
    m.gain (m.ceiling h fee) fee = 0 ∧
    ∃ p ∈ m.consuming, score p (m.ceiling h fee) fee = m.classicalValue fee := by
  constructor
  · refine le_antisymm (le_of_not_gt ?_) (m.gain_nonneg _ _)
    intro hg
    exact (lt_irrefl _) ((m.price_region h _ _).mp hg)
  · obtain ⟨p, hp, hv⟩ := attains _ h (m.breakEven fee)
    have hn : 0 < p.pairs := (Finset.mem_filter.mp hp).2
    refine ⟨p, hp, ?_⟩
    change m.breakEven fee p = m.ceiling h fee at hv
    unfold breakEven at hv
    have hh := (div_eq_iff (ne_of_gt hn)).mp hv
    unfold score
    linarith

/-- Holding policies and their consumption fixed, an increase in the pair price
cannot increase the optimized gain. -/
theorem price_antitone (fee : ℝ) : Antitone (fun price => m.gain price fee) := by
  intro lo hi hle
  obtain ⟨p, hp, hv⟩ := attains _ m.available_nonempty (fun p => score p hi fee)
  change score p hi fee = m.accessValue hi fee at hv
  apply sub_le_sub_right
  calc
    m.accessValue hi fee = score p hi fee := hv.symm
    _ ≤ score p lo fee := by
      unfold score
      linarith [mul_le_mul_of_nonneg_left hle p.pairs_nonneg]
    _ ≤ m.accessValue lo fee := belowBest m.available_nonempty (fun q => score q lo fee) hp

end Menu
end
end QCoTrust
