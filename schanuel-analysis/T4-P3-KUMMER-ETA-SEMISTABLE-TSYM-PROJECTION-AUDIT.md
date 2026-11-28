# p=3 Kummer--eta semistable and TSym projection audit

Date: 2026-11-27

## Verdict

The Kummer motive `M(3)=[Z -> G_m]` has a minimal two-dimensional
semistable realization at `p=3` in which

```text
log_3(3)=0                 lives in the Hodge filtration,
ord_3(3)=1                lives in the monodromy N.
```

Thus the two values coexist without contradiction.  In the covariant
convention `D_st(Q_3(1))` has Frobenius `3^-1`; with basis `(u,v)`, where
`u` lifts the `Q_3(0)` quotient and `v` spans `Q_3(1)`, one may write

```text
phi(u)=u,          phi(v)=3^-1 v,
N(u)=v,            N(v)=0,
Fil^0 D_dR=Q_3 (u+log_3(3)v)=Q_3 u,
Fil^-1 D_dR=D_dR,  Fil^1 D_dR=0.                    (1)
```

The identity `N phi=3 phi N` holds.  Changing the logarithm branch changes
the displayed filtered lift to `u+c v`; it does not remove the
branch-independent monodromy coefficient `ord_3(3)=1`.

This module is a valid missing local owner, but it does not close the
coefficient-Wronskian-to-Tate comparison.  The determinant of every
`TSym^A M(3)` is already the pure Tate line

```text
det(TSym^A M(3)) = Q_3(A(A+1)/2),                    (2)
```

and its period determinant is independent of the off-diagonal logarithm.
Taking determinants therefore **forgets exactly the extension coordinate
needed by the Roy value**.  Tensoring it with the eta `TSym^h` determinant
creates a larger explicit Tate line and computable indices, but no map whose
period is the log-dependent Roy Wronskian.

The `I_21` chain

```text
N_t(e_0)=7b,        N_t(b)=21a,       N_t^2(e_0)=147a
```

is presently geometric `t`-adic monodromy data, not a complete arithmetic
`(phi,N,Fil)` module at `(3,t=0)`.  It may be tensored formally with (1) as
a two-log-direction module, but a semistable/log-syntomic realization and
integral comparison at the two-dimensional intersection are still missing.

```text
P3_KUMMER_MINIMAL_(PHI,N,FIL):                 EXPLICIT
LOG_ZERO_AND_ORD_ONE_COMPATIBLE:               TRUE
TSYM_A_KUMMER_DETERMINANT:                     Q_3(A(A+1)/2)
KUMMER_ORDINARY_MONODROMY_TOP_INDEX:            A!
KUMMER_DIVIDED_MONODROMY_TOP_INDEX:             1
ETA_I21_N_SQUARED_COEFFICIENT:                  147
ETA_I21_PRIMITIVE_NORM:                         1029
TWO_DIRECTION_FORMAL_TENSOR:                    AVAILABLE
INTERSECTION_LOG_SYNTOMIC_(PHI,N,FIL):          OPEN
TENSOR_DETERMINANT_TATE_LINE:                   EXPLICIT
DETERMINANT_RETAINS_LOG3_EXTENSION:             FALSE
ROY_WRONSKIAN_SAME_RATIONAL_SECTION:            NOT FORMED
SCHANUEL_PROVED:                                FALSE
```

## 1. Minimal Kummer semistable module

The Kummer class of `q in Q_3^x` decomposes into two local coordinates:

```text
(log_3(q),ord_3(q)).
```

For a unit, the second coordinate vanishes and the extension is crystalline.
For `q=3`, the standard logarithm branch gives `(0,1)`: the extension is
semistable and noncrystalline.  Formula (1) is the smallest filtered
`(phi,N)` module that records both facts.

The filtration alone would see a split-looking lift `Fil^0=Q_3u`.  It is
incorrect to infer that the representation is split: `N(u)=v` is nonzero.
Conversely, replacing `N` by zero and retaining only `log_3(3)=0` loses the
Kummer class completely.

The sign of `N(u)` depends on basis and reciprocity conventions.  Its
primitive absolute coefficient is `ord_3(3)=1`; all determinant and index
statements below are unchanged by the sign.

## 2. Symmetric tensors and exact integral cost

Use the divided symmetric basis

```text
e_i=u^[A-i] v^[i],                 0<=i<=A.
```

Then

```text
phi(e_i)=3^-i e_i,
N(e_i)=(i+1)e_(i+1),
N^[r](e_i)=binom(i+r,r)e_(i+r),    N^[r]=N^r/r!.      (3)
```

Consequently

```text
det(phi | TSym^A)=3^(-A(A+1)/2),
N^A(e_0)=A! e_A,
N^[A](e_0)=e_A.                                          (4)
```

The ordinary top monodromy map has lattice index `A!`; the divided-power
top map has index one on the divided symmetric lattice.  Comparing this
lattice with ordinary polynomial symmetric powers reintroduces

```text
I_A=product_(i=0)^A binom(A,i).                          (5)
```

