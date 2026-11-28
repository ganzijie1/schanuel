# Feishu rev24: p-adic tools versus SinglePrimeWeightedHaloBridge

Date: 2026-11-28

Source: Feishu `XIyxd9hcPoYqpBxPBfYcEELdnIg`, revision `24`, re-read from
the document API on this date.

## 0. Verdict

None of the revision-24 p-adic families currently supplies the actual cross
Gram or projected Schur complement required by
`SinglePrimeWeightedHaloBridge`.

This is not merely a missing estimate.  Even after granting a literal
integral realization carrying Frobenius, Nygaard filtration,
`(phi,Gamma)`-structure and a perfectoid/condensed presentation, the same
local object admits arbitrarily different positive Archimedean Grams.  Its
halo Schur determinant can be scaled arbitrarily; even with identical
marginal Grams, total determinant and halo Schur complement, the graph
pullback can differ by an arbitrary factor `K^m`.

The p-adic tools can still be constructive on the finite side: if a genuine
geometric realization is built, prismatic/BKF/Nygaard or `(phi,Gamma)`
methods may compute or bound the selected-prime Smith polygon and local
torsion.  They cannot produce the missing real cross block without an
additional polarized global/Betti realization.

```text
PRISMATIC/NYGAARD CONTROLS LITERAL p-SMITH DATA:       CONDITIONAL ON REALIZATION
p-ADIC HODGE PRODUCES ACTUAL REAL CROSS GRAM:          NO
(phi,Gamma) PRODUCES ACTUAL REAL PROJECTED SCHUR:      NO
PERFECTOID/TILTING PRODUCES ARCHIMEDEAN POLARIZATION:  NO
CONDENSED COMPLETION FORCES LOCAL--REAL METRIC LINK:   NO
STRICT SAME-p-DATA / ARBITRARY-GRAM COUNTERMODEL:      PROVED
MINIMAL REPAIR:                                       POLARIZED GLOBAL REALIZATION
SINGLEPRIME_WEIGHTED_HALO_BRIDGE:                      OPEN
```

## 1. Exact interface being requested

For the enlarged endpoint write the weighted-T2 based map as

```text
S=[S_0 S_H].
```

If `G_infinity` is the actual weighted-T2 positive Gram, the required cross
block and halo quotient are

```text
C_infinity=S_0^t G_infinity S_H,
Q_H,infinity
 =S_H^t G_infinity S_H
  -C_infinity^t(S_0^tG_infinity S_0)^(-1)C_infinity. (1.1)
```

Equivalently, `Q_H,infinity` is the Gram of `(I-P_0)S_H`, where `P_0` is
the `G_infinity`-orthogonal projector onto `im S_0`.  A useful supplier must
therefore emit the same based maps `S_0,S_H`, the real positive form, and a
quantitative canonical-correlation bound.  A local length, slope polygon or
exactness statement is not an object of the type appearing in (1.1).

## 2. Constructive assessment of revision 24

### Integral p-adic Hodge, prismatic and Nygaard

For a suitable p-adic formal geometric input, these theories construct
integral complexes with Frobenius and filtrations and compare their
crystalline, de Rham and etale specializations.  This makes them plausible
owners of the finite invariant

```text
v_p(Delta(J_rel)), Smith slopes, Nygaard/Frobenius widths. (2.1)
```

The constructive target remains `LiteralRoyBKFModification`: its integral
specialization must be the literal labelled high-precision halo matrix, not
only an isogenous rational complex.  No such formal scheme, prism or BKF
module is currently attached to the exponential-polynomial packet.

Even if it were attached, its pairings take values in p-adic period rings or
p-adic coefficient fields.  They do not define the positive real form in
(1.1).  Nygaard divisibility can constrain local elementary divisors; it
does not constrain an independently variable Archimedean cross angle.

### `(phi,Gamma)`-modules

A `(phi,Gamma)`-module can encode a local p-adic Galois representation and
its local cohomology.  A literal realization could therefore type the
single-prime halo as a local extension/Herr complex and perhaps bound its
local denominator.  The current packet has no Galois representation whose
localization differential is the halo map.  More decisively, an isomorphism
class over a Robba/period ring contains no positive real polarization or
Betti comparison identifying `C_infinity`.

### Perfectoid spaces and tilting

