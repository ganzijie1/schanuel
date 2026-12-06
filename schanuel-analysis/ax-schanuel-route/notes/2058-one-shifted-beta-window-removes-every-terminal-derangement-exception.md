# Note 2058. One shifted beta window removes every terminal derangement exception

## 1. Result

Note 2057 evaluated the complete beta-weighted fourth compound for the
first four Pascal columns \(a=0,1,2,3\).  Its two adjacent beta channels
can vanish simultaneously only at two explicit terminal pairs

\[
 (X_p,K_p)=(1,0),\qquad(2/5,1/5).                     \tag{1.1}
\]

The beta matrix has many more columns.  This note uses only the next
consecutive window \(a=1,2,3,4\) and proves that it is nonzero at every
pair in (1.1).  Consequently:

> **Uniform four-window theorem.**  Let \(p>70\), \(p\ne239\), and
> \(p\nmid AB\).  Among the four choices
> \[
>  (b,a\text{-window})
>  \in\{7p,7p+1\}\times
>    \{\{0,1,2,3\},\{1,2,3,4\}\},                    \tag{1.2}
> \]
> at least one complete beta-filtered four-by-four mixed-moment block has
> \(p\)-adic unit determinant.

Thus the beta-filtered finite-place noncancellation gate is closed
uniformly, apart from the harmless fixed prime \(239\).  This does not yet
give a growing determinant: every block still has only four
associated-graded profiles.

## 2. Consecutive beta windows are higher finite-difference Casoratians

Keep the notation of Note 2057.  For a fixed small \(a\), the pole-residue
formula is

\[
 ph'_{sp+r,a}
 \equiv24(-1)^{a-k}{a\choose k}U_s\pmod p,             \tag{2.1}
\]

on \(r=p-a-1-\epsilon+k\), \(0\le k\le a\).  Hence the
window

\[
 a=\ell,\ell+1,\ell+2,\ell+3                         \tag{2.2}
\]

applies four consecutive backward differences of orders
\(\ell,\ldots,\ell+3\) to each terminal feature sequence.  The profile
determinant \(-2\), the factor \(24^4S_{59}^3U_0A^3B\), and the argument
excluding regular-residue contamination are unchanged.  Only the terminal
feature Casoratian changes.

For \(\ell=1\), backward recurrence and exact elimination give

\[
 T_{0,1}(X,K)
 ={1488K+1085X^2-1128X-20\over13824},                 \tag{2.3}
\]

for \(b=7p\), and

\[
 T_{1,1}(X,K)
 ={11760K+3877X^2-384X-3556\over1728000}              \tag{2.4}
\]

for \(b=7p+1\).  Thus the analogue of Note 2057's formula is

\[
 p^{-4}\det\widetilde G^{(\epsilon,1)}
 \equiv-2\,24^4S_{59}^3U_0
 T_{\epsilon,1}(X_p,K_p)A^3B\pmod p.                  \tag{2.5}
\]

All denominators in (2.3)--(2.4) have prime factors at most \(5\), so they
are units for \(p>70\).

## 3. Elimination of the two exceptional pairs

For \(\ell=0\), the terminal numerators are

\[
 P_{0,0}=6K+5X^2-5X,qquad
 P_{1,0}=12K+5X^2-3X-2.                               \tag{3.1}
\]

Their simultaneous zero set in characteristic \(p>5\) is exactly (1.1).
At the first pair,

\[
 P_{0,1}(1,0)=P_{1,1}(1,0)=-63,                      \tag{3.2}
\]

where \(P_{\epsilon,1}\) denotes the numerator in (2.3) or (2.4).  This is
nonzero for every \(p>70\).

At the second pair,

\[
 P_{0,1}(2/5,1/5)=0,\qquad
 P_{1,1}(2/5,1/5)=-{18432\over25},                    \tag{3.3}
\]

and the second value is again nonzero for \(p>70\).  Therefore the four
terminal polynomials

\[
 P_{0,0},P_{1,0},P_{0,1},P_{1,1}                     \tag{3.4}
\]

have no common zero over any field of characteristic greater than \(70\).
Combining (2.5) with Note 2057 proves the uniform four-window theorem.

The sole remaining common beta factor is \(S_{59}\).  Its numerator is
\(13\cdot59\cdot239\), and only \(p=239\) lies in the present range.
This isolated prime may simply be omitted in any asymptotic prime family.

## 4. Consequence and remaining boundary

The finite-place chain is now unconditional under the temporary rationality
hypothesis \(S=A/B\):

\[
 \boxed{p>70,\ p\nmid239AB}
 \Longrightarrow
 \boxed{\text{one of four complete beta compounds is a }p\text{-unit}}.
                                                               \tag{4.1}
\]

No unproved derangement nonvanishing conjecture remains in this
four-by-four beta block.

What remains is structurally different:

1. digit depth three supplies only four block profiles, hence only one
   four-dimensional pivot rather than a determinant of rank proportional
   to \(p\);
2. the actual Catalan-inspired packet has a Chebyshev \(P/D\) row
   transformation which must preserve a growing collection of such pivots;
3. the moving-tail real-place energy and the complete paired-minor content
   estimates remain open.

The next finite-place move should therefore increase digit depth or create
independent \(s\)-weight modes, not search for more isolated four-column
pivots.

Run

    python tools/check-note2058-shifted-beta-window.py

