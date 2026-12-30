import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

set_option maxHeartbeats 1000000
set_option maxRecDepth 4096
open Finset BigOperators

/-! # Ding's open problem 3: the constant value minus two is impossible

A sign row of length `N` is `A : ZMod N → ℤ` with every value `1` or `-1`, and its periodic
autocorrelation at shift `s` is `PAF A s = ∑ j, A j * A (j + s)`. Ding (HKUST slides, September
2008, page 14, open problem 3) asks whether some binary sequence of period `N ≡ 2 (mod 4)` has a
single constant out-of-phase autocorrelation, `2` or `-2`. For the value `-2` the answer is no for
every `N > 2`, and no congruence hypothesis on `N` is needed: this file proves it.

The argument: summing the autocorrelation over every shift gives the square of the row sum, which
here would be `N - 2(N-1) = 2 - N`, negative. -/
namespace Ding

/-- The periodic autocorrelation of a row at shift `s`. -/
def PAF {N : ℕ} [NeZero N] (A : ZMod N → ℤ) (s : ZMod N) : ℤ := ∑ j : ZMod N, A j * A (j + s)

/-- Summing the autocorrelation over all shifts gives the square of the row sum. -/
theorem sum_PAF {N : ℕ} [NeZero N] (A : ZMod N → ℤ) :
    ∑ s : ZMod N, PAF A s = (∑ j : ZMod N, A j) ^ 2 := by
  have paso : ∀ j : ZMod N, ∑ s : ZMod N, A j * A (j + s) = A j * ∑ k : ZMod N, A k := by
    intro j
    rw [← Finset.mul_sum]
    congr 1
    exact Fintype.sum_equiv (Equiv.addLeft j) _ _ (fun s => rfl)
  unfold PAF
  rw [Finset.sum_comm]
  simp_rw [paso]
  rw [← Finset.sum_mul, sq]

/-- At shift zero the autocorrelation of a sign row is its length. -/
theorem PAF_zero {N : ℕ} [NeZero N] (A : ZMod N → ℤ) (hsign : ∀ j, A j = 1 ∨ A j = -1) :
    PAF A 0 = (N : ℤ) := by
  have uno : ∀ j : ZMod N, A j * A (j + 0) = 1 := by
    intro j
    rw [add_zero]
    rcases hsign j with h | h <;> rw [h] <;> norm_num
  unfold PAF
  rw [Finset.sum_congr rfl (fun j _ => uno j)]
  simp [Finset.card_univ, ZMod.card]

/-- **Theorem 24(a).** No sign row of length `N > 2` has periodic autocorrelation equal to `-2`
at every nonzero shift. This answers the `-2` half of Ding's open problem 3. -/
theorem no_constant_neg_two {N : ℕ} [NeZero N] (A : ZMod N → ℤ)
    (hsign : ∀ j, A j = 1 ∨ A j = -1) (hN : 2 < N)
    (h : ∀ s : ZMod N, s ≠ 0 → PAF A s = -2) : False := by
  have hcard : (Finset.univ.erase (0 : ZMod N)).card = N - 1 := by
    rw [Finset.card_erase_of_mem (Finset.mem_univ _), Finset.card_univ, ZMod.card]
  have hrest : ∑ s ∈ Finset.univ.erase (0 : ZMod N), PAF A s = -2 * ((N : ℤ) - 1) := by
    rw [Finset.sum_congr rfl (fun s hs => h s (Finset.mem_erase.mp hs).1)]
    rw [Finset.sum_const, hcard, nsmul_eq_mul]
    have : ((N - 1 : ℕ) : ℤ) = (N : ℤ) - 1 := by
      have : 1 ≤ N := le_of_lt (lt_trans one_lt_two hN)
      push_cast [this]
      ring
    rw [this]
    ring
  have htotal : (∑ j : ZMod N, A j) ^ 2 = 2 - (N : ℤ) := by
    rw [← sum_PAF A, ← Finset.sum_erase_add _ _ (Finset.mem_univ (0 : ZMod N)), hrest,
      PAF_zero A hsign]
    ring
  have hpos : (0 : ℤ) ≤ (∑ j : ZMod N, A j) ^ 2 := sq_nonneg _
  have hneg : 2 - (N : ℤ) < 0 := by
    have : (2 : ℤ) < (N : ℤ) := by exact_mod_cast hN
    linarith
  rw [htotal] at hpos
  linarith

end Ding

#print axioms Ding.no_constant_neg_two
