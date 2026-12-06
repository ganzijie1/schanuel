# The mixed-radix tail ledger has surplus but not zero-free control

## 1. Exact tail range on the sparse rows

Use the notation of Note 1425 and put

\[
 L=D+1,\qquad h=L+1=D+2,\qquad
 R_h(t)=\log(1+t)-G_L(t)=O(t^h).                    \tag{1.1}
\]

Thus `G_L` here is `G_T` of Note 1423 with `T=h`.  For the row attached
to `(i,j)`,

\[
 s(i,j)=iL+j=ih+(j-i).
\]

The exact tail identity (5.3) of Note 1423 says that its terminal index
`a` is restricted by

\[
 0\leq a\leq \left\lfloor {iL+j\over h}\right\rfloor
 =\begin{cases}i,&j\geq i,\\ i-1,&j<i.\end{cases}   \tag{1.2}
\]

In particular the smallest positive tail assignment is **one**, not a
quantity growing with `D`: for every `D>=2`, the row `(i,j)=(1,1)` admits
`a=1`.  There is consequently no high epsilon-adic separation between the
truncated and true determinants.

## 2. The one-tail term is genuinely present

Introduce the straight tail deformation

\[
 H_\epsilon(t)=G_L(t)+\epsilon R_h(t)               \tag{2.1}
\]

and let `P_D(epsilon)` be the Note 1425 mixed-radix determinant with
`G_L` replaced by `H_epsilon`; only coefficients through `DL` are needed.
For `D=2`, exact rational calculation gives

\[
 P_2(\epsilon)={160+234\epsilon-405\epsilon^2\over12960}.             \tag{2.2}
\]

Hence

\[
 {P'_2(0)\over P_2(0)}={117\over80}\ne0.             \tag{2.3}
\]

The minimum nonzero assignment `a=1` therefore survives the determinant
sum; it is not merely allowed by the row support.  It already lies on the
same main determinant scale as `P_2(0)`.  More generally there is no factor
`epsilon^{cD}` or `epsilon^{cD^2}` protecting the triangular minor.  The
`D=3` calculation in Note 1429 is even sharper:
`P'_3(0)/P_3(0)=216105418/7577955`, about `28.5`.

There is also a zero on the interpolation segment:

\[
 \epsilon_0={234+\sqrt{313956}\over810}
             =0.9806392185\ldots\in(0,1),            \tag{2.4}
\]

while `P_2(1)/P_2(0)=-11/160`.  Thus the fixed sparse Pluecker coordinate
cannot be kept nonzero along the most natural straight deformation.

## 3. The optimistic collision/tail optimization

There is nevertheless a real combinatorial surplus.  For a tail assignment
`(a_r)` to `N` rows, let

\[
 n_a=\#\{r:a_r=a\},\quad
 C=\sum_{a\geq0}{n_a\choose2},\quad A=\sum_r a_r.     \tag{3.1}
\]

If every same-terminal-index collision gives one unit of contraction and
every forced tail order gives one unit, the available order is

\[
                              Q=C+hA.                 \tag{3.2}
\]

Discarding the row-dependent upper bounds (1.2) can only decrease the
minimum.  The resulting unrestricted minimum `q_h(N)` is exact and simple:

\[
 \boxed{q_h(N)=\text{the sum of the }N\text{ smallest members, with
 multiplicity, of }\{r+ha:r,a\in\mathbb Z_{\geq0}\}.}                 \tag{3.3}
\]

Indeed, placing the `(r+1)`-st row in box `a` has marginal cost `r+ha`.
Lattice-point summation gives, when `h` and `N` are in the present range,

\[
 q_h(N)={2\sqrt2\over3}\sqrt h\,N^{3/2}+O(hN).       \tag{3.4}
\]

For the triangle, `N=binom(D+2,2)` and `h=D+2`, so

\[
                         q_h(N)={1\over3}D^{7/2}+O(D^3).               \tag{3.5}
\]

This lower bound applies a fortiori to every row-admissible assignment and
to every nonzero determinant term.

## 4. Exact threshold against the arithmetic cost

Let one ledger unit yield a logarithmic contraction `gamma>0`.  The exact
condition needed to beat the Note 1425 denominator cost is

\[
 \boxed{\gamma>{\binom{D+2}{3}\log(D+1)\over
                         q_{D+2}(\binom{D+2}{2})}.}    \tag{4.1}
\]

By (3.5), its right side is

\[
                         {\log D\over2\sqrt D}(1+o(1)).               \tag{4.2}
\]

Thus any genuinely uniform positive contraction per collision and per
tail-order unit would eventually beat the cubic-logarithmic arithmetic
cost.  With different constants `gamma_c,gamma_t`, replace (3.3) by the
sum of the `N` smallest numbers

\[
                    \{\gamma_c r+\gamma_t h a:r,a\geq0\}.            \tag{4.3}
\]

Its main term is

\[
 {2\sqrt2\over3}\sqrt{\gamma_c\gamma_t h}\,N^{3/2},                 \tag{4.4}
\]

so the triangle threshold is equivalently
`2 sqrt(gamma_c gamma_t) sqrt(D)>log D` up to lower-order terms.

This answers the ledger question positively but conditionally.  Equations
(3.5)--(4.2) count potential order; they do not manufacture the required
uniform contraction, prevent signed cancellation, or lower-bound the value
of the selected true-log minor.  Equations (2.2)--(2.4) show why that
missing analytic statement is substantive.

## 5. Singularity-theory verdict

Newton nondegeneracy, `mu`-constancy and Thom isotopy control a zero scheme,
Milnor data, or the topology of fibres.  They do not control one frozen
Pluecker coordinate of its presentation.  Note 1429 gives the elementary
constant-ideal example: the ideal remains `(x,y)` while a selected minor is
`1-epsilon` and vanishes.  The actual sparse determinant (2.2) supplies the
same warning inside the present tail family.

Consequently these tools can help prove flatness, multiplicity bounds, or
the existence of *some* nonzero chart, but they cannot by themselves
transfer the Note 1425 triangular lower bound to `epsilon=1`.  In fact a
fixed-chart zero-free theorem on the straight segment is false by (2.4).
What remains viable is one of the following stronger statements:

1. a direct sign/nonvanishing and quantitative lower-bound theorem at the
   true endpoint, with loss below the exact threshold (4.1); or
2. a controlled chart-changing theorem, with bounded arithmetic height,
   that always selects a surviving minor and still realizes the weighted
   surplus (4.3).

Thus singularity theory is useful for organizing the chart atlas, but a
determinant zero-free/sign theorem (or its chart-changing replacement) is
still the missing bridge.

## 6. Verification

`tools/check-mixed-radix-tail-ledger.py` verifies the exact row support,
the polynomial (2.2), its first variation and interior zero, the marginal
cost formula (3.3), and the triangle asymptotics and threshold.
