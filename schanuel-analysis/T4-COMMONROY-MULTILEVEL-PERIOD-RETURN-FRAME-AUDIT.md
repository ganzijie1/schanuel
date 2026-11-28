# T4 CommonRoy multilevel period-return frame audit

Date: 2026-11-27

## 0. Verdict

Put

```text
K=ker_Z((D^hP)(0,1))_(0<=h<T),
R_c(P)=P(Z,c),
L_c=R_c(K) subset P_0=Z[Z]_(<=A),
q=A+1.
```

The lattices `L_(3^n)` do share the rational coefficient space
`P_0 tensor Q`, so passing from rank-one top-Smith characters to a
high-rank terminal object is meaningful.  It does **not**, however, produce
an RH theta tower for free.

There are three different constructions, and none currently instantiates
`CommonRoyThetaTowerFrame`.

1. In the natural common target `P_0`, the maps `L_c -> P_0` are integral
   inclusions of index `[P_0:L_c]`.  With Arakelov degree
   `deg(L)=-log covol(L)`, this index has the loss sign

   ```text
   deg(L_c)=deg(P_0)-log[P_0:L_c].                    (0.1)
   ```

2. Smith/HNF normalization enlarges `L_c` back to `P_0`.  Its determinant
   is exactly `[P_0:L_c]^(-1)`.  Thus the entire finite index is the
   transition denominator used to make that level primitive; it is not a
   second, retained stage gain in the common target.
3. Keeping all levels in a direct-sum target avoids choosing one cyclic
   quotient, but the diagonal image of the same `K` is generally not the
   direct sum of the `L_c`.  Saturating that diagonal image leaves one
   global index, not the product of the separately computed level indices.
   Full interpolation between `B+1` geometric levels has a Vandermonde
   determinant of logarithmic size `Theta(q B^3)`, rather than an RH-style
   linear transition budget.

Exact Gram calculations also show that the canonical Smith-normalized maps
at `c=3,9,81` are not automatically a tight frame, even in the smallest
nontrivial example.  This disproves the literal/natural frame construction;
it does not prove that no differently metrized nearly-tight frame can ever
be built.

```text
COMMON RATIONAL COEFFICIENT SPACE:                    TRUE
NATURAL RETURN LATTICES FORM AN INCLUSION TOWER:      FALSE
SMITH NORMALIZATION RETAINS ITS INDEX AS EXTRA GAIN:  FALSE
SEPARATE LEVEL INDICES MULTIPLY ON THE DIAGONAL IMAGE: FALSE
CANONICAL NORMALIZED MAPS ARE AUTOMATICALLY TIGHT:    FALSE
COMMONROY_THETA_TOWER_FRAME:                          NOT_CONSTRUCTED
SCHANUEL_PROVED:                                      FALSE
```

## 1. The sign in the natural common target

For `c != 1`, the exact return formula gives

```text
D_c=[P_0:L_c]
   =|c-1|^T Delta(A,B-1,T)/Delta(A,B,T).              (1.1)
```

Fix the coefficient Euclidean metric on `P_0`.  Since
`covol(L_c)=D_c covol(P_0)`, equation (0.1) follows immediately.  Hence the
bare inclusion `L_c -> P_0` cannot be credited with `+log D_c`; it has the
opposite slope difference.

This is compatible with the RH method, not a contradiction to it.  RH
first proves divisibility and then explicitly enlarges a source lattice by
the inverse prime powers.  Here the analogous enlargement is exactly

```text
L_c subset P_0,   [P_0:L_c]=D_c.                     (1.2)
```

After the enlargement the finite lattices on both sides are the same
`P_0`.  To obtain a strict inequality one would still need an independently
controlled archimedean metric and a nearly-tight family.  Formula (1.1)
alone supplies neither.

More generally, for two full lattices `L,M subset P_0`,

```text
[P_0:L intersect M] [P_0:L+M]
  =[P_0:L][P_0:M].                                   (1.3)
```

Thus moving to the common intersection charges the missing colength, while
moving to the common sum reduces each individual index.  The product does
not become an unowned bonus merely by renaming an intersection or sum as the
terminal period lattice.

## 2. Smith normalization pays exactly the finite index

Let `H_c` be any integral column basis of `L_c`.  Then

```text
det H_c=+-D_c,
S_c=H_c^(-1) R_c : K -> P_0                           (2.1)
```

is integral and surjective.  On determinant lines,

```text
det(H_c^(-1))=+-D_c^(-1).                            (2.2)
```

So `S_c` is a valid primitive level map, but the operation that makes it
primitive has consumed the full return index.  Counting both `D_c` from
`R_c(K)` and the normalized map `S_c` as positive contributions would count
the same finite factor twice.

