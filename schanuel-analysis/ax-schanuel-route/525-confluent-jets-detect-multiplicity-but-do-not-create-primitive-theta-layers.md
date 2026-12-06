# Confluent jets detect multiplicity but do not create primitive theta layers

## Status

`LOCAL THEOREM`: over one integral analytic weight disc, a unit complementary
minor reduces the theta complex to one scalar `p^a f(t)`. If `f` has an
actual characteristic-zero root of multiplicity `m`, Hasse jets detect it
integrally and approximations of precision `p^N` produce one cyclic
Bockstein block of length `a+mN`. The associated Yoneda extension is already
primitive.

`BARRIER`: neither a repeated root of the reduction `f mod p`, a confluent
interpolation determinant, nor a derived intersection creates `m`
independent primitive directions. Mod-`p` multiplicity does not even imply
that a multiple root lifts. Higher Fitting data must first certify a cyclic
rank-one defect, and a compatible tower of Hasse jets must certify the
characteristic-zero multiple root.

`APPLICATION`: the present `Q=7,p=59` packet has no analytic comparison from
the raw recurrence lattice, so its finite interpolation values have no legal
weight jets. The observed `p^3` fibres are higher vertical divisibility of a
single Smith block, not evidence for a multiple weight root. If the Katz
matrix of Note 521 has a simple residual root, ordinary Hensel is sufficient;
if it has a multiple root, the jet criterion below is required.

## 1. Rank-one analytic normal form with multiplicity

Let `O` be a complete discrete valuation ring with uniformizer `varpi`, and
put

\[
 R=O[[t]].                                                     \tag{1.1}
\]

### Theorem 1.1 (cyclic repeated-root normal form)

Let `B in M_n(R)` and assume that some `(n-1)`-minor is a unit. Suppose

\[
 \det B=u\,\varpi^a f(t),
 \qquad u\in R^\times,\quad a\ge1,                            \tag{1.2}
\]

where `f` is a nonzerodivisor. Gaussian elimination over the local ring
gives

\[
 B\sim\operatorname {diag}(1,\ldots,1,\varpi^a f),
 \qquad
 M:=\operatorname {coker}B\simeq R/(\varpi^a f).              \tag{1.3}
\]

There is a canonical exact sequence relative to this orientation,

\[
 0\longrightarrow R/(\varpi^a)
 \mathbin{\mathop{\longrightarrow}^{f}}
 R/(\varpi^a f)
 \longrightarrow R/(f)\longrightarrow0.                     \tag{1.4}
\]

Since `f` is regular,

\[
 \operatorname {Ext}^1_R(R/(f),R/(\varpi^a))
 \simeq R/(\varpi^a,f),                                      \tag{1.5}
\]

and (1.4) corresponds to `1`. Hence it is primitive independently of the
multiplicity of `f`.

If `f` is a distinguished Weierstrass polynomial of degree `m`, then
`R/(f)` is finite free of rank `m` over `O`, and

\[
 \operatorname {length}_O R/(\varpi^a,f)=am.                 \tag{1.6}
\]

This degree counts the total intersection in the chosen disc. It does not
assert that all `m` branches coincide. Exact multiplicity `m` at the
translated point `0` is the stronger factorization

\[
 f=t^m v,\qquad v\in R^\times.                               \tag{1.7}
\]

Thus multiplicity multiplies the intersection length. It does not multiply
the number of Yoneda generators: (1.4) is one primitive cyclic extension.

## 2. Integral jets require Hasse derivatives

Write the Taylor expansion at `0` as

\[
 g(t)=\sum_{j\ge0}\partial^{[j]}g(0)t^j,                     \tag{2.1}
\]

where `partial^[j]` is the `j`-th Hasse derivative. Then `f mod varpi` has
exact multiplicity `m` at zero precisely when

\[
 \partial^{[j]}f(0)=0\pmod\varpi\quad(0\le j<m),
 \qquad
 \partial^{[m]}f(0)\in O^\times.                             \tag{2.2}
\]

The Hasse jet map

\[
 O[t]/(t^m)\longrightarrow O^m,
 \qquad
 g\longmapsto
 (\partial^{[0]}g(0),\ldots,\partial^{[m-1]}g(0))            \tag{2.3}
\]

has the identity matrix in the bases `1,t,...,t^(m-1)` and the standard
basis. It is therefore saturated at every prime.

Ordinary derivatives instead give diagonal entries `0!,1!,..., (m-1)!`.
Their Wronskian determinant is

\[
 \prod_{j=0}^{m-1}j!,                                       \tag{2.4}
\]

which is nonunit once the range meets the residue characteristic. Therefore
ordinary Wronskians can create factorial torsion unrelated to the theta
Bockstein class. Any integral confluent construction here must use Hasse or
divided jets.

