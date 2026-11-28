# T4 actual adjacent defects as translated relation cells

Date: 2026-11-26

## 1. Scope and result

This note gives an all-`q` theorem for the actual production subfamily

```text
M=2, E=3, R=B=1.                                      (1.1)
```

It explains the four-dimensional defects in
`T4-ACTUAL-PRODUCTION-SCHUR-EQUATION-AUDIT.md`: four is `2q` at the actual
value `q=2`.  For every `q>=0`, if `A_q` is the old production matrix and
`B_q^col,B_q^jet` are the adjacent colour and ordinary-jet tails, then

```text
rank A_q=4q+6,
dim ker A_q=2q,
rank[A_q;B_q^col]-rank A_q=2q,
rank[A_q;B_q^jet]-rank A_q=2q.                       (1.2)
```

Moreover, both defects have explicit literal row labels and are readings of
the same two relation cells translated along the source label `s`.  This is
a structural input for a four-face mapping cone, but the induced colour/jet
face comparison is not integral.  No complete four-face cancellation or
Gate-I conclusion is claimed.

## 2. Polynomial packaging

The production formula has the generating-function identity

```text
sum_t Phi[(t,j,r),(s,m,k)] x^t
 =x^s 2^(mj) (D_j+mx)^r j^k.                         (2.1)
```

Here `D_j` differentiates the polynomial factor and the formal exponential
rule sends `2^(mj)` to `m 2^(mj)`.  Thus translation in `s` is multiplication
by `x`.  Every local source relation can consequently be shifted without
changing its coefficients.

At `q=1`, two primitive relations, written as sparse coefficients indexed by
`(delta_s,m,k)`, are

```text
z_0:
(0,0,0):-2, (0,0,1):4,
(0,1,0): 2, (0,1,1):-4, (0,1,2):1,
(1,0,1):-2, (1,0,2):2;

z_1:
(0,0,0):-1, (0,0,1):2, (0,0,2):1,
(0,1,0): 1, (0,1,1):-2,
(1,1,1):-1, (1,1,2):1.                              (2.2)
```

Substitution in (2.1) proves the old-face identities for both old colours
and both jets.  Let `x^a z_i`, `0<=a<q`, denote their translations.  They
are independent: their highest-`s` order-two coordinates form a triangular
pair.  Hence they give `2q` independent elements of `ker A_q`.

## 3. Exact old rank

Delete the two old target rows

```text
(q+1,0,0), (q+1,1,0),                                (3.1)
```

and delete, for every `1<=s<=q`, the two source columns

```text
(s,0,2), (s,1,2).                                    (3.2)
```

The remaining square minor has order `4q+6`.  At `q=0` its determinant is
`2`.  Increasing `q` adds four source columns and four target rows.  Rows
with the new maximal `t` vanish on all previous source columns, so after the
native-label permutation the minor is block triangular.  Its fixed local
block is

```text
[1 0 1 0
 1 1 2 2
 0 0 1 0
 0 0 2 2],                                          (3.3)
```

whose determinant is `2`; the insertion permutation is odd.  Therefore

```text
det minor(A_q)=2(-2)^q.                              (3.4)
```

This proves `rank A_q>=4q+6`.  The translated relations give the reverse
bound because `A_q` has `6(q+1)` columns.  Thus the first two identities in
(1.2) follow, and (2.2) gives the complete kernel.

## 4. Literal defect labels

For colour growth from `j=1` to `j=2`, select

```text
E_col={(t,2,r): 0<=t<q, r=0,1}.                     (4.1)
```

Reading the translated kernel basis on these rows gives a block lower
triangular `2q x 2q` matrix.  Its diagonal block is

```text
H_col=[-2 -5; 4 -2],       det H_col=24.             (4.2)
```

For jet growth from `r=1` to `r=2`, select

```text
E_jet={(t,j,2): 0<=t<q, j=0,1}.                     (4.3)
```

The corresponding diagonal block is

```text
H_jet=[2 2; 4 2],          det H_jet=-4.             (4.4)
```

Thus the quotient minors are respectively `24^q` and `(-4)^q`.  Since

```text
rank[A;B]-rank A = rank(B|ker A),                    (4.5)
```

(4.2)--(4.4) prove the last two identities of (1.2).  They also prove that
every tail has an exact rational augmented decomposition

```text
B=Y A+W E                                             (4.6)
```

using the literal labels (4.1) or (4.3).

## 5. Integral warning for the four-face cone

The two faces read the same translated relation cells, but their leading
cell comparison is

```text
H_jet H_col^(-1)
 =[-1/2  1/4
   -2/3  2/3].                                       (5.1)
```

It is not integral and contains both 2- and 3-primary denominators.  Hence
the natural translation-cell identification is only rational.  It cannot
be used to claim that one integral BIR consumer absorbs both faces.

This is compatible with, but does not replace, the exhaustive literal-basis
optimization at `q=2`: the minimum colour-face denominator is `8`, while an
integral jet-face basis exists.  Those are face-dependent lattice facts.
Equation (5.1) shows why a common rational row quotient is insufficient to
identify them.

A complete signed four-face construction must now add the mode-growth and
Euler-order-growth maps on the same translated cells and prove `d^2=0` with
their actual lattices.  The present theorem supplies the old-face kernel and
the two target-face quotient maps only.

## 6. Checker

Run

```text
python computations/t4_actual_defect_translation_family.py
```

The checker verifies the two local relations, the selected rank minor, both
literal quotient minors, and the nonintegral face comparison.  Its bounded
`q` loop is a regression of the displayed translation/block-triangular
formulas; the all-`q` proof is (2.1)--(4.5).

