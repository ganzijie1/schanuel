# Moebius restoration is exactly a primitive-lattice Eisenstein sum

## Status

`THEOREM` for the exact merging of the Moebius checkerboard labels into two
primitive rectangular lattices.  `REDUCTION` from additive filtering to
level-`Q` primitive Eisenstein components.  Nonvanishing, integral Kummer
variation, descent degree, and the Ax ledger remain open.

## 1. The restored checkerboard

After Bernoulli and Euler normalization, Note 403 gives, apart from a fixed
geometric factor, the two sheets

\[
 \sum_{\substack{n,m\ge1\;\mathrm{odd}\\ \ell\in\mathbb Z}}
 \mu(n)\left[
 (n(am+2\pi i\ell))^{-k}
 -(n(am+\pi i(2\ell+1)))^{-k}
 \right].                                               \tag{1.1}
\]

The index `n` in (1.1) is not a genuine third spectral coordinate.

### THEOREM 1.1 (primitive-lattice merging)

The first sheet of (1.1) is exactly

\[
 \sum_{\substack{M\ge1\;\mathrm{odd},\ L\in\mathbb Z\\
                  \gcd(M,L)=1}}
 (aM+2\pi iL)^{-k},                                    \tag{1.2}
\]

and the second sheet is exactly

\[
 \sum_{\substack{M\ge1\;\mathrm{odd},\ J\in2\mathbb Z+1\\
                  \gcd(M,J)=1}}
 (aM+\pi iJ)^{-k}.                                     \tag{1.3}
\]

Here `J` ranges over all odd integers, positive and negative.

### Proof

In the first sheet set `M=nm` and `L=n ell`.  For a fixed pair with `M`
odd, all preimages are indexed by the odd divisors `n` of `gcd(M,L)`, and
their total coefficient is

\[
 \sum_{n\mid\gcd(M,L)}\mu(n)
 =\begin{cases}1,&\gcd(M,L)=1,\\0,&\gcd(M,L)>1.\end{cases} \tag{1.4}
\]

In the second sheet put `M=nm` and `J=n(2 ell+1)`.  Both are odd, and the
same divisor sum over `gcd(M,J)` gives (1.3). `square`

Thus the squarefree Moebius label used in the absolute spectral majorant is
an unmerged presentation of a primitive lattice, not an independent node
coordinate.

## 2. Residue components are congruence Eisenstein components

Let `Q` be odd.  Splitting (1.2) by `(M,L) mod Q` and (1.3) by `(M,J) mod Q`
produces primitive residue sums.  Only residue vectors primitive modulo every
prime dividing `Q` can occur.  Their number is

\[
 P_Q=Q^2\prod_{p\mid Q}(1-p^{-2}).                      \tag{2.1}
\]

For even `k`, opposite vectors give the same unoriented Eisenstein component.
For odd `Q`, the two checkerboard sheets are the two disjoint level-two
characteristics `(c,d)=(odd,odd)` and `(odd,even)`.  Each has exactly
`P_Q/2` labels after quotienting by sign, so together they have exactly
`P_Q` primitive labels.

After the harmless rectangular rescaling which identifies `a/(2 pi)` with
the target modular parameter, these are the standard partial primitive
Eisenstein sums attached to level dividing `2Q`.  Consequently the proposed
two-dimensional additive-character transform is a Fourier transform of
congruence Eisenstein components; it is not an additive twist of the Moebius
function.

## 3. Exact Fourier exclusion

On the full group `(Z/QZ)^2`, let

\[
 \chi_{u,v}(M,L)=\zeta_Q^{uM+vL}.
\]

The character table is `F_Q tensor F_Q`.  Its determinant has modulus
`Q^(Q^2)`, and the normalized table `(F_Q tensor F_Q)/Q` is unitary with
determinant `+1` or `-1`.  In a Cauchy--Binet expansion, two selected nodes
in the same residue class give equal character rows and hence zero.  A full
nonzero term must select distinct residue classes.

Therefore, **if** a square set of primitive residue components is independent,
the character change of basis itself:

1. forbids confluent reuse of one spectral point;
2. restores the distinct-node checkerboard upper coefficient;
3. changes neither the archimedean determinant norm nor finite determinant
   valuations on the complete normalized channel space.

The Fourier transform preserves arithmetic already present in the residue
components; it does not create Kummer divisibility.

## 4. What the primitive rewrite fixes

The rewrite removes three objections to the naive `(n,m)` filtering proposal:

1. there is no additive twist of `mu(n)` and hence no loss of the Euler
   cancellation;
2. the channel family has a standard congruence-modular interpretation.
3. at `lambda=-1/2`, the Legendre curve has `j=21952/9`; after division by
   the common theta period `X_b^(k/2)`, all level components are algebraic
   modular values at torsion level structures on this algebraic curve.

It does not remove the remaining obstacles:

1. even-weight `v~-v` symmetry reduces each sheet's scalar dimension;
2. all-order nonvanishing of the varying-weight component determinant at the
   target point is unknown;
3. one needs a common integral model proving Kummer congruences component by
   component before Fourier change of basis;
4. generalized Bernoulli/output normalization must be saturated on that same
   determinant line;
5. individual components live on a growing level cover, and descending the
   complete Galois-stable determinant may restore a large Hodge/Ax degree;
6. the complete component packet must still couple to the selected
   logarithmic collision rather than remain an external modular carrier.

### TARGET 4.1 (primitive component determinant)

For a sequence of odd levels `Q` and `n asymp P_Q`, construct a Galois-stable
square subquotient of the two primitive parity sheets such that:

\[
 \begin{aligned}
 &\text{(i) its target evaluation determinant is nonzero;}\\
 &\text{(ii) every Kummer branch retains the full two-tower coefficient;}\\
 &\text{(iii) its normalized Fourier transform forces distinct spectral nodes;}\\
 &\text{(iv) its descended Hodge degree is }o(\sqrt n)\text{ per Ax direction.}
 \end{aligned}
\]

Theorem 1.1 makes (iii) arithmetically legitimate.  Current level-cover degree
estimates make (iv) the likely obstruction.
