# Note 2139. A mixed polynomial-exponential Weyl operator gives the exact nonlinear translation identity

## 1. Algebraic sampled functions

Let

\[
 \beta=(\beta_1,\ldots,\beta_n)\in(\overline{\mathbf Q}^{\times})^n,
 \qquad L_i=\log\beta_i,                                    \tag{1.1}
\]

and suppose the rational relation of Note 2129 is

\[
 P(L)=0,qquad
 P(X)=\sum_{|\alpha|\le d}f_\alpha X^\alpha
 \in\mathbf Q[X_1,\ldots,X_n].                              \tag{1.2}
\]

For an integer center (s\) and a column exponent
(h\in\mathbf Z^n), put

\[
 \Phi_s(h)=\beta^{sh}=\prod_i\beta_i^{s h_i}
 =e^{s h\cdot L}.                                           \tag{1.3}
\]

Every sampled value (s^j\Phi_s(h)) is algebraic.  These are exactly the
values of the mixed columns (S^jY^h) at the algebraic-group centers

\[
 (Y,S)=(\beta^s,s)\in\mathbf G_m^n\times\mathbf G_a.         \tag{1.4}
\]

## 2. The homogenized Weyl operator

Treat (h=(h_1,\ldots,h_n)) as continuous column variables and define

\[
 \boxed{
 \mathscr P_s
 =\sum_{|\alpha|\le d}
 f_\alpha s^{d-|\alpha|}\partial_h^\alpha.}                 \tag{2.1}
\]

Then

\[
 \begin{aligned}
 \mathscr P_s\Phi_s(h)
 &=\sum_\alpha f_\alpha s^{d-|\alpha|}(sL)^\alpha\Phi_s(h)\\
 &=s^dP(L)\Phi_s(h)=0.
 \end{aligned}                                               \tag{2.2}
\]

Thus the nonhomogeneous polynomial relation becomes an exact differential
equation in the *column exponent*, while every discrete matrix entry stays
algebraic.  The powers (s^{d-|\alpha|}) are precisely the homogenizing
coordinate that was missing from a pure torus-character construction.

## 3. Commutators recover the true tangent and higher jets

Let (M_v\) denote multiplication by (v\cdot h).  The Weyl relation gives

\[
 [\partial_h^\alpha,M_v]
 =\sum_i\alpha_i v_i\partial_h^{\alpha-e_i}.                 \tag{3.1}
\]

Consequently

\[
 \boxed{
 [\mathscr P_s,M_v]\Phi_s
 =s^{d-1}D_vP(L)\Phi_s.}                                    \tag{3.2}
\]

Iterating,

\[
 \boxed{
 \operatorname{ad}_{M_v}^{,k}(\mathscr P_s)\Phi_s
 =s^{d-k}D_v^kP(L)\Phi_s
 \qquad(0\le k\le d),}                                     \tag{3.3}
\]

where (\operatorname{ad}_{M}(A)=[A,M]).  Mixed commutators with
(M_{v_1},\ldots,M_{v_k}) give the corresponding polarized derivative of
(P).

The exact gradient, Hessian and higher osculating data therefore occur only
in the archimedean analytic rewrite.  They are never inserted as
transcendental coefficients of the arithmetic matrix.  This resolves the
obstruction of Note 2138.

## 4. Ferrers columns are Weyl commutator columns

Multiplication by monomials (h^\beta) plays the role of the multiplier
columns (X^\beta P) in Note 2134.  Commuting (\mathscr P_s) past those
multipliers gives the same Hasse product-rule matrix.  For a Ferrers order
ideal (A\), the rows indexed by shifted commutator levels and columns
(h^\beta\mathscr P_s) have the canonical triangular determinant

\[
 \left(\prod_{\alpha\in A}(\alpha+e_0)!\right)
 \bigl(s^{d-1}D_vP(L)\bigr)^{|A|}\Phi_s(h)^{|A|},            \tag{4.1}
\]

up to the row/column permutation signs of Note 2134.  The exponential
factors are algebraic at integer (s,h).

Equation (4.1) is an operator identity; obtaining it as a selected minor of
the discrete interpolation matrix still requires the packet/finite-
difference realization described in Section 6 below.

## 5. Compatibility with conjugate-tuple labels

At an embedding, arXiv:2611.39117 writes a center logarithm as

\[
 Y_c=Y^0_{\mu(c)}+s_cL.                                     \tag{5.1}
\]

Then its character is

\[
 e^{h\cdot Y_c}=e^{h\cdot Y^0_{\mu(c)}}\Phi_{s_c}(h).        \tag{5.2}
\]

The first factor is the character of an algebraic label representative and
is algebraic at integral (h).  The Weyl operator acts on the second
factor exactly as in (2.2)--(3.3).  Hence the same rational relation and
the same Ferrers tangent factor occur at every embedding, with only the
existing (O(Q^{\rho-1})) label loss.

This is the nonlinear counterpart of Lemma 12.1 of arXiv:2611.39117.

## 6. The remaining discrete realization

The interpolation matrix samples integral exponent columns (h); it does
not literally contain continuous derivatives (\partial_h^\alpha).
The remaining theorem is now a precise finite-difference/jet statement:

**Weyl packet realization (WPR).**  Relate a Ferrers set of integral
exponent samples to the commutator packet of Section 4 through an analytic
interpolation expansion such that:

1. the same leading Ferrers determinant and sorting sign occurs in the
   analytic leading term;
2. all remaining interpolation terms are quantitatively smaller;
3. the original arithmetic matrix still uses integer exponents only;
4. the expansion is compatible with the separated weights and kernel completion of
   Notes 2135--2137.

Note 2140 proves that no finite algebraic shift transform can realize
\(\partial_h\) exactly.  Thus WPR must be an analytic determinant estimate,
not an exact unimodular finite-difference identity.

Unlike the original LVLI formulation, WPR never approximates (L), its
gradient, or its Veronese vector by algebraic numbers.  All arithmetic
entries are the original mixed polynomial-exponential samples
(s^j\beta^{sh}).

Run: `python tools/check-note2139-weyl-nti.py`
