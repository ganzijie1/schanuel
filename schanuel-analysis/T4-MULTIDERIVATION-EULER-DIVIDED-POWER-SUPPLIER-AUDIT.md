# Multiderivation and Euler divided-power supplier audit

Date: 2026-11-27

## Verdict

No proved theorem located in the primary literature supplies the required
`MultilevelThetaTransverseJetSupplier` for the actual Roy polynomial.

The exact requested packet is

```text
D^k binom(E,b) P_N(L,3),
0<=k<=T_0, 0<=b<=B_N,
D=partial_Z+E, E=W partial_W,                         (0.1)
```

with one common archimedean bound `exp(-N^(27/20+o(1)))`, on the same
rational/finite lattices and with total return cost below that exponent.
The known results separate into four non-interchangeable types:

```text
Fischler/Philippon:  interpolation or zero estimates for exact jets;
Katz theta:           Euler action on q-expansions of modular forms;
Mahler--Pade:         new simultaneous approximants to powers of log;
Mahler--Amice:        p-adic finite-difference expansions and divisibility.
```

None transfers the already proved one-direction Roy smallness to every
transverse level `b<=B_N`.

The obstruction is quantitative and exact.  On the full bidegree box, the
functionals in (0.1) have rank

```text
(K+1)(H+1),       K<=A, H<=B.                         (0.2)
```

Replacing `E^b` by `binom(E,b)` does not reduce the rank: the two packets
are related by an invertible triangular Stirling transform over `Q`, and
the matrix `(binom(j,b))_(0<=b,j<=B)` is unitriangular.  Thus ordinary
auxiliary-function interpolation pays one independent constraint block per
Euler level.  With the current Roy tuple it allows only

```text
h_E < 1+t_0+t_1-2u = 1/10,
```

whereas the required depth has exponent `t_1=3/5`.

Mahler's simultaneous Padé construction also has product rather than
sublinear complexity.  With `m=B_N` logarithm powers and polynomial degree
`n` comparable to `A_N`, its coefficient bound has logarithm
`O(mn+m log n+n)=N^(9/5+o(1))`, above `u=27/20`.

The finite-place picture is better but incomplete.  The total factorial
size through all levels is

```text
sum_(b<=B) log(b!)=Theta(B^2 log B)=N^(6/5+o(1)),     (0.3)
```

which is subcritical.  Katz theta or Mahler finite differences can model
the Euler spectrum at a chosen prime, but they provide neither the complex
smallness in (0.1) nor a same-object comparison from an arbitrary Roy
polynomial to a modular or p-adic analytic family.  In particular, there is
no universal p-adic divisibility gain: the integer-valued polynomial
`f(x)=binom(x,b)` has `Delta^b f(0)=1`.

```text
EULER_DIVIDED_PACKET_RANK:                 (K+1)(H+1)
BINOMIAL_BASIS_REDUCES_CONSTRAINT_COUNT:   FALSE
ORDINARY_AVAILABLE_EULER_EXPONENT:         1/10
REQUIRED_EULER_EXPONENT:                   3/5
MAHLER_PADE_MATCHED_COST_EXPONENT:          9/5
ALL_LEVEL_FACTORIAL_COST_EXPONENT:          6/5
KATZ_THETA_GIVES_ARCHIMEDEAN_SMALLNESS:     FALSE
PHILIPPON_GIVES_AUXILIARY_SMALL_VALUES:     FALSE
PADIC_DIFFERENCE_GIVES_UNIVERSAL_GAIN:      FALSE
MULTILEVEL_THETA_TRANSVERSE_JET_SUPPLIER:   OPEN
SCHANUEL_PROVED:                            FALSE
```

## 1. Exact algebra of the desired operators

For `P=sum c_(i,j) Z^iW^j`, put

```text
B_b=binom(E,b)=E(E-1)...(E-b+1)/b!.
```

Then

```text
B_b(W^j)=binom(j,b)W^j,
E^r=sum_(b=0)^r S(r,b)b!B_b,                         (1.1)
```

where `S(r,b)` is a Stirling number of the second kind.  Hence the spans of
`1,E,...,E^H` and `B_0,...,B_H` coincide over `Q`.  Since

