# Terminal projection splits by level, but the common image has a rank-two high tail

The projection of the base terminal packet to low degrees can be studied
one level at a time.  Each level reaches the full low-degree space on the
final two radial fibres.  A support audit shows, however, that this does
not by itself prove a common image: level `v=1` has an unavoidable
two-dimensional high tail.

Put

\[
 \mathcal E_s=
 \{(Q,d):Q=B-2,B-1,\ 2\le d\le4s-1\}.              \tag{1}
\]

Then

\[
                         \dim\mathcal E_s=8s-4.      \tag{2}
\]

For `v=0,1`, let `T_v(w)` be the image on (1) of level-`v` source columns
in the final `w` source positions whose complete output vanishes on every
row `Q<B-2`.

## 1. Closed profiles

The exact profile found by the actual coefficient matrix is

\[
 \Delta\dim T_0=
 (2s,2s,1,1,(1,2,1)^{s-2},1,1).                   \tag{3}
\]

There are `3s` increments, and their sum is

\[
 2s+2s+1+1+4(s-2)+1+1=8s-4.                       \tag{4}
\]

Consequently

\[
                         T_0(3s)=\mathcal E_s.       \tag{5}
\]

The first Hermite level has exactly one source-delay:

\[
 \dim T_1(w+1)=\dim T_0(w),\qquad0\le w\le3s,       \tag{6}
\]

and hence

\[
                         T_1(3s+1)=\mathcal E_s.     \tag{7}
\]

Equations (3), (6) hold modulo `1000003` for `s=2,3,4`; full terminal
surjectivity (5), (7) was independently checked through `s=5`.

## 2. Why projection surjectivity is not yet the common packet

Equations (5), (7) concern only projection to (1).  The actual target also
contains terminal rows with `d>4s-1`.  If those rows are imposed as zero,
the exact ranks are

\[
 \operatorname{rank}T_0^{\rm supp}=8s-4,
 \qquad
 \operatorname{rank}T_1^{\rm supp}=8s-6.            \tag{8}
\]

Thus the rational level has a fully supported copy of `\mathcal E_s`, but
the first Hermite level is short by exactly two directions.  Projective
surjectivity cannot be used to infer
`\mathcal E_s subset im(V_0) intersection im(V_1)`.

The actual common terminal space computed from the full relation has the
same sharp decomposition:

\[
 \dim W_{\rm term}=8s-4,
 \quad \operatorname{rank}(\text{high tail})=2,
 \quad \dim\ker(\text{high tail})=8s-6.              \tag{9}
\]

This holds exactly over `Q` for `s=2,3,4,5`.  Hence the correct remaining
theorem is fixed-size:

1. construct the `8s-6` high-tail-free common directions from the two
   single-level Ferrers flags;
2. prove one rank-two boundary matching for the unavoidable high tail.

This is smaller than the `8s-4` simultaneous determinant, but it is not
zero work.  Notes 1257--1260 describe the required rank-two boundary block.

## 3. Proof interfaces

The rational profile (3) is an explicit two-sided Pad\'e/Ferrers profile.
Its first two increments are the two terminal spine fibres; the four end
units are boundary flags; each of the `s-2` interior arms contributes the
unimodular packet `(1,2,1)`.  Note 1210 already proves nonvanishing of every
two-sided rational Ferrers block.  What remains is to match its closed row
and column intervals with the tail order in (3).

For (6), use

\[
 g_{a,r,1}=(e^{tw^2}-1)g_{a,r,0}.                  \tag{9}
\]

The leading term `tw^2` delays the radial source by one.  On the final two
radial fibres all higher terms form a unitriangular correction, so the
boundary controllability rank is unchanged.  The two low spine types
present at `v=1` supply the shifted deficit endpoints.  The needed proof is
therefore a finite two-fibre triangular identity, not a growing
determinant.

The interval identification for (3) and the triangular suspension identity
for (6) prove the projected profiles.  Completion of the base terminal
injection still requires the rank-two boundary matching in (9).

## 4. Verification

```text
python tools/check-levelwise-terminal-surjectivity-modp.py 2 3 4
```

The checker uses the actual Hermite coefficient matrix, imposes all low-row
vanishing equations, and computes the terminal rank for every tail width.
