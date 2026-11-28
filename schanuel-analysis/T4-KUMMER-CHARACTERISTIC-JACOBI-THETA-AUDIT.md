# Kummer characteristics and level-coset Jacobi theta: first-stage audit

Date: 2026-11-27

## 1. Verdict

Allowing nontrivial lattice cosets, Heisenberg characteristics, or Kummer
`n`-division torsors refines the previous rational-invariance no-go but does
not produce the required first theta stage.

The exact distinction is:

1. If a rational orthogonal or Heisenberg element transports the **entire**
   datum `(L,mu,phi)` to `(hL,hmu,omega(h)phi)`, the global theta distribution
   remains invariant.  A characteristic does not break rational invariance
   when it is transported functorially with its lattice.
2. If the reference lattice `L` is held fixed and only a coset or local
   characteristic is changed, different vector-valued theta components can
   result.  This is genuine level data, not the rational transport of the
   Kummer point.  A theorem must still map the Kummer torsor to a finite
   quadratic module and pay the level, projector, and return costs.

For `(3,6)`, the Kummer `n`-division map is particularly clean:

```text
kappa_n:(Z/n)^2 -> Q^x/(Q^x)^n,
(r,s) |-> 3^r 6^s,                                   (1.1)
```

and its image has order `n^2`.  It retains the two multiplicative character
labels at finite level.  It does not by itself supply a finite quadratic
form.  The smallest standard hyperbolic completion is

```text
A_n=H(im kappa_n)=G_n direct-sum G_n^vee,
G_n=(Z/n)^2,                                         (1.2)
```

realized, for example, by the even lattice `U(n) direct-sum U(n)`.  This
adds a dual group and changes the object; its discriminant group has order
`n^4`.

The Kummer-sector Fourier matrix `W_n` satisfies

```text
W_n W_n^* = |G_n| I = n^2 I,
W_n^-1 = (1/n^2) W_n^*.                              (1.3)
```

Thus the exact return owns the same `n^2` supplied by character
orthogonality.  The normalized Weil operator contains the corresponding
square-root normalization.  Character projectors satisfy

```text
P_chi^2=|G_n|P_chi=n^2P_chi,                          (1.4)
```

so normalizing or returning again divides by `n^2`.  There is no net local
divisibility.

Pure coset theta components can be nonzero after choosing a positive-definite
lattice realization.  That is an ambient nonvanishing theorem, not a Kummer
nonvanishing theorem: the choice of quadratic realization is not functorial
from `O_{3,6}`, and the finite module contains neither the two logarithm paths
nor their common source extension.  Heisenberg characteristics with phases
can additionally vanish, so no uniform componentwise nonvanishing follows.

```text
CHARACTERISTIC_BREAKS_RATIONAL_INVARIANCE_UNDER_FULL_TRANSPORT: FALSE
FIXED_LATTICE_NONTRIVIAL_COSET_COMPONENTS: POSSIBLE
FIXED_LATTICE_COSET_IS_EXTRA_LEVEL_DATA: TRUE
KUMMER_N_DIVISION_IMAGE: (Z/n)^2
KUMMER_N_DIVISION_IMAGE_ORDER: n^2
KUMMER_TORSOR_CANONICAL_QUADRATIC_FORM: NONE
HYPERBOLIC_QUADRATIC_COMPLETION: H(G_n), EXTRA DUAL DATA
U(n)^2_DISCRIMINANT_GROUP_ORDER: n^4
KUMMER_FOURIER_ORTHOGONALITY_FACTOR: n^2
EXACT_FOURIER_RETURN_DENOMINATOR: n^2
PROJECTOR_CORRECTED_GAIN: ZERO
COMMON_SOURCE_IN_FINITE_WEIL_MODULE: METADATA ONLY
LOG3_LOG6_PATHS_IN_FINITE_WEIL_MODULE: ABSENT
UNIFORM_KUMMER_CHARACTERISTIC_NONVANISHING: NOT PROVED
NET_LOCAL_DIVISIBILITY: ZERO
FIRST_GROWING_THETA_STAGE: NOT CONSTRUCTED
SCHANUEL_PROVED: FALSE
```

The excluded Masullo manuscript is not read, cited, mined, or used.

## 2. Rational invariance with a characteristic

Let `L` be an integral lattice in a rational quadratic space `V`, let
`mu in L^vee/L`, and let the finite Schwartz vector be the characteristic
function of the adelic coset `mu+L_hat`.  A rational orthogonal element
`h in O(V)(Q)` sends

```text
(L,mu) -> (hL,hmu).                                   (2.1)
```

The map `x |-> h x` is a bijection

```text
L+mu -> hL+hmu                                       (2.2)
```

inside `V(Q)`.  Hence the theta distribution

```text
Theta(phi)=sum_(x in V(Q)) phi(x)                    (2.3)
```

is invariant under the simultaneous global transport.  This is precisely
the rational invariance needed for automorphy; adding `mu` does not remove it.

