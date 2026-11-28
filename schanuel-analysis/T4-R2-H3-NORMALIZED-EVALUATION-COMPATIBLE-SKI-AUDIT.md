# T4 r=2, H=3 normalized evaluation-compatible SKI audit

Date: 2026-11-27

## 1. Verdict

The finite algebraic SKI and its normalized target row are already exact:

```text
Mz=3E,                 epsilon_actual(E)=1,
epsilon_actual Mz=3.
```

What is not available is one row which is simultaneously:

1. the normalized augmentation of the complete arbitrary-relation endpoint;
2. the descent of the positive-order Roy orbit-jet row;
3. connected to the actual endpoint by an integral primitive comparison;
4. quantitatively subcritical in the actual bases.

The obstruction is now explicit in the smallest two-direction, order-two
model. Ordinary evaluation descends through the relation ideal, but positive
ambient jets do not descend when the Roy directions are not tangent. The
only scalar row on the raw six-jet quotient which annihilates both prolonged
relation images is the lowest-jet row. A graph-conormal enlargement repairs
this with an explicit integral dual cocycle. The current actual totalization
still does not emit the needed identity return blocks or the repaired row's
Roy comparison.

There is a separate integral obstruction. Comparing the literal complex with
the `a=3` consumer while preserving primitive evaluation forces a coefficient
`1/3`. Thus an integral primitive evaluation-preserving comparison cannot be
obtained from the present data. The valid integral comparison scales
evaluation by three; equivalently, the primitive comparison is a controlled
isogeny with denominator three.

```text
ACTUAL_FINITE_SKI_NORMALIZATION                         PROVED
ORDER_ZERO_RELATION_EVALUATION_DESCENT                  PROVED
POSITIVE_RAW_JET_DESCENT_FOR_ARBITRARY_RELATIONS         FALSE
GRAPH_CONORMAL_DUAL_COCYCLE_R2_H3                        PROVED
GRAPH_CONORMAL_DUAL_COCYCLE_GENERAL_r_H                  PROVED
PRIMITIVE_INTEGRAL_EVALUATION_PRESERVING_COMPARISON      FALSE
CONTROLLED_ISOGENY_COMPARISON_WITH_DENOMINATOR_3         PROVED
CONORMAL-CORRECTED_ROY-SMALL_NORMALIZED_COCYCLE           OPEN
NORMALIZED_EVALUATION_COMPATIBLE_SKI                     OPEN
SCHANUEL_PROVED                                          FALSE
```

## 2. Exact r=2, H=3 relation model

Let

```text
S=Q[U1,V1,U2,V2],
I=(p1,p2)=(V1-U1^2,V2-U2^2),
z=(3,9,3,9),
theta_i=partial_Ui+Vi partial_Vi.
```

The six jet labels through total order two are

```text
B3={(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)}.
```

Both relations vanish at `z`, so ordinary evaluation factors through `S/I`.
However,

```text
theta_1 p1(z)=3,       theta_1^2 p1(z)=7,
theta_2 p2(z)=3,       theta_2^2 p2(z)=7.
```

For ordinary jets, multiplication by a relation has evaluated prolongation

```text
J(p)[alpha,beta]
 =binom(alpha,beta) theta^(alpha-beta)p(z),
```

when `beta<=alpha`, and zero otherwise. If

```text
h=(h00,h10,h01,h20,h11,h02)
```

is a scalar row on the jet quotient, direct elimination gives

```text
h J(p1)=0 and h J(p2)=0
       iff h10=h01=h20=h11=h02=0.
```

Consequently the common left annihilator is exactly `Q e00`. Imposing
`h(E)=1` selects `h=e00` uniquely. This proves two different facts:

- lowest-jet evaluation is a valid normalized augmentation;
- no row with a positive raw jet component descends through this raw
  arbitrary-relation quotient.

The first-order value `3` already proves failure; second order is included to
test the complete `r=2,H=3` six-label packet.

## 3. Where a conormal repair would have to live

The failure above does not prove that every enlarged endpoint is impossible.
The Hasse relation totalization retains returned conormal coordinates. A row
on that larger target could have extra conormal components which cancel

```text
(theta_i p_i)(z), (theta_i^2 p_i)(z), ... .
```

Such a row must be supplied as an actual dual cocycle `epsilon_T` satisfying

```text
epsilon_T d_T=0,
epsilon_T(E)=1,
ev_S=epsilon_T M.
```

There is a canonical minimal algebraic completion. Put

```text
J=[J(p1) J(p2)],
d_graph=[J;I]: Q^12 -> Q^6 + Q^12.
```

For every prescribed ambient row `h`, the unique row with that restriction
which kills `d_graph` is

```text
H_h=(h,-hJ),                    H_h d_graph=0.          (3.1)
```

This is a direct dual calculation; it does not invoke `d_graph^2=0`. For the
six-term SKI row

```text
h=(1,2,-3,0,-2,2),
```

the two correction blocks are

```text
-hJ(p1)=(-6,0,6,0,0,0),
-hJ(p2)=(-5,6,-12,0,0,0).
```

Thus

```text
||h||_1=10,       ||q1||_1+||q2||_1=35,
||H_h||_1=45.                                      (3.2)
```

All coefficients are integral and the graph completion introduces no
denominator. The identity return block also proves minimality and uniqueness:
the dual equation is `hJ+q=0`, so necessarily `q=-hJ`.

Square-zero of the primal totalization does not construct this dual cocycle.
The existing canonical relation augmentation projects to Hasse level zero,
so it proves the first two identities only for lowest-jet evaluation. The
positive Roy row needs new conormal components, and every such component must
also be expanded into the same Waldschmidt-Roy small rows with subcritical
coefficient norm. No current supplier provides that expansion.

