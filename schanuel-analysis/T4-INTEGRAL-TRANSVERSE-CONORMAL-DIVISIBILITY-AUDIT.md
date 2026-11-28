# T4 integral transverse conormal divisibility audit

Date: 2026-11-27

## 1. Verdict

Let `S` be an integral algebra, `p` a horizontal prime, `R=S/p`, and assume
after the fixed generic-LCI localization that the canonical multiplication
map is an isomorphism

```text
mu: Sym_R(p/p^2) -> gr_p(S).                          (1.1)
```

For an integral derivation `delta:S->S`, the first conormal functional

```text
kappa:p/p^2 -> R,       [f] |-> delta(f) mod p        (1.2)
```

is integral.  Its symmetric algebra extension, transported through (1.1),
gives one graded integral algebra map

```text
Rho:gr_p(S) -> R[t],
Rho_h:p^h/p^(h+1) -> R t^h.                           (1.3)
```

On the degree-`h` part it satisfies the exact identity

```text
delta^h(g) mod p = h! rho_h([g]),       g in p^h.     (1.4)
```

Thus the apparent division by `h!` is exact integral divisibility on the
LCI conormal associated graded.  It is not an additional denominator there,
and it need not be paid from the finite-Hasse factorial budget.

This does **not** prove the requested same-owner bridge.  The ambient divided
operator `delta^h/h!` need not preserve the integral Roy coefficient lattice,
even when the transverse scalar is the unit `u=1`.  Therefore (1.3) cannot be
identified with the existing finite-window Hasse rows without a restricted,
based factorization of the actual endpoint through `gr_p(S)`.

Moreover, if `u=kappa([f])` is nonzero but not a unit, the principal line
maps by `f^h |-> u^h t^h`.  Inverting `u` creates the cumulative determinant
denominator

```text
u^(-sum_(h=0)^(H-1) h)=u^(-H(H-1)/2),                (1.5)
```

not a fixed-cost integral isomorphism.  Avoiding that inversion retains an
integral nonzero map over a domain, but its cokernel still has `u^h`-torsion.

```text
INTEGRAL_LCI_GRADED_CONORMAL_READOUT:                 PROVED
CONORMAL_FACTORIAL_EXACT_DIVISIBILITY:                PROVED
NEW_FACTORIAL_DENOMINATOR_ON_CONORMAL_GRADE:          FALSE
AMBIENT_DIVIDED_DERIVATION_IS_INTEGRAL:               FALSE_IN_GENERAL
AUTOMATIC_FINITE_WINDOW_SAME_OWNER_CANCELLATION:      FALSE
PRINCIPAL_LINE_LOCALIZATION_HAS_FIXED_INTEGRAL_COST:  FALSE_IN_GENERAL
RESTRICTED_ROY_GRADED_LATTICE_FACTORIZATION:          OPEN
INTEGRAL_TRANSVERSE_HASSE_OWNER_BRIDGE:               PARTIAL_GRADED_ONLY
SCHANUEL_PROVED:                                      FALSE
```

## 2. Integral construction without division

The map `kappa` is `R`-linear.  Indeed, for `a in S` and `f in p`,

```text
delta(af)=a delta(f)+delta(a)f = a delta(f) mod p.
```

It therefore extends uniquely to the graded `R`-algebra map

```text
Sym_R(kappa):Sym_R(p/p^2) -> R[t],
[f_1]...[f_h] |-> product_i kappa([f_i]) t^h.         (2.1)
```

Composing with `mu^(-1)` proves (1.3) over the integral base.  There is no
division operation in this definition.

For a decomposable element, iterated Leibniz shows that modulo `p` only the
terms differentiating every one of the `h` ideal factors once can survive.
There are exactly `h!` such assignments.  This proves (1.4) on products;
(1.1) proves it on the entire grade.  If `R` is torsion-free over `Z`, (1.4)
also characterizes `rho_h` uniquely as the exact quotient.  In positive
characteristic it does not: `h! rho_h` can vanish while `rho_h` is nonzero,
so the symmetric-algebra definition, rather than formal division, is
essential.

Equivalently, `Rho` is a strict graded lattice map for the `p`-adic Rees
associated graded.  This closes the integral algebraic portion of the
principal-line return after the generic-LCI localization.

### 2.1 Exact finite principal-flag lattice identity

There is also a finite, ungraded matrix form of the divisibility.  Fix
`f in p`, put `u=delta(f) mod p`, and for `0<=i,j<H` set

```text
A_H(i,j)=delta^i(f^j) mod p.                          (2.2)
```

