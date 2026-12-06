# Baker forces the circuit cofactor map to move

## 1. Statement

Let \(W\) be the minimal defect-one circuit of Note 430 and let

\[
 \kappa_W:W\dashrightarrow\mathbb P^{n-1}              \tag{1.1}
\]

be its logarithmic cofactor map, defined by the one-dimensional kernel of

\[
 \overline{\mathbb Q}(W)^n\longrightarrow
 \Omega^1_{\overline{\mathbb Q}(W)/\overline{\mathbb Q}},
 \qquad e_i\longmapsto \frac{dy_i}{y_i}-dx_i.          \tag{1.2}
\]

### THEOREM 1.1

The rational map \(\kappa_W\) is nonconstant.

Thus the constant algebraic direction left open in Note 431 cannot occur.
In particular, the regulator alternative isolated in Note 432 is a valid
intermediate implication but not a surviving branch of a minimal Schanuel
counterexample.

## 2. Baker's exact input

We use the following qualitative form of Baker's theorem.

### BAKER--III

A nonvanishing linear form, with algebraic coefficients, in fixed
determinations of logarithms of nonzero algebraic numbers cannot be
algebraic.  Moreover, logarithms of algebraic numbers that are linearly
independent over \(\mathbb Q\) are linearly independent over
\(\overline{\mathbb Q}\).

The first sentence is the precise strengthening needed below: mere
\(\overline{\mathbb Q}\)-linear independence would only exclude a zero
right-hand side, whereas the geometric differential relation integrates to
an arbitrary algebraic constant.

## 3. Proof of Theorem 1.1

Suppose that \(\kappa_W\) is constant.  Since the constant field of
\(K=\overline{\mathbb Q}(W)\) is \(\overline{\mathbb Q}\), choose a nonzero
constant generator

\[
 c=(c_1,\ldots,c_n)\in\overline{\mathbb Q}^{,n}       \tag{3.1}
\]

of the kernel in (1.2).  Then

\[
 \sum_i c_i\left(\frac{dy_i}{y_i}-dx_i\right)=0.       \tag{3.2}
\]

Let

\[
 L_y=\{m\in\mathbb Z^n:y^m\in\overline{\mathbb Q}^*\}
\]

be the constant-character lattice.  Lemma 1.1 of Note 432, proved by
comparing logarithmic and exact poles on a normal projective model, gives

\[
 c\in L_y\otimes_{\mathbb Z}\overline{\mathbb Q}.      \tag{3.3}
\]

Choose a \(\mathbb Z\)-basis \(m_1,\ldots,m_r\) of \(L_y\) and write

\[
 c=\sum_{j=1}^r\alpha_jm_j,
 \qquad \alpha_j\in\overline{\mathbb Q},               \tag{3.4}
\]

with not all \(\alpha_j\) zero.  The pole argument in that same lemma also
shows that

\[
 f=\sum_i c_ix_i\in\overline{\mathbb Q}.               \tag{3.5}
\]

At the selected point \(p=(a,e^a)\), put

\[
 u_j=m_j\mathbin{\cdot}a,
 \qquad
 q_j=e^{u_j}=y^{m_j}(p)\in\overline{\mathbb Q}^*.       \tag{3.6}
\]

The \(u_j\) are \(\mathbb Q\)-linearly independent.  Indeed, if
\(\sum_jr_ju_j=0\), then \(v=\sum_jr_jm_j\ne0\) because the \(m_j\) are
independent, while \(v\mathbin{\cdot}a=0\) contradicts the
\(\mathbb Q\)-linear independence of \(a_1,\ldots,a_n\).  They are therefore
\(\overline{\mathbb Q}\)-linearly independent by Baker's theorem.  Hence

\[
 \Lambda=\sum_j\alpha_ju_j\ne0.                        \tag{3.7}
\]

But evaluating (3.5) at \(p\) gives

\[
 \Lambda=f(p)=f\in\overline{\mathbb Q}.                \tag{3.8}
\]

BAKER--III says that the nonzero linear form \(\Lambda\) is not algebraic,
contradicting (3.8).  Therefore \(\kappa_W\) is nonconstant. \(\square\)

## 4. A curve with two-sided cofactor-height control

### COROLLARY 4.1

There is an irreducible curve \(C\subset W\), defined over
\(\overline{\mathbb Q}\), such that \(\kappa_W|_C\) is nonconstant.  After
normalizing the projective closure of \(C\) and the curve
\(\overline{\kappa_W(C)}\), the induced map of curves is finite.  For
compatible ample logarithmic heights one consequently has

\[
 h(\kappa_W(z))\ll_W h_C(z)+1,
 \qquad
 h_C(z)\ll_W h(\kappa_W(z))+1                          \tag{4.1}
\]

for algebraic points \(z\) in that open curve.

### Proof

The arity is \(n\ge2\), since the one-variable case of Schanuel follows from
Hermite--Lindemann; hence \(\dim W\ge1\).  Resolve the indeterminacy by
\(\pi:\widetilde W\to W\).  Since the cofactor image has positive dimension,
choose a complete-intersection curve \(\widetilde C\) on the resolved model
that is contracted by neither \(\pi\) nor the resolved cofactor map.  Let
\(C\) be its image in \(W\), and normalize the projective closures of \(C\)
and \(\kappa_W(C)\).  The resulting nonconstant morphism of projective
curves is finite.

The first bound in (4.1) is functoriality of heights for this fixed morphism.
The second follows because the pullback of an ample divisor from the image
curve has positive degree and is therefore ample on the normalized source
curve; heights attached to two ample divisors on a projective curve are
linearly comparable.  If affine opens are desired, delete a finite set from
the target together with its complete inverse image. \(\square\)

This does not produce a curve through the selected generic point \(p\), nor
does it propagate the exponential collision to algebraic points.  It does
show that once a suitable algebraic specialization curve is constructed,
the primitive cofactor line costs only a linear moving-base height.  The
sublinear or slope-sharp saving demanded by Note 314 must still come from the
mixed interpolation determinant.

## 5. Consequence for theta and exceptional intersections

There is now only one universal cofactor branch:

\[
 \boxed{\text{the logarithmic cofactor/Pluecker line moves algebraically}.}
                                                               \tag{5.1}
\]

Therefore a fixed regulator block or an external theta tensor cannot be the
universal amplifier.  A valid multilevel theta construction must contract
its Gauss--Manin moments with the varying cofactor coordinates before taking
primitive source saturation.  Corollary 4.1 bounds the new height cost, but
the following two gates remain open:

1. a mixed source Smith estimate retaining a strict finite-place surplus;
2. arithmetic selected-sheet specialization preserving the high-order
   exponential collision.

The signed checkerboard estimate of Notes 424--429 belongs to the first
gate.  The finite circuit norm target of Note 408 belongs to the second.

## Reference

- A. Baker, *Linear forms in the logarithms of algebraic numbers (III)*,
  Mathematika 14 (1967), 220--228,
  https://doi.org/10.1112/S0025579300003843.
