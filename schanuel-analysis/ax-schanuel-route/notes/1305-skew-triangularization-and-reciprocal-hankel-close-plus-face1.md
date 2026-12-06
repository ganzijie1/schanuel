# Skew triangularization and reciprocal Hankel complementation close plus FACE-1

## 1. The universal skew flag determinant

For an `n x n` matrix `M`, define

\[
 \Psi_M:\operatorname{Skew}_n\longrightarrow\operatorname{StrictUp}_n,
 \qquad S\longmapsto\operatorname{strictup}(MS). \tag{1.1}
\]

The source and target both have dimension `n(n-1)/2`. With compatible
coordinate orders,

\[
 \boxed{
 |\det\Psi_M|=\prod_{k=1}^{n-1}|\Delta_k(M)|.}   \tag{1.2}
\]

The proof is the skew analogue of Note 1302. On the dense leading-minor
chart write `M=LU`, with `L` unit lower triangular and `U` upper
triangular. The `L` action is unit triangular on strict-upper outputs.
For `U`, the variable `S_(i,j)`, `i<j`, has leading coefficient `u_(i,i)`.
Thus the determinant is

\[
 u_{00}^{n-1}u_{11}^{n-2}\cdots u_{n-2,n-2}
 =\prod_{k=1}^{n-1}\Delta_k(M),                 \tag{1.3}
\]

up to the fixed coordinate-order sign. Polynomial continuation proves
(1.2) for every `M`.

## 2. Far upper entries are old rows; the superdiagonal is current

Set `n=s+1`. For the plus block, the low coefficient matrix `A` satisfies
`A^T=-A` on every old reflected pair. Let `F` be the reciprocal-logarithm
terminal functional matrix and `J` reverse source indices. Put `M=FJ` and
`S=JAJ`.

For original source row `i`, write `c=n-i`. Its old terminal equations are

\[
                         m<c-1,                  \tag{2.1}
\]

whereas its first current remainder is `m=c-1`. Hence in `MS`:

* entries at least two steps above the diagonal are precisely the old
  equations;
* the first superdiagonal entries are precisely the first current
  remainders.

The leading minors of `M` are the positive initial-row Gregory flag minors
of Note 1301. Therefore (1.2) says that setting all far-upper entries to
zero leaves the `s=n-1` superdiagonal entries as free coordinates.

## 3. Explicit rank-two inverse frame

Use the prefix-null vectors `x_k` and pivots `alpha_k` of Note 1303. Then

\[
 \boxed{
 \Psi_M^{-1}(E_{k,k+1})=
 {x_kx_{k+1}^T-x_{k+1}x_k^T\over\alpha_k},
 \qquad0\le k<n-1.}                             \tag{3.1}
\]

Indeed, after multiplication by `M`, every strict-upper entry vanishes
by the prefix null conditions or support bounds, except `(k,k+1)`, whose
value is `alpha_k` before normalization.

The first row of (3.1) is supported in `0,...,k+1`; its coefficient at
`k+1` is `(x_k)_0/alpha_k`, nonzero by Gregory flag positivity. After
reversal, the map from all `s` superdiagonal remainders to the effective
top low-coefficient row is anti-triangular and invertible.

## 4. Both remaining determinants are shifted reciprocal-log Hankel minors

The plus top polynomial has degree `<B-1`, and its consecutive terminal
coordinates are

\[
                         c_{s+1,B-s-1},\ldots,c_{s+1,B-2}. \tag{4.1}
\]

Convolution by `h(T)=T/log(1+T)` and column reversal show that the full
`s x s` terminal determinant is a nonzero flag factor times

\[
 D_s^{(q)}(h),\qquad q=B-2s.                    \tag{4.2}
\]

Put `b=s-a`. The first `b` rank-two frames affect only the last `b` low
coefficients. Therefore the Jacobi-complementary southwest minor factors
as a nonzero anti-triangular flag determinant times

\[
 D_b^{(q+a)}(h).                                 \tag{4.3}
\]

Both determinants satisfy the exact admissibility equality

\[
 s+q-1=b+(q+a)-1=B-s-1\ge0.                    \tag{4.4}
\]

If the shift is positive, Note 1304 applies the strict Gregory moment
determinant. If it is nonpositive, the reciprocal-series identity
(1304.3.2) converts it to an explicit Hilbert--Cauchy determinant.
Consequently both (4.2) and (4.3) are nonzero for every valid page.

## 5. Lowest even page

When `s=2L`, one has `B=s+1=n`, and the cell `(n,n)` has total degree
`Q+1` in `(i,j)` coordinates, so its associated `(p,k)` diagonal lies on
the current rather than old wall. The top source polynomial has degree
`<B-1`; its omitted diagonal coefficient is determined after convolution
and never enters either the far-upper old equations or the selected
superdiagonal current rows. Thus the rank-two frame above applies without
adding a false skew-diagonal equation. In (4.4) the complementary order is
zero at the endpoint, and the reciprocal Hankel determinant is the empty
unit determinant, exactly as required.

## 6. Completion of FACE-1

Jacobi's inverse-minor identity now gives the actual plus FACE-1 Schur
determinant as the nonzero southwest determinant divided by the nonzero
full terminal determinant, with the reversal and `A^T=-A` signs recorded.
Together with Note 1304:

\[
 \boxed{\text{FACE-1 PAD\'E of Note 1297 holds in both signs for all
 valid }s,L.}                                    \tag{6.1}
\]

The exact checker

```text
python tools/check-plus-face1-rank-two-frame.py 5 3 4
```

reconstructs the entire original plus Schur matrix, not only its
determinant. The analogous minus checker is recorded after Note 1303.
The next local theorem is FACE-2 EXTENSION, including its exceptional
`k=-1` reflected source-wall row and the rational-face anchor coefficient.
