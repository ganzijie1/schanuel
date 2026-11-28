# Rank-one local factorial target

## 1. Exact dual description of the finite anomaly

Write the integral coefficient matrix as `M=[c;B]`, with `c` the constant
row. Let `delta` denote the top determinantal divisor and put

```text
a = delta([B;c]) / delta(B).
```

Then `a` is the divisibility of the class of `c` in the free rank-one
quotient by the saturated row lattice of `B`. Equivalently,

```text
a = gcd { c x : x in Z^n and Bx=0 }.                    (1)
```

Thus it is enough to construct one integral coefficient vector `x` with

```text
Bx=0,       c x = E_{A,G,orbit}.                         (2)
```

The certificate index then divides `E`. This avoids every determinant of a
full interpolation inverse. Prime by prime, `p` divides `a` exactly when
`c mod p` lies in the reduction of the **saturated** rational row lattice of
`B`. At primes not dividing `delta(B)`, this is just the row span of
`B mod p`. Good-prime saturation is therefore a modular basepoint-free
statement for the adjacent quotient; primes already present in `delta(B)`
must be handled through the integral divided-power model.

Formula (1) is an exact Smith-normal-form lemma. Apply unimodular row and
column operations to put `B` in Smith form. Its integral kernel is generated
by the unused coordinate vectors. The top minors of `[B;c]` are the top
minor of `B` multiplied by the coordinates of `c` on this kernel, up to the
common determinantal content already present in `B`. Taking their gcd gives
exactly (1). Thus the reduction to one dual vector loses no information.

## 2. Correct structural target

The strongest naive claim `a | (A+1)!` is false. In the model curve
`Z[U,V]/(V^2-U-1)` with orbit specialization `W=3*2^m`, exhaustive primitive
coefficient scans give

```text
(A,B)=(1,1): a in {1,3},
(A,B)=(2,1): a in {1,2,3,6}.
```

The prime `3` comes from the fixed orbit initial value. It belongs with the
fixed bad-fiber data, not with the growing confluent factorial. The viable
statement is therefore

```text
a | E_G * F_A * E_struct,                                (3)
log F_A = O(A log A),     log E_struct = O_G(h_entry),
```

where `E_G` contains fixed discriminant, denominator, and initial-orbit
primes. The experiments suggest that `F_A=A!` may suffice in the small model.
For the Schanuel parameter budget it is enough to prove the weaker statement
with a single `K!`, because `log(K!)=N^(1.225+o(1))<N^u`. What is forbidden is
one factorial per coefficient direction.

## 3. Divided-power construction to prove

Ordinary jets introduce factorials in every reconstructed coefficient
direction. Instead use the integral divided-power jet basis and construct
`x` in (2) by a one-dimensional boundary functional:

1. reduce the curve coordinate ring to a finite free module over one affine
   coordinate away from fixed bad fibers;
2. express the orbit jets in divided powers, so translation is integral at
   good primes;
3. apply the qualitative multiplicity/basepoint-free theorem to eliminate
   interior divided-power coefficients;
4. retain only the terminal boundary coefficient, whose conversion to an
   ordinary derivative costs at most one `K!`;
5. clear the fixed curve and orbit denominators into `E_G`.

If this construction gives (2), equation (1) supplies the finite-place half
of `(DLA)` with cost `O_G(h_entry+A log A)`.

The associated-graded Mahler node block now supplies an exact model of this
construction.  For `M` consecutive nodes of confluent multiplicity `b`, the
explicit cardinal Hermite basis produces an integral vector `x` with

```text
H_(M,b)x=D_(M,b)e_r,
log D_(M,b)+log ||x||=O(Mb log(Mb+2)).
```

Taking `Mb` of order `A` pays one `O(A log A)` boundary cost, not one cost
per coefficient or per exterior factor.  See
`BLOCK-CONFLUENT-SMITH-UPPER-BOUND.md`.  The open step is to lift this vector
through the origin-filtered nonlinear Roy packet and the curve reduction.

## 4. Unified norm form

Divisibility alone controls only the finite determinantal divisor. However,
if the same boundary functional `x` has controlled Euclidean norm, the two
places cancel exactly: `covol(Q)<=||x||_2`. Thus it is unnecessary to estimate
the Smith index and Schur-complement distance separately. See
`DUAL-CERTIFICATE-NORM-LEMMA.md`. Constructing this small curve-conditioned
functional is now the concrete bridge between the Krylov orbit and the
Quillen formulation.
