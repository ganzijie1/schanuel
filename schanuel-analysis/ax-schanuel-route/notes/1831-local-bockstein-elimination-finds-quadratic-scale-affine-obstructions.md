# Note 1831. Local Bockstein elimination finds quadratic-scale affine obstructions

## 1. Purpose and conclusion

For

\[
 U=e^{2t}-1,\qquad V=-\log(1-t),\qquad q={1\over1-U},
\]

let \(J_{d,T}\) be the first \(T\) ordinary jets of the rectangle
\(U^aV^j\), \(0\le a,j\le d\).  Note 1828 computed global Smith forms
through \(d=7\).  This note replaces that expensive computation by a
local algorithm over \(\mathbf Z_p\), carries the special target \(q\)
through the row operations, and records the actual Bockstein layer at
which lifting fails.

The certified local thresholds are

\[
 \begin{array}{c|c|c|c|c}
 d&p&T&v_p(c(d,T))&\text{first failed lift}\\ \hline
 4&3&21&1&2\\
 5&3&28&1&3\\
 6&3&37&1&3\\
 7&3&46&1&3\\
 8&5&66&1&2\\
 9&7&92&1&2
 \end{array}                                         \tag{1.1}
\]

At the preceding value of \(T\), the displayed prime does not divide the
affine order.  These are **prime-local first thresholds**, not a proof
that no untested large prime obstructs earlier for \(d=8,9\).  Thus they
give rigorous upper bounds for the global unit interval.  Calling them
global first-nonunit thresholds would require either a global Smith
calculation or a bound reducing all possible primes to a checked finite
set.

The values remain on quadratic scale, but are irregular:

\[
 66=8^2+2,\qquad 92=9^2+11.                          \tag{1.2}
\]

The obstructing prime changes from \(3\) to \(5\) and then \(7\).
Consequently the short pattern from \(d=4,5,6\) is not evidence for a
single polynomial threshold formula.

## 2. Determinantal valuation without a global Smith form

Fix a prime \(p\) and precision \(K\).  Work over
\(R_K=\mathbf Z/p^K\mathbf Z\).  At each step in the unprocessed block:

1. choose an entry of minimal \(p\)-adic valuation \(e\);
2. swap it into the pivot position;
3. multiply its row by a unit so the pivot is \(p^e\);
4. clear its column and row using coefficients in the local ring.

Minimality of \(e\) guarantees that the pivot divides every entry in the
remaining block in the DVR sense, so every clearing coefficient is
integral over \(\mathbf Z_p\).  Induction produces a diagonal matrix with
valuations

\[
 e_1\le e_2\le\cdots\le e_T.                        \tag{2.1}
\]

They are the local Smith exponents.  In particular,

\[
 v_p\bigl(\Delta_T(J_{d,T})\bigr)=\sum_i e_i.        \tag{2.2}
\]

Only residues modulo \(p^K\) are used.  The checker asserts that no pivot
reaches the precision ceiling, so the reported exponents are exact.

This is much cheaper than computing the enormous integer invariant
factors.  The endpoint columns themselves are generated modulo \(p^K\)
by binomial convolution, using

\[
 D^nU(0)=2^n,\qquad D^nV(0)=(n-1)!.                 \tag{2.3}
\]

## 3. Carrying the affine target

Every row operation is also applied to the target jet \(q\); column
operations do not act on it.  Suppose the final target coordinates have
valuations \(b_i\).  The diagonal congruence

\[
 p^{e_i}x_i=q_i\pmod {p^k}                           \tag{3.1}
\]

is soluble exactly when

\[
 b_i\ge\min(e_i,k).                                  \tag{3.2}
\]

It follows that

\[
 v_p(c(d,T))=
 \max_i\bigl(e_i-\min(e_i,b_i)\bigr),               \tag{3.3}
\]

and, when an obstruction exists, the first failed Bockstein lift is

\[
 k_{\rm fail}=1+\min_{b_i<e_i}b_i.                  \tag{3.4}
\]

This explains why an augmented-rank calculation modulo \(p\) misses all
the cases in (1.1): their first failure occurs only at level two or
three.

There is a deeper illustration at \((d,T,p)=(9,97,3)\).  The top local
Smith exponent is \(15\), the relevant transformed target coordinate has
valuation \(13\), and therefore

\[
 k_{\rm fail}=14,\qquad v_3(c(9,97))=2.              \tag{3.5}
\]

The target passes thirteen successive lifts before it fails.

## 4. Alignment with the factorial filtration

Note 1833 proves

\[
 [q]\in(d+1)!\,G_{d,T},
 \qquad G_{d,T}=\mathbf Z^T/J_{d,T}\mathbf Z^{(d+1)^2}. \tag{4.1}
\]

At every first obstruction in (1.1), the local computation gives the
sharp relation

\[
 e_p(d,T)=v_p((d+1)!)+1.                             \tag{4.2}
\]

Indeed the triples \((v_p((d+1)!),e_p,k_{\rm fail})\) are

\[
 (1,2,2),\ (2,3,3),\ (2,3,3),\ (2,3,3),\
 (1,2,2),\ (1,2,2).                                 \tag{4.3}
\]

Thus the factorial criterion of Note 1833 is not merely qualitative in
these examples: the unit interval ends exactly when the top Smith
exponent first rises one layer above the available factorial depth, and
the special target occupies the penultimate layer.

This suggests a concrete theorem to seek.  Rather than prove bare
saturation, bound the top local Smith exponent by

\[
 e_p(d,T)\le v_p((d+1)!)                             \tag{4.4}
\]

through a useful range in \(T\).  By Note 1833, (4.4) for every prime
forces the affine class to vanish.  The local data show both why this
criterion works and where it first becomes false.

## 5. What the computation does not prove

The table is finite evidence about the stress model
\(p=1-U\).  It does not prove an asymptotic formula for the thresholds,
does not control coefficient height of an integral lift, and does not
prove the corresponding statement for an arbitrary hypothetical
relation polynomial \(P\).

Most importantly, the prime-local threshold for \(d=8\) or \(9\) is not
automatically the global first threshold.  The full affine order can have
large prime factors, as the full-square examples in Note 1826 already
show.  The local method is a fast exact diagnostic for a chosen prime,
not a substitute for an unproved global prime bound.

## 6. Exact audit

Run

    python tools/check-note1831-local-bockstein-affine.py

For the deeper \((9,97,3)\) computation, run

    python tools/check-note1831-local-bockstein-affine.py --extended

The checker constructs the endpoint jets directly modulo \(p^K\),
performs complete DVR pivoting, transports the affine target, verifies
the thresholds in (1.1), and checks their exact factorial depths.
