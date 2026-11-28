# HNF-to-relative-mark attachment and k=2 owner audit

Date: 2026-11-28

## 0. Verdict

There is an exact finite based chain map from the old order-two HNF edge

```text
C_H: Z^22 --X_9--> Z^22
```

to the unit-step relative node-adjunction cone

```text
C_O: Z^3 --B(1)--> Z^3.
```

It sends the named old mark `e_11` to the named orbit class `9[Z]`.  Thus
the previously missing finite map `f` can be emitted without choosing an
isomorphism after Smith normalization.

Write

```text
v=9 Q e_Z=(-27,2916,1908)^t,
y=(2,3,-1)^t,
r=e_11^t.
```

The exact old HNF relation row is `r X_9=2r`, while the orbit certificate is
`B(1)y=2v`.  Therefore

```text
f_0=v r,                 f_1=y r,
B(1) f_1=f_0 X_9,        f_0 e_11=v.                 (0.1)
```

The image of `v` in `coker B(1)` has exact order two.  Equation (0.1) is a
literal based chain square, but it is presentation-adapted rather than a
natural coefficient map.  In monomial coordinates the old marked vector is

```text
(Z^11+3Z^13+90Z^15+534Z^17+4405Z^19+10263Z^21)/16. (0.2)
```

Consequently its natural projection to the toy coefficient lattice
`Z<1,Z,Z^2,W,ZW,Z^2W>` is zero, whereas (0.1) sends it to a nonzero class.
So (0.1) closes the finite MOHP HNF comparison map, but does not manufacture
a functorial HNF-to-Roy source-label dictionary.

The two `k=2` labels have a different answer.  The current asymptotic Roy
halo already controls

```text
ev_m(L^k P_N),   0<=m<=M_N, 0<=k<=K_N,
K_N=N^(32/25+o(1)), M_N=N^(33/50+o(1)).             (0.3)
```

Hence `(m,k)=(0,2),(1,2)` are genuine small values of the same selected
`P_N` for all sufficiently large `N`; no new theta supplier is needed for
these two fixed jets.  This does not make them small for the fixed toy
`P_*`: that polynomial was chosen by the finite coordinate-prime example,
not by the existential Roy selection theorem.  Moreover the finite edge is
at the arithmetic specialization `U=1`, while the flow-compatible analytic
orbit has translation `U=log 2`.  Thus the finite toy and the analytic
selected object still have different object keys.

```text
OLD_HNF_TO_RELATIVE_ORBIT_BASED_CHAIN_MAP: CONSTRUCTED
OLD_HNF_MARK_IMAGE: 9*[Z]
OLD_HNF_MARK_IMAGE_ORDER: 2
OLD_HNF_TO_TOY_COEFFICIENT_NATURAL_TRUNCATION: ZERO
FUNCTORIAL_HNF_TO_ROY_LABEL_DICTIONARY: NOT_CONSTRUCTED
K2_FIXED_LABELS_INSIDE_ASYMPTOTIC_ROY_HALO: TRUE
K2_SAME_SELECTED_PN_SMALLNESS: TRUE
K2_FIXED_TOY_PSTAR_SMALLNESS_FROM_ROY: FALSE
UNIT_STEP_FINITE_FIBER_EQUALS_FLOW_COMPATIBLE_ANALYTIC_FIBER: FALSE
UNIFORM_RELATIVE_NODE_EDGE_FOR_SELECTED_PN: OPEN
SCHANUEL_PROVED: FALSE
```

## 1. Exact HNF chain map

For the old source tuple `(q,T,B,p)=(9,22,6,2)`, the HNF presentation
checker gives

```text
e_11^t X_9=2e_11^t.                                  (1.1)
```

For the relative orbit edge, its labelled boundary certificate gives

```text
B(1)(2,3,-1)^t=2(-27,2916,1908)^t,                  (1.2)
(-27,2916,1908)^t=9Qe_Z.
```

Taking outer products of (1.1)--(1.2) proves (0.1).  Since
`B(1)^(-1)v` has denominator two, `v` is not a boundary but `2v` is.  The
map on degree-zero homology is therefore nonzero and carries the declared
order-two HNF mark to the declared order-two orbit mark.

This map is stronger than an abstract `Z/2 -> Z/2` identification: both
matrices are written in the previously emitted bases and the chain equation
is integral.  It is nevertheless rank one and uses the singled-out HNF row
`e_11^t`; changing HNF bases does not preserve its formula.

