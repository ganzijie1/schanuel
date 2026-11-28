# T4 Pade/theta-chain anisotropic bridge audit

Date: 2026-11-27

## 0. Verdict

The diagonal Pade pair for `log(1+X)` is a genuine two-coordinate
finite/archimedean bridge: its high Taylor contact gives the required
finite congruence, while its analytic remainder compares the same rational
row with the real logarithm.  It does not extend to the full moment row by
the natural symmetric-power construction at an admissible cost.

If `x=U/V` is the rational ratio supplied by any same-character row, the
proved aggregate Pade lower bound is

```text
log H(x)>=(1/2-o(1))T log p.                         (0.1)
```

The degree-`A` symmetric-power moment row is

```text
(V^A,V^(A-1)U,...,U^A),
```

so its projective height is exactly `H(x)^A`.  Hence

```text
log H(moment row)>=(A/2-o(A))T log p.                (0.2)
```

This is supercritical relative to a finite gain of order `T log p`.
Equivalently, for every `G in GL_2`,

```text
det Sym^A(G)=det(G)^(A(A+1)/2).                      (0.3)
```

Thus a functorial theta chain obtained merely by applying symmetric powers
to the scalar Pade bridge multiplies, rather than amortizes, its determinant
cost.

```text
SCALAR_PADE_SAME_OBJECT_BRIDGE:                    PROVED
SYMMETRIC_POWER_DETERMINANT_EXPONENT:              A(A+1)/2
SYMMETRIC_POWER_MOMENT_HEIGHT:                     H(x)^A
FUNCTORIAL_PADE_THETA_LIFT_SUBCRITICAL:            IMPOSSIBLE
NONFUNCTORIAL_HERMITE_PADE_BOUNDARY_FRAME:         OPEN
SCHANUEL_PROVED:                                   FALSE
```

## 1. What the scalar bridge really supplies

For consecutive diagonal Pade pairs `(P_s,Q_s)`, high contact at zero and
the exact cross determinant give

```text
Q_s(X)log(1+X)-P_s(X)=O(X^(2s+1)),
P_sQ_(s+1)-P_(s+1)Q_s=-2X^(2s+1)/(s+1).
```

At an integer level `X=p`, the first identity is simultaneously a
`p`-adic congruence and an archimedean approximation statement.  The second
identity supplies nonvanishing.  This is structurally the right kind of
same-object bridge, but only for the two-dimensional span of `1,log(1+p)`.

## 2. Why the natural multilevel lift fails

Let `G` act on a two-dimensional space with eigenvalues `lambda,mu`.
Its action on homogeneous polynomials of degree `A` has eigenvalues
`lambda^(A-i)mu^i`, `0<=i<=A`.  Their product is

```text
(lambda mu)^(sum_(i=0)^A i)
 =det(G)^(A(A+1)/2),
```

which proves (0.3); polynomial continuation removes the diagonalizability
assumption.  On the rational moment line this is the elementary identity
`H(1,x,...,x^A)=H(x)^A`.

The current active scale has `A=N^(6/5+o(1))`, so (0.2) exceeds the entire
finite divisor by a growing factor.  Splitting the symmetric power into
successive degree-one steps does not change its determinant or projective
height and therefore does not repair the ledger.

## 3. The remaining nonfunctorial target

The only Pade-type route not covered by this no-go is a genuinely
nonfunctorial simultaneous frame.  It must approximate the required
`r-A` boundary directions directly rather than factor through one rational
number `x` and its powers.  A usable statement must provide:

```text
NonfunctorialHermitePadeBoundaryFrame(N):
  one labelled rational/integral frame on the actual boundary module;
  finite contact matching the selected derivative characters;
  an anisotropic Roy bound for the same frame at every infinite place;
  nonzero exterior rank at least r-A;
  total denominator, index and determinant loss below the finite gain.
```

Known fixed-dimension simultaneous logarithm-power approximants do not
supply uniform estimates when `A,B,T` all grow at the Roy scales.  This
interface is therefore open, not a consequence of the scalar Pade pair.

## 4. Reproduction

Run:

```powershell
python computations/check_t4_pade_theta_chain_anisotropic_bridge.py
```

