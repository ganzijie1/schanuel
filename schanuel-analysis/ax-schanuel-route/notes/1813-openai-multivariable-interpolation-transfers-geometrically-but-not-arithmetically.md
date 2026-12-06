# Note 1813. OpenAI multivariable interpolation transfers geometrically but not arithmetically

## 1. Scope and source boundary

This note extracts the two reusable mechanisms from OpenAI's September 24,
2026 manuscript *The irrationality exponent of pi is 2* and tests them
against Note 1808's curve

\[
 (Y(z),X(z))=(e^z,\log(1+z)).                         \tag{1.1}
\]

The source is the editable proof in
`openai/math/.../build/sections/{interpolation,determinant}.tex`, not only
the introduction.  The claims below concern the displayed manuscript; they
are not an independent verification of its headline theorem.

There are three distinct questions:

1. can one generate the required local mixed jets;
2. do equal transverse labels still give the determinant's quadratic
   Taylor-collision saving;
3. is a nonzero minor a nonzero element of a fixed number-field lattice?

The answer is respectively **yes locally**, **yes analytically**, and
**not with the presently proposed centers**.  The third answer is the
decisive obstruction.

## 2. The exact separated-weight interpolation theorem

Let

\[
 \mathcal P_W(H)=\langle Y^hX^\alpha:
 w_0h+\sum_{i=1}^m w_i\alpha_i\le H\rangle_{\mathbf C}
\]

and let \(\mathcal J_V(H)\) be the quotient of
\(\mathbf C[[t,u_1,\ldots,u_m]]\) by all monomials of
\(V\)-weight at least \(H\).  OpenAI's Theorem
`geom:interpolation` has the following full hypotheses and conclusion.

Fix \(m,K\ge1\), positive rationals \(w_0,v_0,\theta\), with

\[
 0<\theta<1,\qquad K\theta^m<1,
 \qquad K(w_0/v_0)\theta^m<1.                         \tag{2.1}
\]

There are successive lower thresholds for positive rational
\(w_1,\ldots,w_m\).  The threshold for \(w_i\) depends only on the fixed
data and earlier weights, not on the centers.  Put

\[
 W=(w_0,w_1,\ldots,w_m),\qquad
 V=(v_0,w_1/\theta,\ldots,w_m/\theta).                 \tag{2.2}
\]

For arbitrary centers

\[
 a_j=(1,c_{j1},\ldots,c_{jm}),\quad 0\le j<K,          \tag{2.3}
\]

such that \(c_{0i},\ldots,c_{K-1,i}\) are pairwise distinct for every
\(i\), the map

\[
 P\longmapsto
 \left(P(1+t,(c_{ji}+u_i+\log(1+t))_i)\right)_j       \tag{2.4}
\]

from \(\mathcal P_W(H)\) onto
\(\bigoplus_{j<K}\mathcal J_V(H)\) is surjective for every sufficiently
large, sufficiently divisible \(H\).  Divisibility depends only on the
weights; the final size threshold may depend on the centers.

Thus this is much stronger than a dimension count.  Its source and target
have full weighted-simplex shapes, with leading dimensions

\[
 {H^{m+1}\over(m+1)!w_0\prod_iw_i},\qquad
 {K\theta^mH^{m+1}\over(m+1)!v_0\prod_iw_i}.          \tag{2.5}
\]

## 3. What proves the theorem: multiplicity, curves, and separation

The local lemma `geom:multiplicity` is useful independently.  Give affine
coordinates degree weights \(\rho_a\), and a commuting analytic frame
\(D_b\) costs \(\kappa_b\).  If weighted-degree-\(N\) polynomials vanish,
together with every derivative of cost below \(\varepsilon N\), on a
codimension-\(k\) component \(Z\), then for every coordinate normal basis
\(A\) and frame normal basis \(B\),

\[
 \prod_{a\in A}\rho_a
 \le 2k!\,\varepsilon^{-k}\prod_{b\in B}\kappa_b.    \tag{3.1}
\]

The proof compares the length of a weighted monomial simplex with a
weighted Bezout upper bound.  It is uniform in the equations, component,
and analytic frame.

The global input is the curve inequality.  With a small fixed
\(\sigma>0\), the weights are chosen successively so that

\[
 \prod_{a\in A}w_a>C_*\prod_{b\in B}v_b              \tag{3.2}
\]

whenever the largest positive index in \(A\triangle B\) belongs to
\(A\).  This is the precise center-independent separated-scale condition.
For every integral algebraic curve \(C\), define its weighted pole degree
\(\deg_W C\), and at a branch \(P\) through \(a_j\) define

\[
 h_P=\min\left\{
 {\operatorname{ord}_P(Y-1)\over v_0},
 {\operatorname{ord}_P(X_i-c_{ji}-\log Y)\over v_i}
 \right\}.                                             \tag{3.3}
\]

The proved inequality is

\[
 \deg_W C\ge(1+\sigma)\sum_{P\mapsto a_j}h_P.        \tag{3.4}
\]

The common degree-preserving commuting frame is

