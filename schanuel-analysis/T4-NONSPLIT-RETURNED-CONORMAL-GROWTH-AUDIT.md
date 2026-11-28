# T4 non-split returned-conormal growth audit

Date: 2026-11-27

## 1. Verdict

The Bezout height left open by the finite non-split extension admits a general
rank-free bound. For every primitive integer defect row `b`, there is an
integer vector `a` such that

```text
b a=1,                 ||a||_1<=2 max_i |b_i|.        (1.1)
```

Consequently the rank-one extension

```text
delta=hJ,  d=content(delta),  b=delta/d,
C=-b,      X=dE-Ja,           epsilon=(h,d)            (1.2)
```

has subcritical coefficient height whenever `h` and the fixed-relation Hasse
block `J` do. No jet-cardinality multiplier enters the logarithmic height.

For the concrete two-direction parabola prolongation and the fixed six-term
row, the result is stronger. The same two-coordinate vector works at every
prefix `H>=3`:

```text
a_(p1,0)=-1,       a_(p2,0)=1,
||a||_1=2,         ||delta||_1=35.                    (1.3)
```

Thus the Bezout term is uniformly bounded in the exact active finite model.
The remaining issue is not coefficient growth. It is realization of the
new source/target pair and its two non-split incidences in the permitted
actual endpoint labels, followed by the same-object Roy comparison.

```text
GENERAL_SHORT_BEZOUT_EXISTENCE                         PROVED
GENERAL_LOGARITHMIC_HEIGHT_WITHOUT_RANK_FACTOR          PROVED
R2_PARABOLA_ALL_PREFIX_SHORT_VECTOR                     PROVED
NEW_DENOMINATOR_BEYOND_INPUT_LATTICE                    NONE
ACTUAL_LABELLED_FORWARD-CLOSED REALIZATION              OPEN
ACTUAL_WEIGHTED_METRIC COMPARISON                       OPEN
SCHANUEL_PROVED                                         FALSE
```

## 2. Rank-free short Bezout lemma

Let `b=(b_1,...,b_n)` be primitive and put `M=max |b_i|`. Choose an index
`p` with `|b_p|=M`. The other residues generate `Z/MZ`, since
`gcd(b_1,...,b_n)=1`. In the Cayley graph of `Z/MZ` with moves
`+-b_i`, `i!=p`, a shortest path from zero to one has length at most `M-1`.
It supplies coefficients on the non-pivot entries with total absolute value
at most `M-1` and sum congruent to one modulo `M`. The pivot coefficient
corrects the integer multiple of `M` and has absolute value at most `M`.
This proves (1.1).

The proof is existential but completely integral. It does not use a rational
inverse, Smith basis, or a product over the number of entries. Computational
search is unnecessary in the proof; the checker uses breadth-first search
only as a regression of the construction on sample rows.

## 3. Height of the extension

Use the sign convention `ba=1` in (1.2), so `X=dE-Ja`. Then

```text
||C||_1 <= ||delta||_1/d,
||a||_1 <= 2 max|delta_i|/d,
||X||_1 <= d+2||J||_(1->1) max|delta_i|/d.            (3.1)
```

Also

```text
max|delta_i| <= ||h||_1 ||J||_(1->1),
log d <= log(1+||delta||_1).                           (3.2)
```

Therefore

```text
log(1+||C||_1+||a||_1+||X||_1)
 =O(log(1+||h||_1)+2log(1+||J||_(1->1))).             (3.3)
```

For the fixed relation model,

```text
log(1+||J||_(1->1))
 =O_p(H log(M_node+1)+H+log(H+1)).                    (3.4)
```

At `H=N^(32/25+o(1))`, (3.3)--(3.4) are
`o(N^(27/20))`, with power margin `7/100`. The target operations have
coefficients `d` and `h`; their inverses have the same triangular height.
The source operations have coefficients `a` and `C`; hence both comparison
directions obey the same bound (3.3).

This is a single-cocycle statement. Adding a separate pair for a growing
family of determinant rows could reintroduce a rank multiplier and is not
claimed here.

## 4. Denominators

The construction is integral on any lattice on which `J`, `h`, `E` are
integral and `h(E)=1`. It introduces no denominator: division by `d` is exact
entrywise in `C=-delta/d`, and the Bezout vector is integral.

If the arbitrary-relation Hasse model is initially over `Z[1/D]`, it must first
be placed on the already specified cleared integral lattice. The existing
fixed-relation clearing has logarithmic cost

```text
O_p(H log D),
```

which is subcritical and belongs to the relation ledger. The non-split
extension adds no further localization. It does not justify charging that
clearing twice.

## 5. Prefix support in the r=2 model

For the fixed six-term row, `h` is supported at total jet order at most two.
The triangular formula

```text
J[alpha,beta]
 =binom(alpha,beta) theta^(alpha-beta)g(z),
beta<=alpha,
```

implies that `delta=hJ` is supported only on source labels of total order at
most two. Hence its first two useful entries, `6` and `5`, persist unchanged
under every leading-prefix enlargement. The vector in (1.3) therefore remains
a Bezout vector for all `H>=3`.

The column `Ja` may have rows at every higher Hasse level, because a low source
label can prolong forward. Its support is nevertheless exactly the forward
differential closure of the two selected source labels. Its coefficient height
is already covered by (3.4). Thus `C` and `X` use no old label outside the
relation-Hasse prefix plus its declared forward closure.

What is new is the stabilizing source/target label itself and the permission
to attach it with the tailored incidences `C` and `X`. Existing split
four-face labels do not realize those incidences. A valid actual supplier must
either admit elementary stabilizations in the endpoint category or identify
an existing non-split returned role with the same two blocks.

## 6. Exact checker

Run

```powershell
python computations/check_t4_nonsplit_extension_growth.py
```

It verifies the fixed two-entry Bezout vector and dual cocycle for every
prefix `3<=H<=12`, checks the uniform defect and cocycle norms, and regresses
the rank-free short Bezout construction on primitive integer rows.
