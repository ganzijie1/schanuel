# A unit Cauchy--Binet summand is not yet a primitive q-coefficient

## Status

`CORRECTION` to the strongest interpretation of the Round 24 computation.
`THEOREM`: the prime `59` is absent from the unique lowest Tate coefficient
at level five. `CORRECTION`: at `163` a unit Cauchy--Binet summand alone did
not settle the collected coefficient. `SUBSEQUENT RESOLUTION`: the Round 25
matrix-level Laurent computation proves that the collected determinant is a
unit times `t^620` modulo `163` for both tested weights. Note 500 separately
constructs the legal relative `41^4` Bockstein Fitting map and explains why
complete saturation removes it.

## 1. Where collection occurs

Write the determinant of Note 485 as

\[
 D(q)=\sum_M R(M)\det \Phi_M(q),                                \tag{1.1}
\]

where `M={m_1<...<m_n}` is a frequency set,

\[
 R(M)=\prod_{m\in M}m^{K-1}\Delta((m^6)_{m\in M}),              \tag{1.2}
\]

and `Phi_M` is the torsion-phase block. Expanding every geometric series
inside `Phi_M` gives

\[
 [q^N]D=\sum_{(M,a):\,\deg_q(M,a)=N}R(M)P(M,a).                 \tag{1.3}
\]

Consequently a single summand with `R(M)P(M,a)` a p-adic unit proves only
that the uncollected expansion contains a unit. It proves that the actual
coefficient (1.3) is a unit only if that summand is unique at degree `N`, or
if the complete sum is shown nonzero modulo `p`.

The real-valued rearrangement in Note 485 supplies precisely this uniqueness
for the lowest frequency set `M_0={1,...,n}`. It does not supply uniqueness
for the higher frequency set found at `p=163`.

## 2. The three exceptional primes

For `Q=5`, both ten-frequency phase blocks and the terminal cosine block are
units at `41`, `59`, and `163`.

### Prime 59

The exact factorization gives

\[
 v_{59}(R(M_0))=0.                                               \tag{2.1}
\]

Since `M_0` is the unique lowest frequency set and its equal-valuation phase
blocks have nonzero determinant modulo `59`, the actual lowest q-coefficient
is a `59`-adic unit. Thus `59` is not vertical content of the raw global
level-five determinant. Its residual at the fixed fibre is necessarily
created by specialization to the horizontal degeneracy locus.

### Prime 41

Every 24-element row set has at least four sixth-power collisions modulo
`41`. The lowest set has exactly the four pairs

\[
 (17,24),(18,23),(19,22),(20,21),                               \tag{2.2}
\]

all of valuation one, with divided product `16 mod 41`. This proves that
the raw lowest coefficient has exact valuation four and that no extra
Bockstein loss occurs in this coefficient.

It does not authorize division of the global determinant line by `41^4`.
Such a division must be induced by the saturated Katz--Mahler source and
target lattices. Without that lattice theorem, the statement is an exact
local quotient calculation rather than global primitivity.

### Prime 163

Round 24 gives an explicit phase-admissible set of 24 frequencies with
pairwise distinct sixth powers modulo `163`. Hence its individual row
alternant and all phase blocks are units. This is a simultaneous-basis
theorem for the row and phase matroids.

But a second distinct unit set has the same weighted q-exponent `2780/10`.
Thus the first set is not isolated in the collected coefficient and this
witness alone does not exclude cancellation modulo `163`.

Round 25 subsequently computes the matrix entries first, collects every
equal power, and then performs exact DVR elimination over
`F_163^4[[t]]`, where `t=q^(1/10)`. It proves

\[
 \det M_{6}=147t^{620}+O(t^{621}),\qquad
 \det M_{48}=130t^{620}+O(t^{621}).                              \tag{2.3}
\]

Both leading coefficients are nonzero already in `F_163`. Therefore `163`
is absent from the global collected-series content in these two cases. The
calculation is recorded in `round25-q5-p163-collected-determinant-data.md`.

## 3. Exact finite-field reformulation

After fixing the integral Katz--Mahler normalization, the missing statement
at a good prime `p` is

\[
 D^{\rm sat}(q)\ne0\quad\hbox{in}\quad
 \mathbf F_p((q^{1/(2Q)})).                                    \tag{3.1}
\]

Equivalently, some collected coefficient of `D^sat` is nonzero modulo `p`.
For fixed `Q,p,K`, this can be certified by truncating the entries beyond the
first degree at which the determinant over the Laurent-series field has full
rank and performing exact elimination over `F_p`.

A multigraded deformation with separate variables for Tate layers can make a
chosen basis a unique initial monomial. But specializing those variables
back to one `q` may merge monomials and reintroduce cancellation. Therefore
such an argument is valid only if its initial character survives diagonal
specialization, or if a torus character separates it in the actual modular
family.

## 4. Consequence for the Schanuel route

Even proving (3.1) for every good prime would remove only universal vertical
content. Notes 497--498 show that the fixed theta fibre can still acquire
p-divisibility by intersecting the horizontal determinant divisor, and that
primitive saturation cancels every split theta factor in the defect-one
exponential-period quotient. The two remaining gates are therefore:

1. a uniform collected-series/saturated-lattice primitivity theorem; and
2. a genuinely nonsplit arithmetic higher differential coupling the theta
   Fitting class to the framed exponential residual.

The first remains a uniform theorem in `Q` and `p`, although Round 25 closes
its level-five `p=163` test and Note 500 closes the level-five `p=41`
relative-lattice interpretation. It is still not the second gate.
