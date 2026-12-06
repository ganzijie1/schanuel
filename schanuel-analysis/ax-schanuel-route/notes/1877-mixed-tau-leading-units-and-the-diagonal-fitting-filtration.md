# Mixed tau leading units and the diagonal Fitting filtration

## 1. The exact mixed determinant

Fix \(1\le k\le D\), put \(g=1-e^{-V}\), and set
\[
 f_x={e^{xg}-1\over x}.
\]
Let \(K_{D,k}(x)\) be the first \(2D+k\) ordinary jets of
\[
 {V^j\over j!}\ (j<D),\qquad
 f_x{V^j\over j!}\ (j<D),\qquad
 {f_x^2\over2}{V^j\over j!}\ (j<k).                 \tag{1.1}
\]
There is an integral reduced alternant \(\tau_{D,k}\) such that
\[
 \boxed{\det K_{D,k}(x)=\tau_{D,k}(0,x,2x).}           \tag{1.2}
\]

Indeed, form the jet alternant with node-block sizes \((D,D,k)\):
\[
 W_{D,k}(\lambda)=\det J_{2D+k}
 \left(e^{\lambda_i g}{V^j\over j!}\right),
 \quad j<D,D,k\quad(i=0,1,2).                          \tag{1.3}
\]
Matched column subtraction gives the collision divisor
\[
 E_{D,k}=(\lambda_1-\lambda_0)^D
 (\lambda_2-\lambda_0)^k(\lambda_2-\lambda_1)^k.      \tag{1.4}
\]
Its primitive linear factors are pairwise relatively prime, so
\(\tau_{D,k}=W_{D,k}/E_{D,k}\) is integral.  At \(0,x,2x\), Newton
differences change the first \(k\) triples into \(1,f_x,f_x^2/2\), at
cost \((2x^3)^{-k}\), and the other \(D-k\) pairs into \(1,f_x\), at
cost \(x^{-(D-k)}\).  This cancels
\(E_{D,k}(0,x,2x)=2^kx^{D+2k}\), proving (1.2).

## 2. The confluent constant

At \(x=0\), the layers are \(1,g,g^2/2\).  Changing them to
\(1,e^{-V},e^{-2V}\) costs \(2^{-k}\).  The resulting confluent
Vandermonde has nodes \(0,-1,-2\), with multiplicities \((D,D,k)\), so
its only even node difference contributes \(2^{Dk}\).  In the column
orientation (1.1),
\[
 \boxed{\det K_{D,k}(0)=2^{a_{D,k}},\qquad
 a_{D,k}=k(D-1).}                                      \tag{2.1}
\]
The precise homotopy target is therefore
\[
 \boxed{2^{-a_{D,k}}\det K_{D,k}(2z)
       \in1+2z\mathbf Z_2[z].}                         \tag{2.2}
\]
For \(k=D\), this is Note 1874's target.  It remains unproved in all
orders.

## 3. Exact relation to the leading-unit obstruction

Eliminate layer zero in (1.1), and split the remaining rows and columns
as \(D+k\).  If \(A_D(x)\) is the first-layer \(D\)-square and
\(T_D(x)[k]\) the leading \(k\)-square of its Schur tail, then
\[
 \det K_{D,k}(x)=\det A_D(x)\det T_D(x)[k].             \tag{3.1}
\]
The degenerate \(A_D(0)\) is unimodular.  Every positive coefficient
gains a factor two after \(x=2z\), hence
\[
 \det A_D(2z)\equiv1\pmod {2\mathbf Z_2[z]}.            \tag{3.2}
\]
In Note 1875's notation,
\[
 \det Z_D[k]={\det T_D[k]\over
  2^{k(D-1)-k(k-1)/2}}.                               \tag{3.3}
\]
Thus (2.2) is equivalent to the **homotopy-uniform** leading-unit claim
\[
 2^{-k(k-1)/2}\det Z_D(2z)[k]\equiv1\pmod2.            \tag{3.4}
\]
At \(z=1\), it implies the exact first line of Note 1875's (3.4) for
every \(k\).  The converse from one value \(z=1\) to a polynomial
congruence is false in logic; equivalence holds only when the leading-unit
claim is imposed throughout the homotopy.  Leading determinants alone
also do not prove the two bordered-minor bounds.

