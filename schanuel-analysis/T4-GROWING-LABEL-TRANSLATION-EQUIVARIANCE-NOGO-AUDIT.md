# T4 growing-label translation-equivariance no-go audit

Date: 2026-11-28

## 0. Verdict

The actual coefficient-Toeplitz production formula has an exact translation
symmetry, but it is a symmetry of a **moving complete packet**:

```text
(s,m,k) -> (s+a,m,k),    (t,j,r) -> (t+a,j,r).       (0.1)
```

The evaluated conormal copies and the split four-face tensor factor inherit
this symmetry without denominators.  The displayed Spencer return is only
affinely equivariant: translating by `a` adds one returned edge of
coefficient `-ak`.

This does not produce the required growing labelled lift.  On every fixed
window the right halo contains a structural zero row
`(q+1,0,ordinary-jet 0)` and a nonzero ordinary-jet-one row.  Therefore any
two-jet matrix with a nonzero `jet 1 -> jet 0` entry fails to preserve the
rational production image when it is copied through all labels.  The actual
matrix has precisely such an entry:

```text
A_fin=[[-63798,69972],
       [     0, 3528]].                               (0.2)
```

The failure occurs before conormal or four-face totalization and hence cannot
be repaired there.  Omitting the current right halo makes each finite rank
test pass, but the omitted row becomes an interior row in the next window;
the resulting maps do not commute with adjacent-window inclusions.  Moreover,
literal labelwise repetition repeats the Smith owner once per label instead
of paying it once.

```text
MOVING-PACKET PRODUCTION TRANSLATION:                 EXACT
CONORMAL COPY / FOUR-FACE TENSOR TRANSLATION:         EXACT
SPENCER TRANSLATION:                                  AFFINE ONE-EDGE DEFECT
ARBITRARY REPEATED TWO-JET A_fin LIFT:                FALSE OVER Q
ADJACENT-WINDOW NATURAL INTERIOR REPAIR:              FALSE
ONCE-PAID SMITH OWNER UNDER LABELWISE REPETITION:      FALSE
MAXIMUM-ENTRY HEIGHT UNDER PURE TRANSLATION/COPY:      UNCHANGED
SCHANUEL PROVED:                                      FALSE
```

## 1. Exact covariance and its type

For a production row `(t,j,r)` and source `(s,m,k)`, put `u=t-s`.  The
literal entry is

```text
Phi((t,j,r),(s,m,k))
 =2^(mj) binom(r,u)m^u(k)_(r-u)j^(k-r+u),             (1.1)
```

with the usual support conditions `0<=u<=r` and `r-u<=k`.  Since (1.1)
depends on `s,t` only through `t-s`, for every `a>=0`,

```text
Phi((t+a,j,r),(s+a,m,k))=Phi((t,j,r),(s,m,k)).         (1.2)
```

Thus source and target shift embeddings intertwine `Phi` exactly.  This is
not an endomorphism of one fixed truncated window: both boundaries move.

Each production source label carries the same evaluated conormal complex
of ranks `1 <- 6 <- 4 <- 1`.  Consequently (1.2) tensors with the identity
on conormal roles.  The signed four-face differential is

```text
d_K tensor I + (-1)^i I tensor d_A,                  (1.3)
```

so it also commutes with the simultaneous shift.  Neither operation changes
entries, denominators or Smith factors.

The displayed Spencer component is different:

```text
d_S(s,m,k)=-sk (s-1,m,k-1).                          (1.4)
```

If `S_a` denotes translation of `s`, then

```text
(d_S S_a-S_a d_S)(s,m,k)
       =-ak (s+a-1,m,k-1).                           (1.5)
```

This is a bandwidth-one defect of height at most `aE`.  It is quantitatively
small in logarithmic height, but it proves that strict translation of the
complete production/Spencer generator is false.  A true translated chain
map would have to include (1.5) as a collar homotopy and verify its endpoint.

## 2. An all-`q` rational obstruction

Use the actual cutoffs `m=0,1`, `k=0,1,2`, colours `j=0,1`, ordinary jets
`r=0,1`, and multiplier degrees `0<=s<=q`.  The target includes
`0<=t<=q+1`.  Let

```text
lambda_q=e_(q+1,0,0)^t.                              (2.1)
```

For ordinary jet zero, the support rule forces `t=s`.  Hence

```text
lambda_q Phi_q=0.                                    (2.2)
```

For the source column `x_q=(q,1,0)`, the ordinary-jet-one row has `u=1` and

