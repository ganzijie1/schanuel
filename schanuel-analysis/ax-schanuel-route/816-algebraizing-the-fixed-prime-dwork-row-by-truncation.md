# Algebraizing the fixed-prime Dwork row by controlled truncation

## Status

- **THEOREM:** after fixing (p), finite Taylor truncations of the Dwork
  splitting function have coefficients in the algebraic field
  (K_p=mathbf Q(pi_p)), so they can be fed to a number-field product
  formula.
- **REDUCTION:** if the selected Airy Fitting minor has (p)-adic order
  (alpha N+O(1)), a truncation of order (L_N) is valid provided its
  matrix error has order (>alpha N).
- **BARRIER:** the usual archimedean height bound for the truncation is
  (O(L_Nlog L_N)). Unless a primitive cancellation removes this term,
  the algebraization can consume the entire product-formula surplus.
- **OPEN:** prove a height-saving truncation for the marked relative Airy
  determinant, rather than for its individual Dwork entries.

## 1. Algebraic truncation

Fix an odd prime (p\ne3), let (pi_p^{p-1}=-p), and put
(K_p=mathbf Q(pi_p)). For a finite level (L), write

\[
 \theta_{p,L}(t)=\sum_{n=0}^{L} a_n t^n,
 \qquad a_n\in K_p,
\]

for the Taylor truncation of

\[
 \theta_p(t)=\exp(\pi_p(t-t^p)).
\]

Every entry of the finite-level Frobenius and of the marked return row built
from (	heta_{p,L}) is then algebraic over (K_p). Thus its selected Fitting
minor is a genuine number-field element, unlike the untruncated analytic
value.

## 2. The valuation requirement

Suppose the chosen parameter disk has (|t|_p\le p^{-\delta}), and assume a
coefficient estimate

\[
 v_p(a_n)\ge \lambda n-C\log(n+2).
\]

Then the tail satisfies

\[
 v_p\!\left(\theta_p(t)-\theta_{p,L}(t)\right)
 \ge (\lambda+\delta)(L+1)-C\log(L+2).
\]

For an (M_N\times M_N) Fitting matrix, the determinant perturbation bound
loses at most (O(\log M_N)) in valuation after the entries are normalized
to be integral. Consequently a sufficient algebraization condition is

\[
 (\lambda+\delta)L_N
   >\alpha N+C\log(L_NM_N)+O(1).                 \tag{2.1}
\]

This is the exact place where the Airy second-layer order enters the
truncation argument.

## 3. The archimedean height requirement

Let (H_K(a_n)) denote the absolute multiplicative height. A direct
coefficientwise estimate gives, for a degree-(L) evaluation at an algebraic
point (t),

\[
 h\big(\theta_{p,L}(t)\big)
 \le O\!\left(L\log L+Lh(t)\right).             \tag{3.1}
\]

The (L\log L) term is the factorial/denominator charge of the exponential
series. If (L_N\asymp N), (3.1) is superlinear and can overwhelm the linear
finite-place gain in Note 815. Therefore entrywise truncation is not enough.

The required statement is a determinant-level cancellation:

\[
 h\!\left(\Delta_{N,L_N}^{\mathrm{Airy,prim}}\right)
 \le C_0N+C_1\log N,                         \tag{3.2}
\]

after dividing by the product-neutral Tate factor and the ordinary
confluent-Vandermonde factors. This is precisely the primitive
Pade/Hermite cancellation that the earlier one-level height audits failed to
establish.

## 4. Consequence for the Ax--Schanuel route

The fixed-prime route is therefore reduced to two simultaneous inequalities:

\[
 (\lambda+\delta)L_N>\alpha N+O(\log N),
 \qquad
 C_0N< (\alpha+\beta-\gamma)N.                  \tag{4.1}
\]

The first makes the algebraic truncation preserve the nonzero Fitting layer;
the second makes the product formula contradictory. A proof of (3.2) for the
marked Airy determinant would close the remaining analytic/arithmetic gap.

