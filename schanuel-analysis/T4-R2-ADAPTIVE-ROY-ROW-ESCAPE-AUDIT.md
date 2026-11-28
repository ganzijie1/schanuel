# T4-R2 AdaptiveRoyRowEscape and fixed-row survival audit

Date: 2026-11-27

## 1. Verdict

Let `Lambda` be the actual coefficient lattice, let `K_Roy` be the balanced
Roy-short body, and put

\[
 X=K_{Roy}\cap\Lambda,\qquad
 S=\operatorname{span}_{\mathbf Q}X\subset V=\Lambda\otimes\mathbf Q.
                                                               \tag{1.1}
\]

Suppose the present short-space theorem gives

\[
 \operatorname{codim}_V S\le C.                    \tag{1.2}
\]

For a fixed-in-advance actual-labelled evaluation packet

\[
 E:V\longrightarrow\mathbf Q^m,qquad \operatorname{rank}E=R,
                                                               \tag{1.3}
\]

the exact dimension inequality is

\[
                  \dim E(S)\ge R-C.                \tag{1.4}
\]

Therefore `R>C` forces an actual Roy-short vector on which at least one row
of the packet is nonzero.  This threshold is sharp from dimension data
alone.  If `R<=C`, one may take `S subset ker E` with `codim S<=C`.

For one prescribed scalar row `ev=hY`, `R=1`.  Hence dimension alone forces
fixed-row survival only when `C<1`, equivalently when `S=V`.  It does not
matter that the ambient rank has a much larger power exponent than `C`.
A hyperplane still has dimension `dim V-1` and can contain an arbitrarily
large short space.

```text
GENERAL_PACKET_ESCAPE_THRESHOLD                         R>C
GENERAL_PACKET_IMAGE_LOWER_BOUND                        dim E(S)>=R-C
DIMENSION_THRESHOLD_SHARP                               TRUE
FIXED_SINGLE_ROW_THRESHOLD                              C<1
CURRENT_FIXED_ROW_THRESHOLD                             FAILS
PRIMITIVE_SHORT_VECTOR_FOLLOWS_AFTER_ESCAPE             TRUE
ONELOG_EXACT_KERNEL_FAMILY_COMPATIBLE_WITH_ALL_BOUNDS    TRUE
ONELOG_FIXED_C3_TOPCONORMAL_SURVIVAL                     NOT_FORCED
R2_TRIPLE_PACKET_FORMAL_THRESHOLD                        37/15>36/15
R2_SOME_PREDECLARED_PACKET_ROW_SURVIVES_CONDITIONALLY    TRUE
R2_SPECIFIED_DROC_ROW_SURVIVES_FROM_PACKET_RANK           FALSE
ADAPTIVE_CHOICE_WITHIN_PREDECLARED_PACKET_NONCIRCULAR     TRUE
ADAPTIVE_ROW_CREATED_AFTER_SEEING_z_NONCIRCULAR           FALSE
SCHANUEL_PROVED                                           FALSE
```

Thus the current fixed `ev` gate remains open.  There is, however, a precise
conditional pivot: certify a packet of more than `C` independent,
actual-labelled, subcritical DROC-compatible rows before selecting `z`.
Then one may choose a surviving row after selecting the vector without
circularity.  The current R2 exponent ledger has a formal `1/15` margin for
the triple-ideal quotient packet, but no theorem identifies its surviving
coordinate with the specified normalized DROC row.

## 2. Sharp rank/codimension theorem

Since `dim ker E=dim V-R`,

\[
\begin{aligned}
 \dim E(S)
 &=\dim S-\dim(S\cap\ker E)\\
 &\ge (\dim V-C)-(\dim V-R)=R-C.
\end{aligned}                                        \tag{2.1}
\]

If `R>C`, the right side is positive.  Since `S` is the span of the actual
short points, `E(S)!=0` implies that one of those generating short points
has nonzero packet value.  No assertion that arbitrary linear combinations
remain in `K_Roy` is needed.

If that point `x` is not primitive, write `x=gz` with primitive `z in
Lambda`.  Balanced convexity gives `z=x/g in K_Roy`, and `E(z)=E(x)/g` is
still nonzero.  Thus primitivity costs no extra exponent once exact escape
has been proved.

Sharpness is equally elementary.  When `R<=C`, choose a subspace

\[
 S\subseteq\ker E,
 \qquad \dim S=\dim V-C.                             \tag{2.2}
\]

It obeys (1.2) but every packet row vanishes on it.  For a single row,
already `S=ker ev` has codimension one.  Thus no estimate of the form

```text
dim S = dim V - lower-order power
```

can force a prescribed scalar read unless additional orientation,
distribution or structural information is supplied.

## 3. Fixed row versus a predeclared packet

There are three logically different notions.

### 3.1 Prescribed fixed row

The theorem asks for

\[
 \exists z\in X:\quad ev(z)\ne0                    \tag{3.1}
\]

for one already named row.  Its rank is one, so the dimension threshold is
`C<1`.  Stacking unrelated rows and proving that some row survives does not
prove (3.1).

### 3.2 Choice within a packet fixed before `z`

Suppose all rows `ev_1,...,ev_m`, their labels, heights and evaluation
squares are declared before the short vector is selected.  If their common
map has rank `R>C`, (2.1) produces a short `z` and an index `j` with
`ev_j(z)!=0`.  Choosing `j` afterwards is non-circular: the available packet
was independent of `z`.

This is the valid form of `AdaptiveRoyRowEscape`.  To feed the scalar
terminal, every row in the packet must already have a uniform normalized
DROC/owner interface and subcritical height.  Rational rank without those
same-object fields is not enough.

### 3.3 A row manufactured after seeing `z`

