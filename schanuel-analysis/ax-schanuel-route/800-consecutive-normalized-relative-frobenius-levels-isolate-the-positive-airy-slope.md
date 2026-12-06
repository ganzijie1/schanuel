# Consecutive normalized relative Frobenius levels isolate the positive Airy slope

## Status

- **THEOREM:** for a block Frobenius extension with unit boundary eigenvalue
  `a`, quotient Frobenius `F`, and non-equivariant return row `c`, the
  difference of two consecutive normalized return rows is exactly
  `a^(-N-1)cF^N`.
- **POSITIVE CONSEQUENCE:** bounded unit-root accumulation cancels identically;
  if `F` has positive slopes and `c` sees a positive-slope component, the
  multilevel difference acquires linearly growing valuation.
- **STRUCTURAL ADVANCE:** the marked relative Airy pair of Note 799 supplies
  precisely the block extension and nonhorizontal return needed for this
  mechanism.  It evades the same-slope round-trip obstruction because the
  return is not Frobenius equivariant and consecutive levels remove its
  bounded commutator sum.
- **OPEN GATES:** compute the actual relative Dwork row `c`, prove it sees the
  minimal Airy slope after integral normalization, and charge the Dwork `pi`
  and all interpolation-height factors.

## 1. Block Frobenius model

Work first at a fixed Teichmuller fibre, after replacing Frobenius by a residue
degree iterate so that it is linear over the coefficient DVR `O`.  Let

\[
 \Phi=
 \begin{pmatrix}
 a&c\\0&F
 \end{pmatrix},                                               \tag{1.1}
\]

where

- `a in O^*` is the boundary/unit-root Frobenius;
- `F` acts on a rank-`r` quotient and has positive Newton slopes; and
- `c` is a row vector measuring failure of the declared return functional to
  commute with Frobenius.

For the marked relative Airy pair, `r=2`; the subline is the boundary circuit
line and the quotient is cubic Airy cohomology.

Write

\[
 \Phi^N=
 \begin{pmatrix}
 a^N&C_N\\0&F^N
 \end{pmatrix}.                                               \tag{1.2}
\]

Block multiplication gives

\[
 C_N=\sum_{j=0}^{N-1}a^{N-1-j}cF^j.                          \tag{1.3}
\]

The raw row `C_N` contains a bounded unit-root accumulation and should not be
mistaken for positive-slope gain.

## 2. Exact consecutive-level identity

Normalize by the boundary factor:

\[
 u_N=a^{-N}C_N
 =\sum_{j=0}^{N-1}a^{-j-1}cF^j.                              \tag{2.1}
\]

Then subtraction telescopes to one term:

\[
 \boxed{u_{N+1}-u_N=a^{-N-1}cF^N.}                           \tag{2.2}
\]

No estimate or asymptotic is used.  Equation (2.2) is an exact block-matrix
identity.  It is the algebraic reason two normalized Frobenius levels are
different from one return channel: the full lower-level geometric series is
removed, leaving only the propagated positive-slope quotient.

If all slopes of `F` are at least `lambda>0`, an adapted lattice gives

\[
 v(cF^N)\ge N\lambda-O(1).                                   \tag{2.3}
\]

If the image of `c` on the slope-`lambda` graded piece is nonzero and
primitive, the lower bound is sharp up to `O(1)`:

\[
 v(u_{N+1}-u_N)=N\lambda+O(1).                               \tag{2.4}
\]

For the cubic Airy slopes `1/3,2/3`, the first possible gain is therefore
`N/3+O(1)`.

## 3. Relation to the same-slope channel lemma

If the return row were Frobenius equivariant, then `c=0`, and (2.2) would
vanish.  This is exactly Note 552's same-slope obstruction.  The marked
relative pair instead has a canonical framed return whose de Rham
horizontality defect is a unit.  Its Frobenius defect is the row `c` in
(1.1).  Thus the construction does not contradict the lemma; it supplies the
additional non-equivariant datum that the lemma said was necessary.

