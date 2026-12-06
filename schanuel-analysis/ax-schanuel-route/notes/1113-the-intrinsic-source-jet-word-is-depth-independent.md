# The intrinsic source-jet word stabilizes after the smallest chart boundary

Status: the canonical source-jet RREF of Note 1111 was recomputed at several
different ambient pages with the same boundary distance.  After the smallest
chart truncation, every audited pair with `s<=5` has a pivot word depending on
the distance `n=s-m`, not on `s` or the level `m`.  The unrestricted statement
is false: `(s,n)=(2,2)` is an explicit exceptional chart-boundary case.  This
is finite evidence for a stable no-backflow statement, not yet its proof.

## 1. Intrinsic word

Let

\[
 \delta_{s,n}:K_{s-n}/K_{s-n+1}\longrightarrow V_s
\]

be the normalized page-jump map, and order source columns by the saturated
source-jet filtration.  Define `W_(s,n)` to be the ordered pivot-column word
of the canonical RREF of `im(delta_(s,n))`.

The stable-range calculation gives

\[
 W_{s,n}=W_n
\]

for all audited occurrences of a fixed `n` with `s>=max(3,n)`.  In particular,

\[
\begin{aligned}
W_2={}&((1,2,0,0),(1,1,0,0),(1,1,0,1)),\\
W_3={}&((1,3,0,0),(1,2,0,0),(1,1,0,0),
        (1,1,0,1),(1,0,0,1)),\\
W_4={}&((1,3,0,0),(1,2,0,0),(1,1,0,0),
        (1,1,0,1),(1,0,0,1),(1,1,0,2)).
\end{aligned}
\]

The checks compare `n=2` at `s=3,4,5`, `n=3` at `s=3,4,5`, and `n=4` at
`s=4,5`.  The `n=5` word is presently available only at `s=5`, so it cannot
yet test depth independence.

At the excluded smallest point one instead gets

\[
 W_{2,2}=((1,2,0,0),(1,2,2,0),(1,1,0,0)),
\]

whose arm pivot `(1,2,2,0)` is absent from the stable word.  Thus any uniform
proof must include a finite chart-boundary base case and state no-backflow
only after the saturated chart has enough room.

## 2. Consequence for the true triangle

The first `n` letters of `W_n` define the intrinsic triangular prefix and the
remaining `ceil(n/2)` letters define the half component.  Depth independence
therefore says that page evolution changes coefficients and boundary
representatives but not the filtered combinatorial word selecting these two
pieces.

This removes the main ambiguity in the old coordinate construction:

* the fourth triangular direction at `n=4` is always `(1,1,0,1)`, at both
  `s=4` and `s=5`;
* the half directions are selected only after the first `n` intrinsic
  pivots, rather than by a fixed list of old boundary labels;
* a proof of depth independence plus the base-page `Q/Z` identification is
  sufficient for the all-`s` triangular-jet compatibility.

## 3. Exact target exposed by the calculation

The remaining statement can now be separated into two lemmas.

**Stable depth no-backflow.**  For fixed `n`, once the saturated chart is past
its finite boundary range, passing from `(s,n)` to `(s+1,n)` adds source
columns only after the pivot word `W_n`; hence `W_(s+1,n)=W_(s,n)`.

**Base-word identification.**  On the bottom occurrence `(n,n)`, the first
`n` pivot rows of `W_n` are exactly the formal `Q/Z` triangular packet.

Together they prove `T^(Q/Z)_(s,n)=T^jet_(s,n)`.  Note 1081 supplies the
coefficient support inequalities expected to prove the first lemma.  The
second is a finite symbolic identity for every variable `n`, not a separate
rank assertion at each page.

## 4. Verification

Run

```text
python tools/check-source-jet-depth-invariance.py --max-s 5 --primes 1000003
```

The wrapper constructs the actual relation shells and page-jump maps; it does
not compare a guessed list of boundary coordinates.
