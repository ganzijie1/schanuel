# T4-R2 DROC actual-label grammar compilation audit

Date: 2026-11-27

## 1. Verdict

The rank-one non-split returned-conormal pair cannot be compiled from the
current actual-labelled production/conormal/four-face grammar.  The failure
already occurs in the smallest checked actual endpoint and is integral:

```text
CURRENT_ACTUAL_GRAMMAR_EMITS_REQUIRED_PAIR             FALSE
REQUIRED_SOURCE_COLUMN_IN_EXISTING_INTEGER_SPAN         FALSE
OBSTRUCTION_AT_CONSTANT_OWNER                          MODULO_3
REQUIRED_DEGREE_ZERO_RETURN_LABEL_PRESENT               FALSE
RANK_ONE_PAIR_MINIMAL                                  PROVED
PREFIX_COMPATIBLE_ROW_ADAPTED_COMPILER                 PROVED_ABSTRACTLY
EPSILON_D_EQUALS_ZERO                                  PROVED
EPSILON_OF_E_EQUALS_ONE                                PROVED
SAME_FINITE_OWNER_AND_UNIT_EXTRA_SMITH_FACTOR          PROVED_FOR_CHECKED_PACKET
UNCONDITIONAL_ABSTRACT_OWNER_PRESERVATION              FALSE
ROY_HALO_COEFFICIENT_COST                              O(1)_IN_R2_H3
ACTUAL_GRAMMAR_EXTENSION_RULE                         REQUIRED
SCHANUEL_PROVED                                       FALSE
```

There is nevertheless an exact minimal grammar extension which compiles the
desired direct Roy owner cocycle (`DROC`).  For a relation-Hasse boundary
`J:L_H->B_H`, primitive owner `E`, and desired normalized Roy row `h`, put

\[
 \delta=hJ,\qquad d=\operatorname{content}(\delta),
 \qquad b=\delta/d.
\]

Choose one integer vector `a` with `ba=-1`.  Add one target label `tau` and
one source label `sigma`, with boundary

\[
 d'(x)=(Jx,-b(x)\tau),\qquad d'(\sigma)=dE+Ja.       \tag{1.1}
\]

Equivalently,

\[
 D'=
 \begin{pmatrix}J&dE+Ja\\-b&0\end{pmatrix},
 \qquad \epsilon=(h,d).                              \tag{1.2}
\]

Then

\[
 \epsilon D'=0,\qquad \epsilon(E,0)=1.              \tag{1.3}
\]

For the checked `r=2,H=3` relation-Hasse subpacket, its integral normalized
augmentation supplies `lambda J=0`, `lambda(E)=1`; under this additional
owner-splitting hypothesis the extension is integrally equivalent to
`diag(J,1)`, fixes `E`, and adds one unit Smith factor.  On the literal
inclusion of the old ambient jet space, `i(y)=(y,0)`,

\[
 \epsilon i(y)=h(y).                                 \tag{1.4}
\]

Thus if the six rows supporting `h` are already in the Roy halo, no B3 rank
or Taylor covering is needed.  The analytic loss is only `||h||_1`; in the
active `r=2,H=3` packet it is `10`, while `||epsilon||_1=11`.

The conclusion is therefore not that DROC is algebraically unavailable.  It
is that the current declared label grammar does not permit the two new labels
and the row-adapted incidences (1.1).  For a general relation endpoint, the
integral normalized augmentation/primitive owner split must also be proved;
the cocycle and Bezout equations alone do not preserve the Smith owner.
This subpacket statement is not a target augmentation of the complete actual
endpoint: `M_qz_q=3E_q` makes such an augmentation impossible.  A relative
comparison carrying the other production/SKI columns remains required.

## 2. The current actual label grammar

For the checked endpoint, the production labels are

```text
source production label: (s,m,k),
target production label: (t,j,r),
conormal role:
  shifted_f, shifted_g, static_f, static_g, returned_f, returned_g.
```

The relation-production complex has

