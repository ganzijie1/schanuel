# `A=2` companion left-primeness and minimal-index audit

Date: 2026-11-26

## 0. Verdict

No counterexample to left primeness was found, but an all-`B` proof was not
obtained for either

```text
s=1: L=B+2,
s=2: L=B+3.
```

The left-null problem admits a sharper exact reduction than the quadratic
companion form. It is equivalent to a discrete multiplicity-zero estimate
for a bidegree `(B,2)` polynomial along one orbit of a dilation-translation
map. Neither the second-order commutator identities nor standard Bezout and
finite-difference arguments prove the required estimate at `B+2` or `B+3`
orbit points.

The right-minimal-index question can be settled at the level of asymptotic
scale, conditional only on left primeness. For `s` appended nodes there are
`3s` right minimal indices and their sum is exactly `3(B+1)`. Hence their
maximum is at least `ceil((B+1)/s)` and at most `3(B+1)`. For fixed `s=1,2`
the correct possible scale is therefore `Theta(B)`, not `O(A)=O(1)`.

Finite exact calculations below are discovery and regression evidence only.
They are not used as an all-`B` theorem. The distributed-selector theorem
and Schanuel's conjecture remain unproved.

## 1. Exact left-zero formulation

Put `n=B+1` and let `lambda` be a complex specialization of `U`. Work in
the ordinary-derivative normalization used in
`A2-DISTRIBUTED-SELECTOR-MINIMAL-STATE-COMPANION.md`. A possible left null
vector has three coordinates `(a_j,b_j,c_j)` at each color `0<=j<=B`.
Associate to it

```text
F(R,T)=sum_(j=0)^B R^j (a_j+b_j T+c_j T^2),
D=R partial_R+partial_T.                                (1.1)
```

The pairing with the selector column indexed by node `m` and jet `k` is
exactly

```text
(D^k F)(2^m,m lambda),             k=0,1,2.             (1.2)
```

Indeed, on `R^j p(T)`, the operator `D` acts as
`R^j(j+partial_T)p`, while the translated additive jet contributes
`T=m lambda`. Therefore

```text
H_(L,3)(lambda) loses row rank
 <=>
exists nonzero F with deg_R F<=B and deg_T F<=2 such that
  D^k F(2^m,m lambda)=0
  for 0<=m<L and 0<=k<=2.                              (1.3)
```

The Schur reduction and companion linearization are rank preserving, so
(1.3) is also exactly the left-zero condition for the companion pencil.

At `lambda=0`, the original color Vandermonde and additive triangular block
already prove full row rank. The unresolved statement is the following
finite-parameter zero estimate:

```text
lambda != 0 and F,D F,D^2 F vanish on
  (1,0),(2,lambda),...,(2^(B+1),(B+1)lambda)
  => F=0.                                                (Z1)
```

For `s=2`, append the point `(2^(B+2),(B+2)lambda)`; call the resulting
statement `(Z2)`.

## 2. Shift structure and the failed induction

Define

```text
sigma_lambda(R,T)=(2R,T+lambda).
```

The points in (Z1)--(Z2) form one `sigma_lambda` orbit, and `D` commutes
with pullback by `sigma_lambda`. Thus the finite difference

```text
Delta_r = sigma_lambda^* - 2^r
```

preserves `D`-multiplicity three while shortening the known orbit interval
by one point.

On the top spectral term `R^r p(T)`, `Delta_r` replaces `p(T)` by

```text
2^r(p(T+lambda)-p(T)),
```

which lowers its `T`-degree by one. Three applications remove one complete
quadratic Jordan chain at spectral color `r`. Repeating over `B+1` colors
therefore costs `3(B+1)` orbit shifts. The hypotheses supply only `B+2` or
`B+3` points. The natural shift induction consequently exhausts its zeros
long before it annihilates `F`.

This is the discrete counterpart of the non-Toeplitz second-order boundary
commutators `P,Q`: first-order Toeplitz displacement removes one layer, but
the quadratic color block retains three Jordan slots per spectral color.

## 3. Why ordinary algebraic intersection does not close it

Write

```text
F(R,T)=A(R)T^2+B(R)T+C(R).
```

Then `F`, `DF`, and `D^2F` all have bidegree at most `(B,2)`. Pairwise
Bezout on `P^1 x P^1` pays an intersection number of order `4B`, while (Z1)
and (Z2) provide only `B+2` and `B+3` common points. A common-component
analysis is useful but does not bridge this factor-four gap; after removing
invariant factors it returns to the same discrete-orbit estimate.

The points are special, so a sharp theorem could still exist. What is
missing is a structure-sensitive multiplicity estimate for the orbit of
`(R,T)->(2R,T+lambda)`, not a generic Bezout bound.

## 4. Hermite--Pade interpretation

For `lambda!=0`, the node operator

```text
A_lambda=2^S exp(lambda N)
```

has minimal polynomial

```text
mu(Y)=product_(j=0)^B (Y-2^j)^3,
```

