# Finite label-grammar and chain-map attachment criterion

Date: 2026-11-28

## 0. Verdict

Attachment of a fixed global Hasse resolution to a finite actual-labelled
endpoint is decidable by two finite lattice-membership tests.  This is an
exact necessary-and-sufficient criterion, not merely a sufficient compiler.

First, every grammar-constrained primal chain map is a solution of one finite
integer linear system.  Second, if `D:B_1->B_0` is the actual boundary,
`I:P->B_0` is the literal selected-production inclusion, `R` is the matrix of
allowed raw Roy rows on `B_0`, and `h` is the required production row, then a
current-grammar raw cocycle attachment exists exactly when

```text
[0 | h] belongs to Row_A([R D | R I]),               (0.1)
```

where `A=Z[1/S]` is the declared coefficient ring.  Equivalently, there is a
row `c` over `A` such that

```text
c R D=0,             c R I=h.                        (0.2)
```

The row-adapted DROC extension proves a stronger usable subtheorem.  It removes
the first equation in (0.2) from the raw analytic layer: if merely

```text
h=c R                                                     (0.3)
```

on the literal old target, then one target label `tau`, one source label
`sigma`, and the defect incidence decorator canonically complete `h` to a
cocycle.  The relation defect is paid algebraically on `tau`; analytic inputs
have `tau=0`, so their value is still the same raw combination `cR`.

This does not prove that the present actual grammar contains those labels.
It does not identify the production coefficient-Hasse row with a Waldschmidt
disc derivative.  It gives a finite exact acceptance test for any proposed
grammar extension and separates the remaining analytic question from the
relation-chain question.

