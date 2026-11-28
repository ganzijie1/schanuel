# Growing r-node common-source Kummer terminal audit

Date: 2026-11-27

## 1. Verdict

For distinct algebraic or integer nodes `c_1,...,c_r`, let

```text
O_c=[Z -> G_m^r],          1 |-> (c_1,...,c_r).       (1.1)
```

This is a uniform rank-`r+1` mixed period object with one common source and
`r` labelled logarithm extensions.  It scales perfectly well as a **period
host**.  It does not scale as an RH-style high-rank theta-multiplicity
terminal.

The literal realization has weight ranks

```text
(rank Gr_0,rank Gr_-2)=(1,r),                         (1.2)
```

while its Cartier dual has `(r,1)`.  For every `r>1`, a self-polarization
isogeny is impossible.  The defect grows by `r-1`.

Its covariant Frobenius and Verschiebung have exact Smith forms

```text
SNF(F)=(1,p,...,p)          with r copies of p,
SNF(V)=(1,...,1,p)          with r copies of 1,
FV=pI_(r+1).                                         (1.3)
```

Taking `Lambda^r` produces an `(r+1)`-dimensional object:

```text
SNF(Lambda^r F)=((p^(r-1))^r,p^r),
SNF(Lambda^r V)=(1,p^r entries),
(Lambda^r F)(Lambda^r V)=p^r I_(r+1).                (1.4)
```

There are `r` mixed common-source exterior directions, but the Kummer labels
occur only in their extension by the additional all-toric determinant line.
Quotienting that line to obtain a rank-`r` consumer deletes all `log(c_i)`
data.  Retaining the labels requires the full rank `r+1` exterior envelope,
whose F/V return cancels every apparent `p` gain.

The smallest rank-balanced Gamma/polarization envelope is

```text
E_c=[Z^r -> G_m^r],       e_i |-> c_i in coordinate i. (1.5)
```

It adds `r-1` pure weight-zero source lines.  The quotient of the natural
inclusion `O_c -> E_c` is `Q(0)^(r-1)`, so (1.5) is not isogenous to (1.1)
and no longer has a unique common Roy source.

For distinct integer nodes, the evaluation/Vandermonde return has determinant

```text
Delta(c)=product_(i<j)(c_j-c_i).                     (1.6)
```

Its smallest possible absolute value among `r` distinct integers is

```text
|Delta| >= product_(k=1)^(r-1) k!,                   (1.7)
```

with equality for consecutive nodes.  Thus

```text
log |Delta| >= (1/2)r^2 log r-(3/4)r^2+O(r log r).   (1.8)
```

Every prime `p<r` divides `Delta` by the pigeonhole principle.  Avoiding a
common origin-collision prime through

```text
gcd_i(c_i-1)=1                                       (1.9)
```

does not avoid these pairwise node collisions.  For the first natural Roy
grid triple `{2,3,6}`, condition (1.9) holds but `Delta=12`.

Hence increasing `r` preserves the common source and all periods only in the
full mixed object, while every attempt to produce an integral rank-`r`
consumer either drops the Kummer labels, adds `r-1` artificial sources, or
pays the full Vandermonde and F/V return.  The corrected multiplicity gain is
zero.

