# A cofactor ratio is an etale circuit coordinate

## 1. Cofactor-adapted Noether normalization

Let \(W\), \(p=(a,e^a)\), and

\[
 \kappa_W=[C_1:\cdots:C_n]:W\dashrightarrow\mathbb P^{n-1}
\]

be as in Notes 430--433.  Put \(d=\dim W=n-1\).

### THEOREM 1.1

After relabelling two cofactor coordinates, there are rational functions

\[
 t_1=\frac{C_i}{C_j},\quad t_2,\ldots,t_d
 \in\overline{\mathbb Q}(W)                            \tag{1.1}
\]

such that:

1. \(t_1\) is nonconstant and \(dt_1,\ldots,dt_d\) form a basis of
   \(\Omega^1_{\overline{\mathbb Q}(W)/\overline{\mathbb Q}}\);
2. the map
   \[
   \tau=(t_1,\ldots,t_d):W\dashrightarrow\mathbb A^d  \tag{1.2}
   \]
   becomes finite etale after restricting source and target to nonempty
   \(\overline{\mathbb Q}\)-open sets containing the generic selected
   point;
3. on the chart \(C_j\ne0\), the normalized cofactor vector has one exact
   base coordinate,
   \[
   \frac1{C_j}(C_1,\ldots,C_n)
   =\left(\ldots,t_1,\ldots,1,\ldots\right),           \tag{1.3}
   \]
   and every other entry is algebraic over
   \(\overline{\mathbb Q}(t_1,ldots,t_d)\).

### Proof

By Note 433, \(\kappa_W\) is nonconstant.  Hence on some projective chart
there is a nonconstant ratio \(t_1=C_i/C_j\).  The point \(p\) is
\(\overline{\mathbb Q}\)-generic, so it belongs to the open chart where the
ratio is regular.  In characteristic zero, \(dt_1\ne0\).  Extend \(dt_1\) to
a basis of the differential space by rational functions
\(t_2,\ldots,t_d\).  Then \(t_1,ldots,t_d\) are a separating
transcendence basis, so

\[
 \overline{\mathbb Q}(W)/
 \overline{\mathbb Q}(t_1,ldots,t_d)                  \tag{1.4}
\]

is finite separable.  Spreading (1.4) out and deleting its branch and pole
divisors makes (1.2) finite etale.  A generic point avoids every deleted
\(\overline{\mathbb Q}\)-divisor.  Formula (1.3) is the definition of
\(t_1\), and the remaining ratios lie in the finite extension (1.4).
\(\square\)

## 2. Arithmetic specializations and height

Let \(b\in\mathbb A^d(\overline{\mathbb Q})\) avoid the deleted divisors.
Every point \(z\in\tau^{-1}(b)\) is algebraic, and

\[
 \frac{C_i(z)}{C_j(z)}=b_1.                            \tag{2.1}
\]

Let \(X_\tau\) be the normalization of \(\mathbb P^d\) in
\(\overline{\mathbb Q}(W)\), and use the ample height pulled back from
\(\mathbb P^d\).  Finite-map functoriality gives

\[
 h_{X_\tau}(z)\asymp_W h(b)+1,
 \qquad
 h(\kappa_W(z))\ll_W h(b)+1.                           \tag{2.2}
\]

The reverse comparison for the complete cofactor height holds after the
curve restriction of Corollary 4.1 in Note 433.  Heights on an arbitrary
birational compactification are not being identified here.  Thus primitive
cofactor normalization contributes a fixed linear moving-base cost on the
chosen finite model; it is not an uncontrolled new height.

Analytically, the etale inverse theorem selects one local lift \(z(b)\)
near \(p\) when \(b\) is close to \(\tau(p)\).  Since
\(y_i(p)=e^{x_i(p)}\),

\[
 y_i(z(b))-e^{x_i(z(b))}=O(\|b-\tau(p)\|).             \tag{2.3}
\]

This supplies selected-sheet smallness.  It does not make the other finite
lifts small, so it does not by itself make the algebraic norm of an
interpolation determinant small.  The norm obstruction of Note 408 remains.

## 3. Why the special theta point cannot be transported universally

The level-four theta packet in Notes 383--425 is metrically controlled at
the special numerical point

\[
 \lambda=-\frac12.                                    \tag{3.1}
\]

For a general minimal circuit, the natural moving parameter supplied by
Theorem 1.1 is

\[
 \lambda=t_1=\frac{C_i}{C_j}.                          \tag{3.2}
\]

Its value \(t_1(p)\) is transcendental: if it were algebraic, genericity of
\(p\) would force the nonconstant rational function \(t_1-t_1(p)\) to
vanish identically.  No fractional-linear transformation defined over
\(\overline{\mathbb Q}\) can send this transcendental value to \(-1/2\),
because solving

\[
 \frac{At_1(p)+B}{Ct_1(p)+D}=-\frac12,
 \qquad A,B,C,D\in\overline{\mathbb Q},                \tag{3.3}
\]

with nonzero determinant would make \(t_1(p)\) algebraic.

### BARRIER 3.1 (fixed theta target)

The positivity and contraction proved at \(\lambda=-1/2\) cannot be moved
to an arbitrary circuit cofactor by an algebraic recentering.  Therefore the
special \((\log2)(\log3)\) theta block is not a universal carrier, even
after the geometric cofactor interface has been constructed.

## 4. The variable-theta target

A universal multilevel theta argument must use one of the following stronger
inputs.

1. **Uniform spectral control:** prove a usable metric bound for the signed
   primitive determinant on the cofactor image.  Note 435 shows that bare
   nonvanishing already holds at the generic selected value in every weight.
2. **Multicentre metric cancellation:** evaluate at algebraic
   specializations of \(t_1\) so that large carrier norms cancel in their
   joint determinant, while retaining the selected-sheet collision in the
   joint norm.
3. **Intrinsic Gauss--Manin carrier:** replace the fixed level-four family by
   a connection constructed from the varying cofactor line itself, so no
   external identification of \(t_1\) with a prescribed modular point is
   needed.

In all three cases the integral packet must be formed only after inserting
the cofactor line (1.3); otherwise Note 428's product-formula cancellation
returns.  Theorem 1.1 closes the algebraic coordinate interface, and Note 435
removes theta-zero avoidance.  The remaining problem is a variable
metric/Smith estimate plus the finite-norm selected-sheet estimate.
