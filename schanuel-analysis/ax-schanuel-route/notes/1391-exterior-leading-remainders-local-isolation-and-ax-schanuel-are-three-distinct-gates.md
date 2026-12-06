# Exterior leading remainders, local isolation, and Ax--Schanuel are three distinct gates

## 1. The fixed-lattice exterior determinant

Let `K` be a number field, let `Lambda_D` be a fixed `O_K`-lattice of
sections, and let

\[
 \Phi_t:\Lambda_D\longrightarrow W[[t]]
\]

be a chosen finite jet/remainder map.  After choosing `r` lattice sections
`s_1,...,s_r` and `r` fixed coordinate functionals on `W`, write its square
matrix as `A(t)`.  The interpolation determinant is

\[
             \Delta(t)=\det A(t).
\]

This determinant is intrinsic only after the lattice, the target
functionals, and their normalizations have been fixed.  Its first nonzero
coefficient is governed exactly by the filtered map associated with the
`t`-adic valuation:

\[
 \operatorname{in}(\wedge^r\Phi)(s_1\wedge\cdots\wedge s_r)\ne0.
                                                               \tag{1.1}
\]

Equivalently, if `a_ij(t)=sum_n a_ij,n t^n`, then the coefficient of `t^m`
in `Delta` is

\[
 \sum_{\pi\in S_r}\operatorname{sgn}(\pi)
 \sum_{n_1+\cdots+n_r=m}\prod_i a_{i,\pi(i),n_i}.             \tag{1.2}
\]

Thus a strict minimum-weight matching with nonzero coefficient is a
sufficient certificate.  With several minimum matchings one must prove that
their signed sum does not cancel.  This is precisely where a Ferrers/Hermite
minor, sign regularity, or a continuant identity can enter.

Individual nonzero first remainders are insufficient.  The two columns of

\[
 \begin{pmatrix}t&t\\t^2&t^2\end{pmatrix}                    \tag{1.3}
\]

are nonzero and have nonzero leading terms, but their exterior product is
zero.  In

\[
 \begin{pmatrix}t&2t\\t^2&3t^2\end{pmatrix}                  \tag{1.4}
\]

the order-two candidate cancels because the leading columns are parallel,
while the filtered row weights reveal the genuine nonzero term `t^3`.
Consequently the required statement is a nonzero **exterior initial form**,
not merely normality of each auxiliary polynomial separately.

For arithmetic use one needs more: after denominator clearing, a coefficient
of (1.2) must be a nonzero algebraic integer with controlled conjugates.  A
nonzero analytic determinant evaluated at a transcendental point does not by
itself admit a product-formula lower bound.

## 2. What local zero-dimensionality actually means

For polynomials `Q_1,...,Q_s` and a common zero `zeta` in `C^m`, the following
are equivalent in the analytic local ring at `zeta`:

\[
 \dim_\zeta V(Q_1,...,Q_s)=0,
 \quad \sqrt{(Q_1,...,Q_s)}=\mathfrak m_\zeta,
 \quad \mathfrak m_\zeta^\mu\subset(Q_1,...,Q_s)              \tag{2.1}
\]

for some `mu`.  A full-rank Jacobian is sufficient for a simple isolated
zero, but is not necessary.  The ideal

\[
 (y,y-x^2)=(y,x^2)                                           \tag{2.2}
\]

has an isolated zero of length two at the origin, although the two Jacobian
rows coincide there.  This is the smallest counterexample to
"zero-dimensional implies transverse exterior determinant nonzero."

Philippon's condition is subtly different: the distinguished transcendental
point `theta` is normally **not** a common zero, since the required values
`Q_i(theta)` are strictly nonzero.  The requirement is that the common zero
set in `B(theta,exp(-R))` be finite.  Therefore the local ideal at `theta` is
the unit ideal and (2.1) at `theta` is the wrong test.  One must instead
control every actual zero in the ball and exclude a positive-dimensional
component meeting it.

Small simultaneous values do not do this.  In `C^2`, take

\[
 Q_1=x,\qquad Q_2=x^2,
 \qquad \theta=(\epsilon,0).                                \tag{2.3}
\]

Both values tend to zero with `epsilon`, but the common zero set is the line
`x=0`; every ball reaching that line contains infinitely many common zeros.

## 3. A usable quantitative isolation certificate

A concrete sufficient certificate can be stated around each nearby common
zero `zeta`.  Suppose `s=m`, `Q(zeta)=0`, `A=DQ(zeta)` is invertible,

