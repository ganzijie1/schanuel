# The central Bernoulli antidiagonal survives the Hankel determinant

## 1. A local determinant lemma

Let \(u_0,\ldots,u_{2n-2}\in\mathbb Q_p\), and assume that for some \(d>0\)

\[
 v_p(u_{n-1})=-d,
 \qquad
 v_p(u_r)\ge0\quad(r\ne n-1).                            \tag{1.1}
\]

### LEMMA 1.1

For the Hankel determinant

\[
 H_n=\det(u_{i+j})_{0\le i,j<n},
\]

one has

\[
 \boxed{v_p(H_n)=-nd.}                                   \tag{1.2}
\]

### Proof

In the Leibniz expansion, the reverse permutation

\[
 \sigma(i)=n-1-i
\]

is the unique permutation for which every selected entry lies on the central
antidiagonal \(i+\sigma(i)=n-1\).  Its term has valuation \(-nd\).  Every
other permutation uses fewer than \(n\) central entries, and all its remaining
entries are p-integral, so it has strictly larger valuation.  The unique
lowest-valuation term cannot cancel. \(\square\)

## 2. Application to the Euler-restored theta moments

Use

\[
 c_r=(2^{6(r+1)}-1)
 \frac{G_{6(r+1)}(-1/2)}{N_{6(r+1)}}.
\]

Let

\[
 D_r=\frac{|\operatorname{num}B_{6(r+1)}|}
 {\gcd(|\operatorname{num}B_{6(r+1)}|,r+1)}.
\]

By Note 407, an odd prime dividing \(D_r\) appears in the denominator of
\(c_r\) unless it also divides the target numerator \(S_{6(r+1)}\).

Suppose \(p^d\Vert D_{n-1}\), while \(p\nmid D_r\) for every
\(0\le r\le2n-2\), \(r\ne n-1\), and \(p\nmid S_{6n}\).  Lemma 1.1 then gives

\[
 v_p\det(c_{i+j})=-nd.                                   \tag{2.1}
\]

Thus a Bernoulli prime isolated at the central weight survives with multiplicity
\(n\).  No row/column Kummer difference at other primes can cancel it.

## 3. Exact audit through size ten

`check-central-bernoulli-antidiagonal.py` factors the central odd denominator
and computes the reduced rational determinant.  For every \(2\le n\le10\):

1. every prime factor of \(D_{n-1}\) occurs at no other weight in the block;
2. none divides the target numerator; and
3. its determinant denominator valuation is exactly \(n\) times its central
   valuation.

At \(n=10\), the central weight is 60 and the three factors are

\[
 2003,\qquad 5549927,\qquad
 109317926249509865753025015237911.
\]

Each occurs to exponent ten in the Hankel denominator.

## 4. Correction to the residual-quotient program

The large Bernoulli height does not automatically cancel inside one normalized
Hankel determinant.  In particular, a general claim that the reduced residual
denominator is \(\exp(O(n^2))\) cannot follow from Hankel structure, theta
multiplicity, or small-prime Kummer collisions alone.

This does not invalidate the spectral identity of Notes 402--406.  It changes
where it can be used.  The Bernoulli divisor must remain on the metrized
determinant line and be balanced against the full ordered-word/simplex
archimedean height.  Dividing it entrywise first creates isolated central primes
with the exact multiplicity (2.1).

## 5. Revised theta interface

The correct next object is a block determinant in which:

1. the ordered-word simplex supplies the \(m^3\log m\) secondary scale from
   Note 401;
2. the Bernoulli cofactors remain as integral column contents rather than
   reciprocal entry denominators;
3. multilevel theta/Hasse differences act on the primitive residual block; and
4. the checkerboard spectrum estimates the same unsaturated determinant line.

Only after this joint construction is it meaningful to compare the Kummer
coefficient \(4\) with the spectral coefficient \(3\).  The single normalized
Hankel block is a diagnostic of the residual spectrum, not by itself a viable
rational auxiliary for the product formula.
