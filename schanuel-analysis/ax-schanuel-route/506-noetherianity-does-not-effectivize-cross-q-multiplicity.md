# Noetherianity does not effectivize cross-Q multiplicity

## Status

`THEOREM / COUNTEREXAMPLE`. Noetherianity makes an ascending family of
accumulated equations stabilize, and completeness effectivizes a genuinely
adic inverse system. It does not make a descending family stabilize, does
not commute radicals with infinite intersections, and does not turn
pointwise high multiplicity into the uniform residual containment required
by Note 503. The smallest sufficient replacement is an adic coherent ideal
or module together with one residual exponent independent of interpolation
order and of `Q`.

Throughout, `(R,m)` is a complete Noetherian local ring and

\[
 I=I_{\exp}\subset R
\]

is the completed exponential residual ideal at the selected point.

## 1. What the ascending-chain condition actually gives

For any ideals `K_Q subset R`, put

\[
 E_n=K_{Q_1}+\cdots+K_{Q_n}.
\]

The chain `E_1 subset E_2 subset ...` stabilizes. Thus

\[
 \sum_QK_Q=K_{Q_1}+\cdots+K_{Q_r}                         \tag{1.1}
\]

for some finite subfamily. This is the correct ideal for imposing **all**
the equations: the common zero scheme is `V(sum_Q K_Q)`. Noetherianity gives
no dimension statement about (1.1). If one `K_Q` is `m`-primary, then the
sum is `m`-primary and there is no nonconstant residual arc.

The same observation applies to radicals of accumulated sums:

\[
 \sqrt{\sum_QK_Q}=\sqrt{K_{Q_1}+\cdots+K_{Q_r}}.           \tag{1.2}
\]

This finite stabilization cannot exploit a multiplicity which grows only as
`Q -> infinity`: after stabilization, later `Q` contribute no new equation.
More generally, every ascending chain of radical ideals stabilizes. There is
no corresponding descending-chain theorem for radical ideals; Section 2
shows that even a constant sequence of radicals does not control the radical
of the intersection.

By contrast, a descending chain need not stabilize. In `C[[t]]`,
`(t) superset (t^2) superset ...` is the basic example. Its intersection is
an ideal and hence is finitely generated, but `V(cap_Q K_Q)` is the closure
of a union-type limit, not the common zero scheme of all the `K_Q`. Replacing
the sum by the intersection changes the logical quantifier on the equations.

## 2. A counterexample with stable radicals

Let

\[
 R=\mathbf C[[x,y]],\qquad I=\mathfrak m=(x,y),\qquad
 K_q=(x^q,y).                                                \tag{2.1}
\]

Then

\[
 K_{q+1}\subset K_q,\qquad
 \operatorname {length}(R/K_q)=q,\qquad
 \sqrt {K_q}=\mathfrak m                                   \tag{2.2}
\]

for every `q`. Thus the colengths are unbounded and the radicals have not
merely stabilized eventually: they are identical from the start. Yet

\[
 \bigcap_{q\geq1}K_q=(y),\qquad
 \sqrt{\bigcap_qK_q}=(y)\not\supset I.                       \tag{2.3}
\]

The intersection has the nonconstant arc `x -> s, y -> 0`, but this arc is
contained in none of the schemes `V(K_q)`, since `s^q` is nonzero. The correct
common-equation ideal is

\[
 \sum_qK_q=K_1=\mathfrak m,                                  \tag{2.4}
\]

which has only the constant arc.

Equivalently, set `M_q=R/K_q`. There are surjections
`M_(q+1) -> M_q`, and

\[
 \operatorname {Fitt}_0(M_q)=\operatorname {Ann}(M_q)=K_q.
\]

The inverse limit is `R/(y)`, whose support is positive-dimensional. Thus
surjective compatibility of modules, stable radical support at every finite
stage, and unbounded finite length still do not preserve residual support in
the limit. What fails is a **uniform** exponent: although
`I subset sqrt(K_q)` for every `q`, the least inclusion is
`I^q subset K_q`, and these exponents escape to infinity.

This also proves the strict warning

\[
 \sqrt{\bigcap_qK_q}\ne\bigcap_q\sqrt{K_q}                  \tag{2.5}
\]

for infinite intersections. Radical stabilization alone is insufficient.

