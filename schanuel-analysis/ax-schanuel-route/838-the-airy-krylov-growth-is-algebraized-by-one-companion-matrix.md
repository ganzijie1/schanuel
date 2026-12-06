# The Airy Krylov growth is algebraized by one companion matrix

## Status

- **THEOREM:** at a fixed good finite-field Airy fibre, the entire
  level-`T` Krylov growth is locally equivalent to the `T`-th power of a
  companion matrix whose coefficients are algebraic exponential sums in
  `Q(zeta_p)`.
- **THEOREM:** this companion power has archimedean logarithmic height at
  most `(T/2) log q+O(log T)`, while at an ordinary cubic place its two Smith
  exponents are `T/3+O(1)` and `2T/3+O(1)` in `q`-normalized valuation.
- **CONSEQUENCE:** the growing Airy quotient no longer requires an
  entrywise Dwork truncation.  The nonalgebraic local cyclic gauge is fixed
  in `T` and changes Fitting valuations only by `O(1)`.
- **REDUCTION:** after the first Smith layer is identified with the already
  charged Katz/circuit layer, the second layer has a candidate excess over
  complex weight equal to `(1/6)T log q+O(log T)`.
- **OPEN:** construct the same adelic bordered comparison that performs this
  first-layer identification and couples the companion quotient to the
  boundary Padé section of Note 837.  The companion lemma does not itself
  construct that Yoneda comparison.

## 1. Algebraic Frobenius polynomial at one good fibre

Fix `p != 3` and a closed parameter fibre `a_0` over `F_q`, `q=p^f`, at
which the cubic Airy quotient is ordinary and the marked return covector is
cyclic as in Note 806.  Its exponential-sum `L`-polynomial is

\[
 L_{a_0}(X)=1-\tau X+\delta X^2
           =(1-\alpha X)(1-\beta X),              \tag{1.1}
\]

with `tau,delta in K=Q(zeta_p)`.  This field assertion is immediate from the
trace definition: every finite-field exponential sum is a sum of powers of
`zeta_p`, even when `a_0` has residue degree `f`.

The standard purity theorem for a nondegenerate cubic exponential sum gives

\[
 |\sigma(\alpha)|=|\sigma(\beta)|=q^{1/2}          \tag{1.2}
\]

for every complex embedding `sigma`.  At the chosen ordinary `p`-adic
realization the normalized slopes are

\[
 v_q(\alpha)=1/3,\qquad v_q(\beta)=2/3.            \tag{1.3}
\]

The determinant is `q` times a root of unity, so it has height `log q` and
valuation one in the `q` normalization.

## 2. Exact companion replacement of the Krylov block

Let `F` be the local Airy Frobenius and let `c` be the marked return row.
Set

\[
 K_0=\binom{c}{cF},\qquad
 K_T=\binom{cF^T}{cF^{T+1}}.                      \tag{2.1}
\]

Cyclicity says that `K_0` is invertible; after one fixed lattice rescaling it
and its inverse are integral up to a fixed ideal.  Cayley--Hamilton gives

\[
 F^2-\tau F+\delta=0.
\]

Consequently, with the row companion matrix

\[
 C=\begin{pmatrix}0&1\\-\delta&\tau\end{pmatrix},             \tag{2.2}
\]

one has the exact identities

\[
 K_0F=CK_0,
 \qquad
 \boxed{K_T=C^T K_0}.                              \tag{2.3}
\]

Thus every local determinantal ideal of `K_T` differs from that of the
algebraic matrix `C^T` by only the fixed ideals of `K_0` and `K_0^{-1}`.  All
`T`-dependent divisibility has been transferred to one matrix over the
number field `K`; the analytic Dwork basis no longer has to be algebraized
level by level.

## 3. Archimedean height and finite Smith layers

The entries of `C^T` satisfy the recurrence with characteristic roots
`alpha,beta`.  Equation (1.2), including the repeated-root limiting case,
gives

\[
 \max_\sigma\log\|\sigma(C^T)\|
 \le \frac T2\log q+O(\log(T+2)).                 \tag{3.1}
\]

At the selected `p`-adic place, the slope decomposition and (1.3) give the
two invariant-factor exponents

\[
 s_1(C^T)=T/3+O(1),\qquad
 s_2(C^T)=2T/3+O(1),                              \tag{3.2}
\]

where valuations are normalized by `v_q(q)=1`.  This follows either from
Dieudonne--Manin theory or directly from the minimum valuations of the first
and second exterior powers; the fixed change to a slope basis contributes
only `O(1)`.

Because `K=Q(zeta_p)` has a unique prime above `p`, the selected finite
contribution carries the full product-formula weight; passing to a
degree-`f` parameter fibre does not dilute it among primes of a larger
coefficient field.

## 4. The precise candidate margin

The determinant combines both slopes and remains balanced:

\[
 (1/3+2/3)T=T.
\]

No contradiction can use `det(C^T)` as a scalar.  If, however, the first
Fitting layer `T/3` is identified inside the same nonsplit bordered module
with the Katz/circuit quotient already present, the remaining colon quotient
has finite order `2T/3`.  Its largest complex growth is only weight `T/2`.
The uncharged difference is therefore

\[
 \boxed{
 \left(\frac23-\frac12\right)T\log q
 =\frac16T\log q}                                \tag{4.1}
\]

up to `O(log T)` and fixed comparison ideals.

This is the first explicit positive coefficient in the global ledger.  It
is conditional on the first-layer/Yoneda identification of Notes 811 and
826.  Notes 835--837 supply a same-section boundary input of independently
controlled height; (2.3) supplies the algebraic growing quotient.  The
remaining theorem is the adelic chain map that puts both in one Fitting
module without principalizing the high layer.

## 5. Source scope

The algebraicity and purity used in (1.1)--(1.2) are the standard
finite-field trace and weight statements for cubic exponential sums.  The
ordinary slopes in (1.3) are the cubic `p congruent 1 mod 3` case recorded in
Haessig's Airy Dwork calculation and in the Adolphson--Sperber Newton
polyhedron theory; the references and exact imported scope are listed in
`references.md`.