## 4. The diagonal Taylor/Fitting filtration

For \(a\in\mathbf Z\), define the multiplicative filtration
\[
 \mathcal F_a=\left\{\sum_m c_mx^m:
 v_2(c_m)+m\ge a\text{ for every }m\right\}.            \tag{4.1}
\]
It is exactly the pullback of \(2^a\mathbf Z_2[z]\) under \(x=2z\).
Writing \(\det K_{D,k}(x)=\sum_mP_{D,k,m}x^m\), (2.2) is equivalent to
\[
 P_{D,k,0}=2^{a_{D,k}},\qquad
 v_2(P_{D,k,m})+m\ge a_{D,k}+1\quad(m>0).               \tag{4.2}
\]
For \(k<D\) there is no evenness symmetry, so odd \(m\) must be kept.
The missing theorem is that each fixed-total-excess Plücker packet lies
in (4.2).  Termwise bounds do not establish this.

## 5. The factorial packet is the viable sharp strengthening

There is a more structured sufficient statement.  Define the Hurwitz
packet
\[
 H_{D,k,m}={m!P_{D,k,m}\over2^{a_{D,k}}}.              \tag{5.1}
\]
The exact computations support
\[
 \boxed{H_{D,k,m}\in\mathbf Z\quad\hbox{for all }D,k,m.} \tag{5.2}
\]
Unlike a larger finite scan of (4.2), (5.2) identifies a genuinely
stronger algebraic lemma.  It would prove (2.2), since the coefficient of
\(z^m\) in the normalized determinant is
\[
 {2^mP_{D,k,m}\over2^{a_{D,k}}}
 ={2^m\over m!}H_{D,k,m},qquad
 v_2(2^m/m!)=s_2(m)\ge1\quad(m>0),                    \tag{5.3}
\]
where \(s_2(m)\) is the binary digit sum.

This also predicts a sharp second-layer phenomenon: after subtracting
the constant and dividing by two, the reduction modulo two can be
supported only at powers \(m=2^r\).  The observed supports quoted in the
finite audits obey exactly this restriction.  Their dependence on
\((D,k)\) is the remaining parity of \(H_{D,k,2^r}\), naturally suggesting
a \(2\)-quotient or signed-path involution.

The first positive-excess packet can in fact be evaluated in every
order. For \(1\le k\le D\),
\[
 \boxed{
 H_{D,k,1}
 ={3k\over2}-{3^D\over2}
 \sum_{a=0}^{k-1}(k-a)\binom Da\left(-{2\over3}\right)^a.} \tag{5.4}
\]
Equivalently, all \(k\)'s are encoded by
\[
 \sum_{k\ge1}H_{D,k,1}t^k
 ={t\left(3-3^D(1-2t/3)^D\right)\over2(1-t)^2}.          \tag{5.5}
\]
In particular the coefficient at \(k=D\) vanishes.

