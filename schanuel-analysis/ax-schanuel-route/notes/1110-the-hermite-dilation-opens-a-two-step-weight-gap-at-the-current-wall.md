# The Hermite dilation opens a two-step weight gap at the current wall

Status: the stable-boundary intersection identity of Note 1071 has a
conditional reduction to filtered absorption of the virtual-Hermite
residue.  The current rows and intermediate Ferrers band occupy disjoint
dilation-weight ranges, separated by two integer steps, and all
low-deficit rows are exact weight vectors.  However Note 1111 tests the
required residue absorption in the actual raw-`t` matrices and disproves
it already at `s=1`.  The weight-gap theorem below is correct as an
implication, but `HRF` is not the missing all-page lemma; a resolved
virtual-Hermite complex is required.

## 1. The two row packets

Put

\[
 D=2s+1,\qquad B=s^2+3s+1,\qquad J=B+s.
\]

For the dilation argument use the raw-`t` honest coefficient rows
`P_(q,d)`.  The Newton rows `H_(q,d)` of Note 1071 are obtained, at each
fixed deficit, by a lower-unitriangular change in `q`.  Every old packet
below is a complete `q` prefix (the omitted early intermediate rows are
identically zero), and the current row changes only by rows already in
`L_s^0`.  Hence the row-space intersection identity is unchanged by
working in the raw-`t` basis.  Let

\[
 L_s^0=\operatorname {span}\{P_{q,d}:0\le q<J, 0\le d\le D\},
                                                               \tag{1}
\]

and let the current packet be

\[
 C_s=\operatorname {span}\{P_{J,d}:2\le d\le D\}.             \tag{2}
\]

The intermediate Ferrers packet is

\[
 E_s=\operatorname {span}\{P_{q,d}:0\le q<J, D<d<d_0\},     \tag{3}
\]

with its identically zero rows omitted.  Note 1071 reduces the all-page
stable boundary to

\[
 \boxed{E_s\cap(L_s^0+C_s)=E_s\cap L_s^0.}                    \tag{4}
\]

All spans in this note mean row spans in the actual finite source space.

## 2. Exact weights of the low packet

Let `C_lambda^hon` be the honest Hermite dilation of Note 1109.  Its exact
row identity is

\[
 P_{q,d}\mathcal C_\lambda^{hon}
 =\lambda^{d-q}P_{q,d}-(R_\lambda)_{q,d}.                     \tag{5}
\]

The virtual residue vanishes for `d<=D`.  Hence every row in (1)--(2) is
an exact weight vector:

\[
 \boxed{
 P_{q,d}\mathcal C_\lambda^{hon}
 =\lambda^{d-q}P_{q,d}\qquad(d\le D).}                        \tag{6}
\]

In particular `L_s^0`, `C_s`, and their sum are rational
`G_m`-subrepresentations.  The current weights are

\[
 2-J\le d-J\le D-J.                                           \tag{7}
\]

## 3. The strict gap

Every nonzero label in the intermediate band satisfies

\[
 d\ge D+1,qquad q\le J-1.
\]

Therefore its declared dilation weight obeys

\[
 \boxed{d-q\ge D-J+2.}                                       \tag{8}
\]

Comparing (7) and (8), no current character occurs among the declared
intermediate weights.  There is even one unused integer weight
`D-J+1` between the two packets.

This observation alone is not enough: the intermediate rows are not exact
weight vectors because of the residue in (5).  An unfiltered old-row
combination can move to a lower weight, as the counterexample in Note 1109
(`the-component-diagonal-is-a-filtration-not-a-separation`) shows.

## 4. Filtered residue absorption

For an integer `p`, define the upper intermediate tail

\[
 E_s^{\ge p}
 =\operatorname {span}\{P_{q,d}\in E_s:d-q\ge p\},           \tag{9}
\]

and the corresponding high-weight part of the old low packet

\[
 (L_s^0)^{\ge p}
 =\operatorname {span}\{P_{q,d}\in L_s^0:d-q\ge p\}.         \tag{10}
\]

The exact sufficient statement is:

> **Hermite residue filtration `HRF(s)`.**  For every intermediate row of
> weight `p=d-q`,
> \[
> (R_\lambda)_{q,d}
> \in E_s^{\ge p}+(L_s^0)^{\ge p}                             \tag{11}
> \]
> in the finite source space, uniformly as a polynomial/rational function
> of `lambda`.

By (5), (11) makes

\[
 W_p=E_s^{\ge p}+(L_s^0)^{\ge p}                              \tag{12}
\]

stable under the honest Hermite dilation.  Moreover its action is
triangular with diagonal characters `lambda^r`, `r>=p`.  Since rational
representations of `G_m` in characteristic zero split into their character
spaces, every weight of `W_p` is at least `p`.

Taking `p=D-J+2`, equations (8), (11), and (12) show that

\[
 E_s+\bigl(L_s^0\bigr)^{\ge D-J+2}
\]

has no character of weight at most `D-J`.  But every current row has such
a weight by (7).

## 5. Weight-gap theorem

Assume `HRF(s)`.  Suppose

\[
 e=\ell+c,qquad e\in E_s,quad \ell\in L_s^0,quad c\in C_s.
                                                               \tag{13}
\]

Pass to the quotient by `L_s^0`.  The image of `E_s` is contained in a
`G_m`-module all of whose weights are at least `D-J+2`, by Section 4.
The image of `C_s` is a quotient of the direct sum of characters in (7),
so all of its weights are at most `D-J`.  Distinct character ranges in a
`G_m`-representation have zero intersection.  Thus the class of `c`
vanishes modulo `L_s^0`, and (13) implies

\[
 e\in E_s\cap L_s^0.
\]

Therefore

\[
 \boxed{HRF(s)\Longrightarrow
 E_s\cap(L_s^0+C_s)=E_s\cap L_s^0.}            \tag{14}
\]

By Note 1071, (14) proves the stable current rank `2s` on one side; the
reflected side gives the total stable jump `4s`.

The use of the quotient in this proof is legitimate because `L_s^0` is
itself an exact `G_m`-submodule by (6).  No label action is transported to
source space without an intertwiner.

## 6. Exact remaining test

Unfiltered residue membership is insufficient.  The rank test must retain
the weight cutoff.  For every intermediate weight `p`, form matrices whose
rows span (9)--(10).  Then `HRF(s)` is equivalent to

\[
 \boxed{
 \operatorname {rank}
 \begin{bmatrix}E_s^{\ge p}\\(L_s^0)^{\ge p}\\R_p\end{bmatrix}
 =
 \operatorname {rank}
 \begin{bmatrix}E_s^{\ge p}\\(L_s^0)^{\ge p}\end{bmatrix},}  \tag{15}
\]

where `R_p` contains the residue rows `(R_lambda)_(q,d)` with `d-q=p`.
It is enough to test the finitely many weights represented in the
intermediate Ferrers board.

Equation (15) is now the smallest stable-boundary target exposed by the
Hermite dilation route.  If it fails, the rank excess identifies the exact
weight and residue responsible; if it holds uniformly, the weight-gap
argument completes the stable boundary without a global wall-pivot order.
