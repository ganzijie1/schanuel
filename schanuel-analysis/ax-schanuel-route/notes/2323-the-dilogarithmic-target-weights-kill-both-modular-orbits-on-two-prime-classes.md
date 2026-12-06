# The dilogarithmic target weights kill both modular orbits on two prime classes

The orbit decomposition of Note 2322 is compatible with the exact target
weights in a surprisingly rigid way.

## 1. The non-CM orbit has a three-state character vector

Let `m=(p-1)/2` and write `H_p(lambda)=Q_m(lambda)`.  The exact reciprocal
identity and the Hasse transformation under `lambda -> 1-lambda` give
\[
 \begin{aligned}
 H_p(2/3)&=\chi_p(-1)H_p(1/3),\\
 H_p(-1/2)&=\chi_p(6)H_p(1/3)
 \end{aligned}\pmod p.                               \tag{1}
\]
Therefore the three sheets in the `O(3)` block reduce to
\[
 H_p(1/3)(1,\chi_p(-1),\chi_p(6)).                   \tag{2}
\]
Pairing (2) with their target coefficients `(1,-1,2)` gives
\[
 H_p(1/3)\,[1-\chi_p(-1)+2\chi_p(6)].                \tag{3}
\]

## 2. Two residue classes give automatic cancellation

For primes `p>3`, the bracket in (3) vanishes exactly when
\[
 p\equiv7,11\pmod {24}.                               \tag{4}
\]
Both classes also satisfy `p=3 mod 4`.  On the CM orbit, the exact parity
zero at `lambda=-1` and Hasse covariance imply simultaneously
\[
 H_p(1/2)=0\pmod p.                                   \tag{5}
\]
Hence, for every prime in (4), both non-cusp modular blocks selected by the
dilogarithmic identity vanish modulo `p`:
\[
 \boxed{
 H_p(1/3)-H_p(2/3)+2H_p(-1/2)=0,qquad
 H_p(1/2)=0\pmod p.}                                  \tag{6}
\]
The identities were checked for every prime below 1000.  Their proof uses
only Euler's criterion and the Legendre `S_3` covariance, so (6) holds at
all primes `p=7,11 mod 24`.

## 3. Significance and remaining cusp problem

The prime set (4) has Dirichlet density `1/4`.  This is the first
positive-density prime family on which the **actual dilogarithmic target
weights**, rather than an auxiliary filter, create common modular content.
It is not covered by Note 2314 because it couples entire modular orbits
before taking a diagonal limit.

One layer of (6) supplies only linear Chebyshev weight when the order is
`m=(p-1)/2`; a determinant proof still needs a multilevel lift and control of
the `2 Li_2(1)` cusp contribution.  The concrete next target is therefore:

* build an orbit-block Hermite determinant whose reduction at (4) factors
  through the two zero vectors in (6);
* attach the cusp by a border operation that inherits the same factor,
  instead of inserting its diagonal by hand;
* count the lifted `p^s` multiplicities and compare them with the real-place
  determinant decay.

Checker: `tools/check-note2323-character-cancellation-prime-classes.py`.