Perfectoidization and tilting transport non-Archimedean spaces, finite
etale data and period sheaves across characteristic.  They could simplify
an infinite-level p-adic realization after one exists.  They neither create
a complex embedding nor choose a positive Hermitian form on the rational
halo plane.  Almost isomorphism is especially unsuitable for the literal
Smith owner because it may discard the torsion being counted.

### Condensed/solid mathematics

Condensed and solid categories can place real and p-adic topological modules
in one exact categorical language.  This improves tensor products,
completion and descent.  It does not add a morphism relating an independently
specified real metric to a p-adic filtered module.  On the present finite
free matrix, condensedification preserves the algebraic map and its local
Fitting/Smith data; the missing cross Gram remains extra input.

These conclusions match the scope of the primary constructions:
[prismatic cohomology](https://arxiv.org/abs/1905.08229),
[integral p-adic Hodge theory](https://arxiv.org/abs/1602.03148),
[relative `(phi,Gamma)`-modules](https://arxiv.org/abs/1301.0795),
[perfectoid spaces](https://archive.numdam.org/articles/10.1007/s10240-012-0042-x/),
and [condensed mathematics](https://people.mpim-bonn.mpg.de/scholze/Condensed.pdf).

## 3. Strict local-data no-go

Fix any prime `p`, integers `R,m>=1`, and the primitive relative graph

```text
J=[R I_m; I_m].                                      (3.1)
```

On `Z_p^(2m)` fix arbitrarily:

```text
Frobenius Phi=diag(p^a I_m,p^b I_m),
Gamma=I,
a coordinate Nygaard filtration,
the same p-adic lattice, labels and differential J.  (3.2)
```

Thus every p-adic Hodge, prismatic, Nygaard, `(phi,Gamma)`, perfectoid and
condensed invariant available from this declared local object is fixed.

At the real place choose, for rational `0<t<1`,

```text
G_+(t)=[R^(-2)I   tR^(-1)I; tR^(-1)I  I],
G_-(t)=[R^(-2)I  -tR^(-1)I;-tR^(-1)I  I].           (3.3)
```

Both are positive.  They have the same old and halo marginals, the same
total determinant, and the same projected halo Schur complement:

```text
Q_H,+ =Q_H,-=(1-t^2)I.                              (3.4)
```

Nevertheless

```text
J^tG_+J=2(1+t)I,
J^tG_-J=2(1-t)I.                                    (3.5)
```

For `t=(K^2-1)/(K^2+1)`, the graph covolume ratio is `K^m`.  It is
arbitrarily large while (3.1)--(3.2) and all local invariants are unchanged.

An even simpler family

```text
G(c)=diag(R^(-2)I,c^2I),       c>0                  (3.6)
```

has `Q_H=c^2I`.  Hence the local data do not bound the real halo Schur
determinant in either direction.

This independence is intrinsic to a single-prime construction.  There is no
continuous unital comparison `Q_p -> R` extending the rational embedding:
`p^n` tends to zero p-adically while its real image does not.  Period-ring
comparison maps stay within p-adic realizations and cannot supply such a
real metric comparison.

## 4. Minimal additional structure

The smallest constructive repair is:

```text
PolarizedGlobalWeightedHaloRealization:
  1. a common global Q-complex and integral labelled lattice;
  2. a p-adic realization identified integrally with the literal
     SinglePrimeWeightedHaloBridge, including its Smith factors;
  3. a Betti/de Rham realization at the chosen complex embedding;
  4. a polarization whose induced positive form is the actual weighted-T2
     G_infinity, not an independently chosen metric;
  5. comparison maps carrying the same based S_0,S_H and labels to both
     realizations;
  6. a height/period theorem bounding det Q_H,infinity and the graph
     canonical correlations on that same determinant line.
```

With this package, prismatic/Nygaard or `(phi,Gamma)` methods could control
the finite `p`-part, while the polarized Betti/Hodge realization controls
(1.1), and an Arakelov product formula combines them.  Revision 24 lists
languages capable of expressing pieces of this package, but constructs none
of the six clauses for the Roy halo.

## 5. Reproduction

Run:

```powershell
python computations/check_aag_feishu_rev24_singleprime_weighted_halo_padic_gram.py
```

The checker fixes one p-adic Frobenius/Nygaard/label record and verifies
exactly that the real projected Schur can be scaled arbitrarily and that
equal local/marginal/Schur data permit arbitrary graph-covolume ratios.
