# T4 rank-two quotient-aware Taylor covering: the 1/20 entropy gap

Date: 2026-11-27

## 0. Verdict

The current Taylor-box argument cannot be upgraded, by counting alone, to
force six prescribed quotient classes or a full-rank fixed-B3 exterior.
The obstruction is sharper than the total source-volume test.

Let

```text
Lambda=P_(A,B),
I=(Y_1-c)^3 P_(A;B-3,B),
Q=Lambda/I,                                           (0.1)
```

at an actual integer exponential coordinate `c=3*2^m`.  Then

```text
rank Lambda=(A+1)^2(B+1)^2,
rank Q=3(A+1)^2(B+1).                                (0.2)
```

For coefficient radius `X=exp(Delta)`, the quotient carries entropy
`rank(Q) Delta`.  The two-variable Taylor partition has logarithmic box
count of order `V^3`.  At the active exponents,

```text
quotient entropy exponent:  2a+b+d=4,
analytic box exponent:      3u=81/20,
deficit:                    1/20.                    (0.3)
```

Thus the analytic partition has enough boxes, at exponent level, to
separate every triple-ideal quotient class before taking any collision.
All large fibres may then produce only quotient-zero differences.  The
global Taylor-box margin `11/20` remains positive, but it lives in the
ideal directions and does not pay for transverse B3 selection.

Prescribing six particular quotient classes is an inhomogeneous covering
problem, not a homogeneous pigeonhole problem.  The present theorem gives
no covering-radius bound for the image of `I`, so even the entropy inequality
opposite to (0.3) would not by itself put the six prescribed classes in one
small analytic cell.

