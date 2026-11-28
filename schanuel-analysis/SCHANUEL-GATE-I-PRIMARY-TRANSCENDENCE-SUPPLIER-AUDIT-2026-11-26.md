# Primary transcendence-theorem supplier audit for CommonRoy / Gate I

Date: 2026-11-26

## 1. Exact local demand

This audit uses the acceptance test in
`ROY-PRODUCT-FORMULA-ASSEMBLY-AUDIT.md`, Sections 0, 10 and 12, and the two
minimal providers isolated in `ONCE-PAID-DETERMINANT-TOWER-THEOREM.md`,
Sections 8--9.

The missing theorem is not merely a zero estimate or an algebraic-independence
criterion.  For each fixed `ell`, exponential tuple, relation prime `p`, and
all sufficiently large `N`, it must put the following data on one object:

```text
Phi_N : F_N -> R_N^sat,
C_N = Z*1 subset R_N^sat,
Q_N = Phi_N^(-1)(C_N)/ker(Phi_N),
im(Q_N -> C_N) = a_N Z*1.
```

It must then provide both:

```text
WeightedTerminalEstimate(N):
  an explicit positive weighted Gram G_T2,N;
  a primitive terminal coordinate e_N in im(D_T2,N);
  a minimum-norm preimage and reciprocal transversality of exp(o(N^u)).

MetrizedAugmentedEndpointBridge(N,p):
  based maps S_N,T_N preserving 1 and evaluation;
  finite cokernel already charged by D_fin(N);
  exact pullback of G_T2,N;
  log cond(S_N)+log cond(T_N)=o(N^u);
  descent through the saturated relation quotient and all returned faces.
```

Finally, the evaluation of every column of this same `Phi_N` must be a
multiplier-weighted Roy jet with full-box bound `exp(-N^u)`.  A theorem that
only proves exact vanishing, algebraic dependence, or smallness on another
matrix does not meet this type.

## 2. Verdict

No inspected unconditional primary theorem supplies either missing provider
on the actual CommonRoy object.  This is a positive identification result, not
an argument from absence: each theorem below fails at an explicit hypothesis
or output type.

The strongest methodological match is Damien Roy's 2020 adelic theorem on
Hermite approximations.  It really does use one determinant and one adelic
convex body at every place, with polynomial distortion.  It cannot be
instantiated here because its nodes are a fixed finite list of distinct
algebraic numbers in one number field, whereas the Roy--Schanuel grid consists
of a growing family of generally transcendental nodes.  Section 5 records the
precise relative theorem that would be needed to transfer this architecture.

## 3. Source-by-source audit

### 3.1 Roy 2001: the exact target, not a lower-bound supplier

Primary source: D. Roy, *An arithmetic criterion for the values of the
exponential function*, Acta Arith. 97 (2001), 183--194,
<https://www.impan.pl/shop/en/publication/transaction/download/product/82416>.

For fixed `ell`, `Q`-linearly independent `y_1,...,y_ell`, nonzero complex
`alpha_j`, and positive `s0,s1,t0,t1,u` satisfying

```text
max(1,t0,2t1) < min(s0,2s1),
max(s0,s1+t1) < u < (1+t0+t1)/2,
```

the conjectural assertion quantifies over every sufficiently large integer
`N` and every grid index

```text
0 <= k <= N^s0,      0 <= m_j <= N^s1.
```

It says that existence of a nonzero integral `P_N` with partial degrees
`N^t0,N^t1`, height at most `exp(N)`, and all those jets at most
`exp(-N^u)` forces transcendence degree at least `ell`.  For a fixed `ell`,
truth for one admissible parameter tuple implies Schanuel, and Schanuel
implies the assertion for every admissible tuple.

Instantiation: exact; this is the current final consumer.

Missing condition: Roy proves the equivalence and the auxiliary-polynomial
direction.  He does not construct `Q_N`, `a_N`, a weighted Gram, an integral
endpoint bridge, or a product-formula lower bound for a hypothetical relation
prime.  Calling Gate I "Roy's product-formula argument" would therefore
misattribute a new theorem to the source.

### 3.2 Waldschmidt's auxiliary-polynomial theorem

Primary source: M. Waldschmidt, *Transcendance et exponentielles en plusieurs
variables*, Invent. Math. 63 (1981), 97--127,
<https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/PPN356556735_0063__0_0.pdf>.
Roy 2001, Theorem 3, quotes the needed special case.

For positive `Delta,r,T0,T1,U`, with `U>=3`, one assumes

```text
log((T0+1)(T1+1)) + Delta + T0 log(e r) + e r T1 <= U,
(8U)^2 <= Delta T0 T1.
```

