# Note 2242. A scalar relation circuit is too thin; the coupled Catalan--Hankel amplifier is essential

## 1. The missing factor of H

Let \(M_H\) be the reference determinant size. Its arithmetic and
analytic ledgers have scale

\[
 M_HH.                                              \tag{1.1}
\]

A fixed truncation tuple \(\mathbf N\) gives a normalized relation
coordinate of fixed size \(\varepsilon_{\mathbf N}\). Even if one could
place it on \(cM_H\) independent rows, its total gain would be only

\[
 cM_H\log(1/\varepsilon_{\mathbf N})=O(M_H),        \tag{1.2}
\]

which is lower order than (1.1). Letting the scalar ABP size grow with
\(H\) does not automatically fix this: a circuit of size \(N\) consumes
\(O(N)\) auxiliary pivots for only \(O(N)\) logarithmic gain, so packing
it still gives \(O(M_H)\).

The adjugate character cancellation of Note 2241 is exact for one packet,
but repeating a global adjugate exposure on every row repeats a global
\(\det(B_H)\) character and is not a local full-scale amplifier.

## 2. Required quadratic packet gain

Take packets of width \(m\). If each packet gives a strict determinant
gain

\[
 \eta m^2+o(m^2),\qquad\eta>0,                     \tag{2.1}
\]

and the row space contains \(\asymp M_H/m\) disjoint packets, then the
aggregate gain is

\[
 \frac{M_H}{m}\eta m^2
 =\eta M_Hm.                                        \tag{2.2}
\]

Choosing \(m\asymp H\) gives exactly the required scale \(M_HH\).
This is why a Catalan/Hankel alternant, rather than a scalar Padé value,
is structurally necessary.

## 3. What survives from the earlier beta machine

The internal beta/Hankel calculations of Notes 2210--2218 established:

1. explicit nonzero Hankel determinants and their Vandermonde-square
   integral representation;
2. a strict quadratic archimedean capacity term;
3. exact lcm/Smith-content accounting for the redundant packet;
4. uniform transfer of the reference every-selection collision bound.

Notes 2219--2223 correctly rejected the proposed *application* because
an isolated block containing \(\log2\) cannot be a block of an algebraic
matrix. They did not invalidate the Hankel determinant identities.

Notes 2231, 2232 and 2240 now supply a different input:

\[
 \frac{D_i}{V_i}=a_i^{-|A|}-1                     \tag{3.1}
\]

is an algebraic Pluecker/adjugate coordinate of the same reference
matrix. Homogeneous truncated logarithm moments built from \((D_i,V_i)\)
are therefore algebraic compound coordinates. The Catalan packet can in
principle be coupled to the reference determinant without inserting a
transcendental period block.

## 4. Updated main arithmetic gate

The active gate is the **Pluecker--Kummer Hankel amplification theorem
(PKHA)**:

1. form a width-\(m\) beta/Hankel packet from the homogeneous Pluecker
   logarithm moments on an adapted Kummer edge;
2. attach the polynomial relation \(P(L)=0\) as the shifted-Ferrers border
   of Note 2221, using the sparse ABP only to control the exact border and
   its sign;
3. prove the resulting packet is nonzero after Cartesian choices of the
   truncation offsets;
4. install \(M_H/m\) local packets without repeating a global adjugate
   determinant character;
5. retain the strict \(\eta m^2\) gain at every embedding through the
   finite edge-union module of Note 2239;
6. show that pivot-reservoir sharing pays every center factor and lcm once.

With \(m=cH\), PKHA would produce a same-scale strict term in the
all-place ledger. The scalar ABP/SPCG work remains necessary for the
border algebraicity and nonvanishing, but PKHA is the missing amplifier.

## 5. Geometric meaning

The fixed Kummer edge is the arithmetic replacement for the absent
positive-dimensional Ax--Schanuel germ. The Hankel alternant measures
quadratic collision energy along many algebraic samples of that edge.
Thus PKHA is the isolated-arithmetic branch of the Ax--Schanuel strategy;
AKSP in Note 2234 remains the separate step needed to pass from algebraic
exponential points to a completely general Schanuel tuple.

## 6. Verification

Run `python tools/check-note2242-hankel-scaling.py`.
