# The power-Legendre packet has the Newton four-level initial symbol

The analytic Legendre--Hadamard germs admit an exact filtered comparison
with the Newton resonance bicomplex.  Its lattice cost is quadratic, not
cubic.

Put
\[
 a(x)={x+1\over x-1},
 \qquad
 U_k(x)=(x-1)^kP_k(a(x)).                         \tag{1}
\]
The classical binomial form of the Legendre polynomial gives
\[
 \boxed{U_k(x)=\sum_{j=0}^k {k\choose j}^2x^j.}  \tag{2}
\]
Thus `U_k` is an integral monic polynomial of degree `k`.  The change from
`1,x,...,x^(M-1)` to `U_0,...,U_(M-1)` is integral unitriangular.

For the companion polynomial `W_(k-1)` of Note 2344, define
\[
 V_k(x)=(x-1)^kW_{k-1}(a(x)).                     \tag{3}
\]
Using
\[
 W_{k-1}(a)=\sum_{r=1}^k{1\over r}P_{r-1}(a)P_{k-r}(a)
\]
gives the exact polynomial identity
\[
 \boxed{
 V_k(x)=(x-1)\sum_{r=1}^k{U_{r-1}(x)U_{k-r}(x)\over r}.}       \tag{4}
\]

## 1. Removing the repeated top symbol

Let
\[
 H_k=\sum_{r=1}^k{1\over r},
 \qquad D_k=\operatorname {lcm}(1,\ldots,k).
\]
The leading coefficient of `V_k` is `H_k`, so set
\[
 R_k(x)=V_k(x)-H_kU_k(x).                          \tag{5}
\]
Then
\[
 \boxed{\deg R_k=k-1,qquad [x^{k-1}]R_k=-k(k+1).} \tag{6}
\]
Indeed the coefficient of `x^(k-2)` in the sum in (4) is
\[
 \sum_{r=1}^k{(r-1)^2+(k-r)^2\over r}
 =-k(k+1)+(k^2+1)H_k,                             \tag{7}
\]
and multiplying by `x-1`, then subtracting `H_kU_k` whose next
coefficient is `H_k k^2`, leaves `-k(k+1)`.

Moreover
\[
 \widetilde R_k:=D_kR_k\in\mathbb Z[x],           \tag{8}
\]
because `D_kV_k` is integral and `D_kH_k` is an integer.  Its leading
coefficient is `-D_k k(k+1)`.

## 2. The four analytic states

For power parameters `x=2^m`, `y=3^n`, clear the natural factors
`(x-1)^k(y-1)^k` in the four Hadamard states and apply the integral edge
operation (5).  Their associated-graded symbols are
\[
\begin{array}{c|c|c}
\text{state}&\text{bidegree}&\text{leading factor}\\ \hline
U_k(x)U_k(y)&(k,k)&1\\
\widetilde R_k(x)U_k(y)&(k-1,k)&-D_k k(k+1)\\
U_k(x)\widetilde R_k(y)&(k,k-1)&-D_k k(k+1)\\
\widetilde R_k(x)\widetilde R_k(y)&(k-1,k-1)&D_k^2k^2(k+1)^2.
\end{array}                                       \tag{9}
\]
These are exactly the vertex, two edges, and mixed cell of the Newton
four-level operator in Note 2364.  After diagonal rational normalization,
the mixed symbol is the unit cell used in Note 2372.

## 3. Comparison cost

The integral normalization cost through level `M` is bounded by a fixed
power of
\[
 \prod_{k=1}^M D_k k(k+1).                        \tag{10}
\]
Chebyshev's estimate
`log D_k=psi(k)=O(k)` yields
\[
 \sum_{k\leq M}\log D_k=O(M^2),
 \qquad
 \sum_{k\leq M}\log(k(k+1))=O(M\log M).          \tag{11}
\]
Hence the analytic-to-Newton lattice comparison has logarithmic height
`O(M^2)`.  It cannot change any cubic energy coefficient in Notes
2370--2371.

This supplies the filtered comparison on the explicit power-Legendre
packet and bypasses the abstract operator-transport problem of the older
coefficient chart.  What remains is to insert the exact five-sheet
flattening/Tate boundary map into this comparison and verify that its two
edge columns use the full saturated Ferrers family of Note 2372.

Checker: `tools/check-note2373-power-legendre-newton-symbol.py`.
