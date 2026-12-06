# The even terminal kernel is a three-block Mahler transfer

## 1. Result and scope

For even degree `D=2d`, Note 1472 observed through `D=8` that the restricted
logarithmic jet kernel survives through

\[
 N=(d+1)^2.                                                \tag{1.1}
\]

This note gives an all-`d` construction explaining why the ordinary central
type-I block's contact `N-1` rises to `N`.  Exactly three adjacent homogeneous
`x`-degree blocks occur, with weights `(1,-2,1)`.

The construction proves `tau_(2d)>=N` and has exact local order `N`.  It does
**not** prove the all-degree upper bound `tau_(2d)<=N`; exact rank at order
`N+1` is checked here only for `D=2,4,6,8,10`.

The arithmetic verdict is negative.  The full terminal vector gains the
extra complex contact, but its first nonzero raw and Hasse contents still
have no prime factor above `D`.  Its normalized Hasse height therefore
remains `Theta(D^2 log D)`, not `O(D^2)`.

## 2. Homogeneous block decomposition

Put

\[
 x=1+b,\quad y=1+c,
 \qquad a=z,\quad x=e^w,\quad y=e^{w+z}.                  \tag{2.1}
\]

Every polynomial of total degree at most `D` restricts uniquely as

\[
 P|_{\rm leaf}=\sum_{s=0}^{D}e^{sw}R_s(z),\qquad
 R_s(z)=\sum_{k=0}^{s}\sum_{i=0}^{D-s}h_{s,k,i}z^i e^{kz}. \tag{2.2}
\]

The block dimension is `(s+1)(D-s+1)`.  At `D=2d`, the central block has
dimension `N`, while the adjacent blocks `s=d-1,d+1` both have dimension
`N-1`.  The exact raw jet formula is

\[
 \partial_w^p\partial_z^q P(0,0)=\sum_s s^pR_s^{(q)}(0). \tag{2.3}
\]

There is also an exact square-drop identity

\[
 \dim R_{d+r}=(d+r+1)(d-r+1)=N-r^2.                      \tag{2.4}
\]

This aligns the block picture with the independently observed even Ferrers
initial ideal whose boundary exponents are `N-j^2`: the present three-block
transfer is precisely its first `j=1`, dimension-`N-1` attachment.  This
note supplies the analytic/Mahler realization of that first boundary.  It
does not claim the higher-`j` Groebner formula, which is handled separately
in Note 1480.

## 3. The three rational transforms

Define

\[
 \begin{aligned}
 Q_-(t)&=\prod_{k=0}^{d-1}(t-k)^{d+2},\\
 Q_0(t)&=\prod_{k=0}^{d}(t-k)^{d+1},\\
 Q_+(t)&=\prod_{k=0}^{d+1}(t-k)^d.
 \end{aligned}                                             \tag{3.1}
\]

Let `U_-`, `V_0`, `U_+` be the exponential polynomials obtained by inverse
formal Laplace transform from

\[
 {1\over Q_-(t)},\qquad {t-d/2\over Q_0(t)},\qquad
 {1\over Q_+(t)}.                                         \tag{3.2}
\]

Explicitly, a partial fraction `c_(k,j)/(t-k)^j` maps to
`c_(k,j) z^(j-1)e^(kz)/(j-1)!`.  Hence this is a closed rational
construction, not an existence argument.

All three remainders have exact order `N-2`, normalized by

\[
 U_-^{(N-2)}(0)=V_0^{(N-2)}(0)=U_+^{(N-2)}(0)=1.          \tag{3.3}
\]

They fit the degree-`2d` blocks because their coefficient-polynomial degrees
are at most `d+1,d,d-1`, respectively.  Define

\[
 \mathcal F_d(w,z)=e^{(d-1)w}U_-(z)-2e^{dw}V_0(z)
                    +e^{(d+1)w}U_+(z).                   \tag{3.4}
\]

It is the leaf restriction of a rational polynomial of degree at most `2d`
in `(a,x,y)`.

## 4. Transfer determinant and exact order

For a multiset of roots with sum `E`,

\[
 {1\over\prod(t-\alpha)}=t^{-n}(1+E/t+O(t^{-2})).        \tag{4.1}
\]

Applying this to (3.1)--(3.2) gives

\[
 L_-={d(d-1)(d+2)\over2},\quad
 L_0={d^2(d+2)\over2},\quad
 L_+={d(d+1)(d+2)\over2},                                \tag{4.2}
\]

where these are the three `(N-1)`-st derivatives.  The shift `t-d/2` is
exactly what makes

\[
 L_- -2L_0+L_+=0.                                        \tag{4.3}
\]

Equivalently,

\[
 \det\begin{pmatrix}
 1&1&1\\ d-1&d&d+1\\ L_-&L_0&L_+
 \end{pmatrix}=0,                                        \tag{4.4}
\]

with null vector `(1,-2,1)`.

All total degrees below `N-2` vanish blockwise.  At degree `N-2`, the first
row of (4.4) cancels.  At degree `N-1`, the second row cancels the
`p=1,q=N-2` jet and (4.3) cancels the `p=0,q=N-1` jet.  Thus