```text
Phi_q((q+1,0,1),x_q)=1.                              (2.3)
```

Let `J_A` apply the same two-jet matrix `A=(a_ij)` at each `(t,j)`.  Combining
(2.2)-(2.3) gives the exact curvature formula

```text
lambda_q J_A Phi_q(x_q)=a_01.                        (2.4)
```

Therefore

```text
J_A im_Q(Phi_q) subset im_Q(Phi_q)  ==>  a_01=0.     (2.5)
```

For (0.2), `a_01=69972`, so the proposed repeated lift fails for every
`q>=1`, already over `Q`.  This is a family, not a finite countercheck.  The
checker evaluates (2.4) for `q=1,...,8` only as regression evidence for the
displayed symbolic proof.

Because the conormal endpoint is `Phi_q` multiplied by a fixed conormal row,
and because four-face totalization is functorial only after a degree-zero
intertwiner exists, neither higher factor can annihilate this curvature.

## 3. Why deleting the halo is not a growing theorem

One can apply `A` only for `t<=q` and leave `t=q+1` fixed.  This avoids (2.4)
on one finite window.  Denote this finite map by `J_q^int`.  Under the
standard inclusion from window `q` to `q+1`, the shared pair at `t=q+1` is

```text
J_q^int|_(q+1,j)=I_2,
J_(q+1)^int|_(q+1,j)=A.                              (3.1)
```

Thus the inclusion square commutes only if `A=I_2` on that pair.  A collar
of any fixed width merely postpones the same discrepancy: every fixed
absolute label eventually crosses from the protected collar into the
interior.  This is why finite HNF membership after deleting the halo cannot
be promoted to the adjacent-window theorem.

The one positive placement in the earlier audit, at the absolute left label
`(0,0,0),(0,0,1)`, is not contradicted.  It remains fixed under every right
window enlargement.  What fails is the inference that translation lets one
copy that placement to **all** growing labels while retaining the same
window system.

## 4. Smith, height and window compatibility

Pure shifts are based injections with a unit maximal minor.  Copying a
matrix also leaves its maximum entry unchanged.  Hence the local coefficient
height ledger is favorable:

```text
H(shift)=1,
H(A tensor I_role tensor I_face)=H(A),
H(Spencer commutator)<=aE.                           (4.1)
```

The arithmetic determinant ledger is not favorable.  The actual matrix has

```text
SNF(A_fin)=diag(294,765576),
v_7(det A_fin)=5.                                    (4.2)
```

If it is copied at every `(t,j)` in the displayed window, there are
`2(q+2)` copies, so

```text
SNF(J_0)=direct-sum_(2(q+2)) SNF(A_fin),
v_7(det J_0)=10(q+2).                                (4.3)
```

The intended selected-prime owner has depth five in this packet, paid once;
(4.3) is a growing replicated owner.  Kronecker extension through relation
roles can cancel contractible role multiplicities in a determinant line,
but it cannot turn a degree-zero direct sum of distinct labelled owners into
one copy while retaining each literal endpoint block.  Such a compression
would require an additional labelled quotient theorem, which is absent.

We therefore have three independent compatibility results:

1. local maximum-entry height is bounded;
2. fixed-window rational image preservation fails for the actual `A_fin`;
3. even a hypothetical permitted block repetition has the wrong growing
   Smith multiplicity and the halo-deleted version is not window-natural.

## 5. Consequence for the required construction

Ordinary-jet translation can still be used as a local design tool, but not
as the missing theorem.  A viable construction must instead emit a sparse
label map which:

1. uses an absolute, window-stable set of production labels;
2. has zero pairing with every structural halo annihilator such as (2.1);
3. carries the whole Spencer commutator (1.5) by an explicit collar homotopy;
4. pays the selected-prime Smith depth once, rather than once per copied
   production cell; and
5. extends by the conormal/four-face identities with subcritical height.

The existing left-boundary small packet satisfies the first obstruction in
one rank-two case.  Translation alone supplies none of items 2-4 for the
growing family.  Consequently the arbitrary two-channel `A_fin` growing
label lift remains open; the literal labelwise-translation proposal is now
ruled out.

## 6. Reproduction

Run

```powershell
python computations/check_t4_growing_label_translation_equivariance.py
```

The checker validates the exact coefficient covariance, conormal and
four-face tensor covariance, the Spencer commutator, the all-window halo
witness for the actual `A_fin`, adjacent-window incompatibility of the
interior cutoff, and the repeated Smith ledger.
