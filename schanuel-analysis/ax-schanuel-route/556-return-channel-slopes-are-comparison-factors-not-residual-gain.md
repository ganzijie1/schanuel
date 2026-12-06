# Return-channel slopes are comparison factors, not residual gain

## Status

`DETERMINANT-CONSERVATION THEOREM / FIXED-PLACE AND GLOBAL NO-GO / TARGET EKR
SHARPENED`.  Note 555 left open a bounded-cost non-Frobenius-equivariant
return whose commutator detects a positive-slope quotient.  This note proves
that slope detection by the return coefficient alone can never supply the
positive net density required there.

The point is elementary but decisive.  Once the exact same-minor identity is

\[
                         \Delta_N=u_NM_I,                    \tag{0.1}
\]

every slope carried by the insertion--Frobenius--return channel is part of
the coefficient `u_N`.  At a fixed place it disappears when the comparison
factor is subtracted.  Globally its divisor and metrics disappear by the
product formula.  A useful theta congruence must therefore depend on the
**residual circuit parameter itself**, not merely on a positive-slope
coefficient multiplying it.

## 1. The scalar conservation identity

Let `O` be a discrete valuation ring with fraction field `K` and valuation
`v`.  Fix `0 != M in K`.  For arbitrary `0 != u_N in K`, put

\[
                             \Delta_N=u_NM.                    \tag{1.1}
\]

Then

\[
                 v(\Delta_N)-v(u_N)=v(M)                       \tag{1.2}
\]

for every `N`.  In particular the normalized valuation in (1.2) has zero
asymptotic density on every unbounded scale.

This identity is not itself the fixed-place contradiction of Note 547.  That
contradiction assumes, from independent arguments, that `v(u_N)` is bounded
and `v(Delta_N)` is unbounded.  The present point is that a positive slope of
the map which **produces the coefficient** in (1.1) proves growth of
`v(u_N)`, not an independent lower bound for `v(Delta_N)`.

## 2. Universal bordered determinants

The distinction can be seen before specializing the circuit minor.  Let
`T` be an indeterminate and let

\[
 B_N(T)=B_N^{(0)}+T a_N b_N^t                              \tag{2.1}
\]

be a square matrix over `K[T]`.  The matrix determinant lemma in adjugate
form gives

\[
 \det B_N(T)=\det B_N^{(0)}
       +T b_N^t\operatorname {adj}(B_N^{(0)})a_N.             \tag{2.2}
\]

If the exact residual factorization requires

\[
 \det B_N(T)=u_NT,                                           \tag{2.3}
\]

then necessarily

\[
 \det B_N^{(0)}=0,
 \qquad u_N=b_N^t\operatorname {adj}(B_N^{(0)})a_N.          \tag{2.4}
\]

Thus every universal congruence or slope estimate obtained from the blocks
in (2.1) is a congruence or slope estimate on the coefficient `u_N`.
Cancellation among several paths merely raises the valuation of the sum in
(2.4); that sum is still `u_N`.

The usual Schur form says the same thing.  If `A_N` is invertible over `K`,
then

\[
 \det\begin{pmatrix}A_N&b_N\\c_N^t&d_N+T\end{pmatrix}
 =\det(A_N)\bigl(T+d_N-c_N^tA_N^{-1}b_N\bigr).               \tag{2.5}
\]

Exact divisibility by `T` forces the constant Schur complement to vanish,
and its coefficient is `det(A_N)`.  Smith gain in the complementary block is
therefore comparison gain.  This is the same conservation mechanism as
Notes 24 and 490, now stated for the fixed residual minor of Note 547.

## 3. Application to a return channel

Let `L` be the rank-one circuit line, `P` a higher-rank Frobenius object, and
consider insertion and return data

\[
 L\mathbin{\mathop{\longrightarrow}^{i_N}}P
 \mathbin{\mathop{\longrightarrow}^{F^N}}P
 \mathbin{\mathop{\longrightarrow}^{r_N}}L.                  \tag{3.1}
\]

After choices of frames the returned scalar is

\[
                            a_N=r_NF^Ni_N.                     \tag{3.2}
\]