A single normalized row `u_N` usually converges `p`-adically to

\[
 u_\infty=c(aI-F)^{-1}a^{-1},                                \tag{3.1}
\]

so it has no growing valuation.  Only the consecutive-level difference
removes (3.1).  This explains why one-level Airy, one-level theta, and a
single Poincare return all failed, while a multilevel difference can retain
the positive quotient.

## 4. Semilinear version

Before taking a residue-degree iterate, let `sigma` act on coefficients and
write

\[
 \Phi_n=\sigma^{n-1}(\Phi)\cdots\sigma(\Phi)\Phi.             \tag{4.1}
\]

Let

\[
 A_n=\prod_{i=0}^{n-1}\sigma^i(a),\qquad
 F_{[n]}=\sigma^{n-1}(F)\cdots\sigma(F)F.                    \tag{4.2}
\]

The normalized return rows satisfy the analogous recursion

\[
 u_{n+1}-u_n
 =A_{n+1}^{-1}\,\sigma^n(c)\,F_{[n]}                         \tag{4.3}
\]

after transporting each row to the same sigma-twisted coefficient space.
At a Teichmuller fibre (or after the residue-degree iterate), (4.3) becomes
(2.2).  Therefore semilinearity changes bookkeeping but not the isolation of
the final positive-slope factor.

## 5. Same-circuit Schur shape

In Note 799 the boundary subline has connection row
`omega=dlog y-dx`, and the return defect lands on the Airy basis vector
`e_2` with coefficient `-1`.  If the integral Frobenius comparison preserves
this framed localization triangle, the row in (2.2) enters the same boundary
Schur complement.  Schematically the consecutive-level normal determinant
has the required form

\[
 \Delta_{N,I}
 =b_N\,(cF^N)\,M_I,                                          \tag{5.1}
\]

where `b_N` contains the declared Dwork, boundary, basis, and interpolation
comparisons.  Unlike an external theta determinant, `M_I` occurs because the
subline itself is the marked coefficient `y exp(-x)`.

Equation (5.1) is conditional on the integral relative comparison; it is not
yet a proved Fitting identity.  What is now proved is the exact operator that
would provide its positive slope.

## 6. Arithmetic ledger still required

Three losses must be subtracted from the `N/3` Airy slope before claiming a
strict surplus.

1. **Dwork normalization.**  The standard finite-place boundary row is
   `dlog y-pi dx`; recovering the exact circuit frame changes the lattice by
   powers of `pi`.
2. **Slope lattice.**  Fractional Airy slopes live over a ramified
   coefficient ring; the adapted lattice and the valuation of `c` on its
   slope-`1/3` component must be computed.
3. **Interpolation/height.**  Turning (2.2) into an algebraic auxiliary
   determinant pays for coefficient height and any terminal Hasse factor.
   Notes 787--789 forbid counting scalar Pade or Hasse cancellation again.

The multilevel identity is useful only if the net coefficient after these
three charges remains positive.

## 7. Next finite computation

For one good prime `p=1 mod 3`, compute the marked relative Dwork Frobenius in
the basis `(e_0,e_1,e_2)`:

1. calculate the boundary unit `a_p` and the Airy block `F_p`;
2. calculate the extension row `c_p` from the relative endpoint reduction;
3. project `c_p` to the slope-`1/3` line and test primitivity;
4. verify (2.2) for the first several Frobenius levels; and
5. compare its valuation with every `pi` and basis denominator.

This is a finite rank-three calculation.  A primitive nonzero projection in
step 3 would establish the first genuine positive-density return mechanism
found in the route; failure would close the marked Airy candidate sharply.

## 8. Verdict

`PROVED`: consecutive normalized relative Frobenius levels isolate the
positive Airy iterate exactly.

`CONDITIONAL POSITIVE`: the marked relative Airy extension can transfer its
slope gap to the same circuit boundary if its integral return row is
primitive on the minimal-slope component.

`OPEN`: the explicit relative Dwork matrix and complete net valuation ledger.

