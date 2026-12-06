# Note 2174. The raw theta-row lattice pays exactly the entire tangent surplus

## 1. The cleared theta coefficient lattice

For the first (K) operators of Note 2173, use the Hasse-jet coordinate
pairs
\[
 a_j=\partial_x^{[j]},\qquad
 b_j=\partial_x^{[j-1]}\partial_y,qquad1\le j\le K.
\]
After clearing (r=p/Q), the coefficient row of (Q\Theta_j) is
\((Q,p)) in the disjoint pair \((a_j,b_j)\).  Thus the complete coefficient
matrix is
\[
 R_K=\operatorname {diag}_{1\le j\le K}(Q\ \ p)
 \in M_{K,2K}(\mathbf Z).                              \tag{1.1}
\]

## 2. Exact Pluecker and kernel invariants

Because \(\gcd(p,Q)=1\), the maximal minors of (R_K) include every
monomial (Q^{K-s}p^s).  Hence
\[
 \boxed{\Delta_K(R_K)=1.}                              \tag{2.1}
\]
The rows have disjoint support, so
\[
 \boxed{R_KR_K^T=(Q^2+p^2)I_K.}                       \tag{2.2}
\]
Applying the saturated-kernel covolume identity of Note 2137 gives
\[
 \boxed{
 \operatorname {covol}(\ker R_K)
 ={\sqrt{\det(R_KR_K^T)}\over\Delta_K(R_K)}
 =(Q^2+p^2)^{K/2}.}                                   \tag{2.3}
\]
For convergents (p/Q=O(1)),
\[
 \log\operatorname {covol}(\ker R_K)
 =K\log Q+O(K).                                       \tag{2.4}
\]

## 3. Exact cancellation of the isolated theta gain

Note 2173 gives, after clearing the (K) visible row denominators, the
selected-place gain (Q^{-K}).  Equation (2.4) shows that completing the
**raw** theta rows by a saturated kernel basis costs (Q^K e^{O(K)}).
The two exponents cancel exactly at leading order.

This is not an artifact of Hadamard's inequality.  The coarse bound of
Note 2137 is an equality for (1.1).  A Bezout/unimodular column reduction
can send each primitive row ((Q,p)) to ((1,0)), but its complementary
column has size \(\asymp Q\); the same factor reappears in the quotient
block.  Therefore no basis choice inside the isolated theta module can
produce a strict Pluecker saving.

## 4. Correct order of operations

The theta block must not be kernel-completed before it is coupled to the
Cayley--beta module.  The surviving order is:

1. convolve the theta levels with the additive Cayley indices
   (n+i+j);
2. apply the integral Cayley row recurrence of Note 2171;
3. take the joint determinantal divisor of the resulting
   theta--Cauchy rectangular block;
4. only then use the cokernel splitting of Note 2163 and choose the global
   kernel complement.

The beta block has a quadratic determinantal divisor (Note 2172), whereas
the raw theta block has divisor one.  A strict proof can therefore arise
only if the joint convolution transfers part of that beta divisor onto the
theta Pluecker line.  Equivalently, the next target is a **coupled
theta--Cauchy divisor (CTCD)**, not a better geometry-of-numbers estimate
for (R_K).

This correction preserves the all-height theta identity of Note 2173 but
retracts its proposed isolated strict-completion target.

Run

    python tools/check-note2174-raw-theta-lattice.py

