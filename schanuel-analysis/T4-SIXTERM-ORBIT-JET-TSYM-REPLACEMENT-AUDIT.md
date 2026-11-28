# T4 six-term orbit-jet `TSym` replacement audit

Date: 2026-11-27

## 0. Verdict

The failed universal identification of the production variable `T` with the
Roy orbit parameter is unnecessary at the level of integral coefficient
lattices.  Replace the production-Hasse packet by the orbit-adapted jet
lattice

```text
J_H(R)=direct_sum_(a=0)^h R e_a,       R=Z[V][Delta^-1],
j_D(P)=sum_(a=0)^h (D^aP)(V,3)e_a.                    (0.1)
```

Let `L=Z x+Z y`.  The perfect Hasse dual of `TSym^h(L)` is
`Sym^h(L^*)`, with monomial basis `X^(h-a)Y^a`.  Hence

```text
kappa_h:Sym^h(L^*) tensor R -> J_H(R),
X^(h-a)Y^a |-> e_a                                  (0.2)
```

is a literal based integral isomorphism.  It does not identify variables;
it identifies two declared coefficient bases.

Transport the eta Hasse consumer through (0.2).  If

```text
C=[[-16,8],[3,9]],       T_h=TSym^h(C),
```

then the orbit-jet consumer is exactly `T_h^T`, with

```text
SNF(T_h^T)=(1,168,...,168^h),
det(T_h^T)=+/-168^(h(h+1)/2).                         (0.3)
```

For the same Wronskian columns `P_j=Z^jD^aP_N`, let
`W_D=(D^iP_j)(V,3)`.  Then

```text
det(T_h^T W_D)
 =+/-168^(h(h+1)/2)(product j!)q(V,3)^H.             (0.4)
```

After insertion into the literal relative-Rees returned cylinder, (0.4)
is multiplied by `det G_Rees` and nothing else.  Thus this replacement
simultaneously owns the actual ordinary Roy rows, the eta Smith multiplier,
the Wronskian nonvanishing and the returned-collar correction on the same
columns.

This is a strict improvement over the production-`T` route, but it is not
yet a motivic attachment.  The isomorphism (0.2) is an isomorphism of based
`R`-modules only.  The emitted orbit-jet lattice has no Hodge filtration,
Galois action, Tate twist or geometric map from the eta variation.  It may
therefore use the matrix `T_h^T` algebraically, but it may not inherit the
eta Hodge metric or the Tate determinant line.  Constructing that geometric
realization is the new exact gate.

```text
UNIVERSAL_PRODUCTION_T_TO_ROY_T_REQUIRED:       FALSE_FOR_REPLACEMENT
ORBIT_JET_LATTICE_ON_ACTUAL_ROY_ROWS:           CONSTRUCTED
TSYM_HASSE_DUAL_TO_ORBIT_JETS_BASED:            IDENTITY
ETA_TSYM_MATRIX_ON_ORBIT_JETS:                  TSYM_h_C_TRANSPOSE
ETA_SMITH_MULTIPLIER_ON_SAME_ROY_COLUMNS:       PROVED
WRONSKIAN_AFTER_ETA_MATRIX:                     FORMULA_0_4
REES_COLLAR_AFTER_ETA_MATRIX:                   det_G_times_formula_0_4
ANALYTIC_SMALLNESS_PRESERVED:                   TRUE_SUBCRITICAL
ORBIT_JET_HODGE_GALOIS_REALIZATION:             OPEN
ORBIT_JET_TO_ETA_GEOMETRIC_MAP:                 OPEN
PURE_TATE_ADELIC_SECTION:                       OPEN
SCHANUEL_PROVED:                                FALSE
```

## 1. Why this does not contradict the production no-go

The production no-go concerns a factorization of two maps on the full raw
polynomial lattice:

```text
production Hasse in one variable T  ->  Roy orbit jets.
```

It fails because neither `partial_W` nor `partial_Z` alone determines
`D=partial_Z+W partial_W`.  Equation (0.2) asserts no such factorization.
It replaces the production output object by a lattice whose coordinates are
defined to be the already existing ordinary orbit jets.

The price of the replacement is categorical: the old production packet had
an algebraic attachment to the eta coefficient chart, while `J_H` currently
has only a chosen based lattice identification with that chart.  The latter
is enough for exact matrix and height calculations, not for Hodge or adelic
transport.

## 2. Same-column eta determinant

The perfect pairing

```text
TSym^h(L) x Sym^h(L^*) -> Z
```

makes the ordered monomial basis in (0.2) integral and primitive.  Therefore
the eta action on the dual is `T_h^T`.  Its Smith factors follow functorially
from `SNF(C)=(1,168)` and are unchanged by `kappa_h`.

Every entry of `T_h^T W_D` is an integral linear combination of the same
Roy halo `D^0P_j,...,D^hP_j`; no raw column is replaced.  Taking determinants
and using the same-polynomial Wronskian identity proves (0.4).

Let `S=L_Rees^T` insert the selected normal coefficient in the Rees object.
The actual collar chart with eta-transformed raw columns has block form

```text
[[I,-R_ret^T S W_D T_h],
 [L_Rees R_ret, W_D T_h]],                            (2.1)
```

up to the transpose convention for whether rows or columns carry `T_h`.
Block elimination gives `G_Rees W_D T_h`, so its determinant is
`det G_Rees` times (0.4).  The convention changes only a transpose and not
the determinant or Smith factors.

## 3. Smallness and cost

The entries of a fixed `2 x 2` matrix symmetric power have logarithmic
height `O(h)`.  Combining at most `H` Roy-small rows changes the logarithmic
entry bound by `O(h+log H)`.  The exact determinant owners contribute

```text
log |det T_h|=(h(h+1)/2)log 168=O(h^2),
log product_(j<h)j!=O(h^2 log h),
log det G_Rees=O_f(h log h) or O_f(h^2 log h).
```

With `h=N^(3/5+o(1))`, the common power exponent is at most `6/5`, below
`u=27/20` by `3/20`.  Since all transformations act once on the complete
top packet, there is no forbidden repetition over the Gamma bulk.

## 4. The exact geometric gate

To promote (0.2)--(0.4) to the eta Tate determinant, one must construct a
record

```text
OrbitJetEtaRealization(N):
  rational_source   a geometric/motivic rank-H object before realization;
  integral_map      its finite lattices -> TSym^h(H^1(E)(2)) dual;
  complex_map       its period rows -> the literal ordinary D-jets;
  determinant       the same section represented by (0.4);
  boundary          relative-Rees collars and I21 mixed terms;
  coefficient_base  Kummer/log realization of V=log 3;
  height            total comparison cost o(N^(27/20)).
```

Without this record, assigning the eta Hodge Gram to `J_H` would be a metric
chosen after observing the small Roy values.  The direct coefficient-base
to pure-Tate descent no-go still applies; the Kummer/mixed-period owner must
be included in any realization of the residual variable.

## 5. Reproduction

Run

```text
python computations/check_t4_sixterm_orbit_jet_tsym_replacement.py
```

The checker verifies the based lattice identity, exact Smith factors,
Wronskian multiplier, literal collar block elimination and exponent ledger.
