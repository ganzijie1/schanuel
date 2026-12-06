# What the all-order deficit-two coloop would and would not prove

## 1. The hypothesis in the correct space

For the level-`m` relation shell let `Z_m` have rows spanning
`K_m/K_(m+1)` in boundary coordinates, and put

\[
 \xi_{m,d}:=Z_m[:,(B+m,d)].                                  \tag{1}
\]

The all-order deficit-two coloop hypothesis is

\[
 \boxed{\mathrm{C2}:\quad \xi_{m,2}=0\quad\text{for every }m.} \tag{2}
\]

Equivalently, every relation in `K_m` has zero coefficient at
`(B+m,2)`.  This is the strong form of prefix absorption: the leakage
column is zero before the preceding `Pi_n` columns are used.  It is not the
ill-typed statement `rho_A(e_(B+m,2))=0`.

The audit below assumes C2 but does not assume any unproved transport of
the formal `T,X,Y` operators through the actual evaluation map.

## 2. C2 plus the formal successor cone

Note 1128 proves only in the label/associated-graded module that

\[
 X^{r-j}Y^j e_{(B+m-r,2)}
 \leadsto e_{(B+m,2+r+j)},
 \qquad0\le j\le r.                                         \tag{3}
\]

Thus lower deficit-two seeds formally cover

\[
 3\le d\le2m+2.                                             \tag{4}
\]

To pass (3) to the shell columns (1), one still needs the following
comparison package.

* **ITL:** `T,X,Y` preserve the kernel of the actual evaluation map and
  induce operators on the shell quotient.
* **PC:** the induced `X,Y` maps preserve the prescribed pointed prefixes,
  including every intermediate prefix rather than only the terminal
  span.
* **COM:** the comparison between formal endpoint normal form and the
  actual shell commutes with these induced operators; equivalently its
  reduction commutators lie in the preceding prefix.

Write `SC=ITL+PC+COM`.  Then

\[
 \boxed{\mathrm{C2}+\mathrm{SC}
 \Longrightarrow
 \xi_{m,d}\text{ is prefix-absorbed for }2\le d\le2m+2.}    \tag{5}
\]

For the current layer `m=s`, its retained deficits satisfy
`2<=d<=2s+1`.  Consequently C2+SC absorbs every endpoint-root coordinate
on the current strip.

This conclusion will be denoted `CRL` (current root leakage vanishes).  It
is a statement about the cyclic endpoint obstruction, not yet the
intersection identity

\[
 E_s\cap L_s=E_s\cap L_s^0.                                 \tag{6}
\]

## 3. Strict implication audit

### 3.1 Current no-growth

C2 alone does not imply current no-growth.  C2+SC gives CRL, but (6)
additionally requires an **exhaustive comparison** statement `EX_cur`:
every new common-row class created by adjoining the current strip is in
the image of the endpoint-root comparison map.  Without `EX_cur`, a class
outside the cyclic endpoint channel could enlarge the intersection while
all columns (1) vanish.

Hence the valid implication is

\[
 \boxed{\mathrm{C2}+\mathrm{SC}+\mathrm{EX}_{cur}
 \Longrightarrow\text{current no-growth}.}                  \tag{7}
\]

The normalized cone proves cyclicity before actual evaluation, but does
not by itself prove `EX_cur` for the masked finite row diagram.

### 3.2 RCI containment

Containment requires absorption of the complete coefficient root
`T^(B-1)f(w)e_*`.  At an old layer `m`, the successor cone stops at
`d=2m+2`.  Therefore C2+SC leaves all retained coordinates

\[
 d>2m+2                                                     \tag{8}
\]

uncontrolled.  Let `HS` denote the finite horizontal-saturation condition
of Section 4.  Let `EX_all` be the commuting and exhaustive comparison of
the entire rim cascade with the actual endpoint cone.  Then

\[
 \boxed{\mathrm{C2}+\mathrm{SC}+\mathrm{HS}+\mathrm{EX}_{all}
 \Longrightarrow C_s\subseteq\operatorname{row}(E_s).}      \tag{9}
\]

Neither C2 nor the current-strip coverage removes `HS` or `EX_all`.

### 3.3 RCI upper bound

The upper bound excludes actual common rows outside the candidate root
word.  It is a strict filtered injectivity statement, whereas C2 is a
vanishing statement for one family of shell coordinates.  Even complete
root-leakage vanishing does not rule out an additional common-row class in
the kernel of the formal-to-actual symbol map.

Thus C2, SC, HS, and containment still do not imply

\[
 \dim(E_s\cap L_s)\le c_s.                                  \tag{10}
\]

By Note 1127 the remaining sufficient statement is the prescribed strict
filtered root flag, equivalently pointed JNB, together with its current
extension.

### 3.4 Pointed JNB

Pointed JNB contains two kinds of equations:

1. zero jumps at every column before the next prescribed root position;
2. a nonzero rank jump at every prescribed `Pi_n` position.

C2 supplies only selected zero-column identities in the dual shell chart.
SC can propagate some of those zeros through the cone (4).  It supplies
neither the old high-deficit zeros (8) nor the nonzero prescribed jumps.
In particular,