```text
TOTAL_TAYLOR_BOX_VOLUME_MARGIN:                       POSITIVE_11_OVER_20
TRIPLE_IDEAL_QUOTIENT_ENTROPY_MARGIN:                 NEGATIVE_1_OVER_20
COUNTING_FORCES_CROSS_QUOTIENT_COLLISION:             FALSE_BY_BUDGET
PRESCRIBED_SIX_QUOTIENT_CLASSES_FROM_HOMOGENEOUS_BOX: FALSE
FINITE_LINEAR_SEPARATED_QUOTIENT_MODEL:               CONSTRUCTED
QUOTIENT_COVERING_RADIUS_BOUND:                       OPEN
PRESCRIBED_B3_SIX_VECTOR_SELECTION:                   OPEN
FIXED_B3_SAME_LABELLED_EXTERIOR_SURVIVAL:             OPEN
MULTIVARIATE_ROY_HALO_PROVIDER:                       OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. Four different entropies

Put `L=rank Lambda` and `R=rank Q`.  Ignoring harmless boundary constants,
the coefficient cube has

```text
log #source = L Delta.                                (1.1)
```

The Taylor truncation degree is `T=Theta(V)` and the number of complex
Taylor coefficients is `Theta(T^2)`.  Binning their real and imaginary
parts at precision `exp(-V)` gives

```text
log #analytic boxes = O(V^3).                        (1.2)
```

Therefore the usual homogeneous collision condition is

```text
L Delta >> V^3.                                      (1.3)
```

It has exponent margin

```text
(2a+2b+d)-3u=23/5-81/20=11/20.                      (1.4)
```

The ideal lattice has rank `L-R`.  Since `R=o(L)`, replacing `L` by `L-R`
does not alter the leading exponent in (1.3).  This explains why the triple
ideal counterspace still contains many Taylor-short differences.

Transverse selection asks a different question.  A quotient class contains
at most order `X^(L-R)` coefficient points, whereas the whole cube contains
order `X^L`.  To force one analytic box to contain points from more than one
quotient class by the crude maximum-fibre count, one needs

```text
X^L/#boxes > X^(L-R),
equivalently R Delta > log #boxes.                   (1.5)
```

Here

```text
R=N^(2a+b+o(1)),
R Delta=N^(2a+b+d+o(1))=N^(4+o(1)),
V^3=N^(3u+o(1))=N^(81/20+o(1)).                     (1.6)
```

So (1.5) fails by exponent `1/20`.  This is not the global `11/20` margin
being numerically exhausted; rather, the global entropy is concentrated in
directions invisible to the fixed B3 quotient.

For six merely affine-independent quotient differences, the same elementary
count would replace `R` by `R-5`, which has the same exponent and hence the
same failure.  Moreover, six independent classes in the large quotient
`Q` need not have independent B3 images: they may lie in the kernel of the
rank-six B3 map.  Dimension alone would have to control the position of the
quotient span, not only its dimension.

## 2. Exact finite separated-quotient model

The entropy failure admits a literal finite linear model.  Let

```text
Lambda=Z^L,       I={x:x_1=...=x_R=0},
Q=Z^R,           C_X={0,...,X}^L.                   (2.1)
```

Use the additive bin label

```text
b(x)=(x_1,...,x_R).                                  (2.2)
```

There are exactly `(X+1)^R` bins.  Each bin contains exactly
`(X+1)^(L-R)` points, but every difference inside it belongs to `I` and has
zero quotient.  The quotient projection has full rank `R`; the loss is
entirely caused by the position of the occupied fibres.

For example, with `(X,L,R)=(1,12,6)`, there are

```text
2^12 source points, 2^6 bins, 2^6 points per bin.     (2.3)
```

Every bin supplies six independent short differences, yet the first six
coordinate reads of all those differences vanish.  Six prescribed quotient
classes occupy six distinct bins and no homogeneous collision joins them.

This model does not claim that the actual analytic Taylor map equals (2.2).
It proves the exact logical boundary: source count, box count, linearity,
large fibres, and full quotient rank do not imply a transverse collision.
When the analytic box budget is at least the quotient entropy, these data
are consistent with complete quotient separation.

## 3. Why fixed classes require covering, not collision

Choose quotient representatives `r_0,...,r_6` such that

```text
pr_B3(r_j-r_0), 1<=j<=6,                             (3.1)
```

form a basis of the six B3 coordinates.  The desired construction must find

```text
x_j in r_j+I
```

whose full Taylor images all lie within `exp(-V)` of zero, or within one
common cell so that the differences are short.  Writing `A` for the
truncated Taylor map, this asks whether the six translates

```text
-A(r_j)+A(I cap coefficient_box)                     (3.2)
```

hit the small target cell.

Pigeonholing points inside one translate only produces

```text
A(x-x') small,       x-x' in I,                      (3.3)
```

which returns to the B3 kernel.  Large cardinality of every affine class
does not imply that (3.2) covers a prescribed target because a single cell
may have unbounded multiplicity.  What is needed is a covering-radius or
inhomogeneous transference estimate for the lattice `A(I)`, with coefficient
radius and all conjugate/denominator costs controlled.

The current Taylor-box theorem supplies many successive minima below one
only in `L-O(N^(61/20+o(1)))` directions.  It gives no bound for the missing
directions and hence no covering radius for (3.2).  Injectivity of the full
multinode sampling map also supplies no quantitative covering estimate.

## 4. Exact threshold and possible repairs

The first necessary entropy reversal for a quotient-balanced fibre argument
is

```text
2a+b+d > 3u.                                         (4.1)
```

The current tuple gives `4<81/20`.  Reaching (4.1) requires an exponent
improvement strictly larger than `1/20` in the quotient entropy or an equal
reduction in the analytic box entropy.  Possible sources would be:

1. a Taylor partition using fewer than `Theta(V^2)` effective complex
   coefficients because of a proved low-rank analytic recurrence;
2. an additional coefficient direction visible to B3, increasing `R` at
   no comparable height cost;
3. a quantitative covering theorem for the actual exponential collocation
   lattice, which could bypass raw class counting.

Even (4.1) would only force some cross-class or six-direction collision in
the crude model.  To obtain the six **prescribed** B3 classes one must still
prove the inhomogeneous covering statement (3.2), and to turn it into the
final provider one must own the primitive minor and determinant-line return.

## 5. Reproduction

Run:

```powershell
python computations/check_t4_r2_quotient_aware_taylor_covering_budget_nogo.py
```

The checker verifies the exact exponent margins, the ambient/ideal/quotient
rank formulas, the maximum-fibre inequality, and the finite additive bin
model including six independent within-bin differences with identically
zero quotient read.
