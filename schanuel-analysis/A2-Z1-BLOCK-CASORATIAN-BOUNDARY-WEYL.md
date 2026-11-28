# `A=2`, `s=1`: block Casoratian and boundary-Weyl reduction

Date: 2026-11-26

## 0. Verdict

This note does **not** prove Z1 for every `B`, and it finds no counterexample.
It replaces the three separate orbit equations by one exact block-Casoratian
problem.  The reduction exposes a rank-one boundary defect and gives a
two-chart resultant certificate that is exact for each fixed `B`.

For `B=1,...,10`, the two chart determinants are coprime over `Q[lambda]`.
Consequently Z1 is proved for precisely those finite cases.  This computation
is evidence, not an all-`B` theorem.

## 1. Z1 as one simultaneous block elimination

Put `n=B+1` and write

```text
q_j(T)=a_j+b_j T+(c_j/2)T^2,
x_j=(a_j,b_j,c_j)^t.
```

The normalization by `1/2` only makes the ordinary derivative coordinates
integral.  Define

```text
U = [0 1 0]       L = [0 0 0]
    [0 0 1]           [1 0 0]
    [0 0 0],          [0 2 0],

A_lambda=exp(lambda U)
        = [1 lambda lambda^2/2]
          [0 1      lambda    ]
          [0 0      1         ],

C_j=exp(jL)
   = [1   0   0]
     [j   1   0]
     [j^2 2j  1].
```

The vector `C_j x_j` is exactly the order `0,1,2` jet at zero of
`exp(jT)q_j(T)`.  Translation by `m lambda` is `A_lambda^m`.  Hence the three
Z1 equations at orbit point `m` are the single vector equation

```text
sum_(j=0)^(n-1) 2^(jm) C_j A_lambda^m x_j = 0.          (1.1)
```

Set

```text
z_j=C_j x_j,
B_j(lambda)=2^j C_j A_lambda C_j^(-1).
```

Then (1.1) becomes

```text
sum_j B_j(lambda)^m z_j=0.                              (1.2)
```

Let the `(m,j)` block of `V_n(lambda)` be `B_j(lambda)^m`, with
`m=0,...,n` and `j=0,...,n-1`.  Thus `V_n` has `3(n+1)` rows and `3n`
columns.  We have proved, for every `B`,

```text
Z1  <=>  V_n(lambda) has column rank 3n for every lambda in Qbar. (1.3)
```

This is a simultaneous elimination of `F,DF,D^2F`; it does not spend orbit
points one Jordan slot at a time.

At `lambda=0`, `B_j=2^j I_3`.  The first `n` block rows are the ordinary
Vandermonde on `1,2,...,2^(n-1)`, tensored with `I_3`, and are invertible.
Thus a possible obstruction must have `lambda != 0`.

## 2. The boundary-Weyl form

Conjugating `U` gives

```text
U_j=C_j U C_j^(-1)
   = [-j    1       0]
     [ 0   -j       1]
     [ j^3 -3j^2   2j],                                 (2.1)

B_j(lambda)=2^j exp(lambda U_j)
           =2^j(I+lambda U_j+lambda^2 U_j^2/2).
```

Every `U_j` is nilpotent of index three.  Its first two rows have a common
shift form; all dependence that prevents simultaneous triangularization is
in the last row.  More invariantly,

```text
[U,L]=I_3-3 e_3 e_3^t.                                  (2.2)
```

Thus the failure of the infinite Weyl relation is rank one and lives at the
quadratic boundary.  This is the precise second-order boundary displacement
that a successful Casoratian proof must control.

The matrices `U_j` are not simultaneously triangularizable: their kernel
lines vary with `j`.  Therefore `V_n` cannot simply be split into three
ordinary scalar Vandermonde matrices.  Equation (2.2), rather than an
incorrect simultaneous-triangularization claim, is the usable structure.

## 3. The smallest two-chart certificate found

Let `W_n` be the square matrix formed from block rows `m=0,...,n-1` of
`V_n`, and define

