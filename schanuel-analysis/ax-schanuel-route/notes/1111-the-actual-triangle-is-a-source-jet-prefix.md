# The actual triangle is a source-jet prefix

Status: the distance-four defect of Note 1110 is resolved at the level of
the actual shell.  The old boundary labels do not define the triangular
subspace.  The correct finite object is the first `n` pivots of the shell's
map to the next normalized source jet.  This construction is independent of
the chosen boundary-relation basis.  At distance four the fourth triangular
direction is the first pivot with Hermite index `v=1`.  At distance five the
previously missing boundary coordinate `(42,5)` occurs in the tail of the
first genuine triangular row.  It is therefore an unremoved triangular jet,
not a new half component.

The pivot patterns and supports below agree modulo `1000003` and `1000033`.
This is a verified finite reconstruction through page five, not yet an
all-page proof that the jet prefix always equals the formal `Q/Z` packet.

## 1. The intrinsic shell-to-jet map

Put `m=s-n`, and let

\[
 \mathcal S_{s,n}=K_m/K_{m+1}                              \tag{1}
\]

be the actual boundary-relation shell.  Write `C_m` for its boundary rows.
Let `Q_m` be the invertible source Stirling change of Note 1084.  The next
source jet of a boundary relation is

\[
 \boxed{
 \delta_{s,n}([\lambda])=
 \lambda\bigl(C_{m+1}Q_{m+1}^{-1}-C_mQ_m^{-1}\bigr).}      \tag{2}
\]

Indeed a lower-row correction `mu` satisfies

\[
 \mu L+\lambda C_mQ_m^{-1}=0.
\]

After source normalization the lower block `L` is common to the two levels,
so it cancels and leaves exactly (2).  Thus no arbitrary solution for `mu`
is needed.

For all audited shells, (2) has full row rank

\[
 n+\left\lceil n/2\right\rceil.                           \tag{3}
\]

This turns source jets into faithful coordinates on the shell.

## 2. Ordered source filtration and the new definition

Use the decreasing-`a` saturated source chart.  Its columns are labelled

\[
 (u,a,r,v)
\]

and ordered first by source position `u`, then by increasing Hermite block
`v`, decreasing radial index `a`, and the chart's declared tie-breaker.
This is precisely the filtered order of Notes 1080--1081.

Let

\[
 p_1<\cdots<p_{n+\lceil n/2\rceil}                         \tag{4}
\]

be the pivot columns of the canonical RREF of
`im(delta_(s,n))` in this source-jet order, and let `R_i` be its normalized
pivot rows.  Define

\[
 \boxed{
 T^{\rm jet}_{s,n}=\delta_{s,n}^{-1}
 \operatorname {span}\{R_1,\ldots,R_n\}.}                 \tag{5}
\]

The remaining rows define

\[
 H^{\rm jet}_{s,n}=\delta_{s,n}^{-1}
 \operatorname {span}\{R_{n+1},\ldots,
 R_{n+\lceil n/2\rceil}\}.                                \tag{6}
\]

Equations (5)--(6) are unaffected by a change of basis in (1): row-reducing
the image of (2) gives the same `R_i`.  They do depend on the declared source
jet filtration, as the formal `Q/Z` construction does.  This is the desired
basis-independent replacement for selecting old boundary labels.

The recursive form is especially simple.  If `P_k` denotes the span of the
first `k` pivot rows in (4), then

\[
 P_0=0,\qquad P_k=P_{k-1}+\mathbb F_pR_k,
 \qquad T^{\rm jet}_{s,n}=\delta_{s,n}^{-1}P_n.            \tag{7}
\]

Every step raises rank by one.  No Ferrers boundary coordinate is assumed.

## 3. The missing distance-four jet

At both `(s,n)=(4,4)` and `(5,4)`, the source pivots are

\[
\begin{aligned}
 &(1,3,0,0),(1,2,0,0),(1,1,0,0),\\
 &(1,1,0,1),(1,0,0,1),(1,1,0,2).
\end{aligned}                                               \tag{8}
\]

The first four rows in (8) form (5); the last two form (6).  Hence the old
rule "triangle equals the `v=0` rows" loses exactly

\[
 \boxed{p_4=(1,1,0,1).}                                    \tag{9}
\]

This explains all ranks in Note 1110:

\[
 \#\{v=0\text{ pivots}\}=3,
 \qquad \dim T^{\rm jet}_{s,4}=4.                          \tag{10}
\]

On the bottom page `s=n=4`, the boundary representative of (9) is supported
at `(32,5)` and `(33,6)`.  After scaling its coefficient ratio is

\[
 [(33,6)]/[(32,5)]=4/5                                    \tag{11}
\]

in both audited characteristics.  This is the first triangular confluent
jet crossing from `v=0` to `v=1`.

## 4. Why `(42,5)` appears at distance five

For `(s,n)=(5,5)`, the pivot sequence is

\[
\begin{aligned}
 &(1,4,0,0),(1,3,0,0),(1,2,0,0),(1,1,0,0),\\
 &(1,1,0,1),(1,0,0,1),(1,1,0,2),(1,0,0,2).
\end{aligned}                                               \tag{12}
\]

Again the first five rows are triangular and the last three are half rows.
The first triangular row, with pivot `(1,4,0,0)`, contains the boundary
pair

\[
 c\,e_{(41,3)}-c\,e_{(42,5)},qquad c\ne0.                 \tag{13}
\]

Thus the coordinate `(42,5)` missing from the naive formal union of Note
1110 is already part of `T^jet_(5,5)`.  Its intermediate value
`d-q=-37` does not signal a fourth half diagonal; it is the tail of a
triangular jet.  Quotienting by old triangle labels failed to remove (13),
which is why the apparent residual dimension was five rather than three.

## 5. Relation to the formal `Q/Z` triangle

The source order in (4) is the filtered diagonal/arm order of Note 1080.
The audited pattern says that the formal `Q/Z` packet is not confined to one
Hermite block: as `n` grows, its outer prefix crosses into the next `v`
block exactly as a confluent jet should.  The corrected finite conjecture is

\[
 \boxed{T_{s,n}^{Q/Z}=T^{\rm jet}_{s,n}.}                  \tag{14}
\]

Equation (14), not a list of boundary Ferrers labels, is the proper
arbitrary-distance triangular-jet lemma.  The calculations prove (14) only
for the visible source initial pattern through `s=5`; a uniform proof still
requires the no-backflow bookkeeping of Note 1081.

Once (14) is proved, the PCL test must be repeated in the quotient

\[
 \mathcal S_{s,n}/T^{\rm jet}_{s,n},                       \tag{15}
\]

whose dimension is exactly `ceil(n/2)`.  The false extra direction at
`n=4` and the false missing direction at `n=5` are absent from (15).

## 6. Verification

Run

```text
python tools/check-actual-triangular-jet-modp.py
```

The checker constructs (1)--(2), records row operations by reducing the
augmented matrix `[delta(shell) | shell]`, returns the first `n` actual
boundary-relation rows, and reports the remaining half rows.  Its default
cases are `4:3`, `4:4`, and `5:5` at the two good primes.
