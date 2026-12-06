# Naive mixed differencing erases the cross-prime resonance

The full-area operator of Note 2351 has the correct target behavior, but it
cannot be applied to the rational Hadamard rows before their resonance data
is recorded.

At coefficient level `k`, put
\[
 A_m=(P_k(a_m),W_{k-1}(a_m)),\qquad
 B_n=(P_k(b_n),W_{k-1}(b_n)).                        \tag{1}
\]
The four vertex germs `(U,X,Y,Z)` form the tensor row
\[
 A_m\otimes B_n.                                    \tag{2}
\]
Hence the mixed difference is exactly
\[
 D_M(A_m\otimes B_n)
 =(A_{m+1}-A_m)\otimes(B_{n+1}-B_n).                \tag{3}
\]

## 1. The first cell Fitting minor splits completely

Take two consecutive differences on each axis.  The four cell rows make a
`4 by 4` Kronecker block, so
\[
 \boxed{\det C=\det(\Delta A)^2\det(\Delta B)^2.}   \tag{4}
\]
All factors in (4) depend on one axis only.  No structural factor
`2^m3^n-1` remains.

For example, at coefficient level `k=2` and exponents `1,2,3`, the two axis
determinants are
\[
 \det(\Delta A)={96\over49},qquad
 \det(\Delta B)={729\over2704}.                     \tag{5}
\]
The checker verifies the factorization through `k=8`.

Thus the operation that removes the cross Cauchy denominators also removes
the variable-prime resonance content.  Note 2351 by itself is an analytic
contraction, not yet an arithmetic one.

## 2. Correct order of operations

At a resonant vertex, the arithmetic datum is the weight
\[
 R_{mn}=2^m3^n-1,                                   \tag{6}
\]
or equivalently the local two-edge congruence of Note 2347.  This datum must
be retained before taking the mixed-difference quotient.  Algebraically the
next object is a mapping cone involving a weighted operator such as
\[
 D_M\,\operatorname{diag}(R_{mn})                   \tag{7}
\]
(with the appropriate vertex/edge enlargement), rather than `D_M` applied
directly to the separated rational rows.

The order matters:
\[
 \text{record resonance}\ \longrightarrow\
 \text{take mixed boundary}\neq
 \text{take mixed boundary}\ \longrightarrow\
 \text{look for resonance}.                         \tag{8}
\]

The weighted cone must satisfy two competing requirements:

1. retain enough factors of `R_{mn}` to recover variable-prime content;
2. use the unit-Smith mixed difference to contract a positive-area family
   of denominator columns.

This identifies the next exact calculation: compute maximal minors and
Smith data of the weighted mixed-difference cone for small `M`, and infer
whether its determinant is a spanning-forest polynomial, a resultant, or a
new Ferrers product.

Checker: `tools/check-note2352-mixed-difference-kronecker-splitting.py`.