```text
A1 labels = (s,m,k,conormal_role),
A0 labels = (t,j,r).
```

It is totalized with the split four-face complex `K2->K1->K0`.  Therefore
the actual endpoint grammar is exactly

```text
T0 labels:
  (K0_label, A0_production_target),

T1 labels of type R:
  (K0_label, A1_relation_production_role),

T1 labels of type F:
  (K1_four_face_label, A0_production_target).
```

The type-R boundary is a scalar evaluated conormal coefficient times one
actual production column.  The type-F boundary is one four-face incidence at
a fixed production target.  Forward closure only adds Spencer successors

```text
(s,m,k) -> (s-1,m,k-1), coefficient -s*k.
```

It does not introduce a new degree-zero conormal target coordinate.  In the
finite packet there are `9*16=144` target labels and

```text
9*(18*6) + 12*16 = 1164
```

source labels.  Neither source type has the syntax of a row-adapted global
Bezout column `dE+Ja`, and no target type represents `tau`.

## 3. Exact integral obstruction in the actual base packet

At `(U,V,W)=(3,9,27)`, the evaluated six-role row is

\[
 (3,-9,0,0,-3,9)=3(1,-3,0,0,-1,3).                 \tag{3.1}
\]

The constant `K0` row is untouched by the four-face differential.  Hence:

* every type-R column has constant coordinate divisible by three;
* every type-F column has constant coordinate zero.

Consequently the distinguished constant-coordinate image ideal of all
existing actual source labels is exactly `3Z`.

For the `r=2,H=3` non-split extension,

```text
h=(1,2,-3,0,-2,2),
d=1,
a_(p1,0)=-1, a_(p2,0)=1,
X=dE+Ja=(1,-3,3,-7,0,7)^T.
```

Its constant coordinate is one.  Therefore `X` is not an existing source
label and is not an integer combination of all existing source labels.  This
is stronger than a failure to recognize its name: the current source lattice
cannot emit it.

On the target side, the required new row is

\[
 C=-hJ/d.
\]

It is a global linear combination of existing relation-Hasse target rows,
not one coordinate row of the declared target basis.  Turning it into a
coordinate by a target shear changes the ambient marking: the collapse on
the old target has first row `h`, not the identity.  The same-endpoint no-go
then says that an identity-relative collapse is impossible because `hJ` is
nonzero.

The existing labels called `returned_f` and `returned_g` do not solve this.
They are degree-one source roles whose boundaries repeat evaluated normal
coefficients.  They are not a degree-zero label with incoming row `C`.  The
Spencer `R` block is likewise a source-window return, not a target return.

## 4. Minimal new label and incidence definition

The smallest grammar addition is the following typed constructor.

```text
RoyAdaptedRankOneReturn(p,h,H):
  input_target_prefix : based B_H with primitive E
  input_source_prefix : based L_H with boundary J_H
  defect              : delta_H=h J_H
  content             : d=content(delta_H)
  primitive_defect    : b_H=delta_H/d
  bezout              : a with b_H a=-1

  new_target_label:
    tau[p,h]           degree 0, prefix-stable

  new_source_label:
    sigma[p,h,a]       degree 1, prefix-stable

  incidence decorator on every old source x:
    x -> -b_H(x) tau

  boundary of new source:
    sigma -> d E + J_H a

  declared cocycle:
    epsilon=(h,d)
```

This is not a free `Cone(id)`.  The incidence decorator on old sources is
essential.  Nor is it the graph-only construction: the new source `sigma`
restores the homology and determinant line.

The constructor must explicitly allow the ambient marking to shear.  If `U`
is the target reduction to `diag(J,1)`, then projection after reduction obeys

\[
 pUi=I+(e_0)(h-e_0)^T,                               \tag{4.1}
\]

so its first row is `h`.  Requiring `pUi=I` would make the constructor
inconsistent whenever `hJ!=0`.

### Minimality

