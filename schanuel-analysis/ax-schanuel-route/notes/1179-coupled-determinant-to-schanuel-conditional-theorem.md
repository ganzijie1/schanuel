# Conditional global theorem: coupled determinant plus Ax--Schanuel implies Schanuel

This note connects the corrected coupled local object to the original
Ax--Schanuel route.

## 1. Arithmetic defect setup

Assume a minimal counterexample (c\in\mathbf C^m) with

\[
 r=\operatorname{trdeg}_{\mathbf Q}\mathbf Q(c,e^c)<m,
\]

and let (W) be the irreducible algebraic locus of ((c,e^c)).  Let
\(F=\overline{\mathbf Q}(W)\).  The finite inverse-jet coefficients and the
coupled Hermite/Ferrers determinant Δ_T lie in (F) after clearing the
simple logarithmic Jacobian denominator.

## 2. Exact hypotheses needed for a contradiction

For every sufficiently large interpolation order (T), suppose one can
construct a coupled relative determinant Δ_T satisfying:

1. **Coupled nonvanishing.**  The actual quotient minor, not a fixed
   Ferrers coordinate minor, is nonzero in (F).
2. **Boundary order.**  On a chosen normal projective model of (F), its
   distinguished boundary divisor has order at least
   \(\alpha T^2-O(T)\).
3. **Pole/height bound.**  The total pole height of Δ_T away from that
   divisor is at most
   \((\alpha-\varepsilon)T^2+O(T)\) for some fixed
   \(\varepsilon>0\).
4. **Ax--Schanuel annihilation.**  The assumed defect (r<m) makes the
   infinite interpolation functional vanish on the coupled packet.
5. **Analytic tail estimate.**  At the actual complex embedding of (F),
   the truncated determinant satisfies
   \[
   -\log|\Delta_T(c,e^c)|\ge\beta T^2-O(T)
   \]
   with β strictly larger than the normalized pole contribution in (3).

The boundary order in (2) is the place where the period-four surplus ledger
and the page-five coupled minors enter; condition (1) is the all-order
Plücker/Schur statement still missing.

## 3. Conditional conclusion

Under (1)--(5), the function-field product formula (or an equivalent adelic
specialization inequality) gives a lower bound for the actual complex value
whose logarithm is at least
\(\varepsilon T^2-O(T)\).  The analytic tail estimate gives an upper bound
with a strictly smaller quadratic coefficient.  For large (T) these are
incompatible.  Hence no minimal counterexample exists, and

\[
\operatorname{trdeg}_{\mathbf Q}\mathbf Q(c,e^c)\ge m
\]

for every (mathbf Q)-linearly independent (c), i.e. Schanuel's
conjecture.

This is a conditional theorem, not a proof: the remaining global work is
precisely to prove the coupled nonvanishing and the strict adelic height
gap.  It shows that the corrected local object is logically sufficient for
the Ax--Schanuel/exceptional-intersection route once those two estimates are
established.

