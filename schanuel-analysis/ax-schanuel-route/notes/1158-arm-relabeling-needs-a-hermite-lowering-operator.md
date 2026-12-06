# Arm relabeling: `H_1(J)` is insufficient by itself

## 1. Exact active symbol

Introduce a bookkeeping variable `z` for the Hermite-degree coordinate.
The coefficient formula is encoded by

\[
 \Phi_{a,r,v}(t,z)=
 z^{a+r}(2+t)^r(1+t)^{-a}H_v(tz^2),
 \qquad H_v(x)=\left(\frac{e^x-1}{x}\right)^v.       \tag{1}
\]

Indeed, the coefficient of `t^k z^d` is exactly the finite Toeplitz
coefficient `[t^k w^d]g_(a,r,v)` used in the scripts.

## 2. Spine factorization versus arms

For spines `(r=0,a=0 or 1)`, the prefactor `z^(a+r)` is unchanged when
passing from `v-1` to `v`; therefore multiplication by

\[
H_1(tz^2)
\]

is the closed lift of Note 1156.

For an arm at level `q=s-v`, with labels

\[
 (a,r)=(n-r,r)\quad\text{or}\quad(n-r-1,r),
 \qquad n=2q+1,
\]

the corresponding labels at level `v-1` have `n'=n+2`.  The natural
relabels are

\[
 (a,r)\mapsto(a+2,r),
 \qquad	ext{or}qquad
 (a,r)\mapsto(a+1,r+1).                               \tag{2}
\]

In both cases

\[
 (a'+r')-(a+r)=2.                                   \tag{3}
\]

Thus the lower-level symbol has an extra factor `z^2`:

\[
 \Phi_{a',r',v-1}
 =z^2\,\Psi(t,z)H_{v-1}(tz^2),                       \tag{4}
\]

where `Psi` is the corresponding rational `(1+t),(2+t)` factor.  Applying
`H_1(J)` gives `z^2 Psi H_v`, but the current arm requires `Psi H_v`
without `z^2`.

## 3. First obstruction

The arm lift would therefore require a Hermite-lowering operation

\[
 z^{-2}H_1(J),                                      \tag{5}
\]

possibly combined with multiplication by a finite polynomial in `t` to
adjust the `(1+t)` and `(2+t)` factors.  The lower Toeplitz/Hermite algebra
contains only nonnegative powers of `J`; its support law sends
`(Q,d)` to `(Q+r,d+2r)` with `r>=0`.  No such operator can lower `d` by two.

Therefore `H_1(J)` alone cannot produce an arm lift with the current
leading Hermite degree.  Any successful arm construction must use an
additional lowering relation: a finite wall correction, a syzygy between
the two relabeled arms in (2), or an explicit quotient by a pure kernel.

This is the first exact obstruction; it occurs before determinant issues.

## 4. Checker

`tools/check-d2-arm-relabel-obstruction.py` verifies (1)--(3) symbolically
for all active arms with `s<=5` and confirms that every natural lower-level
relabel increases `a+r` by exactly two.  Hence the missing `z^{-2}` factor
is uniform, not a page-one accident.