\[
 \operatorname{ord}_{(0,0)}\mathcal F_d\ge N.            \tag{4.5}
\]

The order is exactly `N`, since

\[
 (d-1)^2-2d^2+(d+1)^2=2.                                 \tag{4.6}
\]

So the extra one is a second finite difference across adjacent Mahler
blocks, not an extra defect of the central block.

## 5. Mahler coordinates and first surviving jet

In the jet-normalized confluent Mahler basis
`Phi_(s,r)^(q)(0)=delta_(r,q)`, the terminal coordinates are

\[
 \begin{array}{c|cc}
 \text{block}&N-2&N-1\\ \hline
 d-1&1&L_-\\ d&-2&-2L_0\\ d+1&1&L_+
 \end{array}.                                             \tag{5.1}
\]

The side entries at `N-1` are their first transfer coefficients beyond their
square jet bases.

One more Laurent coefficient gives the complete order-`N` raw jet.  Only
`p=0,1,2` survive.  Set

\[
 A_d={d(d+2)(d+1)^2\over4},\qquad B_d=d(d+2).             \tag{5.2}
\]

Then

\[
 (\partial_z^N,\partial_w\partial_z^{N-1},
   \partial_w^2\partial_z^{N-2})\mathcal F_d(0,0)
 =(A_d,B_d,2).                                            \tag{5.3}
\]

For (5.3), use the second complete symmetric coefficient
`h_2=(E^2+sum alpha^2)/2` of each denominator in (3.2); direct substitution
reduces its second difference to `A_d`.

## 6. Primitive and Hasse contents

Let `C_d` be the positive scale making (3.4) primitive integral in the
`(a,x,y)` lattice.  Translation to `(a,b,c)` is integral unipotent.  Every
partial-fraction denominator in (3.2) is built from differences and
factorials at most `d+1`, plus the factor `2`.  Therefore

\[
 p\mid C_d\Longrightarrow p\le d+1.                      \tag{6.1}
\]

The first surviving raw vector is `C_d(A_d,B_d,2)`.  Since

\[
 \epsilon_d:=\gcd(A_d,B_d,2)=
 \begin{cases}1,&d\text{ odd},\\2,&d\text{ even},\end{cases} \tag{6.2}
\]

its exact raw Smith content is

\[
 \operatorname{cont}_{\rm raw}=C_d\epsilon_d.            \tag{6.3}
\]

It has no prime factor above `D=2d`.

The three nonzero Hasse coefficients have common scalar form

\[
 {C_d\over N!}(A_d,B_dN,N(N-1)).                          \tag{6.4}
\]

Thus their exact rational content is

\[
 c_{H,d}={C_d\eta_d\over N!},\qquad
 \eta_d=\gcd(A_d,B_dN,N(N-1)).                           \tag{6.5}
\]

Because `eta_d` divides `A_d`, all prime factors of `C_d eta_d` are at most
`D`.  Every prime `D<p<=N` in `N!` survives in the reduced denominator.
The prime number theorem in Mertens form yields

\[
 \log\operatorname{den}(c_{H,d})
 \ge\sum_{D<p\le N}v_p(N!)\log p
 =N\log(N/D)+O(N)=\Theta(D^2\log D).                     \tag{6.6}
\]

The reverse bound is immediate from `den(c_H)<=N!`.  The full even terminal
packet therefore does not have normalized Hasse height `O(D^2)`.

## 7. Exact finite audit

The checker independently builds the full raw jet matrix, extracts its
primitive integer kernel, constructs (3.4) by partial fractions, and proves
the two vectors equal.  It verifies rank `columns-1` at order `N`, full rank
at `N+1`, the block profiles, (4.2), and (5.3).

| `D` | support | block order | `C_d` | raw content | Hasse content | raw primes `>D` |
|---:|---|---:|---:|---:|---:|---|
| 2 | 0,1,2 | 2 | 2 | 2 | `1/4` | none |
| 4 | 1,2,3 | 7 | 216 | 432 | `3/280` | none |
| 6 | 2,3,4 | 14 | 497664 | 497664 | `1/700700` | none |
| 8 | 3,4,5 | 23 | 322486272000000 | 644972544000000 | `25/8016470462` | none |
| 10 | 4,5,6 | 34 | 3343537668096000000000 | same | `25/8829952832794805712` | none |

At `D=10`, the exact primitive coefficient height in the original
`(a,b,c)` basis is `29760996789562500000`.

These finite ranks support the conjectural upper bound `tau_(2d)=N`, but
only the explicit lower bound, exact order of the constructed vector, and
height obstruction are all-degree theorems here.

## 8. Consequence

Computational algebra has now identified the even transfer exactly and
closed the complex `+1` gap.  It simultaneously rules out the hoped-for
ordinary Smith rescue: neither the raw nor actual Hasse content imports the
primes between `D` and `N`.  A successful construction must add genuinely
new integral structure with large-prime content, or change the divided-jet
normalization used by the global height inequality.
