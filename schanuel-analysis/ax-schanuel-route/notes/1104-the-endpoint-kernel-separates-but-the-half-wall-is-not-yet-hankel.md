# The endpoint kernel separates, but the half wall is not yet a Hankel block

Status: the exact change from the endpoint column `B_d` to `A_d` has the
separated kernel

\[
 K(x,y)=(1+x)^2A(y),\qquad A(y)={e^y-1\over y}.
\]

The `y` factor has explicit nonzero reciprocal-factorial Hankel
determinants.  This does not yet prove half-wall injection.  The selected
vertices `p_(n,b)` of Note 1091 are descendants in the `x^2=Ty` direction,
and the finite wall imposes a `b`-dependent lower cutoff.  Thus, after the
currently proved reductions, the half wall is a `T`-shifted Ferrers
truncation, not a consecutive Hankel block of `A(y)`.  Identifying it with
such a block would require precisely the missing invariance of the old-row
quotient.

## 1. The exact endpoint kernel

Put

\[
 x=tw,\qquad y=tw^2,
\]

and use the endpoint columns

\[
 A_d=(d,0,0),\qquad B_d=(d-2,0,1).
\]

In the normalized coordinate `z=w/(1+x)`, their source series satisfy

\[
 g_{A_d}=z^d,
\]

while the general source formula of Note 1094 gives

\[
 g_{B_d}=w^{d-2}(1+x)^{-(d-2)}(e^y-1).
\]

Consequently

\[
 \boxed{
 t^{-1}g_{B_d}=g_{A_d}K(x,y),\qquad
 K(x,y)=(1+x)^2{e^y-1\over y}.}                \tag{1}
\]

This is a pair-column change, not the all-order already-iterated cascade
of Note 1101.  Expanding (1) gives

\[
 K(x,y)=
 \sum_{h=0}^2\sum_{j\ge0}
 {\binom2h\over(j+1)!}x^hy^j.                 \tag{2}
\]

The monomial `x^h y^j` changes a coefficient label by

\[
 (\Delta q,\Delta d)=(h+j,h+2j).               \tag{3}
\]

In the notation `(q,ell)` of Note 1101, (3) is the three-band part
`ell=j+1`, `q=j+h`; iteration and merging of these pair changes produces
the wider Pascal cascade.

Equation (1) is the useful simplification: before imposing the relative
wall quotient, the only non-polynomial factor is the one-variable series
`A(y)`.

## 2. The reciprocal-factorial Hankel determinant

For `m>=1` and `r>=0`, set

\[
 H_m(r)=\det\left({1\over(r+i+j)!}\right)_{0\le i,j<m}.
\]

Factoring `1/(r+i+m-1)!` from row `i` leaves, in column `j`, a monic
polynomial in `r+i` of degree `m-1-j`.  Reversing the columns turns its
determinant into a Vandermonde determinant.  Therefore

\[
 \boxed{
 H_m(r)=(-1)^{\binom m2}
 {\displaystyle\prod_{i=0}^{m-1}i!
  \over
  \displaystyle\prod_{i=0}^{m-1}(r+m+i-1)!}\ne0.}             \tag{4}
\]

Since

\[
 A(y)=\sum_{j\ge0}{y^j\over(j+1)!},
\]

its consecutive coefficient block has determinant

\[
 \det([y^{r+i+j}]A(y))_{0\le i,j<m}
 =H_m(r+1)
 =(-1)^{\binom m2}
 {\prod_{i=0}^{m-1}i!\over
  \prod_{i=0}^{m-1}(r+m+i)!}.                  \tag{5}
\]

Thus the `y`-Hankel route would settle nonvanishing immediately if the
relative half-wall matrix were diagonally/unitriangularly equivalent to a
block in (5).  Reversing one boundary order removes the displayed
alternating sign, as expected in an LGV convention.

## 3. Every reciprocal-factorial minor is strictly sign regular

The consecutive formula (4) extends to arbitrary row and column orders.
Let

\[
 0\le r_1<\cdots<r_m,\qquad
 0\le c_1<\cdots<c_m,
\]

and put `M_(ij)=1/(r_i+c_j)!`.  Then

\[
 \boxed{(-1)^{\binom m2}\det M>0.}             \tag{6}
\]

Reverse the rows of `M` and choose `L` large enough that

\[
 \lambda_i=L+r_{m+1-i}+i,\qquad
 \mu_i=L+i-c_i                                  \tag{7}
\]

are nonnegative.  Strict increase gives

\[
 \lambda_i-\lambda_{i+1}
 =r_{m+1-i}-r_{m-i}-1\ge0,
 \qquad
 \mu_i-\mu_{i+1}=c_{i+1}-c_i-1\ge0.
\]

Also `lambda_i-mu_i=r_(m+1-i)+c_i>=0`, so `mu subset lambda`.
Under the exponential specialization

\[
 h_k={1\over k!}\ (k\ge0),\qquad h_k=0\ (k<0),
\]

the Jacobi--Trudi matrix is exactly

\[
 h_{\lambda_i-\mu_j-i+j}
 ={1\over(r_{m+1-i}+c_j)!}.                    \tag{8}
\]

If `N=|lambda/mu|=sum_i r_i+sum_j c_j`, then