Formula (3.1) proves that the algebraic cancellation is soluble after
adjoining literal identity return blocks. It does not prove that the existing
actual endpoint contains those blocks. Formally adjoining `Cone(id)` changes
the based endpoint until a labelled comparison is supplied which preserves
the constant, determinant consumer and metric.

This is also why the production-Hasse coefficient row cannot be substituted.
It differentiates the coefficient variable, whereas the Roy row differentiates
the exponential-orbit function. Their supports and relation behavior differ.

## 4. Compatibility with the actual finite SKI

For every production window, the actual endpoint has the fixed certificate

```text
z_q=(1,2,-3,0,-2,2) on the first six production labels,
M_q z_q=3E_q.
```

The corresponding formal Roy-value combination is

```text
v00+2v01-3v02-2v11+2v12,
```

with coefficient `l1` norm `10`. Therefore it is quantitatively harmless if
all six `v` values are genuine rows in the same Roy halo. If a normalized
commuting square existed, it would give

```text
ev_S(z_q)=epsilon_T M_q z_q=3.
```

This is exactly the desired contradiction against a sufficiently small Roy
upper bound. But `M_q z_q=3E_q` alone does not prove that the formal Roy row
factors through `M_q`. The r=2,H=3 calculation shows the first concrete
failure of that factorization on a raw non-tangent relation quotient.

By contrast, the existing algebraic coefficient-evaluation row on the actual
finite endpoint does factor and is normalized. It is not the declared Roy
row at a general selected exponential point, so its existence supplies no
small-value estimate.

## 5. The independent denominator-three obstruction

The literal-to-consumer comparison has core differential `phi -> 3phi`.
For a primitive evaluation-preserving comparison, write its degree-zero and
degree-one scalars as `f0,f1`. Normalization gives `f0=1`, while the chain
equation gives

```text
3 f1=f0,
```

and hence `f1=1/3`. Thus no integral primitive comparison exists, already for
`phi=[1]`. There are exactly two available normalizations:

| model | comparison | evaluation |
|---|---|---|
| integral isogeny | `F1=1, F0=3` | scaled by `3` |
| primitive rational | `f1=1/3, f0=1` | preserved |

This does not obstruct the finite algebraic SKI; it determines how an eventual
same-object comparison must charge the factor `3`. It may be paid once in the
finite controlled-isogeny ledger, but it cannot be silently called a primitive
integral based equivalence.

For the explicit graph cocycle, the primitive rational normalization retains
`l1` norm `45` and has comparison denominator `3`. Clearing that denominator
gives an integral row of norm `135`, so the extra archimedean cost is exactly
`log 3`. This is one finite isogeny charge, not `3` raised to the number of
jet coordinates. The cleared row evaluates the primitive constant as `3`;
dividing back by three restores `epsilon(E)=1` over `Q`.

## 6. General r and total order H

Let

```text
B_(r,H)={alpha in N^r: |alpha|<=H-1}
```

and let `g_1,...,g_c` be a fixed based relation presentation. For commuting
integral derivations, define

```text
J_i[alpha,beta]
 =binom(alpha,beta) theta^(alpha-beta)g_i(z)
```

for `beta<=alpha`. With `J=[J_1 ... J_c]`, the same formula

```text
d_graph=[J;I],             H_h=(h,-hJ)                (6.1)
```

works for every `r,H,c`. It is integral whenever the evaluated derivative
data are integral. Over a fixed localization `Z[1/D]`, its denominators are
exactly those already present in the derivative data: the graph solve uses no
matrix inversion and creates no new denominator.

For the row norm,

```text
||H_h||_1
 <=||h||_1 (1+sum_i ||J_i||_(1->1)).                 (6.2)
```

The fixed-relation Hasse estimate gives

```text
log(1+||J_i||_(1->1))
 =O_p(H log(M+1)+H+log(H+1)).                         (6.3)
```

For fixed `r,c` and the present scales

```text
H<=N^(32/25+o(1)),       M<=N^(33/50+o(1)),
u=27/20,
```

the correction height is `o(N^u)` whenever the prescribed ambient Roy row
already has subcritical norm. The power margin is
`27/20-32/25=7/100`; logarithmic factors do not consume it.

This is a per-cocycle height statement. It does not authorize multiplying the
cost by `|B_(r,H)|`, by the number of determinant rows, or by a growing number
of relation generators. If `r`, `c`, or the relation model grows with `N`, a
new derivative-height ledger is required. Subcritical correction coefficients
also do not prove their analytic values are Roy-small; that still requires the
actual same-object comparison.

## 7. Minimal missing supplier

The next useful theorem is not another primal square-zero statement. It must
construct, on the actual forward-closed endpoint, a row `epsilon_T` and a
comparison `U_N` such that

```text
epsilon_T(E)=1,
epsilon_T d_T=0,
ev_Roy=epsilon_T M U_N,
log ||epsilon_T||_1 + log ||U_N^(+-1)||_1=o(N^u),
```

with denominator exactly assigned to the already charged finite isogeny.
Equivalently, it must solve the dual conormal cancellation equations and then
prove that the solution is a subcritical combination of raw Roy rows. The
finite audit proves that omitting the conormal correction cannot work.

## 8. Exact checker

Run

```powershell
python computations/check_t4_r2_h3_normalized_evaluation_compatible_ski.py
```

It constructs both six-by-six prolonged relation matrices, proves that their
common scalar annihilator is exactly the normalized lowest-jet line, constructs
the `18 x 12` graph target, verifies the correction norms `10+35=45`, and
checks the forced denominator `1/3` and cleared norm `135`.
