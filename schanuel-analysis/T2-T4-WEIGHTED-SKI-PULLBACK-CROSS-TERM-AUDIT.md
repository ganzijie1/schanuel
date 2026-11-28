# T2-T4 weighted SKI pullback and cross-term audit

Date: 2026-11-27

## 1. Verdict

The all-window SKI basis permits an exact weighted pullback from the finite
raw coefficient T2 packet.  It does not turn the existing seven-layer fibre
Gram or finite CommonRoy endpoint Gram into a weighted metric on the T4
source.

```text
ALL-q FINITE RAW T2 PULLBACK                         EXACT
RAW PULLBACK CONSTANT/BULK CROSS SUPPORT             23 NONZERO
RAW PULLBACK CROSS MAXIMUM                           594
B-COMPATIBLE WEIGHTED ORTHOGONAL SKI                 IMPOSSIBLE
SEVEN-LAYER 45-GRAM DIRECT FULL-SOURCE PULLBACK      RANK NO-GO
COMMONROY 34-GRAM DIRECT FULL-SOURCE PULLBACK        RANK NO-GO
WEIGHTED SAME-OBJECT ASSEMBLY MAP                    MISSING
STANDARD ORTHOGONAL GRAM CANCELLATION                REMAINS SEPARATE
GATE I / SCHANUEL                                    OPEN
MASULLO_940_PAGE_ROUTE                               EXCLUDED_FALSE_PROOF
```

The Masullo 940-page false-proof route is permanently excluded and is not a
dependency of this audit.

## 2. Minimal exact pullback which does exist

For every `q>=0`, let `a1_q` be the conormal production block and let
`P_raw,q` retain only role zero of each six-role production label.  Put

```text
U6 first row=(3,-9,0,0,-3,9),
S_raw,q=direct_sum over labels of U6.
```

Then

```text
P_raw,q S_raw,q=a1_q.                                  (2.1)
```

For the complete total endpoint define

```text
M_q=[I_9 tensor a1_q | d_K tensor I],
D_raw,q=[I_9 tensor P_raw,q | d_K tensor I],
S_q=diag(I_9 tensor S_raw,q,I),
T_q=I.
```

Equation (2.1) gives the literal all-window intertwining

```text
T_q M_q=D_raw,q S_q.                                  (2.2)
```

The finite raw T2 coefficient metric is the identity, so its exact pullback
is

```text
G_act,raw,q=S_q^T S_q.                                (2.3)
```

This is the minimal positive weighted pullback currently constructible on
the complete T4 source.  It is an index-three controlled isogeny on every
six-role label, not a unimodular identification.  At `q=2`, its oriented
rank-one quotient Gram is the already checked

```text
9*(32317/2337)=96951/779.
```

Neither (2.2) nor (2.3) identifies the raw coefficient identity metric with
the seven-layer falling/Birkhoff metric.

## 3. Cross terms in the SKI basis

Use the inclusion-natural SKI basis

```text
z,
f_j=e_j-u_jz  (j != 0),
u=c/3.
```

Only the first constant-`K` six-role block meets `z` and `u`, so the Gram
calculation is independent of `q`.  In the metric (2.3),

```text
alpha=<z,z>=198.
```

The row

```text
h_j=<z,f_j>
```

has exactly 23 nonzero entries.  In `(source index,value)` form they are

```text
(1,567),(4,189),(5,-567),
(6,18),(7,-54),(10,-18),(11,54),
(12,-27),(13,81),(16,27),(17,-81),
(18,-198),(19,594),(22,198),(23,-594),
(24,-18),(25,54),(28,18),(29,-54),
(30,18),(31,-54),(34,-18),(35,54).
```

Their gcd is 9 and their maximum absolute value is 594.  Thus the exact raw
T2 pullback is not the standard block-orthogonal metric used in the previous
SKI determinant-volume statement.  Finite determinant-line cancellation is
unchanged, but weighted Archimedean cancellation must carry this cross row.

## 4. Exact orthogonal-SKI no-go

For a positive Gram `G`, the unique vector `v` satisfying

```text
u(v)=1,
v perpendicular_G ker(u)
```

is

```text
v=G^(-1)u^T/(uG^(-1)u^T).                            (4.1)
```

For `G=S_raw^T S_raw`, exact calculation gives

```text
uG^(-1)u^T=2/9,
denominator(v)=2,
<v,v>_G=9/2.                                         (4.2)
```

However, deleting the constant target row and applying `B` gives

