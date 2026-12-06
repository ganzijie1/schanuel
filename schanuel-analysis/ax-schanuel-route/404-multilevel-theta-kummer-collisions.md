# Multilevel theta lifting becomes a Kummer collision filtration

> **Update (Note 436).**  Signed noncancellation is no longer required for
> the spectral upper bound used by interpolation.  It survives only as exact
> nonvanishing of the primitive restored determinant.  The coefficient four
> below is still pre-saturation until the normalized Kummer--Smith and
> integral Hasse-evaluation interfaces are proved on that same determinant.

## The missing factor two

Put

\[
 b_j=\frac{G_{6+6j}(-1/2)}{N_{6+6j}},\qquad
 H_n=\det(b_{i+j})_{0\le i,j<n}.
\]

For an odd prime \(p\), let

\[
 t_p=\frac{p-1}{\gcd(p-1,6)},\qquad
 E_p(n)=\sum_{r\bmod t_p}\binom{\#\{0\le i<n:i\equiv r\}}2.
\]

If the weight family has the first-level *iterated* Kummer property
\(\Delta_{t_p,h_p}^q b_r\in p^q\mathbf Z_p\) for every \(q\), row differences
contribute \(E_p(n)\) powers of \(p\).  A single pairwise congruence is not
enough.  The same operation on the columns contributes them again.  Thus the
correct first-level determinant target is

\[
 \boxed{v_p(H_n)\ge 2E_p(n),}
\]

not \(E_p(n)\).  This is the determinant form of the proposed multilevel theta
lift: the two flags are independent because a Hankel entry depends on the sum
of its row and column indices.

If compatible congruences persist modulo \(p^a\), the conjectural full bound is

\[
 v_p(H_n)\ge
 2\sum_{a\ge1}\sum_{r\bmod t_{p,a}}
 \binom{\#\{0\le i<n:i\equiv r\}}2,
 \qquad
 t_{p,a}=\frac{\varphi(p^a)}{\gcd(6,\varphi(p^a))}.
\]

The formula is a TARGET, not yet a theorem for the present normalized family;
crossing exceptional p-adic zeta branches requires local depletion.

## Leading size of the first layer

For primes \(p\equiv1\pmod6\), one has \(t_p=(p-1)/6\); for
\(p\equiv5\pmod6\), one has \(t_p=(p-1)/2\).  The prime number theorem in the
two reduced classes modulo six therefore predicts

\[
 2\sum_p E_p(n)\log p
 =4n^2\log n+O(n^2).
\]

This corrects the earlier provisional coefficient \(2\): it omitted the column
flag.  The checkerboard spectral determinant from Note 403 has size

\[
 \log|H_n|=-3n^2\log n+O(n^2)
\]

subject to signed noncancellation.  Hence the first Kummer layer has enough
formal leading volume to cross the spectral exponent.  Whether that surplus
survives normalization is now the decisive question.

## Exact finite audit and its obstruction

`check-kummer-hankel-valuations.py` computes the reduced rational determinants
through size ten.  Before local corrections, most primes display the doubled
collision valuation, but \(p=17\) becomes a denominator at sizes nine and ten.
This is not a failure of theta multiplicity: \(17\mid 2^{24}-1\), and the
normalization by \(N_{24}\) inserts the inverse Euler factor visible in

\[
 b_j=-X_b^{-3-3j}\frac{C_{6+6j}(a_b)}
 {(1-2^{-6-6j})\zeta(6+6j)}.
\]

Multiplying the sequence by \(2^{6+6j}-1\) restores that Euler factor.  After
this correction, the size-ten block reaches the exact first-level bound at
\(p=11,17,31,37,43\).  The remaining deficits occur at the small primes
\(5,13,19\).  The prospective higher-level bound also has unresolved deficits
at \(3\) and \(7\).  These are precisely the places where sampled weights meet
exceptional branches of the p-adic Eisenstein/zeta interpolation.  A single
complex normalization cannot remove all these local poles simultaneously.

## Required local construction

The next object must therefore be adelic rather than a single rational Hankel
matrix.  At every odd prime \(p\), form the p-depleted Eisenstein moment

\[
 E_k^{(p)}=(1-p^{k-1}V_p)E_k
\]

in an integral theta lattice, and take its Hasse/Kummer differences along the
periods \(t_{p,a}\).  The needed theorem has three parts:

1. the p-depleted theta moments satisfy the full congruence filtration;
2. row and column Hasse differences give the displayed doubled Smith bound;
3. the cost of changing from the local p-depleted lattices back to one rational
   auxiliary is only \(O(n^2)\), so it does not consume the formal
   \(n^2\log n\) surplus.

Part 3 is the live global obstruction.  Without it, multiplying different
Euler factors at every prime may simply reintroduce the same height by the
product formula.

## Consequence for the quadratic critical wall

The multilevel theta proposal is therefore genuinely stronger than the
single-theta flag of Notes 398--400.  It supplies the previously missing double
Kummer collision volume and is large enough at the formal leading order.
However, it proves neither irrationality of \(\log2\log3\) nor Schanuel yet.
The exact remaining reduction is:

\[
 \boxed{\text{adelic p-depletion gluing with }O(n^2)\text{ transition height}}
 \quad+\quad
 \boxed{\text{uniform signed checkerboard noncancellation}}.
\]

These two statements would turn the theta lifting into a strict arithmetic
gain at the exponent-two wall identified in Note 401.