There is no compatible nesting that avoids these separate normalizations.
At `(A,B,T)=(3,6,6)`, exact HNF bases satisfy

```text
(H_3^(-1)H_9)_(4,1)=67/2,
(H_9^(-1)H_81)_(2,1)=-115/8.                        (2.3)
```

Hence neither `L_9 subset L_3` nor `L_81 subset L_9`.  Divisibility
`2 | 8 | 80` of the scalars `3^n-1` does not create an inclusion tower of
the full return lattices.

## 3. Direct sum is not a product of independent images

For levels `C={c_1,...,c_m}`, define

```text
Phi_C:K -> P_0^m,   P |-> (R_(c_1)P,...,R_(c_m)P).   (3.1)
```

Its image has rank at most `rank K`, whereas the direct sum
`L_(c_1) direct-sum ... direct-sum L_(c_m)` has rank `mq`.  Even when these
ranks permit equality, equality of the lattices requires independent
preimages at all levels and does not follow from surjectivity of every
coordinate projection.  The once-paid finite object is

```text
[Sat(Phi_C(K)):Phi_C(K)],                             (3.2)
```

not `product_c [P_0:L_c]`.

If all `B+1` levels are used before imposing the origin equations, the
evaluation map on the ambient coefficient lattice is

```text
V_C tensor I_q,
det(V_C tensor I_q)=product_(r<s)(c_s-c_r)^q.         (3.3)
```

For `c_s=3^s`,

```text
sum_(r<s) log(3^s-3^r)
 =log(3) L(L+1)(L-1)/3+O(L),                         (3.4)
```

where `L=B+1`.  Therefore the full comparison height is
`Theta(qL^3)`.  This is a genuine cross-level transition determinant and
must be charged once.  It is superlinear in tower length, unlike the
linear-cost integral structure that is decisive in the RH theta tower.

Using only `O(log N)` levels keeps (3.4) below some current main powers, but
then no existing theorem shows that the actual Roy short space is observed.
Using many levels improves rank coverage while activating the large
interpolation cost.  The present audit does not claim an optimization
no-go; it records the missing simultaneous rank/height theorem.

## 4. Exact canonical Gram test

Take `(A,B,T)=(2,2,5)`, give the ambient coefficient lattice its standard
Euclidean metric, and let the rows of `K_0` be a saturated basis of `K`.
For the canonical column-HNF basis `H_c`, put

```text
S_c=H_c^(-1)R_c,
F_c=S_c (K_0 K_0^t)^(-1) S_c^t.                     (4.1)
```

This definition is invariant under changing the basis of `K`.  Exact
calculation gives

```text
det F_3  =2137/363132,
det F_9  =15823/363132,
det F_81 =1196551/363132.                            (4.2)
```

The five traceless coordinates of `F_3,F_9,F_81` form a `5 x 3` matrix of
rank `3`.  Consequently

```text
lambda_3 F_3+lambda_9 F_9+lambda_81 F_81=lambda I
```

has no solution with nonzero level weights, even before requiring positive
weights.  With equal weights, the numerical condition number is greater
than `2500`.  Thus the canonical Smith-normalized family is not an exact or
automatically near-tight frame.

This small calculation has a deliberately limited conclusion.  A different
common metric, additional maps, or level-dependent correspondences could
improve a frame.  Such choices would have to preserve the coefficient and
relation labels and include their finite and archimedean transition heights.
No current artifact proves those requirements.

## 5. Relation to the RH theta tower

The RH tower keeps distinct integral stages, proves nondegeneracy before
counting gain, and sends rescaled sources into one terminal period lattice.
Its global argument uses a quantitative nearly-tight frame and charges all
projection, colength and Gram terms.

The periodic-return construction currently has only:

- actual full-rank level images `L_c`;
- exact individual indices `D_c`;
- primitive normalized maps `S_c` after spending `D_c`;
- a common rational coefficient space.

It lacks:

- compatible integral stages or a once-paid diagonal-image index theorem;
- a common labelled metric for which the normalized maps are nearly tight;
- a source-slope lower bound that retains a strict gain after normalization;
- a nonzero exterior class from the actual Roy short space seen by that
  same frame;
- a terminal product-formula upper bound on the same period lattice.

Accordingly the right live provider remains `CommonRoyThetaTowerFrame`, but
its output cannot be inferred from the factors `|3^n-1|^T`.  A successful
provider must prove one global slope inequality on (3.2), with (2.2), (3.3)
and the Gram defect charged exactly once.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_commonroy_multilevel_period_return_frame.py
```

The checker verifies the exact natural-target sign, normalization
determinants, non-nesting transitions, the direct-sum rank obstruction,
the geometric Vandermonde formula, and the canonical Gram counterexample.

