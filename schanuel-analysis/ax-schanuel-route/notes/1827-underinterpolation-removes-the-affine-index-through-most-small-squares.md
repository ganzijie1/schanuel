# Note 1827. Underinterpolation removes the affine index through most computed squares

## 1. Setup and verdict

Put

\[
 U(t)=e^{2t}-1,\qquad V(t)=-\log(1-t),\qquad
 p(t)=1-U(t)=2-e^{2t}.
\tag{1.1}
\]

For

\[
 \mathcal H_d=\operatorname {span}_{\mathbf Z}
 \{U^iV^j:0\le i,j\le d\},\qquad N=(d+1)^2,
\tag{1.2}
\]

let \(M_{d,T}\) be the \(T\times N\) matrix

\[
 (M_{d,T})_{n,(i,j)}
 =D^n\!\left(pU^iV^j\right)(0),\qquad 0\le n<T,
\tag{1.3}
\]

and let \(e_0=(1,0,\ldots,0)^{\mathsf T}\in\mathbf Z^T\).  Define

\[
 c(d,T)=\min\{c\ge1:c e_0\in M_{d,T}\mathbf Z^N\}.
\tag{1.4}
\]

This is the fixed-\(B=1\) affine saturation from Notes 1822--1826.
The exact chart for every \(d\le6\) and \(1\le T\le N\) has been
computed, and Note 1828 adds the first nonunit threshold for \(d=7\).
These data give four conclusions.

1. The conjecture \(c(d,T)=1\) for every \(T<N\) is false: its first
   counterexample is \((d,T)=(4,21)\), where \(c=3\).
2. In all computed squares, the index nevertheless stays one through most
   of the underinterpolated range.
3. The huge full-order indices for \(d\le6\) occur after a terminal layer
   begins, but its width does not obey the first guessed linear formula.
4. The statement \(c=1\) gives an integral affine lift, not a short lift.
   It therefore does not by itself solve the height problem.

The chart is an exact finite result, not an asymptotic theorem.

## 2. Exact lattice formulas

For a full-row-rank integral \(T\times N\) matrix \(A\), write

\[
 \delta_T(A)=\gcd\{\det A_I:
 I\subseteq\{1,\ldots,N\},\ |I|=T\}.
\tag{2.1}
\]

The column lattice \(L=A\mathbf Z^N\) has index
\([\mathbf Z^T:L]=\delta_T(A)\).  After adjoining \(e_0\), the quotient
\((L+\mathbf Ze_0)/L\) is cyclic and its order is precisely the least
positive \(c\) with \(ce_0\in L\).  Hence

\[
 c(d,T)=
 \frac{\delta_T(M_{d,T})}
 {\delta_T([M_{d,T}\mid e_0])}.
\tag{2.2}
\]

This is the rectangular maximal-minor version of the square Cramer
formula in Note 1826.

For speed, the checker takes row Hermite normal form of
\(M_{d,T}^{\mathsf T}\).  Its \(T\) nonzero rows give a basis of the
column lattice of \(M_{d,T}\).  If \(C_{d,T}\) is the transpose of that
basis and \(C_{d,T}x=e_0\), then

\[
 c(d,T)=\operatorname {lcm}_r
 \operatorname {denominator}(x_r).
\tag{2.3}
\]

For every \((d,T)\) with \(d\le2\), the checker independently enumerates
all maximal minors and verifies (2.2).  Thus the table does not depend on
an HNF orientation convention.

There is an important target warning.  Multiplication by \(p(0)=1\) is
an integral unimodular lower-triangular operation on derivative jets, so
one may remove \(p\).  But then the target becomes the jet of

\[
 \frac1p=\frac1{1-U}=\sum_{k\ge0}U^k,
\tag{2.4}
\]

not \(e_0\).  The computation here uses the original matrix
\(pU^iV^j\) and original target \(e_0\).

## 3. Two all-\(d\) facts

The geometric sum

\[
 H_d=1+U+\cdots+U^d
\tag{3.1}
\]

is integral and satisfies

\[
 pH_d=(1-U)(1+U+\cdots+U^d)
     =1-U^{d+1}=1+O(t^{d+1}).
\tag{3.2}
\]

Therefore

\[
             c(d,T)=1\qquad(1\le T\le d+1)
\tag{3.3}
\]

for every \(d\ge0\).  This is a proved infinite unit region, though only
of linear depth.

There is also monotonic divisibility.  Projection from the first \(T+1\)
jet coordinates to the first \(T\) sends every solution at depth \(T+1\)
to one at depth \(T\).  Since the admissible multiples form the ideals
\(c(d,T)\mathbf Z\),

\[
                    c(d,T)\mid c(d,T+1).
\tag{3.4}
\]

Once a nonunit index appears, it cannot return to one.

## 4. Exact phase chart through \(d=6\), and the \(d=7\) threshold

Let \(C_d=c(d,(d+1)^2)\) be the full-order values of Note 1826.
Consecutive equal values are compressed into intervals.

