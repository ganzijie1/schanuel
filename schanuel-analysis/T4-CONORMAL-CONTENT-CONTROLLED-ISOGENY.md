# Conormal content controlled isogeny for all labelled windows

Date: 2026-11-26

## 1. Result

Suppose a raw T2 endpoint has one target column `phi_lambda` for every label
`lambda`, and the corresponding evaluated conormal block has the rank-one
labelwise form

```text
P_actual[:,(lambda,i)]=c_(lambda,i) phi_lambda,
1<=i<=r_lambda.                                      (1.1)
```

Assume every coefficient row `c_lambda` is nonzero.  Stabilize the raw T2
source by `r_lambda-1` zero directions for label `lambda`, with its active
coordinate first.  Then there is an explicit block-diagonal integral map

```text
S=direct-sum_lambda U_lambda                         (1.2)
```

such that

```text
P_T2,stab S=P_actual.                                (1.3)
```

Writing

```text
g_lambda=content(c_lambda),
w_lambda=c_lambda/g_lambda,
H_lambda=max(1,||w_lambda||_infinity),               (1.4)
```

the blocks may be chosen with

```text
first row U_lambda=c_lambda,
|det U_lambda|=g_lambda,
denominator(U_lambda^(-1))=g_lambda,                 (1.5)
||U_lambda||_1
 <=g_lambda(2H_lambda)^(r_lambda-1),
||U_lambda^(-1)||_1
 <=(2H_lambda)^(r_lambda-1).                         (1.6)
```

For a finite label family, put

```text
G=lcm_lambda(g_lambda).                              (1.7)
```

Then `G S^(-1)` is integral.  The determinant
`product_lambda g_lambda` is only the transverse full-source index.  It must
not be inserted into the rank-one product-formula charge.  If the raw and
actual primitive constant image ideals are respectively

```text
a_T2 Z E,              a_actual Z E,                (1.8)
```

then

```text
iota=a_actual/a_T2 is an integer and iota divides G. (1.9)
```

The induced map of rank-one certificate lattices has index `iota`, not
`product_lambda g_lambda`.

For a common target basis the target map is `T=I`, so every target evaluation
row is automatically compatible:

```text
lambda P_actual=lambda P_T2,stab S.                 (1.10)
```

The theorem applies simultaneously to every label in an all-window family;
the number of labels does not multiply the operator norm.  The genuine
additional hypotheses needed asymptotically are isolated in Section 8.

## 2. Primitive-row completion

Let `c in Z^r` be nonzero, `g=content(c)`, and `w=c/g`.  The row `w` is
primitive.  Construct a unimodular column matrix `Q` by the following
successive Bezout reductions.

First move a nonzero coordinate of `w` to position zero and change its sign
if necessary.  Suppose the current first and `i`-th entries are `a,b`, and
choose `x,y` with

```text
xa+yb=d=gcd(a,b)>0.                                  (2.1)
```

On coordinates `(0,i)` multiply by

```text
T_i=[x   -b/d; y   a/d],       det(T_i)=1.           (2.2)
```

Then `(a,b)T_i=(d,0)`.  After at most `r-1` steps,

```text
wQ=e_0.                                              (2.3)
```

Set

```text
W=Q^(-1),
U=diag(g,1,...,1)W.                                  (2.4)
```

Equation (2.3) says that the first row of `W` is `w`; hence the first row of
`U` is `c`.  Also

```text
det(W)=+-1,             |det(U)|=g.                  (2.5)
```

Finally,

```text
U^(-1)=Q diag(1/g,1,...,1).                          (2.6)
```

The first column of a unimodular matrix is primitive, so the common
denominator in (2.6) is exactly `g`, not a divisor inferred only from a
determinant.

## 3. Quantitative completion bound

Bezout coefficients in (2.1) may be chosen with absolute values at most
`H=max(1,||w||_infinity)`.  Every entry of `T_i` and `T_i^(-1)` is then at
most `H`, and

```text
||T_i^(+-1)||_1<=2H.                                 (3.1)
```

There are at most `r-1` nontrivial steps.  The initial sign and permutation
have norm one, so

```text
||W^(+-1)||_1<=(2H)^(r-1).                           (3.2)
```

Equations (2.4) and (2.6) yield (1.6).  These bounds are deliberately
elementary rather than optimal; their logarithmic form is the useful one:

```text
log ||U||_1
 <=log g+(r-1)log(2H),
log ||U^(-1)||_1
 <=(r-1)log(2H).                                    (3.3)
```

For the block direct sum (1.2), induced `1`-norms are maxima:

```text
||S^(+-1)||_1=max_lambda ||U_lambda^(+-1)||_1.       (3.4)
```

They are not products and do not contain the number of labels.

## 4. Finite denominator versus transverse determinant

The block map has

```text
|det S|=product_lambda g_lambda.                     (4.1)
```

This is the index of the entire stabilized source lattice.  In contrast,
by (2.6),

```text
G S^(-1) is integral,
G=lcm_lambda g_lambda.                               (4.2)
```

Thus the controlled-isogeny denominator is an lcm, not the determinant
product.  Even `G` is only an upper bound on the rank-one certificate index.

Indeed, (1.3) implies