\[
 s_{\lambda/\mu}(h_k=1/k!)
 ={f^{\lambda/\mu}\over N!}>0,                \tag{9}
\]

because every skew Young diagram has a standard tableau (and the empty
diagram has value one).  Undoing the row reversal proves (6).

Consequently a nonconsecutive Ferrers selection of *pure* `y` orders is
not an obstruction.  If the relative wall matrix reduces to
`1/(r_i+c_j)!` for any strictly increasing order sets, it is already
nonzero.  The remaining issue is the word *pure*: the half path carries
additional radial `T` powers before taking the old-row quotient.

## 4. What the selected half path actually follows

The half-shell generator of Note 1091 is

\[
 M_{n,b}=Q^aP^b\rho,\qquad a=n-1-2b,
\]

and its initial toric term is

\[
 \overline M_{n,b}=(X+Y)^a(TY)^bX.             \tag{10}
\]

Here `X=x`, `Y=y`, and

\[
 \boxed{P={x^2\over2}={Ty\over2}.}             \tag{11}
\]

This distinction is decisive.  A `y` step has label displacement `(1,2)`,
whereas the quadratic half-path step `x^2=Ty` has displacement `(2,2)`.
The quadratic component of Note 1091 is

\[
 (q,d)=(q_0+2\ell+r',d_0+2\ell+r'),
 \qquad0\le\ell\le b,\quad0\le r'\le\ell.    \tag{12}
\]

Its lexicographically first branch `r'=0` is therefore the
`(x^2)^ell=T^ell y^ell` branch, not the pure `y^ell` branch.

The finite lower wall selects

\[
 \ell_0(b)=\max\left(0,
 \left\lceil{B-q_0\over2}\right\rceil\right),
 \qquad q_0=B+s-n+1-b,                         \tag{13}
\]

so equivalently

\[
 \boxed{
 \ell_0(b)=\max\left(0,
 \left\lceil{n-1+b-s\over2}\right\rceil\right).}             \tag{14}
\]

The candidate is

\[
 p_{n,b}=(q_0+2\ell_0(b),2+b+2\ell_0(b)).      \tag{15}
\]

The allowed depths are the truncated interval

\[
 \ell_0(b)\le\ell\le b.                       \tag{16}
\]

Both the extra `T^ell` in (11) and the row-dependent lower limit (14) are
invisible in a one-variable Hankel matrix.  For example, at `n=s=5`,
`ell_0(0)=ell_0(1)=0` but `ell_0(2)=1`; the last half row begins one
quadratic step later than the first two.  This is a genuine Ferrers cut,
not a common Hankel shift.

## 5. Why quotienting by `T_n` does not yet remove the radial factor

The factor `(1+x)^2` in (1) is a causal unit on the complete formal module
and modulo a plain finite source truncation.  It may therefore be removed
before taking a relative quotient.  But the stable-boundary problem uses

\[
 M/(L_{\rm old}+T_n),                           \tag{17}
\]

not the plain module `M/t^BM`.  Note 1095 shows that a causal unit need not
preserve the embedded old-row subspace.  Hence one cannot conclude that
`(1+x)^2` disappears from (17).

Likewise the toric equality `x^2=Ty` does not permit cancellation of the
factor `T` at the finite wall.  Doing so would assert saturation of the
old image in the radial direction, exactly the pointed initial-module
statement which remains open in Notes 1091--1095.

Even if quotienting by the full-triangle part `T_n` removes every
`r'>0` branch of (12), the surviving `r'=0` branch carries the radial
factor `T^ell` from (11).  Strict sign regularity in Section 3 shows that
the varying depth (14) would be harmless if it merely selected
nonconsecutive pure `y` orders.  The proved data still do not yield

\[
 \det\left({1\over(i+j+r)!}\right).
\]

They yield a relative, `T`-shifted Ferrers minor whose entries have not yet
been shown to be a reciprocal-factorial kernel at any row and column index
sets.

## 6. A sufficient factorial-kernel reduction lemma

Section 3 can finish the half-wall block if one proves the following two
statements in the relative quotient (17):

1. multiplication by `(1+x)^2` preserves `L_old+T_n`, so its two
   triangular `x` bands may be removed;
2. the surviving `x^2=Ty` strings are radially saturated, so their `T`
   factors can be removed or incorporated into row and column index sets,
   leaving entries `1/(r_i+c_j)!` with both index sets strictly increasing.

Under these hypotheses the half-wall matrix is diagonally and
unitriangularly equivalent to the matrix of Section 3, and is nonzero by
(6).  Consecutive orders and a common offset are unnecessary.  At present,
items 1--2 are not consequences of the formal toric or Pascal
calculations.  They are a sharpened form of `WI/AWT`, not a proof of it.

The useful outcome is therefore exact but conditional: the endpoint
kernel isolates a universal factorial Hankel determinant as the likely
last factor, while (11)--(16) locate the remaining obstruction entirely in
the finite-wall `T` truncation and the old-row relative image.

## 7. Verification

Run

```text
python tools/check-endpoint-kernel-half-wall.py --size 7
```

The checker verifies (2)--(5), arbitrary minors in (6) through the requested
finite range, the displacement dictionary (3), and the varying cutoff (14)
for the first half shells.  It does not claim the relative quotient
identifications in Section 6.