An arbitrary nonnested sequence is worse: `K_(2q)=(x)` and
`K_(2q+1)=(y)` simply oscillates. The Noetherian hypothesis imposes no
eventual behavior on such a sequence.

## 3. Descending chains are effective only as intersections

There is one useful completeness statement. If

\[
 K_1\supset K_2\supset\cdots,
\]

then Chevalley's lemma applied to `K_q/(cap K_q)` shows that, for every `N`,

\[
 K_q\subset \bigcap_jK_j+\mathfrak m^{N+1}\quad(q\gg_N0).  \tag{3.1}
\]

Hence the images of the `K_q` in `R/m^(N+1)` stabilize, and their stable
image is the image of the fixed closed ideal

\[
 K=\bigcap_qK_q.                                               \tag{3.2}
\]

This is genuine adic effectivity, but only for the intersection. It does
not say that an arc killing `K` kills any `K_q`, and it does not preserve
pointwise radical containments.

The missing condition is exactly a bounded radical exponent. If there is
one `e`, independent of `q`, such that

\[
 I^e\subset K_q\quad\hbox{for every }q,                       \tag{3.3}
\]

then `I^e subset K` and therefore `I subset sqrt(K)`. The example (2.1)
shows that the separate statements `I subset sqrt(K_q)` cannot replace
(3.3).

## 4. The minimal ideal-effectivity theorem

Write `R_N=R/m^(N+1)`.

### Theorem 4.1 (adic residual-ideal certificate)

Suppose ideals `bar J_N subset R_N` satisfy exact truncation compatibility

\[
 \bar J_{N+1}R_N=\bar J_N.                                    \tag{4.1}
\]

Then there is one closed coherent ideal `J subset R` with

\[
 \bar J_N=(J+\mathfrak m^{N+1})/\mathfrak m^{N+1}.             \tag{4.2}
\]

Assume in addition that

\[
 \operatorname {length}(R_N/\bar J_N)\longrightarrow\infty   \tag{4.3}
\]

and that one exponent `e` works at every level:

\[
 (I^e+\mathfrak m^{N+1})/\mathfrak m^{N+1}
       \subset\bar J_N.                                       \tag{4.4}
\]

Then

\[
 \dim R/J\geq1,\qquad I\subset\sqrt J.                       \tag{4.5}
\]

Under the additional equicharacteristic and algebraically closed residue-field
hypotheses of Note 503, it consequently produces a nonconstant formal arc
annihilating `I`.

### Proof

The inverse limit in (4.1) is an ideal `J` of `R`; Noetherianity makes it
finitely generated, and exact compatibility gives (4.2). Equation (4.3)
is the unbounded Hilbert--Samuel truncation criterion of Note 503, so
`dim R/J>=1`. From (4.4), completeness and the Krull intersection theorem
give `I^e subset J`, which proves the radical containment. The formal-arc
conclusion is Note 503, Theorem 4.1. \(\square\)

For cross-`Q` data, a directly checkable version of (4.1) is: for each `N`,
the images of the candidate ideals in `R_N` are eventually constant as `Q`
and the interpolation order grow, and these stable images commute with
truncation. This is an **m-adic Cauchy/effectivity theorem**, not a
consequence of Noetherianity unless the candidates form a genuine monotone
chain. Even then, (4.3) and the uniform condition (4.4) remain independent.

## 5. The Fitting-module version

Fitting ideals are preferable to annihilators because they commute exactly
with base change. Let `(M_N)` be finite `R_N`-modules satisfying

\[
 M_{N+1}\otimes_{R_{N+1}}R_N\simeq M_N.                       \tag{5.1}
\]

The affine coherent-formal-module theorem gives a finite `R`-module
`M=lim M_N` with `M/m^(N+1)M=M_N`. Put

\[
 J=\operatorname {Fitt}_{0,R}(M).                             \tag{5.2}
\]

Base change for Fitting ideals gives

\[
 \operatorname {Fitt}_{0,R_N}(M_N)
  =(J+\mathfrak m^{N+1})/\mathfrak m^{N+1}.                   \tag{5.3}
\]

### Corollary 5.1 (coherent Fitting certificate)

If the colengths defined by (5.3) are unbounded and there is one `a` such
that

\[
 I^aM_N=0\quad\hbox{for every }N,                              \tag{5.4}
\]

then `dim R/J>=1` and `I subset sqrt(J)`.

