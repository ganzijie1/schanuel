# The next route needs a genuine one-over-24 Arakelov surplus

## 1. Correction to the former conditional endpoint

The former conditional endpoint asked for

\[
 \log\gcd(Q_D,\Psi_D)=\log Q_D-O(D^3\log D).          \tag{1.1}
\]

Note 1451 proves that (1.1) is impossible.  More precisely,

\[
 \log Q_D={5\over24}D^4\log D+O(D^4),
 \qquad
 \log\Psi_D\leq {1\over6}D^4\log D+O(D^4),          \tag{1.2}
\]

so even perfect overlap of their prime factors leaves

\[
 \log {Q_D\over\gcd(Q_D,\Psi_D)}
 \geq {1\over24}D^4\log D-O(D^4).                    \tag{1.3}
\]

Thus the earlier condition was not a nearly completed lemma.  It demanded
more divisibility than the residual integer can contain.

## 2. Exact scale of any replacement

Suppose a new filtered, theta, or Yoneda construction changes the global
determinant line.  Let `L_D` be its useful finite-place logarithmic length
after subtracting all already-paid Smith factors, and let `H_D` be the
additional archimedean height, comparison-lattice index, and coefficient
cost.  To improve the current endpoint to `O(D^3 log D)`, a necessary
asymptotic condition is

\[
 \boxed{L_D-H_D\geq {1\over24}D^4\log D-O(D^4).}      \tag{2.1}
\]

This constant is a lower bound, not a proposed construction.  Notes
1444--1445 show that split multichannel collision and multiplicity do not
create such a surplus.  Note 1449 shows that a bordered Schur cancellation
can have arbitrarily high local precision with fixed local content, but the
coefficient congruence producing that precision must be charged globally;
integrality and a primitive Yoneda class alone do not imply (2.1).

## 3. Surviving choices

There are now three logically distinct surviving targets.

1. Replace the mixed-radix endpoint determinant by a scalar minor whose
   clearing cost is already at most cubic-logarithmic and prove its true-log
   nonvanishing without deforming through a zero.
2. Construct a genuinely nonsplit normed determinant line satisfying the
   strict adelic surplus (2.1), including all comparison and height costs.
3. Avoid scalar endpoint determinants by proving a multiplicity/slope
   criterion that directly consumes the transverse principal-parts class of
   Notes 1437--1442.

Standard factorial-Schur products, ordinary Smith redistribution, split
theta levels, and triangular Yoneda attachments now have theorem-level
obstructions.  A claimed continuation must specify which of the three
targets it addresses and where the `1/24` surplus enters.

The arithmetic identity behind (2.1) is

\[
 {5\over24}-{1\over6}={1\over24}.                     \tag{3.1}
\]

It is checked together with the stronger size estimate by
`tools/check-factorial-schur-size-barrier.py`.
