# The exceptional p-adic zeta branch is an antidiagonal obstruction

> **Correction.**  The scalar estimate in Section 2 is valid, but its former
> interpretation as a retained Hankel determinant valuation was false.  A
> weight branch is selected by \(i+j\bmod t_p\), so the pole branch occupies
> periodic antidiagonals rather than a removable row or column residue class.

## 1. Kummer differences away from the pole branch

Fix an odd prime \(p\), and put

\[
 t_p=\frac{p-1}{\gcd(6,p-1)},\qquad L_p=6t_p.
\]

On every nontrivial Teichmuller branch, the p-depleted Bernoulli constant
terms

\[
 -\frac{(1-p^{k-1})B_k}{2k}
\]

are moments of a bounded p-adic measure on \(\mathbb Z_p^\times\).  The
nonconstant coefficient of \(q^m\) is

\[
 \sigma_{k-1}^{(p)}(m)
 =\sum_{\substack{d\mid m\\p\nmid d}}d^{k-1},
\]

which is a finite sum of moments of p-adic units.

Since

\[
 x^{L_p}-1\in p\mathbb Z_p
 \qquad(x\in\mathbb Z_p^\times),
\]

the \(q\)-expansion-valued sequence on any non-pole weight branch satisfies

\[
 (T^{t_p}-1)^r E_k^{(p)}\in p^rR[[q]]
 \qquad(r\ge0),                                         \tag{1.1}
\]

after indexing weights by \(k=K+6j\).  This is the iterated Kummer property,
not merely a pairwise congruence: the r-th difference inserts the factor
\((x^{L_p}-1)^r\) under the measure.

The excluded branch is

\[
 k\equiv0\pmod{p-1},                                    \tag{1.2}
\]

which corresponds to the pole branch of the Kubota--Leopoldt p-adic zeta
function.  For \(p=3\) and \(p=7\), every sampled weight \(6\mid k\) lies on
this branch; these are fixed primes and affect only the quadratic error term.

## 2. The tempting residue-counting estimate

For a size-\(n\) block, let

\[
 L_{p,a}=\#\{0\le i<n:i\equiv a\pmod{t_p}\}.
\]

The full first-layer row-column collision volume at \(p\) is

\[
 2E_p(n)\log p,\qquad
 E_p(n)=\sum_{a\bmod t_p}\binom{L_{p,a}}2.
\]

At most one scalar weight residue modulo \(t_p\) maps to (1.2).  If this class
could be separated from the determinant, its formal collision contribution
would be at most

\[
 2\binom{\lceil n/t_p\rceil}{2}\log p.                  \tag{2.1}
\]

Because \(t_p\gg p\), summing (2.1) over the primes visible to the block gives

\[
 \begin{aligned}
 \sum_{p\ll n}
 2\binom{\lceil n/t_p\rceil}{2}\log p
 &\ll
 n^2\sum_p\frac{\log p}{p^2}
 +n\sum_{p\le Cn}\frac{\log p}{p}
 +\sum_{p\le Cn}\log p\\
 &=O(n^2).                                               \tag{2.2}
 \end{aligned}
\]

The fixed primes for which \(t_p=1\) also contribute only \(O(n^2)\).
Combining (2.2) with the prime-number-theorem calculation of Note 404 gives the
formal scalar ledger

\[
 \boxed{
 2\sum_p
 \left(
 E_p(n)-\binom{L_{p,\mathrm{pole}}}{2}
 \right)\log p
 =4n^2\log n+O(n^2).}                                   \tag{2.3}
\]

This proves only that deleting one *independent scalar residue packet* would
not change the leading coefficient four.  It does not prove that such a
packet splits from the Hankel determinant.

## 3. Why the Hankel extraction does not split

The entry in row \(i\) and column \(j\) has weight index \(i+j\).  Hence the
pole condition is

\[
 i+j\equiv r_{\mathrm{pole}}\pmod{t_p}.                 \tag{3.1}
\]

It forms periodic antidiagonals.  A Newton difference between two rows acts
simultaneously on every column and therefore encounters both pole and
non-pole branches as the column residue varies.  Deleting one row residue
class does not delete (3.1), and likewise for columns.

Already for \(t_p=2\), with the even sum branch exceptional, the matrix

\[
 \begin{pmatrix}u_0&u_1\\u_1&u_2\end{pmatrix}
\]

has exceptional entries on both diagonal positions.  Control of all
differences on the odd branch supplies no row difference of this full
matrix.  Thus subtracting
\(2\binom{L_{p,\mathrm{pole}}}{2}\) from the collision exponent has no
justifying determinant operation.

### BARRIER 3.1

Equation (2.3) is not a lower bound for the p-adic valuation of the Hankel
determinant.  To realize it one must first construct one of:

1. a character/Fourier block decomposition of the cyclic sum kernel that
   isolates the pole component;
2. a bounded-measure regularization of the pole branch whose multiplier has
   a controlled determinant cost; or
