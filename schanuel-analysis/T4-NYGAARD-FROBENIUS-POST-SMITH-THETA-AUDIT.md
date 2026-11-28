# Nygaard--Frobenius candidate for a post-Smith theta diagonal

Date: 2026-11-27

## 1. Verdict

Nygaard-filtered prismatic cohomology supplies a genuinely arithmetic model
for the unequal two-grade diagonal sought at the `q=1` Gamma endpoint.  For
a bounded prism `(A,I)` and a smooth p-adic formal scheme, Bhatt--Scholze
define

```text
Fil_N^i Delta^(1)={x : phi(x) in I^i Delta}.            (1.1)
```

Thus raw Frobenius on weights zero and one has the schematic integral form

```text
Theta_Nyg=diag(u_0,I u_1),                              (1.2)
```

with units `u_i`.  In the crystalline prism `I=(p)`, its relative Smith form
is `(1,p)`.  Unlike the free scalar `pI_2` in the label-filtered Gamma
classification, the unequal divisibility is forced by the filtration and
Frobenius.

This does not yet provide simulated multiplicity for the Roy/Gamma object.
There are two exact alternatives:

1. return through divided Frobenius `phi_1=phi/p` on the weight-one piece;
   then the factor `p` is a return denominator and the corrected gain is zero;
2. retain raw Frobenius and its `(1,p)` diagonal; then one needs a geometric
   prismatic realization of the same Roy-selected auxiliary polynomial,
   Gamma grades, two-node analytic rows and T2 consumer, plus a product-
   formula return which never divides the factor back out.

No current construction supplies the second alternative.  The Gamma cone is
a finite free mapping cone over `Z`, not the prismatic cohomology of a smooth
p-adic formal scheme, and no comparison identifies its production grades
with Nygaard graded pieces.  Consequently Nygaard theory identifies the
right kind of arithmetic theta provider but not its required bridge.

```text
NYGAARD_RAW_TWO_WEIGHT_SMITH_AT_I_EQUALS_P: (1,p)
UNEQUAL_DIAGONAL_ARITHMETICALLY_FORCED: TRUE_IN_PRISMATIC_OBJECT
DIVIDED_FROBENIUS_RETURN_COST: p
NET_GAIN_WITH_DIVIDED_FROBENIUS_RETURN: 0
ROY_GAMMA_PRISMATIC_REALIZATION: NOT_CONSTRUCTED
GAMMA_GRADES_EQUAL_NYGAARD_GRADES: NOT_PROVED
TWO_NODE_ROWS_FROM_ONE_PRISMATIC_OBJECT: NOT_PROVED
NYGAARD_AS_CURRENT_SCHANUEL_THETA_PROVIDER: CONDITIONAL_BRIDGE_MISSING
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

## 2. Primary-source theorem used

The input is Theorem 1.16 of Bhatt--Scholze, *Prisms and Prismatic
Cohomology* ([arXiv:1905.08229](https://arxiv.org/abs/1905.08229)).  It
constructs the Nygaard filtration on the Frobenius twist, identifies its
graded pieces, and factors Frobenius through `L eta_I`; the refined
Frobenius is an isomorphism onto that decalage.  The defining condition
(1.1) is therefore part of the integral cohomology theory, not an arbitrary
choice of a matrix.

The broader integral comparison context is Bhatt--Morrow--Scholze,
*Integral p-adic Hodge theory*
([arXiv:1602.03148](https://arxiv.org/abs/1602.03148)).  Recent `r`-Nygaard
work glues several Nygaard charts, but does not remove the need to realize
the Roy/Gamma endpoint geometrically; see Andriopoulos,
*TR and the r-Nygaard filtered prismatic cohomology*
([arXiv:2412.00914](https://arxiv.org/abs/2412.00914)).

Cartier/Hasse operator identities in positive characteristic similarly give
canonical arithmetic operators, but they act after reduction and do not by
themselves lift the complex Roy-small endpoint; see Jeong,
*Cartier operators on fields of positive characteristic p*
([arXiv:1509.01650](https://arxiv.org/abs/1509.01650)).

## 3. Exact two-weight ledger

Let `L_0,L_1` be saturated rank-one lattices representing weights zero and
one, and suppose `I=(p)`.  In bases compatible with the Nygaard condition,
raw Frobenius has

```text
F_raw = diag(u_0,p u_1),       u_0,u_1 in Z_p^x.        (3.1)
```

Unit changes remove `u_0,u_1`, leaving Smith `(1,p)`.  Hence this is exactly
the unequal diagonal ruled out for the existing label-filtered Gamma maps.
It is not ruled out in a new prismatic object because Frobenius is
semilinear and the two lattices are defined by different Nygaard weights.

The divided map on weight one is

```text
F_div = diag(u_0,u_1).                                  (3.2)
```

Returning by (3.2) charges `v_p(p)=1`, exactly the raw determinant valuation
of (3.1).  Iterating `H` times gives raw valuation `H` and return cost `H`.
Thus Nygaard divisibility is genuine arithmetic structure, but divided
Frobenius alone has no net product-formula gain.

The only potentially useful branch retains (3.1) as the theta operator and
returns through a different primitive analytic consumer.  That consumer
must be the same object as the selected Roy polynomial and may not use
`F_div` later in the chain.

## 4. Required bridge

A sufficient new record is:

```text
RoyGammaPrismaticTheta(N,p):
  prism                 a bounded prism with I=(p) or controlled I;
  geometric_object      one smooth/proper-enough p-adic formal object;
  gamma_comparison      a primitive based comparison from the q=1 Gamma
                        grades and top channels to two Nygaard grades;
  selected_vector       the same Waldschmidt/Roy auxiliary polynomial;
  analytic_rows         the node 3 and node 6 rows on that same object;
  raw_frobenius         relative Smith (1,p) after carrier saturation;
  primitive_return      rank two and not the divided-Frobenius inverse;
  t2_weighted_map       one fixed-B_* rank-two positive consumer;
  owner_ledger          all I-, comparison-, resultant- and metric costs
                        charged exactly once;
  net_inequality        positive after all finite and archimedean costs.
```

The first four fields are not consequences of general prismatic comparison
theorems.  In particular, a formal exponential-polynomial jet complex does
not automatically arise as cohomology of a smooth formal scheme, and a
rank-two lattice with the same Smith form is not a comparison map.

## 5. Reproduction

Run:

```text
python computations/check_t4_nygaard_frobenius_post_smith_theta.py
```

The checker verifies the exact Smith and once-paid valuation model.  It does
not assert the missing geometric realization.  The excluded Masullo
manuscript is not used, cited or mined.
