# Irregular branch counts do not give a linear reservoir

## Status

`THEOREM` for the elementary unconditional bounds and the finite
computation quoted from Hart--Harvey--Ong.  `BARRIER` for deriving a
uniform linear-width reservoir from present Iwasawa theory.  Heuristic
statements are explicitly separated.

## 1. Visible branches

For the weight progression `K+6r`, define

\[
 B_p(K)=\#\{\ell:(p,\ell)\text{ is irregular and }
             \ell\equiv K\pmod{(6,p-1)}\}.
\]

If `i(p)` is the irregularity index, then unconditionally

\[
 B_p(K)\le i(p)\le\frac{p-3}{2}.
\]

The relevant period is

\[
 t_p=\frac{p-1}{(6,p-1)}.
\]

For the difficult primes `p <= 2n`, a window of length `O(n)` already
sees all or a fixed proportion of the residue classes modulo `t_p`.
Weight truncation therefore gives no asymptotic improvement over `i(p)`.

The universal bound only implies

\[
 \sum_{p\le x}B_p(K)\log p=O(x^2).
\]

A construction paying `O(n)` columns per branch would need an average
bound of order `O(x)` merely to keep its aggregate loss quadratic, and a
fixed reservoir `Cn` would require the stronger pointwise statement
`sup_p B_p(K)<infinity`.  Neither is known unconditionally.

## 2. Iwasawa invariants have the wrong direction

Ferrero--Washington proves `mu=0`; it does not bound the corresponding
`lambda` invariants uniformly as `p` varies.  The cyclotomic main
conjecture identifies the branch zeros with class-group modules but does
not supply a uniform zero-count bound.

Each irregular branch already forces at least one zero, so schematically

\[
 \lambda_p^-\ge i(p)\ge B_p(K).
\]

This is a lower bound, whereas the reservoir needs an upper bound.  The
minimal behavior

\[
 \lambda_p^-=i(p),\qquad \lambda_{p,\beta}=1
\]

is the simple/nonsingular scenario used in Notes 452, 456, and 458; it is
not a theorem for all primes.

## 3. What finite computation does prove

Hart--Harvey--Ong verified the simplest class-group structure for all
primes below `2^31`; in that range the largest observed irregularity
index is `9`.  Thus, only within this finite certified range, a reservoir
slightly wider than `10n` handles the branch-count part of the deletion
argument.

This cannot enter an asymptotic transcendence proof.  It also does not
control how close a sampled integer is to a simple p-adic zero; even one
unavoided branch may create an arbitrarily deep valuation spike.

## 4. Heuristic boundary

The usual random Bernoulli/Lehmer--Siegel heuristic models `i(p)` roughly
as Poisson with mean `1/2`.  It predicts

\[
 \sum_{p\le x}i(p)\log p\sim\frac{x}{2},
\]

which is the desired average order, but it does not predict a bounded
maximum.  Among about `pi(x)` samples the largest value should grow very
slowly, on the scale

\[
 \frac{\log\pi(x)}{\log\log\pi(x)}.
\]

Even this heuristic points toward a mildly superlinear worst-case
reservoir, not a fixed multiple of `n`.

## 5. Exact capacity obstruction

With `B_p` independent simple-zero branches, their bad column intervals
may be disjoint and each have length `n`.  Leaving `n` safe columns then
requires in the worst case

\[
 N\ge(B_p+1)n.
\]

An average estimate across primes cannot replace this pointwise capacity,
because each prime chooses its local Fitting generator separately.  Thus
present Iwasawa theory does not reduce Note 456's quadratic reservoir to
a fixed linear reservoir.  Progress needs either a new pointwise
correlation between branches, a high-valuation tail estimate which allows
some bad intervals to remain, or a determinant invariant which does not
implement avoidance by deleting columns.