Here is an all-order derivation.  At \(x=0\), the three column layers of
\(K_{D,k}(x)\) are the confluent blocks \(b_0,b_1,b_2\). Their
derivatives are respectively \(0,b_2,3b_3\). Jacobi's formula gives
\[
 H_{D,k,1}
 =\operatorname {tr}\!\left(K_{D,k}(0)^{-1}K'_{D,k}(0)\right),
                                                               \tag{5.6}
\]
because \(\det K_{D,k}(0)=2^{k(D-1)}\).  Apply the standard coefficient
form of the confluent Vandermonde inverse: the functional dual to
\(b_rV^j/j!\) is coefficient extraction after division by the product
of the other node factors. Summing its diagonal residues over the
second block gives
\[
 \sum_{k\ge1}S_{D,k}t^k
 ={t\left(3^D(1-2t/3)^D-3\right)\over2(1-t)^2}.          \tag{5.7}
\]
The third-block residues are \(-2S_{D,k}\): the derivative weight is
three rather than one, while subtraction of its two lower confluent
components leaves the factor \(-2\). Hence the two trace contributions
in (5.6) are \(S_{D,k}\) and \(-2S_{D,k}\). Their sum is the negative
of (5.7), proving (5.5); expanding
\((1-2t/3)^D\) and
\((1-t)^{-2}=\sum_{q\ge0}(q+1)t^q\) proves (5.4).

Thus the Hurwitz-integrality conjecture (5.2) is proved for \(m=1\),
although higher excess remains open.

Multiplication by \(m!\) labels the total excess.  In the determinant
expansion it replaces each composition denominator by its multinomial
coefficient.  Thus (5.2) asks for a sign-reversing involution inside one
labeled fixed-total packet, or equivalently a factorial-Schur/Giambelli
proof that
\[
 2^{-a_{D,k}}\det K_{D,k}(x)
\]
belongs to the integral Hurwitz polynomial ring.  This is now the most
economical all-order target; it is not proved here.

The still stronger termwise version is false.  For \((D,k)=(3,1)\), take
layer-one excesses \((0,0,1)\) and layer-two excess \((1)\).  After the
factorial and the coherent odd square-layer weight are included, the
single determinant is
\[
 342=2\cdot171,
\]
whereas \(2^{a_{3,1}}=4\).  Total excess two is the first failure.  Hence
the factorial theorem, if true, still requires cancellation within a
packet.  Requiring every positive \(H_{D,k,m}\) to be even also fails
already at \((D,k,m)=(2,1,1)\), where it equals \(-3\).

## 6. Two other natural strengthenings fail

Divisibility before diagonal substitution is too strong.  The smallest
nontrivial mixed case is
\[
 \det K_{2,1}(x)=2x^4-3x^3+x^2-6x+2.                   \tag{6.1}
\]
Thus \(2^{-1}\det K_{2,1}(x)\notin\mathbf Z_2[x]\), although
\[
 2^{-1}\det K_{2,1}(2z)
 =16z^4-12z^3+2z^2-6z+1\in1+2z\mathbf Z[z].            \tag{6.2}
\]

A square integral comparison with the degenerate matrix also fails.  In
the lexicographically first case \((D,k)=(3,1)\), the \((1,5)\) entry
(zero-based) of \(K_{3,1}(0)^{-1}K_{3,1}(2z)\) is
\[
 -450z^3+660z^2-{135\over2}z.                          \tag{6.3}
\]
The comparison is integral for \((1,1),(2,1),(2,2)\), so (5.3) is the
minimal failure.  Cancellation must occur at determinant or Fitting-ideal
level; entrywise lattice preservation is unavailable.

## 7. Bhargava orderings lose the coefficient target

A Bhargava \(2\)-ordering or Mahler expansion controls values of an
integer-valued polynomial on \(\mathbf Z_2\).  Target (2.2) is a
coefficientwise congruence in \(\mathbf Z_2[z]\), which is stronger.  For
example \(1+z(z-1)\) is odd at every integer but is not the constant
polynomial one in \(\mathbf F_2[z]\).  Integer-valuedness alone is still
weaker: \(1+\binom z2\) changes parity.  A \(2\)-ordering can help only
if its divided differences are lifted back through (4.1); value
interpolation alone forgets the null-polynomial ideal.

## 8. Status

The mixed alternant, confluent constant, Schur identity, and equivalence
(2.2)--(3.4) are all-order statements.  The factorial packet lemma (5.2),
which would imply (4.2), remains open.  It is precisely the leading-unit
invariant missing from Note 1875's Desnanot--Jacobi induction.

Run `python tools/check-note1877-mixed-tau-leading-units.py`.  The checker
audits the structural identities and the two minimal counterexamples;
its small-order packet tests are consistency checks, not an all-order
proof.
