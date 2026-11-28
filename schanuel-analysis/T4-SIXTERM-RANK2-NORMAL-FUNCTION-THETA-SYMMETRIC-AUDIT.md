# T4 rank-two normal-function theta symmetric-power audit

## 0. Verdict

The proved rank-two derivative of the coordinate normal function gives an
exact, nonformal source for a multi-level theta multiplicity layer, but only
after taking a genuine symmetric tensor realization.  In the primitive
circuit basis the integral first layer has matrix

```text
C = diag(8,3) [[-2,1],[1,3]] = [[-16,8],[3,9]],
SNF(C)=(1,168).
```

For every `h>=0`, the top symmetric layer has

```text
rank Sym^h(C) = h+1,
SNF(Sym^h(C)) = (1,168,168^2,...,168^h),
det Sym^h(C) = 168^(h(h+1)/2).
```

Thus one top layer produces linear multiplicity `h+1` with quadratic total
log-index.  At the current depth `h=N^(33/50+o(1))`, that cost has exponent

```text
2*(33/50)=33/25 < 27/20,
```

leaving the same narrow exponent margin `3/100` found in the theta budget.
By contrast, retaining every layer from zero through `h` has quadratic rank
but cubic log-index, with exponent `3*(33/50)>27/20`; it is inadmissible.

This closes the algebraic principal-symbol and Smith-index parts of a top
symmetric theta lift.  It does not prove that ordinary Gauss--Manin jets are
independent: those remain in one fixed finite-rank cohomology group.  A valid
implementation must use the actual motivic/syntomic symmetric tensor owner,
transport its integral lattice at every place, and map that same top layer
to the CommonRoy certificate.

## 1. First layer

For

```text
P_(A,b)=AZ+bYZ^2-1-XY^4Z^7+X^-1-Y^-1,
```

Doran--Kerr's infinitesimal formula gives, in coefficient logarithmic
coordinates,

```text
nabla AJ({X,Y,Z}) = A du tensor omega_p + b dv tensor omega_q.
```

At `(8,3)` this is `D=diag(8,3)`.  Primitive circuit coordinates compare to
`(u,v)` by

```text
M=[[-2,1],[1,3]],  SNF(M)=(1,7).
```

Consequently

```text
C=D M=[[-16,8],[3,9]],
gcd(entries(C))=1,
det(C)=-168,
SNF(C)=(1,168).
```

The factor `168=7*8*3` separates the primitive circuit index from the two
integral coefficient scalings.  Renormalizing the residue-form basis can
remove `diag(8,3)` over `Q`, but not from the integral all-place ledger.

## 2. Symmetric powers

If integer matrices are unimodularly equivalent, their symmetric powers are
also integrally unimodularly equivalent.  Since `C` has Smith form
`diag(1,168)`, on the monomial basis of `Sym^h Z^2` one obtains

```text
Sym^h diag(1,168)
  = diag(1,168,168^2,...,168^h).
```

This proves the Smith formula for every `h`, not merely for a finite scan.
The determinant exponent is

```text
0+1+...+h = h(h+1)/2.
```

For the direct sum of all levels `0<=k<=h`,

```text
rank = sum_(k=0)^h (k+1) = (h+1)(h+2)/2,
index exponent = sum_(k=0)^h k(k+1)/2
               = h(h+1)(h+2)/6.
```

Hence full-prefix retention pays cubic index.  The top-level-only packet is
the unique minimal choice compatible with the current `N^(27/20)` height
budget.

## 3. Ordinary jets versus tensor theta layers

The identity above concerns a genuine symmetric tensor realization of the
rank-two owner.  It must not be replaced by the list

```text
nabla_u^i nabla_v^(h-i) AJ(xi),  0<=i<=h,
```

inside the original `H^2`: the Gauss--Manin D-module has fixed finite rank,
and Picard--Fuchs relations eventually make ordinary derivatives dependent.

The tensor construction is different.  Its associated graded is
`Sym^h(H^(2,0))`, and the principal symbol is literally `Sym^h(C)`, hence
has rank `h+1`.  To use it arithmetically one must construct

```text
Sym^h(E_xi), Sym^h(E_xi,syn), Sym^h(E_xi,dR)
```

with compatible Betti, de Rham and syntomic lattices.  Tensor powers also
raise motivic weight and local conductor.  The displayed Smith calculation
charges only the known circuit/coefficient comparison, not those additional
realization costs.

## 4. Gate consequences

The result upgrades the theta interface as follows.

```text
RANK2_FIRST_NORMAL_FUNCTION_SYMBOL:             PROVED
TOP_SYMMETRIC_PRINCIPAL_SYMBOL_RANK_H_PLUS_ONE:  PROVED
TOP_SYMMETRIC_SMITH_FACTORS:                     (168^j)_(j=0..h)
TOP_LAYER_INDEX_EXPONENT:                        2 rho = 33/25
FULL_PREFIX_INDEX_EXPONENT:                      3 rho = 99/50
TOP_LAYER_WITHIN_CURRENT_HEIGHT_EXPONENT:        YES, margin 3/100
FULL_PREFIX_WITHIN_CURRENT_HEIGHT_EXPONENT:      NO
INTEGRAL_MOTIVIC_SYMMETRIC_OWNER:                OPEN
ALL_PLACE_TENSOR_REALIZATION:                    OPEN
COMMONROY_TOP_LAYER_EVALUATION_IDENTITY:         OPEN
SCHANUEL_PROVED:                                 FALSE
```

## 5. Reproducibility

Run

```text
python computations/check_t4_sixterm_rank2_normal_function_theta_symmetric.py
```

The checker verifies the first Smith form, constructs symmetric powers for
small levels as a regression test, and checks the closed all-level rank,
determinant and exponent formulas.