Then there is a nonzero `P in Z[X0,X1]`, of partial degrees at most
`T0,T1`, height at most `exp(Delta)`, for which
`P(z,exp z)` has the stipulated exponentially small disk norm.

Instantiation: yes, and Roy's Cauchy argument propagates this disk estimate to
the full grid.  This is the source of the Roy-small columns.

Missing condition: it is an upper-bound construction.  It intentionally
creates the small values which Gate I must rule out under a relation.  It has
no nonzero arithmetic output, no saturated relation lattice, and no lower
bound.  It therefore supplies `CRC-6b` only after the column-identification
map is constructed; it supplies neither terminal metric nor bridge.

### 3.3 Roy 2013: one-point small-value theorem

Primary source: D. Roy, *A small value estimate for Ga x Gm*, Mathematika 59
(2013), 234--265, author PDF
<https://mysite.science.uottawa.ca/droy/papers/article_GaGm_MTK_electronique.pdf>.

Theorem 1.1 fixes one point `(xi,eta) in C x C*` and real parameters
`beta,tau,nu` satisfying

```text
1 <= tau < 2,
beta > tau,
nu > 2 + beta - tau + ((tau-1)(2-tau))/(beta+1-tau).
```

For every sufficiently large integer `D`, it assumes a nonzero integral
polynomial of total degree at most `D`, norm at most `exp(D^beta)`, and

```text
max_{0 <= i < 3 floor(D^tau)} |D_1^i P_D(xi,eta)| <= exp(-D^nu),
D_1 = partial_X1 + X2 partial_X2.
```

It concludes that `xi,eta` are algebraic and that these derivatives eventually
vanish.

Instantiation: a fixed Roy grid node can be inserted as `(xi,eta)`.

First failure: the theorem is one-point and total-degree, while Gate I needs a
growing `ell`-dimensional node box and separate bidegrees.  For the current
audited tuple
`(t0,t1,s0,s1,u)=(6/5,3/5,32/25,33/50,27/20)`, rescaling by
`D=N^(6/5)` gives

```text
beta=5/6, tau=16/15, nu_Roy-grid=9/8.
```

Already `beta>tau` fails.  Even if that hypothesis were ignored, Roy 2013 requires

```text
nu > 2+beta-tau+((tau-1)(2-tau))/(beta+1-tau)
   = 85/46,
```

far above the available `9/8`.  It also outputs algebraicity,
not the based integral map or weighted metric required by CommonRoy.

### 3.4 Ghidelli's bidegree refinement

