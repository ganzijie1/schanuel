# Top-face label closure is not row-image closure

Status: the old label region is closed under the `x` shift after the
boundary projection, apart from an explicit top face.  Before that
projection there is also one lower-corner defect.  A shell-graded top face
lies in the coordinate window pivoted by the cumulative triangular block.
These support statements do not prove that the actual top spill belongs to
the old-plus-triangular row image.  A three-coordinate counterexample shows
that identical pivot labels are insufficient.  The remaining finite-wall
closure lemma must be stated as a Schur-quotient rank identity.

## 1. The old label region

Put

\[
 B=s^2+3s+1,\qquad J=B+s,\qquad D=2s+1,
 \qquad R=2(s+1)^2.
\]

Let `e_(q,d)` denote a coefficient-row label and define

\[
 \mathcal O=
 \{(q,d):0\le q<B,\ 0\le d<R\}
 \cup
 \{(q,d):B\le q<J,\ 2\le d<R\}.              \tag{1}
\]

On labels, multiplication by `x=tw` is the shift

\[
 X e_{q,d}=e_{q+1,d+1}.                        \tag{2}
\]

The elementary closure statement has one exception which must not be
suppressed:

\[
 X\mathcal O\setminus\mathcal O
 \subset
 \{(B,1)\}\cup\{(J,d):d\ge3\}\cup\{d\ge R\}. \tag{3}
\]

Indeed, the lower rectangle is carried to itself until `q=B-1`.  At that
slice, every `d>=1` enters the old boundary region, while

\[
 \boxed{(B-1,0)\longmapsto(B,1)}               \tag{4}
\]

is missing from (1).  Inside the old boundary strip, all slices before
`q=J-1` remain old, and `q=J-1` maps to the current top face.  The last set
in (3) is killed by the fixed deficit truncation.

Let `pi_bd` discard positive-boundary deficits zero and one.  Then (4) is
zero and the advertised projected statement is correct:

\[
 \boxed{\pi_{\rm bd}(X\mathcal O)
 \subset\mathcal O+\mathcal F_J,\qquad
 \mathcal F_J=\operatorname {span}\{e_{J,d}:3\le d\le D\}.}    \tag{5}
\]

Thus “only the top face” is a theorem about the *projected label module*,
not the unprojected old region.

## 2. The full Pascal factor has two top-source slices

For `U_x=(1+x)^2=1+2x+x^2`, projection to the current line `q=J`
gives, for `3<=k<=D`,

\[
 [e_{J,k}]\,U_x v
 =2v_{J-1,k-1}+v_{J-2,k-2},                   \tag{6}
\]

with an absent coordinate interpreted as zero.  Hence the ungraded top
spill of the whole old coordinate region is all of
`span{e_(J,k):3<=k<=D}`.  It is not a one-dimensional face.

For `s>=2`, the `x^2` shift creates no additional lower-corner defect:
the slices `q=B-2,B-1` land at boundary deficits at least two.  For `s=1`,
`B+1=J`, so `q=B-1` already contributes directly to the current face and
must be treated as the known low-page exception.

## 3. What the triangular labels can absorb

The cumulative full-triangle space through shell `n` has the audited
top-face pivots

\[
 (J,3),(J,4),\ldots,(J,n+2),                  \tag{7}
\]

coming from `T_(i,0)=(J,i+2)`, `1<=i<=n`.  Therefore the following
label statement is valid:

> **Graded top-face label lemma.**  If the shell-`n` endpoint spill in
> (6) is supported only at `3<=k<=n+2`, then its coordinate support lies
> in the top-pivot window (7).

The hypothesis is essential.  Without the shell cutoff the image (6) has
dimension `D-2=2s-2`, whereas (7) through `n<=s` contains at most `s`
top labels.  Thus the assertion that `T_n` absorbs the top spill of an
*arbitrary* vector in the full old region is false already by dimension.
One must use the endpoint-column grading to prove the bound `k<=n+2`.

Even with this bound, the lemma is only about labels.  It says that the
candidate leading coordinates are available in the triangular block; it
does not say that the complete row vectors agree modulo old rows.

## 4. Minimal row-image counterexample

Let the source-coordinate space have ordered basis `(a,b,c)`.  Take

\[
 P=(1,0,0),\qquad T=(0,1,1),\qquad S=(0,1,0).  \tag{8}
\]

Here `P` is the old row, `T` is a triangular row, and `S` is a putative
top spill.  Both `T` and `S` have the same normalized pivot label `b`.
Thus every label-only test declares the top coordinate absorbed.  But

\[
 \operatorname {rank}\begin{pmatrix}P\\T\\S\end{pmatrix}=3,
 \qquad
 \operatorname {rank}\begin{pmatrix}P\\T\end{pmatrix}=2,      \tag{9}
\]

so

\[
 S\notin\operatorname {row}(P)+\operatorname {row}(T).         \tag{10}
\]

After quotienting the old row, `T` becomes `(1,1)` in coordinates `(b,c)`
while `S` becomes `(1,0)`.  The unrecorded tail `c` is precisely what a
pivot-label argument misses.

This is the smallest distinction between a label quotient and the actual
row-image Schur quotient.  It applies directly to the proposed top-face
closure: knowing (5)--(7) does not determine the tails produced by the
old-row elimination.

## 5. The auditable finite closure lemma

Let `P` be the actual old-row matrix, `E_T` the actual cumulative triangular
row matrix, and `S_x` the top-spill rows produced by the endpoint
`(1+x)^2` column change in the selected shell.  The needed statement is

\[
 \boxed{
 \operatorname {rank}\begin{pmatrix}P\\E_T\\S_x\end{pmatrix}
 =\operatorname {rank}\begin{pmatrix}P\\E_T\end{pmatrix}.}     \tag{11}
\]

Equivalently, if `Z` is any full-column matrix spanning the right kernel
of `P`, then

\[
 \boxed{\operatorname {row}(S_xZ)
 \subset\operatorname {row}(E_TZ).}            \tag{12}
\]

This is basis independent and directly checkable.  It is the appropriate
**finite closure lemma `FCL(s,n)`**.  The label result (7) predicts a
unitriangular pivot pattern for (12), but does not prove it.

After (12), the half rows `E_H` may be reduced modulo `E_TZ`.  To identify
the result with a reciprocal-factorial Ferrers minor, one must still exhibit
invertible/unitriangular matrices `L,R` and strictly increasing index sets
`(r_i),(c_j)` such that

\[
 L\,[E_HZ]_{/\operatorname {row}(E_TZ)}\,R
 =\left({1\over(r_i+c_j)!}\right)_{i,j}.       \tag{13}
\]

Note 1106 then proves this block nonzero.  Formula (13), not support
containment alone, is the exact remaining bridge.

## 6. What is proved and what is not

The following are now proved:

* projected label closure of the old region under `x`, with the complete
  corner and top-face defect list (3)--(5);
* the exact two-slice top-spill formula (6);
* label coverage by the triangular top pivots under an explicit shell
  support bound;
* failure of the implication from pivot coverage to actual row-image
  absorption.

Not yet proved are the shell support bound for every actual endpoint spill,
the Schur inclusion (12), and the factorial-kernel equivalence (13).
Claiming that `T_n` absorbs the top face before checking (12) would simply
restate `WI/AWT` in label language.

## 7. Verification

Run

```text
python tools/check-top-face-label-closure.py --max-s 8
```

The checker enumerates the defects in (3), verifies the projected closure
and top-spill formula (6), compares the ungraded top dimension with the
triangular pivot window, and verifies the rank counterexample (8)--(10).