If the circuit residual enters once and the bordered determinant has no
constant term, (2.2)--(2.4) show that `a_N`, times the determinant of any
complementary blocks, is precisely the comparison coefficient `u_N`.
Consequently a positive slope detected by (3.2) raises `v(u_N)` by the same
amount that it raises `v(Delta_N)`.

The non-equivariance proposed in Note 555 does not alter this conclusion.
Writing

\[
 \mathcal C_N=r_NF^N-F_L^Nr_N                              \tag{3.3}
\]

gives

\[
 a_N=F_L^N(r_Ni_N)+\mathcal C_Ni_N.                          \tag{3.4}
\]

If the commutator term sees the positive-slope quotient, it changes the
scalar `a_N`; by (2.4), it changes `u_N`.  Denominator clearing, integral
lattice indices, and cancellations between the two terms in (3.4) all remain
inside the same coefficient.  Therefore a return commutator by itself has
effective theta density zero.

This theorem concerns a determinant in which the residual enters linearly
through one compulsory circuit direction.  A construction in a genuinely
different derived incidence category is not excluded, but Notes 461 and 490
show what it must add: residual-dependent torsion in a cone, not an ordinary
extension or an unsaturated determinant index.

## 4. Global divisor conservation

Let `S` be a normal polarized arithmetic model of the circuit function field
and suppose (0.1) holds as an equality of rational sections of one line.  Then

\[
                  \operatorname {div}(\Delta_N)
 =\operatorname {div}(u_N)+\operatorname {div}(M_I).          \tag{4.1}
\]

At every archimedean place the corresponding logarithmic norms add as well.
After subtracting the complete divisor and metric cost of `u_N`, the
remaining arithmetic degree is the fixed degree of `M_I`, independent of
`N`.  The principal contribution of `u_N` has total degree zero by the
weighted product formula.

Hence Airy slope, Kronecker multiplication, multilevel theta coefficients,
or cancellation among return paths cannot create a global product-formula
surplus when they occur only in `u_N`.  Omitting their conjugate norms or
denominator divisors would count one principal factor twice.  This is the
global counterpart of (1.2).

## 5. What a valid gain must look like

There are only two ways for theta arithmetic to remain relevant.

1. **Residual-dependent congruence.**  Before taking determinants, construct
   an integral relation which uses the circuit equations and proves that the
   normalized residual section `M_I` itself lies in `p^N` (or in a growing
   horizontal ideal).  This is already the substance of the desired
   contradiction; it cannot be inferred from an external slope coefficient.
2. **Residual torsion cone.**  Construct a generically acyclic cone whose
   first nonzero differential is a primitive multiple of `M_I` and whose
   theta class changes its residual Fitting support, rather than merely its
   determinant lattice.  At the simple circuit, Notes 541--542 prove that the
   standard Bockstein, Tor, and confluent blocks do not do this.

At one fixed place, the first alternative asks for a unit comparison

\[
                       q_N=\varepsilon_NM_I,
 \qquad \varepsilon_N\in O^\times,
 \qquad q_N\in p^NO.                                        \tag{5.1}
\]

Unlike (3.2), the divisibility in (5.1) must be proved from a congruence
which involves the circuit residual.  At infinitely many primes, even a
level-one version could suffice if it held as an identity on one integral
model, but Cartier and projected `p`-curvature change the row or lift by a
unit and provide no such congruence (Notes 39--41 and 549).

## 6. Verdict

`PROVED`: a positive slope carried only by an insertion--Frobenius--return
coefficient is exactly comparison-factor growth.  Multiple paths,
non-Frobenius-equivariant commutators, and global product formulas do not
turn it into positive residual density.

`TARGET EKR CORRECTED`: Items 1--4 of Note 555 may construct a meaningful
same-minor coefficient, but item 5 cannot follow from the return slope.  It
would require an additional residual-dependent congruence or torsion cone,
which is the missing theorem rather than an output of the two half-bridges.

`CONSEQUENCE`: the current theta/interpolation program has no remaining
mechanism that acts on `M_I` itself.  Further external theta levels, Airy
slopes, or return-commutator engineering cannot advance the Ax endpoint
without a new residual incidence theorem.