| \(d\) | \(N\) | depths \(T\) | exact \(c(d,T)\) |
|---:|---:|:---|:---|
| 0 | 1 | \(1\) | \(1\) |
| 1 | 4 | \(1\!:\!4\) | \(1\) |
| 2 | 9 | \(1\!:\!8\) | \(1\) |
|   |   | \(9\) | \(423911\) |
| 3 | 16 | \(1\!:\!15\) | \(1\) |
|   |   | \(16\) | \(195160300966438410006737928984812683\) |
| 4 | 25 | \(1\!:\!20\) | \(1\) |
|   |   | \(21\!:\!23\) | \(3\) |
|   |   | \(24\) | \(24\) |
|   |   | \(25\) | \(C_4\), 114 digits |
| 5 | 36 | \(1\!:\!27\) | \(1\) |
|   |   | \(28\!:\!35\) | \(3\) |
|   |   | \(36\) | \(C_5\), 288 digits |
| 6 | 49 | \(1\!:\!36\) | \(1\) |
|   |   | \(37\!:\!43\) | \(3\) |
|   |   | \(44\) | \(6\) |
|   |   | \(45\) | \(30\) |
|   |   | \(46\) | \(60\) |
|   |   | \(47\) | \(720\) |
|   |   | \(48\) | \(2880\) |
|   |   | \(49\) | \(C_6\), 628 digits |
| 7 | 64 | \(1\!:\!45\) | \(1\) |
|   |   | \(46\) | \(3\), first nonunit |
|   |   | \(47\!:\!64\) | not charted here |

Thus the first nonunit depths are

\[
\begin{array}{c|cccccc}
d&2&3&4&5&6&7\\ \hline
T_{\rm first}&9&16&21&28&37&46.
\end{array}
\tag{4.1}
\]

The full-order decimal values for `d<=6` are calculated exactly.  To keep the table
readable, the checker prints a SHA-256 prefix for each and verifies the
known digit counts and small factors of \(C_4,C_5,C_6\).  The \(d=7\)
threshold is certified separately by the extended checker of Note 1828;
no claim about the later \(d=7\) values is made here.

## 5. A four-point pattern, disproved at \(d=7\)

For the four values \(d=3,4,5,6\), one has exactly

\[
 T_{\rm first}
 =N-4(d-3)
 =d^2-2d+13.
\tag{5.1}
\]

Equivalently, the number of unit depths is

\[
 T_{\rm first}-1=N-\bigl(4(d-3)+1\bigr).
\tag{5.2}
\]

The correction \(4(d-3)\) looked like a boundary term rather than an
area term.  It is not a law.  At \(d=7\), (5.1) predicts

\[
 N-4(d-3)=64-16=48,
\tag{5.3}
\]

whereas the exact first nonunit is

\[
                       T_{\rm first}(7)=46.
\tag{5.4}
\]

Thus the tentative terminal-layer conjecture is false.  The discrepancy
cannot be repaired by declaring the formula asymptotic: one has only four
fitting points followed immediately by a counterexample.  What survives
is merely the qualitative finite observation that the nonunit layer has
so far begun at \(N-O(d)\).  There is no proved uniform constant, no
recurrence for its width, and no theorem that this qualitative behavior
continues.

There is one more exact diagnostic.  At each of

\[
 (d,T)=(4,21),(5,28),(6,37),
\tag{5.5}
\]

both \(M_{d,T}\) and \([M_{d,T}\mid e_0]\) have rank \(9\) modulo \(3\).
Thus the first factor \(3\) is not detected by a mod-\(3\) rank jump:
\(e_0\) lies in the reduced image, but an integral lift fails.  Any
structural proof of the observed boundary law must therefore control a
higher \(3\)-adic lifting obstruction (a Bockstein-type class), not merely
the first characteristic-\(3\) rank.

In particular, the finite chart cannot justify

\[
 c(d,T)=1\qquad\text{for every scale }T=o(d^2).
\tag{5.6}
\]

Such a statement would indeed cover the desired \(d\ll T\ll d^2\)
window, but it remains wholly open beyond the proved linear range
\(T\le d+1\).  The \(d=7\) correction is a warning against extrapolating
an interior theorem from a short threshold sequence.

## 6. Index one is not a height bound

When \(c(d,T)=1\), there is an integral solution

\[
                    M_{d,T}h=e_0.
\tag{6.1}
\]

This says that the affine coset is nonempty over \(\mathbf Z\).  It gives
no useful upper bound for the least norm of \(h\).  The particular lifts
returned by HNF near the terminal unit depth already have enormous
coefficients, but they are neither shortest-vector computations nor lower
bounds.

Thus the route now has two distinct arithmetic obligations:

1. prove index triviality on a scale such as
   \(T=\lfloor d^{3/2}\rfloor\), by a new target-specific construction;
2. prove an analytically affordable bound for the shortest integral
   representative of (6.1).

The phase chart keeps the first obligation plausible in the interior but
supplies no valid threshold formula.  It does not settle the second
obligation.

## 7. Verification

Run:

    python tools/check-underinterpolated-affine-saturation.py

The checker constructs ordinary-derivative matrices by exact EGF
binomial convolution, computes every \((d,T)\) with \(d\le6\) using
FLINT HNF, verifies the phase intervals and divisibility chains, and
checks the maximal-minor formula independently for every \(d\le2\).
Run the extended Note 1828 checker to verify the additional \(d=7\)
threshold:

    python tools/check-note1828-smith-stirling-affine.py --extended
