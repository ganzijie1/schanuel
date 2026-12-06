# The mod-5 two-edge kernel holds at every Legendre level

The persistent relation `X+Y=0 mod 5` from Note 2343 is an all-level theorem,
not a finite-range accident.

Let
\[
 P_n(x)=u_n(x),\qquad W_{n-1}(x)=v_n(x).
\]
The standard Legendre second-kind formula is
\[
 Q_n(x)=\eta(x)P_n(x)-W_{n-1}(x),qquad
 \eta(x)={1\over2}\log{x+1\over x-1}.               \tag{1}
\]
The explicit companion polynomial is
\[
 W_{n-1}(x)=\sum_{k=1}^{n}{1\over k}P_{k-1}(x)P_{n-k}(x), \tag{2}
\]
which also verifies the normalization used in Notes 2339--2343.

## 1. A logarithmic-derivative identity

Put
\[
 r_n(x)={W_{n-1}(x)\over P_n(x)}.
\]
Using the classical Wronskian of `P_n,Q_n` in (1) gives
\[
 \boxed{r_n'(x)=
 {P_n(x)^2-1\over(1-x^2)P_n(x)^2}.}                 \tag{3}
\]
Since `P_n(1)^2=P_n(-1)^2=1`, the numerator in (3) is divisible by
`1-x^2`.  The quotient has coefficients in `Z[1/2]`, hence in `Z_5`.

## 2. `P_n` is a unit on the relevant 5-adic disc

At `x=3`, the generating function reduced modulo 5 is
\[
 A(z)=(1-z+z^2)^{-1/2}.
\]
In `F_5[[z]]` it satisfies
\[
 A(z)=(1-z+z^2)^2 A(z^5)                           \tag{4}
\]
and
\[
 (1-z+z^2)^2=1+3z+3z^2+3z^3+z^4.                  \tag{5}
\]
Iteration of (4) says that the coefficient `P_n(3) mod 5` is the product,
over the base-5 digits of `n`, of entries from
\[
 (1,3,3,3,1).                                      \tag{6}
\]
It is therefore never zero.  Because `P_n` has only powers of 2 in its
coefficient denominators, the same holds throughout
\[
 x\in-2+5\mathbb Z_5=3+5\mathbb Z_5.               \tag{7}
\]

Consequently the right side of (3) has an integral power-series expansion
on this entire disc.

## 3. The all-level edge congruence

Expand (3) at `x=-2` and integrate to `x=3=-2+5`.  If
`r_n'(-2+h)=sum a_k h^k` with `a_k in Z_5`, then
\[
 r_n(3)-r_n(-2)
 =\sum_{k\ge0}a_k{5^{k+1}\over k+1}\in5\mathbb Z_5, \tag{8}
\]
because `(k+1)-v_5(k+1)>=1`.

Parity gives
\[
 P_n(-2)=(-1)^nP_n(2),\qquad
 W_{n-1}(-2)=(-1)^{n-1}W_{n-1}(2).                 \tag{9}
\]
Multiplying (8) by the two unit denominators in (7) therefore yields
\[
 \boxed{W_{n-1}(3)P_n(2)+P_n(3)W_{n-1}(2)
        \in5\mathbb Z_5}                            \tag{10}
\]
for every `n>=0`.  In the notation of Note 2343 this is exactly
\[
 X_n+Y_n=0\pmod5.                                   \tag{11}
\]
Multiplying by the least positive integer that clears the full row cannot
destroy (10), so (11) also holds in the minimally saturated integral row
lattice used for the Fitting minors.

This proves the first all-level arithmetic edge relation in the proposed
rectangular complex.  It supplies a genuine 5-primary Bockstein class.  The
remaining quantitative question is its lift length: whether modulo
`5^r` the two projective Legendre states stay close for enough levels to
produce growing Fitting content, rather than a single bounded factor 5.

Authoritative formula (2): [NIST DLMF §14.7, formulas 14.7.2--14.7.4](https://dlmf.nist.gov/14.7).

Checker: `tools/check-note2344-all-level-five-adic-edge.py`.
