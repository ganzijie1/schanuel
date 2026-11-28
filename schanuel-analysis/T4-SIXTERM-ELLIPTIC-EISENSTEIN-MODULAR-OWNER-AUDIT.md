# T4 six-term elliptic Eisenstein modular-owner audit

## 0. Verdict

The corrected generic-fiber class

```text
eta=3{U,V}+7{t,U/V}
```

belongs to the classical three-torsion Eisenstein-symbol sector.  After the
change of scale

```text
X=c(t)^2 x,  Y=c(t)^3 y,
z=t^7/c(t)^3,  c(t)=1-8t-3t^2,
```

the elliptic fiber becomes the Tate normal form

```text
y^2+xy+z y=x^3,                                        (0.1)
```

with the rational order-three point `P=(0,0)`.  Its modular invariant is

```text
j(z)=(1-24z)^3/(z^3(1-27z)).                           (0.2)
```

The divisor diamond of the raw `{U,V}` symbol is

```text
-3[O]+6[P]-3[-P].                                      (0.3)
```

Since the elliptic dilogarithm is odd, (0.3) contributes `9 D_E(P)`;
the coefficient three in `eta` gives `27 D_E(P)`.  The correction
`{t,U/V}` has constant first entry on each fiber and zero diamond part.  Thus
`eta` is an explicit pullback of the nontrivial level-three elliptic
Eisenstein regulator, plus its required decomposable correction.

This identifies the odd-weight owner and its regulator function.  It does
not make the torsion point's Neron--Tate height positive: that height is
zero.  The remaining positive terminal must be a height of the Eisenstein
normal function paired with its dual, not the point height of `P`.

## 1. Universal level-three form

The generic Weierstrass equation is

```text
Y^2+cXY+t^7Y=X^3.
```

Substituting `X=c^2x`, `Y=c^3y` and dividing by `c^6` gives (0.1).  For
`a1=1,a3=z`, the standard invariants are

```text
c4=1-24z,
Delta=z^3(1-27z),
j=c4^3/Delta.
```

The tangent line at `(0,0)` is `y=0`, which intersects (0.1) there with
multiplicity three; hence `P` has exact order three on a smooth generic
fiber.  Equation (0.1) is the standard one-parameter moduli presentation for
an elliptic curve with a chosen point of order three.

The pullback map is nonconstant.  More strongly, in the two coefficient
family `c=1-At-bt^2`,

```text
partial_A log z = 3t/c,
partial_b log z = 3t^2/c.                              (1.1)
```

These rational functions are linearly independent over `Q`.  Thus the two
coefficient directions deform the map from the `t`-line to the modular
curve independently, even though the universal elliptic moduli space is
one-dimensional.  This is the elliptic explanation of the rank-two surface
normal-function derivative.

## 2. Regulator divisor

Let the three flexes be `O`, `P`, `Q=-P`.  The functions on the plane cubic
have divisors

```text
div(U/R)=-O+2P-Q,
div(V/R)=2O-P-Q.
```

For divisors `sum a_i[P_i]`, `sum b_j[Q_j]`, Bloch's diamond product is
`sum a_i b_j[P_i-Q_j]`.  Computing in `Z/3={O,P,Q}` gives

```text
(-1,2,-1) diamond (2,-1,-1)=(-3,6,-3).
```

Modulo the odd relation `[Q]=[-P]=-[P]` seen by the elliptic dilogarithm,
this is `9[P]`.  Hence the indecomposable elliptic regulator component of
`eta` is `27D_E(P)`.

At the cusp `z->0`, the level-three torsion regulator has a nonzero
root-of-unity dilogarithm limit.  Equivalently, it is the standard
nontrivial level-three Eisenstein regulator section.  This is consistent
with, and independently supported by, the already proved nonzero rank-two
derivative of `eta cup {t}`.

Primary references for this identification and regulator formalism are:

- Doran--Kerr, *Algebraic K-theory of toric hypersurfaces*, especially the
  comparison with Beilinson Eisenstein symbols,
  <https://arxiv.org/abs/0809.4669>;
- R. Ross, *K2 of elliptic curves with sufficient torsion over Q*,
  <https://www.numdam.org/article/CM_1992__81_2_211_0.pdf>.

## 3. Remaining height gate

The new identification supplies:

```text
GENERIC_INTEGRAL_K2_CLASS:              eta
UNIVERSAL_MODULAR_OWNER:                Gamma_1(3) Eisenstein sector
ELLIPTIC_REGULATOR_COMPONENT:           27 D_E(P)
TWO_PARAMETER_MAP_VARIATION:            rank two
```

It does not supply:

1. vertical extension and admissibility at all singular fibers;
2. the dual Eisenstein normal function as one integral all-place object;
3. a sign-positive canonical height on the two coefficient variations;
4. exact nonarchimedean local terms and a normalized lower eigenvalue; or
5. the same-object top-symmetric theta/CommonRoy evaluation.

The rational point `P` is torsion, so its ordinary Neron--Tate height is
exactly zero.  Any proof using a positive elliptic height must use the
Eisenstein extension/biextension, not silently replace it by the point
height.

```text
ELLIPTIC_EISENSTEIN_OWNER:              EXPLICIT
ELLIPTIC_EISENSTEIN_REGULATOR_NONZERO:  YES
TORSION_POINT_NERON_TATE_HEIGHT:        ZERO
DUAL_NORMAL_FUNCTION_HEIGHT:            OPEN
SCHANUEL_PROVED:                        FALSE
```

## 4. Reproducibility

Run

```text
python computations/check_t4_sixterm_elliptic_eisenstein_modular_owner.py
```

The checker verifies the universal scaling, modular invariant, two
independent coefficient-map derivatives and the exact divisor diamond.