```text
P_n(lambda)=det W_n(lambda).                             (3.1)
```

Let `Q_n` be obtained from `W_n` by replacing its final scalar row
`(m=n-1,k=2)` by the scalar row `(m=n,k=0)` of `V_n`:

```text
Q_n(lambda)=det W_n[(m=n-1,k=2) <- (m=n,k=0)].          (3.2)
```

Both are rational polynomials.  If

```text
gcd(P_n,Q_n)=1,                                         (3.3)
```

then `V_n(lambda)` has full column rank at every complex `lambda`, so Z1
holds for that `B`.  This is a sufficient two-chart certificate, not a
necessary characterization: other maximal minors could rescue a common
factor of these two charts.

The exact deciding invariant is the monic generator

```text
Delta_n = gcd{all 3n by 3n minors of V_n}.               (3.4)
```

Z1 is equivalent to `Delta_n=1`.  The two-chart test proves this whenever
`gcd(P_n,Q_n)=1`, without enumerating all maximal minors.  Equivalently, the
single integer resultant

```text
R_n=Res_lambda(P_n,Q_n)                                  (3.5)
```

being nonzero is a finite certificate.

Exact computation gives

```text
n=2,...,11 (B=1,...,10):  gcd(P_n,Q_n)=1.
```

For example, with the unnormalized coefficient `a+bT+cT^2`, the first two
cases begin

```text
B=1:
 P_2=-2(lambda^4-12lambda^3+12lambda^2-2),
 Q_2=-2lambda^2(10lambda^3-18lambda^2+12lambda-3);

B=2:
 P_3=-64(32lambda^4-30lambda^3+4lambda^2-12lambda+9)
         (16lambda^5+15lambda^4-70lambda^3
                         +48lambda^2-4lambda-3),
 Q_3=-16lambda^2(3072lambda^7-21936lambda^6+50716lambda^5
          -57309lambda^4+36496lambda^3-13968lambda^2
          +3240lambda-378).
```

Their displayed coprimality is transparent, but no all-`n` formula for
`R_n` has yet been proved.

## 4. Exact bordering recurrence and its limitation

The charts have a low-memory block recurrence.  With

```text
c_n=(I,B_n,...,B_n^(n-1))^t,
r_n=(B_0^n,...,B_(n-1)^n),
```

the next square block Vandermonde is

```text
W_(n+1) = [W_n  c_n  ].                                 (4.1)
          [r_n  B_n^n]
```

Over `Q(lambda)`, whenever `P_n` is nonzero,

```text
P_(n+1)=P_n det(B_n^n-r_n W_n^(-1)c_n).                 (4.2)
```

Fraction-free Bareiss elimination turns (4.1) into an exact polynomial
recurrence and propagates the boundary cofactor defining `Q_n`.  This is the
minimal current state: a `3 x 3` Schur boundary plus its selected cofactor,
not all maximal minors.  What remains open is to prove from (2.2) and (4.2)
that `P_n` and `Q_n` never acquire a common root.  The bounded coprimality
calculation does not establish that induction.

## 5. Strict theorem/open boundary

```text
all-B orbit-to-block-Casoratian equivalence       PROVED;
rank-one boundary-Weyl identity                  PROVED;
lambda=0 full rank                               PROVED;
two-chart resultant criterion for fixed B        PROVED;
two-chart coprimality for B=1,...,10              EXACT FINITE EVIDENCE;
s=1 all-B left primeness / Z1                    OPEN;
exact counterexample                             NONE FOUND;
Schanuel                                           NOT CLAIMED.
```

Finally, right minimal indices and polynomial-right-inverse degrees are
different invariants.  Right minimal indices describe a minimal basis of
the polynomial nullspace.  Their sum or maximum does not, by itself, equal
the least degree of a polynomial right inverse.  Any right-inverse degree
claim therefore needs a separate inhomogeneous Bezout/approximant-basis
argument.