## 3. Confluent interpolation detects collisions, not new Ext directions

Let `alpha_1,...,alpha_r in O` be nodes with multiplicities
`m_1,...,m_r`, and let `M=sum m_i`. The Hasse confluent evaluation map on
polynomials of degree less than `M` is

\[
 g\longmapsto
 \bigl(\partial^{[j]}g(\alpha_i)
       :1\le i\le r,\ 0\le j<m_i\bigr).                      \tag{3.1}
\]

Its determinant, up to sign, is

\[
 \prod_{i<k}(\alpha_k-\alpha_i)^{m_i m_k}.                   \tag{3.2}
\]

Indeed the determinant vanishes to order at least `m_i m_k` when two nodes
coalesce; comparison of total degree and evaluation at separated formal
nodes gives equality and unit leading coefficient. Formula (3.2) has no
factorials because Hasse derivatives are used.

Consequently (3.1) is unimodular exactly when the distinct nodes remain
distinct modulo `varpi`. If nodes collide modulo `varpi`, the confluent
determinant records an additional collision valuation. It does not turn that
valuation into a primitive theta direction. Replacing a colliding cluster by
one Hasse jet block removes the artificial Vandermonde loss, but then the
analytic derivatives at that node must actually be available in one
integral lattice.

## 4. A mod-`p` multiple root need not lift

Condition (2.2) only describes the special fibre. It cannot imply an actual
multiple root over `O`. For example

\[
 f_1(t)=t^m,
 \qquad
 f_2(t)=t^m+\varpi                                             \tag{4.1}
\]

have identical reductions and identical Hasse jets modulo `varpi` through
order `m`, but `f_2` has no root in `O` whenever the valuation equation
`m v(t)=1` has no integral solution. Even after a ramified extension its
roots are generally simple, not one root of multiplicity `m`.

Thus the usual simple-root Hensel condition cannot merely be replaced by a
nonzero `m`-th derivative modulo `p`. A genuine multiple-root lift must
control all lower jets at every precision.

### Proposition 4.1 (compatible Hasse-jet criterion)

Let `f in O[[t]]`. There is an `alpha in O` at which `f` has exact
multiplicity `m` if and only if there are compatible
`alpha_N in O/(varpi^N)` and lifts, still denoted `alpha_N`, such that

\[
 \partial^{[j]}f(\alpha_N)\equiv0
       \pmod {\varpi^{(m-j)N}}\quad(0\le j<m),              \tag{4.2}
\]

and `partial^[m]f(alpha_N)` is a unit for all sufficiently large `N`.

Here compatibility means `alpha_(N+1)=alpha_N mod varpi^N`.

### Proof

If `f=(t-alpha)^m v` with `v(alpha)` a unit, Taylor expansion at an
approximation `alpha_N=alpha mod varpi^N` gives (4.2) and a unit `m`-th
Hasse derivative. Conversely the compatible system converges to
`alpha in O`. For each fixed `j<m`, continuity and the unbounded modulus in
(4.2) give `partial^[j]f(alpha)=0`; the unit condition survives in the
limit. Taylor expansion then gives exact multiplicity `m`. `\square`

This proposition is deliberately stronger than finite confluent
interpolation. It is the exact compatibility needed to cross a repeated
root.

## 5. What multilevel Bockstein sees

Assume `f=(t-alpha)^m v` with `v(alpha)` a unit, and choose approximations
with

\[
 v_\varpi(t_N-\alpha)=N.                                     \tag{5.1}
\]

Then

\[
 v_\varpi(f(t_N))=mN,
 \qquad
 M\otimes_{R,t\mapsto t_N}O
 \simeq O/(\varpi^{a+mN}).                                   \tag{5.2}
\]

Put `L=a+mN`, and retain the two-term presentation

\[
 C_N=[O\mathbin{\mathop{\longrightarrow}^{\varpi^L u_N}}O],
 \qquad u_N\in O^\times.                                    \tag{5.3}
\]

### Proposition 5.1 (Bockstein lifetime)

For the standard `varpi`-Bockstein spectral sequence of `C_N`, the
residual source and target classes survive through orders `r<L`; the
differentals `d_r` vanish for `r<L`, while

\[
 d_L=\overline {u_N}:k\longrightarrow k                    \tag{5.4}
\]

is an isomorphism. Equivalently, the cokernel has `L` one-dimensional
successive quotients in its `varpi`-adic filtration. Thus multiplicity `m`
extends the lifetime of the **same** primitive Bockstein pair from the
baseline `a` to `a+mN`. It does not create one primitive differential at
each filtration level.

Indeed, the order-`r` Bockstein is obtained by dividing the lifted
differential by `varpi^r` and reducing modulo `varpi`. This is zero for
`r<L` and is multiplication by the unit `u_N mod varpi` for `r=L`.

