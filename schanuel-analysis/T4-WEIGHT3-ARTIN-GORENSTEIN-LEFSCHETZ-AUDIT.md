# T4 weight-three Artin--Gorenstein Lefschetz audit

## 0. Result

The missing graded rank vector `(1,2,2,1)` has an exact algebraic model.  Let

```text
F(X,Y) = X^3 + Y^3
```

and take its apolar Artin--Gorenstein algebra.  With differential generators
`u,v`, it has bases

```text
A0 = <1>,  A1 = <u,v>,  A2 = <u^2,v^2>,  A3 = <u^3=v^3>,
```

because `uv=0` and `u^3-v^3=0`.  Hence its Hilbert vector is exactly
`(1,2,2,1)`.  For `L=a u+b v`, multiplication `A1 -> A2` is

```text
M_L = diag(a,b).
```

At `a=log(2), b=log(3)` this is positive definite and strong Lefschetz.
Thus the four-step type is algebraically coherent.

It does not supply the missing strict arithmetic polarization.  The form and
its support are the same multiplication operator.  Charging the operator
norm gives

```text
beta = sigma_min(M_L)/||M_L|| = log(2)/log(3) < 1.
```

For any real matrix obtained from the same Lefschetz multiplication, the
universal inequality `sigma_min(M)<=||M||` gives `beta<=1`; equality is only
the tight scalar case.  Taking `L=u+v` gives the identity and reaches exactly
one, not a strict surplus.  Replacing `M_L` by `M_L^t M_L` is the already
excluded same-owner Gram square.

## 1. Exact apolar algebra

Let `Q[u,v]` act on `Q[X,Y]` by differentiation.  The annihilator of `F`
contains

```text
uv, u^3-v^3, u^4, v^4.
```

These relations give the displayed basis and dimensions.  Socle evaluation
identifies both `u^3` and `v^3` with the same top generator.  The perfect
Gorenstein pairing `Ai x A(3-i) -> A3` has identity matrix between
`A1=<u,v>` and `A2=<u^2,v^2>`.

Multiplication by `L=a u+b v` sends

```text
u |-> a u^2,
v |-> b v^2.
```

The corresponding Lefschetz bilinear form on `A1` is `diag(a,b)`.  Its
determinant `ab` agrees, up to the conventional nonzero scalar, with the
Hessian criterion for the binary cubic.  This is the standard
Macaulay-inverse-system/strong-Lefschetz mechanism.

## 2. Why this is not yet a motivic owner

The algebra is a formal Poincare-duality completion.  It does not construct
two classes in `Ext^1(Q(0),Q(2))`, two higher cycles, a regulator lattice or
local height data.  In the mixed-Tate Lie coalgebra over `Q`, the two-label
degree-two free-Lie space still has dimension one.  The two vectors
`u^2,v^2` here are decomposable symmetric powers, not two new primitive
weight-two motivic owners.

Symmetric powers of Kummer motives are genuine mixed-Tate constructions, but
their projectors use the symmetric-group averaging denominators.  Passing to
divided powers can restore integral lattices only by recording the factorial
indices.  Neither presentation changes the same-owner norm inequality.

Therefore the Artin--Gorenstein construction is useful as an exact model of
the required four-step shape and as a design test, but it cannot be entered
as the independent form `q3` in the Schanuel ledger.

## 3. Machine-readable status

```text
APOLAR_HILBERT_VECTOR: (1,2,2,1)
APOLAR_A1_A2_PAIRING_RANK: 2
LOG_POINT_LEFSCHETZ_MATRIX: diag(log(2),log(3))
LOG_POINT_LEFSCHETZ_POSITIVE_DEFINITE: TRUE
LOG_POINT_SAME_OWNER_BETA: log(2)/log(3)
LOG_POINT_SAME_OWNER_BETA_LT_ONE: TRUE
FIXED_TIGHT_LEFSCHETZ_BETA: 1
INDEPENDENT_ARITHMETIC_OWNER: NOT_CONSTRUCTED
STRICT_TERMINAL_SURPLUS: FALSE
SCHANUEL_PROVED: FALSE
```

## 4. Sources

- T. Maeno and J. Watanabe, *Lefschetz Elements of Artinian Gorenstein
  Algebras and Hessians of Homogeneous Polynomials*, Illinois J. Math. 53
  (2009), arXiv:0903.3581.
- M. Marcolli, *Feynman Motives*, the discussion of logarithmic/Kummer
  motives and rational symmetric powers `Log^n=Sym^n(K)`:
  https://www.claymath.org/library/proceedings/cmip011c.pdf

## 5. Reproduction

Run

```text
python computations/check_t4_weight3_artin_gorenstein_lefschetz.py
```

The checker verifies the quotient multiplication, perfect pairing,
Lefschetz matrix and exact support-normalized inequality.