```text
binom(j,b)=0 for j<b,       binom(j,j)=1,
```

the spectral evaluation matrix on modes `W^0,...,W^B` has determinant one.
Euler divided powers improve integrality but do not merge transverse
conditions.

At `(Z,W)=(0,1)`, the row `(k,b)` on `Z^iW^j` is

```text
(D^k B_b)(Z^iW^j)|(0,1)
 =sum_(r=0)^min(i,k) binom(k,r)(i)_r j^(k-r)binom(j,b),
```

and the rows with `0<=k<=K`, `0<=b<=H` have rank
`(K+1)(H+1)` for `K<=A`, `H<=B`.  One may see this by first applying the
unitriangular binomial transform in `j`, then the confluent Vandermonde
rank in the additive direction.  This is the exact linear-algebra reason
that changing jet bases cannot create the missing supplier.

## 2. Multiderivation interpolation theorems

Fischler's Theorem 1.1 is the closest proved theorem with the correct
rectangular multiderivation quantifiers.  Let `G` be a connected
commutative algebraic group of dimension `n`, `Gamma` a finitely generated
subgroup, `W subset T_1G` a `d`-dimensional subspace with basis
`partial_1,...,partial_d`, and

```text
N_T^d={sigma in N^d: sigma_i<T_i}.
```

For sections of projective degree `D`, the theorem makes the jet evaluation
map at `Gamma(S)` surjective if, for every nonzero connected algebraic
subgroup `H`,

```text
#(H intersect Gamma(S))
 * dim(Op_(W intersect T_H) intersect Op_(partial,T))
 < c_1 D^(dim H).                                     (2.1)
```

It then permits arbitrary prescribed complex values for all these jets.
For `G=G_a x G_m`, one point, `W=T_1G`, and a rectangle
`T=(K+1,H+1)`, the condition with `H=G` contains exactly

```text
(K+1)(H+1) < c_1D^2.                                 (2.2)
```

The paper notes that the linear-group version can retain separate additive
and multiplicative degrees.  In that bidegree form, the right dimension is
of order `(A+1)(B+1)`, again matching the product jet count.  Thus the best
interpolation theorem recognizes the independence of the transverse layers;
it does not replace them by a sublinear number of conditions.  It also
prescribes exact jet values after choosing a new section; it does not say
that all transverse jets of the already selected `P_N` inherit one complex
smallness bound or one arithmetic height.

Primary source: S. Fischler, *Interpolation on algebraic groups*,
Theorems 1.1--1.2 and the linear-group remark:
<https://www.imo.universite-paris-saclay.fr/~stephane.fischler/interpolation.pdf>.

Philippon's Theorem 2.1 is the dual zero-estimate statement.  Let `G` be a
product of commutative algebraic groups, `A` an analytic subgroup, and
`Sigma(n)` a sumset.  If a multihomogeneous polynomial of multidegree
`(D_1,...,D_p)` vanishes to order greater than `nT+1` along `A` at every
point of `Sigma(n)`, then there is a connected algebraic subgroup `G'`,
contained in a translate of the zero locus, for which

```text
binom(T+codim_A(A intersect G'), codim_A(A intersect G'))
 * #(appropriate cosets modulo G')
 * H(G';D_1,...,D_p)
 <= H(G;c_1D_1,...,c_pD_p).                           (2.3)
```

The constants depend only on the embeddings and are effective; the paper
notes that suitable embeddings permit `c_i<=2`.  Formula (2.3) bounds how
many exact derivatives a nonzero polynomial may lose before an obstruction
subgroup appears.  It is a nonvanishing/obstruction theorem.  It neither
constructs a small auxiliary polynomial nor transfers smallness from `D`
jets to `B_b` jets.  Its order factor is a binomial/Hilbert--Samuel volume,
not a free multiplicity amplifier.

Primary source: P. Philippon, *Lemmes de zeros dans les groupes
algebriques commutatifs*, Theorem 2.1 and Corollaries 2.2--2.3:
<https://www.numdam.org/item/BSMF_1986__114__355_0.pdf>.

These theorems can certify that a proposed two-direction packet is
nondegenerate.  They cannot supply its archimedean smallness.

## 3. Katz theta operators