It does **not** produce `m` independent extension vectors. Every quotient in
the `varpi`-adic filtration of (5.2) lies on the same cyclic Smith direction
selected by the unit complementary minor. The gain `mN` is usable only when:

1. the matrix exists over one integral analytic ring;
2. a complementary `(n-1)`-minor is a unit, so the defect is cyclic;
3. Proposition 4.1 supplies a compatible multiple-root tower; and
4. the comparison to the theta lattice preserves the filtration rather
   than contributing an unrecorded torsion cone.

Without the exact factorization, special-fibre multiplicity gives no such
growth. If

\[
 f(t)=t^m+\varpi h(t),                                       \tag{5.5}
\]

then at `t=varpi^N z` the term `varpi h(t)` can dominate `t^m`; the valuation
may remain one rather than grow like `mN`.

## 6. Higher and derived Fitting ideals

For the cyclic normal form (1.3),

\[
 \operatorname {Fitt}_0(M)=(\varpi^a f),
 \qquad
 \operatorname {Fitt}_1(M)=R.                               \tag{6.1}
\]

The unit first Fitting ideal is the invariant form of the unit complementary
minor. It certifies that all multiplicity lies on one primitive cyclic
direction. The split module

\[
 R/(\varpi^a)\oplus R/(f)                                    \tag{6.2}
\]

has the same zeroth Fitting ideal but

\[
 \operatorname {Fitt}_1=(\varpi^a,f),                        \tag{6.3}
\]

so retaining the higher Fitting ideal distinguishes the primitive extension
from its split replacement.

Under the present distinguished (hence `O`-flat) hypothesis, the pair
`(varpi^a,f)` is a regular sequence. Hence

\[
 \operatorname {Tor}_1^R(R/(\varpi^a),R/(f))=0.              \tag{6.4}
\]

and the derived tensor product is concentrated in degree zero, whose
ordinary length is `am`; there is no excess Tor which could create
additional extension directions. Localized Chern or
derived Fitting constructions can retain the total intersection
multiplicity, but if they factor through the additive perfect-complex class
they forget whether (1.4) or (6.2) supplied it. The non-additive data are the
unit complementary minor, `Fitt_1`, and the Yoneda filtration itself.

Thus derived Fitting theory is useful as a **certificate** of cyclicity and
intersection length. It is not a mechanism turning a repeated determinant
zero into new primitive classes.

## 7. Consequence for the current `p=59` packet

The current evidence at `Q=7,p=59` consists of:

1. fixed-fibre raw Smith profiles with one residual cyclic block, including
   isolated lifts from residual order `p` to `p^2`;
2. degree-less-than-`59` interpolation polynomials on one complete residue
   system; and
3. an exact failure of same-disc continuity for the raw matrices.

Item 1 proves a primitive fibrewise direction. It does not determine the
weight multiplicity of an analytic divisor. Item 2 cannot determine even
the first analytic derivative, since adding `t^59-t` preserves all sampled
values and changes the derivative. It certainly cannot determine a Hasse
jet tower satisfying (4.2). Item 3 prevents taking raw derivatives or
Wronskians at all.

The former finite interpolation derivatives `11,39` happened to be units,
so those sampled polynomials have simple roots. They are not Katz-disc
derivatives. There is presently no evidence that the genuine Katz residual
determinant has multiplicity greater than one at either exceptional
`p=59` weight.

Therefore confluent interpolation does not yet improve the `p=59` packet.
The legal next steps are:

1. construct the analytic Katz matrix `\mathcal A` of Note 521 and verify a
   unit `47 x 47` minor;
2. compute its residual Hasse jets in the weight coordinate;
3. if the first jet is a unit, apply the simple normal form of Note 519;
4. only if the first jet vanishes, compute successive Hasse jets and seek a
   compatible tower satisfying Proposition 4.1; and
5. include any noninvertible comparison to the raw lattice as a torsion
   cone before assigning Bockstein length.

The `p^3` raw fibres remain valuable targets for this comparison, but they
are vertical higher-Bockstein observations, not proof that a multiple
weight root has been crossed.

## 8. Verdict

Jets and confluent determinants can legally overcome repeated roots only
after the integral analytic theta complex exists. Hasse jets remove
factorial denominators, and a compatible all-level jet tower certifies the
multiple root. Under a unit complementary minor, its multiplicity amplifies
the depth of one primitive cyclic Bockstein line by the factor `m`.

Neither finite interpolation nor derived Fitting ideals manufacture that
line. For the current `p=59` packet the primitive line is known only
fibrewise and the analytic weight jets are unknown, so the confluent route
is a precise future test rather than a completed lift.