```text
COMMON_SOURCE_COUNT: ONE FOR ALL r
LOGARITHM_LABEL_COUNT: r
REALIZATION_RANK: r+1
PERIOD_DETERMINANT: (2*pi*i)^r
WEIGHT_RANKS: (1,r)
SELF_POLARIZATION_FOR_r_GREATER_1: IMPOSSIBLE
FROBENIUS_SMITH: (1,p^r_ENTRIES)
VERSCHIEBUNG_SMITH: (1^r_ENTRIES,p)
RANK_r_MIXED_EXTERIOR_BLOCK: EXISTS BUT LABEL-BLIND AFTER QUOTIENT
MINIMAL_LABEL_PRESERVING_EXTERIOR_RANK: r+1
LAMBDA_r_CORRECTED_GAIN: ZERO
RANK_BALANCED_ENVELOPE_EXTRA_SOURCES: r-1
INTEGER_VANDERMONDE_MINIMUM: PRODUCT_OF_FACTORIALS
COMMON_ORIGIN_PRIMES: p DIVIDES gcd_i(c_i-1)
ORIGIN_ADMISSIBILITY_IMPLIES_UNIT_VANDERMONDE: FALSE
GROWING_r_NET_THETA_GAIN: ZERO
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not read, cited, mined, or used.

## 2. Hodge and period matrix

Choose the source basis `e_0`, toric bases `t_1,...,t_r`, logarithm paths
`ell_i=log(c_i)`, and put `tau=2*pi*i`.  Up to transpose and path-sign
conventions, the comparison matrix is

```text
P_c=[1  ell_1 ... ell_r]
    [0                  ]
    [:      tau I_r     ].                            (2.1)
```

Therefore

```text
det(P_c)=tau^r.                                       (2.2)
```

The `r` logarithms form one extension row.  They are not `r` independent
source objects.  A path change adds an integral multiple of `tau` to the
corresponding entry without changing the algebraic point.

This is exactly the toric 1-motive weight structure defined by Deligne in
[Theorie de Hodge III](https://www.numdam.org/item/10.1007/BF02685881.pdf):
one lattice grade, a toric grade, Cartier duality, and the Poincare
biextension.  The perfect pairing is between `O_c` and `O_c^vee`; it is not a
positive self-pairing of `O_c` when `r>1`.

## 3. Minimal chain and Gamma envelopes

There are three distinct envelopes that must not be conflated.

### 3.1 Literal common-source realization

The smallest object preserving all labels is the rank-`r+1` extension

```text
0 -> Z(1)^r -> T(O_c) -> Z(0) -> 0.                  (3.1)
```

Its extension vector is `(ell_1,...,ell_r)`.  Every chain construction that
factors the top through the literal source `Z(0)` has source rank at most one.
It cannot receive `r` independent Gamma top generators without applying a
tensor/exterior operation or adding source lines.

### 3.2 Exterior envelope

In `Lambda^r T(O_c)`, define

```text
m_i=e_0 wedge t_1 wedge ... omit t_i ... wedge t_r,
d=t_1 wedge ... wedge t_r.                            (3.2)
```

The `m_i` give `r` mixed common-source directions and `d` is one all-toric
determinant direction.  The compound period matrix has block form

```text
Lambda^r P_c = [tau^(r-1) I_r   tau^(r-1) signed(ell_i)]
               [0               tau^r                    ]. (3.3)
```

Thus the mixed rank-`r` block is stable and pure.  Every logarithm occurs in
the off-diagonal column from `d`.  The quotient by `Zd` has comparison
`tau^(r-1)I_r` and is completely independent of the `c_i` and their paths.

Consequently the minimal exterior Gamma envelope preserving the labels is
the full rank `r+1` object in (3.3), not the rank-`r` mixed quotient.

### 3.3 Rank-balanced diagonal envelope

To obtain `r` literal source lines, one can use (1.5).  The lattice map

```text
Z -> Z^r,             1 |-> (1,...,1)                (3.4)
```

is primitive and has free cokernel `Z^(r-1)`.  With the identity on the
torus it gives

```text
0 -> O_c -> E_c -> Q(0)^(r-1) -> 0.                  (3.5)
```

This is the minimal rank-balanced envelope, but it changes the motive by an
infinite-index rank defect rather than a finite isogeny.  Its `r` source
directions describe independent Kummer summands, not one common Roy source.

Using `O_c direct-sum O_c^vee` instead retains the literal motive and gives a
perfect hyperbolic pairing, but doubles the realization and introduces dual
labels.  Projection back to `O_c` remains a charged return and supplies no
rank-`r` gain.

## 4. Crystalline F/V ledger

At a good prime, and on the graded part of the log-crystalline realization at
a bad prime, choose an integral weight-compatible basis.  The linearized
covariant operators have the form

```text
F=[1  a_1 ... a_r],          V=[p -a_1 ... -a_r],
  [0                 ]         [0                 ]
  [:      p I_r      ]         [:       I_r       ]. (4.1)