```text
im(P_actual) subset im(P_T2,stab),                   (4.3)
```

so `a_T2` divides `a_actual`.  If
`P_T2,stab y=a_T2 E`, then

```text
x=G S^(-1)y in Z^(sum r_lambda),
P_actual x=G a_T2 E.                                (4.4)
```

Therefore `a_actual` divides `G a_T2`, proving (1.9).  Only
`iota=a_actual/a_T2` acts on the rank-one quotient lattice.

For the actual six-role finite endpoint,

```text
c=(3,-9,0,0,-3,9),       g=3,
a_T2=1,                  a_actual=3,
iota=G=3.                                           (4.5)
```

The previously observed `3^18` is (4.1), while (4.5) is the CommonRoyCertificate
charge.

## 5. Evaluation compatibility

Let `lambda` be any row on the common target.  Since the construction changes
only the source and takes `T=I`, equation (1.3) gives entrywise

```text
lambda P_actual=lambda P_T2,stab S.                 (5.1)
```

Thus every already defined Roy/evaluation row is compatible with the
controlled isogeny.  No special choice of `lambda` is required.

For estimates, (5.1) gives

```text
||lambda P_actual||
 <=||lambda P_T2,stab|| ||S||.                       (5.2)
```

The loss is the maximum one-block height in (3.3), not a sum over labels.
This statement transfers a supplied evaluation estimate; it does not itself
construct the missing global Schanuel evaluation row.

## 6. Metric pullback and the quotient square law

Let `G_T2` be any explicitly supplied positive source Gram on the stabilized
raw T2 packet.  Define

```text
G_pull=S^T G_T2 S.                                  (6.1)
```

Then `y=Sx` is an isometry from the actual real source with `G_pull` to the
T2 source with `G_T2`, and (1.3) identifies the affine equations.  Therefore
the unit-constant leverages agree exactly:

```text
L_G_pull(E;P_actual)=L_G_T2(E;P_T2,stab).            (6.2)
```

The primitive integral generators differ by the lattice index `iota`, so

```text
Gram_G_pull(Q_actual)
 =iota^2 Gram_G_T2(Q_T2).                            (6.3)
```

Equation (6.3), rather than a full-source determinant, is the exact
archimedean rank-one comparison.

The theorem does not choose `G_T2`.  For the finite raw coefficient metric
it may be the identity, as in `T2-LIFTED-GRAM-LEVERAGE.md`.  The global
weighted falling/Birkhoff metric must still be supplied explicitly and may
not be replaced by that finite Euclidean choice.

## 7. Complete endpoint and extension block

Suppose the retained nonconstant endpoint `R` is identical on both sides and
the actual complete endpoint is split:

```text
M=diag(P_actual,R).                                  (7.1)
```

Then

```text
D_T2=diag(P_T2,stab,R),
S_full=diag(S,I),
T_full=I                                             (7.2)
```

satisfy both

```text
T_full M=D_T2 S_full,
T_full[M|-E]=[D_T2|-E]diag(S_full,1).                (7.3)
```

The actual `144x1164` endpoint is precisely this situation: its coupling
block is zero.  For a general endpoint
`[P,C;0,R]` with `C!=0`, the present theorem handles only `P`; one must still
solve the augmented extension equation for `C`.  Cross-label mixing in
`P` likewise lies outside the labelwise rank-one hypothesis (1.1).

## 8. Exact applicability and height conditions

For an all-window family indexed by `N`, the theorem gives a subcritical
controlled isogeny provided all of the following hold:

1. every actual role block factors literally as in (1.1) in one common
   target basis;
2. every `c_lambda` is nonzero;
3. the retained extension is split as in (7.1), or its coupling is handled
   separately by the augmented-extension theorem;
4. the target constant and evaluation rows are the same on both sides;
5. an actual T2 Gram is supplied; and
6. the quantitative condition

```text
log lcm_lambda(g_lambda)
+max_lambda[log g_lambda
            +(r_lambda-1)log(2H_lambda)] =o(N^u)     (8.1)
```

holds.

If one fixed conormal row is repeated over all labels, the lcm in (8.1) is
just its fixed content and label count disappears completely.  If contents
vary with labels, `log lcm(g_lambda)=o(N^u)` is an independent condition;
bounding only the maximum content is insufficient.

A zero coefficient row is a strict labelwise obstruction: its actual block
has rank zero while its raw active T2 column is nonzero, so no invertible
rational block `U_lambda` can satisfy (1.3).  Such a label must be removed,
merged through a proved global dependence, or treated by a different
presentation.  Similarly, arbitrary cross-label coupling cannot be inferred
from contents alone.

These are the precise additional conditions needed to promote the finite
six-role construction.  They are not proved for arbitrary relation primes,
growing resolutions, or the global weighted T2 frame.

## 9. Exact checker

Run

```text
python computations/conormal_content_controlled_isogeny.py
```

The low-memory checker verifies primitive-row completion with signs and zero
coordinates, determinant/content and denominator identities, norm bounds,
a varying-content label family, evaluation compatibility, the lcm versus
product distinction, the rank-one divisibility theorem, and the quotient
Gram index-square law.  It emits

```text
CONORMAL_CONTENT_CONTROLLED_ISOGENY=PASS.
```