3. a new row-column index design avoiding the bad sum class without losing a
   positive proportion of the desired volume.

No such construction has yet been proved.

### Finite diagnostic

For the Euler-restored primitive moving windows of sizes \(3\) through \(10\),
the exact rational determinant valuation reaches the formal right side of
(2.3) at every prime with a visible collision.  The calculation is reproduced
by check-shifted-kummer-valuations.py.  This indicates that an additional
cyclic or Smith structure may realize the formal ledger, but it does not
supply the missing row-column factorization and is not used as a proof.

## 4. Interface with the moving weight window

Choose \(K\ge2n-1\).  On a Hankel block for which all involved branches have
the integral depleted congruence, Note 424 passes the filtration to the raw
family through every required mixed difference.  It cannot by itself bridge
the alternating pole/non-pole antidiagonals of (3.1).

The conclusion is deliberately limited to the q-expansion lattice.  Evaluation
at the algebraic theta target requires a local integral trivialization of the
Hodge line.  In that trivialization the recurrence is

\[
 T^{t_p}-h_p,\qquad
 h_p=A_p(-1/2)^{6t_p/(p-1)},
\]

not necessarily \(T^{t_p}-1\).  The q-expansion principle supplies the
congruence after multiplication by the Hasse invariant, but the following
compatibility must still be checked:

### TARGET 4.1 (integral Hasse evaluation after pole regularization)

For every retained prime and weight branch, choose the target Hodge
trivialization so that

1. \(h_p\) is integral;
2. evaluation carries the q-expansion divisibility (1.1) to
   \((T^{t_p}-h_p)^r\)-divisibility of the target values;
3. the comparison with the global primitive theta columns has a
   source-saturated determinant of logarithmic size \(O(n^2)\).

Clauses 1--2 are local integral-model questions.  Clause 3 is the global
normalization question left visible by Notes 409 and 421.

## 5. The global factor \(2^k-1\) regularizes the pole branch

The antidiagonal barrier rules out deleting the pole branch.  It does not
apply after the global Euler-restoration already introduced in Note 406.
Define

\[
 \mathcal E_k^{(p)}
 =(2^k-1)\left(E_k-p^{k-1}V_pE_k\right).                \tag{5.1}
\]

Its constant term is, up to the p-adic unit \(1/2\),

\[
 (1-2^k)(1-p^{k-1})\frac{B_k}{k}.                       \tag{5.2}
\]

This is the moment sequence of the bounded Mazur measure with auxiliary unit
\(c=2\).  The factor \(1-2^k\) cancels the Kubota--Leopoldt pole on the
trivial Teichmuller branch.  This is also exactly the specialization
\(c=2\) of Ando--Hopkins--Rezk, Proposition 10.10, which constructs the
modular-form-valued measure with moments
\((1-c^k)G_k^*\).

The coefficient of \(q^m\) also has a bounded-measure presentation:

\[
 (2^k-1)\sigma_{k-1}^{(p)}(m)
 =
 \sum_{\substack{d\mid m\\p\nmid d}}
 \left(2(2d)^{k-1}-d^{k-1}\right).                     \tag{5.3}
\]

For odd \(p\), both \(d\) and \(2d\) are p-adic units.  Applying a weight
shift by \(L_p=6t_p\) inserts

\[
 x^{L_p}-1\in p\mathbb Z_p
\]

under every measure in (5.2)--(5.3).  Iteration therefore proves:

### THEOREM 5.1 (all-branch restored Kummer filtration)

For every odd prime \(p\), every weight branch, and every \(r\ge0\),

\[
 (T^{t_p}-1)^r\mathcal E_k^{(p)}
 \in p^rR[[q]].                                         \tag{5.4}
\]

Thus no exceptional antidiagonal needs to be removed.  In particular, the
formal first-layer row-column volume at the q-expansion level is the complete

\[
 2\sum_pE_p(n)\log p
 =4n^2\log n+O(n^2),                                    \tag{5.5}
\]

not the branch-deleted ledger (2.3).

Combining (5.4) with Note 424 is legitimate for the restored raw sequence

\[
 (2^k-1)E_k,
\]

provided its \(V_p\)-term is integral in the chosen local lattice.  The
difference from (5.1) is

\[
 p^{k-1}(2^k-1)V_pE_k,
\]

which is invisible through depth \(2n-2\) once \(K\ge2n-1\).

## 6. Revised status of the coefficient-four mechanism

The three earlier obstructions now separate cleanly:

1. prime-dependent oldform gluing is avoided by the moving weight window;
2. deleting pole branches is invalid, but the single global factor \(2^k-1\)
   regularizes all branches by Theorem 5.1;
3. integral Hasse evaluation and primitive source saturation remain open.

Therefore the coefficient-four Kummer volume is no longer blocked by the
antidiagonal pole branch, abstract adelic gluing, or the finite-depth depletion
error.  It remains formal globally until Target 4.1 transfers Theorem 5.1 to
the same primitive source-saturated theta determinant line whose checkerboard
spectral norm is being estimated.
