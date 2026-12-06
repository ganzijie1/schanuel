# Bernoulli antidiagonal normalization is not a determinant-line scalar

## 1. The universal catalecticant line

Let

\[
 P_n=\mathbb Z[t]_{<n},\qquad V_n=\mathbb Z[t]_{\le2n-2},
\]

and let multiplication send \(t^i\otimes t^j\) to \(t^{i+j}\).  A moment
functional \(x\in V_n^*\) has catalecticant determinant

\[
 \Delta_n(x)=\det(x_{i+j})_{0\le i,j<n}
 =\sum_{\sigma\in S_n}\operatorname {sgn}(\sigma)
   \prod_i x_{i+\sigma(i)}.                           \tag{1.1}
\]

This is the intrinsic one-dimensional Hankel determinant line carrying both
the checkerboard Vandermonde square and the row-column Kummer flags.

Let \(D_N\) act on \(V_n\) by

\[
 D_N(t^r)=N_rt^r.                                     \tag{1.2}
\]

Then primitive Bernoulli normalization is exactly

\[
 \Delta_n(D_N^{-1}x)
 =\sum_{\sigma\in S_n}\operatorname {sgn}(\sigma)
   \frac{\prod_i x_{i+\sigma(i)}}
        {\prod_iN_{i+\sigma(i)}}.                     \tag{1.3}
\]

## 2. The semi-invariant criterion

### THEOREM 2.1

The operator \(D_N^{-1}\) acts by one scalar on the line
\(\mathbb Q\Delta_n\) if and only if

\[
 N_rN_{r+2}=N_{r+1}^2
 \qquad(0\le r\le2n-4).                               \tag{2.1}
\]

Equivalently, on the sampled interval \(N_r\) is geometric and
\(N_{i+j}=R_iC_j\) is a row-column scaling.

### Proof

If (1.3) is a scalar multiple of (1.1), all permutation monomials must have
the same denominator.  Comparing two permutations differing by one adjacent
\(2\times2\) switch gives (2.1).  These switches generate all permutations,
so (2.1) is also sufficient.  Solving the recurrence gives the geometric
form, which visibly factors by rows and columns. \(\square\)

The Bernoulli contents \(N_{K+6r}\) are not geometric.  The counterexample of
Note 438 is therefore not an artifact of coordinates: antidiagonal primitive
normalization genuinely moves the catalecticant determinant to a different
line.

## 3. Why standard determinant repackagings do not help

Divided powers can absorb the factorial part of \(N_k\), but multiplication
then inserts the nonseparable structure constants \(\binom{i+j}{i}\); the
result is no longer the original Hankel determinant and its checkerboard and
Kummer estimates must be reproved.  The zeta/Bernoulli part is not absorbed.

Sylvester, Bezout, subresultant, and catalecticant presentations are alternate
representations of the same polynomial (1.1), so Theorem 2.1 applies
unchanged.  A compound determinant can diagonalize all permutation
monomials, but enlarges the line to a module of dimension up to \(n!\) and
amplifies the bad Bernoulli factors.  Using the complete \(2n-1\)-moment
space makes \(\det D_N=\prod N_r\) scalar, but discards the two Hankel flags
responsible for the Vandermonde square and coefficient four.

Thus no formal change of determinant notation simultaneously preserves:

1. the checkerboard archimedean upper bound;
2. the raw row-column Kummer coefficient four; and
3. the same one-dimensional primitive determinant line.

## 4. The cusp-relative quotient does not create a gain

Let \(D_{n,K}\) be the first nonzero lambda-cusp coefficient from Note 437.
The quotient \(D_{n,K}/H_{n,K}\) cancels the observed 103-adic loss exactly:

\[
 v_{103}(D_{n,K})=v_{103}(H_{n,K})=-21,-23,-25
\]

for sizes 18, 19, and 20.  This is genuine source-content cancellation.
However, exact computations through size 13 show that the quotient is very
small at the selected complex place while its summed valuations over the
Kummer primes are negative.  The finite and infinite metrics therefore point
in opposite directions, as required by the product formula; no strict
adelic gain appears.  The computation is reproduced by
`check-relative-cusp-hankel.py`.

## 5. Consequence

The only faithful raw-line formulation is an explicit relative Smith index
between the raw Krylov/Pluecker lattice and its primitive saturation.  That
index necessarily contains the loss of Note 438.  This does not remove the
obstruction; it identifies it invariantly.  Any successful replacement must
change the matrix design and reprove both its spectral exponent and its
finite-place slope.
