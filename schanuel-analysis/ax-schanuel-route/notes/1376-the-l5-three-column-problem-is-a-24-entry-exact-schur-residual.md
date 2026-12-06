# The L5 three-column problem is a 24-entry exact Schur residual

## 1. Fixed columns

At `L=5`, let `R` be the `4240 x 4232` matrix formed by all non-top
Newton columns except

\[
c_8=(5,4,10,8),\quad c_9=(5,4,10,9),\quad
c_{10}=(5,4,10,10).                                  \tag{1.1}
\]

Let `T` be the first eight Newton columns on the top face `(5,5)`, namely

\[
T=\{(5,5,0,v):0\le v\le7\},
\]

and put

\[
A=[R\mid T].                                           \tag{1.2}
\]

The fixed matrix `A` is nonsingular over `Q`: its determinant is nonzero
modulo `1000003`, so this part of Note 1340 is already a genuine
characteristic-zero statement.

## 2. What the existing augmented computation actually proves

The checker `check-multilevel-amplitude-tower.py` row-reduces

\[
[A\mid C],\qquad C=[c_8\ c_9\ c_{10}],                \tag{2.1}
\]

over a finite field.  The final eight entries of each of the three columns
of `A^{-1}C` vanish.  Equivalently, the modular quotient/Schur residual

\[
\rho=C\pmod{\operatorname{col}(R)}                    \tag{2.2}
\]

is an `8 x 3` zero matrix.  This is exactly the right finite-dimensional
target, but it remains a modular statement.

Over `Q`, Cramer's rule identifies the 24 entries of this residual with
24 bordered determinants divided by `det(A)`: replace, one at a time, one
of the eight columns of `T` by one of the three columns of `C`.  Thus

\[
C\subseteq\operatorname{col}_{\mathbb Q}(R)
\quad\Longleftrightarrow\quad
\text{all 24 bordered determinants vanish}.           \tag{2.3}
\]

No full characteristic-zero kernel is required.

## 3. Fraction-free formulation

Multiply every row labelled `(q,n)` by `q!`.  Every Newton entry becomes
an integer because a summand contains

\[
{q!\over p!s!}\,a!S(p,a)\,b!S(s,b),\qquad p+s\le q.  \tag{3.1}
\]

Call the resulting integer matrices `R_Z` and `C_Z`.  The smallest direct
certificate consists of nonzero integers `D_j` and integer vectors

\[
x_j\in\mathbb Z^{4232},\qquad
R_Zx_j=D_jc_j\quad(j=8,9,10).                          \tag{3.2}
\]

It contains `3*4232=12696` integer coefficients and three denominators.
Verification is exact and streaming: evaluate the three products row by
row.  This is smaller than an adjugate quotient certificate.  The latter
would give eight integer rows annihilating `R_Z`, hence `8*4240=33920`
integer coefficients, plus its normalization on `T`.

## 4. Why a generic exact solve is not presently practical

The Newton formula gives the conservative row-`q` entry bound

\[
|m_{q,n}|\le 2^{10}q^{10}20^q.                        \tag{4.1}
\]

Indeed `a!S(p,a)` is the number of onto maps and is at most `10^p`, the
factor `q!/(p!s!)` is at most `2^q q^{10}`, and the amplitude binomial sum
is at most `2^{10}`.  Applying Hadamard row by row to a `4240`-square
bordered determinant gives the rigorous, deliberately coarse bound

\[
\log_2|\det|<1,025,775.                                \tag{4.2}
\]

Consequently a proof of zero based only on divisibility by independent
million-sized primes would require about `51,465` primes.  Rational
reconstruction of dense dependency coefficients has an even larger
worst-case requirement.  The four-prime instability in Note 1363 confirms
that the immediately available low-height shortcut does not occur.

The estimate is not a lower bound on the true heights.  It says that a
generic Hadamard-plus-CRT computation cannot be certified with the current
few primes.

## 5. Exact status and next structural target

No exact-Q residual has been computed.  In particular, the 24 modular
zeros must not be reported as 24 rational zeros.

The minimal missing input is one of:

1. explicit vectors `(D_j,x_j)` satisfying (3.2);
2. a fixed physical-row split with a fraction-free factorization reducing
   the `4232`-square solve to bounded Ferrers blocks;
3. a recurrence proving the 24 bordered determinants in (2.3) vanish.

The third option is the natural circuit-tail route.  It targets precisely
the three boundary suffix columns and avoids reconstructing irrelevant
coordinates of a full kernel.

## 6. Verification

Run

```text
python tools/audit-l5-fraction-free-dependency-route.py
```

The checker verifies the dimensions, the 24-entry residual count, the
integer certificate sizes, and the conservative determinant-height bound.
It explicitly reports `exact_Q_residual_computed: False`.
