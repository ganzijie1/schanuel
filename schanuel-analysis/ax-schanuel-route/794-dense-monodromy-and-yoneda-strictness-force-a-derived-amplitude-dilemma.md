# Dense monodromy and Yoneda strictness force a derived-amplitude dilemma

## Status

- **THEOREM:** an exact/t-exact transport of the theta Yoneda extension needs
  a degree-zero coefficient map on its subobject; Note 793 makes that map zero
  for every positive Legendre symmetric power.
- **THEOREM:** a non-t-exact kernel can evade this only through adjacent
  higher cohomology and a connecting morphism, but then preservation of the original
  short exact theta extension is no longer formal.
- **DILEMMA:** t-exact kernels retain the Yoneda class but have no circuit
  coefficient channel; non-t-exact kernels may have a secondary channel but
  must separately prove strict recovery and primitivity of the Yoneda line.
- **TARGET:** an integral amplitude-one correspondence with an injective
  secondary boundary, exact same-minor identification, and positive residual
  Fitting length.

## 1. Exact transport cannot avoid the coefficient map

Let `A,B` be abelian categories and let

\[
 e:\quad0\longrightarrow J\longrightarrow M\longrightarrow P
 \longrightarrow0                                             \tag{1.1}
\]

represent a class in `Ext_A^1(P,J)`.  Let `F:A->B` be exact.  Given
`b:P'->F(P)` and `a:F(J)->L`, the usual transported class is

\[
 a_*b^*F(e)\in\operatorname {Ext}_B^1(P',L).                  \tag{1.2}
\]

If `Hom_B(F(J),L)=0`, every class of the form (1.2) is zero because `a=0`.
There is no alternative Yoneda pushout hidden in exactness: the kernel of the
transported middle object is literally `F(J)`, and changing it to `L`
requires the map `a`.

Apply this with

\[
 J=\operatorname {Sym}^kH,\qquad L=L_{\rm circ},\qquad k>0.  \tag{1.3}
\]

For every nonconstant Legendre pullback, Note 793 proves the horizontal Hom
group is zero.  Hence a t-exact Fourier--Mukai/Poincare transform followed by
an ordinary coefficient projection cannot carry the theta extension to the
circuit extension.

## 2. Where a non-t-exact kernel can hide a map

Let instead

\[
 \Phi:D^b(A)\longrightarrow D^b(B)                             \tag{2.1}
\]

be a derived kernel transform.  Suppose for simplicity that `Phi(J)` has
amplitude `[0,1]`.  Its truncation triangle is

\[
 H^0\Phi(J)\longrightarrow\Phi(J)
 \longrightarrow H^1\Phi(J)[-1]\xrightarrow{+1}.             \tag{2.2}
\]

Applying `Hom(-,L)` gives an exact segment in which a degree-zero map
`Phi(J)->L` can receive a contribution from

\[
 \operatorname {Ext}_B^1(H^1\Phi(J),L).                       \tag{2.3}
\]

Thus non-t-exactness can create a secondary coefficient channel even when

\[
 \operatorname {Hom}_B(H^0\Phi(J),L)=0.                       \tag{2.4}
\]

But (2.3) is new data: it is a boundary class arising from the higher
cohomology of the kernel.  It is not the pure Gauss--Manin projection ruled
out in Note 793.

## 3. Why this does not automatically transport the theta Yoneda line

Applying `Phi` to (1.1) gives a distinguished triangle, not necessarily a
short exact sequence in the heart.  Its cohomology contains the segment

\[
 H^0\Phi(J)\longrightarrow H^0\Phi(M)\longrightarrow H^0\Phi(P)
 \xrightarrow{\partial_e}H^1\Phi(J).                          \tag{3.1}
\]

The boundary `partial_e` can kill, identify, or enlarge the would-be kernel.
Consequently the following statements are independent and must all be
proved:

1. the primitive theta extension class survives under `Phi`;
2. the secondary map (2.3) is nonzero on that same surviving class;
3. the resulting heart-level object has kernel exactly the declared circuit
   line rather than an extra cohomology quotient; and
4. its integral Fitting ideal retains the primitive finite divisor.

This is the precise compatibility tension between Note 538 and Note 793.
Note 538 requires t-exactness/strictness to preserve the primitive Yoneda
line.  Note 793 proves that every t-exact pure coefficient channel to the
circuit line is zero.  Abandoning t-exactness opens (2.3), but forfeits the
automatic short exact sequence needed for the Fitting argument.

## 4. Minimal amplitude-one target

A viable relative kernel must therefore have controlled amplitude exactly
large enough to provide one boundary, but no uncontrolled extra
cohomology.  The minimum target is:

\[
 \Phi(J_\theta)\in D^{[0,1]}(B),                              \tag{4.1}
\]

together with

\[
 \kappa\in\operatorname {Ext}_B^1
       (H^1\Phi(J_\theta),L_{\rm circ})                       \tag{4.2}
\]

such that:

1. `H^0 Phi(J_theta)` has no line quotient, consistently with Note 793;
2. the edge map from the primitive theta class into (4.2) is injective on
   the retained Yoneda direction;
3. the total cone truncates to a short exact circuit extension after one
   declared strict quotient;
4. the complex realization of the edge derivative is the Kronecker
   antidiagonal minor `M_I`; and
5. the integral realization has cross-Fitting length exceeding the circuit
   multiplicity after all Tate, factorial, and source contents are removed.

In Leray language, `H^1` and (4.2) are the cohomological mechanism that
can create the `(1,1)` edge required by Note 587.  In Fourier--Mukai language
they must come from a relative fibre/trace degree, not from the affine
Fourier transform excluded by Note 791.

## 5. Verdict

`CLOSED`: every exact or t-exact direct transport from the positive
Legendre/Eisenstein coefficient system to the circuit line.

`NOT AUTOMATIC`: using a derived kernel or saying "normal function" does not
solve the problem; one must display (4.1)--(4.2) and prove the four strict
cohomology/Fitting compatibilities.

`OPEN`: construct the amplitude-one Poincare/exponential kernel with the
injective secondary boundary in (4.2).  This is the first remaining object
whose type is compatible simultaneously with dense theta monodromy and the
primitive Yoneda requirement.
