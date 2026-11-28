# T4 FFR--Hasse adjacency on jointly growing windows

Date: 2026-11-26

## 1. Verdict

The requested literal common based direct summand is **not verified** by the
current actual formulas.  There are two logically separate reasons.

First, the actual documents display the diagonal Spencer support arrow

```text
(s,m,k) -> (s-1,m,k-1),
```

and prove that the finite truncation commutator is supported on four named
faces.  They do not display the complete signed integer differential in the
global multiplier/jet/mode/colour bases.  Four-face support is insufficient
to decide whether a proposed coordinate subset is a subcomplex.

Second, joint growth already breaks the zero-extension comparison at the
displayed production map.  With row `(t,j,r)` and column `(s,m,k)`, the actual
entry is

```text
2^(mj) binom(r,t-s) m^(t-s) (k)_(r-t+s) j^(k-r+t-s).       (1.1)
```

When `B` or `R` grows, an old source column can have a nonzero entry in a new
target row.  Thus the fixed-`B,R` all-`q` argument cannot be promoted to
jointly growing `(q,E,M,R,B)` by padding the old target with zero rows.

Consequently the actual common bulk, its `Cone(id)` splitting, and the
cyclic/evaluation/T2-metric consumers remain open.  This is a failure of the
present supplier, not a counterexample to the existence of a better
simultaneous collar or controlled change of basis.

## 2. Exact minimal witnesses

For colour growth take

```text
q=0, M=1, E=1, R=0,       B:0 -> 1.
```

The old source column `(s,m,k)=(0,0,0)` has, in the new colour row
`(t,j,r)=(0,1,0)`,

```text
Phi[(0,1,0),(0,0,0)]=1.                                (2.1)
```

This is the smallest possible positive window in every other parameter.
For ordinary-jet growth with one mode, take

```text
q=0, M=1, E=2, B=0,       R:0 -> 1.
```

Then

```text
Phi[(0,0,1),(0,0,1)]=1.                                (2.2)
```

Both witnesses are entries in newly added target rows of old columns.  Hence
the standard coordinate inclusion `I_target Phi_old=Phi_new I_source` is
false.  Projection compatibility still holds, but it gives a filtered
system, not a literal common based subcomplex and not a norm-one
`Cone(id)` cancellation.

By contrast, if `B,R` are fixed and only `q` grows, every new target row has
`t>q+R`, while an old column satisfies `t<=s+r<=q+R`.  Therefore those new
rows vanish.  Growth of `M,E` adds source columns and does not by itself
invalidate the old columns.  This recovers exactly the scope of the earlier
fixed-cutoff theorem; it does not supply the other three face components.

## 3. Why four-face support does not repair the problem

Knowing that an escape-return term factors through lower/upper multiplier
and lower/upper jet faces does not specify its incidence matrices.  Even a
two-term based complex can have

```text
d(e_s)=v_s+v_(s-1).
```

At the first adjacent step, forward closure of the new `e_1` contains the
old target `v_0`; the old `e_0` also uses `v_0`.  Therefore the coordinate
collar and proposed common coordinate bulk do not form a direct sum.  Four
signed direct-sum copies give the four named channels without changing this
overlap.  Since a two-term complex is automatically square-zero, signs and
`d^2=0` alone do not force a coordinate splitting.

This is a minimal countermodel to the inference

```text
four-face support + forward closure => literal based direct summand.       (3.1)
```

It is not asserted to be the actual Roy differential.  Its role is to prove
that the missing incidence data cannot be reconstructed from the statements
currently recorded.

## 4. Exact additional condition

For adjacent parameter vectors `alpha<=beta`, one must emit the complete
based production complexes and coordinate subsets `U_i,F_(alpha,i),
F_(beta,i)` such that, in the original global bases,

```text
P_(alpha,i)=U_i direct-sum F_(alpha,i),
P_(beta,i) =U_i direct-sum F_(beta,i),
d_alpha|U_i=d_beta|U_i,
d_alpha(U_i) subset U_(i-1),
d_beta(U_i)  subset U_(i-1),                              (4.1)
```

and there are no differential blocks between `U` and either residual face
complex.  Equivalently, after ordering the original bases, both differentials
must have the same literal diagonal block `d_U`, not merely the same rank,
homology, or rational isomorphism class.

For `B,R` growth, (4.1) requires either:

1. a simultaneous target-row collar containing every new nonzero component
   of every retained old source, followed by proof that its incidence closure
   leaves a nonempty common coordinate block; or
2. an explicit integral controlled basis transformation that restores (4.1),
   together with its Smith, inverse-denominator and metric-height ledger.

The first option may swallow a large part of the old source: (2.1) shows that
colour growth already touches the smallest old column.  Cardinality must not
be converted to a determinant cost.

## 5. Conditional norm-one contraction and consumers

If (4.1) is supplied, tensoring the common block with the same
`J_h(C_rel)` preserves literal equality.  The adjacent cone splits off

```text
Cone(id_U),       H(a,b)=(b,0),                         (5.1)
```

and `H` is integral with coefficient norm one, independently of joint
window sizes and Betti ranks.

The split is still not the whole FFR--Hasse target.  The emitted data must
also prove, on the same original lattice:

```text
primitive constant retained in the residual endpoint;
epsilon_beta I=epsilon_alpha and epsilon d=0;
BIR cyclic quotient/consumer maps commute with the inclusion;
the actual weighted T2 pullback Gram is restricted or transported with
subcritical bidirectional distortion.                              (5.2)
```

None of these follows from (1.1), four-face support, or the formal Hasse
functor alone.  In particular, the known finite evaluation row and finite raw
T2 comparison do not type the joint-growing residual complex.

## 6. Reproducible check

Run

```text
python computations/t4_ffr_hasse_adjacency_audit.py
```

The checker verifies fixed-`B,R` zero-extension for 648 small parameter
boxes, verifies (2.1)--(2.2), and rechecks the conditional `Cone(id)`
contraction with norm one.  It explicitly reports that the complete actual
four-face matrices, common based subcomplex, and consumers are not verified.

## 7. Joint B/R closure update

`T4-JOINT-BR-TARGET-COLLAR-AND-SCHUR.md` resolves the first alternative in
Section 4 negatively for standard coordinates. A new colour row
`(s,B+1,0)` is incident to every old column `(s,m,k)`, so the smallest
bipartite support closure contains the entire old source. For `M>=2,B>=1`,
an `R` increase has the same all-source closure. Thus no simultaneous target
collar can leave a nonzero coordinate common source bulk in the actual joint
family.

The remaining FFR route is the second alternative: construct low-height
integer or controlled-rational shears satisfying the exact old/new block
factorizations `B=Y A` and `C=A Z`, first for the actual production map and
then compatibly in every degree of the complete signed four-face complex.
