# The Stirling exchange lattice and Baker block basis repackage the terminal factorial

## Status

- **THEOREM:** the exponential divided-power basis and the Pascal/binomial basis have equal total covolume but different integral lattices.
- **THEOREM:** the Baker block integer-valued basis restores integrality with a diagonal multinomial charge of exactly the terminal analytic scale.
- **BARRIER:** neither the full determinant-one Stirling transition nor the block basis supplies a strict surplus over Note 271.
- **TARGET:** a theta/Kummer layer must contribute divisibility after this exact exchange charge has been removed.

## 1. Two determinant-one rational frames

In degree `<R`, put

\[
 E_j(Z)={Z^j\over j!},\qquad
 B_j(Z)={Z\choose j},\qquad 0\le j<R.              \tag{1}
\]

The Stirling identity is

\[
 E_j=\sum_{s=0}^j {S(j,s)s!\over j!}B_s,            \tag{2}
\]

where `S(j,s)` is a Stirling number of the second kind.  The transition
matrix is upper triangular with diagonal one, hence has determinant one
over `Q`.  On the consecutive integer nodes `0,...,R-1`, both complete
evaluation determinants equal one:

\[
 {\det(k^j)\over\prod_jj!}=1,
 \qquad \det {k\choose j}=1.                         \tag{3}
\]

Equation (3) is only a rational determinant statement.  The off-diagonal
entries in (2) contain the denominators `j!/s!`, so (2) is generally not
in `GL_R(Z)`.

## 2. Exact lattice diagram

Let

\[
 M_R=\bigoplus_{j<R}\mathbb Z Z^j,
 \quad
 \mathcal E_R=\bigoplus_{j<R}\mathbb Z E_j,
 \quad
 \mathcal B_R=\bigoplus_{j<R}\mathbb Z B_j.
\]

Then `M_R` is contained in both larger lattices and

\[
 [\mathcal E_R:M_R]
 =[\mathcal B_R:M_R]
 =F_R:=\prod_{j=0}^{R-1}j!.                         \tag{4}
\]

For `E` this is diagonal.  For `B`, the ordinary-power/falling-factorial
Stirling matrix is integral unitriangular before the same diagonal
factorials are extracted.  Thus (4) is exact.

Let `I_R=E_R intersect B_R`.  Equal covolume gives

\[
 [\mathcal E_R:I_R]=[\mathcal B_R:I_R]=:N_R.         \tag{5}
\]

The local elementary divisors of the rational matrix (2) have sum zero at
every prime, but need not vanish individually.  Their positive sum is the
valuation of `N_R` and their negative sum is its opposite.  Hence the full
determinant-one cancellation pairs positive and negative lattice slopes;
it does not make either terminal partial Pluecker lattice integral.

This is the lattice form of Note 271's complement identity.  Passing to a
matched Ferrers/Pascal determinant controls the rational pivot, but an
integral comparison must still pay the exchange index (5).

## 3. Baker's block integer-valued basis

For a block size `b>=1`, write `t=bq+r`, `0<=r<b`, and define

\[
 \delta_b(Z;t)={Z\choose b}^{q}{Z\choose r}.          \tag{6}
\]

These polynomials are integer-valued at every integer `Z` and have degree
exactly `t`.  Their leading term relative to the exponential divided-power
basis is

\[
 \boxed{
 \delta_b(Z;t)
 =a_{b,t}E_t(Z)+\text{terms of degree `<t`},
 \qquad
 a_{b,t}={t!\over(b!)^q r!}.}                         \tag{7}
\]

Consequently the filtered determinant for a terminal index set `S`
acquires the exact diagonal charge

\[
 \prod_{t\in S}a_{b,t}.                              \tag{8}
\]

Stirling's formula, uniformly for `t/b -> infinity`, gives

\[
 \log a_{b,t}=t\log(t/b)+O(t+b\log(b+1)).             \tag{9}
\]

With the interpolation choice `b` comparable to the frequency width `V`,
the leading term in (9) is exactly the terminal Cauchy scale
`t log(t/V)`.

Thus the block basis does something valuable but neutral: it converts the
nonintegral exponential row into an integer-valued row by multiplying it
by precisely the factor that consumes the apparent analytic saving.

## 4. Confluent derivatives add, rather than remove, cost

The standard integral-derivative lemma for (6) states that, with

\[
 \nu(b)=\operatorname {lcm}(1,2,\ldots,b),
\]

one has

\[
 {\nu(b)^k\over k!}\,
 {d^k\over dZ^k}\delta_b(\ell;t)\in\mathbb Z        \tag{10}
\]

for every integer centre `ell`.  Formula (10) is extremely effective in
classical linear-forms-in-logarithms arguments, because it gives a tunable
integral confluent basis.  In the present terminal ledger, however, its
additional charge `k log nu(b)` is nonnegative and comes after (8).  It
cannot reverse the equality of leading scales in (9).

## 5. Consequence for multilevel theta lifting

The exponential-to-Pascal change has now been separated into two pieces:

1. a determinant-one rational Stirling frame with opposite local slopes;
2. an integral block realization whose diagonal exchange price is (8).

A theta lift can help only if a distinct successive quotient supplies
finite-place divisibility **after** division by (8) and by the derivative
charge (10).  Merely realizing Pascal/Ferrers unimodularity, or cycling the
positive and negative Stirling slopes among levels, preserves the zero
total slope and repeats the universal factorial ledger.

The required new statement is therefore:

> construct a multilevel theta--circuit Schur complement whose saturated
> Fitting divisor remains positive after the Baker exchange factors
> `a_(b,t)` are removed on every terminal row.

This is sharper than asking for a nonzero Ferrers determinant.  Rational
nonvanishing and sign control are already compatible with determinant one;
the missing property is a positive **residual integral** divisor in the
same circuit quotient.