If `i<j`, this is zero.  If `i>=j`, the iterated Leibniz formula modulo `p`
contains only distributions in which all `j` identical factors are hit.
Its resulting partial Bell polynomial has a factor `j!`.  Consequently

```text
A_H=B_H diag(0!,1!,...,(H-1)!),                      (2.3)
B_H integral lower triangular,   B_H(j,j)=u^j.       (2.4)
```

When `u` is a unit, `B_H` is a based integral automorphism.  Thus the
factorial is exactly one copy of the source principal-flag index.  For the
unit model (3.1), `B_H(i,j)` is the Stirling number of the second kind
`S(i,j)`, so this is a literal unitriangular integer factorization at every
finite prefix.

This still does not identify the factor with the existing Roy Hasse
baseline.  Formula (2.3) places `diag(j!)` on the **principal conormal
columns**.  The ordinary-to-Hasse jet comparison places `diag(i!)` on the
**ambient derivative rows**.  Their determinants happen to agree in a
square synchronized flag, but equality of determinant scalars does not give
a based Smith identification between source and target lattices.  The
missing factorization (3.3) must supply that identification.

## 3. Why this is not the ambient Hasse operator

Take

```text
S=Z[x],       p=(x),       delta=(1+x)d/dx.           (3.1)
```

Here `R=Z`, `u=delta(x) mod x=1`, and (1.3) sends `[x^h]` to `t^h`
integrally for every `h`.  Nevertheless

```text
delta^2(x)/2=(1+x)/2,                                 (3.2)
```

which is not in `Z[x]`.  Thus even with no exceptional localization and no
transverse scalar cost, the divided ambient operator fails to preserve the
coefficient lattice.  The exact divisibility holds only after restricting
the input to filtration degree at least `h` and reducing the output modulo
`p`.

This is a type obstruction to automatic same-owner cancellation.  The
ordinary-to-Hasse factorial baseline in the finite Roy window concerns an
ambient jet-row lattice.  Identity (1.4) concerns the associated graded of
the relation-ideal filtration.  Equal numerical factors are not the same
Smith factor unless a based map identifies these two lattices on the same
columns and rows.

A sufficient remaining statement is a based factorization

```text
actual finite Roy/conormal endpoint
       -> gr_p(S) restricted principal flag
       --Rho--> returned finite Hasse endpoint,        (3.3)
```

compatible with all prefixes, saturation, the labelled Roy-small columns,
and the boundary exterior minor.  No such factorization is proved here.

## 4. The transverse scalar is a separate arithmetic owner

For a principal generator `f` and `u=delta(f) mod p`, (2.1) gives

```text
rho_h([a f^h])=(a mod p)u^h.                          (4.1)
```

Across grades `0,...,H-1`, the determinant is

```text
u^(0+1+...+(H-1))=u^(H(H-1)/2).                      (4.2)
```

For example, with `S=Z[x]`, `p=(x-2)`, and `delta=x d/dx`, one has `u=2`.
The inverse principal-line return through depth `H` therefore has exact
2-adic denominator `2^(H(H-1)/2)`.  Calling inversion of `u` one fixed
localization is geometrically correct but does not make its finite-place
height independent of `H`.

This cost is distinct from the factorial in (1.4).  It may coincide with
the already recorded orbit-to-normal triangular determinant in a future
same-object construction, but it cannot be deleted or counted as a fixed
unit before that construction identifies the owner.

## 5. Consequence for the Schanuel route

The former wording "direct denominator clearing pays `v_q(h!)`" is too
pessimistic on the LCI conormal associated graded: no factorial denominator
is needed there.  The remaining obstruction is sharper:

1. construct the restricted based factorization (3.3) on the literal Roy
   finite window;
2. prove that it transports the same analytic-small labelled columns and
   the same primitive boundary exterior;
3. own the transverse determinant (4.2), without counting it once as a
   conormal change and again as an orbit-to-normal change;
4. descend the construction through exceptional integral charts and
   saturated finite-place quotients.

Until these clauses are proved, `IntegralTransverseHasseOwnerBridge` is only
closed on the abstract generic-LCI associated graded.  Schanuel's conjecture
is not proved.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_integral_transverse_conormal_divisibility.py
```

The checker verifies the integral symmetric-power readout in principal and
codimension-two regular models, the exact finite principal-flag factorial
factorization, exact factorial divisibility, the unit-
transverse ambient nonintegrality counterexample, the positive-characteristic
nonuniqueness warning, and the exact cumulative `u`-localization exponent.
