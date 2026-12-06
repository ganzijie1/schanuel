# The odd residues are a unitriangular corrected-`Q` jet

Status: the odd-residue completion of Note 1115 has an all-order closed
form in the genuine triangle/radial coordinates.  After correcting `Q` by
its pure radial value, the odd residuals are unitriangularly equivalent to

\[
 \widehat Q,\widehat Q^3,\widehat Q^5,\ldots .               \tag{1}
\]

For every fixed half component the transition determinant is a nonzero
power of `(2b-1)/2`.  For different `b` these spaces are nested, so the
number of required triangle directions is the largest odd depth, not the
sum over all components.  This proves formal ORC in the unrestricted
triangle/radial packet.

Passage to the **actual** old-row quotient is now seen to require no new
analytic identity: it is exactly the jet no-backflow statement `JNB(s,n)`
of Note 1113, together with the already isolated transport of the radial
correction.  The first actual odd jet is verified at `n=5`; arbitrary-page
actual ORC remains conditional on `JNB`, which itself is not yet proved.

## 1. Correcting the universal `Q` coordinate

Recall

\[
 A(y)={e^y-1\over y},\qquad
 F(x)={2(1+x)\over2+x},\qquad
 Q(x,y)=1-F(x)A(y).                           \tag{2}
\]

At `y=0`,

\[
 Q(x,0)=1-F(x)=-{x\over2+x}.                  \tag{3}
\]

Define the radial-corrected coordinate

\[
 \boxed{
 \widehat Q=Q-Q(x,0)=Q+{x\over2+x}
 =-F(x)(A(y)-1).}                              \tag{4}
\]

Because

\[
 Z={3x+x^2\over2}={3\over2}x+O(x^2),
 \qquad
 \widehat Q=-{1\over2}y+O(xy,y^2),            \tag{5}
\]

the Jacobian of `(Z,Qhat)` with respect to `(x,y)` is nonzero.  Hence

\[
 \mathbb Q[[x,y]]=\mathbb Q[[Z,\widehat Q]].   \tag{6}
\]

Equation (4) is the promised closed triangle/radial correspondence:
`Qhat` is one genuine `Q` row plus the pure radial series `x/(2+x)`, which
is a series in `Z`.  No new local generator is needed.

## 2. Closed rows for every odd residual

Put

\[
 r=2b-1\quad(b\ge1),\qquad C_b(y)=A(y)^r.
\]

For `j>=0`, define the closed odd-residue row

\[
 \boxed{
 \mathcal R_{b,j}(y)
 =\operatorname {Odd}_y\bigl(y^{2j}C_b(y)\bigr).}            \tag{7}
\]

Since

\[
 C_b(y)=1+{r\over2}y+O(y^2),                 \tag{8}
\]

one has

\[
 \mathcal R_{b,j}(y)
 ={r\over2}y^{2j+1}+O(y^{2j+3}).              \tag{9}
\]

Inverting (4) at fixed `x` gives

\[
 y=-2F(x)^{-1}\widehat Q+O(\widehat Q^2).      \tag{10}
\]

Therefore

\[
 \boxed{
 \mathcal R_{b,j}
 =-r\,2^{2j}F(x)^{-(2j+1)}
   \widehat Q^{2j+1}
   +O(\widehat Q^{2j+2}).}                   \tag{11}
\]

The displayed coefficient is a unit in `Q[[Z]]`.  Ordering by increasing
odd `Qhat` valuation, equations (7)--(11) give a unitriangular equivalence

\[
 \boxed{
 \operatorname {span}_{\mathbb Q[[Z]]}
 \{\mathcal R_{b,0},\ldots,\mathcal R_{b,H-1}\}
 =\operatorname {span}_{\mathbb Q[[Z]]}
 \{\widehat Q,\widehat Q^3,\ldots,
   \widehat Q^{2H-1}\}.}                     \tag{12}
\]

This proves the desired recursion for all odd depths: eliminate in
descending odd order, dividing at step `j` by the unit in (11).

## 3. Coefficient matrix and determinant

Using

\[
 c_{r,k}=[y^k]A(y)^r={r!S(r+k,r)\over(r+k)!}, \tag{13}
\]

the matrix of (7) on the odd monomial basis
`y,y^3,...,y^(2H-1)` is

\[
 \mathcal O_{r,H}(j,k)=
 \begin{cases}
 c_{r,2(k-j)+1},&k\ge j,\\
 0,&k<j,
 \end{cases}qquad0\le j,k<H.                \tag{14}
\]

It is upper triangular, with every diagonal entry `c_(r,1)=r/2`.  Hence

\[
 \boxed{
 \det\mathcal O_{2b-1,H}
 =\left({2b-1\over2}\right)^H\ne0.}           \tag{15}
\]

