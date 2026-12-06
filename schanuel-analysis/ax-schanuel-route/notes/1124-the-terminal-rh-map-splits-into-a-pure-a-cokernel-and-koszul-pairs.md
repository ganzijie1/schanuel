# The terminal `R/H` map splits into a pure-`a` cokernel and Koszul pairs

> **Status correction.**  Equations (8)--(10) correctly compute the
> cokernel and kernel of the displayed two-term map `d_RH`.  The kernel in
> (10) is not homology of the full cap/Koszul complex: its generators are
> images of the next Koszul differential.  After those second boundaries
> and the incoming `S` channel are included, the normalized endpoint cone
> has only one `H_0` root and no `H_1`; see Note 1126.  Consequently the
> two-arm interpretation in Sections 4--5 is historical motivation, not a
> proved homological derivation.

## 1. Correct orientation of the cap differential

At a fixed source-shift block, orient the adjacent-cap arrows from source
types to target types.  Suppressing their invertible series coefficients,
the two arrows which do not change `u` are

\[
 R:(a,r,v)\longmapsto(a,r+1,v),               \tag{1}
\]

\[
 H:(a,r,v)\longmapsto(a-1,r,v+1).             \tag{2}
\]

The source and target fans both obey

\[
 0\le r\le a,qquad a+r+2v\le D.              \tag{3}
\]

Let `F_R` and `F_H` be separate copies of the allowed source coordinates
and let `F_T` be the target coordinates one cap level higher.  The terminal
map is

\[
 d_{RH}:F_R\oplus F_H\longrightarrow F_T.     \tag{4}
\]

Its nonzero coefficients are the units `U_R,U_H` of Note 1121, so they do
not affect the following support calculation.

## 2. Exact target preimages

A target `(a,r,v)` has an `R` preimage exactly when `r>=1`, namely

\[
 (a,r-1,v).                                   \tag{5}
\]

It has an `H` preimage exactly when `v>=1`, namely

\[
 (a+1,r,v-1).                                 \tag{6}
\]

Both preimages automatically satisfy (3) whenever the target does.  Hence
the target coordinates split into four disjoint classes:

\[
\begin{array}{c|c|c}
(r,v)&\text{number of preimages}&\text{local behavior}\\ \hline
(0,0)&0&\text{cokernel axis},\\
(r>0,0)&1&\text{pivot},\\
(0,v>0)&1&\text{pivot},\\
(r>0,v>0)&2&\text{one Koszul relation}.
\end{array}                                   \tag{7}
\]

It follows immediately that

\[
 \boxed{\operatorname{coker}d_{RH}
 =\operatorname{span}\{e_{a,0,0}:0\le a\le D\}.} \tag{8}
\]

Thus the terminal cokernel is the pure-`a` axis.  It is not a pure-`v`
Hermite spine.

## 3. Exact kernel

For every target with `r>=1,v>=1`, let `e_R(a,r,v)` denote its `R` preimage
in `F_R` and `e_H(a,r,v)` its `H` preimage in `F_H`.  Then

\[
 \kappa_{a,r,v}
 =U_H e_R(a,r,v)-U_R e_H(a,r,v)               \tag{9}
\]

lies in the kernel of (4).  Since different target coordinates are
different direct summands of `F_T`, these relations are independent and
there can be no relation mixing two targets.  Therefore

\[
 \boxed{
 \ker d_{RH}
 =\bigoplus_{\substack{a+r+2v\le D\\r\ge1, v\ge1}}
 \mathbf Q[[t,w]]\,\kappa_{a,r,v}.}           \tag{10}
\]

Equations (8)--(10) are a complete local homology calculation.  No
Groebner assumption or finite rank experiment is involved.

## 4. A tempting two-arm interpretation (withdrawn)

At the level of the two-term map alone, the source-shift arrow is

\[
 S:(u,a,r,v)\longmapsto(u+1,a+1,r,v).         \tag{11}
\]

On the cokernel (8), it produces diagonal pure-`a` Pascal chains.  On the
kernel generators (10), it transports the `R/H` Koszul pairs.  This
suggested the following two-arm interpretation:

* a full arm from the terminal `S` action on the pure-`a` cokernel;
* a half arm from the `R/H` kernel packet.

This suggestion is false for the complete normalized complex.  The second
Koszul differential kills the packet (10), so it cannot supply a homology
arm.  Any actual two-arm pattern must be created only after imposing the
row mask and old-row Schur projection, not by local `R/H` homology.

This corrects the tempting but wrong identification of both arms directly
with the two entries of the local kernel row.

Solving the all-page rim inequalities gives the two candidate lengths at
odd-corner index `b>=1`:

\[
 s+3-3b\quad\text{and}\quad s+1-3b,           \tag{12}
\]

with `s` top cells on each arm.  Their sum over `b`, plus the two top
strings, is

\[
 2s+
 \sum_{b\ge1}(s+3-3b)_+
 +\sum_{b\ge1}(s+1-3b)_+=c_s.                 \tag{13}
\]

This is the asymmetric two-arm form of the symmetric Hilbert count in Note
1123.

## 5. Remaining global exactness

The local map (4) has no hidden homology: (8) and (10) list all of it.  The
RCI upper bound now asks only whether the `S` chains on these two modules
remain path components after imposing the finite source wall and the actual
Ferrers mask.

Precisely, one must prove:

> **Terminal `S`-path exactness.**  On the pure-`a` basis (8) and the Koszul
> basis (10), every allowed `S` transition has at most one predecessor and
> one successor; the unmatched endpoints are exactly the two arm sets of
> lengths (12), and no transition identifies an endpoint from (8) with an
> endpoint from (10).

If this directed-grid assertion holds, the incidence matrix of every
component is a path.  It has no positive homology and one endpoint class,
so the common-row endpoint symbol space has dimension at most (13).  This
would prove the old-intersection upper bound.  The current-strip comparison
requires the companion assertion that its new terminal packets do not close
one of these paths into an extra component.

Thus the upper-bound gap has been reduced from arbitrary row-space
intersection to a concrete finite `S`-path problem on the explicit bases
(8) and (10).
