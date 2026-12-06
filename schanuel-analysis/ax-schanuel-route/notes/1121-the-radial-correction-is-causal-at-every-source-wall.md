# The radial correction is causal at every source wall

## 1. Result and scope

Put

\[
 Z={3x+x^2\over2},\qquad W={x\over2+x}.
\]

The pure radial transport needed in Note 1116 is closed at all orders:

\[
 \boxed{(1+Z)W^2-(3+2Z)W+Z=0.}                 \tag{1}
\]

It follows that `W` is the unique series in `Z\mathbb Q[[Z]]` satisfying (1),
and its coefficients obey an explicit quadratic recursion.  After the
normalization `R=3W`, the change from powers of `Z` to powers of `R` is
unitriangular modulo every finite radial wall.  The shear

\[
 \widehat Q=Q+W(Z)                              \tag{2}
\]

is likewise unitriangular on every finite total-degree `Z,Q` packet.

This closes the **pure radial transport**.  It does not prove actual
`JNB(s,n)`: identifying the formal monomial filtration with the complete
source order `(u,a,r,v)` remains the separate finite-window no-backflow
problem.

## 2. All-order coefficient recursion

Write

\[
 W(Z)=\sum_{n\ge1}a_nZ^n,\qquad a_0=0.
\]

Taking coefficients in (1) gives

\[
 a_1={1\over3},                                \tag{3}
\]

and, for every `n>=2`,

\[
 \boxed{
 3a_n=-2a_{n-1}
 +\sum_{i=1}^{n-1}a_i a_{n-i}
 +\sum_{i=1}^{n-2}a_i a_{n-1-i}.}             \tag{4}
\]

Thus the recursion determines the complete transport over the rationals.
The first coefficients are

\[
 {1\over3},-{5\over27},{29\over243},
 -{181\over2187},{1181\over19683},
 -{2647\over59049},\ldots .                   \tag{5}
\]

Lagrange inversion supplies an independent closed coefficient audit:

\[
 a_n={2^{n+1}\over n}[t^{n-1}]
       (2+t)^{-2}(3+t)^{-n}.                   \tag{6}
\]

Equivalently, if `i+j=n-1`,

\[
 a_n={(-1)^{n-1}2^{n-1}\over n3^n}
 \sum_{i+j=n-1}{(i+1)\binom{n+j-1}{j}\over2^i3^j}.       \tag{7}
\]

In particular `(-1)^(n-1)a_n>0`; none of the radial coefficients vanishes.

## 3. Every finite radial wall is unitriangular

Inside `Q[[x]]`,

\[
 Z=x{3+x\over2},\qquad W=x{1\over2+x}.          \tag{8}
\]

Both displayed second factors are units.  Consequently, for every `B`,

\[
 \boxed{(x^B)=(Z^B)=(W^B).}                    \tag{9}
\]

Thus changing among `x`, `Z`, and `W` commutes exactly with quotienting by
the finite source wall.  Since

\[
 R:=3W=Z+O(Z^2),                               \tag{10}
\]

the columns `1,R,...,R^(B-1)` on the basis
`1,Z,...,Z^(B-1)` form a lower unitriangular matrix.  Its determinant is
one for every `B`.  No radial class is lost at the wall.

Without the harmless normalization, the `W`-power matrix is triangular
with diagonal `1,1/3,...,1/3^(B-1)` and is still invertible.

## 4. The corrected-Q shear is unitriangular

Let

\[
 A_N=\mathbb Q[Z,Q]/(Z,Q)^{N+1}.               \tag{11}
\]

Order `Z^jQ^k` first by increasing total degree `j+k`, then by increasing
radial exponent `j`.  Expanding (2),

\[
 Z^j\widehat Q^k
 =Z^jQ^k+\sum_{\ell=1}^k\binom{k}{\ell}
 Z^jQ^{k-\ell}W(Z)^\ell.                      \tag{12}
\]

Every monomial of `W^ell` has radial degree `r>=ell`.  Hence every
off-diagonal term in (12) has

\[
 (j+r)+(k-\ell)\ge j+k,
 \qquad j+r>j.                                 \tag{13}
\]

It occurs strictly later in the declared order.  Therefore (12) is lower
unitriangular for every `N`.  In particular, its restriction to the first
`p` rows and columns is invertible for every `p`; later monomials cannot
enter an earlier formal prefix.  Equivalently the shear preserves every
prefix rank in this causal monomial order.

The inverse shear `Q=Qhat-W(Z)` has the same property.

## 5. What this says about JNB

There are two distinct assertions.

1. **Finite wall and formal packet.**  Equations (9)--(13) prove that the
   radial correction descends through every source-wall quotient and
   preserves the causal `Z,Q` prefix ranks.  Radial transport creates no
   backflow obstruction of its own.

2. **Actual source-jet prefix.**  `JNB(s,n)` is stated in the complete
   source order `(u,a,r,v)` and its list `Pi_n` crosses Hermite blocks.
   Pure radial algebra does not prove that the formal order used in (11)
   is carried to that complete order by source normalization and old-row
   elimination.  Consequently the implication

   \[
   \text{formal causal prefix}\Longrightarrow
   \text{actual }Pi_n\text{ prefix}             \tag{14}
   \]

   remains conditional on the missing filtered chart/no-backflow lemma.

Thus radial transport can now be removed from the list of independent
analytic difficulties.  The remaining ORC condition is exactly actual
JNB, not convergence or invertibility of `x/(2+x)` in the `Z` chart.

## 6. Certificates

The exact rational checker is

```text
python tools/check-radial-z-transport.py --order 20 --wall 16 --packet-degree 10
```

It verifies (1), the recursion against (6)--(7), composition back to
`x/(2+x)`, the radial wall matrices, and the bivariate shear matrix.

`lean_checks/RadialZTransportCheck.lean` certifies the eliminated quadratic
identity over every characteristic-zero field and the abstract algebraic
rearrangement used in the recurrence.  It deliberately does not claim a
formal-power-series proof of actual JNB.