The same statement holds for rational Heisenberg translation.  The global
additive character is trivial on the rational diagonal, and the rational
shift permutes the summation set.  Classical theta functions with visibly
different rational characteristics arise by choosing an **unbalanced local
representative**: for example, shifting the real component while compensating
at finite level, or fixing the finite lattice while changing one coset.  They
are not counterexamples to (2.3).

For the earlier split candidate

```text
h=D(3,6)=diag(3,1/3,6,1/6),                           (2.4)
```

the transported pair `(hL,hmu)` therefore gives the same global theta
distribution as `(L,mu)`.  Keeping `L` fixed but replacing `mu` by `hmu`
does not apply rational equivariance: it declares a new level structure and
must be justified independently.

## 3. Exact Kummer n-division labels

The valuations at `2` and `3` of the two generators form the matrix

```text
       3  6
v_2: [ 0  1 ]
v_3: [ 1  1 ],             determinant=-1.           (3.1)
```

It is unimodular.  Therefore, for every `n>=2`, if `3^r6^s` is an `n`-th
power in `Q^x`, both `r` and `s` are zero modulo `n`.  Thus

```text
G_n=im kappa_n is isomorphic to (Z/n)^2.              (3.2)
```

The Kummer sequence supplies these torsor classes; see the
[Stacks Project, Kummer theory](https://stacks.math.columbia.edu/tag/03PK).

This is genuine label-sensitive finite arithmetic.  The map comes from the
same evaluation pairing

```text
(r,s) |-> 3^r6^s                                    (3.3)
```

that is owned by the Poincare biextension of `O_{3,6}` and its Cartier dual.
It records the character labels.  It does not record the chosen paths giving
`log(3)` and `log(6)`, because Kummer classes are unchanged by adding Tate
periods to those paths.

Nor does `G_n` carry a canonical nondegenerate quadratic form.  Kummer theory
gives a group and cup/Hilbert pairings after further choices and dual inputs;
a finite Weil representation requires a quadratic module

```text
(A,q),             q:A -> Q/Z                       (3.4)
```

with nondegenerate associated bilinear form.  Passing from (3.2) to (3.4) is
the first new construction, not a consequence of the Kummer sequence alone.

## 4. Minimal hyperbolic finite quadratic completion

A canonical group-theoretic repair is the hyperbolic double

```text
A_n=G_n direct-sum G_n^vee,
q(g,chi)=chi(g)/n mod Z.                              (4.1)
```

It contains `G_n` as an isotropic half and has order `n^4`.  An explicit even
integral lattice model is

```text
L_n=U(n) direct-sum U(n),
Gram(U(n))=[0 n].                                     (4.2)
             [n 0]
```

Exact Smith reduction gives

```text
SNF(Gram L_n)=(n,n,n,n),
L_n^vee/L_n=(Z/n)^4.                                  (4.3)
```

The marking of one isotropic half by (3.2) is integral modulo `n`.  However,
`L_n` and the choice of the half are additional data.  The rank-three mixed
realization of `O_{3,6}` has not been mapped isometrically into this rank-four
pure quadratic lattice.  The common source survives only as an annotation on
the evaluation map, not as a vector or extension in `A_n`.

The lattice (4.2) has signature `(2,2)`.  Standard indefinite Siegel theta
kernels may be formed with a majorant, while holomorphic positive-definite
theta series require a different realization or stabilization.  General
lattice-realization theorems do not make that choice functorial in the Kummer
motive or identify its metric with CommonRoy.

The finite Weil representation attached to a finite quadratic module is
described explicitly by Strömberg,
[Weil representations associated to finite quadratic modules](https://arxiv.org/abs/1108.0202).
Its existence starts after `(A_n,q)` has been supplied; it does not construct
(4.1) from the Kummer motive.

## 5. Fourier and projector return ledger

Identify `G_n` with `(Z/n)^2` and pair it with its character group.  The
unnormalized Fourier matrix is

```text
W_n[u,x]=zeta_n^(u dot x),       u,x in (Z/n)^2.      (5.1)
```

Character orthogonality gives (1.3).  The exact integral/cyclotomic map is
`W_n`; the exact inverse has denominator `n^2`.  If one instead uses the
unitary normalization, the forward operator already contains the factor
`1/sqrt(|G_n|)=1/n`.  Neither normalization creates free divisibility.

Likewise, in the group algebra, the unnormalized projector

```text
P_chi=sum_(g in G_n) chi(g)^-1 [g]                   (5.2)
```

satisfies (1.4).  Its image becomes an idempotent only after division by
`|G_n|=n^2`.  If a character sum vanishes to higher order, returning to the
original integral label lattice still includes this projector denominator
and every conductor/ramification cost.

On the full discriminant module `A_n`, the Weil `S` operator has normalization
`|A_n|^-1/2=n^-2`.  This is the same hyperbolic doubling cost viewed on the
full quadratic module.  It cannot be added independently to the Kummer-sector
factor in (1.3).

## 6. Global typed theta and nonvanishing

After choosing an even lattice realization of `(A_n,q)`, one obtains a
genuine vector-valued Weil representation on

```text
C[A_n]                                              (6.1)
```

and theta components indexed by cosets in `L_n^vee/L_n`.  For a
positive-definite realization, a pure coset theta series is nonzero because
the coset contains vectors and its coefficients count them positively.  This
establishes ambient component nonvanishing for the chosen realization.

It does not establish the required Kummer statement:

1. the realization and positive metric are not constructed from the mixed
   Kummer extension;
2. the common source and logarithm paths are absent from (6.1);
3. a Heisenberg characteristic including a phase can have cancellation or
   vanish at special evaluation points;
4. a Kummer character projector applied to a theta vector may vanish, and no
   Rallis theorem identifies its norm with a nonzero Kummer `L`-value for the
   specified seed;
5. even a nonzero projection has the return cost (1.4).

Thus a global typed **ambient** theta exists after added choices.  A global
typed map

```text
O_{3,6} with two paths -> that nonzero theta component               (6.2)
```

does not.

## 7. Adelic Heisenberg characteristics

A Heisenberg characteristic can evade rational invariance only when it
defines a nontrivial class in the adelic quotient rather than a rational
diagonal element.  There are two options.

### 7.1 Principal transport

Use the algebraic point `(3,6)` at every place.  This is a rational principal
element.  The product formula and rational theta invariance apply, and the
transport is invisible as in Section 2.

### 7.2 Finite-only or unbalanced transport

Put nontrivial components only at selected finite places while holding the
real component fixed.  This can change the theta component, but it is no
longer the principal point `(3,6)` as one global element.  Its compensating
archimedean component, level, and conductor must be specified.  In particular,
it does not automatically retain the chosen paths of `log(3),log(6)`.

The classical archimedean theta characteristic is of the same nature: it is
valid analytic data, but it is not by itself an adelic finite provider.  No
finite divisibility may be inferred from it.

## 8. Stagewise divisibility

The divisor support of the fixed algebraic labels is `{2,3}`.  Increasing
`n` creates larger torsion fields and more Kummer characters, but does not
create new positive valuations of `3` or `6`.  At good primes the Kummer
class can be nontrivial, yet a nontrivial root-of-unity character is not a
positive valuation of an integral determinant.

At level `n`, the only uniform arithmetic factor forced by character
orthogonality is `|G_n|=n^2`, and Section 5 assigns the same factor to the
inverse/projector return.  Growing the level therefore gives

```text
gross Fourier orthogonality:  +2 log n,
exact return/projector cost:  -2 log n,
net forced divisibility:       0.                     (8.1)
```

Ramification, discriminant, and field-degree costs in the radical extension
`Q(mu_n,3^(1/n),6^(1/n))` are additional losses, not gains.  They are not
needed for the zero conclusion (8.1).

## 9. Earliest strict conclusion

The first-stage possibilities are now completely separated:

| Construction | Typed global theta | Kummer labels | common source + log paths | integral return | net gain |
|---|---|---|---|---|---|
| rationally transported `(L,mu)` | yes | transported but theta-invisible | not represented | exact invariance | `0` |
| arbitrary fixed-lattice coset | yes after lattice choice | no canonical Kummer map | no | level-dependent | none proved |
| Kummer `G_n` alone | no Weil quadratic form | yes | source only as evaluation metadata | n/a | n/a |
| hyperbolic `H(G_n)` | yes after added lattice realization | finite labels yes | paths absent; source metadata | costs `n^2` | `0` |
| real Jacobi characteristic | analytic theta yes | complex paths yes | finite Kummer data absent | no adelic return | none |

Therefore characteristic data do not invalidate rational invariance for a
functorial rational transport.  They can create genuinely different theta
components only by adding level data, but the Kummer-derived finite level
requires a quadratic completion and has an exact Fourier/projector return
cost equal to its only forced arithmetic factor.  No standard construction
simultaneously provides all requested fields.

The earliest missing theorem is a functor

```text
KummerCharacteristicWeilSeed:
  (O_{3,6},gamma_3,gamma_6,kappa_n)
  -> (L_n,mu_n,phi_n,pi_n)
```

that retains the mixed extension and both paths, proves the selected global
component nonzero, and produces a local divisor strictly larger than the
`n^2` return plus conductor costs.  Existing Kummer theory, finite Weil
representations, Jacobi theta theory, and Rallis formulas do not supply this
combined theorem.

## 10. Reproduction

Run

```text
python computations/check_t4_kummer_characteristic_jacobi_theta.py
```

The checker verifies exactly:

```text
the unimodular valuation matrix and G_n=(Z/n)^2 for n=2,...,9;
the U(n)^2 Gram Smith form and discriminant order n^4;
finite Fourier orthogonality W_n W_n^*=n^2 I;
the exact inverse/projector denominator n^2;
simultaneous rational transport of lattice and coset;
the distinction between transported and fixed-lattice characteristics;
the fixed divisor support and zero corrected level gain.
```