For a general even input

\[
 U(y)=\sum_{j=0}^Hu_jy^{2j},
\]

the residual of Note 1115 is simply

\[
 R_{n,b}(U;y)=
 \sum_{j=0}^{H-1}u_j\mathcal R_{b,j}(y)
 \pmod {y^{2H+1}},                            \tag{16}
\]

with the last input coefficient omitted because it lies at the finite top.
Thus (14) is exactly the earlier convolution residual, now written as
actual triangle/radial jets.

## 4. Why the triangle dimension is sufficient

Let `h=ceil(n/2)`.  Component `b` uses

\[
 H_b=h-1-b.
\]

Although summing the numbers `H_b` over `b` is quadratic, the required
spaces are nested by (12):

\[
 \mathcal O_{H_b}
 =\operatorname {span}\{\widehat Q,\widehat Q^3,
 \ldots,\widehat Q^{2H_b-1}\}.                \tag{17}
\]

The union over all `b>=1` is only

\[
 \boxed{
 \mathcal O_n=\operatorname {span}
 \{\widehat Q,\widehat Q^3,\ldots,
 \widehat Q^{2h-5}\},
 \qquad\dim\mathcal O_n=\max(h-2,0).}         \tag{18}
\]

Since `h-2<=n`, this packet fits inside the `n`-dimensional triangular
source-jet prefix.  Its largest order is at most `n-2`, so it also lies
strictly below the shell top; no new top-face generator is requested.

This sharing is essential.  If the residual rows were incorrectly counted
as independent separately for every string, their number would be

\[
 \sum_{b=1}^{h-2}(h-1-b)
 ={(h-1)(h-2)\over2}.                         \tag{18a}
\]

The first dimensional contradiction occurs at `n=13`, where `h=7` and
the false count is `15>13`.  (For even shells the first contradiction is
`n=14`, again `15>14`.)  Thus ORC cannot mean simultaneous independence of
all pairs `(b,j)`.  It means that, for each string, its Toeplitz residual
map is injective into the **same nested flag** (18).  In a joint Schur
matrix the shared odd-jet rows are included once, and every component uses
the appropriate prefix of them.

## 5. The first odd row for general `b`

Taking `j=0` in (11) gives

\[
 \boxed{
 \mathcal R_{b,0}
 =-(2b-1)F(x)^{-1}\widehat Q+O(\widehat Q^2).} \tag{19}
\]

Thus every component's first odd residual is the same first corrected
`Q` jet, with nonzero diagonal multiplier `-(2b-1)`.  At `(n,b)=(5,1)`
this is the single line represented in the actual boundary quotient by

\[
 e_{(41,3)}-e_{(42,5)}                       \tag{20}
\]

up to scale.  The second coordinate is the missing `(42,5)` direction of
Notes 1111--1112.  Formula (19) proves that this phenomenon is uniform in
`b`; only its scalar normalization changes.

## 6. Formal ORC versus actual ORC

Equations (4), (12), and (18) prove:

> **Formal ORC.**  In the unrestricted truncated `Z,Q` packet, every odd
> residual of every half component lies in the triangle/radial packet, and
> the residual flag has one-dimensional unit jumps in increasing odd
> depth.

To pass this statement through the finite source wall, one still needs the
actual source-jet prefix to retain these initial symbols.  This is exactly
the content of `JNB(s,n)` in Note 1113: no old-row correction may enter an
already completed source-jet prefix.  Conditional on `JNB` and on transport
of the radial series in (4), the unit initial coefficients (11) imply actual
ORC by filtered triangular elimination.

This dependence is real.  A local formal-series identity cannot by itself
exclude old-image backflow.  The current result removes ORC as a new
analytic determinant problem, but does not silently prove the outstanding
finite-wall `JNB` statement.

## 7. Verification

The all-order symbolic audit is

```text
python tools/check-odd-residual-corrected-q-jet.py --max-n 30
```

It verifies (13)--(18), all component nesting, and the nonzero transition
determinants.  The first actual boundary row can also be reconstructed with

```text
python tools/check-odd-residual-corrected-q-jet.py --max-n 8 --actual
```

The actual option checks both good primes and is substantially slower.

The elementary algebraic core is also certified for arbitrary matrix size
by `lean_checks/ORCCoreCheck.lean`: it proves
`Q-Q0=-F*(A-1)` over a commutative ring and proves that an upper-triangular
`H x H` matrix with constant diagonal `r/2` has determinant `(r/2)^H`.
The Lean theorem assumes upper triangularity and the diagonal formula; it
does not formalize the exponential/Stirling coefficient calculation or the
finite-wall no-backflow step.