\[
 \|A^{-1}\|\le B,
 \qquad \|DQ(z)-DQ(w)\|\le M\|z-w\|                         \tag{3.1}
\]

on `B(zeta,rho)`, and `BM rho<1`.  Then

\[
 \|A^{-1}(Q(z)-Q(w))-(z-w)\|
 \le BM rho\,\|z-w\|                                      \tag{3.2}
\]

for points whose joining segment lies in the ball.  Hence `Q` is injective
there and `zeta` is its unique zero.  To certify Philippon's entire ball one
also needs:

1. a finite list of zeros covering `V(Q) cap B(theta,e^{-R})`;
2. a certificate like (3.1), or a local multiplicity certificate (2.1), at
   each zero;
3. exclusion of zeros or positive-dimensional components through the
   boundary annulus.

Effective resultants/Chow forms can supply the last two items only after
their heights and their nonzero evaluations are bounded.  Degree and
coefficient height alone do not identify the relevant ball or prove that a
chosen transcendental centre avoids the discriminant.

## 4. The exact role of Ax--Schanuel

Ax's theorem is a functional-transcendence dimension inequality.  In one
standard differential form, exponential solutions give a lower bound on
the transcendence degree by the rational linear rank plus the differential
rank.  It classifies a forbidden persistent rank defect as a special
functional relation.  It is not a quantitative inverse-function theorem,
a resultant lower bound, or a statement about a preselected Hermite minor.

Accordingly, Ax--Schanuel can prove generic nonvanishing of the exterior
determinant only if one separately proves the bridge

\[
 \Delta\equiv0
 \Longrightarrow \text{a positive-dimensional atypical exponential germ}
 \Longrightarrow \text{an allowed special relation}.                \tag{4.1}
\]

One must then verify that the relevant component is not contained in any
allowed special locus.  Without the first implication, vanishing of a
chosen minor may merely mean that the chosen rows or columns were bad.
Without the second exclusion, Ax--Schanuel permits the special component.

Even after (4.1), the conclusion is only that some rational function minor
is generically nonzero.  At a `K`-generic point this gives qualitative
nonvanishing, provided the minor is regular there.  It gives neither an
arithmetic lower bound for its value nor an isolation exponent `R`.

The tangent example (2.2) shows why the distinction is structural: the
intersection is zero-dimensional, but its transverse determinant vanishes.
Conversely, a nonzero finite jet minor does not rule out an unrelated
positive-dimensional component of the full common zero set.

The primary reference is James Ax,
[*On Schanuel's conjectures*](https://annals.math.princeton.edu/1971/93-2/p03),
Annals of Mathematics 93 (1971), 252--268.  The local arithmetic condition
remains Theorem 2.11 of Patrice Philippon,
[*Criteres pour l'independance algebrique*](https://www.numdam.org/item/PMIHES_1986__64__5_0.pdf),
Publ. Math. IHES 64 (1986).

## 5. Gate C acceptance theorem

A fixed-lattice construction is eligible for Philippon only after all of the
following are proved in one parameter `D`:

1. **Exterior initial form:** a specified cleared coefficient of
   `wedge^r Phi_D` is a nonzero algebraic integer, with height and conjugate
   bounds.
2. **Generator extraction:** the determinant produces several explicit
   `K`-polynomials `Q_i,D`, not merely one small linear combination.
3. **Local finiteness:** their common zero set in
   `B(theta,exp(-R_D))` is finite, certified by a resultant/m-primary or
   quantitative inverse-function argument.
4. **Strict values:** `0<max_i |Q_i,D(theta)|<=exp(-S_D)`.
5. **Arithmetic surplus:** `R_(D+1)<=S_D` and
   `S_D>C(sigma_(D+1)+delta_(D+1))delta_(D+1)^k`.
6. **Ax bridge, if used:** determinant vanishing is proved to create a
   non-special atypical exponential germ; Ax--Schanuel then supplies only
   the qualitative nonvanishing part of Item 1.

At present the Ferrers/Hermite programme is a plausible source for Item 1.
No argument currently in the workspace supplies Items 2--5 simultaneously.
Thus Gate C is not closed, but its missing theorem is now sharply typed:
the next substantive target is a **multi-generator quantitative isolation
lemma**, not another single auxiliary polynomial or an unqualified appeal
to Ax--Schanuel.

## 6. Verification

Run

```text
python tools/check-gate-c-exterior-isolation.py
```

The checker verifies (1.3)--(1.4), the length-two tangent intersection, the
positive-dimensional small-value counterexample, and the elementary
injectivity inequality behind (3.2).
