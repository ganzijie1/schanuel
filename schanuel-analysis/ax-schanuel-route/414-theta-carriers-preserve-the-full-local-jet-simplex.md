# A compatible theta-carrier splitting preserves the full local jet simplex

## 1. The correct jet space

The separated-weight theorem used in the proof of the irrationality exponent
of pi is a **multivariable** coefficient-surjectivity statement.  It should not
be replaced by the one-variable derivative cutoff in Note 413.

Let (b) be the target point, let

\[
 \mathcal O=\overline{\mathbb Q}[[x_1,x_2,x_3]],
 \qquad \mathfrak m=(x_1,x_2,x_3),
\]

be its completed local ring, and assume

\[
 H(b)=0,\qquad dH(b)\ne0.                                \tag{1.1}
\]

Translation identifies the space (R_{\le m}) of polynomials of total degree
at most (m) with the complete local jet simplex

\[
 R_{\le m}\xrightarrow{\sim}\mathcal O/\mathfrak m^{m+1}. \tag{1.2}
\]

Give (R_{\le m}) its finite (H)-adic flag

\[
 F^s=H^sR_{\le m-2s}.
\]

Its successive dimensions are the squares

\[
 \dim(F^s/F^{s+1})=(m-2s+1)^2.                           \tag{1.3}
\]

## 2. A simultaneous splitting lemma

### LEMMA 2.1

Let (V\subset\mathcal O/\mathfrak m^{m+1}) be the full jet simplex and
let (F^\bullet V) be any finite flag.  There is a basis

\[
 e_{s,\alpha}\in F^sV
\]

simultaneously adapted to the (F)-flag and to the local-order flag
(V\cap\mathfrak m^j).

### Proof

Apply the elementary simultaneous-splitting construction to the finite
bifiltration

\[
 F^sV\cap\mathfrak m^j.
\]

Starting from the largest pair ((s,j)), choose complements for each
successive sum of deeper intersections.  The resulting vectors project to
bases of every double-associated-graded quotient, and their union is the
required basis. \(\square\)

## 3. Units on the (H)-graded blocks

For each (s), let (w_s(\lambda)\) be the primitive balanced theta carrier,
with (w_0=1), and suppose

\[
 w_s(\lambda(b))\ne0
 \quad(0\le s\le\lfloor m/2\rfloor).                    \tag{3.1}
\]

Choose the basis in Lemma 2.1 so that the vectors in its (s)-block lift the
chosen basis of (F^s/F^{s+1}), and define

\[
 T_m(e_{s,\alpha})=w_s(\lambda)e_{s,\alpha}.             \tag{3.2}
\]

### THEOREM 3.1 (compatible-splitting local lift)

Modulo (\mathfrak m^{m+1}), the vectors (T_m(e_{s,\alpha})) form a
basis.  Consequently the carrier-tensored space built from this simultaneous
splitting maps
surjectively onto the complete three-variable jet simplex of total order at
most (m).  It uses exactly

\[
 N_m=\binom{m+3}{3}                                     \tag{3.3}
\]

jet rows and retains the forced (H)-order

\[
 E_m=\sum_s s(m-2s+1)^2.                                \tag{3.4}
\]

### Proof

Write

\[
 w_s(\lambda)=c_s+r_s,
 \qquad c_s=w_s(\lambda(b))\ne0,
 \qquad r_s\in\mathfrak m.
\]

If (e_{s,\alpha}) has local order (j), then

\[
 T_m(e_{s,\alpha})\equiv c_se_{s,\alpha}
 \pmod{\mathfrak m^{j+1}}.                              \tag{3.5}
\]

Because the basis was chosen on every double-associated-graded quotient,
the associated-graded matrix of (T_m) for the local-order filtration is
diagonal by (F)-blocks, with nonzero diagonal entries (c_s).  It is
invertible.  A filtered endomorphism of the finite local jet space whose
associated-graded map is invertible is itself invertible.  Equations
(3.3)--(3.4) are the Hilbert and (H)-adic counts of Notes 399--401.
\(\square\)

For a carrier packet admitting this compatible splitting, the conclusion is
stronger than the pivot-energy target in Note 413 in the jet geometry actually
used by separated-weight interpolation: no late one-variable rows are
introduced at all.  The row set is the original full local simplex.

## 4. What the pi interpolation theorem does and does not supply

Theorem 2.1 of the pi paper proves eventual surjectivity for the **complete**
weighted polynomial simplex onto prescribed multivariable jets.  Its proof
uses a curve inequality and a blow-up.  It cannot be cited directly for the
sparse carrier space, because its coordinate weights are fixed before the
degree tends to infinity, whereas the number of carrier levels grows with
(m).

Theorem 3.1 identifies the desired transfer mechanism: locally, a compatibly
split carrier packet is an invertible filtered deformation of the complete jet
simplex.  It does **not** yet prove that the fixed integral splitting used in
Note 411 is compatible with the local-order flag.

The simultaneous-splitting construction is over the local coefficient field
at (b).  Its change-of-basis matrix can depend on the transcendental target
coordinates and can have uncontrolled denominators and height.  Replacing the
integral quotient lifts of Note 411 by this basis would therefore forfeit the
Smith index and coefficient-norm estimates that create the theta surplus.

### TARGET 4.1 (arithmetic compatible splitting)

Construct quotient lifts for the (H)-flag over the product-formula lattice
such that their local initial forms give the simultaneous splitting of Lemma
2.1, with determinant and archimedean height (\exp(O(m^3))).  Equivalently,
prove directly that the fixed integral carrier matrix has full rank on the
complete order-(m) multivariable jet simplex with that same height control.

This is the precise integral refinement of the old pivot-energy target.  The
pi interpolation theorem alone does not provide it because it controls the
complete polynomial simplex, not a level-dependent integral carrier
splitting.

## 5. The remaining nonvanishing statement

For (k=2s+4), write

\[
 W_k=d_kw_s,
\]

as in Notes 410--412.  Exact calculation gives

\[
 w_s(-1/2)>0
\]

for every even weight (6\le k\le78).  More strongly, in this range the
coefficients of (w_s(\lambda)), after its initial zero coefficients, have
the alternating signs that make evaluation at every negative real
(\lambda) positive.  This is finite evidence only.

### TARGET 5.1 (all-weight target nonvanishing; proved in Note 416)

Prove

\[
 \boxed{w_s(-1/2)\ne0\quad\text{for every }s\ge1.}       \tag{5.1}
\]

Note 416 proves (5.1), using the positive odd-divisor moment expansion

\[
 \sum_{n\ \mathrm{odd}}\sigma_{r-1}(n)t^n
 =\sum_{d\ \mathrm{odd}}\frac{d^{r-1}t^d}{1-t^{2d}},
 \qquad 0<t<1,                                          \tag{5.2}
\]

obtained after evaluating the odd Eisenstein series at negative nome.  Exact
integer certificates cover weights through 78, and a uniform
Lipschitz-spectral tail estimate proves strict positivity in every weight at
least 80.

The complex local nonvanishing condition is therefore closed, while the
strict arithmetic lift still requires Target 4.1.  The independent
obstruction from Note 408 also remains: the resulting determinant must be
specialized into a product-formula field while preserving the small selected
exponential sheet.
