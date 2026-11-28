# T2 central local-data separation theorem

Date: 2026-11-26

## 1. Verdict

Let `K_B` be the two canonical compatibility covectors at the deficient
mode, let `d=ceil(B/2)`, and put

```text
A_B = Q G_d.
```

The exact all-parameter result is

```text
rank K_B=2,       rank [K_B;A_B]=4       for every B>=5.       (1.1)
```

Thus the two defect covectors and the two invariant-quotient covectors are
locally transverse for every legal parameter:

```text
LOCAL TRANSVERSALITY: CLOSED.                                  (1.2)
```

This does **not** prove transversality on the moving four-plane selected by
the top cap.  In fact, (1.1) supplies an all-parameter logical separation:
for every legal `B` there exists a four-plane `U_alt(B)` such that

```text
dim U_alt(B)=4,
rank(A_B U_alt(B))=2,
K_B U_alt(B)=0.                                          (1.3)
```

Consequently all presently proved local rank data, even uniformly in `B`,
cannot imply the required actual-orbit statement

```text
rank(K_B U_B)=2.                                         (1.4)
```

The status remains

```text
ACTUAL ORBIT TRANSVERSALITY: OPEN.                       (1.5)
```

The missing input is necessarily orbit-specific: it must use how the top
cap is transported through the entire regular chain.

## 2. Sparse bordered determinant

The same fixed column chart works in both parities:

```text
I=(0,1,2,4).
```

Write `B=2j-1` in the odd branch and `B=2j` in the even branch.  Instead of
forming the symbolic inverse of the completed `20 x 20` local relation, add
the two coordinate selectors and the two rows of `A_B` as a border.  Taking
the Schur complement of the local relation gives exactly the chart minor
of `[K_B;A_B]`.  Fraction-free determinant evaluation yields

```text
Delta_odd(j)
 = 32 (j-1)^2 (12j^3-24j^2+18j-5)^2
   / [3 j^3 (2j-1) (4j-3)^2 (4j^2-6j+3)
      (6j^2-9j+4) (24j^2-36j+13)],                    (2.1)

Delta_even(j)
 = 4 (2j+1)^2 (12j^3+12j^2+6j+1)^2
   / [3 j^4 (4j+1)^2 (4j^2+2j+1)
      (6j^2+3j+1) (24j^2+12j+1)].                    (2.2)
```

After the translation `j=x+3`, every coefficient in every numerator and
denominator factor is positive.  Hence (2.1)--(2.2) are strictly positive
for every integer `j>=3`, proving (1.1) for all `B>=5`.  This is a symbolic
identity, not finite regression or interpolation.

## 3. Uniform counterplane construction

Let `V=Q^10`.  From (1.1), the restriction

```text
A_B : ker K_B -> Q^2
```

is surjective.  Choose a two-dimensional section `R_B` of this map.  Since
`dim(ker K_B intersect ker A_B)=6`, choose any two-plane `W_B` in that
intersection and set

```text
U_alt(B)=R_B direct-sum W_B.                            (3.1)
```

Then (1.3) follows immediately.  Notice that this construction preserves
the exact top-quotient rank property used by the existing argument, while
the central contraction kills its determinant line.  It works for every
parameter, not merely at the old `B=5` counterexample.

Equation (3.1) does not claim that `U_alt(B)` is the actual top-cap orbit.
Its purpose is sharper: it proves that no argument using only local defect
rank, local quotient rank, regular invertibility, and dimensions can ever
establish (1.4).

## 4. Exact remaining provider

The first unresolved assertion is now irreducibly global.  A valid closure
must provide at least one of the following for the actual `U_B`:

1. a nonzero `2 x 2` minor of `K_B U_B` with an all-parameter factorization;
2. an invariant cone for the transported Pluecker ray that excludes
   `P(ker K_B)`;
3. an Ore/WKB recurrence with a controlled singular set and a nonzero
   boundary amplitude;
4. a conjugate-point or discrete-disconjugacy theorem for the full
   top-to-defect path.

Purely local strengthening cannot help: the strongest possible local
four-row transversality is already proved in (1.1), while (3.1) still kills
the desired contraction.

## 5. Checker

Run

```text
python computations/t2_central_local_data_separation.py
```

The checker constructs two `24 x 24` sparse bordered matrices, divides by
the already proved local determinant, verifies (2.1)--(2.2), proves their
positivity by translated coefficients, and checks the abstract normal-form
construction behind (3.1).  It forms no growing global matrix and uses no
finite sample to support the all-parameter theorem.