Katz works over an algebraically closed field of characteristic `p`, at
prime-to-`p` level.  His theta derivation has q-expansion

```text
theta(sum_n a_n q^n)=sum_n n a_n q^n                 (3.1)
```

and maps weight `k` forms to weight `k+p+1`.  If the filtration of `f` is
`k` and `p` does not divide `k`, the filtration of `theta f` is
`k+p+1`; the kernel is described by Hasse-invariant multiples of `p`th
powers.  Therefore iteration has a real cost and a nontrivial kernel; it is
not a multiplicity-free lift.

Primary source: N. Katz, *A result on modular forms in characteristic p*,
Theorem 2 and Corollary 5:
<https://web.math.princeton.edu/~nmk/old/modformcharp.pdf>.

Three exact obstructions prevent direct use here.

1. For fixed `p`, q-expansions satisfy `theta^p=theta`, because
   `n^p=n` in `F_p`.  Thus a fixed-prime tower has fewer than `p` distinct
   spectral operators and cannot resolve growing `B_N`.
2. Taking `p>B_N` makes every `b!`, `b<=B_N`, a p-adic unit and allows the
   formal q-expansion operator `binom(theta,b)`.  The largest iterate has
   weight increase `B_N(p+1)`.  With a prime of size `p=O(B_N)` this is
   `O(B_N^2)=N^(6/5+o(1))`, numerically subcritical.  However the powers
   `theta^r f` lie in different classical weights, so their binomial linear
   combination is not automatically one classical modular form; it is most
   naturally interpreted only in a non-graded p-adic modular-form space.
3. An arbitrary finite q-polynomial coming from `P_N(Z,W)` is not a modular
   form.  The q-expansion principle is injective, not surjective.  No Katz
   theorem attaches the Roy coefficient box to a modular form while
   preserving its complex evaluation and height.

Hence Katz supplies a useful finite-place operator model with a potentially
subcritical formal weight scale, but no same-object or archimedean part of
the required interface.

## 4. Mahler Padé systems

Mahler's Theorem 1 constructs, for `x!=0,1`, the principal logarithm, and
positive integers `m,n` satisfying

```text
m+1 > 2|log x|,
```

an `(m+1) x (m+1)` matrix of integral polynomials `A_(h,k)(x)` of degree at
most `n`, with nonzero determinant, such that

```text
R_h(x)=sum_(k=0)^m A_(h,k)(x)(log x)^k
```

has contact order at least `(m+1)n` at `x=1`.  The displayed coefficient
bound in the theorem implies

```text
log max_(h,k)||A_(h,k)||
 =O(mn+m log(n+1)+n+log(m!)).                         (4.1)
```

This is a genuine simultaneous construction, but its gain and coefficient
cost both contain the product `mn`.  At the matching scales

```text
m=B_N=N^(3/5+o(1)),       n=A_N=N^(6/5+o(1)),
```

the cost in (4.1) is `N^(9/5+o(1))>N^(27/20)`.  More
fundamentally, Mahler constructs new Padé forms in
`1,log x,...,(log x)^m`; they are not the transverse Euler divided powers
of the already selected Roy polynomial.  Replacing `P_N` by these forms
would discard the Roy smallness, relation endpoint and same-object return.

Primary source: K. Mahler, *On the approximation of logarithms of
algebraic numbers*, Theorem 1:
<https://carmamaths.org/resources/mahler/docs/118.pdf>.

Modern Hermite--Padé variants can improve constants or exploit special
function systems, but the relevant contact conditions still occupy their
jet dimension.  No primary theorem found asserts that an arbitrary
bivariate auxiliary polynomial receives all `B_b` small values without
those conditions.

## 5. Mahler--Amice finite differences

Mahler's theorem says that every continuous `f:Z_p->Q_p` has a unique
uniformly convergent expansion

```text
f(x)=sum_(b>=0) a_b binom(x,b),
a_b=Delta^b f(0),       a_b -> 0 p-adically.          (5.1)
```

This is an exact p-adic analogue of the Euler divided-power basis.  It does
not give a uniform rate for `a_b`: any p-adic null sequence occurs.  In
particular, for the continuous integer-valued polynomial
`f(x)=binom(x,b)`, one has

