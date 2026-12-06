# The arithmetic resonance module is a local intersection scheme

The remaining Smith exponent has a direct arithmetic-intersection meaning.
This is the correct geometric replacement for the failed pairwise-GCD and
discriminant estimates of Notes 2366 and 2368.

Let
\[
 f_M(T)=\prod_{m=1}^M(T-2^m),\qquad
 g_M(T)=\prod_{n=1}^M(1-3^nT),                    \tag{1}
\]
and
\[
 \mathcal Z_M=\operatorname {Spec}
 \mathbb Z[1/6,T]/(f_M,g_M).                       \tag{2}
\]
The finite abelian group of integral points of its coordinate ring is the
reduced Newton resonance module.  If its Smith factors are
`d_1|...|d_M`, then for every prime `p>3`
\[
 v_p(\operatorname {Res}(f_M,g_M))
   =\sum_{i=1}^M v_p(d_i),
 \qquad
 v_p(d_M)=\max_i v_p(d_i).                        \tag{3}
\]
Thus the resultant is the total vertical intersection multiplicity, while
the usable primitive content is the largest local thickness at each prime.

## 1. The resonance lattices

For `k>=1` define
\[
 \Lambda_{p^k}=
 \{(m,n)\in\mathbb Z^2:2^m3^n\equiv1\pmod {p^k}\}. \tag{4}
\]
Then, exactly,
\[
 v_p(2^m3^n-1)=
 \sum_{k\geq1}{\bf1}_{(m,n)\in\Lambda_{p^k}},     \tag{5}
\]
and hence the row-resultant bound of Note 2367 is
\[
 v_p\!\left(\operatorname {lcm}_m P_{m,M}\right)
 =\max_{m\leq M}\sum_{k\geq1}
   \#\{n\leq M:(m,n)\in\Lambda_{p^k}\}.          \tag{6}
\]
Formula (6) keeps the same row through all lifting levels.  Replacing it by
the sum of the levelwise maxima is not legitimate; this is precisely where
the multilevel theta lift carries information.

## 2. Transverse multiplicity is invisible to discriminants

At `p=5`, with `M=2`,
\[
 2^1\equiv3^{-1},\qquad 2^2\equiv3^{-2}\pmod5.   \tag{7}
\]
These are two distinct transverse common roots.  Both `f_2` and `g_2` are
separable modulo `5`, but the resonance matrix has two Smith factors
divisible by `5`.  Therefore neither node discriminant detects the number
of transverse intersection points.

More generally, the number of Smith factors divisible by `p` is
\[
 \deg\gcd(f_M,g_M\bmod p),                         \tag{8}
\]
whereas their valuations record the higher local Artin lengths.  The
Newton successor terms of Note 2364 are exactly the jets needed when these
points coalesce or lift non-transversely.

## 3. The remaining arithmetic-intersection theorem

The finite side will close if one proves
\[
 \liminf_{M\to\infty}{1\over M^3}
 \sum_{p>3}\max_i v_p(d_i)\log p
 >{\log6\over6}.                                  \tag{9}
\]
The stronger row form replaces `max_i v_p(d_i)` by the right side of (6).
Numerically both have a large margin.  Conceptually, (9) asks that the
vertical intersection of the two geometric node divisors cannot disperse
too evenly among many thin components.

This formulation connects the arithmetic lemma back to the main
exceptional-intersection route: the archimedean Cauchy deficit measures the
horizontal intersection energy, while (9) is the required vertical
concentration.  Arithmetic Bézout/Arakelov intersection estimates, rather
than pairwise GCD subtraction, are the appropriate next tools.

Checker: `tools/check-note2369-local-intersection-resonance.py`.