```text
FINITE_LINEAR_GRAMMAR_CHAIN_MAP_CRITERION:            NECESSARY_AND_SUFFICIENT
CURRENT_GRAMMAR_RAW_COCYCLE_ROW_LATTICE_CRITERION:    NECESSARY_AND_SUFFICIENT
DROC_RAW_SPAN_ATTACHMENT_SUBTHEOREM:                  PROVED
BLOCK_DROC_PRIMITIVE_DEFECT_LATTICE_THEOREM:          PROVED
RAW_ROWS_INDIVIDUALLY_COCYCLES_REQUIRED_WITH_DROC:    FALSE
ONE_TARGET_ONE_SOURCE_DEFECT_COMPLETION:              PROVED
INTEGRAL_OWNER_SPLIT_PRESERVES_SMITH_OWNER:           PROVED
CURRENT_ACTUAL_GRAMMAR_ALREADY_HAS_DROC_LABELS:       FALSE
PRODUCTION_HASSE_EQUALS_DISC_DERIVATIVE:               FALSE
UNIFORM_SUBCRITICAL_RAW_EXPANSION_FOR_EVERY_RELATION: OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. Finite linear label grammars

Fix two finite based complexes over `A=Z[1/S]`,

```text
F_l -> ... -> F_1 -> F_0,
B_l -> ... -> B_1 -> B_0.                            (1.1)
```

For the application, `F` is a finite prefix of the Hasse prolongation of the
fixed global relation resolution and `B` is the finite actual
production/conormal/four-face endpoint.  A finite linear label grammar means
that every allowed based map `T_i:F_i->B_i` has vectorization

```text
vec(T_i)=t_i+L_i z_i,                                (1.2)
```

where `t_i,L_i` are fixed integer matrices and `z_i` is the finite vector of
free incidence parameters.  Zero masks, tied coefficients, signed faces and
fixed constructors are all included in (1.2).

Substitute (1.2) into the chain-map equations

```text
d_i^B T_i=T_(i-1)d_i^F.                              (1.3)
```

After vectorization, all equations combine into one finite system

```text
M z=q.                                               (1.4)
```

Therefore a grammar-respecting based chain map exists if and only if

```text
q belongs to Col_A(M).                               (1.5)
```

Over `Q`, this is the rank equality

```text
rank(M)=rank([M|q]).                                 (1.6)
```

Over `Z`, it is exact Smith/Hermite lattice membership.  Over `Z[1/S]`, the
same Smith divisibilities are required at every prime outside `S`.  This is
both necessary and sufficient because (1.4) is simply a re-expression of all
allowed labels and all chain-map equations; no homological assumption is
hidden.

When the grammar is an independent support mask for each source basis label,
(1.5) has the useful recursive form

```text
T_(i-1)d_i^F(e) belongs to
d_i^B(span_A of the target labels allowed for e)      (1.7)
```

for every basis label `e` of `F_i`.  Thus the old `3Z` obstruction is exactly
a failure of (1.7): the required constant coordinate is one, while the
allowed actual source-label image ideal is `3Z`.

## 2. Dual raw-row criterion

Let

```text
D:B_1->B_0,
I:P->B_0,
R:B_0->A^q                                             (2.1)
```

be written in the declared bases.  Rows of `R` are the raw Roy functionals
that the analytic theorem actually controls.  A same-object row in their
span has the form

```text
H=cR.                                                 (2.2)
```

It is a degree-zero cochain map precisely when `HD=0`, and it restricts to
the requested production row precisely when `HI=h`.  Hence (0.2) is exactly
the necessary-and-sufficient condition.  In one matrix it becomes (0.1).

For several rows, stack the desired rows of `h`; every row of `[0|h]` must
belong to the same row lattice.  A coefficient-height budget is not implied
by membership: the selected witnesses `c` must additionally satisfy the
declared subcritical norm bound.  Prefix compatibility likewise requires a
compatible inverse system of witnesses.  If the raw row support and the
Hasse defect stabilize triangularly, a witness with no new coordinates is
automatically prefix compatible.

This criterion exposes three distinct failure modes:

```text
TYPE FAILURE:       R is not a row matrix on the same based B_0;
CHAIN FAILURE:      c R D cannot be zero while c R I=h;
HEIGHT FAILURE:     solutions exist but every available c is too large.
```

The current production-Hasse audit establishes the first and second dangers;
Cauchy's inequality alone addresses none of them.

## 3. DROC raw-span attachment theorem

The chain condition in (0.2) can be transferred from the analytic rows to a
rank-one algebraic return.  Work first over `Z`; localization is identical.
Assume

```text
h=cR,                 hE=1,                          (3.1)
delta=hD !=0,
d=content(delta)>0,   b=delta/d.                    (3.2)
```

The row `b` is primitive, so choose an integer column `a` with

```text
b a=-1.                                               (3.3)
```

Adjoin a target `tau` and source `sigma`, and set

```text
x=dE+Da,
D'=[ D   x ]
   [ -b  0 ],          epsilon=(h,d).                (3.4)
