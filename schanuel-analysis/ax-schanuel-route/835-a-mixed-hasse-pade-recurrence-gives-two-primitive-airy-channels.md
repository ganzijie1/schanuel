# A mixed Hasse--Padé recurrence gives two primitive Airy channels

## Status

- **THEOREM:** for every `L >= 3`, there is a three-dimensional integral
  divided-power family of degree-`L` polynomials whose marked Airy defect has
  order at least `L-2`.
- **THEOREM:** after the canonical degree-`L` exponential truncation, the same
  family has boundary Padé order at least `L+1`.
- **THEOREM:** modulo the constant channel, the two initial-value channels map
  to the Airy quotient with determinant exactly `-1` at the circuit base
  point.
- **CORRECTION:** the recurrence stops at `r=L-3`.  Extending it through
  `r=L-2` would introduce a coefficient of degree `L+1` and is not a
  statement about a degree-`L` polynomial.
- **OPEN:** `L+1` boundary vanishing is only the Taylor threshold.  A global
  product-formula surplus requires the two-parameter degree/defect tradeoff of
  the next note, together with a height estimate for its extremal solutions.

## 1. The defect recurrence

Use the exponential divided-power basis

\[
 P(x)=\sum_{k=0}^{L}a_k\frac{x^k}{k!},
 \qquad a_k\in A.
\]

For the circuit-tangent lift of Note 834, the sole Airy defect is

\[
 B(P)=-P'''-2P''+(x-1)P'.
\]

The coefficient of `x^r/r!` in this expression is

\[
 [B(P)]_r=-a_{r+3}-2a_{r+2}-a_{r+1}+r a_r,       \tag{1.1}
\]

where coefficients beyond degree `L` are zero.  Starting from arbitrary
`a_0,a_1,a_2`, impose

\[
 \boxed{a_{r+3}=r a_r-a_{r+1}-2a_{r+2}}
 \qquad(0\le r\le L-3).                           \tag{1.2}
\]

This is integral over every base ring and (1.1) gives

\[
 \operatorname{ord}_{x=0}B(P)\ge L-2.             \tag{1.3}
\]

Thus the defect vanishes on every Hasse jet of order below `L-2`, while the
three initial coordinates remain free.

## 2. Boundary truncation in the same lattice

Define

\[
 Q(x)=J_L\bigl(e^{-x}P(x)\bigr)
     =\sum_{r=0}^{L}b_r\frac{x^r}{r!},
 \qquad
 b_r=\sum_{k=0}^{r}(-1)^{r-k}\binom rk a_k.       \tag{2.1}
\]

The binomial transform is integral in the divided-power lattice.  By
construction,

\[
 e^{-x}P-Q=O(x^{L+1}),
 \qquad
 P-e^xQ=O(x^{L+1}).                               \tag{2.2}
\]

Consequently the framed section

\[
 \Sigma(P)=s_\delta(P)-yQ\,\mathbf 1              \tag{2.3}
\]

simultaneously has boundary order `L+1` and Airy-defect order `L-2`.

## 3. Exact primitive input

At `x=0`, the Airy quotient vector of the lift is

\[
 v(P)(0)=\binom{-(P''(0)+P'(0))}{-P'(0)}
        =\binom{-a_2-a_1}{-a_1}.                  \tag{3.1}
\]

For the two initial channels `(a_1,a_2)=(1,0)` and `(0,1)`, the two columns
are

\[
 \binom{-1}{-1},\qquad \binom{-1}{0},
\]

and hence

\[
 \det\begin{pmatrix}-1&-1\\-1&0\end{pmatrix}=-1. \tag{3.2}
\]

The constant channel `(a_0,a_1,a_2)=(1,0,0)` has zero Airy image.  After
quotienting it out, (3.2) proves uniform primitivity at every finite place;
there is no level-dependent content hidden in the input block.

## 4. What this does and does not prove

This construction closes the local compatibility problem left in Note 834:
one and the same integral algebraic section has a small boundary jet, a
high-order controlled defect, and two primitive Airy inputs.  It does not yet
produce a strict adelic inequality.  With equal degree and defect scales,
the boundary order is only `L+1`, so the factorial gain can be consumed by
clearing the ordinary-power denominators.  The next optimization must keep
the defect depth `m` and the polynomial degree `L` independent.