\[
 D_0=Y\partial_Y+\sum_i\partial_{X_i},\qquad
 D_i=\partial_{X_i}.                                   \tag{3.5}
\]

Derivative persistence plus (3.1)--(3.2) forces an obstruction component
to satisfy \(dX_i=dY/Y\).  On a complete algebraic curve, \(dY/Y\) has a
nonzero residue at a zero or pole of nonconstant \(Y\), whereas the exact
differential \(dX_i\) has zero residue.  Hence \(Y\) is constant.  A second
separated-weight argument in the fiber finishes (3.4).  An ordinary blowup
of the finite-center jet ideal then turns (3.4) into ampleness and Serre
vanishing, yielding (2.4).  This curve-multiplicity step, not dimension
counting, is the hard geometric content.

## 4. The exact quadratic-saving lemma

The determinant uses all rows

\[
 \rho=(j,s,\beta),\qquad
 v_0s+w\beta/\theta<H,                                  \tag{4.1}
\]

and weighted-simplex columns \(P=Y^hX^\alpha\).  Its size is

\[
 M\sim {K\theta^mH^{m+1}\over
 (m+1)!v_0\prod_iw_i}.                                  \tag{4.2}
\]

After exact translation to periods, a row with transverse label \(a\)
tests the same entire vector function

\[
 f_{a,P}(z)=[u^a]P(e^z,z+u_1,\ldots,z+u_m).             \tag{4.3}
\]

OpenAI's Lemma `det:collision` says that if \(n_a\) translated rows have
label \(a\), then, uniformly in all row and selected-column choices,

\[
 |\det T|\le
 \exp\left\{-{\log2\over4}\sum_a n_a^2
       +MH(E_{\rm hol}+\rho_H)\right\},                \tag{4.4}
\]

where

\[
 E_{\rm hol}={100K\over w_0}+{\log2\over v_0}
              +{\log(200K)\over w_*},\qquad \rho_H\to0. \tag{4.5}
\]

Indeed, Taylor-expand each \(f_a\) on a common disk.  Two determinant rows
with the same pair \((a,d)\) have identical coefficient vectors, so every
nonzero term uses distinct Taylor degrees inside each \(a\)-group.  Their
sum is at least \(\binom{n_a}{2}\).  Half of the Cauchy decay pays this
cost and half sums the remaining series.  This is the complete source of
the quadratic saving.

If at least \(\eta M\) rows lie among the
\(D_A(H)\sim(AH)^m/(m!\prod_iw_i)\) low labels, then

\[
 \sum_an_a^2\ge{\eta^2M^2\over D_A(H)}
 =MH\left({\eta^2K\theta^m\over(m+1)v_0A^m}+o(1)\right). \tag{4.6}
\]

This is the dimension-drop mechanism: rows have \(m+1\) indices, analytic
types only \(m\).

## 5. Mapping to the mixed exp--log curve

At a source center \(z=a\ne-1\), put

\[
 y_a=e^a,\quad x_a=\log(1+a),\quad
 Y=y_a(1+t),
\]

so that \(z=a+\log(1+t)\).  The mixed curve has the local form

\[
 X=x_a+u+\phi_a(t),\qquad
 \phi_a(t)=\log\left(1+{\log(1+t)\over1+a}\right).     \tag{5.1}
\]