At least one new target generator is necessary: on the old target the
prescribed restriction `h` is not a cocycle.  At least one new source
generator is necessary to keep the Euler characteristic, homology and
determinant class unchanged after adding that target generator.  Equations
(1.1)--(1.2) show that one of each suffices.  Hence the pair is rank-one
minimal.

## 5. Prefix and height theorem

Suppose `J_H` is the divided-Hasse prefix and `h` has fixed finite jet
support.  Triangularity gives

```text
J_H[alpha,beta]=0 unless beta<=alpha.
```

Once the prefix contains `supp(h)`, `delta_H=hJ_H` has no new coordinates at
higher prefixes.  Thus `d`, `b`, and one chosen Bezout vector `a` stabilize.
The column `J_Ha` may gain higher target coordinates, but they are exactly
its declared forward differential closure.  Therefore

```text
tau_H -> tau_(H+1),
sigma_H -> sigma_(H+1)
```

defines a literal nested labelled family.

The rank-free Bezout bound already proved gives

\[
 \|a\|_1\le 2\max_i|b_i|,
\]

and hence

\[
 \log(1+\|a\|_1+\|b\|_1+\|dE+Ja\|_1)
 =O(\log(1+\|h\|_1)+2\log(1+\|J\|_{1\to1})).       \tag{5.1}
\]

At the active exponents this is `o(N^u)`.  No new denominator is introduced.

## 6. Roy-halo attachment

Let the six ambient rows supporting `h` each have absolute value at most
`eta=exp(-N^{u+o(1)})` on a selected Roy-short input.  Include the old
ambient target literally as `i(y)=(y,0)`.  Formula (1.4) gives

\[
 |\epsilon i(y)|=|h(y)|\le\|h\|_1\eta=10\eta.       \tag{6.1}
\]

The added source `sigma` is a stabilizing algebraic label and is never
declared to be a Roy-small input.  The `tau` coefficient `d` therefore does
not create an extra analytic value to estimate.  It only cancels the relation
defect on boundary columns.

This is precisely why DROC bypasses fixed-B3 transversality.  It needs one
Roy-short input on all six prescribed rows, which the polydisc halo already
provides; it does not need six inputs whose B3 images form a basis.

The analytic statement remains contingent on accepting the new constructor
in the endpoint category.  Within the present grammar, `tau` and `sigma` do
not exist, so (6.1) cannot be promoted to an actual-labelled endpoint
identity.

## 7. Finite owner and metric interface

For the checked packet, its integral normalized augmentation permits integral
row and column operations reducing (1.2) to `diag(J,1)` while fixing `E`.
Thus in that packet:

* the added Smith factor is one;
* the finite determinant owner is unchanged;
* the existing factor `a=3` is not paid again;
* filtered carry costs are exactly those of the input endpoint.

Without an integral row `lambda J=0`, `lambda(E)=1`, the exact general
reduction is `diag((I-Eh)J,1)`, whose Smith factors may differ from those of
`J`.  The target reduction is not Euclidean-isometric.  Under the conditional
global-Gram hypothesis from the total-assembly audit, the metric may be
transported along this same based operation with subcritical cost.  Without
that hypothesis, the T2 weighted same-object comparison remains open.  This
audit closes the algebraic and halo coefficient portions of the proposed new
grammar rule, not the unconditional global Gram theorem.

## 8. Final boundary

No construction using only the current labels can produce DROC: the base
packet's `3Z` image ideal disproves such a uniform compiler.  The exact
smallest repair is to admit `RoyAdaptedRankOneReturn` as an owner-preserving
row-adapted elementary expansion, including its nonidentity ambient shear.

If that rule is accepted and the conditional filtered-carry/global-Gram
hypotheses hold, the remaining work is to construct it uniformly for every
admissible relation presentation and to verify that the literal six ambient
rows are the Roy polydisc rows.  No B3 covering or six-vector exterior is then
required.

Run:

```powershell
python computations/check_t4_r2_droc_actual_label_grammar_compilation.py
```
