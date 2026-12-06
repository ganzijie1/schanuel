# The two-dimensional cascade is causal but not totally nonnegative

Status: flattening the all-order coefficients of Note 1101 into the
actual `(source,deficit)` lattice does not preserve total nonnegativity.
In the natural causal order there is already a `2 x 2` minor equal to
`-2`, using the identity term and the first lift.  Nevertheless the full
change-of-chart kernel is unit upper triangular when source position is
ordered first, so every principal finite truncation has determinant one.
Moreover its scalar multiplier factors exactly as a finite Pascal factor
times a one-variable exponential tail.  The latter has explicit
reciprocal-factorial Hankel minors, giving a viable signed order for the
non-principal wall block.

## 1. The exact two-dimensional kernel

Write

\[
 t^{-1}B_d
 =A_d+\sum_{q\ge1}\sum_{\ell=1}^{q+1}
 a_{q,\ell}t^q A_{d+q+\ell-1},                 \tag{1}
\]

where

\[
 a_{q,\ell}={1\over\ell!}{q+\ell\choose q-\ell+1}.
\]

Include the identity coefficient by putting `a_(0,1)=1`.  The induced
translation kernel is

\[
 \boxed{
 \mathcal K_{(u,d),(U,D)}=
 \begin{cases}
  1,&U=u,\ D=d,\\
  a_{q,\ell},&q=U-u\ge1,\quad
    \ell=D-d-q+1\in[1,q+1],\\
  0,&\text{otherwise}.
 \end{cases}}                                    \tag{2}
\]

Thus a nonidentity step satisfies

\[
 \Delta u=q,
 \qquad
 \Delta d=q+\ell-1\in[q,2q].                   \tag{3}
\]

There is a useful cone-coordinate form.  Put

\[
 i=d-u,\qquad j=2u-d.
\]

Then `u=i+j`, `d=2i+j`, and a step in (2) becomes

\[
 \Delta i=\ell-1=:a\ge0,
 \qquad
 \Delta j=q-\ell+1=:b\ge0.                    \tag{4}
\]

Its coefficient is

\[
 c_{a,b}={1\over(a+1)!}{2a+b+1\choose b}.       \tag{5}
\]

This explains the Pascal array of Note 1101: it is the coefficient table
of the positive cone steps.  It does not imply total nonnegativity after
the two cone coordinates are flattened into one row order.

## 2. The smallest negative minor

Order both row and column labels lexicographically by `(u,d)`, the natural
causal order.  Take rows

\[
 (0,0),(0,1)
\]

and columns

\[
 (0,1),(1,1).
\]

Equation (2) gives

\[
 \begin{pmatrix}
 \mathcal K_{(0,0),(0,1)}&\mathcal K_{(0,0),(1,1)}\\
 \mathcal K_{(0,1),(0,1)}&\mathcal K_{(0,1),(1,1)}
 \end{pmatrix}
 =
 \begin{pmatrix}0&2\\1&0\end{pmatrix},         \tag{6}
\]

so

\[
 \boxed{\det=-2}.                               \tag{7}
\]

This is minimal in both size and lift depth: order-one minors are
nonnegative, while (7) uses only `q=0,1`.  The three labels form a chain in
the coordinatewise `(u,d)` order,

\[
 (0,0)<(0,1)<(1,1),
\]

so every common row/column linear extension of that causal order contains
the same negatively oriented minor.  Hence the full two-dimensional
kernel is not TN in any common causal item order.

The failure is exactly what was missing in Note 1101: a translated copy
of the positive Pascal array can cross an identity pivot when the two
lattice coordinates are flattened.

## 3. A viable item order and what it proves

Order labels first by increasing source position `u`, then by any fixed
deficit order.  From (2), every off-diagonal nonzero entry has `U>u`, and
the block with `U=u` is the identity in `d`.  Therefore, for every finite
label set `F`,

\[
 (\mathcal K_{x,y})_{x,y\in F}
\]

is unit upper triangular and

\[
 \boxed{\det \mathcal K_{F,F}=1}.               \tag{8}
\]

Thus the all-order chart change itself is nonsingular on every principal
finite truncation.  Total nonnegativity is stronger than needed for this
statement and is false.  What remains for `AWT` is non-principal: the wall
Schur block uses different surviving row and column Ferrers sets, so (8)
does not determine its determinant.

The safe term order for elimination is consequently

\[
 u\ \text{first},\qquad d\ \text{second},       \tag{9}
\]

or equivalently total cone degree `i+j` first.  It preserves causality and
pushes all possible sign questions into the finite boundary Schur block.

## 4. Exact finite-Pascal/exponential factorization

There is a simpler scalar factorization before expanding in the `A_d`
basis.  Put

\[
 x=tw,\qquad y=tw^2,
 \qquad A(y)={e^y-1\over y}.
\]

Since `z=w/(1+tw)`, the multiplier relating `t^(-1)B_d` to `A_d` is

\[
 \boxed{
 {\Phi(t,z)\over z^2}
 =(1+x)^2A(y).}                                  \tag{10}
\]

Hence the cascade separates into

\[
 (1,2,1)\quad\text{in the `x` direction},
 \qquad
 {1\over(n+1)!}\quad(n\ge0)\quad
 \text{in the `y` direction}.                  \tag{11}
\]

The first factor is the path matrix of two successive Pascal steps and is
totally nonnegative.  All long-range behavior lies in the single-variable
exponential tail.  This factorization is exact; unlike TN of the flattened
kernel, it survives finite coefficient extraction provided the wall rows
are indexed compatibly by the two step counts.

## 5. Reciprocal-factorial Hankel blocks

For integers `r>=0`, define

\[
 H_h(r)=\left({1\over(i+j+r)!}\right)_{0\le i,j<h}.
\]

Then

\[
 \boxed{
 \det H_h(r)=
 (-1)^{h(h-1)/2}
 {\displaystyle\prod_{i=0}^{h-1}i!
  \over
  \displaystyle\prod_{i=0}^{h-1}(r+h+i-1)!}.}  \tag{12}
\]

To prove (12), multiply row `i` by `(r+i+h-1)!`.  Column `j` becomes the
monic polynomial

\[
 {(r+i+h-1)!\over(r+i+j)!}
 =(r+i+j+1)_{h-1-j}
\]

of degree `h-1-j` in `r+i`.  Reversing the columns gives the ordinary
Vandermonde determinant.  Column reversal supplies
`(-1)^(h(h-1)/2)`, and

\[
 \prod_{0\le i<k<h}(k-i)=\prod_{i=0}^{h-1}i!.
\]

For the coefficients of `A(y)`, replace `r` by `r+1` in (12).  Therefore
any finite-wall half Schur block which, after removing its square Pascal
factors, has entries

\[
 [y^{i+j+r}]A(y)={1\over(i+j+r+1)!}              \tag{13}
\]

is automatically nonzero, with a completely controlled sorting sign.

Equation (13) is the precise recognition criterion still to be checked
against the `Q,P,rho` wall labels.  The factorization (10) makes this much
more plausible, but without that index identification it is a conditional
Hankel reduction rather than a proof of the whole `AWT` determinant.

## 6. Verification

Run

```text
python tools/check-two-dimensional-cascade-kernel.py --size 7
```

The checker verifies (1)--(7), unitriangular principal truncations, (10),
and the Hankel formula (12) through the requested size.