Here \(\phi_a(0)=0\) and \(\phi_a'(0)=1/(1+a)\ne0\).  Thus the local
jet coordinates are perfectly regular.  Moreover, for every polynomial
column \(P(Y,X)\),

\[
 f_{b,P}(z)=[u^b]P(e^z,\log(1+z)+u)                    \tag{5.2}
\]

is holomorphic on any common simply connected neighborhood avoiding
\(-1\).  Rows with the same \(b\) test the same vector function.  The proof
of (4.4) uses only a common Cauchy domain and therefore applies verbatim,
with changed radius constants.  Entireness is convenient in the pi paper,
but is not logically required for the finite-center collision lemma.

What does **not** transfer verbatim is Theorem (2.4).  The germs
\(\phi_a\) vary with the centers, and there is no common polynomial
degree-preserving frame analogous to (3.5) in the two ambient coordinates
\((Y,X)\).  One may algebraize the chain by adjoining

\[
 Z=1+z,qquad (Y,Z,X)=(e^z,1+z,\log(1+z)),              \tag{5.3}
\]

whose leaf field is

\[
 D=Y\partial_Y+\partial_Z+Z^{-1}\partial_X.            \tag{5.4}
\]

This is rational rather than polynomial; clearing \(Z\) changes degree and
commutation ledgers.  A new curve inequality for this two-stage logarithmic
chain is plausible, but it is not OpenAI's theorem and has not been proved
here.

## 6. A precise mixed jet-surjectivity lemma that is already provable

The following local and finite-center statement needs no conjectural zero
estimate.

**Lemma (finite mixed CRT jets).**  Let \(a_0,\ldots,a_{K-1}\ne-1\) give
distinct points \(p_j=(e^{a_j},\log(1+a_j))\in\mathbf C^2\), with fixed
branches.  For \(D\ge0\), the polynomial evaluation map onto the direct
sum of mixed local packets

\[
 P\longmapsto
 \left(P\bigl(e^{a_j}(1+t),x_{a_j}+u+\phi_{a_j}(t)\bigr)
       \bmod(t,u)^{D+1}\right)_{j<K}                   \tag{6.1}
\]

is surjective if polynomials of total degree at most

\[
 (K+1)(D+1)-2                                             \tag{6.2}
\]

are allowed.  For \(K=1\), degree \(D\) is enough and (6.1) is an
isomorphism between spaces of dimension \(\binom{D+2}{2}\).

**Proof.**  At one center, affine translation and scaling identify the
completed local ring with \(\mathbf C[[T,U]]\).  The substitution
\(T=t\), \(U=u+\phi_a(t)\) is a filtered automorphism because
\(\phi_a\in t\mathbf C[[t]]\).  Hence degree-\(D\) polynomials give every
class modulo \((t,u)^{D+1}\).

For several centers choose an affine linear form \(L\) separating the
points.  Univariate Hermite CRT supplies polynomials \(E_j(L)\), of degree
at most \(K(D+1)-1\), congruent to one modulo \(\mathfrak m_j^{D+1}\)
and to zero modulo every other \(\mathfrak m_i^{D+1}\).  Multiply these by
degree-\(D\) representatives of the local packets and sum.  The resulting
degree is bounded by (6.2).  Composition with the filtered local changes
gives (6.1).  \(\square\)

This proves genuine mixed jet generation, but it is not asymptotically
optimal: its source degree pays a factor comparable to \(K\).  It therefore
does not replace the weighted curve inequality needed for the sharp
full-simplex determinant.

## 7. The arithmetic failure is after nonvanishing

For pi, the rational centers \(r_i=2ip_i/q_i\), truncated logarithms, and
exact periods provide

\[
 q_i j r_i=2ijp_i\in\mathbf Z[i],qquad e^{2\pi i j}=1. \tag{7.1}
\]

Consequently a nonzero interpolation minor becomes a nonzero Gaussian
integer after explicit diagonal denominator clearing.  This gives an
Archimedean lower bound.

For (1.1), a shifted center contributes both

\[
 e^{a_j},\qquad \log(1+a_j).                             \tag{7.2}
\]

At a nonzero algebraic center, Lindemann--Weierstrass makes \(e^{a_j}\)
transcendental.  At exponential-period centers \(a_j=2\pi i j\), the first
coordinate is algebraic but no fixed-number-field control of
\(\log(1+2\pi i j)\) is available.  Normalizing each local germ by
\(e^{a_j}\) and subtracting \(\log(1+a_j)\) proves complex rank, but inserts
those same constants into the global row and column transformations.

Therefore the minor supplied by either a future sharp curve theorem or the
finite CRT lemma is generally a nonzero complex number, not a nonzero
algebraic number with controlled height.  No Liouville lower bound follows.
This is exactly the arithmetic-anchor failure identified abstractly in
Note 1413, now for the concrete pair of Note 1808.

The collision estimate does not repair this.  It gives an analytic upper
bound for a determinant already known to be nonzero; a contradiction needs
an independent arithmetic lower bound.  Functional algebraic independence
of \(e^z\) and \(\log(1+z)\) likewise proves only that some complex minor is
nonzero.

## 8. Verdict and next theorem

The reusable pieces are:

* the full weighted-simplex row/type ledger;
* local mixed jet coordinates and finite CRT surjectivity;
* the repeated-Taylor-degree bound \(\sum\binom{n_a}{2}\);
* the low-type/high-translation-error dichotomy, provided a genuine small
  translation parameter can be manufactured.

The non-reusable pieces are:

* the common degree-preserving logarithmic frame (3.5);
* the exact-period identity \(e^{2\pi i j}=1\) simultaneously with
  number-field centers for every other coordinate;
* Gaussian-integral denominator clearing and hence the determinant lower
  bound.

The next honest target is thus not another dimension count.  It is either

1. a weighted curve inequality for the lifted three-coordinate chain
   (5.3), **plus** an arithmetic family of centers at which its complete
   jet matrix lies in a controlled number field; or
2. a parameter norm/trace that turns the nonzero complex determinant into
   a nonzero algebraic integer while preserving the \(O(H)\) collision
   gain per row.

Without that arithmetic descent, OpenAI's geometry and determinant
antisymmetry materially strengthen Note 1808's rank side but do not improve
its specialization slope toward algebraic independence of \(e\) and
\(\log2\).

## 9. Finite verification

Run

```text
python tools/check-openai-mixed-jet-map.py
```

The standard-library exact-rational checker constructs (6.1) at one center
for total orders through eight and for three rational values of
\(1/(1+a)\).  It verifies the source/target dimension
\(\binom{D+2}{2}\) and full rank.  It checks only the finite local map,
not the multi-center weighted curve theorem or an arithmetic lower bound.
