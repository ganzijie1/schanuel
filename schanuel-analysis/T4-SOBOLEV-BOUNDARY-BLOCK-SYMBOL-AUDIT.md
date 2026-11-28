# T4 Sobolev boundary block-symbol audit

Date: 2026-11-28

## 0. Verdict

All principal-part layers of the residue model admit one exact finite
matrix-valued Sobolev/Christoffel realization in the original Roy
coefficient metric.  Put `n=W-1`, `m=A+1`, and use the truncated algebra

```text
A_m=Q[t]/(t^m).
```

At node `j`, define the boundary symbol

```text
H_j(t)=prod_(a=1)^j (1+t/a)^(-m)
       prod_(b=1)^(n-j) (1-t/b)^(-m) mod t^m.      (0.1)
```

If `s_(j,q)=S^(q)(j)/q!` and `h_(j,r)=[t^r]H_j(t)`, then every principal
part is given at once by

```text
c_(j,m-r)=a_j sum_(q=0)^r h_(j,r-q)s_(j,q),
a_j=(-1)^(m(n-j))/(j!(n-j)!)^m.                    (0.2)
```

Thus the harmonic corrections form a lower triangular Toeplitz matrix
`B_j=Toep(h_(j,0),...,h_(j,m-1))`, not an uncontrolled error.  Including
the `i!` in the actual coefficient of `z^i exp(jz)` gives the exact local
Roy map

```text
M_j=a_j D_m B_j V_j,                               (0.3)
D_m=diag(1/(m-1-r)!)_(r=0)^(m-1),
(V_j)_(q,s)=binom(s,q)j^(s-q).
```

Here the output is ordered by `r=m-1-i`; reversing it is an orthogonal
permutation.  For polynomials of degree `<d`, stack the `M_j` to form `M`.
Then, in the same Euclidean coefficient metric and for the same rational
residue lattice,

```text
G=M^t M=sum_j V_j^t W_j V_j,
W_j=a_j^2 B_j^t D_m^2 B_j,                         (0.4)
Pi_F=M G^(-1)M^t,
Pi_F[j,k]=M_j G^(-1)M_k^t.                         (0.5)
```

Equation (0.5) is the requested exact finite Christoffel block kernel.  It
is a growing-rank discrete Sobolev system, not a fixed-size classical
multiple-orthogonal system.

The growth is necessary for any exact linear realization preserving all
principal-part layers.  Adjacent boundary symbols satisfy

```text
(n-j)^m(j+1+t)^m H_(j+1)(t)
 =(j+1)^m(n-j-t)^m H_j(t) mod t^m.                 (0.6)
```

Equivalently, the transfer is multiplication in `A_m` by

```text
rho_j(t)^m,
rho_j(t)=(1-t/(n-j))/(1+t/(j+1)).                  (0.7)
```

Since `rho_j(0)=1` and `rho_j'(0)!=0`, this multiplication operator has
minimal polynomial `(X-1)^m`.  Hence every faithful exact linear state
model has dimension at least `m`.  Formula (0.6) has bandwidth `m+1`; it
may be factored into `m` first-order stages, but then the number of stages
grows with `m`.  A fixed-bandwidth, fixed-dimensional *layerwise linear
transfer* of all layers is therefore impossible.  This does not rule out a
fixed-size analytic RH encoding whose jump entries themselves have degree
or complexity growing with `m`.

This supplies an exact boundary correction, but not yet its required
primitive exterior-volume lower bound.  The matrices `B_j` have determinant
one over `Q`, while generally failing to lie in `GL_m(Z)`.  Their harmonic
denominators are consequently invisible to the real determinant but remain
visible to the Roy integral lattice.

```text
FULL PRINCIPAL-PART TOEPLITZ SYMBOL:                EXACT
SAME-ROY-METRIC SOBOLEV GRAM:                       EXACT
BLOCK CHRISTOFFEL PROJECTOR:                        EXACT
ADJACENT-NODE FRACTION-FREE RELATION:               EXACT
MINIMAL EXACT LAYERWISE LINEAR STATE DIMENSION:     >=m
FIXED-SIZE RH WITH UNIFORMLY BOUNDED JUMP COMPLEXITY: NOT PROVIDED
BOUNDARY MATRIX det(B_j):                            1 over Q
BOUNDARY MATRIX IN GL_m(Z) UNIFORMLY:                FALSE
PRIMITIVE EXTERIOR-VOLUME LOWER BOUND:               OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Derivation of the symbol

Near node `j`, write `X=j+t`.  Removing the pole `t^(-m)` gives

```text
prod_(l!=j)(j+t-l)^(-m)=a_j H_j(t).                 (1.1)
```

Multiplication by the Taylor series
`S(j+t)=sum_q s_(j,q)t^q` proves (0.2).  The logarithm of (0.1) is

```text
log H_j(t)=m sum_(q>=1)
 [(-1)^q H_j^(q)+H_(n-j)^(q)] t^q/q,               (1.2)
```

where the `H_k^(q)` on the right are generalized harmonic numbers, not the
boundary symbol.  Consequently the coefficients have the exact dense
Newton recurrence

```text
r h_(j,r)=m sum_(q=1)^r
 [(-1)^q H_j^(q)+H_(n-j)^(q)]h_(j,r-q).            (1.3)
