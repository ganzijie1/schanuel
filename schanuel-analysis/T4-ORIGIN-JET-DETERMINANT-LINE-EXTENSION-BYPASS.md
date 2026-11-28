# Origin-jet determinant-line extension bypass

Date: 2026-11-28

## 0. Verdict

Let

```text
J_s:E=Z^n -> Z^s,             F_s=ker_Z J_s,
G_s=J_s J_s^t,                Delta_s=Delta_s(J_s),
g_s=Delta_(s+1)/Delta_s,
kappa_s=j_s Pi_s j_s^t,
Pi_s=I-J_s^t G_s^(-1)J_s.
```

Give `F_s/F_(s+1)` the orthogonal quotient metric.  Its intrinsic covolume
is exactly

```text
covol(F_s/F_(s+1))=g_s/sqrt(kappa_s).               (0.1)
```

For a window of width `q`, determinant-line multiplicativity gives

```text
covol(F_T/F_(T+q))
 =product_(s=T)^(T+q-1) g_s/sqrt(kappa_s)
 =[Delta_(T+q)/Delta_T]
    sqrt(det G_T/det G_(T+q)).                       (0.2)
```

The affine extension distances `delta_s` do not occur in (0.1)--(0.2).
They measure the norm of a section viewed by itself.  If the section is
wedged with a basis of the complete deeper kernel, its kernel component
vanishes from the determinant volume.  Thus a same-object argument whose
consumer is literally the full determinant line may work directly with
(0.2), without proving `ShortGradedContentGenerators` first.

This is a routing theorem, not a Schanuel proof and not a general bypass of
the height gate.  `delta_s` remains compulsory when the construction needs:

```text
* individually short integral representatives;
* a short q-plane without the complete deeper-kernel determinant;
* a Roy-small vector subspace on which boundary rows vanish;
* coefficientwise analytic smallness after choosing a splitting.
```

In particular, (0.2) does not prove paired analytic ownership on the actual
Roy-short space.  It does show that arithmetic Riemann--Roch, Arakelov slope,
and Bost determinant methods should be asked for the intrinsic ratio (0.2)
when their downstream consumer is an exterior line; charging the extension
torsor again there would be an overcount.

```text
RANK_ONE_ORTHOGONAL_QUOTIENT_COVOLUME:              g_s/sqrt(kappa_s)
WINDOW_QUOTIENT_COVOLUME_TELESCOPES:                PROVED
BOST_EXTENSION_DISTANCE_ENTERS_FULL_DETERMINANT:    FALSE
INDIVIDUAL_SHORT_LIFTS_FOLLOW_FROM_DETERMINANT:      FALSE
ROY_PAIRED_ANALYTIC_OWNERSHIP_FROM_THIS_IDENTITY:    FALSE
SAME_OBJECT_DETERMINANT_ROUTE_MAY_BYPASS_DELTA:      TRUE
SCHANUEL_PROVED:                                     FALSE
```

## 1. Rank-one calculation

The primitive kernel lattice of a full-row-rank integer matrix satisfies

```text
covol(F_s)=sqrt(det G_s)/Delta_s.                   (1.1)
```

Schur complementation after appending `j_s` gives

```text
det G_(s+1)=det G_s * kappa_s.                      (1.2)
```

The exact graded image is `j_s(F_s)=g_s Z`.  The least-norm real lift of
its positive generator is

```text
p_s^perp=g_s Pi_s j_s^t/kappa_s,
||p_s^perp||=g_s/sqrt(kappa_s).                     (1.3)
```

Equation (1.3) is precisely the norm of the generator in the orthogonal
quotient `F_s,R/F_(s+1),R`.  Hence it proves (0.1).  Equivalently, divide
(1.1) at consecutive levels and use (1.2):

```text
covol(F_s)/covol(F_(s+1))
 =[Delta_(s+1)/Delta_s]
    sqrt(det G_s/det G_(s+1))
 =g_s/sqrt(kappa_s).                                (1.4)
```

No integral section has been chosen in this calculation.

## 2. Why the extension class disappears

Choose an integral lift `p_s in F_s` with `j_s(p_s)=g_s`.  Orthogonally,

```text
p_s=p_s^perp+x_s,        x_s in F_(s+1),R,
dist(x_s,F_(s+1))=delta_s.                           (2.1)
```

The standalone vector has minimum squared norm

```text
g_s^2/kappa_s+delta_s^2.                             (2.2)
```

But if `ell_1,...,ell_d` is a basis of `F_(s+1)`, then

```text
ell_1 wedge ... wedge ell_d wedge p_s
 =ell_1 wedge ... wedge ell_d wedge p_s^perp,        (2.3)
```

because the component `x_s` belongs to their real span.  The norm ratio in
(2.3) is exactly (1.3).  This is ordinary determinant functor
multiplicativity equipped with subspace and orthogonal quotient metrics.
The Bost--Kunnemann extension class controls the failure of an integral
section to be orthogonal; it cannot change (2.3).

A two-dimensional warning makes the distinction explicit.  Let the deep
kernel be `Z(1,0)` and take the integral lift `p_m=(m,1)`.  Its norm tends
to infinity with `m`, but

```text
det[(1,0);(m,1)]=1                                  (2.4)
```

for every `m`.  A determinant estimate therefore cannot be promoted to an
individual-lift estimate, while an individual extension charge must not be
added to a determinant line which already contains the kernel.

## 3. Window telescope

Iterating the isometric determinant identifications for

```text
0 -> F_(s+1) -> F_s -> F_s/F_(s+1) -> 0
```

gives

```text
det(F_T/F_(T+q))
 =tensor_(s=T)^(T+q-1) det(F_s/F_(s+1)).             (3.1)
```

Multiplying (0.1), using the graded-content product and telescoping (1.2),
proves (0.2).  The plateau derivative compiler remains useful for producing
an exact integral image basis, but it is not needed to define or metrize the
determinant line.

This separates two future theorem interfaces.

```text
IntrinsicAdjacentDeterminant:
  bound log([Delta_(T+q)/Delta_T]
            sqrt(det G_T/det G_(T+q)))
  on the literal quotient metric.

ShortGradedContentGenerators:
  additionally control the distinguished discriminant classes delta_s
  when actual short representatives are required.
```

The first is strictly weaker.  It is the correct input to an exterior-line
product formula only after the downstream construction is proved to retain
the entire deeper-kernel determinant on the same integral object and metric.

## 4. Reproduction

Run

```powershell
python computations/check_t4_origin_jet_determinant_line_extension_bypass.py
```

The checker verifies the consecutive and window covolume identities on
literal origin-jet matrices, the Schur telescope, and the distinction
between standalone lift norm and full determinant volume.
