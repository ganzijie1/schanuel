# Note 2154. Cross-coordinate Cayley content requires tropical balance at every denominator prime

## 1. Denominator slope vectors

Let \(R_{i,N}\) be algebraic Cayley truncations to \(L_i\).  At a fixed
finite place \(v\), suppose
\[
v(R_{i,N})=-M_Ne_{v,i}+O(\log M_N),qquad e_{v,i}\ge0, \tag{1.1}
\]
where \(M_N=2N-1\).  Notes 2151--2153 give exactly this behavior for
rational Cayley radii, with \(e_{v,i}\) the valuation of the reduced
Cayley denominator.  Odd-lcm terms contribute only \(O(\log M_N)\) at a
fixed prime.

Write the primitive relation as
\[
P(X)=\sum_{\alpha\in A}f_\alpha X^\alpha,qquad
f_\alpha\ne0.                                       \tag{1.2}
\]
Put
\[
h_A(e)=\max_{\alpha\in A}e\cdot\alpha,qquad
F_e=\{\alpha\in A:e\cdot\alpha=h_A(e)\}.             \tag{1.3}
\]

## 2. Unique-face obstruction

**Theorem 2.1.** If \(F_{e_v}=\{\alpha_*\}\) is a singleton, then
\[
\boxed{
v(P(R_{1,N},\ldots,R_{n,N}))
=-M_Nh_A(e_v)+O(\log M_N).}                           \tag{2.1}
\]

Indeed, the \(\alpha\)-term has valuation
\[
-M_Ne_v\cdot\alpha+O(\log M_N).
\]
The unique maximizing exponent gives the unique term of smallest valuation
once \(N\) is large.  The ultrametric inequality is then an equality, so no
cross-coordinate cancellation can remove its linear denominator slope.

Thus a necessary condition for a positive linear Smith/content gain at
the place \(v\) is
\[
\boxed{|F_{e_v}|\ge2.}                                \tag{2.2}
\]
Equivalently, \(e_v\) must lie in the tropical hypersurface of \(P\) with
trivial coefficient valuation.

## 3. The base case \((\log2,\log3)\)

The direct Cayley radii are
\[
x_1={1\over3},\qquad x_2={1\over2}.                   \tag{3.1}
\]
At the prime \(3\), the leading denominator vector is \((1,0)\); at the
prime \(2\), it is \((0,1)\).  Therefore a relation polynomial usable by
the direct Cayley packet must have:

1. at least two monomials on its maximal \(X_1\)-degree face;
2. at least two monomials on its maximal \(X_2\)-degree face.

If either face consists of one monomial, the corresponding prime blocks
all determinant-level recovery of the main Cayley denominator.

## 4. Geometric interpretation and next target

The denominator vectors are divisorial directions of an arithmetic toric
compactification, and (2.2) says that the hypothetical relation must
degenerate nontrivially on every boundary divisor used by the kernel.  This
is an exceptional-intersection condition, not merely a numerical
divisibility coincidence.

A uniform proof cannot assume it.  It must either:

1. choose algebraic Möbius/Cayley coordinates whose finite-place slope
   vectors lie in \(\operatorname{Trop}(P)\); or
2. prove that failure of this tropical balance already yields the desired
   product-formula contradiction, while the balanced case descends to a
   lower-dimensional initial-form relation.

The second option is the natural Ax--Schanuel/exceptional-intersection
route: split by exposed Newton faces and induct on the dimension or support
of the initial form.  The remaining theorem is a compatible choice of
archimedean Cayley kernel and finite-place face descent.

This note proves a necessary tropical condition; it does not yet construct
the balanced coordinates or close the induction.

Run `python tools/check-note2154-tropical-cayley-obstruction.py`.