```

Then

```text
epsilon D'=0,
epsilon(E,0)=1,
epsilon(y,0)=h y=cR y.                               (3.5)
```

Indeed, on the old columns `hD-d b=0`, while on the new column

```text
h(dE+Da)=d+d b a=0.                                  (3.6)
```

Thus the augmented comparison may use the row family

```text
(R,0) together with the algebraic row tau^*.          (3.7)
```

The completed cocycle has coefficient vector `(c,d)`, but on every literal
analytic input `(y,0)` the algebraic row `tau^*` evaluates to zero.  Therefore

```text
|epsilon(y,0)|<=||c||_1 max_q |R_q y|.               (3.8)
```

No individual row of `R` is required to kill `D`; only their prescribed
combination must equal `h`.  The new incidence `-b` supplies the cancellation.
This is the exact algebraic content of the same-object attachment promised by
DROC.  It is available only in a grammar admitting `tau`, `sigma`, and the
incidence decorator in (3.4).

If `delta=0`, no return is required: `h` is already a cocycle.  If (0.3)
fails, DROC cannot repair the analytic type mismatch, since restriction of
every completed row to `(y,0)` is still `h`.

## 4. Owner preservation

Suppose in addition there is an integral covector `lambda` with

```text
lambda D=0,             lambda E=1.                  (4.1)
```

Then `E` is a primitive split owner modulo `im D`.  Integral row and column
operations reduce (3.4) to `D` plus one unit factor while preserving the
owner line.  Consequently

```text
Smith_nonzero(D')=sort(Smith_nonzero(D) union {1}).  (4.2)
```

Without (4.1), (3.5) still gives a cocycle, but owner preservation does not
follow; the counterexample in the actual-label grammar audit remains valid.
Hence the fixed global resolution contributes exactly the needed relation-side
primitive augmentation, but a chain map satisfying Section 1 must carry that
augmentation to the actual relative endpoint.

## 5. Block DROC for a high-rank production prefix

The rank-one construction does not need to be iterated with uncontrolled
cross-terms.  Let `H` have `r` rows and suppose there is an owner frame `E`
with

```text
H E=I_r.                                              (5.1)
```

Assume the defect lattice has a factorization

```text
H D=C B,                                              (5.2)
```

where `C` is an integral `r` by `r` matrix and the rows of `B` form a
primitive rank-`r` sublattice.  Primitivity is equivalent to the existence of
an integral column matrix `A` satisfying

```text
B A=-I_r.                                             (5.3)
```

Add `r` target and `r` source labels and define

```text
D'=[ D    E C+D A ]
   [ -B      0    ],       epsilon=[H | C].           (5.4)
```

Then

```text
epsilon D'=0,              epsilon [E;0]=I_r.         (5.5)
```

The old columns vanish by (5.2); the new columns vanish because

```text
H(EC+DA)=C+CBA=0.                                    (5.6)
```

Every full-rank defect lattice admits (5.2): take `B` to be a basis of its
saturation and `C` the finite-index inclusion matrix.  Smith or Hermite normal
form computes both.  If some linear combinations already are cocycles, first
split off the zero-defect rows and apply (5.4) only to the defect rank.

If there is also an integral owner splitting frame `Lambda` with

```text
Lambda D=0,                 Lambda E=I_r,             (5.7)
```

then integral based operations reduce (5.4) to `D direct_sum I_r`.  Hence the
block construction adds exactly `r` unit Smith factors and does not duplicate
the old finite owner.  This is the high-rank form relevant to the Pascal
production prefix: once its selected owner-evaluation matrix is in
`GL_r(Z)`, it can be normalized to (5.1) by an integral basis change.

## 6. Consequence for the three audited interfaces

The fixed global resolution theorem supplies a prefix-compatible based source
complex and its primitive lowest-jet owner.  It does not supply `T_i` in
(1.2).  The actual production grammar fails (1.7) on the checked packet because
of the constant-coordinate ideal `3Z`.  The production-Hasse analytic audit
shows that simply naming the coefficient row a Roy row does not define `R` on
the same `B_0`.

The finite criterion therefore routes the next work unambiguously:

1. declare a concrete augmented actual grammar, including the DROC pair;
2. solve the finite chain-map system (1.4) for each stabilized label template;
3. exhibit a genuine raw Roy row matrix `R` on the same old target;
4. verify the weaker DROC row-lattice condition `h in Row_A(R)`, not the
   unnecessarily strong current-grammar condition (0.1);
5. bound the chosen coefficients and comparison maps subcritically.

Steps 1--2 are finite algebra.  Step 3 is the unresolved same-object analytic
identification.  This audit does not claim it, UAR, or Schanuel.

## 7. Reproduction

Run

```powershell
python computations/check_t4_finite_label_grammar_chain_map_attachment.py
```

The checker uses tiny exact integer matrices.  It verifies a passing and a
failing masked chain-map membership test, the raw-cocycle row-space criterion,
the DROC raw-span completion, analytic restriction, and owner-preserving Smith
stabilization, including a rank-two block example.  It performs no large scan
or symbolic resolution.
