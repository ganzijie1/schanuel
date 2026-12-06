# Exact mode extraction pays the confluent resultant

## 1. The one-leaf observability problem

Let `B` be a finite set of distinct integers and put

\[
 F(t)=\sum_{b\in B}e^{bt}P_b(t),\qquad
 P_b(t)=\sum_{a=0}^{A_b}c_{a,b}t^a.                       \tag{1.1}
\]

The solution space has dimension

\[
                         N=\sum_{b\in B}(A_b+1).          \tag{1.2}
\]

Its jets `F^(k)(0)`, `0<=k<N`, determine `F`: the functions in (1.1)
form the standard fundamental system of the constant-coefficient operator

\[
                         \prod_{b\in B}(D-b)^{A_b+1}.     \tag{1.3}
\]

The question relevant to the bordered Pluecker line of Note 1397 is not
only whether the top coefficient `c_(A_b,b)` is observable, but what
integral denominator exact observation costs.

## 2. The unique top-coefficient extractor

Fix `b in B` and define the monic integral operator of order `N-1`

\[
 L_b(D)=(D-b)^{A_b}\prod_{c\ne b}(D-c)^{A_c+1}.           \tag{2.1}
\]

Every mode with frequency `c ne b` is killed.  On the `b`-mode, conjugate
by `e^(bt)` to obtain

\[
 e^{-bt}L_b(D)e^{bt}
   =D^{A_b}\prod_{c\ne b}(D+b-c)^{A_c+1}.                \tag{2.2}
\]

Only the constant term of the product contributes after `D^(A_b)` is
evaluated at zero.  Therefore

\[
 \boxed{
 L_b(D)F(0)=M_b c_{A_b,b},\qquad
 M_b=A_b!\prod_{c\ne b}(b-c)^{A_c+1}.}                  \tag{2.3}
\]

This is exactly a factorial times a confluent resultant.

## 3. Why the denominator is exact

The jet map from the `N`-dimensional solution space (1.1) to the first
`N` jets is an isomorphism.  Consequently the linear functional extracting
`c_(A_b,b)` has a unique expression in those jets.  Equation (2.3) gives
that expression as `L_b/M_b`.

Moreover `L_b` is monic.  Its coefficients therefore have greatest common
divisor one, so no common integer can be cancelled from `L_b/M_b`.
Thus the primitive denominator of the order-`<N` top-coefficient
functional is exactly `|M_b|`.

This statement is stronger than an upper bound obtained from a confluent
Vandermonde inverse: it identifies the unavoidable primitive index for
this coefficient.

## 4. Consequence for singularity theory

The quotient

\[
 K[D]\Big/\prod_b(D-b)^{A_b+1}                           \tag{4.1}
\]

is a zero-dimensional local-algebra package for the separated modes.
Its primary decomposition, length, and multiplicities are precisely the
kind of data that singularity theory organizes.  They prove finite
observability and record collision multiplicity.  But over the integral
lattice the Chinese-remainder idempotent has denominator (2.3): the
arithmetic resultant survives.

Therefore singularity theory is useful for the **geometric gate**:

* proving that a common zero is isolated;
* bounding its local intersection multiplicity;
* organizing degenerations by initial ideals, polar varieties, or local
  algebras.

It does not by itself solve the **arithmetic gate** needed here.  A full
rectangular exponential-polynomial packet still pays the same factorial
and frequency-difference cost as its confluent Wronskian.

The remaining positive possibility is genuinely Ferrers-specific: the
cofactor packet may admit a bordered functional on a proper quotient in
which most primary factors cancel before integral inversion.  Such a
cancellation must be exhibited explicitly; it cannot follow merely from
finite Milnor number or isolatedness.

## 5. Verification

`tools/check-exact-mode-extractor.py` checks (2.3) symbolically for several
nonrectangular multiplicity profiles, verifies the operator order, and
confirms that the monic numerator is primitive.
