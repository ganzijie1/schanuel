# Relative unit-step orbit calculus

## 0. Purpose

The first finite MOHP attempt failed because the Roy production target uses
`U` as a polynomial coordinate while the spectral bridge specialized `U` to
an integer step.  The repair is to retain `U` over the base ring and use a
relative lowering operator.  This note proves the exact algebraic identities;
it does not yet construct nonzero relative orbit homology or Schanuel.

## 1. Formal orbit step

Work over `R=Z[U,V]` on bounded bidegree polynomials in `Z,W`.  Define

```text
S_U P(Z,W)=P(Z+U,2W),
L=partial_Z+W partial_W,
delta_U=U partial_Z.                                  (1.1)
```

Then `S_U`, `L`, and `delta_U` commute.  On the `W`-degree-`j` block,

```text
S_U=2^j exp(delta_U).                                 (1.2)
```

Thus the terminating block logarithm recovers `delta_U` integrally over the
formal base up to the ordinary denominators `1,...,A`; it does not divide by
the coordinate `U`.

## 2. Literal Roy orbit identity

Define the actual labelled node evaluation

```text
ev_m(P)=P(mU+V,3*2^m).                                (2.1)
```

Direct substitution gives

```text
ev_(m+1)(P)=ev_m(S_U P),
ev_m(L^k P)=ev_0(S_U^m L^k P).                        (2.2)
```

Therefore every emitted Roy production column `(m,k,1)` has the literal
pre-evaluation orbit representative

```text
q_(m,k)=S_U^m L^k P                                  (2.3)
```

under the same selected coefficient vector.  This supplies a genuine based
source dictionary before relation reduction; it is not an abstract Smith
map.  Relation multipliers and saturation still have to be included in the
target complex.

## 3. Relative Hasse jets

For `i>=0`, put

```text
J_i^U=(delta_U^i)/i! = U^i partial_Z^i/i!.            (3.1)
```

At the affine nodes `Z=mU+V`, these are the ordinary Hasse jets in the
normalized coordinate `X=(Z-V)/U`, without adjoining `X` to the integral
base.  Translation satisfies

```text
S_U=exp(delta_U),       S_U-1=Delta_U,
delta_U=log(1+Delta_U)                                (3.2)
```

on every bounded-degree block.

After specialization to a DVR in which the image of `U` is a unit, the
affine change `Z=V+UX` is integral and invertible.  Hence the relative Hasse
lattice, its saturation, Smith factors, marked Fitting line, and Tor data are
isomorphic to the ordinary consecutive-node Hasse objects.  If `U` is not a
unit, its valuation is an additional owner and no such identification is
claimed.

## 4. What this repairs and what it does not

The formal construction repairs the earliest type error in the fixed-step
prototype:

```text
production coordinate U = orbit translation coordinate U.              (4.1)
```

It also emits the natural pre-evaluation Roy source map `(m,k)->q_(m,k)`.
However, the naive evaluation complex over `R` is surjective because the
constant polynomial is present, so its degree-zero cokernel is zero.  A
nonzero MOHP must instead use a relative edge or mapping-cone orbit complex
which remembers the change from nodes `0,...,B-1` to `0,...,B`, together with
the same saturation and marked terminal character used by REMBT.

The remaining construction target is therefore

```text
RelativeOrbitEdge(P,U,V):
  C_O = relative saturated orbit-jet complex for adjoining one Roy node;
  g   = map induced by (2.3), including relation multipliers;
  f   = relative-Hasse map induced by the unit-chart identification;
  mark images agree and remain nonzero in H(C_O).       (4.2)
```

Existence of (4.2), a uniform unit chart, the missing high jets, and Roy
smallness on the relative edge remain open.

```text
FORMAL_SCALE_TRANSLATION_OVER_ZUV: PROVED
ROY_NODE_SHIFT_EQUALS_FORMAL_ORBIT_STEP: PROVED
ROY_LOWERING_COMMUTES_WITH_FORMAL_ORBIT_STEP: PROVED
RELATIVE_HASSE_LOG_DIFFERENCE_IDENTITY: PROVED
UNIT_U_SPECIALIZATION_RECOVERS_ORDINARY_HASSE_OBJECT: PROVED
PREEVALUATION_ROY_SOURCE_DICTIONARY: EMITTED
NAIVE_FORMAL_EVALUATION_COKERNEL_NONZERO: FALSE
RELATIVE_ORBIT_EDGE_COMPLEX_WITH_NONZERO_MARK: OPEN
SCHANUEL_PROVED: FALSE
```
