# Pure ambient Pluecker coordinates do not yet purify the jet kernel

## 1. Two different exterior constructions

There are two Pluecker objects in the present route.

1. Notes 1397 and 1402 take a finite Laurent-polynomial source space,
   expand it in an ambient monomial basis, and select one ambient exterior
   coordinate.  Every such coordinate has one total torus weight.
2. Notes 1379 and 1380 take the leaf-jet matrix

   \[
        M_{D,T}(q)=\bigl(D^\alpha f^\beta(q)\bigr)_{\alpha,\beta}
   \]

   and use its maximal minors to obtain a vector in its kernel.

The first statement does not automatically imply that a fixed kernel
minor in the second construction has one torus weight.  The columns
`f^beta` are generally sums of ambient monomials of different weights.

## 2. The Cauchy--Binet interface

In a finite ambient monomial window, write

\[
                         M(q)=J(q)C,                     \tag{2.1}
\]

where `C` is the coefficient matrix of the selected source columns and
`J(q)` evaluates their leaf jets.  For every square column set `A`,
Cauchy--Binet gives

\[
 \det M_A(q)=
   \sum_I \det J_I(q)\det C_{I,A}.                       \tag{2.2}
\]

Each fixed ambient minor `det C_(I,A)` belongs to a definite target-weight
line after translation, as in Note 1402.  But the sum in (2.2) may contain
several nonzero `I` of different total weights.  A kernel Pluecker
coordinate is then a genuine sum of characters.

Consequently a direct passage from Note 1402 to the arithmetic jet kernel
requires an additional theorem of one of the following forms:

* a unique ambient index set `I` survives in (2.2);
* every surviving `I` has the same total torus weight;
* a primitive SAGBI/initial degeneration makes one `I` the strict leading
  term and quantitatively controls all others.

## 3. A minimal mixed-weight counterexample

Take one additive and one multiplicative variable and

\[
 f_0=x+y-1,\qquad f_1=x+2y-2,
 \qquad D=\partial_x+y\partial_y.                        \tag{3.1}
\]

For source columns `(1,f_0,f_1)` and jets `(1,D)`, the matrix is

\[
 M(x,y)=
 \begin{pmatrix}
 1&f_0&f_1\\
 0&1+y&1+2y
 \end{pmatrix}.                                         \tag{3.2}
\]

Its signed maximal-minor kernel vector is

\[
 a=(xy-y+1,\;-(1+2y),\;1+y).                            \tag{3.3}
\]

Every displayed nonconstant coordinate mixes torus weights zero and one.
Under translation `(x,y)->(x+z,uy)`, for example,

\[
 a_0\longmapsto uy(x+z-1)+1.                            \tag{3.4}
\]

No multiplication by one Laurent character `u^(-b)` removes the `u`
dependence from both terms.  At the common zero `(x,y)=(0,1)`, the
logarithmic Jacobian has rank one and (3.3) specializes to a genuine
nonzero cofactor vector, so the mixing is not caused by rank failure.

On the other hand, the ambient source space is simply
`span(1,x,y)` and has a primitive leading monomial wedge.  Thus ambient
leading-coordinate purity and kernel-coordinate purity are genuinely
different assertions.

## 4. Revised status of the inexpensive complete border

The `O(N_D log D)` ledger in Note 1403 remains a correct conditional
calculation for a complete family of pure-weight one-pivot ambient
coordinates.  It does **not** yet apply to the actual kernel minors of
`M_(D,T)`.

The missing bridge is now the following filtered Cauchy--Binet statement:

\[
 \boxed{\begin{minipage}{0.82\linewidth}
 For every required spatial border relation, the corresponding jet-kernel
 minor has a unique primitive initial ambient term (or a single total
 torus weight), with additive degree `O(D)` and controlled lower terms.
 \end{minipage}}                                        \tag{4.1}
\]

Only after (4.1) is proved can the pure-character balancing of Note 1402
be applied to the true arithmetic auxiliary coefficients.  This is also
where a SAGBI degeneration, rather than singularity theory alone, would
enter.

## 5. Verification

`tools/check-jet-kernel-weight-mixing.py` verifies the cofactor identity,
rank at `(0,1)`, mixed torus weights after translation, and the primitive
ambient coefficient wedge for the example (3.1).
