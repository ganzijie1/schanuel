# T4 actual graph-conormal realization obstruction audit

Date: 2026-11-27

## 1. Verdict

The formal graph-conormal arrow

```text
d_graph=[M_f;I]: L_h -> J_h(ambient) direct-sum L_h
```

cannot be realized as a homology-preserving enlargement of the current
Schanuel/Roy relation endpoint while retaining the prescribed ambient
production-Hasse rows.  This is an invariant obstruction, not a missing
basis choice.  The graph complex has

```text
coker[M_f;I] isomorphic over Z to J_h(ambient),
```

whereas the actual relation complex has `coker(M_f)`.  Thus the identity
conormal component removes the relation quotient and its Smith data.  It is
not an acyclic `Cone(id)` attached to the old endpoint.

More generally, if an enlarged endpoint maps isomorphically on `H_0` back to
`coker(M_f)` and preserves the ambient inclusion, a cocycle restricting to a
row `e` would induce `[a] |-> e a` on `coker(M_f)`.  Well-definedness forces

```text
e M_f=0.                                                    (1.1)
```

The positive production-Hasse rows were introduced precisely when (1.1)
fails.  For `f=V-U^2` at `(3,9)`, `e_1 M_f=-6e_0`, so no returned face,
Rees shear, Koszul replacement, or derived equivalence preserving the old
endpoint can supply the desired correction.

There is one honest derived interpretation: retain the conormal module
`I/I^2`, hence work on a first infinitesimal thickening.  That is a new
endpoint with an extra conormal homology layer, not the existing relation
quotient.  It can become useful only after a new relative return theorem
accounts for that layer in the same Smith certificate, Roy-small family and
weighted Gram.

```text
ACTUAL_SAME_ENDPOINT_GRAPH_REALIZATION: IMPOSSIBLE
GRAPH_COKERNEL: AMBIENT_JET_LATTICE_NOT_RELATION_QUOTIENT
HOMOLOGY_PRESERVING_CORRECTION: IMPOSSIBLE_IF_E_MF_NONZERO
INTEGRALITY_AND_PREFIX_COMPATIBILITY_OF_GRAPH: PROVED
GRAPH_SHEAR_HEIGHT: SUBCRITICAL
CONORMAL_FIRST_THICKENING_ROUTE: CONDITIONAL_NEW_GATE
ROY_SMALLNESS_AND_WEIGHTED_GRAM: OPEN
GATE_I: OPEN
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not used, cited or mined.

## 2. Exact integral decomposition

Put `J=J_h(ambient)` and let `L=L_h` be the relation-multiplier jet lattice.
For the graph differential define

```text
p=[I,-M_f]:J direct-sum L -> J,       s=[I;0]:J -> J direct-sum L.
```

Then

```text
p d_graph=0,       p s=I,
[d_graph | s]=[M_f I; I 0] in GL_(rank J+rank L)(Z).         (2.1)
```

Consequently `ker(p)=im(d_graph)` integrally and

```text
coker(d_graph) = J.                                         (2.2)
```

The completed covector is simply

```text
(e,-eM_f)=e p.                                               (2.3)
```

Equation (2.3) explains both its exactness and the problem: it is an
arbitrary ambient functional pulled back from the new quotient `J`, not a
functional on the old quotient `J/im(M_f)`.

For the parabola at Hasse cutoff one,

```text
M_f=[0 0; -6 0].
```

The old map has nonzero Smith factor `6` and a free cokernel direction.  The
graph map has Smith factors `(1,1)` and cokernel `Z^2`.  Thus the graph
deletes the visible relation content already in the smallest prefix.  At
all higher prefixes the identity block makes every nonzero graph Smith
factor a unit, while the original parabola matrices retain nonunit content.

This also rules out identifying the graph arrow with the returned
conormal roles of the current four-face/Koszul endpoint.  Those roles make
the prolonged differential square to zero but do not add a degree-zero
identity target.  If they did so without changing homology, (1.1) would
still be necessary.

The type mismatch is visible directly in the emitted objects:

- `J_h(K(f))` maps relation-multiplier jets into ambient relation jets by
  `M_f`; its off-diagonal blocks are returned conormal coefficients, not an
  identity map into a second degree-zero lattice.
- In the actual two-generator endpoint the evaluated first differential is
  `(3,-9,0,0,-3,9)` on roles `(r_f,r_g,-s_f,-s_g,-c_f,-c_g)`.  The returned
  roles repeat normal coefficients with opposite signs; no unit pivot from
  a relation multiplier into a degree-zero conormal coordinate occurs.
- The `P/C/R` block called `R` is the adjacent Spencer return
  `(s,m,k)->(s-1,m,k-1)`.  It is a source-window comparison and cannot serve
  as the missing degree-zero identity arrow.
- The actual-image Rees construction changes filtrations on the same ambient
  image.  Its `z`-saturation does not create an `I/I^2` target summand.
- The saturated `Gamma^2` lines are downstream metric consumers.  Adding
  their abstract copies cannot change the relation-side equation without an
  actual endpoint comparison, which is precisely the missing map.

## 3. The general same-endpoint no-go

Let `C=(L --M_f--> J)` be the old two-term relation endpoint.  Suppose an
extension `C'` has:

