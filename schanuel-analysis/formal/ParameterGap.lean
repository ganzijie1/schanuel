import Mathlib

/-!
# Ghidelli--Roy parameter gap

This file verifies the algebraic inequality used in `DERIVATION-ATTEMPT.md`.
It shows that the small-value exponent required by Ghidelli's bidegree theorem
lies strictly above the exponent available in Roy's Schanuel-equivalent
auxiliary-polynomial construction.
-/

private theorem gap_numerator_pos {A q : ℝ}
    (hA0 : 0 < A) (hA1 : A < 1) (hAq : A < q) :
    0 < (1 + q) ^ 2 - A * (1 + 3 * q) := by
  have hq0 : 0 < q := lt_trans hA0 hAq
  have hcoef : 0 < 1 + 3 * q := by nlinarith
  by_cases hq1 : q ≤ 1
  · have hmul : A * (1 + 3 * q) < q * (1 + 3 * q) :=
      mul_lt_mul_of_pos_right hAq hcoef
    have hbase : 0 ≤ (1 - q) * (1 + 2 * q) :=
      mul_nonneg (sub_nonneg.mpr hq1) (by nlinarith)
    nlinarith
  · have hq1' : 1 < q := lt_of_not_ge hq1
    have hmul : A * (1 + 3 * q) < 1 * (1 + 3 * q) :=
      mul_lt_mul_of_pos_right hA1 hcoef
    have hbase : 0 < q * (q - 1) := mul_pos hq0 (sub_pos.mpr hq1')
    nlinarith

theorem ghidelli_threshold_above_roy
    {t beta tau delta : ℝ}
    (ht0 : 0 ≤ t) (ht1 : t ≤ 1)
    (htau0 : 1 < tau) (htau1 : tau < 1 + t)
    (hbeta : tau < beta)
    (hdelta :
      (tau - t) * (1 + t - tau) / (beta + 1 - tau) < delta) :
    (1 + t + beta) / 2 < 1 + t + beta - tau + delta := by
  let A := tau - t
  let q := beta - t
  have hA0 : 0 < A := by dsimp [A]; nlinarith
  have hA1 : A < 1 := by dsimp [A]; nlinarith
  have hAq : A < q := by dsimp [A, q]; nlinarith
  have hnum : 0 < (1 + q) ^ 2 - A * (1 + 3 * q) :=
    gap_numerator_pos hA0 hA1 hAq
  have hden : 0 < beta + 1 - tau := by nlinarith
  have hid :
      2 * (beta + 1 - tau) *
          ((1 + t + beta - tau +
              (tau - t) * (1 + t - tau) / (beta + 1 - tau)) -
            (1 + t + beta) / 2) =
        (1 + q) ^ 2 - A * (1 + 3 * q) := by
    dsimp [A, q]
    field_simp [ne_of_gt hden]
    <;> ring
  have hprod :
      0 < 2 * (beta + 1 - tau) *
          ((1 + t + beta - tau +
              (tau - t) * (1 + t - tau) / (beta + 1 - tau)) -
            (1 + t + beta) / 2) := by
    rw [hid]
    exact hnum
  have hfactor : 0 < 2 * (beta + 1 - tau) := by positivity
  have hgap :
      0 < (1 + t + beta - tau +
              (tau - t) * (1 + t - tau) / (beta + 1 - tau)) -
            (1 + t + beta) / 2 := by
    rcases (mul_pos_iff.mp hprod) with h | h
    · exact h.2
    · exact (not_lt_of_ge hfactor.le h.1).elim
  nlinarith

theorem ghidelli_roy_parameter_regions_disjoint
    {t beta tau delta nuG nuR : ℝ}
    (ht0 : 0 ≤ t) (ht1 : t ≤ 1)
    (htau0 : 1 < tau) (htau1 : tau < 1 + t)
    (hbeta : tau < beta)
    (hdelta :
      (tau - t) * (1 + t - tau) / (beta + 1 - tau) < delta)
    (hG : 1 + t + beta - tau + delta ≤ nuG)
    (hR : nuR < (1 + t + beta) / 2) :
    nuR < nuG := by
  have hgap := ghidelli_threshold_above_roy
    ht0 ht1 htau0 htau1 hbeta hdelta
  linarith
