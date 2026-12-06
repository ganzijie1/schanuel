# A general resonant prime gives one primitive Legendre edge factor

The 5-adic theorem of Notes 2344--2345 extends uniformly to the power
parameters of Note 2346.

Let `p` be an odd prime and let `a,b in Q intersect Z_p` satisfy
\[
 a\equiv-b\pmod p,qquad a\not\equiv0,\,+1,\,-1\pmod p. \tag{1}
\]
Set
\[
 s=v_p(a+b)\ge1.                                    \tag{2}
\]
For the power parameters `(a_m,b_n)`, equation (1) is exactly the
multiplicative resonance `2^m3^n=1 mod p`.

## 1. Lucas control at level `N=p^r`

Modulo `p`, the Legendre generating series satisfies
\[
 (1-2az+z^2)^{-1/2}
 =(1-2az+z^2)^{(p-1)/2}
  (1-2az^p+z^{2p})^{-1/2}.                           \tag{3}
\]
This is the digit decomposition for the coefficients `P_N(a)`.  At
`N=p^r`, it gives
\[
 P_{p^r}(a)\equiv P_1(a)=a\pmod p,                  \tag{4}
\]
and at `N-1=p^r-1` it gives
\[
 P_{p^r-1}(a)\equiv P_{p-1}(a)^r=1\pmod p,          \tag{5}
\]
because the top coefficient of the digit polynomial in (3) is `1`.
Thus both values are units.

The companion convolution then yields
\[
 p^rW_{p^r-1}(a)\equiv P_{p^r-1}(a)\not\equiv0\pmod p,
\]
so
\[
 v_p(W_{p^r-1}(a))=-r.                              \tag{6}
\]
The same statements hold at `-b` and hence at `b` by parity.

## 2. Exact edge valuation

For `R_N(x)=W_{N-1}(x)/P_N(x)`, Note 2344 gives
\[
 R_N'(x)={P_N(x)^2-1\over(1-x^2)P_N(x)^2}.          \tag{7}
\]
At `N=p^r` and `x=-b congruent a`, equations (1) and (4) reduce (7) to
\[
 R_N'(-b)\equiv-a^{-2}\not\equiv0\pmod p.          \tag{8}
\]
Taylor expansion across the displacement `a-(-b)=a+b` now gives
\[
 v_p(R_N(a)-R_N(-b))=s.                             \tag{9}
\]
All higher Taylor terms have strictly larger valuation because `p` is odd.
Using parity to return from `-b` to `b`, (9) becomes
\[
 \boxed{v_p\big(W_{N-1}(a)P_N(b)
       +P_N(a)W_{N-1}(b)\big)=s.}                  \tag{10}
\]

## 3. Primitive accounting

At this level the four Hadamard row valuations are
\[
 (0,-r,-r,-2r).                                     \tag{11}
\]
Minimal integral normalization costs `2r`; the cleared edge has depth
`2r+s`.  Hence the net primitive contribution is exactly
\[
 \boxed{s=v_p(a+b).}                                \tag{12}
\]
For a simple multiplicative resonance this is one factor `p`, independent
of the Frobenius height `r`.

The checker verifies (10)--(12) for the resonant triples
`(p,m,n)=(7,2,2),(11,2,1),(31,1,6),(59,8,1)`, including levels `7` and
`7^2` for the first triple.

This supplies a variable-prime family of valid arithmetic edge
transmitters.  It also proves that Frobenius depth alone does not amplify
their normalized content.  Any quadratic gain must come from the number and
incidence of distinct resonant squares in the rectangular determinant.

Checker: `tools/check-note2347-general-resonant-prime-edge.py`.
