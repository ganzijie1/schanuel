# The complete Hermite-depth packet is triangular

## 1. Result

Fix the diagonal weight

\[
 m=d-q.
\]

The failure found in Note 1117 is the first column of a uniform all-order
packet.  For `2<=n<=m`, select the honest source coordinate

\[
 C_n=(u,a,r,v)=(0,m-n,0,1),                  \tag{1}
\]

and define

\[
 A^{(m)}_{q,n}=H_{q,m+q}(C_n),\qquad 2\le q,n\le m. \tag{2}
\]

Then `A^(m)` is lower triangular and

\[
 \boxed{A^{(m)}_{n,n}={1\over n!}.}          \tag{3}
\]

Consequently

\[
 \boxed{\det A^{(m)}=\prod_{n=2}^{m}{1\over n!}\ne0.} \tag{4}
\]

Thus the full Hermite-depth packet, rather than a scalar two-row recurrence,
is forced at every fixed weight.

## 2. Closed Stirling formula

Write `s(q,k)` for the signed Stirling number of the first kind and put

\[
 N_a(\beta)=
 \begin{cases}
 1,&\beta=0,\\
 (-1)^\beta\binom{a+\beta-1}{\beta},&a>0,\ \beta>0,\\
 0,&a=0,\ \beta>0.
 \end{cases}                                  \tag{5}
\]

For all `q>=0` and `2<=n<=m`, the packet entry is

\[
 \boxed{
 A^{(m)}_{q,n}=
 \sum_{\ell=n}^{\lfloor(q+n)/2\rfloor}
 N_{m-n}(q+n-2\ell)
 { (q+n-\ell)!\,s(q,q+n-\ell)
  \over \ell!\,q!}.}                         \tag{6}
\]

An empty sum is zero.  Formula (6) is the requested general-`q` expression;
it includes the Newton source-jet transport exactly.

Equivalently, with `L=log(1+T)`, it is the coefficient

\[
 A^{(m)}_{q,n}=[T^qw^{m+q}]
 w^{m-n}(1+Lw)^{-(m-n)}\big((1+T)^{w^2}-1\big). \tag{7}
\]

Equation (7) is the generating function of the fixed-weight packet.

### Proof of (6)

At `C_n`, choose the negative-binomial degree `beta` and the Hermite degree
`ell>=1`.  Matching the `w` degree gives

\[
 \beta+2\ell=q+n.                            \tag{8}
\]

The raw `t` degree is

\[
 k=\beta+\ell=q+n-\ell.                     \tag{9}
\]

Newton transport contributes

\[
 [T^q]\log(1+T)^k={k!s(q,k)\over q!}.        \tag{10}
\]

Since (10) vanishes unless `k<=q`, equation (9) forces `ell>=n`.
Combining (8)--(10), the coefficient `1/ell!` from the first Hermite factor,
and the negative-binomial coefficient (5) gives (6).

If `q<n`, the range in (6) is empty.  If `q=n`, it contains only
`ell=n`, for which `beta=0`, `k=n`, and `s(n,n)=1`.  This proves
(3)--(4).

## 3. Odd boundary differences

The odd boundary difference of Note 1111 stays on the same weight diagonal:

\[
 Y_q=H_{q-1,m+q-1}-qH_{q,m+q}.               \tag{11}
\]

On the packet (1), its matrix is

\[
 B^{(m)}_{q,n}=A^{(m)}_{q-1,n}-qA^{(m)}_{q,n}. \tag{12}
\]

Because `A_(q-1,n)=0` when `q=n`, equations (3) and (12) give

\[
 \boxed{B^{(m)}_{n,n}=-{1\over(n-1)!}.}      \tag{13}
\]

The matrix `B^(m)` is therefore lower triangular and

\[
 \boxed{\det B^{(m)}=(-1)^{m-1}
 \prod_{n=2}^{m}{1\over(n-1)!}\ne0.}         \tag{14}
\]

This states precisely how the odd boundary differences handle the new
`v` channels.  They do **not** make the new channel vanish inside (11).
Rather, each `Y_n` has the nonzero pivot `-1/(n-1)!` on the newly activated
coordinate `C_n`, so the family eliminates the complete Hermite-depth packet
triangularly.

For `n=2`, (13) is `-1`; after undoing the normalization in (11), this is
exactly the second-Hermite obstruction `1/2` of Note 1117 viewed in its
dedicated boundary row.

## 4. What this proves for the rim cascade

At every fixed label weight, the ordinary rows have an explicit invertible
Hermite packet (4), and the odd boundary rows have the equally explicit
invertible packet (14).  Hence no `v=1` Hermite-depth residue can remain
uncontrolled once the matching boundary rows are present.  This is an
all-order statement and explains the factorial coefficient `q` in the
boundary difference.

This is not yet the full containment `C_s subset row(E_s)`.  The actual
Ferrers cascade selects finite, interlaced subsets of the `q` values, and the
remaining source coordinates (`u>0`, radial `r>0`, and `v>1`) must be shown
to be ordered after the packet pivots (1), without backflow.  The present
result closes the first mandatory new channel and supplies the diagonal
block for that final block-triangular proof.

## 5. Verification

Run

```text
python tools/check-hermite-depth-packet.py
```

The checker compares (6) entrywise with the genuine Newton rows, verifies
both triangular matrices and their diagonal products for `s=1,...,8`, and
does so at two independent good primes.  The derivation above is over the
rationals.
