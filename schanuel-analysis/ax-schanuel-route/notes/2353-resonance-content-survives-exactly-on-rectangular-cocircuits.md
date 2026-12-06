# Resonance content survives exactly on rectangular cocircuits

The weighted operator proposed in Note 2352 has a precise matroid
criterion for retaining a prime in its maximal Fitting ideal.

Let
\[
 D=\Delta_m\otimes\Delta_n                            \tag{1}
\]
on a rectangular vertex grid, and attach a vertex weight
\[
 R_{mn}=2^m3^n-1.                                    \tag{2}
\]
A maximal minor of `D diag(R)` is
\[
 \det(D_S)\prod_{v\in S}R_v.                        \tag{3}
\]
For a prime `p`, all such minors are divisible by `p` precisely when the
`p`-resonant vertices hit every column basis of `D`.

## 1. Cocircuits are four-corner rectangles

The row space of `D` consists of vertex matrices whose row sums and column
sums are all zero.  A nonzero such matrix needs at least two rows and two
columns in its support.  Minimal support is therefore
\[
\begin{matrix}
+1&-1\\[-2mm]
-1&+1
\end{matrix}                                        \tag{4}
\]
on the four corners of an axis-aligned rectangle.

Conversely, summing all cell rows inside any rectangle telescopes exactly
to (4).  Hence the cocircuits of the column matroid are precisely these
four-corner packets.

It follows that
\[
 p\mid\operatorname{Fitt}_{\max}(D\operatorname{diag}R)
\]
only if the `p`-resonance set contains a rectangular cocircuit.  Exact
enumeration gives maximal-minor gcd `1` for the first unmodified grids
`M=1,2,3`, confirming that isolated resonance vertices can be avoided by a
column basis.

## 2. Multiplicative-order cost of a resonance rectangle

Suppose all four corners `(m_i,n_j)` satisfy
\[
 2^{m_i}3^{n_j}=1\pmod p.                            \tag{5}
\]
Dividing pairs of equations gives
\[
 2^{m_2-m_1}=1\pmod p,qquad
 3^{n_2-n_1}=1\pmod p.                              \tag{6}
\]
Thus
\[
 \operatorname{ord}_p(2)\mid m_2-m_1,qquad
 \operatorname{ord}_p(3)\mid n_2-n_1.              \tag{7}
\]
Starting from one nondegenerate resonance, adding these two orders indeed
produces a four-corner cocircuit.  The checker verifies this for
`(p,m,n)=(7,2,2)` and `(11,2,1)`.

## 3. Why theta/Frobenius quotienting is now necessary

For generic primes, the two multiplicative orders are large.  Building the
literal rectangle (7) in the exponent plane incurs prohibitive height.  The
role required of a multilevel theta or Frobenius lift is now exact:

> identify exponent indices modulo the two multiplicative orders so that
> the distant resonance rectangle becomes a local four-corner cocircuit,
> while retaining the mixed Tate-square orientation.

This is more specific than merely seeking additional `p`-divisibility.  A
single resonant point never enters the maximal Fitting gcd; the arithmetic
packet must occupy a cocircuit.  Any proposed theta lift can therefore be
tested by whether it produces the four signed corners (4) in the quotient
column matroid.

Checker: `tools/check-note2353-resonance-cocircuits.py`.
