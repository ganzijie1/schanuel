# The first Hermite compression must respect the five-state pairing

With `S(i,j)=3^(i-j)K(i,j)`, Note 2261 is the Stein equation
\[
 S-ESE^T=GCG^T,
 \qquad G_{i,a}=\frac{x_a^i}{i+1}.
\]
Since every pair `(x_a,x_b)` on which `C_ab` is nonzero satisfies
`x_a x_b<1`, iteration is convergent and gives
\[
 S_{ij}=\sum_{k\ge0}\sum_{a,b}
 C_{ab}\frac{x_a^{i+k}x_b^{j+k}}
 {(i+k+1)(j+k+1)}.
\]
Thus the cross kernel really is a Cauchy-tail/finite-state kernel. It is an
indefinite one: `C` has inertia `(2,3,1)`, so cancellation between its five
effective states is the remaining nonvanishing problem.

The target can be put back on the diagonal by
\[
 D_i=2\sum_{l>i}\frac1{l^2}
 +\sum_{l>i}\frac{(1/3)^l}{l^2}
 -\sum_{l>i}\frac{(2/3)^l}{l^2}
 +2\sum_{l>i}\frac{(-1/2)^l}{l^2}
 -2\sum_{l>i}\frac{(1/2)^l}{l^2}.
\]
Then
\[
 D_i=\log2\log3-R_i,\qquad R_i\in\mathbf Q.
\]
Consequently the hybrid matrix with diagonal `D_i` and off-diagonal `S_ij`
is rational under the assumption `log(2)log(3) in Q`. This is a valid
arithmetic bridge, although it is not yet a common positive moment kernel.

Two low-complexity compression tests give useful exclusions.

1. Without Hermite compression, its principal determinants decay only on
   the `exp(-O(n log n))` scale; this cannot pay the determinant denominator.
2. The naive double binomial transform `(1-E)^n` grows approximately like
   `exp(+0.6 n^2)` in the tested range. The reason is structural: the six
   individual state nodes include `3/2` and `2`, even though every *paired*
   product occurring in `C` is less than one.

Therefore the Catalan polynomial-row machine must be adapted to the edges of
the rank-five state pairing. A one-variable Hermite factor applied blindly
to both indices destroys the good paired contraction. The next optimization
is finite: choose distinct rational row and column polynomials and minimize
`|P(x_a)Q(x_b)|` only on the twelve directed edges where `C_ab` is nonzero,
while retaining the diagonal target boundary and accounting for coefficient
denominators.
