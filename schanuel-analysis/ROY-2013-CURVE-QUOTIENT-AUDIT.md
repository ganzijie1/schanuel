# Roy 2013 small-value theorem versus the low-transcendence curve

## 1. Exact theorem audited

Roy's 2013 theorem for `Ga x Gm` uses the invariant derivation

```text
D_1=partial_X1+X2 partial_X2.
```

For polynomials of total degree at most `D`, coefficient norm at most
`exp(D^beta)`, and the first `3D^tau` invariant derivatives bounded by
`exp(-D^nu)`, it proves algebraicity of both coordinates under

```text
1 <= tau < 2,
beta > tau,
nu > 2+beta-tau
       +(tau-1)(2-tau)/(beta+1-tau).          (R13)
```

Primary source: D. Roy, *A small value estimate for Ga x Gm*, Mathematika 59
(2013), Theorem 1.1,
<https://doi.org/10.1112/S002557931200112X>.

The proof makes the ambient dimension visible.  Its convex-body/intersection
step chooses `T,U,D,Y` with

```text
T U = C D^2 Y,
```

and needs `C>5`.  The factor `D^2` is the Hilbert scale of degree-`D`
polynomials on the two-dimensional group.  The theorem improves direct
Philippon elimination but does not remove this scale.

## 2. Translation of the current Roy parameters

Use

```text
(t_0,s_0,u)=(1.2,1.25,1.3)
```

and take the isotropic degree parameter

```text
D=N^t_0.
```

At a fixed grid point the available derivative length and smallness become

```text
tau=s_0/t_0=25/24=1.041666...,
nu=u/t_0=13/12=1.083333....
```

Although the original coefficient height corresponds to exponent `1/t_0`,
Roy's theorem requires `beta>tau`; the hypotheses remain valid after enlarging
the height allowance and taking `beta` arbitrarily close to `tau` from above.
The right side of `(R13)` then tends to

```text
2+(tau-1)(2-tau)
 =2.039930...,
```

which exceeds `nu` by about `0.95660`.  Thus the existing theorem cannot be
applied to the Waldschmidt--Roy auxiliary sequence.

## 3. The tempting curve calculation

Under the contradiction hypothesis

```text
G(x,y)=0,
```

the degree-`D` Hilbert function of the fixed curve is `O_G(D)`, rather than
`O(D^2)`.  Formally replacing the ambient factor `D^2Y` by `D Y` changes the
limiting threshold to

```text
1+(tau-1)(2-tau)=1.039930....                 (C-heuristic)
```

The available `nu=1.083333...` would then leave a positive margin about
`0.04340`.  This is the first parameter calculation in the current approach
that falls strictly on the favorable side.

## 4. Why the formal dimension drop is invalid

For fixed grid indices `(m,n)`, the curve map used by the resultant is

```text
(U,V) -> (Z,W)=(mU+nV,2^m3^n).
```

Its image lies in the line `W=c`.  The tangent direction has zero
`W`-component, whereas the invariant vector field at `(Z,c)` is

```text
(1,c),   c!=0.
```

They are transverse.  Therefore vanishing of

```text
P,DP,...,D^(T-1)P
```

does not imply order-`T` vanishing of the restricted section on the curve.
Equivalently, `(W-c)` is not `D`-stable and its differential closure is the
unit ideal, as proved in `DISCRETE-FLOW-CURVE-MODULE.md`.

Roy's multiplicity-of-resultant estimate is precisely what creates the factor
`T` in `T U`.  Quotienting by `G` lowers the Hilbert dimension but destroys
that multiplicity mechanism.  Keeping the favorable half of the calculation
and silently retaining `T` would be invalid.

## 5. Correct sharpened target

The remaining opportunity is a **multi-map curve Chow estimate**.  Instead of
one transverse specialization, it must use the algebraic discrete maps

```text
phi_m(U,V)=(mU+V,3*2^m)
```

together with the commuting pre-specialization operators `T_U` and `D`.
It must prove that a Chow form or exterior class on `G` acquires multiplicity
comparable to the number of independent `(m,k)` conditions, while its Hilbert
cost remains `O_G(D)`.

Quantitatively, a sufficient theorem would replace the two-dimensional
balance

```text
T U > constant * D^2 Y
```

by a curve balance

```text
T_eff U > constant_G * D Y,                  (MC)
```

where `T_eff=N^(s_0+o(1))` is retained after accounting for dependencies
among the discrete maps.  The current Roy inequalities give a strict power
margin for `(MC)`.

This target is stronger than standard arithmetic Bezout but narrower than
Schanuel itself: it concerns a fixed algebraic curve, a specified family of
affine maps, and the invariant-derivative orbit of one auxiliary polynomial.
Its nonvanishing and denominator estimates remain unproved.

## 6. Jet-tuple correction to the favorable heuristic

`JET-TUPLE-NO-HILBERT-DIMENSION-DROP.md` shows that even the multi-map target
cannot obtain `(MC)` from the curve Hilbert function alone.  For
`B=deg_W P`, the operator matrix

```text
((partial_Z+j)^k)_(0<=k,j<=B)
```

has the nonzero constant Vandermonde determinant `product_(i<j)(j-i)`.
Therefore the first `B+1` specialized `D`-jets recover every `W^j` coefficient
polynomial.  Substitution `Z=mU+nV` into the curve field is injective, so this
remains true modulo `G`.  Since the Roy range has `s_0>t_1`, all these jets
are available and the effective dimension remains `N^(t_0+t_1)`, not
`N^t_0`.

Thus the numerical margin in `(C-heuristic)` is real only after discarding the
jet data that creates the multiplicity gain.  A valid multi-map Chow theorem
would need an additional nonlinear or cross-scale compression; ordinary
curve Hilbert dimension is insufficient.
