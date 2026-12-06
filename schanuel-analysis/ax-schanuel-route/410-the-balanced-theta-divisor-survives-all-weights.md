# The balanced theta divisor survives at every weight

## 1. The balanced columns

Let

\[
 \widetilde G_k=2^{e_k}G_k
\]

be the integral level-four odd Eisenstein theta polynomial of Note 374, and
put \(L=2X-Y\).  For even \(k\ge6\), define

\[
 W_k=widetilde G_k(L\widetilde G_{k-2})'
      -(L\widetilde G_{k-2})\widetilde G_k',              \tag{1.1}
\]

where the derivative is in the affine theta coordinate.  This is the
polynomial part of the balanced Wronskian in Note 391; powers of two are units
at every odd prime considered below.

## 2. All-weight Bernoulli-denominator divisibility

### THEOREM 2.1

For every even \(k\ge6\),

\[
 \boxed{
 \operatorname{den}_{\mathrm{odd}}(B_{k-4})
 \mid \operatorname{content}(W_k).}                       \tag{2.1}
\]

### Proof

Let \(p\) be an odd prime with \(p-1\mid k-4\), and set

\[
 a=\frac{k-4}{p-1}.
\]

The odd Eisenstein q-series is

\[
 G_j(q)=\sum_{n\ge1,\ n\text{ odd}}\sigma_{j-1}(n)q^n.
\]

For every divisor \(d\), Fermat's theorem, including the case \(p\mid d\),
gives

\[
 d^{k-1}\equiv d^3,\qquad d^{k-3}\equiv d\pmod p.
\]

Hence coefficientwise

\[
 G_k\equiv G_4,\qquad G_{k-2}\equiv G_2\pmod p,          \tag{2.2}
\]

after accounting for their weights by the Hasse invariant \(A_p\), whose
q-expansion is one:

\[
 G_k\equiv A_p^aG_4,qquad
 G_{k-2}\equiv A_p^aG_2.                                 \tag{2.3}
\]

The level-four theta polynomials satisfy the exact identity

\[
 G_2=Y,qquad G_4=Y(2X-Y)=LG_2.                           \tag{2.4}
\]

Therefore the two columns in (1.1) are proportional modulo \(p\):

\[
 \widetilde G_k\equiv c_pA_p^aLG_2,qquad
 L\widetilde G_{k-2}\equiv d_pA_p^aLG_2                 \tag{2.5}
\]

for nonzero powers-of-two scalars \(c_p,d_p\).  Their Wronskian is zero
modulo \(p\).  The q-expansion principle at odd level-four primes then implies
that every integral theta coefficient of \(W_k\) is divisible by \(p\).

Von Staudt--Clausen says that the odd denominator of \(B_{k-4}\) is the
square-free product of precisely these primes.  Multiplying their divisibilities
proves (2.1). \(\square\)

The calculation in `check-balanced-eisenstein-wronskian.py` proves equality in
(2.1) through weight 78.  Equality at all weights is unnecessary for a lower
bound: any extra content is favorable.

## 3. Convolution with the ordered-word simplex

At \(H\)-adic order \(s\), the full degree-\(m\) ordered-word flag has quotient
multiplicity

\[
 q_{m,s}=(m-2s+1)^2.                                     \tag{3.1}
\]

If the balanced carrier \(W_{2s+4}\) is retained independently on each of
these quotient directions, Theorem 2.1 supplies the raw finite-place log-volume

\[
 T_m=
 \sum_{1\le s\le m/2}(m-2s+1)^2
 \log\operatorname{den}_{\rm odd}(B_{2s}).                \tag{3.2}
\]

### PROPOSITION 3.1

\[
 \boxed{T_m=\frac13m^3\log m+O(m^3).}                    \tag{3.3}
\]

### Proof

By von Staudt--Clausen and changing the order of summation,

\[
 T_m=
 \sum_{3\le p\le m+1}\log p
 \sum_{1\le j\le m/(p-1)}(m-j(p-1)+1)^2.                \tag{3.4}
\]

For \(d=p-1\), the inner sum is

\[
 \frac{m^3}{3d}+O(m^2+m d).
\]

The prime number theorem in the forms

\[
 \sum_{p\le m}\frac{\log p}{p-1}=\log m+O(1),
 \qquad
 \sum_{p\le m}\log p=O(m)
\]

then gives (3.3).  The exact rearrangement and numerical approach to the
coefficient \(1/3\) are checked by
`check-theta-simplex-convolution.py`. \(\square\)

## 4. What has and has not crossed the critical wall

The exponent-two deficit in Note 401 is only order \(m^3\).  Thus the raw
divisor (3.3), with its extra \(\log m\), is asymptotically large enough to
cross that deficit.

However, (3.2) assumes that the balanced carriers survive as independent
transverse factors in one separated-weight interpolation determinant.  The
ordinary weight-transition line telescopes (Note 378), and Note 409 proves that
entrywise Bernoulli normalization creates uncancelled central denominators.
Neither construction establishes the required independence.

### TARGET 4.1 (carrier split injectivity)

Construct an integral block map from the direct sum of the quotient directions
in (3.1) to consecutive balanced Wronskian carriers such that its maximal-minor
ideal contains

\[
 \prod_s
 \operatorname{den}_{\rm odd}(B_{2s})^{q_{m,s}}          \tag{4.1}
\]

after primitive saturation, while its complementary Pluecker height is
\(O(m^3)\).

Theorem 2.1 proves the local divisor available in every block; Proposition 3.1
computes its exact leading aggregate.  Target 4.1 is now the sole lattice
independence statement needed to turn that aggregate into a strict determinant
gain and hence into the formal exceptional curve required by Ax--Schanuel.
