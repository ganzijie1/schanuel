# Note 1568. One boundary row and the one-state-per-layer comparison target

Note 1559 leaves at most two horizontal critical states in every active
Newton layer: the fixed lower cutoff and the possible exponent divisible by
the relevant prime.  Note 1561 finds that the actual prime-dependent Popov
suffix is smaller than the number of active layers through $D=45$.  This
note separates a uniform theorem from the remaining comparison problem and
records the first hidden high-degree resonance exactly.

## 1. There is at most one boundary Frobenius row

Put

\[
 h=\lceil D^{2/3}\rceil+1,\qquad T=\tau_D-h.
\]

For $D\ge5$, $h<p$ for every relevant prime $p>D$.  The interval
$[T,\tau_D]$ has length $h$, so it contains at most one multiple of
$p$.  Consequently there is at most one pair $(p,r)$ with

\[
                         T\le pr\le\tau_D.             \tag{1.1}
\]

This is an all-parameter statement.  For such a pair, the unreduced
Frobenius expansion of $Q_p^r=(K^p-K)^r$ has exactly one term in the high
window, at $(pr,0)$: every other exponent is at most $pr-(p-1)<T$.
Thus the entire explicit boundary phenomenon contributes at most one
one-term row.  It cannot by itself account for a growing terminal block.

## 2. A linear-algebra criterion for $b(D)\le L_D$

The following elementary lemma identifies the precise filtered comparison
which is still needed.

**Lemma 2.1 (stable projection).**  Let the ordered high-window coordinate
space split as $E_D\oplus F_D$, with every coordinate of $E_D$ preceding
every coordinate of $F_D$, and suppose $\dim F_D\le L_D$.  If the
projection to $E_D$ of every saturated row space $V_{D,p}$ is the
reduction of one fixed primitive integral subspace $S_D$, with the same
ordered pivot sequence for every $p>D$, then

\[
                         b(D)\le L_D.                  \tag{2.1}
\]

**Proof.**  Row reduction examines all $E_D$-coordinates before any
$F_D$-coordinate.  Hence its initial pivots are exactly the fixed pivots
of $S_D$.  The kernel of $V_{D,p}\to E_D$ lies in $F_D$, so has
dimension at most $L_D$.  At most that many remaining pivots can depend
on $p$.  Therefore the common prefix has length at least $R-L_D$, which
is (2.1).  \(\square\)

Note 1559 already supplies the candidate construction.  Horizontal Morse
cancellation leaves, in each active layer, one fixed cutoff state and at
most one $p$-critical state.  The desired $E_D$ is the lift of the fixed
cutoff sector; $F_D$ is the span of the $p$-critical sector and has at
most one state per active layer.  What is not yet proved is that complete
Newton transport and first-Bockstein saturation lift this symbol
decomposition by a filtration-preserving unitriangular comparison.  This is
now the exact missing hypothesis of Lemma 2.1, rather than an unspecified
Popov regularity claim.

## 3. Boundary patterns and the first hidden resonance

At $D=44$, all five nongeneric patterns occur exactly at the five primes

\[
                     47,103,131,173,263
\]

for which (1.1) holds.  There is no hidden resonance.

At $D=45$, the six boundary primes are

\[
                     61,109,137,181,269,271.
\]

They produce six nongeneric patterns, but there is one additional prime:
$p=59$.  It has no multiple in $[538,552]$, so it is a genuine coupled
terminal resonance.  The first ten Popov pivots agree with the generic
pattern.  Appending the generic last coordinate $(544,5)$ gives an
$11$-column minor of rank $10$ and determinant $0$ modulo $59$.
Replacing it by $(545,4)$ gives rank $11$ and

\[
                         \det=21\pmod {59}.             \tag{3.1}
\]

Thus the resonance changes only the last pivot; it does not enlarge the
three-row unstable suffix at $D=45$.  It also shows that a proof based
only on classifying boundary multiples is insufficient.  The terminal
Schur argument must allow isolated prime divisors of its generic minors and
prove that a neighbouring rescue minor is a unit there.

## 4. Revised proof interface

The next all-degree task has two parts.

1. Construct the filtration-preserving comparison of Lemma 2.1, lifting
   the fixed cutoff sector through full Newton reduction.  This would prove
   $b(D)\le L_D=O(D^{1/3})$.
2. On the remaining $L_D$-state block, use a multi-subresultant or Bezout
   identity among neighbouring rescue minors.  The $p=59$ calculation is
   the first exact model: one minor vanishes, while an adjacent minor equals
   $21$, a unit modulo $59$.

Neither step is supplied by the finite scan.  In particular, this note does
not claim the all-$D$ Fitting theorem or Schanuel's conjecture.

`tools/check-terminal-popov-boundary-and-hidden-resonance.py` checks the
complete $D=44,45$ classifications from the all-prime caches and
reconstructs the two $D=45,p=59$ determinants directly over
$\mathbf F_{59}$.