```

This recovers all harmonic Bell-polynomial corrections through depth
`m-1`.  It also shows directly why retaining only the first one or two
corrections cannot describe the full growing-order problem.

The evaluation matrix in (0.3) follows from

```text
(1/q!)(d/dX)^q X^s|_(X=j)=binom(s,q)j^(s-q).
```

The actual residue coefficient at derivative level `i=m-1-r` is
`c_(j,m-r)/i!`, proving (0.3).  Equations (0.4)--(0.5) are then ordinary
Gram and orthogonal-projector identities, with no change of metric and no
choice of an unrelated kernel basis.

## 2. Exact adjacent-node transport

Moving from `j` to `j+1` adds the factor with distance `j+1` on the left
and removes the factor with distance `n-j` on the right.  Hence

```text
H_(j+1)(t)/H_j(t)
 =(1+t/(j+1))^(-m)(1-t/(n-j))^m,                  (2.1)
```

which is equivalent to (0.6).  Therefore (0.6) is a fraction-free
coefficient recurrence: both polynomial multipliers have exactly `m+1`
nonzero binomial coefficients.  It is preferable to clearing the harmonic
numbers in (1.3) independently.

There is also an exact first-order factorization: (2.1) is the `m`-th
power of one Mobius multiplier.  This presents the only immediate
bandwidth/state tradeoff:

```text
one step with bandwidth m+1,
or m successive first-order multiplier steps.      (2.2)
```

The factorization does not reduce the total arithmetic depth.

## 3. A rigorous state-dimension lower bound

Let `N` be multiplication by `t` on `A_m`; it is one nilpotent Jordan block
of length `m`.  For any power series `f(t)=1+alpha t+O(t^2)` with
`alpha!=0`, multiplication by `f` satisfies

```text
M_f-I=N(alpha I+N C(N)),                            (3.1)
```

and the second factor is invertible.  Thus

```text
(M_f-I)^m=0,       (M_f-I)^(m-1)!=0,               (3.2)
```

so its minimal polynomial is `(X-1)^m`.

For `f=rho_j^m`, characteristic zero gives

```text
f'(0)=m rho_j'(0)
 =-m(1/(n-j)+1/(j+1))!=0.                          (3.3)
```

Equations (3.1)--(3.3) prove the claimed lower bound.  In particular, a
fixed `2x2`, `3x3`, or any `O(1)` layer-state transfer matrix cannot be
similar to the full boundary transfer as `m` grows.  Any such representation
of smaller dimension is necessarily a quotient and discards some
principal-part layers.  This statement concerns exact layerwise linear
realization.  It does not exclude an analytic fixed-size RH formulation
that stores a degree-`m` function in one matrix entry, nor an asymptotic
approximation after proving that discarded layers are harmless.  In either
case the complexity has moved rather than disappeared.

## 4. Multiple orthogonality and the integral boundary

Formula (0.4) defines a scalar Sobolev orthogonality on polynomials with an
`m`-component derivative evaluation at each node.  Its direct
matrix-valued or multiple-orthogonal linearization has rank `m`, and
standard Gram--Schmidt gives a finite Christoffel kernel.  The lower bound
in Section 3 shows that the layer-state rank of this direct linearization
cannot remain fixed while retaining the full principal-part transform.  An
alternative fixed-size analytic RH formulation, if one exists, must carry
degree-`m` jump data or an equivalent growing complexity.

The boundary Toeplitz matrix is unipotent:

```text
h_(j,0)=1,        det B_j=1.                        (4.1)
```

Therefore

```text
det W_j=a_j^(2m) det(D_m)^2.                        (4.2)
```

The harmonic corrections do not alter this local real determinant.  They
do alter singular directions and, crucially, the integral structure.  For
example `n=2,m=3,j=0` gives

```text
h_(0,1)=9/2,                                         (4.3)
```

so `B_0` is not integral even after the highest-pole global normalization
that produces `binom(n,j)^m`.  The exact residue lattice remains

```text
Lambda_res={S in Q[X]_<d: M S in Z^(m(n+1))}.       (4.4)
```

Replacing `B_j` by a real-unipotent or determinant-one matrix does not
preserve (4.4).  This is the precise obstruction to treating the boundary
correction as free inside a Bost slope calculation.

## 5. Remaining useful target

The exact object to estimate is now the block kernel (0.5), with the
adjacent relation (0.6) imposed before any denominator clearing.  A valid
continuation would prove a fraction-free exterior recurrence for primitive
minors of `Pi_F`, or an adelic energy inequality in which the finite-place
cost of (4.4) cancels the Archimedean boundary growth.  Ordinary determinant
control from (4.2), scalar Krawtchouk asymptotics, or a fixed-size RH model
does not suffice.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_sobolev_boundary_block_symbol.py
```

The checker verifies (0.2)--(0.6), the harmonic recurrence, exact agreement
with direct principal-part expansion, projector idempotence, the regular
unipotent minimal polynomial, and the nonintegral example (4.3).