```

Then `FV=VF=pI_(r+1)`.  The unit top-left entry, the minors, and determinant
give (1.3) for every integral extension row `(a_i)`.

On `Lambda^r`, (4.1) becomes the Frobenius analogue of (3.3):

```text
Lambda^r F=[p^(r-1) I_r   p^(r-1) signed(a_i)]
            [0             p^r                    ], (4.2)
```

while `Lambda^r V` has Smith `(1,p,...,p)`.  This proves (1.4).  In
determinants,

```text
det(Lambda^r F)=p^(r^2),
det(Lambda^r V)=p^r,
det(p^r I_(r+1))=p^(r(r+1)).                         (4.3)
```

The ledgers balance exactly.  The factor `p^(r-1)` on each mixed direction
is not a new post-Smith diagonal: it is the product of `r-1` of the original
toric slopes.  Counting it after already counting (1.3) repeats the same
Frobenius factors.

Andreatta--Barbieri-Viale construct the crystalline realization and its de
Rham comparison in
[Crystalline realizations of 1-motives](https://arxiv.org/abs/math/0302161).
At bad primes, Raynaud's monodromy is the single column

```text
mu_p(1)=(v_p(c_1),...,v_p(c_r)),                     (4.4)
```

so its rank remains at most one no matter how large `r` becomes.  More nodes
do not create more common-source monodromy directions.

## 5. Polarization rank obstruction

Cartier duality exchanges the source lattice with the torus character
lattice.  Hence

```text
O_c:       (1,r),
O_c^vee:   (r,1).                                     (5.1)
```

A polarization isogeny must induce finite-cokernel maps on pure graded
lattices.  Such maps preserve rank, so it exists only when `r=1`.  For
`r>1`, any positive self-Gram must come from an enlargement such as (3.5), a
hyperbolic double, or an externally chosen metric.  Its `r-1` added directions,
determinant, comparison norm, and return cannot be omitted.

Thus increasing `r` worsens rather than repairs the polarization mismatch.

## 6. Integral r-node evaluation and resultant

On the polynomial grade basis `(1,x,...,x^(r-1))`, evaluation at the nodes is

```text
C_c=(c_i^j)_(1<=i<=r,0<=j<r).                        (6.1)
```

Its determinant is (1.6).  Therefore:

```text
rank C_c=r over Q <=> the nodes are distinct;
product of the Smith factors=|Delta(c)|;
return from node values to coefficients has total lattice index |Delta(c)|.
```

For ordered distinct integers, `c_j-c_i>=j-i`.  Hence

```text
|Delta(c)|
 >= product_(i<j)(j-i)
 = product_(k=1)^(r-1) k!,                            (6.2)
```

with equality for consecutive nodes.  Formula (1.8) is the standard
elementary asymptotic of the sum of `log(k!)`.

There is also a primewise obstruction.  If `p<r`, two of the `r` nodes have
the same residue modulo `p`, so

```text
p divides Delta(c).                                  (6.3)
```

Thus a growing integer-node consumer necessarily accumulates every small
prime.  Newton or divided-power coordinates may redistribute these factors,
but comparison back to the ordinary grade lattice owns the same total index.

## 7. Origin filtering versus Vandermonde filtering

For the existing origin filtration, the common forced primes are exactly

```text
p divides g_c,       g_c=gcd_i(c_i-1).                (7.1)
```

This tests whether **all** nodes collide with the origin node `1` modulo
`p`.  Vandermonde singularity instead tests whether **some pair** of nodes
collides modulo `p`.  These are different conditions:

```text
origin collision:       c_i=1 mod p for every i;
Vandermonde collision:  c_i=c_j mod p for some i!=j. (7.2)
```

Adding nodes often makes `g_c=1`, thereby removing every universally forced
origin prime.  It simultaneously makes pairwise collisions more likely.

Examples:

```text
nodes {3,6}:       g_c=1,        |Delta|=3;
nodes {2,3,6}:     g_c=1,        |Delta|=12;
nodes {3,9,27}:    g_c=2,        origin prime 2 remains.
```

Therefore the existing multinode origin audit is genuinely useful for local
admissibility, but it cannot be promoted to a unit-resultant or cheap-return
theorem.

## 8. Height lower bounds

For distinct positive integer nodes greater than one, the largest node is at
least `r+1`.  Hence the matrix (6.1) contains an entry at least

```text
(r+1)^(r-1),
```

so its logarithmic entry height is at least

```text
(r-1) log(r+1).                                      (8.1)
```

For the Roy grid `c=2^m3^n`, the nodes are sparser.  If every chosen node has
`log c<=H`, then the number of possible exponent pairs is at most

```text
(H/log 2+1)(H/log 3+1).                              (8.2)
```

Thus `r` distinct grid nodes require

```text
H >= (-(log2+log3)
      +sqrt((log2+log3)^2+4 log2 log3 (r-1)))/2
  =sqrt(r log2 log3)+O(1).                            (8.3)
