# `A=2` Z1: row-degree-trimmed boundary PBH reduction

Date: 2026-11-26

## 0. Result and limitation

This note constructs an explicit `3n`-state trimmed pencil and converts the
two-chart condition `gcd(P_n,Q_n)=1` into ordinary controllability and
observability of a constant SISO realization.  It does not prove the two
PBH ranks for every `n`.  Exact calculation verifies both ranks for
`n=3,...,12`; no counterexample is found.

The construction concerns the selected charts `P_n,Q_n`.  Even if their
coprimality is eventually proved, the two-chart condition remains sufficient
rather than necessary for the true Fitting gcd `Delta_n` of the full
rectangular Casoratian.

## 1. Row-degree coordinates

Let `W_n(lambda)` be the square first-`n`-orbit block Casoratian and put

```text
M_n(lambda)=W_n(lambda)^t.
```

Use normalized coefficient rows `(a_j,b_j,q_j''(0))` and permute them so
that all rows of degrees `0,1,2` occur consecutively.  Then

```text
M_n(lambda)=M_0+lambda M_1+lambda^2 M_2
```

has the row form

```text
degree 0: R_0,
degree 1: B_0+lambda B_1,
degree 2: C_0+lambda C_1+lambda^2 C_2.                  (1.1)
```

Define the row-leading matrix

```text
L_n=[R_0;B_1;C_2].                                      (1.2)
```

For every `n` for which `L_n` is invertible, put `y=L_n x` and split
`y=(y_0,y_1,y_2)`, with each part of length `n`.  The degree-zero equations
give `y_0=0`.  Set `z=lambda y_2`.  With

```text
X=L_n^(-1),
E_12(y_1,y_2)=(0,y_1,y_2),

D_1 =B_0 X E_12,
D_20=C_0 X E_12,
D_21=C_1 X E_12,
```

the remaining equations are the `3n x 3n` pencil

```text
K_n(lambda)=K_0+lambda K_1,

K_n(lambda) [y_1] = [D_1(y_1,y_2)+lambda y_1                 ]
            [y_2]   [lambda y_2-z                            ]
            [ z ]   [D_20(y_1,y_2)+lambda D_21(y_1,y_2)
                                                +lambda z    ]. (1.3)
```

The leading pencil coefficient is block lower triangular with identity
diagonal:

```text
K_1=[I 0 0]
    [0 I 0]
    [* * I],             det K_1=1.                         (1.4)
```

The maps

```text
x -> (y_1,y_2,z)=(y_1,y_2,lambda y_2),
(y_1,y_2,z) -> x=X(0,y_1,y_2)
```

give inverse finite-eigenvector correspondences between `M_n` and `K_n`.
Eliminating `z` proves

```text
det M_n = nonzero_constant * det K_n.                      (1.5)
```

Thus (1.3) is the promised row-degree-trimmed `3n`-state pencil.  When
`L_n` is invertible, `M_n` is row-reduced with determinant degree `3n`, and
the construction is a strong linearization for the nonuniform row-grade
profile `(0^n,1^n,2^n)`.

There is a genuine small exception: `L_2` is singular and `deg P_2=4<6`.
It needs a separately deflated four-state realization.  Exact computation
finds `L_n` invertible for `n=3,...,12`, but an all-`n` proof of (1.2) is one
of the remaining obligations.

## 2. Constant boundary realization

Let `beta_n(lambda)` be the column of `M_n` corresponding to the appended
orbit row `(m=n,k=0)`.  Partition it by row degrees as
`(beta_0,beta_1,beta_2)`.  Eliminating the now inhomogeneous value
`y_0=beta_0` gives a polynomial lifted input

```text
d_n(lambda)=
 [ beta_1-B_0 X E_0 beta_0                         ]
 [ 0                                                ]
 [ beta_2-(C_0+lambda C_1)X E_0 beta_0             ].     (2.1)
```

Because `K_1` is invertible, ordinary polynomial division gives unique
`q_n(lambda)` and a constant remainder `rho_n` such that

```text
d_n(lambda)=K_n(lambda)q_n(lambda)+rho_n.                 (2.2)
```

Put

```text
A_n=-K_1^(-1)K_0,
b_n= K_1^(-1)rho_n,
c_n= e_(3n)^t X E_12,                                    (2.3)
```

where `c_n` is extended by zero on the `z` coordinates.  The row-replacement
identity then becomes

```text
Q_n/P_n = polynomial(lambda)
          + c_n (lambda I-A_n)^(-1)b_n.                  (2.4)
```

All entries of `A_n,b_n,c_n` are rational constants; the spectral parameter
has disappeared from the PBH data.

## 3. Exact PBH equivalence

Assume `L_n` is invertible.  Since `det M_n` and `det(lambda I-A_n)` differ
only by a nonzero constant and both have degree `3n`, the following are
equivalent:

```text
gcd(P_n,Q_n)=1;

the proper part of (2.4) has denominator det(lambda I-A_n);

(A_n,b_n) is controllable and (c_n,A_n) is observable.    (3.1)
```

Equivalently, the two constant Krylov matrices

```text
C_n=[b_n,A_nb_n,...,A_n^(3n-1)b_n],
O_n=[c_n;c_nA_n;...;c_nA_n^(3n-1)]                       (3.2)
```

must both have rank `3n`.  This is a strict reduction of a polynomial gcd
to two rational determinants.  It also handles multiple eigenvalues: full
controllability and observability exclude cancellations along every Jordan
chain, not only at simple roots.

## 4. Exact evidence and remaining obstruction

Exact rational arithmetic gives

```text
n range       state-size range       rank C_n       rank O_n
3,...,12          9,...,36              3n             3n
```

These are finite regression checks.  The all-`n` proof now has three sharply
separated obligations:

1. prove `det L_n != 0` for every `n>=3`;
2. prove `det C_n != 0` for every `n>=3`;
3. prove `det O_n != 0` for every `n>=3`.

The matrices are constant and retain the rank-one boundary-Weyl structure,
so a future proof can target ordinary Vandermonde/displacement elimination.
No formula for the last two determinants is proved here.

In the displayed coordinates `A_n` is dense in its first and last block
rows; it is not an unreduced scalar Hessenberg matrix whose cyclicity follows
from a visible nonzero subdiagonal.  For `n=3,4,5`, factorization of the two
Krylov determinants splits the same nontrivial prime factors that occur in
`Res(P_n,Q_n)`.  Thus PBH is an exact constant-matrix reformulation, but
computing its determinants without exploiting further displacement structure
would only rename the resultant calculation.

## 5. Status

```text
conditional 3n-state trimmed construction       PROVED when det L_n != 0;
constant boundary realization (2.4)             PROVED when det L_n != 0;
PBH equivalence (3.1)                            PROVED when det L_n != 0;
det L_n != 0 for all n>=3                        OPEN;
all-n controllability                            OPEN;
all-n observability                              OPEN;
gcd(P_n,Q_n)=1 for all n                         OPEN;
true Fitting gcd Delta_n                         OPEN;
exact counterexample                             NONE FOUND;
Schanuel                                          NOT CLAIMED.
```

Right minimal indices and polynomial-right-inverse degrees are not used or
identified in this reduction.