Indeed (5.4) and Krull intersection imply `I^aM=0`. For a finite module,

\[
 V(\operatorname {Fitt}_0(M))=\operatorname {Supp}(M)
   =V(\operatorname {Ann}(M)),                                \tag{5.5}
\]

so `I subset sqrt(J)`. This proves the corollary.

Thus annihilators are adequate only after the modules themselves have been
effectivized, or when a uniform annihilation exponent such as (5.4) is
proved. Individual annihilators or Fitting ideals being `I`-primary with
orders depending on `Q` is not enough.

Two further bookkeeping rules prevent common mistakes:

1. a surjection `M -> M'` gives
   `Fitt_0(M) subset Fitt_0(M')`; such a descending Fitting chain need not
   stabilize;
2. `Fitt_0(M direct-sum M')=Fitt_0(M)Fitt_0(M')`, whose zero set is a union.
   Direct-summing packets therefore does not impose their equations
   simultaneously; simultaneous equations correspond to a sum of ideals.
3. `Ann(M direct-sum M')=Ann(M) cap Ann(M')`, which has the same union of
   supports after taking radicals. Annihilators do not repair the quantifier
   reversal; their useful role is the uniform annihilation (5.4) for one
   effectivized module.

## 6. Why the present product formula is still insufficient

Suppose the product formula forces, separately for each `Q`, a section or
minor `d_Q` to vanish to order `m_Q` along the exponential residual locus:

\[
 d_Q\in I^{m_Q},\qquad m_Q\longrightarrow\infty.              \tag{6.1}
\]

For the principal ideal `K_Q=(d_Q)`, (6.1) says

\[
 K_Q\subset I^{m_Q}.                                          \tag{6.2}
\]

This is the reverse of (4.4). Geometrically, `V(K_Q)` contains `V(I)`; it
does not lie inside the residual locus. Neither taking radicals nor using
Noetherianity reverses (6.2). Taking sums imposes all sections but stabilizes
after finitely many of them and may be zero-dimensional. Taking
intersections retains the asymptotic multiplicity but creates the spurious
union-limit geometry of Section 2. Taking products or direct sums of
Fitting modules also records a union of supports.

The scalar model `d_q=x^q` already has every feature of (6.1). In two
variables it supplies arbitrarily high vanishing while leaving the entire
`y`-direction uncontrolled. The stronger packet `K_q=(x^q,y^q)` has radical
`m` at every `q` and colength `q^2`, but `cap_qK_q=0`; even all residual
directions with order tending to infinity do not give a uniform residual
exponent in the limit.

Therefore a product-formula estimate at each `Q` is only a numerical
vanishing statement. To reach Note 503 it must also prove a comparison
theorem identifying the packets across `Q` as the reductions of one
coherent object and a uniform scheme-theoretic residual containment in the
opposite direction.

## 7. Smallest viable next target

The minimal effectivity statement worth attempting is the following.

### Target 7.1 (uniform adic Fitting effectivity)

Construct a cofinal choice of levels and interpolation orders whose
theta--residual cones give an adic system `(M_N)` satisfying (5.1), and prove:

1. `length(R_N/Fitt_0(M_N))` is unbounded;
2. one exponent `a`, independent of `N`, `Q`, and interpolation order,
   satisfies `I_exp^a M_N=0`.

Equivalently, prove the ideal conditions (4.1), (4.3), and (4.4). These
conditions are deliberately incompatible with Note 430, which has
`I_exp=m`: (1) forces positive-dimensional support while (2) confines that
support to the closed point. Establishing both would therefore finish the
local contradiction.

Without the adic comparison (5.1), cross-`Q` packets are unrelated finite
objects. Without the uniform exponent, the counterexample (2.1) applies.
Without unbounded colength of the **fixed** Fitting ideal, the resulting
coherent object may remain a zero-dimensional thickening. No one of these
three requirements follows from the other two or from Noetherianity alone.

Note 511 tests this target on the primitive Yoneda modules of Note 509. Their
fixed-prime middle modules are adically coherent. On an ordinary base their
vertical support `V(p)` rules out residual annihilation; on Note 510's free
PD base the fixed-prime annihilation exponent exists but grows with `p`.
Thus over unbounded primes the arithmetic Ext module and the horizontal
module in this target still cannot be the same uniformly annihilated object.
