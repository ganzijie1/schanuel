# The current L5 rational-reconstruction hit rate is at the random-residue baseline

## 1. The three-prime output

Normalize the modular `L=5` kernel by the same three corner coordinates and
combine the primes

\[
1000003,\quad1000033,\quad1000037.
\]

The modulus is

\[
M=1000073001431003663.
\]

Symmetric Wang reconstruction with bound `sqrt(M/2)` returns a fraction for
`7917` of the `12705` normalized coordinates and returns no fraction for
`4788`.  The largest returned numerator and denominator are both close to
the reconstruction bound.

This is not evidence by itself that a rational kernel of slightly larger
height exists.

## 2. Random residues already reconstruct about 61 percent of the time

Put `H=sqrt(M/2)`.  Ignoring a boundary error of lower order, the number of
coprime pairs

\[
(a,b),\qquad |a|\le H,\quad 1\le b\le H,
\]

is

\[
2H^2{6\over\pi^2}=M{6\over\pi^2}.                       \tag{2.1}
\]

Inside the strict rational-reconstruction bound, distinct reduced pairs
give distinct residues modulo `M`.  Therefore a uniformly random residue
has reconstruction probability asymptotic to

\[
{6\over\pi^2}=0.607927\ldots.                            \tag{2.2}
\]

The observed fraction is

\[
{7917\over12705}=0.623140\ldots.                         \tag{2.3}

It is close to this random-residue baseline.  The fact that some returned
fractions nearly attain the admissible height is also typical for random
reconstructible residues.  Thus the `7917` returned values cannot currently
be treated as candidate rational coordinates.

## 3. Why fixed corner normalization does not settle the issue

If the characteristic-zero kernel has dimension three and the chosen corner
is invertible, normalization to that corner does canonically identify its
reductions at all good primes.  But this implication cannot be reversed.
If the characteristic-zero kernel has smaller dimension and each tested
prime is rank-dropping, each modular three-space can still be normalized to
the identity at the same corner; the resulting spaces need not be reductions
of one rational subspace.

Consequently `same nullity + same normalizing corner` is strong modular
evidence, but not a cross-characteristic compatibility certificate.

## 4. Decisive next tests

Adding a fourth prime raises the unique-reconstruction height by about a
factor `sqrt(p)`, roughly one thousand.  More important than the new hit
count is **stability**:

1. reconstruct from the first three primes;
2. reconstruct from all four primes;
3. among coordinates reconstructed in both runs, count exact equality of
   the reduced fractions;
4. substitute every stable candidate vector into the original rational
   matrix and verify an exact zero residual.

A genuine bounded-height rational kernel eventually gives 100 percent stable
coordinates and an exact residual.  Random modular fibres keep a baseline
hit rate near (2.2), and their reconstructed fractions change when the
modulus is enlarged.

If the fourth-prime run does not produce stable complete vectors, brute-force
CRT should stop.  The next valid route is a structural circuit-tail
certificate or a fraction-free dependency certificate for only the three
missing columns, followed by exact rational back-substitution.

## 5. The fourth-prime stability audit

Add the independent prime

\[
1000039.
\]

The four-prime modulus is

\[
1000112004278059472142857.
\]

Reconstruction now succeeds for `7849/12705` coordinates and fails for
`4856`; thus the raw success count actually falls from `7917` to `7849`.
The largest returned numerator and denominator are respectively

\[
706628856719,\qquad 706905506539,
\]

again immediately below the new symmetric reconstruction bound.  This is
the same random-residue signature, not convergence to a common bounded-height
rational vector.

There is a sharper test which does not reconstruct again.  For every fraction
`a/b` reconstructed from the first three primes, reduce `a/b` directly modulo
`1000039` and compare it with the independently normalized fourth-prime
kernel coordinate.  Of the `7917` candidates:

- `663` agree and `7254` have nonzero fourth-prime residual;
- `657` of the agreeing candidates are zero;
- the only six agreeing nonzero candidates are the three pairs

\[
\begin{array}{c|c|c}
a&(4,5,a,10)&(5,4,10,a)\\ \hline
8&-1&1\\
9&-1&1\\
10&-1&1.
\end{array}
\]

The preceding two-prime-to-third-prime audit gives exactly the same stable
set: `657` zeros and these six signed unit coordinates.  Hence every other
nonzero low-height candidate changes at the next prime.  The signed units may
record normalization or a structural symmetry, but six isolated coordinates
do not supply even one complete rational kernel vector.

This test does **not** prove that the characteristic-zero kernel is smaller:
a genuine rational kernel of enormous height would also evade the present
reconstruction bounds.  It does prove that none of the current dense CRT
outputs is an exact-Q candidate.

## 6. Reproducibility

`tools/reconstruct-l5-rational-kernel.py` now caches each independently
normalized modular kernel and reports `prefix_stability`.  In particular it
separates stable zeros from stable nonzero coordinates, so the fixed corner
and structural zeros cannot inflate the compatibility claim unnoticed.

## 7. Status

The exact statements remain:

- modular nullity three has been observed at several primes;
- the repaired augmented minor is nonzero over `Q`;
- no three-dimensional characteristic-zero kernel certificate is currently
  available.

More sharply, the fourth-prime residual rejects all `7254` nonzero
three-prime candidates outside the six isolated signed-unit coordinates.
There is no complete exact-Q candidate to back-substitute.  Brute-force CRT
should therefore stop; the remaining valid routes are a structural
circuit-tail proof or a fraction-free exact dependency certificate for the
three missing columns.

The present CRT output neither proves nor disproves such a kernel.
