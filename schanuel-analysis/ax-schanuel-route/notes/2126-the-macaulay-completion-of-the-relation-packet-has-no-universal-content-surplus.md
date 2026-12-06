# Note 2126. The Macaulay completion of the relation packet has no universal content surplus

## 1. Complete the ideal packet to a square basis

Let

\[
 P_D=K[X_1,\ldots,X_n]_{\le D},\qquad
 N_D=\binom{n+D}{n},
\]

and let (F\in P_d) have leading monomial (X^\tau), with leading
coefficient (a\ne0), for a degree-compatible term order.  Note 2125 uses
the injective multiplication block

\[
 I_D=F P_{D-d}\subset P_D,\qquad
 R_D=\dim I_D=\binom{n+D-d}{n}.                       \tag{1.1}
\]

Complete its columns by the standard monomials

\[
 \mathcal B_D=\{X^\nu:|\nu|\le D, X^\tau\nmid X^\nu\}.       \tag{1.2}
\]

There are exactly

\[
 S_D=|\mathcal B_D|=N_D-R_D
 ={dD^{n-1}\over(n-1)!}+O(D^{n-2})                            \tag{1.3}
\]

such columns.  Thus

\[
 \{X^\mu F:|\mu|\le D-d\}\ \cup\ \mathcal B_D              \tag{1.4}
\]

is a basis of (P_D).

## 2. Exact Macaulay determinant

Order the divisible monomials by the chosen term order.  The leading term
of (X^\mu F) is (aX^{\mu+\tau}).  Distinct (\mu)'s give distinct
pivots, while the standard monomial columns form an identity block.
Consequently the coefficient change-of-basis determinant is exactly

\[
 \boxed{\det \mathcal M_D=\pm a^{R_D}.}                       \tag{2.1}
\]

In particular, if (F) is primitive and monic, this determinant is a
unit.  Completing the endpoint-zero ideal packet to a square Macaulay
matrix creates no universal factorial, discriminant, resultant, or prime
content.  For a nonmonic relation, (2.1) records only the obvious leading
coefficient cost once per ideal column.

This conclusion is basis-independent up to the determinant of the chosen
quotient basis.  Any extra divisor must therefore enter through additional
structure in the functionals, not through multiplication by (F) itself.

## 3. What endpoint evaluation really saves

At a point (x=a_0) with (F(a_0)=0), evaluation annihilates (I_D) and
factors through the quotient

\[
 P_D/I_D,qquad \dim(P_D/I_D)=S_D=O(D^{n-1}).                 \tag{3.1}
\]

This is a genuine one-power dimension saving.  It is not yet a determinant
saving: endpoint evaluation is only one linear functional.  Along a
one-variable path (X=L(z)), put (Q=F(L)).  The ideal columns are
(M_\mu Q), and their consecutive Wronskian is still exactly

\[
 \operatorname{Wr}(M_\mu Q)=Q^{R_D}\operatorname{Wr}(M_\mu). \tag{3.2}
\]

Thus the quotient block does not turn the height-one common zero into
independent conormals.  It merely exhibits the same common-factor order in
a square coordinate system.

## 4. Consequence for the exact (e+\pi) mixed-kernel route

Under the hypothetical rationality (S=e+\pi=A/B), the minimal linear
relation is

\[
 F(X)=BX-A.                                                  \tag{4.1}
\]

Formula (2.1) then contributes (B^{R_D}), exactly the expected
denominator clearing and no more.  Therefore the generic relation-ideal or
Macaulay mechanism cannot supply the missing arithmetic surplus for the
Catalan determinant machine.

The surviving gains in that machine are genuinely kernel-specific:

1. the exact mixed moments
   \(\mu_k(S)=(-1)^k(!kS-k!)\);
2. beta-column denominator improvement;
3. reflection content such as (2^{g^2}\);
4. signed Andreief cancellation at the real place.

This separates two mechanisms cleanly.  The Macaulay quotient explains
why a hypothetical relation gives many simultaneous zeros, but it is
arithmetically neutral.  Any proof of (e+\pi\notin\mathbf Q) on the
selected route must obtain its strict product-formula surplus from the
exact mixed kernel and its Ferrers/reflection structure, not from a generic
completion of the relation ideal.

## 5. Revised live target

The next determinant should therefore keep the exact Catalan/Laguerre
packet and prove a strict inequality

\[
 E_{\rm real}+E_{\rm beta}-E_{\rm reflection}<0,              \tag{5.1}
\]

on an infinite nonvanishing subsequence.  Note 2126 rules out counting the
Macaulay factor (B^{R_D}) as extra content: it is already the rational
denominator charge.

Run: `python tools/check-note2126-macaulay-completion.py`
