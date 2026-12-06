# The peeling low trace has a `(2,2)` pivot shift

The guard recurrence of Note 1195 has a much more rigid finite form than
equality of dimensions.  Natural row reduction shows that the complete
low-trace pivot Ferrers board is transported from page `s-1` to page `s`
by one uniform row shift.

## 1. Low-trace spaces

Fix `q=s-v` and let

\[
 \mathcal T_{s,q}(g)
 =\operatorname{im}\left(
   \ker M_{s,q}(g)\longrightarrow
   \{(Q,d):Q<Q_{s,q}\}\right),                       \tag{1}
\]

where `M_(s,q)(g)` is the common-image relation imposed through
`Q<Q_(s,q)+g`.  Thus

\[
                         \dim\mathcal T_{s,q}(g)=R_{s,q}(g). \tag{2}
\]

Use the natural target order: increasing `Q`, then increasing deficit `d`.
Let `P_(s,q)(g)` be the pivot-row set obtained from this ordered trace
matrix.

## 2. Exact audited shift

For every audited peeling pair and every available `g`, one has

\[
 \boxed{
 P_{s,q}(2s+g)
   =\{(Q+2,d+2):(Q,d)\in P_{s-1,q}(g)\}.}             \tag{3}
\]

The checker verifies:

* `(s,v)=(3,2)` over `(2,1)` for `g=0,1,2`;
* `(s,v)=(4,2)` over `(3,1)` for `g=0`;
* all ranks and every individual pivot label, not only their counts.

For example, at `q=1,g=0` the smaller 23-row board begins

\[
 (3,2),(4,2),(4,3),(5,2),\ldots,(8,7),              \tag{4}
\]

and the larger board is exactly

\[
 (5,4),(6,4),(6,5),(7,4),\ldots,(10,9).             \tag{5}
\]

At `q=2,g=0`, all 60 pivots obey the same shift.  Note 1254 separately
checks the complete base boards through `q=3` and all `g=0,1,2`.

## 3. Centered interpretation

The first saturated radial coordinate satisfies

\[
                         Q_{s,q}=Q_{s-1,q}+2.         \tag{6}
\]

Therefore, in the centered coordinate

\[
                         \rho=Q-Q_{s,q},             \tag{7}
\]

equation (3) becomes simply

\[
                         (\rho,d)\longmapsto(\rho,d+2). \tag{8}
\]

This is precisely the leading `w`-deficit shift of the lowest Hermite
monomial

\[
 e^{tw^2}-1=tw^2 H_1(tw^2),
 \qquad H_1(0)=1.                                    \tag{9}

The apparent radial shift by two in (3) is the ambient recentering (6);
the nontrivial symbol shift in centered coordinates is only `d -> d+2`.

## 4. Correct triangular target

Equation (9) separates the desired peeling map into:

1. the monomial pivot transport (8);
2. multiplication by the lower-unipotent Toeplitz operator `H_1`;
3. elimination of the rational/two-spine guard complement.

Consequently it is enough to prove the following refinement of the
primitive guard-transition theorem.

> **Shifted-pivot unitriangularity.**  Restrict the page-`s` low trace to
> the shifted rows in (3), eliminate the guard complement in increasing
> centered radial order, and express the result in the page-`s-1` pivot
> basis.  The resulting square matrix is lower triangular with diagonal
> one.  Every nonpivot page-`s` low row is then a combination of earlier
> shifted pivot rows.

This statement immediately proves both inclusions of trace spaces, hence

\[
                         R_{s,q}(2s+g)=R_{s-1,q}(g).  \tag{10}

It also identifies the actual all-order minor: a shifted Ferrers pivot
minor with a unipotent `H_1` correction, rather than the unrelated
`4s-2` shell withdrawn in Note 1252.

## 5. Negative information from naive embeddings

Two natural shortcuts fail and are now explicitly checked.

* Shifting the smaller sources all the way to the terminal interval gives
  an exact larger relation, but its low trace is zero in the first audited
  peeling pair.
* Suspending at the same source positions preserves the desired low rank,
  but does not satisfy the additional guard equations without a coupled
  correction.

Thus the unitriangular correction in Section 4 is essential; neither raw
source embedding proves (10).

## 6. Verification

Run

```text
python tools/check-peeling-terminal-embedding-modp.py \
  3:2:0 3:2:1 3:2:2 4:2:0 --prime 1000003
```

The output records the raw-embedding failures, both pivot boards, and the
boolean `pivot_shift_holds`.