```text
Delta^b f(0)=1.                                      (5.2)
```

Thus continuity and integer-valuedness provide no positive b-dependent
valuation.

Primary source: K. Mahler, *An interpolation series for continuous
functions of a p-adic variable*:
<https://content.ems.press/assets/public/full-texts/books/252/chapters/online-pdf/252-chapter-4989.pdf>.

Amice proves that local analyticity is equivalent to exponential p-adic
decay of Mahler coefficients; in one standard formulation,

```text
liminf_(b->infinity) v_p(a_b)/b > 0.                 (5.3)
```

This would be a genuine levelwise divisibility gain, but its hypothesis is
extra analytic structure with a controlled radius.  The coefficient vector
`(c_(i,j))_(j<=B)` of a general Roy polynomial is arbitrary in the spectral
index `j`; the construction supplies no fixed p-adic analytic function of
`j`, no radius, and no bound for its analytic norm.  Interpolating a finite
array by a degree-`B` polynomial does not give a uniform version of (5.3).

Primary source: Y. Amice, *Interpolation p-adique*, Bulletin de la Societe
mathematique de France 92 (1964), 117--180:
<https://www.numdam.org/item/BSMF_1964__92__117_0.pdf>.

For ordinary integer polynomials one has

```text
Delta^b x^r=b! S(r,b),                               (5.4)
```

so a factorial divisibility appears.  But the relevant functions
`binom(x,b)` belong to the larger integer-valued polynomial ring, where
(5.2) shows that the factorial is exactly cancelled.  Across all levels,
Legendre's formula gives

```text
sum_p v_p(b!)log p=log(b!),
sum_(b<=B)log(b!)=Theta(B^2 log B).                   (5.5)
```

This is a manageable lattice index, not a source of archimedean smallness
and not a universal favorable finite-place gain.

## 6. Exact interface comparison

| Required field | Best proved nearby result | Status |
|---|---|---|
| same `P_N` for all levels | operator identities (1.1) | proved algebraically |
| `b=0,...,B_N` independent packet | binomial spectral matrix determinant one | proved; costs `B_N+1` layers |
| common complex smallness | one-direction Roy bounds only | missing |
| no per-level archimedean constraints | Fischler condition contains product jet dimension | false for ordinary interpolation |
| nonvanishing after many jets | Philippon obstruction subgroup | available only for exact vanishing |
| integral divided powers | `B_b` preserves `Z[W,W^-1]` | proved |
| favorable p-adic gain | Amice only under controlled analytic-family hypothesis | missing for arbitrary Roy coefficients |
| theta realization | Katz on modular/p-adic modular forms | no Roy-to-modular attachment |
| subcritical total return | selector and factorial indices `N^(6/5+o(1))` | compatible if smallness existed |

The arithmetic/operator half of the interface is therefore plausible and
subcritical.  The missing statement is specifically a common
archimedean-smallness transfer on the same object, not another zero estimate
or another proof that the divided powers are integral.

## 7. Minimum new theorem

A usable theorem must add information absent from all cited results:

```text
MultilevelThetaTransverseJetSupplier(N):
  input       the actual Roy lattice and selected P_N;
  operators   B_b=binom(E,b), 0<=b<=B_N, on one rational model;
  comparison  D^k B_bP_N at (log 3,3) on the literal Roy endpoint;
  smallness   max_(k,b)|D^kB_bP_N(log 3,3)|
              <=exp(-N^(27/20)+o(N^(27/20)));
  finite gain one compatible all-prime determinant/index identity;
  cost        O(N^(6/5+o(1))) including factorials and return maps;
  output      the integral selector already proved in the two-direction audit.
```

It cannot be replaced by exact-vanishing multiplicity, mod-`p` theta
iteration, or existence of unrelated Padé approximants.  No theorem with
these hypotheses and conclusion was found in the primary sources above.

## 8. Reproduction

Run

```text
python computations/check_t4_multiderivation_euler_divided_power_supplier.py
```

The checker verifies the Stirling/binomial basis changes, rectangular jet
rank, fixed-prime theta collapse, finite-difference counterexample,
factorial asymptotics on finite ranges and every exponent comparison.