Primary source: L. Ghidelli, *Heights of multiprojective cycles and small value
estimates in dimension two* (master's thesis, 2015), local copy
`literature/ghidelli-2015-thesis.pdf`, Theorem 2.1.1.

It fixes one point and partial-degree exponents `t0,t1` with
`max(t0,t1)=1`, `t=min(t0,t1)`, and assumes

```text
1 < tau < 1+t,
tau < beta,
nu = 1+t+beta-tau+delta,
delta > ((tau-t)(1+t-tau))/(beta+1-tau).
```

For every large `N`, the polynomial has bidegree at most
`(N^t0,N^t1)`, norm at most `exp(N^beta)`, and the first `3N^tau`
invariant derivatives at the one point are at most `exp(-N^nu)`.  The
conclusion is again algebraicity and eventual exact vanishing.

Instantiation: separate bidegrees match the local polynomial format.

First failure: under the same current rescaling,
`t=1/2`, `tau=16/15`, `beta=5/6`, and `nu=9/8`, so `tau<beta`
fails.  Even if that hypothesis were ignored, the lower boundary without
`delta` is

```text
1 + 1/2 + 5/6 - 16/15 = 19/15,
```

while the Roy grid supplies only `9/8`; the required strict positive
`delta` widens the gap.  Thus the known bidegree theorem still misses the Roy
region.  It has no common finite/infinite certificate output.

### 3.5 Philippon 1986: commutative-group zero lemma

Primary source: P. Philippon, *Lemmes de zeros dans les groupes algebriques
commutatifs*, Bull. Soc. Math. France 114 (1986), 355--383,
<https://www.numdam.org/item/10.24033/bsmf.2060.pdf>, Theorem 2.1.

Let `G=prod_i G_i`, of total dimension `n`, let `A=im(Phi)` be an analytic
subgroup, and let `Sigma` be a finite subset containing zero.  If a
multihomogeneous polynomial `P` of multidegree `(D_i)` vanishes to order at
least `nT+1` along `A` at every point of the `n`-fold sumset `Sigma(n)`, then
there is a connected algebraic subgroup `G'`, contained in a translate of
`G intersect Z(P)`, such that

```text
binom(T+codim_A(A intersect G'), codim_A(A intersect G'))
* card((Sigma+G')/G') * H(G';D_i)
<= H(G;c_i D_i).
```

Instantiation: yes for `G=Ga x Gm`, the exponential one-parameter subgroup,
and a finite Roy node set.  It is an appropriate exact-multiplicity module.

First failure: the premise is exact vanishing.  Roy gives exponentially small
nonzero jets.  Converting smallness into exact vanishing at the generally
transcendental grid nodes is precisely the missing arithmetic separation, so
using the theorem for that conversion would be circular.  The conclusion is
an obstructing subgroup and a Hilbert-Samuel inequality, not a weighted
terminal covector or a based metric bridge.

### 3.6 Brownawell--Masser multiplicity machinery

Primary author report with the full theorem: W. D. Brownawell, *On the orders
of zero of certain functions*, Mem. Soc. Math. France (N.S.) 2 (1980), 5--20,
<https://www.numdam.org/article/MSMF_1980_2_2__5_0.pdf>.  It reports the joint
Brownawell--Masser theorem from *Multiplicity estimates for analytic
functions II*, Duke Math. J. 47 (1980), 273--295.

Fix a polynomial differential system

```text
f_i' = F_i(f_1,...,f_n),       deg F_i <= d,
```

and `M+1` fixed initial conditions.  For an ideal `A` of rank `r`, generated
in degrees bounded by `D_1>...>D_r`, put `T=prod D_i`.  Assuming every local
order is finite, the theorem bounds the sum of exact vanishing orders.  In
particular, for `r<n,d>1`,

```text
sum_{m=0}^M ord_m(A) < (dT)^(n-r) + M(dT)^(n-r-1),
```

with separate formulas for `d=1` and `r=n`.

Instantiation: the trajectory `(z,exp z)` satisfies a polynomial differential
system, so exact Roy jets fit its analytic side.

First failure: `ord_m` is an exact order of zero and the ideal is over `C`.
The theorem contains no coefficient height, finite-place divisibility,
nonzero lower bound, integral saturation, or norm comparison.  It can limit
an exact-zero alternative after that alternative is reached; it cannot turn
the Roy-small values into the CommonRoy product-formula certificate.

### 3.7 Philippon 1986: algebraic-independence criterion

Primary source: P. Philippon, *Criteres pour l'independance algebrique*,
Publ. Math. IHES 64 (1986), 5--52,
<https://www.numdam.org/item/PMIHES_1986__64__5_0/>, especially Theorem 2.11.

The principal criterion uses, for every sufficiently large index, an ideal
over a number field generated by bounded-degree and bounded-height
polynomials taking controlled nonzero small values at a fixed complex or
`p`-adic point.  Crucially, the ideal must have only finitely many zeros in a
specified shrinking neighborhood.  The growth functions for degree, height,
radius, and smallness obey explicit cross-index inequalities.  Under those
hypotheses such a sequence is impossible (or forces eventual vanishing in the
criterion's equivalent formulation).

Instantiation: only after one has constructed enough compatible polynomials
or an ideal whose local zero set is zero-dimensional and whose evaluated
generators are known to be nonzero.

First failure: one Waldschmidt polynomial and its Roy derivatives do not
automatically form such a locally zero-dimensional ideal.  More importantly,
the criterion consumes a verified nonzero small-value sequence; it does not
produce the missing nonzero class `q_N`, its positive integer image `a_N`, or
the weighted norm.  The current CommonRoy construction is an attempted
supplier of exactly that missing input, so invoking the criterion earlier is
circular.

### 3.8 Laurent--Roy: multiplicity criterion on a fixed curve

Primary source: M. Laurent and D. Roy, *Sur l'approximation algebrique en
degre de transcendance un*, Ann. Inst. Fourier 49 (1999), 27--55,
<https://archive.numdam.org/item/10.5802/aif.1668.pdf>, and local copy
`literature/laurent-roy-1999-curve.pdf`, Corollary 3.

It fixes an affine algebraic curve `C/Q`, a point `theta in C(C)\C(Qbar)`, a
nontrivial derivation of `Q(C)`, and sequences controlling polynomial degree,
height, derivative order and smallness.  Under its explicit growth
inequalities, it excludes a sequence of integer polynomials, nonzero on `C`,
whose normalized derivatives through order `s_n` are uniformly too small at
`theta`.

Instantiation: potentially on a relation stratum already proved to be a fixed
curve of transcendence degree one, with the Roy derivation descending to that
curve.

First failure: an arbitrary Schanuel counterexample relation prime need not
have transcendence degree one, and the ambient Roy derivation need not be
tangent to it.  The theorem also returns a contradiction at the level of
curve functions; it does not identify the actual integral endpoint, constant
line, and T2 Gram.  Existing parameter audits further show the usual
degree-times-height cost lies outside the full Roy parameter region.

### 3.9 Wuestholz analytic subgroup theorem

Primary source: G. Wuestholz, *Algebraische Punkte auf analytischen
Untergruppen algebraischer Gruppen*, Ann. of Math. 129 (1989), 501--517,
<https://annals.math.princeton.edu/1989/129-3/p03>.

In a standard equivalent formulation, if `G/Qbar` is a connected commutative
algebraic group, `u in Lie(G)_C`, and `exp_G(u) in G(Qbar)`, then the smallest
`Qbar`-linear subspace containing `u` is the Lie algebra of an algebraic
subgroup of `G`.

Instantiation: only when the exponential image in the chosen algebraic group
is algebraic.  For `G=Gm^ell`, this covers logarithms of algebraic numbers.
For `Ga^ell x Gm^ell`, algebraicity of the full exponential image would also
require the additive coordinates `y_j` themselves to be algebraic.

First failure: Roy's criterion allows arbitrary nonzero complex `alpha_j` and
generally transcendental `y_j`.  A hypothetical polynomial relation among
`(y,alpha)` does not make `exp_G(u)` algebraic.  Even in the logarithms-of-
algebraic-numbers special case, the theorem controls algebraic subgroups and
linear logarithmic relations, not arbitrary polynomial relations or the
quantitative CommonRoy metric.

### 3.10 Nesterenko criteria and the modular theorem

Primary sources: Yu. V. Nesterenko, *A sufficient condition for algebraic
independence of numbers*, Vestnik Moskov. Univ. Ser. 1 (1983), no. 4, 63--68,
<https://www.mathnet.ru/eng/vmumm3515>; and *Modular functions and
transcendence questions*, Sb. Math. 187 (1996), 1319--1348,
<https://doi.org/10.4213/sm158>.

Nesterenko-type algebraic-independence criteria require sequences of
integer-coefficient auxiliary polynomials with simultaneous degree/height
control and two-sided quantitative control of their nonzero values, together
with enough independent auxiliary data.  The 1996 modular theorem additionally
uses the Ramanujan differential system, arithmetic `q`-expansions, and a
special multiplicity/D-property to prove that at least three of
`q,E_2(q),E_4(q),E_6(q)` are algebraically independent.

Instantiation: not for a generic exponential tuple.  There is no generic
Ramanujan-type differential system with arithmetic coefficients attached to
an arbitrary relation prime.  Waldschmidt supplies the upper small values,
but the requisite nonzero lower estimate is exactly what Gate I is trying to
obtain.  These criteria are possible downstream consumers, not suppliers of
`WeightedTerminalEstimate` or `MetrizedAugmentedEndpointBridge`.

### 3.11 Roy 2020: one adelic convex body and one determinant

Primary source: D. Roy, *Simultaneous approximation to values of the
exponential function over the adeles*, Math. Ann. 379 (2021), 1367--1416,
preprint <https://arxiv.org/abs/1905.01678>, Theorems 2.2 and 2.3.

Fix a number field `K` and a fixed finite list of distinct
`alpha_1,...,alpha_s in K`.  For each positive multi-index `n`, Roy constructs
Hermite approximation vectors `a_(n-e_i) in K^s`.  Mahler's exact determinant
identity is

```text
Delta_n = det(a_(n-e_1),...,a_(n-e_s))
        = product_i ((n_i-1)! product_{k!=i}(alpha_i-alpha_k)^(n_k)) != 0.
```

Roy then defines one adelic convex body `C_n=prod_v C_(n,v)`.  Its
Archimedean inequalities use exponential integral remainders, and its
ultrametric inequalities use the same differences `alpha_i-alpha_j` wherever
the local exponential series converges.  Theorem 2.3 proves that every
`a_(n-e_i)` lies in every local component and that the local volumes are
bounded above and below by `|Delta_n|_v` times factors polynomial in
`N=sum n_i`.  The adelic Minkowski theorem then gives polynomial bounds for
the successive minima.

Instantiation: not on the current nodes.  The theorem assumes:

1. one fixed number field;
2. a fixed finite number `s` of nodes;
3. every node `alpha_i` algebraic;
4. constants allowed to depend on the whole fixed node list.

The Roy--Schanuel nodes `sum_j m_j y_j` are generally transcendental, their
number grows like `N^(ell*s1)`, and no fixed number field contains them.
Replacing `s` by the growing grid size also destroys the stated polynomial
uniformity because the constants and the factorial/difference determinant
depend on `s` and on the node separation.

Nevertheless this source is the closest genuine precedent for Gate I's
methodology: define all local norms first on one global coefficient space,
prove an exact determinant identity there, and only then invoke the product
formula and successive minima.  It supports the CommonRoy design but does not
close it.

## 4. Classification by usable output

| Source | Exact zero / subgroup | Small nonzero values | One global adelic object | Actual CommonRoy supplier |
|---|---:|---:|---:|---:|
| Philippon zero lemma | yes | no | no | no |
| Brownawell--Masser | yes | no | no | no |
| Wuestholz AST | yes, algebraic endpoints | no | no | no |
| Philippon criterion | consumer | yes, assumed | no | no |
| Laurent--Roy curve | consumer on a curve | yes | no | no |
| Roy 2013 / Ghidelli | yes after conclusion | yes, one point | no | no, parameter mismatch |
| Nesterenko | consumer | two-sided, assumed/constructed specially | special systems only | no |
| Waldschmidt 1981 | no | upper bound | no | CRC-6 analytic input only |
| Roy 2020 adelic | no | Hermite remainders | yes | no, algebraic fixed nodes only |
| Roy 2001 | final equivalence | full grid, assumed | no | final consumer only |

## 5. The one literature-driven target worth pursuing

The source comparison suggests a sharper new target than a generic appeal to
"zero estimates" or "adelic heights".

### Relative growing-node adelic determinant theorem (new, unproved)

Fix the relation prime `p` before `N`.  On the actual CommonRoy source lattice
and actual saturated target, construct local convex bodies

```text
C_(N,v) subset (F_N tensor K_v)
```

whose defining linear forms are the actual column evaluations and actual
returned-face relations.  Required conclusions are:

1. the same based global columns lie in every `C_(N,v)`;
2. one exact determinant-line element is the finite generator `a_N` times the
   primitive exterior coordinate of the T2 terminal class;
3. for finite `v`, its volume is the already charged Smith factor;
4. at the selected complex place, its polar norm is exactly the weighted T2
   quotient Gram, not a raw Euclidean surrogate;
5. the ratio between each local volume and the determinant-line norm is
   `exp(o(N^u))`, uniformly for the growing Roy grid;
6. all constants may depend on the fixed relation model `p` and `ell`, but not
   on `N` or on individual grid nodes;
7. evaluation at the selected exponential point is a chain augmentation, so
   the oriented class evaluates to the same nonzero integer `a_N`.

This theorem would simultaneously imply the two missing named providers.  It
is strictly stronger than Roy 2020 in three ways: the base is a fixed
finitely-generated relation model rather than a number field, the node family
grows with `N`, and the Archimedean norm is the nontrivial falling/Birkhoff T2
metric.  Any attempted proof must independently pay the heights of the base
model and every other place; assigning positive mass only to the chosen
complex embedding is not a product-formula argument.

## 6. Immediate consequences for the proof program

1. Keep Philippon's and Brownawell--Masser's theorems as exact-multiplicity
   modules.  Do not charge them with nonzero arithmetic separation.
2. Keep Waldschmidt as the upper-smallness supplier and Roy 2001 as the final
   logical consumer.
3. Do not route through Roy 2013 or Ghidelli for the full grid: the exponent
   regions are explicitly disjoint for the audited admissible tuple.
4. Use Roy 2020's one-body/one-determinant architecture as the template for a
   reformulation of `WeightedTerminalEstimate + MetrizedAugmentedEndpointBridge`.
5. The next proof-bearing calculation should therefore be a local-volume
   formula on the actual augmented matrix `Phi_N`, with the weighted T2 Gram
   on the Archimedean component and the Smith lattice on finite components.
   A theorem on a different matrix or a fixed-node prototype does not advance
   Gate I.

## 7. Status

```text
PRIMARY_THEOREMS_AUDITED                         = 11 families
DIRECT_WEIGHTED_TERMINAL_SUPPLIER                = NONE
DIRECT_METRIZED_AUGMENTED_ENDPOINT_SUPPLIER      = NONE
STRONGEST_TRANSFERABLE_ARCHITECTURE               = ROY_2020_ADELIC
ROY_2020_DIRECTLY_INSTANTIABLE                    = FALSE
NEW_RELATIVE_ADELIC_THEOREM                       = OPEN
GATE_I                                            = OPEN
SCHANUEL                                          = NOT_CLAIMED
```
