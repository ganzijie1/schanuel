# Closed derivation of the period-four terminal surplus

The central staircase ledger uses

\[
B=2L+1,\qquad
Q=\left\lfloor\frac{8L^2+11L+4}{4}\right\rfloor,
\]

and writes (Q=B\,b+t), (0\le t<B).  Direct Euclidean division with
(L=4m+r) gives (b=L) and

\[
t=
\begin{cases}
7m+1,&r=0,\\
7m+2,&r=1,\\
7m+4,&r=2,\\
7m+6,&r=3.
\end{cases}
\]

The row count in `ledger` is

\[
R=BQ+Q(Q-1)-B\left(\left\lfloor\frac{3b(b-1)}2\right\rfloor
     +\left\lfloor\frac b2\right\rfloor\right)
     -t\left(3b+(b\bmod2)\right),
\]

with the final parity term interpreted exactly as in the implementation.
The source count is

\[
S=(L+1)^2B^2.
\]

Substituting (b=L), the four values of (t) above, and simplifying gives

\[
S-R=
\begin{cases}
11m^2+2m,&r=0,\\
59m^2+48m+9,&r=1,\\
43m^2+54m+17,&r=2,\\
27m^2+50m+23,&r=3.
\end{cases}
\]

Thus the period-four surplus formula is a direct floor-sum identity, not a
fit to finite rank data.  It determines the exact number of old-boundary
directions that a coupled Plücker/Schur recursion must absorb.  What remains
nontrivial is the coefficient-level statement that the old-boundary map has
that rank and that its complementary coupled minor is nonzero.