\[
 \boxed{\mathrm{C2}\not\Longrightarrow\text{pointed JNB},
 \qquad
 \mathrm{C2}+\mathrm{SC}+\mathrm{HS}
 \not\Longrightarrow\text{pointed JNB}.}                    \tag{11}
\]

The second nonimplication records the missing nonvanishing Schur borders,
not merely a missing support argument.

## 4. The old high-deficit remainder as one finite colon condition

The horizontal identity has the formal form

\[
 T e_{(B+m,d+1)}=X e_{(B+m,d)}.                              \tag{12}
\]

It cannot be divided by `T` globally because `T` is nilpotent at the
finite radial wall.  Nevertheless, after ITL this becomes a finite bounded
colon problem.

Let `Q_m` be the actual layer-`m` comparison quotient and let `P_{m,p}` be
its preceding pointed prefix at source position `p`.  Tag each root
coordinate by its prescribed prefix position `p(m,d)`, and define the
finite high-deficit module

\[
 \mathcal H_m=
 \operatorname{span}\{
   \xi_{m,d}z^{p(m,d)}:
   d>2m+2,\ d\text{ retained on layer }m
 \}.                                                        \tag{13}
\]

The variable `z` is only a Rees tag recording the complete prefix; it
prevents terminal membership from being substituted for pointed
membership.  Let `mathscr P_m` be the corresponding tagged prefix module.
The exact horizontal colon defect is

\[
 \boxed{
 \operatorname{HCol}_m=
 {\{h\in\mathcal H_m:\widehat T_mh\in\mathscr P_{m+1}\}
  \over
  \mathcal H_m\cap\mathscr P_m}.}                           \tag{14}
\]

In addition require the flagged radial and successor inclusions

\[
 \widehat T_m\mathscr P_m\subseteq\mathscr P_{m+1},
 \qquad
 \widehat X_m\mathscr P_m\subseteq\mathscr P_{m+1}.         \tag{15}
\]

The first inclusion makes the denominator of (14) a subspace of its
numerator.  If (15) holds and `HCol_m=0`, then membership of
`xi_(m,d)` in its prescribed prefix implies membership of
`xi_(m,d+1)` in its prescribed prefix: apply `X`, use (12), and cancel
`T` by (14).  Beginning with the last cell covered by (5), induction gives
every retained high-deficit cell.  Therefore the finite horizontal
saturation target is

\[
 \boxed{\mathrm{HS}:\quad
 (15)\text{ and }\operatorname{HCol}_m=0
 \text{ for }0\le m<s.}                                    \tag{16}
\]

This is one finite kernel/colon test per old layer, not a separate Schur
border conjecture for every `d`.  In a matrix chart, (14) is computed by
the kernel of the block consisting of `T H_m` followed by projection to
`Q_(m+1)/mathscr P_(m+1)`; equality of that kernel with
`H_m cap mathscr P_m` is the exact rank criterion.

There is a top-wall qualification.  For `m=s-1`, applying `T` to a high
old deficit reaches the current radial layer at a deficit larger than the
retained current strip.  Thus (14) must be formed in a finite **virtual
current buffer** containing precisely those target deficits.  If `h_m` is
the largest retained old deficit, deficits through `h_m+1` suffice.  One
must then prove that restriction from this virtual buffer to the honest
current strip is exact on the tagged prefix.  Omitting this buffer makes
the last colon undefined; adjoining it without the restriction-exactness
check can introduce spurious cancellations.

Hence HS is finite, but it is not automatic from C2 and it is not merely a
support-cone statement.  It is the bounded, pointed version of the OSSL
radial-saturation condition.

## 5. Dependency graph

The strict logical dependencies are

```text
proved normalized cyclic cone -----> formal root word / c_s count
              |                                  |
              |                                  +--> pointed JNB
              |                                       + current extension
              |                                                |
              |                                                v
              |                                      RCI upper bound
              |
C2 --+--> [ITL + PC + COM = SC] --> current root leakage (CRL)
     |                 |                         |
     |                 |                         +-- EX_cur --> current no-growth
     |                 |
     |                 +--> successor cone through d<=2m+2
     |                                      |
     |                                      +-- flagged HCol/HS
     |                                                    |
     +----------------------------------------------------+
                                                          v
                                               full root absorption
                                                          |
                                                   EX_all |
                                                          v
                                                   RCI containment
```

There is no arrow from containment to the upper bound, and no arrow from
C2 or full root absorption to pointed JNB.  Equality in RCI needs both
containment and the independent upper-bound/current-extension branch.

## 6. Audit conclusion

Assuming the all-order deficit-two coloop would be a meaningful advance:
it kills the first honest torsion-root leakage at every level.  Combined
with quotient-compatible successors, it kills the complete current root
channel.  It would not by itself prove current no-growth, containment, the
RCI upper bound, or pointed JNB.

The old positive-`w` remainder can be compressed to the finite flagged
colon conditions (14)--(16), plus one finite virtual-current buffer at the
top old layer.  The still independent tasks are:

1. prove ITL/pointed successor compatibility;
2. prove the bounded flagged colons and virtual-buffer exactness;
3. prove exhaustive comparison for containment/current no-growth;
4. prove the nonzero and zero-jump parts of pointed JNB for the upper bound.
