# Note 2186. Nested saturated kernels retain both theta and Hankel blocks

## 1. Three row layers

Let (V) be a finite-dimensional column space over a field (K), and let

\[
 A:V\longrightarrow U_\theta\oplus U_H\oplus W       \tag{1.1}
\]

be surjective, with dimensions (k,m,w).  Write its components as
(A_\theta,A_H,A_W).

Assume that columns (c_1,\ldots,c_k) give an invertible theta block

\[
 B_\theta=(A_\theta c_1,\ldots,A_\theta c_k).         \tag{1.2}
\]

Put

\[
 L_1=\ker A_\theta.                                   \tag{1.3}
\]

Choose columns (h_1,\ldots,h_m\in L_1) such that

\[
 B_H=(A_Hh_1,\ldots,A_Hh_m)                           \tag{1.4}
\]

is the desired nonzero product-Hankel block.  Finally put

\[
 L_2=\ker(A_H|_{L_1})=\ker(A_\theta,A_H).             \tag{1.5}
\]

Surjectivity of (A) implies that (A_W|_{L_2}:L_2\to W) is
surjective.  Choose (n_1,\ldots,n_w\in L_2) with invertible image
(D=(A_Wn_1,\ldots,A_Wn_w)).

## 2. Exact double factorization

In the row order ((U_\theta,U_H,W)) and column order ((c,h,n)), the
selected square minor is

\[
 \begin{pmatrix}
 B_\theta&0&0\\
 *&B_H&0\\
 *&*&D
 \end{pmatrix}.                                      \tag{2.1}
\]

Consequently

\[
 \boxed{\det A_{c,h,n}=\det B_\theta\det B_H\det D.} \tag{2.2}
\]

Thus no Cauchy--Binet permutation can bypass either prescribed block.
Note 2136 is the one-layer special case.

For the intended application,

\[
 \det B_\theta=\kappa_A(D_1P(L))^k                 \tag{2.3}
\]

by Note 2134, while (B_H) is the cleared product-moment Hankel matrix of
Note 2168.  Equation (2.2) places the strict Hankel margin and the fixed
relation tangent factor on the same determinant line, which is essential
for the product formula.

## 3. Integral nested lattices

Now let the cleared matrix be integral.  Define the saturated lattices

\[
 \Lambda_1=\ker(A_\theta:\mathbf Z^M\to\mathbf Z^k),
 \qquad
 \Lambda_2=\ker((A_\theta,A_H):\mathbf Z^M
                    \to\mathbf Z^{k+m}).             \tag{3.1}
\]

The first completion cost is

\[
 \operatorname {covol}(\Lambda_1)
 ={\sqrt{\det(A_\theta A_\theta^t)}
   \over\Delta_k(A_\theta)}.                         \tag{3.2}
\]

Inside (Lambda_1), the second cost is the primitive Pluecker norm of
(A_H|_{\Lambda_1}):

\[
 \operatorname {covol}_{\Lambda_1}(\Lambda_2)
 ={\sqrt{\det(B_H^{\rm lat}(B_H^{\rm lat})^t)}
   \over\Delta_m(A_H|_{\Lambda_1})}.                 \tag{3.3}
\]

Here (B_H^{\rm lat}) is the matrix of the restricted map in any
orthonormalized real basis of (Lambda_1\otimes\mathbf R); the quotient
is basis independent.

The cokernel exact sequence of Note 2163 gives prime by prime

\[
 v_p\Delta_{k+m}(A_\theta,A_H)
 =v_p\Delta_k(A_\theta)
 +v_p\Delta_m(A_H|_{\Lambda_1}).                     \tag{3.4}
\]

Thus the two determinantal contents multiply exactly.  There is no second
copy of the theta Pluecker height in the Hankel completion and no
((M-k-m))-fold cofactor charge.

## 4. Exact remaining realization condition

Nested completion solves the global determinant bookkeeping but not the
existence of the prescribed Hankel columns.  The remaining condition is:

> **KHR (kernel Hankel realization).**  The image lattice
> (A_H(\Lambda_1)) contains columns whose matrix, after the already
> declared Cayley/lcm clearing, is a principal or fixed-Ferrers
> product-moment Hankel matrix (B_H), with index and transition height
> (o(m^2)).

Over a field, surjectivity of (A_H|_{L_1}) lets one prescribe any
invertible (B_H).  Over the integral lattice, the obstruction is exactly
the cokernel

\[
 \mathbf Z^m/A_H(\Lambda_1),                          \tag{4.1}
\]

whose determinantal divisor is already the second factor in (3.4).
Therefore KHR is not a vague basis-choice problem: it asks whether the
explicit Hankel columns lie in this image lattice after an
(exp(o(m^2))) common multiplier.

If KHR holds with (k=O(m)), Note 2185 gives a strict all-place inequality;
the determinant in (2.2) is then forced to vanish for all sufficiently
large admissible orders.  The fixed theta relation allows Note 2184 to
convert those zeros into tangency and exceptional descent.

Run

    python tools/check-note2186-nested-kernel-factorization.py

