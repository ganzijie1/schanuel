# Companion interpolation lattices realize all theta collisions simultaneously

The order-torus jets of Notes 2354--2355 can be built for all primes at once
by using the integral interpolation lattice before diagonalizing its nodes.

Define
\[
 A_2(M)=\mathbb Z[X]\Big/\prod_{m=1}^{M}(X-2^m),
 \qquad
 A_3(N)=\mathbb Z[Y]\Big/\prod_{n=1}^{N}(Y-3^n).    \tag{1}
\]
Let `X_M,Y_N` be the integral companion matrices for multiplication by the
two coordinate classes, and set
\[
 \mathcal R_{M,N}=X_M\otimes Y_N-I.                 \tag{2}
\]

## 1. Characteristic-zero spectrum

After extending scalars to `Q`, the two companion matrices diagonalize at
the power nodes.  Therefore
\[
 \boxed{\det\mathcal R_{M,N}
 =\prod_{m\le M,n\le N}(2^m3^n-1).}                \tag{3}
\]
The checker verifies (3) exactly for `M=N=3`.

Thus (2) is a single integral matrix carrying every variable-prime
resonance weight; no prime-specific module has been inserted.

## 2. Modular collision automatically produces jets

Modulo `p`, nodes `2^m` with indices differing by `ord_p(2)` collide, and
similarly on the 3-axis.  Because (1) is kept in the companion/Newton lattice
rather than the rational eigenbasis, repeated roots produce local Artin
factors
\[
 \mathbb F_p[\varepsilon]/(\varepsilon^a),qquad
 \mathbb F_p[\delta]/(\delta^b).                    \tag{4}
\]

At a resonant root pair `xy=1`, multiplication by `XY-1` on their tensor
product has cokernel dimension
\[
 \boxed{\min(a,b).}                                 \tag{5}
\]
Indeed its linear term has two nonzero coefficients, so one nilpotent can
be eliminated in terms of the other; the remaining quotient has length
`min(a,b)`.

The reduced point would contribute only one.  Hence `min(a,b)-1` is exactly
the confluent mixed-jet multiplicity produced by modular node collision.

For `p=7`, using `m<=5,n<=8` gives modular nullity `4`; for `p=11`, using
`m<=12,n<=6` gives nullity `6`.  Direct row reduction of (2) agrees exactly
with the sum of (5) over resonant root pairs.

## 3. Relation to interpolation determinants

Diagonalizing (1) uses Vandermonde matrices.  Their determinants are the
axis factors in the Cauchy ledger of Notes 2348--2349.  When those
Vandermondes become singular modulo `p`, the companion lattice retains the
lost information as the nilpotent jets (4).  This unifies:

- interpolation determinants;
- theta/order collisions;
- the mixed Bockstein line;
- variable-prime resonance factors.

Equation (3) also gives an important warning: confluence redistributes the
p-adic valuation among more Smith invariants but does not create determinant
valuation from nothing.  The intended gain must come from taking the
Legendre/flattening chain quotient while retaining the low Smith invariants,
not from the determinant of `R` alone.

The next exact computation is the Smith spectrum of (2), together with the
mixed-difference/flattening mapping cone, for growing small rectangles.  The
acceptance criterion is that the quotient retain the collision nullities in
(5) while cancelling the Cauchy denominator columns.

Checker: `tools/check-note2359-companion-confluent-resonance.py`.