and the cyclic vector `v` identifies the state space with
`Qbar[Y]/(mu)`. The commuting operator `J` becomes the unique Hermite
interpolant `g_lambda(Y)` satisfying

```text
g_lambda(2^j)=j,
g_lambda'(2^j)=1/(lambda 2^j),
g_lambda''(2^j)=-1/(lambda 2^(2j)).                     (4.1)
```

Hence left primeness for `s` is equivalent to surjectivity of

```text
(p_0,p_1,p_2) |-> p_0+p_1 g_lambda+p_2 g_lambda^2 mod mu,
deg p_k <= B+s.                                         (4.2)
```

This is a parameterized Hermite--Pade perfectness problem. Generic
surjectivity is not enough: an all-`B` proof must exclude every finite
`lambda in Qbar^x`. No perfect-system theorem inspected in the current
toolchain applies to these complex parameter-dependent Hermite data.

Equations (1.3) and (4.2) are equivalent descriptions of the exact remaining
obstruction. They do not restate Schanuel; they are finite-dimensional
polynomial assertions for each `B`.

## 5. A rigorous minimal-index scale theorem

Let `H_s(U)=H_(B+1+s,3)(U)`. It has `3n` rows and `3(n+s)` columns. Its
row indexed by additive order `r=0,1,2` has degree `r`. The leading row
coefficient has entries, up to nonzero row constants,

```text
2^(mj) m^r j^k.                                         (5.1)
```

It has full row rank for every `B` and `s>=0`. One proof selects the first
`n` node blocks. After triangular changes between pure and mixed
derivatives, the resulting square matrix is the confluent collocation matrix
of

```text
x^r exp(j log(2) x),        0<=j<B+1, 0<=r<3,
```

at `x=0,...,B`, with derivative orders `0,1,2`. These exponential
polynomials form an extended complete Chebyshev system: a nonzero member has
at most `3n-1` real zeros counted with multiplicity. Thus the collocation
matrix is nonsingular and `H_s` is row reduced.

Now assume the still-open left-primeness statement for this `s`. Row
reduced plus left prime makes the rows of `H_s` a minimal basis. The dual
minimal-basis degree identity gives, for its `3s` right minimal indices
`epsilon_1,...,epsilon_(3s)`,

```text
sum_i epsilon_i = sum of row degrees
                      = n(0+1+2)=3n.                    (5.2)
```

Consequently

```text
ceil(n/s) <= max_i epsilon_i <= 3n.                     (5.3)
```

For fixed `s=1` or `s=2`, an `O(A)` bound on the **right minimal indices**
is impossible if left primeness holds for all `B`. An `O(B)` bound for those
indices is both necessary and, at the coarse level of total degree, automatic
from (5.2). This does not by itself give a lower bound on the least degree of
a polynomial right inverse: nullspace minimal indices and Bezout-certificate
degrees are different invariants. This conclusion is all-`B` and does not
depend on the bounded computations below.

## 6. Exact bounded evidence, not a theorem

Low-memory coefficient-Toeplitz ranks recover these right minimal indices:

| `B` | `s=1` indices | `s=2` indices |
|---:|:---|:---|
| 1 | `(1,2,3)` | `(1,1,1,1,1,1)` |
| 2 | `(2,2,5)` | `(1,1,1,2,2,2)` |
| 3 | `(3,3,6)` | `(2,2,2,2,2,2)` |
| 4 | `(3,4,8)` | `(2,2,2,3,3,3)` |
| 5 | `(4,5,9)` | `(3,3,3,3,3,3)` |
| 6 | `(5,5,11)` | `(3,3,3,4,4,4)` |
| 7 | `(6,6,12)` | `(4,4,4,4,4,4)` |

Each displayed sum is `3(B+1)`, as required by (5.2) when left primeness
holds. For `s=2`, the observed indices are three copies each of
`floor((B+1)/2)` and `ceil((B+1)/2)`. For `s=1`, the largest observed index
is `floor(3B/2)+2`.

Separate exact coefficient solves found polynomial preimages for every
coordinate target through `B=6` for both `s=1` and `s=2`. This proves left
primeness only for those finite matrices. It neither proves (Z1)/(Z2) for
all `B` nor justifies extrapolating the displayed index formulas.

No exact bad pair `(B,lambda)` was found in the audited range. Absence of a
bounded counterexample is not evidence strong enough to close the gate.

## 7. Status and next target

```text
s=1 all-B left prime                 OPEN;
s=2 all-B left prime                 OPEN;
exact left-null reduction (1.3)      PROVED;
conditional index sum (5.2)          PROVED;
O(A) right-minimal-index target       RULED OUT conditionally on existence;
correct coarse index scale            Theta(B) for fixed s;
Schanuel                               NOT CLAIMED.
```

The next proof-bearing lemma is precisely (Z1), with (Z2) as the fallback.
A successful argument must save a factor of three over the naive
`Delta_r` induction, presumably by using the three simultaneous equations
`F=DF=D^2F` in one step rather than spending one orbit point per Jordan
slot. A finite coprimality scan is not a substitute.
