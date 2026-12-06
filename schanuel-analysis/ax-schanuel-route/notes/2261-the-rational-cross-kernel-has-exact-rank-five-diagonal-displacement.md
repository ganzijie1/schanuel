# The rational cross kernel has exact rank-five diagonal displacement

Let `S(i,j)=3^(i-j)K(i,j)`, so that `S` is symmetric. Define the weighted
diagonal displacement
\[
 \mathcal D S(i,j)=(i+1)(j+1)
     \bigl(S(i,j)-S(i+1,j+1)\bigr).
\]
The tail identity of Note 2260 gives an exact finite factorization
\[
 \mathcal D S(i,j)=v_i^T C v_j,
 \qquad
 v_i=(x^i)_{x\in X},
\]
with
\[
 X=\left\{\frac13,\frac12,\frac23,1,\frac32,2\right\}
\]
(in the order induced below) and a constant symmetric matrix `C` of rank
five. Before the `3^(i-j)` symmetrization the row bases are
\[
 X/3=\left\{\frac19,\frac16,\frac29,\frac13,\frac12,\frac23\right\},
\]
and the column bases are exactly nine times these row bases.

In the ordered row basis
`(1/9,1/6,2/9,1/3,1/2,2/3)`, the coefficient matrix is
\[
C=\begin{pmatrix}
0&0&0&1/3&1/2&-2/3\\
0&0&-1/3&-1/2&0&0\\
0&-1/3&0&2/3&0&0\\
1/3&-1/2&2/3&0&0&0\\
1/2&0&0&0&0&0\\
-2/3&0&0&0&0&0
\end{pmatrix}.
\]
It has rank five, null vector `(0,0,0,0,4/3,1)`, and real inertia
`(2 positive, 3 negative, 1 zero)`. The rank-five assertion is exact; the
inertia is recorded only to warn that ordinary positive-Gram arguments do
not apply.

This is stronger than finite nonvanishing tests: every order of the kernel
is governed by a five-dimensional displacement state. The next task is to
derive a structured `LU` or a five-state transfer determinant and prove that
its pivots do not vanish. It also identifies the correct place for a
prime-adic digit reduction: the six exponential nodes, with one exact null
direction, rather than the original double moments.

Checker: `tools/check-note2261-rank-five-displacement.py`.
