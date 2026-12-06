# The target Hasse cancellation dies on even Frobenius levels

The single-layer content of Note 2323 does not admit the hoped-for direct
`p^s` amplification.

For
\[
 n_s={p^s-1\over2},                                  \tag{1}
\]
define the non-CM target combination
\[
 W_{n_s}=Q_{n_s}(1/3)-Q_{n_s}(2/3)+2Q_{n_s}(-1/2).   \tag{2}
\]
Exact integer recurrence calculations give
\[
 \boxed{
 v_p(W_{n_s})=
 \begin{cases}1,&s\text{ odd},\\0,&s\text{ even},\end{cases}} \tag{3}
\]
for
\[
 (p,s_{\max})=(7,5),(11,4),(31,3),(59,2),(79,2),(83,2). \tag{4}
\]
On the CM sheet the previously observed half-slope persists:
\[
 v_p(Q_{n_s}(1/2))=\left\lceil{s\over2}\right\rceil. \tag{5}
\]

## Character explanation

The first Hasse layer reduces the three sheets to
\[
 (1,\chi_p(-1),\chi_p(6)).                           \tag{6}
\]
Over the extension field `F_{p^s}`, a base-field element has quadratic
character
\[
 \chi_{p^s}(a)=\chi_p(a)^s.                          \tag{7}
\]
For `p=7,11 mod 24`, both relevant characters are `-1`.  They remain `-1`
at odd levels, giving
`1-(-1)+2(-1)=0`; at even levels they become `+1`, giving
\[
 1-1+2=2\ne0.                                        \tag{8}
\]
Thus the parity alternation in (3) is forced by the modular orbit itself,
not a low-order accident.

## Consequence

The non-CM block is the bottleneck.  Its common valuation does not grow with
`s`, so the CM half-slope (5) cannot create a shared multilevel determinant
factor.  Therefore simply stacking the Hasse matrices at `p,p^2,p^3,...`
cannot improve the `1/24` energy constant of Note 2332.

A viable multilevel lift must change the character projector at even levels
(for example by a Frobenius-twisted coefficient system), or obtain repeated
`p`-blocks from many indices at the **same odd level**, rather than iterating
field extensions.  This rules out the most direct `p^s` version of the
theta-lift proposal.

Checker: `tools/check-note2333-hasse-lift-alternates.py`.

