# Note 1882. Hasse--residue frames are unimodular but have zero anchor gain

## 1. The cheapest possible non-orbit frame

For Note 1872's free-line power image, write the normal-form remainder

\[
 R(U,V)=\sum_{(i,j)\in S_{r,D}}\eta_{i,j}U^iV^j,\qquad
 S_{r,D}=\{(i,j):0\le i<r, i+j\le D\}.                     \tag{1.1}
\]

There is an injective dual frame completely outside Note 1879's polynomial
shift-orbit category:

\[
 \ell_{i,j}(R)=\partial_U^{[i]}\partial_V^{[j]}R(0,0)
 =\eta_{i,j}.                                                \tag{1.2}
\]

Equivalently,

\[
 \eta_{i,j}=\operatorname {Res}_{U=0}\operatorname {Res}_{V=0}
 {R(U,V)\,dU\,dV\over U^{i+1}V^{j+1}}.                     \tag{1.3}
\]

The frame matrix is the identity.  It has determinant one, height zero, and
no inverse denominator.  Thus Note 1879's quartic lower bound is not a lower
bound for abstract dual frames; it is exactly a lower bound for comparison
from orbit evaluations to a cheap frame.

## 2. Complete place ledger

Let the candidate equation be defined over a number field \(K\).  Monic
division by Note 1872's primitive \(F_r\) gives (1.1).  If the candidate has
integral coefficients, every \(\eta_{i,j}\) is integral; the division and
the frame introduce no finite denominator.  For every place or embedding,

\[
 \ell_{i,j}(R)^\sigma=\ell_{i,j}(R^\sigma).                  \tag{2.1}
\]

Hence the exactification loss for this frame is only the pre-existing height
of the remainder coefficient:

\[
 A_{i,j}=\sum_{v\ne v_0}n_v\log^+|\eta_{i,j}|_v,             \tag{2.2}
\]

with no frame term.  The number of required coordinates is still
\(M_{r,D}=|S_{r,D}|\), which is minimal by rank.

At an algebraic point \((u_0,v_0)\), all Hasse derivatives give another
unitriangular frame:

\[
 \partial_U^{[a]}\partial_V^{[b]}R(u_0,v_0)
 =\sum_{i\ge a,j\ge b}
 \binom ia\binom jb\eta_{i,j}u_0^{i-a}v_0^{j-b}.             \tag{2.3}
\]

On the lower set \(S_{r,D}\), its determinant is one.  Its height is bounded
by \(O(D(h(u_0)+h(v_0)+\log(D+1)))\) per entry, and all conjugates and finite
places are ordinary number-field places.

## 3. Why the selected standard-exp point gives no gain

At the no-ACE anchor,

\[
 (u_0,v_0)=b^r=(t^r,(1-t)^r),                               \tag{3.1}
\]

where \(t\) is generic over \(\overline{\mathbf Q}\).  Formula (2.3) then
lives in \(\overline{\mathbf Q}(t)\), not in a number field.  In particular,

\[
 R(b^r)=\sum_{i,j}\eta_{i,j}t^{ri}(1-t)^{rj}                 \tag{3.2}
\]

is one transcendental linear combination of the algebraic frame
coordinates.  An archimedean small value of (3.2) supplies neither a small
\(\eta_{i,j}\) nor any of its other places.  The Hasse frame has zero
selected-place gain:

\[
 -\log|R(b^r)|_{v_0}\quad\not\Longrightarrow\quad
 -\log|\eta_{i,j}|_{v_0}>A_{i,j}.                            \tag{3.3}
\]

This is not a rank defect.  Because \(t\) is generic, exact equality
\(R(b^r)=0\) would imply \(R=0\) in the coordinate ring.  The missing input
is a quantitative lower bound for a nonzero transcendental value (3.2),
which is the desired arithmetic theorem in another form.

Moving the residue to the selected point does not help.  A Cauchy or local
dualizing kernel contains

\[
 {1\over U-t^r},\qquad {1\over V-(1-t)^r},                   \tag{3.4}
\]

