# A restricted differential-power tower is an exact truncated logarithm

## 1. Question and scope

Let

\[
 R=\mathbf Q[x_1,x_2,y_1,y_2],\qquad
 \delta_i=\partial_{x_i}+y_i\partial_{y_i}\quad(i=1,2),       \tag{1.1}
\]

and let `I` define a smooth curve of codimension three.  The restricted
differential powers considered here are

\[
 J_1=I,\qquad
 J_{T+1}=\{F\in I:\delta_1F,\delta_2F\in J_T\}.              \tag{1.2}
\]

They are not the usual differential powers: only the two exponential
derivations are allowed.  This note computes one nontrivial toy model exactly.
It confirms that `J_2/I^2` is the excess cofactor line.  Its distinguished
truncated-logarithm lift has linear degree/contact cost, but products and
linear algebra compress that cost; this distinction is essential.

All computations remain valid in the Laurent chart
`Q[x_1,x_2,y_1^{+-1},y_2^{+-1}]`, since the curve below has `y_1=y_2=1`.

## 2. Recursion means all ordered words

For a word `w=i_r...i_1` put
`delta_w=delta_(i_r)...delta_(i_1)`, including the empty word.  Induction in
(1.2) gives the exact identity

\[
 J_T=\{F\in R:\delta_wF\in I\text{ for every }|w|<T\}.       \tag{2.1}
\]

Thus (1.2) does not test only the pure powers `delta_i^r`; it tests every
mixed ordered word.  In the present model the two derivations commute, so the
condition is equivalently indexed by pairs `(r,s)` with `r+s<T`.  Formula
(2.1), together with Leibniz, also proves that every `J_T` is an ideal and that
`J_(T+1)` is contained in `J_T`.

## 3. A smooth codimension-three curve

Take

\[
 a=x_2-x_1,\qquad b=y_1-1,\qquad c=y_2-1,
 \qquad I=(a,b,c).                                       \tag{3.1}
\]

Then `V(I)` is the smooth curve `(u,u,1,1)`.  On the normal variables,

\[
\begin{array}{c|ccc}
 &a&b&c\\ \hline
\delta_1&-1&1+b&0\\
\delta_2& 1&0&1+c .
\end{array}                                               \tag{3.2}
\]

Consequently the conormal-to-foliation map

\[
 \rho:I/I^2\longrightarrow {\cal O}_V^2,
 \qquad [F]\longmapsto(\delta_1F|_V,\delta_2F|_V)          \tag{3.3}
\]

has matrix, with rows indexed by `(a,b,c)`,

\[
 \begin{pmatrix}-1&1\\1&0\\0&1\end{pmatrix}.             \tag{3.4}
\]

It has rank two and primitive kernel `(1,1,-1)`.  Hence

\[
 J_2/I^2=({\cal O}_V)\,[a+b-c].                            \tag{3.5}
\]

This is exactly the rank-one excess cofactor line, not merely a line found by
sampling one point.

## 4. Closed formula for every level

Put

\[
 L_N(q)=\sum_{k=1}^{N}{(-1)^{k+1}\over k}q^k,
 \qquad H_T=a+L_{T-1}(b)-L_{T-1}(c).                       \tag{4.1}
\]

Then, for every `T>=2`,

\[
 \boxed{J_T=(H_T)+I^T
       =(H_T,b^T,b^{T-1}c,\ldots,bc^{T-1},c^T).}           \tag{4.2}
\]

Here is a proof that also checks the direction of the recursion.  Starting at
`(u,u,1,1)`, the two-parameter exponential leaf is

\[
 (x_1,x_2,y_1,y_2)
 =(u+z_1,u+z_2,e^{z_1},e^{z_2}).                           \tag{4.3}
\]

Taylor's formula and (2.1) identify `J_T` with the kernel of restriction to
`Q[u,z_1,z_2]/(z_1,z_2)^T`.  In that truncated ring the substitutions

\[
 b=e^{z_1}-1,\quad c=e^{z_2}-1,
 \quad z_1=L_{T-1}(b),\quad z_2=L_{T-1}(c)                 \tag{4.4}
\]

are mutually inverse.  The harmless triangular change `u -> u+z_1` is also
invertible.  Therefore the sole normal relation below order `T` is
`H_T=0`, proving the first equality in (4.2).  Since `H_T` is monic in `a`,
the quotient by `(H_T)` eliminates `a`, sends `I` to `(b,c)`, and proves the
second equality.

There is also a direct differential check:

\[
 \delta_1H_T=(-1)^T b^{T-1},\qquad
 \delta_2H_T=(-1)^{T-1}c^{T-1}.                            \tag{4.5}
\]

Together with Leibniz, (4.5) verifies the inclusion demanded by (1.2); the
truncated-coordinate argument proves the reverse inclusion, which (4.5) alone
would not prove.

The displayed generators in (4.2) are minimal: `H_T` is necessary because it
has nonzero linear symbol, and after quotienting by it the ideal `(b,c)^T`
has its standard `T+1` minimal monomial generators.  Thus

\[
 \#\operatorname{mingens}(J_T)=T+2.                       \tag{4.6}
\]

