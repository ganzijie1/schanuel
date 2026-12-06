# Generalized Bernoulli denominators compress the stable lift height

## 1. Result

The coarse estimate of Note 1282 charged a complete length-`M` denominator
for every cap step.  Those denominators are not independent.  The split
Hermite--Koszul recursion of Note 1274 repeatedly uses the same units

\[
 A=U_S^{-1}U_R,
 \qquad B=U_S^{-1}U_H,
\]

and the exceptional shears are powers of the single series
`H_1(x)=(e^x-1)/x`.  Collecting a complete back-substitution path before
expanding its series therefore gives powers of a fixed finite alphabet.

For the corrected stable RGL lifts of Note 1274 one consequently has

\[
 \boxed{h(\Theta_{k,\lambda})=O(s^2\log(s+2)).}       \tag{1.1}
\]

This improves Note 1282 by one power of `s`.  It is still a local lift
height theorem; it does not itself construct a nonzero small Padé value.

## 2. The generalized Bernoulli denominator lemma

Write

\[
 E(t)=\frac{t}{e^t-1}=\sum_{m\ge0}\frac{B_m}{m!}t^m.
\]

Fix `n,M>=1`.  Every coefficient through degree `M` of `E(t)^n` has a
common denominator dividing

\[
 D_{M,n}=M!\prod_{p\le M+1}
 p^{\min(n,\lfloor M/(p-1)\rfloor)}.                 \tag{2.1}
\]

Indeed, in a summand indexed by `m_1+...+m_n=m<=M`, the factorial product
`prod m_i!` divides `m!`, hence divides `M!`.  By von Staudt--Clausen, a
prime `p` can occur in the remaining Bernoulli denominator only when
`p-1` divides a positive `m_i`.  The number of such indices is at most both
`n` and `m/(p-1)`, proving (2.1).

Splitting the prime sum at `M/n`, Chebyshev's estimate and the standard
bound `sum_(p<=x) log(p)/p=O(log x)` give

\[
 \begin{aligned}
 \log(D_{M,n}/M!)
 &\le \sum_{p\le M+1}\min\left(n,\frac M{p-1}\right)\log p\\
 &=O(M)+O(M\log(n+2)).                              \tag{2.2}
 \end{aligned}
\]

Thus

\[
                         \log D_{M,n}=O(M\log(M+2)+M\log(n+2)). \tag{2.3}
\]

The numerator has the same order of logarithmic size.  One way to see this
without estimating individual Bernoulli numerators is to use Cauchy's
estimate on any fixed circle of radius below `2*pi`: after multiplication
by (2.1), the coefficient size contributes only `O(M+n)` beyond the
denominator bound.

## 3. The other repeated units

The exact units in Note 1274 are

\[
 U_S=\frac{(e^t-1)/t}{1+tw},\quad
 U_R=2+tw,\quad
 U_H=(1+tw)\frac{e^{tw^2}-1}{tw^2}.                 \tag{3.1}
\]

Hence every path weight is a monomial in `E(t)`, `1+tw`, `2+tw`, and
`H_1(tw^2)`, followed by the fixed radial and Newton-coordinate changes.
For `H_1(x)^h`, a coefficient indexed by
`k_1+...+k_h=m` has denominator `prod(k_i+1)!`, which divides `(m+h)!`.
The polynomial factors have integral coefficients.  The substitution
`t=log(1+T)` and the rational radial change are applied once after the
collected expression, and their truncations have denominator height
`O(M log(M+2))`.

Along the finite cap recursion the exponent of `E` is `O(s)`.  The total
Hermite-shear exponent is at most polynomial in `s` (the crude board bound
is `O(s^2)`).  Therefore (2.3), the `(M+h)!` bound, and

\[
                         M\le J=s^2+4s+1            \tag{3.2}
\]

all have logarithmic size `O(s^2 log(s+2))`.

The number of formal branches in a length-`O(s)` back substitution is at
most exponential in `s`; summing them adds only `O(s log(s+2))` to height.
Most importantly, all branches share the common denominators above.  Their
denominators are not multiplied path by path or cap step by cap step.

## 4. Terminal chart and conclusion

The terminal rational-sector right inverse is applied once to the complete
obstruction board.  As in Note 1282, its low sectors are integral
unit-triangular and its high active chart is unimodular.  Its cofactor
height is `O(s^2 log(s+2))`, so it does not exceed the collected unit bound.
This proves (1.1).

At the stable embedding scale `L=Theta(s^2)`, the polynomial degree and
height now satisfy

\[
 \delta_s=O(s^2),\qquad \sigma_s=O(s^2\log s).
\]

For defect dimension one, Philippon's cost is therefore

\[
                         (\sigma_s+\delta_s)\delta_s=O(s^4\log s),   \tag{4.1}
\]

which matches the Smith/Ferrers order `F_s=s^4+O(s^3)` at the level of
polynomial exponents.  The remaining issue is now a strict leading-constant
smallness surplus and the conversion of exact jet vanishing into nonzero
small values, not a lost polynomial power.

## 5. Exact regression

The denominator divisibility (2.1) is audited with exact rational
convolutions by

```text
python tools/check-generalized-bernoulli-power-denominators.py \
  --max-power 12 --order 60
```

The computation is supporting evidence; the proof for arbitrary `M,n` is
the factorial divisibility and prime-count argument in Section 2.