1. an ambient inclusion `i:J->C'_0`;
2. a chain comparison `pi:C'->C` with `pi i=id_J` in degree zero;
3. an isomorphism `H_0(C')->H_0(C)` induced by `pi`;
4. a scalar cocycle `H` on `C'_0` satisfying `H i=e`.

The class of `i(a)` maps to `[a]` in `coker(M_f)`.  Transporting `H` through
the isomorphism therefore defines `[a] |-> ea` on that cokernel.  Comparing
the equal classes `[0]=[M_f x]` gives `eM_f x=0` for every `x`, proving
(1.1).  This argument is over any coefficient ring and survives
localization, saturation, filtered replacement and derived equivalence.

Hence the obstruction class from the earlier audit is not killed by finding
a more elaborate representative of the same endpoint.  A construction can
kill it only by retaining additional `H_0` data or by changing the ambient
row.  The latter would lose the production-Hasse consumer.

## 4. What normal-conormal and Rees constructions actually give

For a principal nonzerodivisor `f` in a ring `S`, use the intrinsic conormal
module `N=(f)/(f^2)`, canonically isomorphic to `S/(f)` after choosing `f`.
The genuine conormal graph is

```text
S -> S direct-sum S/(f),       h |-> (fh,h mod f).           (4.1)
```

Its cokernel is not `S/(f)`.  The map

```text
(a,c mod f) |-> a-fc mod f^2
```

identifies it with `S/(f^2)`.  Thus (4.1) realizes the first infinitesimal
neighbourhood, fitting into

```text
0 -> (f)/(f^2) -> S/(f^2) -> S/(f) -> 0.                    (4.2)
```

The Rees/normal-cone language therefore supplies a canonical label for the
missing correction, but also proves that it belongs to a thickened object.
It does not make it an arrow of the old endpoint.  The same conclusion holds
for a regular sequence with the full conormal module `I/I^2`; Koszul
coherence controls its presentation but cannot remove the extra layer.

The current actual-image Rees theorem concerns filtration strictness and
`z`-saturation of an image.  It neither identifies the relation ideal with
its square nor provides a splitting of (4.2) compatible with evaluation.
Likewise the split four-face contraction transports a solved cocycle but,
by its constant-face retract, cannot alter (1.1).

## 5. Prefixes, height and metric

The graph construction itself has the good formal properties already found:

- it is integral whenever the divided Hasse coefficients of `f` are;
- leading Hasse prefixes are literal leading submatrices;
- for a fixed relation its bandwidth and row height are fixed;
- tensoring with the signed four-face augmentation preserves the cocycle.

For the parabola every row of `M_f` has `l1` norm at most seven.  At the
current exponents, the relation/graph shear therefore has logarithmic height
`O(N^(32/25) log N)=o(N^(27/20))`.  Coefficient cost is not the obstruction.

The metric is nevertheless changed.  With Euclidean metrics on `J direct-sum
L`, transporting the quotient norm along `p` gives

```text
G_graph=(I+M_f M_f^T)^(-1),                                (5.1)
```

not the old quotient metric and not the declared T2/Birkhoff metric.  Formula
(5.1) is positive and its distortion is controlled by `M_f`, but positivity
alone does not identify the weighted same-object consumer.  An arbitrary
choice of conormal weight changes (5.1) again.

Roy smallness is also not created.  On columns embedded as `(y,0)`, (2.3)
has value `ey`, so any already proved smallness is preserved.  But the
production-Hasse row `e` is still outside the declared Roy-row span, and the
mixed exchange still replaces it by the right action `A_k` on auxiliary
inputs.  The graph construction proves neither that all `A_k z_s` are the
same Roy-small family nor endpoint survival of the independent raw small
columns.

## 6. Exact replacement Gate

The smallest viable replacement is not
`ActualEndpointGraphConormalArrow`; that statement is false.  It is the
following relative theorem.

```text
FirstInfinitesimalConormalReturn:
  (a) emit, in the actual production/four-face bases, a saturated endpoint
      E_N^(2) for the first relation thickening and a chain map
      E_N^(2) -> E_N whose kernel is the labelled conormal layer I/I^2;
  (b) retain the completed production-Hasse covectors on E_N^(2), with all
      leading prefixes and fixed-localization charges;
  (c) prove r independent A_k-transformed auxiliary inputs are Roy-small on
      those exact covectors and survive the restricted endpoint;
  (d) give a Smith/exterior return in the long exact sequence of (4.2), so
      the conormal determinant is charged once and the original primitive
      certificate is not silently replaced;
  (e) construct a positive weighted form on the same extension whose
      restriction/quotient comparison with the actual T2 Gram has
      logarithmic condition number o(N^u).
```

Clauses (a)--(b) are suggested by the normal-conormal/Rees and
Hasse--Koszul constructions.  Clauses (c)--(e) are not supplied by any
current endpoint.  In particular, merely adjoining `[M_f;I]` closes none of
them and would erase the old relation Smith invariant.

This Gate is exact in the following sense: the no-go theorem proves that any
construction retaining the positive ambient row must either satisfy it (or
an equivalent extra-homology formulation) or cease to be the same endpoint.

## 7. Reproduction

Run

```powershell
python computations/check_t4_actual_graph_conormal_realization_obstruction.py
```

The checker uses matrices of order at most eighteen.  It verifies the
unimodular graph decomposition at every prefix through eight, the distinct
old and graph Smith data, the parabola no-go, the quotient metric formula,
prefix nesting and the fixed-band height bound.
