# The finite source cap breaks the split cap homotopy

## 1. Audit result

The three generating-function ratios in Note 1121 are correct in the
untruncated series ring.  They do **not** define the claimed split row on
the finite honest source fan.  The first counterexample occurs already on
page `s=1`.

Put

\[
 D=2s+1,\qquad B=s^2+3s+1
\]

and let

\[
 \mathcal T_D={(a,r,v):0\le r\le a, a+r+2v\le D\}.        \tag{1}
\]

The actual source labels are

\[
 \mathcal F_{B,D}={(u,a,r,v):0\le u<B, (a,r,v)\in\mathcal T_D\}. \tag{2}
\]

For a nonterminal cap `a+r+2v<D`, the three proposed targets are

\[
\begin{aligned}
 S(u,a,r,v)&=(u+1,a+1,r,v),\\
 R(u,a,r,v)&=(u,a,r+1,v),\\
 H(u,a,r,v)&=(u,a-1,r,v+1).                   \tag{3}
\end{aligned}
\]

Their exact availability conditions are

\[
\boxed{
\begin{array}{c|c}
S&u<B-1,\\
R&r<a,\\
H&r<a.
\end{array}}                                  \tag{4}
\]

The cap inequality is understood in every line.  In particular, the `H`
condition is not merely `a>=1`: its target must satisfy
`r<=a-1`, hence `r<a`.

## 2. First counterexamples

For `s=1`, one has `D=3,B=5`.  The legal nonterminal source

\[
 (u,a,r,v)=(4,0,0,0)                           \tag{5}
\]

has no legal target:

\[
 S=(5,1,0,0),\quad R=(4,0,1,0),\quad
 H=(4,-1,0,1).                                 \tag{6}
\]

The first target crosses the source wall and the other two leave the honest
type fan.  The type `(0,0,0)` is present in the actual decreasing-`a`
saturated chart, so (5) is not an artefact of retaining redundant honest
columns.

The statement that `H` is available whenever `a>=1` also fails on the same
page.  From `(u,1,1,0)` it would target `(u,0,1,1)`, which violates
`r<=a`.

More generally, the nonterminal labels with no outgoing cap arrow are

\[
 \boxed{(B-1,a,a,v),\qquad a+v\le s.}          \tag{7}
\]

There are `(s+1)(s+2)/2` such labels on page `s`.

## 3. Correct normalized boundary quotient

At `u=B-1` the `S` channel is absent.  Before restoring the common factor
`x=tw`, retain only the normalized unit `R/H` arrows.

A target `(a,r,v)` has an `R` preimage exactly when `r>=1`:

\[
 (a,r-1,v)\xrightarrow R(a,r,v).              \tag{8}
\]

It has an `H` preimage exactly when `v>=1`:

\[
 (a+1,r,v-1)\xrightarrow H(a,r,v).            \tag{9}
\]

Both sources in (8)--(9) are honest whenever the target is honest.  Since
the normalized multipliers `U_R,U_H` are units, the normalized endpoint
cokernel has the exact basis

\[
 \boxed{
 \operatorname {coker}\bar d_\partial
 \cong\bigoplus_{a=0}^{D}\mathcal A,e_{(a,0,0)}.}           \tag{10}
\]

Thus the normalized cokernel is the pure-`a` axis, not the pure Hermite
spine.  Targets with both `r>=1` and `v>=1` have one `R/H` Koszul syzygy;
these overlaps form the normalized kernel packet of the binary first map.
This is `ker d_1`, not homology of the complete incoming simplex: after
the degree-two Koszul relations are included, `im d_2=ker d_1` targetwise,
so the packet contributes no `H_1`.  See Note 1126.

If the adjacent-cap map is taken only between positive cap degrees, omit
the cap-zero basis element in (10), leaving `1<=a<=D`.