Choosing a new row from the full dual space after seeing `z` is trivial,
but its label, endpoint meaning and height are uncontrolled.  The previous
compiler audit shows that requiring a subcritical Roy row with nonzero
integral value forces it to pay the full Roy exponent.  This is not a valid
escape theorem.

## 4. Existing one-log exact-kernel family

For the stable top conormal at the fixed return level `c=3`, the ambient
coefficient dimension is

\[
 \nu=(A+1)(B+1)=N^{9/5+o(1)},                       \tag{4.1}
\]

and the known short-span loss is

\[
 C_{short}=N^{17/10+o(1)}.                           \tag{4.2}
\]

The actual family

\[
 P(Z,W)=(W-3)Q(Z,W)                                 \tag{4.3}
\]

has zero return at `W=3`, and hence zero fixed `c=3` top-conormal read.  Its
coefficient subspace has codimension

\[
 A+1=N^{6/5+o(1)}<C_{short}.                         \tag{4.4}
\]

Applying the same Roy construction to `Q` leaves a short family of dimension

\[
 (A+1)B-O(N^{17/10+o(1)}).                          \tag{4.5}
\]

Viewed in the ambient `P` space, its total codimension is still
`O(N^{17/10+o(1)})`.  Thus it meets every currently proved dimension bound
while lying entirely in the fixed evaluation kernel.  This is an actual-body
witness that the scalar threshold cannot be improved using the recorded
dimension statement.

It does not prove that every Roy-short polynomial has zero fixed read.  It
proves exactly the logical no-go required here: the present existence and
dimension theorem is compatible with selecting its entire certified family
inside the kernel.

The complete-return endpoint at one level has rank exponent `6/5`, also
below `17/10`.  Hence even forcing some nonzero return vector by the packet
criterion fails at this level.  The derivative/selected-level conormal stack
can reach full rank and therefore proves survival for some predeclared
selected level and derivative, but it does not prove survival of the
original fixed `c=3` row.

## 5. Current R2 exponent test

For the optimized R2 tuple

\[
 (a,b,h,k,d,u)=(1,7/15,16/15,8/15,1,17/15),         \tag{5.1}
\]

the ambient coefficient-rank exponent and Taylor-fibre exceptional
codimension exponent are

\[
 \ell=2a+2b={44\over15},\qquad
 c=3u-d={36\over15}.                                \tag{5.2}
\]

A single fixed DROC row has rank one, not rank `N^rho`; it fails the exact
threshold regardless of the positive ambient margin

\[
 \ell-c={8\over15}.                                 \tag{5.3}
\]

The reoptimized triple-ideal quotient packet has formal rank exponent

\[
 r_Q=2a+b={37\over15}>{36\over15}=c,                \tag{5.4}
\]

with margin `1/15`.  Consequently, if all of the following are literal on
one source,

1. the R2 large fibre supplies a rational short span of codimension at most
   `N^(36/15+o(1))`;
2. the triple-ideal map has actual rank `N^(37/15+o(1))` after restriction
   to that same source;
3. its coordinate rows are fixed in advance, actual-labelled,
   DROC-compatible and uniformly subcritical;

then (2.1) proves that some packet row survives on an actual primitive short
vector.  This is a genuine positive rank/codimension route.

Current results do not establish item 3, and packet survival does not imply
that the particular six-term normalized row

```text
h=(1,2,-3,0,-2,2)
```

survives.  Contracting a nonzero vector in the packet image by one specified
row can still give zero.  Hence (5.4) is a candidate supplier for a
multirow/adaptively selected DROC terminal, not a proof of
`StableTopConormalShortBodySurvival` for a named scalar.

## 6. Counting and randomization do not lower the scalar threshold

Knowing that `X` is large does not compare

\[
 \#X\quad\hbox{with}\quad\#(X\cap\ker ev).           \tag{6.1}
\]

A thin integral box can have all its lattice points in `ker ev` while being
arbitrarily large in the other directions.  Likewise, sampling a random
point of `X` has success probability

\[
 1-{\#(X\cap\ker ev)\over\#X},                      \tag{6.2}
\]

which may be zero without a discrepancy or anti-concentration estimate.
Randomization amplifies a known nonzero image; it cannot prove that the
image is nonzero.

For a rational hyperplane, ordinary volume is especially misleading: the
Roy body is exponentially thin in the evaluation direction, so all integral
points may lie on the central slice.  A useful replacement for rank would
have to be an explicit slice-count inequality, a quotient discrepancy
estimate, or a structural theorem proving that the fixed evaluation row is
not in the annihilator `S^perp`.

## 7. Minimal next theorem

For the prescribed row, the exact missing statement is simply

```text
FixedRoyRowTransversality(N):
  ev_N notin S_N^perp,
  where S_N=span_Q(K_Roy,N intersect Lambda_N).
```

This is equivalent to fixed-row survival, so it must be supplied by
structure rather than renamed as a dimension lemma.  Concrete sufficient
inputs would be one of:

1. a named short vector with an independently computed nonzero read;
2. a slice/discrepancy estimate proving fewer short points lie in `ker ev`
   than in the whole body;
3. an actual direct-sum decomposition with a protected one-dimensional
   direction on which `ev` is nonzero and which is proved to occur in the
   short span;
4. replacement of the fixed-row consumer by a packet consumer whose
   independently owned rank exceeds `C`.

Only item 4 currently has a favourable R2 exponent ledger.  It still needs
the actual-labelled multirow DROC interface stated in Section 5.

## 8. Reproduction

Run:

```powershell
python computations/check_t4_r2_adaptive_roy_row_escape.py
```

The checker verifies the sharp rank/codimension inequality and examples,
primitive reduction, the `(W-3)` kernel mechanism, both exponent ledgers,
and the report contract.

