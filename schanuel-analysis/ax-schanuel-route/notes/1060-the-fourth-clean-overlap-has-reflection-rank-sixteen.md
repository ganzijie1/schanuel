# The fourth clean overlap has reflection rank sixteen

This note closes the genuinely coupled finite overlap for the fourth clean
page.  It is a fixed-parameter theorem for `L=3,...,8`; it is not an
interpolation in `L`, and it makes no assertion about later clean pages.

Put

\[
 s=4,\qquad q=2L+5.
\]

The fourth page is clean when `4<=2L-2`, hence already for `L>=3`.  Its eight
positive current endpoint rows are

\[
 (q,n),\qquad 3L-4\le n<3L+4,
\]

and reflection supplies the eight negative rows.  By Note 1054 the two
endpoint fans have disjoint source support only for `L>=2s+1=9`.  Thus the
six values `L=3,...,8` are precisely the genuinely coupled overlap range.

## Reflection blocks

Use the involutions

\[
 (q,n)\longmapsto(q,-n),\qquad
 (i,j,u,v)\longmapsto(j,i,v,u).
\]

The reflection-parity lemma of Note 1057 splits the complete prefix map into
its `+` and `-` eigenspaces.  In each block we retain every old row with
degree below `q`, then append the eight positive rows as orbit
representatives.  Therefore proving an increment eight in each parity block
proves increment sixteen before splitting.

The checker uses the exact integral scaled-entry formula.  For each fixed
`L` it reduces a displayed matrix modulo the prime `1000003`.  A full-row-rank
minor modulo this prime is a nonzero integer minor, so it proves the same
row independence over `Q`.  The checker searches only a deterministic prefix
of reflection-orbit columns; full rank on this smaller column set is already
a certificate for the complete source map.

The resulting ranks are:

| `L` | plus block | minus block | total increment |
|---:|---:|---:|---:|
| 3 | `91 -> 99` | `80 -> 88` | 16 |
| 4 | `135 -> 143` | `122 -> 130` | 16 |
| 5 | `187 -> 195` | `172 -> 180` | 16 |
| 6 | `247 -> 255` | `230 -> 238` | 16 |
| 7 | `315 -> 323` | `296 -> 304` | 16 |
| 8 | `391 -> 399` | `370 -> 378` | 16 |

Consequently the fourth clean page contributes all sixteen expected endpoint
directions throughout its entire coupled overlap.

## Exact scope and remaining transition

Note 1059 proves that the fourth local module has exact memory 29, so its
stable Smith regime starts when

\[
 B=2L+1\ge29,\qquad L\ge14.
\]

The present calculation deliberately stops at `L=8`.  The separated but
pre-stable transition `L=9,...,13` remains a finite target; it is not being
silently inferred from the six modular certificates above.  Combining this
note with a future stable-boundary theorem therefore still requires either
five further fixed-`L` certificates or a uniform argument covering that
transition.

Run:

```text
python tools/check-fourth-endpoint-reflection-blocks.py
```
