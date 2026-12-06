# The 5-power Bockstein lifts are primitive-neutral beyond one factor

Note 2344 proves an all-level 5-primary edge class.  At Frobenius boundary
levels `n=5^r` its apparent integral depth grows, but the growth is exactly
the cost of clearing the companion denominators.

## 1. Companion denominator at `n=5^r`

Use the convolution formula
\[
 W_{n-1}(x)=\sum_{k=1}^{n}{1\over k}P_{k-1}(x)P_{n-k}(x). \tag{1}
\]
On the disc `x=-2+5Z_5`, every `P_j(x)` is a 5-adic unit by Note 2344.
For `n=5^r`, after multiplying (1) by `5^r`, every term with `k<n`
vanishes modulo 5; the sole surviving term is `k=n`.  Hence
\[
 5^rW_{5^r-1}(x)\equiv P_{5^r-1}(x)\not\equiv0\pmod5
\]
and therefore
\[
 v_5(W_{5^r-1}(2))=v_5(W_{5^r-1}(3))=-r.           \tag{2}
\]

For the four-column Hadamard row `(U,X,Y,Z)`, the valuations are thus
\[
 (0,-r,-r,-2r).                                     \tag{3}
\]
Its minimal integral normalization has denominator cost exactly `2r`.

## 2. The raw edge has exactly one factor 5

The derivative formula of Note 2344 gives
\[
 r_n'(-2)=
 {P_n(-2)^2-1\over(1-(-2)^2)P_n(-2)^2}.             \tag{4}
\]
For `n=5^r`, the base-5 digit formula gives
`P_n(-2)^2=4 mod 5`, so (4) is a 5-adic unit.  In the integral expansion
\[
 r_n(3)-r_n(-2)
 =5r_n'(-2)+\sum_{k\ge1}a_k{5^{k+1}\over k+1},     \tag{5}
\]
all terms after the first are divisible by `25`.  Consequently
\[
 v_5(X_n+Y_n)=1.                                    \tag{6}
\]

After minimal row normalization, the visible Bockstein depth is
\[
 2r+1,                                               \tag{7}
\]
but subtracting the denominator cost `2r` leaves
\[
 \boxed{\text{net primitive depth}=1}.              \tag{8}
\]
The checker verifies `(2r,2r+1,1)` at `n=5,25,125,625`.

## 3. Consequence for the energy problem

Pure `5^r` repetition cannot supply the missing quadratic primitive content.
There are only `O(log N)` such boundary levels below `N`, and each gives one
net factor 5.  Even using the all-level mod-5 relation in separate blocks
can give at most linear content unless an additional direction couples the
blocks.

Thus the 5-primary class is a valid **edge transmitter**, but not the energy
source.  The remaining viable construction is a two-dimensional complex:

- the Legendre/flattening square transmits the target and the Tate anchor;
- varying Hasse primes or theta levels provide the second index;
- the Fitting determinant must accumulate cross terms over a Ferrers region,
  rather than repeat independent 5-adic rows.

This is consistent with the `1/24` single-Hasse-layer deficit in Note 2332:
the next gain must come from cross-prime rectangular incidence, not deeper
lifting at the single resonance prime 5.

Checker: `tools/check-note2345-five-power-lifts-primitive-neutral.py`.