## 2. Why this is not a coefficient-label dictionary

Let `(d,H)` be the old upper HNF lattice with coefficient realization
`H^t/d`.  The coefficient vector represented by `e_11` is row 11 of `H`
divided by `d=16`, which is exactly (0.2).  It has no coefficient below
degree 11 and has no `W` coordinate because the old edge is univariate.

The only direct degree-respecting map into the finite toy orbit lattice is
low-degree truncation followed by inclusion in the `W^0` block.  It kills
(0.2).  Evaluation, differentiation, or a chosen high-to-low functional can
send it to `9Z`, but each requires additional labels and compatibility with
both differentials; none is emitted by the old HNF construction.  The
rank-one square (0.1) should therefore be used as the finite MOHP map `f`,
not advertised as a natural Roy production dictionary.

## 3. What the Roy theorem owns at k=2

The full Roy analytic halo and the later raw-rectangle audit use the same
selected polynomial `P_N` and the invariant derivation

```text
L=partial_Z+W partial_W.
```

Their declared cutoffs satisfy `K_N -> infinity` and `M_N -> infinity`.
Thus the two rows

```text
ev_0(L^2P_N),       ev_1(L^2P_N)                    (3.1)
```

are already among the controlled rows for large `N`.  Divided-jet
normalization costs only `log(2!)`, and the forward orbit-row height bound is
subcritical.  In this narrow sense the earlier status
`K2_ROY_ANALYTIC_OWNER: MISSING` was too strong: it is missing only on the
fixed `P_*` object key and on the finite `U=1` fiber, not from the general
Roy halo.

The distinction cannot be removed by saying that `P_*` is an example of a
polynomial of the allowed bidegree.  Roy's theorem asserts existence of a
short selected `P_N` in an `N`-dependent convex body.  It does not assert
that every prescribed polynomial, or this fixed six-coefficient polynomial,
has exponentially small values (3.1).

There is also a node-step mismatch.  The actual analytic points are
`(log 3+m log 2,3*2^m)`, so the scale-translation operator compatible with
the flow uses additive step `log 2`.  The finite Smith calculation used
`U=1`.  Rescaling `Z` by `log 2` would introduce transcendental coefficients
and is not an integral change of lattice.  Therefore the analytic ownership
of (3.1) does not by itself attach to the finite Smith class `9[Z]`.

## 4. Uniform selected-polynomial interface

A scalable replacement for the toy must be parameterized by the actual Roy
output rather than by `P_*`.  The required interface is:

```text
SelectedRelativeNodeEdge(N):
  input:
    P_N                 actual Roy-selected integral polynomial;
    Lambda_N            its declared bidegree coefficient lattice;
    q_(m,k)=S_U^m L^kP_N with the same source labels as the Roy halo;

  algebraic edge:
    R_(<=r,N)           raw lattice generated by declared node/jet labels;
    Sat_(<=r,N)         saturation in Lambda_N over the common base;
    C_(O,N)             quotient cone for r-1 -> r;
    e_(O,N), chi_(O,N)  nonzero labelled torsion mark and character;

  HNF comparison:
    X_(H,N), e_(H,N), r_(H,N) with r_(H,N)X_(H,N)=d_N r_(H,N);
    y_N,v_N             d_(O,N)y_N=d_N v_N;
    f_1=y_N r_(H,N),    f_0=v_N r_(H,N);

  Roy comparison:
    g                   canonical projection on the identical (m,k) labels;
    analytic_owner      smallness and metric for those rows of the same P_N;

  compatibility:
    chi_(O,N)(v_N)!=0,  f and g use one object key;
    finite and infinite fibers are joined by an explicitly costed
                         comparison, not by U=1 <-> log 2 substitution.
```

The rank-one formula in this audit gives a reusable construction principle
for `f`: a relation row of content `d_N` and an orbit boundary certificate
with the same multiplier automatically produce a chain map.  What remains
open is a theorem that the actual selected `P_N` yields a nonzero marked
relative edge, together with a legitimate finite/infinite comparison for
the translation parameter.

## 5. Reproduction

Run

```powershell
python computations/check_t4_hnf_relative_mark_attachment_and_k2_owner.py
```

The checker uses matrices of size at most `27 x 27`.  It verifies the exact
outer-product chain equation, strict marked image, exact order two, the
monomial realization (0.2), vanishing of natural low-degree truncation, and
the report status contract.
