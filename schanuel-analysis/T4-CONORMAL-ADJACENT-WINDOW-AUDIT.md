# T4 non-tangent conormal cone and adjacent-window audit

Date: 2026-11-25

## 1. Verdict

For the strict non-tangent prime

```text
S=Z[Y,A],                 p=(f),  f=A-Y,
delta=partial_Y+A partial_A,
```

there is an explicit finite conormal returned-face complex in the ambient
polynomial module.  It uses the genuine one-axis Roy derivation, not a
replacement tangent vector field.  On two **toy adjacent** multiplier boxes
and two **toy adjacent** jet boxes the checker proves that every common bulk column, including
the returned conormal column, is literally the same based integer column.
With the opposite endpoint sign, all common columns cancel one by one.

Evaluation on the relation locus is compatible with the same matrices.  The
conormal face is generally nonzero under evaluation; it cancels because it is
the exact difference between the ambient shifted relation jet and the static
relation-resolution column.

This closes corrected `SL-3c/SL-4` only for this finite principal toy
prototype.  These boxes are not the production adjacent windows of the full
multiplier/jet/mode-colour Roy endpoint.  It is not an arbitrary-prime,
four-face all-parameter, height, Smith, T2, or Schanuel result.

## 2. Ambient labelled shift and conormal defect

For a multiplier `h_m=Y^m`, define the actual ambient Roy-labelled relation
jet

```text
r_(m,k)=delta^k(h_m f).                              (2.1)
```

It obeys the literal pre-quotient shift

```text
delta r_(m,k)=r_(m,k+1).                            (2.2)
```

The static relation resolution would retain only

```text
s_(m,k)=f delta^k(h_m).                             (2.3)
```

Repeated Leibniz expansion gives the returned conormal face

```text
c_(m,k)
 =sum_(r=0)^(k-1) binom(k,r) delta^r(h_m) delta^(k-r)(f),
r_(m,k)=s_(m,k)+c_(m,k).                            (2.4)
```

For `k=1`, this is exactly the conormal map:

```text
c_(m,1)=Y^m(A-1),
kappa_delta([Y^m f])=Y^m(Y-1) in S/p.               (2.5)
```

In particular, `kappa_delta([f])=Y-1` is nonzero.  Thus the construction does
not silently turn `p` into a differential ideal.

## 3. The explicit mapping-cone cell

For every label `(m,k)`, use one degree-two generator and three degree-one
generators named

```text
shifted, static, returned.
```

In the ambient monomial basis, its differentials are

```text
Z --(1,1,1)^T--> Z^3 --[r_(m,k),-s_(m,k),-c_(m,k)]--> P.   (3.1)
```

Equation (2.4) is precisely `d_1 d_2=0`.  For example, in the ordered basis
beginning with `(1,Y,A,...)`, the first non-tangent cell is

```text
(m,k)=(0,1):
[ A-1 | 0 | -(A-1) ].                              (3.2)
```

A cell with a nonzero static part is

```text
(m,k)=(2,2):
r=A Y^2+4AY+2A-6Y,
s=2A-2Y,
c=A Y^2+4AY-4Y.                                    (3.3)
```

All coefficients are integral and all three roles remain separately labelled.
This separation is necessary: after quotienting, `s` vanishes but `c` need
not, so an `H_0`-only comparison would erase the obstruction being audited.

## 4. Literal cancellation in toy adjacent windows

Let

```text
B_00={(m,k):0<=m<=2, 0<=k<=2},
B_M ={(m,k):1<=m<=3, 0<=k<=2},
B_J ={(m,k):0<=m<=2, 1<=k<=3}.                     (4.1)
```

The multiplier-adjacent pair `B_00,B_M` has six common cells; the
jet-adjacent pair `B_00,B_J` also has six.  Because the columns are constructed
from the global label `(role,m,k)`, each pair has eighteen literally equal
common degree-one columns.

If `d_L,d_R` are the two endpoint matrices, the glued differential is

```text
[d_L|-d_R].                                         (4.2)
```

For every common label, let `i_diag` put the same basis vector into the left
and right source.  The checker verifies, column by column,

```text
[d_L|-d_R] i_diag=0.                                (4.3)
```

It also checks that the corresponding degree-two cell has the same three
incident role-labelled columns on both sides.  Hence the common cone bulk
cancels as a based object in these toy boxes, not merely after quotienting or
after a rank count.  This does **not** verify the same statement for the actual
production windows: those also contain the real multiplier, jet, mode-colour,
truncation, and forward-closure cells.

## 5. Evaluation compatibility

Use the universal relation-locus evaluation

```text
ev_z(Y)=ev_z(A)=z.                                  (5.1)
```

This includes any exponential node satisfying the relation `A=Y`; the
checker only uses the polynomial relation and makes no existence or
transcendence claim about such a node.  Since `ev_z(f)=0`, (2.4) gives

```text
ev_z(s_(m,k))=0,
ev_z(r_(m,k))=ev_z(c_(m,k)).                        (5.2)
```

For the first face, the common value is `z^m(z-1)`, generally nonzero.  Thus
evaluation compatibility means that the same signed cone kills it.  It does
not mean that the returned face can be discarded or that its value is Roy
small.

## 6. What this changes, and what remains open

The finite audit proves:

```text
SL-3b  ambient Roy labelled shift                         exact;
SL-3c  explicit non-tangent conormal cone                 one prime/box;
SL-3d  evaluation compatibility of that cone              one prime/box;
SL-4   literal common-bulk identity                        two toy adjacent pairs.
```

It does not prove:

1. a conormal cone for an arbitrary fixed relation prime or arbitrary
   multigenerator resolution; the follow-up
   `T4-MULTIGENERATOR-CONORMAL-SYZYGY-AUDIT.md` closes only one two-generator
   Koszul, first-jet toy instance;
2. forward closure and bounded division for all actual multiplier, jet,
   mode, and colour faces;
3. a subcritical height bound for the returned columns;
4. Roy smallness of the nonzero values in (5.2);
5. nontrivial `S`-primary `SL-6`, actual T2 metric compatibility, Gate G,
   Gate I, or Schanuel's conjecture.

The algebraic decomposition (2.4) is not peculiar to `f=A-Y`: repeated
Leibniz gives the same three-role cell for every principal relation `f` in a
differential polynomial ring.  What is special here is that the relation
resolution has one generator and no higher syzygy coherence to check.  The
cited follow-up constructs the first nontrivial coherence cell for
`(V-U^2,W-UV)`, but the general multigenerator and all-face statement remains
open.

The transferable methodological point is narrower but useful: non-tangency
should be represented by a separately labelled conormal column before taking
the quotient.  Adjacent cancellation must then be checked on the global
`(role,m,k)` labels, and evaluation must be applied to that same signed cone.

## 7. Exact checker

Run

```text
python computations/t4_conormal_adjacent_window.py
```

The output explicitly records `finite_prototype_only=True`,
`arbitrary_prime_claimed=False`, and `gate_g_closed=False`.