Equation (10) is the quotient of the **terminal `u` fiber by its outgoing
`R/H` cap arrows**.  It is not the cokernel of the full global arrow graph:
an `S` arrow starting at `u=B-2` can still enter the terminal fiber.  Those
incoming arrows must be included when coupling consecutive source
positions.  The role of (10) is to classify the quotient on which the
missing outgoing `S` edge can leave a residue.

## 4. Restoring the common shift creates endpoint torsion

The actual boundary map is

\[
 d_\partial=x\bar d_\partial.                 \tag{11}
\]

On a finite source truncation, multiplication by `x` is not injective.  In
the Newton source coordinate its `T` part is

\[
 t=\log(1+T)=T-{T^2\over2}+\cdots,             \tag{12}
\]

and on `Q[T]/(T^B)` it has rank `B-1` with

\[
 \ker(t)=\mathbb Q T^{B-1}.                   \tag{13}
\]

Consequently the formula in Note 1121

\[
 h_x(xF)=F                                     \tag{14}
\]

is not well-defined: `F=0` and `F=T^(B-1)` represent the same element
`xF=0` but give different proposed outputs.

Choosing a canonical division on the image repairs a right inverse only
after discarding the terminal coefficient.  It leaves precisely the
endpoint kernel (13).  Coordinatewise, the actual endpoint-fiber cokernel,
before coupling the incoming `S` arrows from `u=B-2`, has the form

\[
 \boxed{
 \operatorname {coker}d_\partial
 \cong
 \bigoplus_{a=0}^{D}\mathcal A,e_{(a,0,0)}
 \oplus
 \bigoplus_{(a,r,v)\notin\{(a,0,0)}}
       (\mathcal A/x\mathcal A)e_{(a,r,v)},}    \tag{15}
\]

for the direct honest-type boundary module.  Further saturated-chart
relations may reduce (15), but such a reduction is an additional theorem;
it is not supplied by the unit row in the untruncated ring.

## 5. Why the row cutoff does not remove the defect

Note 1122 checks that the restored row labels satisfy `q<J,d<d0`.  This is
a row-index statement.  It does not check the independent source-column
bound `u<B`.

Indeed

\[
 B-1<J=B+s,                                    \tag{16}
\]

so the Newton Toeplitz suffix contains rows with `q>=B-1` that can see the
terminal source node `u=B-1`.  The missing edge is the finite-window
residue

\[
 (1-P_B)S_\infty P_B:quad
 e_{B-1,a,r,v}\longmapsto e_{B,a+1,r,v},       \tag{17}
\]

where `P_B` is source truncation.  Its transpose is supported on the
terminal source functional.  This is exactly the type of endpoint tail
isolated by the window-commutator/JNB analysis.

Thus admissibility of every `(q,d)` along the row path does not imply that
the column homotopy commutes with finite source truncation.

## 6. Consequence for containment

The infinite-column identity and its normalized unit-row contraction remain
valid away from the source endpoint.  After finite truncation one obtains
the same identity **plus the boundary operator** (17) and the `x`-torsion
in (13)--(15).

Transposing the uncorrected infinite identity therefore does not prove

\[
 C_s\subseteq\operatorname {row}(E_s).          \tag{18}
\]

To recover (18), one must additionally prove that the transpose endpoint
residue is absorbed by the intermediate row space.  In the existing proof
ledger this is a pointed window-commutator/JNB or relative Schur-tail
statement.  It is the same finite-wall issue that the local unit homotopy
was meant to bypass.

The finite computations through small pages may still support containment;
the audit disproves the proposed all-page proof, not necessarily the
containment statement itself.

## 7. Verification

Run

```text
python tools/check-finite-cap-homotopy-boundaries.py 1 2 3 4 5 6 7 8
```

The checker enumerates the actual honest fan, verifies (4), finds (5)--(7),
checks that `(0,0,0)` survives in the saturated chart, proves the quotient
basis (10) by exact target-preimage enumeration, records the `R/H` syzygy
overlaps, and verifies the rank and terminal kernel of (12).
