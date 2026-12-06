# Primitive-ray LCM energy has a small positive margin before cross-ray overlap

The two-dimensional resonance product can be partitioned into primitive
rays
\[
 (m,n)=k(r,s),\qquad \gcd(r,s)=1.                   \tag{1}
\]
On one ray,
\[
 2^m3^n-1=A_{r,s}^k-1,qquad A_{r,s}=2^r3^s.        \tag{2}
\]
This reduces the arithmetic supply to classical one-dimensional divisibility
sequences.

## 1. Supply on one ray

For fixed `A>=2`,
\[
 \log\operatorname{lcm}_{1\le k\le K}(A^k-1)
 \sim {3\log A\over\pi^2}K^2.                      \tag{3}
\]
This follows from the cyclotomic decomposition and
`sum_{d<=K} phi(d)~3K^2/pi^2`; it is also recorded as the unshifted case in
Sanna's work on least common multiples of shifted powers.

For a primitive direction `(r,s)` inside the `M by M` box,
\[
 K=\left\lfloor{M\over\max(r,s)}\right\rfloor.      \tag{4}
\]

## 2. Correct aggregate constant

Summing the main term (3) over primitive directions gives the formal supply
\[
 {3\over\pi^2}
 \sum_{\substack{r,s\le M\\(r,s)=1}}
 \left\lfloor{M\over\max(r,s)}\right\rfloor^2
 (r\log2+s\log3).                                   \tag{5}
\]
The floor in (5) affects the leading constant.  Set
\[
 I=\int_0^1x^2\lfloor1/x\rfloor^2dx
 ={1\over3}\sum_{k\ge1}k^2
 \left({1\over k^3}-{1\over(k+1)^3}\right)
 =0.695936\ldots .                                  \tag{6}
\]
Then (5), divided by `M^3`, tends formally to
\[
 \boxed{C_{\rm ray}={27\log6\over\pi^4}I
 =0.345631\ldots .}                                 \tag{7}
\]
The checker evaluates (5) through `M=1000` and observes convergence to (7).

The Cauchy loss is
\[
 C_{\rm Cauchy}={\log6\over6}=0.298626\ldots,       \tag{8}
\]
leaving the positive but narrow formal margin
\[
 C_{\rm ray}-C_{\rm Cauchy}=0.04700\ldots .         \tag{9}
\]

## 3. The overlap theorem still missing

Equation (5) counts least-common-multiple supply separately on each ray.
A prime can occur on two different primitive rays, so these contributions
cannot simply be added.

For two fixed multiplicatively independent bases `A,B`, the theorem of
Bugeaud--Corvaja--Zannier gives
\[
 \log\gcd(A^k-1,B^k-1)=o(k).                        \tag{10}
\]
This is the correct mechanism for controlling cross-ray overlap.  However,
in (5) the bases `A_{r,s}` vary with `M`, and the exponents on two rays need
not be equal.  The fixed-base theorem does not directly provide the uniform
summed error smaller than the margin (9).

The next number-theoretic target is therefore explicit:

> prove that total cross-ray overlap among the LCMs in (5) is
> `<(0.047-o(1))M^3`, or select a sparse ray subfamily with provably small
> overlap and retained constant greater than `(log 6)/6`.

This is much sharper than the raw radical problem in Note 2356, but it is
still a substantial new theorem; it must not be treated as an automatic
consequence of the Subspace Theorem.

Sources: [Sanna, *On the Least Common Multiple of Shifted Powers*](https://cs.uwaterloo.ca/journals/JIS/VOL24/Sanna/sanna7.pdf),
[Bugeaud--Corvaja--Zannier, *An upper bound for the G.C.D. of a^n-1 and b^n-1*](https://doi.org/10.1007/s00209-002-0449-z).

Checker: `tools/check-note2357-primitive-ray-lcm-energy.py`.
