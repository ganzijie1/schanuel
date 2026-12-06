# Note 1512. After Spencer saturation the large-prime normal Fitting ideal is primitive in all computed degrees

## 1. The apparent bad primes are the predicted content

Let

\[
 T=\tau_D-h,\qquad
 R=\left\lfloor{T-1\over D+1}\right\rfloor,
\]

and let \(M_{D,T}\) be the \(R\times N_D(h)\) periodic
Hermite--Ferrers matrix of Note 1509.  Note 1511 proves that its maximal
minor ideal is not a unit over \(\mathbf Z[1/D!]\): many primes \(p>D\)
divide every maximal minor.

Those rank drops are not unexplained bad reduction.  Note 1506 predicts
them.  On row \(r\), every prime satisfying

\[
                         D<p,\qquad pr<T                 \tag{1.1}
\]

divides every entry.  Put

\[
 M_{T,r}^{>D}=\prod_{\substack{p>D\\pr<T}}p,
 \qquad
 \mathcal N_{D,T}=\prod_{r=1}^R M_{T,r}^{>D}.          \tag{1.2}
\]

If \(\mathfrak d_R(M_{D,T})\) denotes the gcd of the maximal minors,
then row divisibility gives the rigorous lower bound

\[
 v_p(\mathfrak d_R(M_{D,T}))
 \geq m_p:=\min\!\left(R,\left\lfloor{T-1\over p}\right\rfloor\right)
 \quad(D<p<T).                                         \tag{1.3}
\]

Thus asking the unnormalised Fitting ideal to be a unit was the wrong
integral statement: it would erase exactly the arithmetic content the
construction was designed to create.

## 2. Correct saturated theorem

Because the Ferrers comparison has denominators supported only at primes
at most \(D\), the rowwise quotient

\[
 \overline M_{D,T}=
 \operatorname {diag}\bigl((M_{T,1}^{>D})^{-1},\ldots,
                            (M_{T,R}^{>D})^{-1}\bigr)M_{D,T}       \tag{2.1}
\]

is again defined over \(\mathbf Z[1/D!]\).  The correct target is:

> **Spencer-saturated Fitting theorem.**  At a depth
> \(h\asymp D^{2/3}\) for which \(M_{D,T}\) has rational rank \(R\),
> the matrix \(\overline M_{D,T}\) has full rank modulo every prime
> \(D<p<T\).

Equivalently,

\[
 v_p(\mathfrak d_R(M_{D,T}))=m_p
 \qquad(D<p<T).                                         \tag{2.2}
\]

Primes \(p\geq T\) may still divide the primitive determinant.  They do
not occur in \((T-1)!\) and therefore do not interfere with the exact
large-prime factorial comparison.  They must still be charged in a final
height estimate, but they are a separate residual problem.

## 3. Exact Smith evidence

Take \(h=\lceil D^{2/3}\rceil\).  Exact rational inversion, denominator
clearing, and Smith form give:

\[
\begin{array}{c|c|c|c|c}
D&h&T&R&\text{large-prime part of }\mathfrak d_R\\ \hline
4&3&6&1&5\\
5&3&9&1&7\\
6&4&12&1&7\cdot11\\
7&4&16&1&11\cdot13\\
8&4&21&2&11\cdot13\cdot17\cdot19\\
9&5&25&2&11^2\cdot13\cdot17\cdot19\cdot23\\
10&5&31&2&11^2\cdot13^2\cdot17\cdot19\cdot23\cdot29
\end{array}                                             \tag{3.1}
\]

In every row of (3.1), this is **exactly** \(\mathcal N_{D,T}\), with
the predicted multiplicities.  For \(D=8\), the Smith diagonal before
discarding primes at most \(D\) is

\[
                  (1,4752848100),                       \tag{3.2}
\]

and the large-prime part of the second factor is precisely
\(11\cdot13\cdot17\cdot19\).  Hence the earlier simultaneous rank drops
at these four primes are the forced one-row Spencer divisibilities, not
additional failures of the primitive quotient.

An independent Hensel computation modulo \(p^2\), at the same depth
\(h=\lceil D^{2/3}\rceil\), gives the same diagnostic:
divide row \(r\) by \(p\) when \(pr<T\), then reduce modulo \(p\).  For
the tested degrees \(6\leq D\leq12\), every prime \(D<p<T\) restores
full row rank.  The observed residual failures \((D,p)=(10,37),(12,71)\)
both have \(p>T\).

This is exact finite evidence, not a proof of (2.2) for all \(D\).

## 4. Algebraic form of the remaining noncancellation theorem

For a fixed \(p>D\), let \(e_r=1\) if \(pr<T\), and \(e_r=0\) otherwise.
The desired local matrix is

\[
 \widetilde M_p=
 \operatorname {diag}(p^{-e_1},\ldots,p^{-e_R})M_{D,T}.  \tag{4.1}
\]

The theorem becomes

\[
                \operatorname {rank}_{\mathbf F_p}
                (\widetilde M_p\bmod p)=R.              \tag{4.2}
\]

Unlike ordinary modular rank, (4.2) is a first Bockstein statement: it
depends on the matrix modulo \(p^2\).  This explains why the unnormalised
mod-\(p\) scans of Note 1511 necessarily reported rank loss.  A uniform
proof should construct a unit minor in the first Bockstein/periodic-Hermite
matrix, or give an LGV model after extracting the forced row weights.

## 5. Consequence for the Ax--Schanuel route

The corrected architecture is now

\[
 \text{contact kernel}
 \longrightarrow
 \operatorname {diag}(M_{T,r}^{>D})
 \longrightarrow
 \text{primitive saturated normal quotient}
 \longrightarrow
 \text{strict Rees/leaf determinant line}.             \tag{5.1}
\]

The first diagonal contains exactly the missing \(p>D\) factorial mass.
The second arrow is conjecturally primitive in the relevant prime range.
The third arrow is the geometric chain-map problem isolated in Note 1508.
Keeping these three arrows separate prevents both earlier errors: one does
not demand a unit before removing the desired content, and one does not
claim that an abstract cyclic Rees matrix is already the geometric map.

The checker `tools/check-spencer-saturated-normal-fitting.py` recomputes
the exact Smith data and verifies equality with (1.2) for \(4\leq D\leq10\).
The checker `tools/scan-spencer-saturated-bockstein-rank.py` performs the
independent modulo-\(p^2\) row-division test for \(9\leq D\leq12\).
