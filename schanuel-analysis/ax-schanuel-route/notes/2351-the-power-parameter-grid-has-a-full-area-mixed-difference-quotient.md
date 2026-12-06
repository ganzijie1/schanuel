# The power-parameter grid has a full-area mixed-difference quotient

The power parameters of Note 2346 do more than create varying prime
resonances.  They turn the target period into an exactly bilinear function
on an exponent grid.

Let
\[
 c=\log2\log3,qquad
 Q_{mn}=4\eta_{a_m}\eta_{b_n}=mn,c.                \tag{1}
\]
On the vertex grid `0<=m,n<=M`, define
\[
 D_M=\Delta_m\otimes\Delta_n,                       \tag{2}
\]
where each one-dimensional forward-difference matrix has rows
`(-1,1)`.

## 1. Every cell carries the same target

At a cell `(m,n)`,
\[
\begin{aligned}
 (D_MQ)_{mn}
 &=Q_{m+1,n+1}-Q_{m+1,n}-Q_{m,n+1}+Q_{mn}\\
 &=c.
\end{aligned}                                      \tag{3}
\]
Thus the single mixed period is replicated over all `M^2` cells without
changing the rationality hypothesis.  Summing the cells gives `M^2c`.

The same four-corner operator is the flattening operator of Notes
2331 and 2342.  With the compatible orientation it sends every local
flattening square to `T^2`.  Hence the coefficient comparison
\[
 c\longleftrightarrow T^2                           \tag{4}
\]
is replicated over a positive-area family, as required by Note 2350.

## 2. Exact integral structure

The matrix has size
\[
 M^2\times(M+1)^2                                  \tag{5}
\]
and
\[
 \operatorname{rank}D_M=M^2,qquad
 \dim\ker D_M=2M+1.                                \tag{6}
\]
Its kernel consists exactly of the boundary modes
\[
 f_{mn}=r_m+s_n.                                    \tag{7}
\]
Moreover every nonzero Smith invariant of `D_M` is `1`.  The mixed
difference therefore contracts the full cell area integrally and leaves
only the two axis families; it introduces no artificial factorial or prime
content.

This is the positive-area quotient missing from Notes 2348--2350.  The
phrase “two flattening columns” should now be read as the factorization
\[
 D_M=(\Delta_m)\otimes(\Delta_n):                   \tag{8}
\]
two local edge types, replicated across the entire exponent grid.

## 3. Remaining chain-map problem

The unit Smith form is both useful and restrictive.  It proves that any
arithmetic gain after applying `D_M` must come from the weighted
Legendre/Hermite coefficient rows, not from the bare grid incidence.

The next matrix is now determined: evaluate the four rational Hadamard germs
`(U,X,Y,Z)` at every power-parameter vertex `(a_m,b_n)`, arrange their
truncated coefficient rows as a vertex array, and apply `D_M` in the
parameter indices.  One must then check:

1. whether the mixed differences cancel the cubic Cauchy denominator
   predicted in Note 2348;
2. whether one constant Tate-square class survives the axis kernel (7);
3. the Smith content after minimal row saturation.

Checker: `tools/check-note2351-power-grid-mixed-difference.py`.
