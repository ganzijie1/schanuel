# Note 2142. The raw \(D\)-gauge is exact but worsens the first primitive-energy window

## 1. Exact subfamily tested

Note 2141 leaves an arbitrary integral zero-period gauge \(H_{rk}\).  The
smallest Catalan choice is to reuse the reflected \(D\)-row:
\[
H_{rk}(u)=\sum_{m<n}\epsilon_{rm}D_r(u)u^m
B(m+b_g+k+1,q_g+1).                                  \tag{1.1}
\]
The corresponding arctangent numerator is
\[
R_{rk}=4A(P_{rk})+(1+u^2)H_{rk},                       \tag{1.2}
\]
so conditional rationality is exact by Note 2141.  Every beta factor and
every integral of \(D_r(u)u^m\) was formed in \(\mathbf Q\); each column
was cleared by its actual lcm, and the determinant polynomial was divided
by its complete content before evaluation at \(e+\pi\).

The test used consecutive features, the standard reflected Catalan rows,
two beta gauges \((b_g,q_g)=(0,1),(1,1)\), both global orientations, and
the twenty all-order phase laws from Note 2052.  This gives 80 exact gauge
packets at each order.

## 2. Result

Let
\[
E_n={1\over n^2}\log|f_n(e+\pi)|                     \tag{2.1}
\]
for the primitive integer polynomial \(f_n\).  The ungauged baseline and
best raw-\(D\) gauge are:

| \(n\) | baseline | best raw-\(D\) gauge |
|---:|---:|---:|
| 3 | 0.830986367790451 | 0.930435596472207 |
| 4 | 0.920158213988945 | 1.382612283120887 |
| 5 | 0.985219889132832 | 1.589484436047964 |
| 6 | 1.108451187162699 | 1.880780699110895 |
| 7 | 1.129890258382824 | 2.007690886603349 |
| 8 | 1.001962547743312 | 1.840316174940509 |

All values are positive, and the gauge is worse than the corresponding
baseline at every tested order.  This is a finite exact reconnaissance,
not an all-order no-go.

## 3. Consequence

The zero-period lattice is a real extension of the exact mixed kernel, but
an unpaired \(D\)-moment merely adds a large rational matrix.  The next
candidate must use the **contact residual** of the Catalan pair,
\[
{tP_r\over\sqrt{1-t^2}}-D_r=O(t^L),                  \tag{3.1}
\]
so that the gauge cancels a leading analytic channel before denominator
clearing.  In practice this means constructing the gauge in the rational
\(w\)-coordinate of the two-sheet involution and only then applying the
period projection of Note 2141.  Repeating the raw \(D\)-gauge with more
phase masks is not supported by this ledger.

Run `python tools/explore-note2141-gauge-completed-catalan.py`.