so its coefficients, conjugates, and residues remain over
\(\overline{\mathbf Q}(t)\).  On the normalization of \(B_r\), the boundary
residues at \(0,1,\infty\) are algebraic, but a kernel selecting the generic
point necessarily introduces that same generic point into the residue field.
The residue theorem relocates the function-field dependence; it does not
turn it into number-field places.

## 4. Cartier decomposition is a unit permutation

At a rational prime \(p\), every polynomial has the exact decomposition

\[
 R(U,V)=\sum_{0\le a,b<p}U^aV^b
 R_{a,b}(U^p,V^p).                                          \tag{4.1}
\]

The Cartier maps extract the \((a,b)\)-residue classes of the exponent
lattice.  On the coefficient vector they are a permutation followed by a
partition into blocks.  The combined Cartier frame has determinant
\(\pm1\), no positive \(p\)-adic Smith exponent, and no denominator.  Iterating
over several primes remains a permutation of the same coefficients.  Thus
Cartier gives a clean injective frame but creates exactly zero finite-place
gain.

The familiar Frobenius congruence

\[
 R(U,V)^p\equiv R(U^p,V^p)\pmod p                            \tag{4.2}
\]

does not change this conclusion.  It holds for every integral polynomial,
including those with unit coefficients.  Divisibility of the difference in
(4.2) proves no divisibility of an original \(\eta_{i,j}\).  Dividing the
difference by \(p\) merely normalizes a universal Frobenius error and consumes
the same \(p\)-factor.

## 5. The exact multi-prime threshold and its failure

Suppose a coefficient \(\eta\in\mathbf Z\) has
\(|\eta|\le e^H\).  If independent arithmetic information proved

\[
 \eta\equiv0\pmod p\qquad(p\in\mathcal P),                  \tag{5.1}
\]

then

\[
 \sum_{p\in\mathcal P}\log p>H                              \tag{5.2}
\]

would force \(\eta=0\).  For all \(M_{r,D}\) coefficients, the same prime
product works coefficientwise; there is no additional rank loss.

But neither complex smallness at (3.2), Cartier decomposition (4.1), nor the
tautology (4.2) proves even one congruence (5.1).  The actual certified
finite-place gain is

\[
                         \boxed{0}.                           \tag{5.3}
\]

To evaluate (4.2) at the selected anchor in a finite residue field, one would
need a common algebraic integral model of \(t\) and its reductions.  The
no-ACE anchor is transcendental; choosing unrelated algebraic reductions is
not specialization of the selected complex value and supplies no product
formula linking the places.

## 6. Chow and height consequences

The Hasse--residue frame solves the linear algebra of Note 1866 optimally:

\[
 \text{rank}=M_{r,D},\qquad h(\text{frame})=0,
 \qquad\text{finite-place loss}=0.                           \tag{6.1}
\]

It does not construct a low-height equation.  Note 1872 still forces every
exact degree-\(O(r)\) equation containing \(B_r\) to have normalized height
\(\Omega(r)\).  If the frame coordinates were forced to zero by (2.2), the
result would contradict that height theorem and eliminate the hypothetical
no-ACE anchor.  The absent selected-place gain is therefore precisely where
the conjectural arithmetic enters.

## 7. Verdict

Hasse coefficient extraction and toric residues provide the best possible
dual frame, and Cartier provides a denominator-free multi-prime
decomposition.  Their strength also proves the no-go:

1. the quotient frame has no dimension, height, conjugate, or finite-place
   defect;
2. its comparison with the generic standard-exp anchor lies in
   \(\overline{\mathbf Q}(t)\);
3. Cartier is unimodular and Frobenius divisibility is tautological, so the
   certified selected/finite-place surplus is zero.

Thus the first non-polynomial-shift candidates do not reduce Note 1879's
cost; they bypass that cost only by disconnecting completely from analytic
smallness.  A positive multi-prime route needs a new theorem converting the
same selected complex residual into genuine congruences of its algebraic
Hasse coefficients.

Run

```text
python tools/check-note1882-hasse-residue-cartier.py
```

The checker verifies the Hasse identity frame, translated unitriangular
frame, Cartier permutation/decomposition, Frobenius congruence and its unit-
coefficient counterexample, and the multi-prime forcing threshold.  It does
not provide the missing selected-point-to-congruence theorem or prove ACE or
Schanuel's conjecture.