```text
Bv:
(t,j,r)=(0,1,0) -> 9/2,
          (1,0,1) -> 3/2,
          (1,1,1) -> 3.
```

This is nonzero for every `q>=0`.  By uniqueness in (4.1), no change of the
returned representative can simultaneously satisfy

```text
u(v)=1,  Bv=0,  v perpendicular_G ker(u).
```

Therefore the finite raw weighted pullback cannot be converted to a
block-orthogonal SKI while retaining the same literal boundary map and
returned block.  The denominator two in (4.2) is not a repair cost: even
after paying it, `Bv` remains nonzero.

## 5. Rank no-go for the currently available weighted metrics

The complete T4 source rank is

```text
n_q=372q+420.
```

A pullback `A^TGA` of a positive `m x m` Gram has rank at most `m`.  The
existing seven-layer Gram is a single `45 x 45` moving-fibre Gram.  The finite
CommonRoy endpoint Gram is `34 x 34`.  Since already `n_0=420`, neither can
give a positive definite Gram on the full T4 source through one direct map.

At `q=2`, the missing positive-kernel ranks are at least

```text
1164-45=1119  (single seven-layer fibre),
1164-34=1130  (finite CommonRoy endpoint).
```

This is a strict rank no-go, not an estimate.  It does not prohibit a growing
direct sum of seven-layer fibres; it proves that such a sum requires an
explicit assembly map and a positive form on every invisible kernel
direction.  The CommonRoy metric additionally lacks any target/basis map from
the 144-row T4 endpoint to its 34-coordinate endpoint, so matching the number
of active characters does not type an intertwiner `T`.

## 6. Minimal missing weighted field

The smallest internal T2 addition is a `WeightedSKIAssembly` consisting of

```text
A_q:F_T2,q -> W_q=direct_sum of visited Lambda45 fibres,
K_q positive on ker(A_q),
G_T2,q=A_q^T G_W,q A_q+K_q.                           (6.1)
```

The smallest external same-object addition is then based controlled maps

```text
S_q:S_actual,q -> F_T2,q,
T_q:R_actual,q -> R_T2,q,
T_q M_q=D_T2,q S_q,
T_q E_q=E_T2,q,
G_act,q=S_q^T G_T2,q S_q.                            (6.2)
```

In the SKI basis the last identity must expose, rather than discard,

```text
G_act,q=[alpha_q h_q; h_q^T K_bulk,q].               (6.3)
```

The cross field `h_q` may be set to zero only if the supplied weighted metric
proves it.  Smith factors, the finite content ratio, and the standard
orthogonal Gram do not determine it.  Equations (6.1)--(6.3), together with
the existing evaluation and once-paid denominator fields, are the minimal
data needed to make the desired weighted pullback well typed.

The current seven-layer assembly theorem gives the abstract form (6.1) for
a chain of T2 windows, but no map identifies that assembled source with this
conormal-totalized T4 family.  Hence it cannot yet instantiate (6.2).

## 7. Scope

Closed here:

```text
all-q finite raw coefficient pullback;
exact constant/bulk cross row;
fixed-H-style orthogonal-SKI no-go for that pullback;
rank obstruction for direct use of the 45- and 34-dimensional Grams.
```

Still open:

```text
actual seven-layer weighted assembly on the T4 source;
same-object S,T and evaluation maps for that assembly;
weighted cross-term and quotient-energy bounds;
subcritical return, Gate I and Schanuel.
```

## 8. Growing-assembly successor

`T2-T4-GROWING-WEIGHTED-SKI-ASSEMBLY-AUDIT.md` sharpens the missing field in
Section 6.  The abstract multi-fibre assembly and its kernel-positive
complement are valid, but the current raw coefficient-to-seven-layer route is
strictly nonlinear: the Pluecker state `(x,y) |-> x wedge y` cannot be a
linear observation of the coefficient source.  Adding fibre copies does not
repair that type error.

For any future correctly typed assembly, the SKI quotient energy is exactly

```text
alpha-hN(N^T K_bulk N)^(-1)N^T h^T,
```

where `N` spans the kernel of the bulk boundary.  At `q=2` the cross-energy
fraction is `19097/51414`; hence replacing the weighted Gram by its standard
orthogonal version changes the quotient energy substantially.  The successor
audit specifies the minimal based linearized-exterior source, transverse
complement, endpoint maps, and cross-loss bound needed to continue.

## Reproduction

```powershell
python computations/check_t2_t4_weighted_ski_pullback_cross_terms.py
```