Only `J_2/I^2` is a line over `O_V`.  For higher `T`, `J_T/I^T` contains the
successive thickened multiples of that symbol and must not be called a line.

## 5. Exact contact and the true degree cost

On (4.3), the logarithmic remainder gives

\[
 H_T|_{\rm leaf}
 ={(-1)^T\over T}(z_1^T-z_2^T)+O((z_1,z_2)^{T+1}).         \tag{5.1}
\]

Every residual generator `b^i c^(T-i)` has leading term
`z_1^i z_2^(T-i)`.  Hence every displayed generator in (4.2) has exact
leaf-contact `T`, not just contact at least `T`.

It would nevertheless be wrong to infer that the minimum degree in `J_T` is
`T-1`.  For example

\[
 H_2=a+b-c\quad\hbox{has contact }2,
 \qquad H_2^2\in J_4\quad\hbox{has degree }2.              \tag{5.2}
\]

This does not contradict (4.2).  If
`r_2=-(b^2-c^2)/2` and `r_3=(b^3-c^3)/3`, then
`H_4=H_2+r_2+r_3` and

\[
 H_2^2\equiv H_4(H_2-r_2)\pmod {I^4}.                     \tag{5.3}
\]

Thus the `I^T` generators can cancel the high normal-degree part of a
multiple of `H_T`, leaving an element of lower ordinary polynomial degree.
Generator degree and minimum degree of this nonhomogeneous ideal are different
invariants.

More generally, products give

\[
 H_2^q\in J_{2q},\qquad H_2^{q-1}H_3\in J_{2q+1},          \tag{5.4}
\]

so the true minimum degree is at most `ceil(T/2)`.  Exact jet matrices give
the following lower bounds as well, hence equalities, through level seven:

| `T` | degree of `H_T` | true minimum degree in `J_T` | contact of checked witness | number of minimal ideal generators |
|---:|---:|---:|---:|---:|
| 2 | 1 | 1 | 2 | 4 |
| 3 | 2 | 2 | 3 | 5 |
| 4 | 3 | 2 | 4 | 6 |
| 5 | 4 | 3 | 5 | 7 |
| 6 | 5 | 3 | 6 | 8 |
| 7 | 6 | 4 | 7 | 9 |

There is a further dimension effect.  Polynomials in `(a,b,c)` of degree at
most `D` form a space of dimension

\[
 N_D={D+3\choose3},                                       \tag{5.5}
\]

whereas two-variable jets of total order below `T` have dimension

\[
 M_T={T+1\choose2}.                                       \tag{5.6}
\]

Whenever `N_D>M_T`, the restriction matrix necessarily has a nonzero kernel,
so some degree-`D` element belongs to `J_T`.  Pure dimension therefore forces
contacts of size `T` on the order of `D^(3/2)`, already superlinear.  It does
not force `T` on the order of `D^2`, for then `M_T` is order `D^4` while
`N_D` is only order `D^3`.  Special rank defects could in principle do better;
the present computation neither proves nor excludes such a quadratic tower.
Note 1472 subsequently finds exactly such a quadratic defect through `D=8`,
but also shows that its first surviving raw-jet divisibility is consumed by
factorial normalization.

The common denominator of the distinguished `H_T` divides
`lcm(1,...,T-1)`, so that particular lift is arithmetically cheap.  Height
control for the lower-degree kernel vectors furnished by (5.5)--(5.6) is a
separate Smith-minor problem and must not be inferred from the formula for
`H_T`.

## 6. What this says about the Ax--Schanuel route

The first positive conclusion is that the cofactor line lifts coherently
through all finite restricted differential powers.  In this model the
distinguished lifts are the truncations of the formal first integral

\[
 H=a+\log(1+b)-\log(1+c)
   =x_2-x_1+\log y_1-\log y_2,\qquad \delta_1H=\delta_2H=0. \tag{6.1}
\]

The second conclusion corrects the naive linear-cost reading of that formula:
the ideal contains products and Padé-like linear combinations of substantially
lower degree.  Dimension alone reaches the `D^(3/2)` scale, though not the
quadratic whole window required after Note 1466.  The next computational
question is therefore sharp: determine the maximal contact and the smallest
Smith height in degree `D`, rather than tracking only the canonical `H_T`.
Any claimed quadratic gain must come from genuine structured rank defect, not
from the existence of the cofactor line alone.

## 7. Exact checker

`tools/check-restricted-differential-powers.py` verifies over `Q`, for
`T=2,...,7`:

- the rank-two conormal matrix and its primitive cofactor kernel;
- identities (4.5) and both ideal presentations in (4.2) by Groebner
  reduction;
- the full finite-jet kernel by exact rational linear algebra, including its
  dimension `binom(T+1,3)`;
- that truncated multiples of `H_T` fill that whole kernel;
- the true minimum degree and an exact-contact witness at each checked level,
  as well as the recurrence inclusion on every displayed ideal generator.

This is finite evidence for the displayed levels and an independent check of
the symbolic formulas.  The proof of (4.2) is the truncated formal-coordinate
argument above; the computation is not being extrapolated into a theorem by
pattern recognition.