```

The largest degree-`r-1` evaluation entry consequently has logarithmic
height at least

```text
(r-1)H = Omega(r^(3/2)).                              (8.4)
```

This is separate from, and weaker than for large `r`, the determinant cost
(1.8).  Both must be included in a return theorem.  The fixed pair `{3,6}`
has constant height, but a genuinely growing node set does not.

## 9. Difference from a diagonal Schanuel tuple

The object

```text
[Z^n -> G_m^n],       e_i |-> a_i in coordinate i    (9.1)
```

has `n` independent source generators and weight ranks `(n,n)`.  It may
admit rank-balanced self-dual constructions.  It is not the same type as
the common-source motive (1.1), whose ranks are `(1,r)`.

The natural map from the common-source motive to (9.1) uses the diagonal
lattice inclusion and has free cokernel `Z^(r-1)`.  It is not an isogeny.
Consequently a theta construction for (9.1) cannot be applied to (1.1)
without proving a return across those extra pure weight-zero directions.

In the convention used by the existing Schanuel one-motive audit, a tuple of
exponentials is encoded by the single torus point `[Z->G_m^n]`.  If one
instead elects to use (9.1), that is an independent-source diagonal envelope,
not a harmless alternate basis for the same motive.

## 10. Earliest scalable and non-scalable conclusions

The following parts scale uniformly with `r`:

```text
the common-source period matrix (2.1);
the F/V formulas (4.1);
the full exterior formulas (3.3) and (4.2);
the monodromy column (4.4);
the origin-prime criterion (7.1).
```

The following do not scale into a net theta amplifier:

```text
self-polarization: rank defect r-1;
rank-r label preservation: needs the (r+1)-st determinant line;
Frobenius exterior gain: exactly canceled by V/return;
integral interpolation: superfactorial Vandermonde index;
small-prime support: every p<r enters Delta;
Roy-grid height: at least Omega(r^(3/2)) at matrix level.
```

Thus `O_c` is a valid growing high-rank **period lattice candidate**, but not
a growing high-rank **multiplicity consumer**.  The earliest possible future
repair would need a non-Vandermonde, label-preserving rank-`r+1` chain that
uses the determinant extension line without inverting it, together with a
non-self-polarized metric/duality theorem and a return whose gain exceeds the
F/V and determinant costs.  No current Kummer, crystalline, or Gamma result
provides that theorem.

## 11. Reproduction

Run

```text
python computations/check_t4_growing_rnode_common_source_kummer.py
```

The checker verifies:

```text
period determinants and weight/polarization ranks for r<=6;
F/V and Lambda^r Smith forms with integral extension entries;
the location of every logarithm in the extra determinant-line column;
the exact consecutive-node Vandermonde minimum;
small-prime divisibility for p<r;
the origin gcd examples and the Roy triple Delta=12;
the Roy-grid height-counting lower bound;
the primitive diagonal inclusion and its r-1 source cokernel.
```