Thus divided monodromy is integral only when its divided-power lattice is
kept throughout.  It does not authorize division by factorials on the
ordinary Roy coefficient lattice.

## 3. Tensoring with the eta determinant

Let

```text
K_A=TSym^A M(3),              rank(K_A)=A+1,
E_h=TSym^h H^1(E)(2),         rank(E_h)=h+1.
```

The known pure determinant lines are

```text
det K_A = Q(A(A+1)/2),
det E_h = Q(3h(h+1)/2).
```

Therefore

```text
det(K_A tensor E_h)
 =Q(((h+1)A(A+1)+3(A+1)h(h+1))/2).                  (6)
```

If the eta derivative matrix is the audited matrix `C` with
`SNF(C)=(1,168)`, its action on `E_h` has determinant

```text
168^(h(h+1)/2).
```

On the tensor determinant this cost is repeated `A+1` times:

```text
168^((A+1)h(h+1)/2).                                (7)
```

Likewise the ordinary Kummer top-monodromy index repeated across `E_h` is

```text
(A!)^(h+1),                                          (8)
```

while a `TSym^h -> Sym^h` eta lattice comparison contributes
`I_h^(A+1)`.  Equations (5), (7) and (8) are the exact Smith/determinant
charges; tensoring does not make them disappear.

At synchronized `A,h=O(N^(3/5))`, their logarithms are at most
`O((A+1)h^2+(h+1)A log A)`.  If both `A` and `h` independently grow like
`N^(3/5)`, the first term has exponent `9/5`, exceeding the current
`27/20` budget.  Hence a second growing Kummer symmetric degree is not a
free repair.  Keeping `A` bounded leaves the eta quadratic exponent `6/5`.

## 4. Two monodromy directions at `(3,t=0)`

Before an arithmetic intersection model is built, the honest formal object
has two separate commuting operators:

```text
N_3=N_K tensor 1,             N_t=1 tensor N_eta.
```

On the six-dimensional tensor of the minimal Kummer and eta chains,

```text
N_3 N_t^2(u tensor e_0)=147 v tensor a.              (9)
```

This records a possible mixed corner term.  It is not yet a local height or
a syntomic projection.  To promote it to one requires a log-smooth model
over `Z_3[[t]]`, commuting Frobenius with both log directions, a Hodge
filtration, and one integral Hyodo--Kato/syntomic lattice.

There is an important type warning.  The displayed eta matrix is known from
geometric cusp monodromy and the motivic tame winding.  Assigning arbitrary
Frobenius eigenvalues to `(e_0,b,a)` need not satisfy `N phi=3 phi N`.
Therefore it cannot simply be appended to (1) and called a weakly admissible
`(phi,N,Fil)` module.  Constructing that arithmetic enhancement is exactly
the unresolved intersection problem.

## 5. Why the determinant cannot be the Roy section

Write the Kummer period matrix schematically as

```text
P_K=[[1,L],[0,T]],          L=log 3,  T=2 pi i
```

at the complex place, with the corresponding semistable period matrix at
`p=3`.  Then

```text
det P_K=T,
det(TSym^A P_K)=T^(A(A+1)/2).                         (10)
```

The extension coordinate `L` cancels from every determinant.  The same is
true after tensoring with the eta determinant: (6) gives a pure Tate period
whose exponent is fixed by ranks and twists, not by the Roy polynomial.

The coefficient Wronskian instead contains `q(log 3,3)^H` and generally
varies nontrivially with `L`.  Hence no equality between it and (10) can be
deduced from determinant functoriality.  To retain `L`, one must use a
specific matrix coefficient or mixed minor of the Kummer period matrix.
Such a minor is an extension period, not a rational section of the pure
Tate determinant line.  A rational pure-Tate projection would require a
new motivic morphism, and a non-split extension has no canonical rational
splitting supplying it.

Thus the formal tensor construction supplies:

```text
same local owner for log/ord:       yes;
explicit target Tate line:          yes;
explicit determinant/Smith costs:   yes;
same rational Roy/eta section:      no.
```

## 6. Minimal remaining theorem

A successful repair must construct an `I_21` logarithmic syntomic object
over `Z_3[[t]]` and a rational morphism

```text
RoyKummerEtaProjection_N:
  actual Roy/Rees determinant construction on M(3) tensor E_eta
    -> Q(3h(h+1)/2)
```

such that its complex matrix coefficient is the literal ordinary
Wronskian, its `p=3` realization uses both `Fil` and `N_3`, its cusp
realization gives `N_t^2=147`, and its integral lattice pays (5), (7), (8)
and the two-dimensional intersection index exactly once.  Neither the
existence of the Kummer module (1) nor the abstract Tate identity (6)
constructs this morphism.

## 7. Reproduction

Run

```text
python computations/check_t4_p3_kummer_eta_semistable_tsym_projection.py
```

The checker verifies `N phi=3 phi N`, formulas (2)--(10), the commuting
two-monodromy tensor and the growth exponents.
