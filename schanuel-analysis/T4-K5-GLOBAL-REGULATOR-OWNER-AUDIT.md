# T4 K5 global regulator owner audit

## 0. Result

The rational `K5` class is a genuine new graded mixed-Tate owner, but the
standard Borel/Soule regulator package does not make it a strict terminal for
the two logarithm directions.

There is a precise dichotomy.

1. A trilogarithmic path symbol such as `{1/3}_3` has the lower-weight
   coproduct needed to see the Kummer labels `2` and `3`, but it is not a
   closed `K5` class.
2. A global `K5(Q)` class is closed and has a nonzero real Borel regulator,
   but its intrinsic extension is primitive.  It adds one weight-three
   coordinate and no intrinsic row on the two weight-one coordinates.

Consequently `zeta(3)` is a new graded owner, but not yet a new *control
owner* for `log(2),log(3)`.  Direct sums leave the two-log least singular
value unchanged.  Tensoring or multiplying the logarithm rows by the new
period gives decomposable repeated measurements whose exact support norm
normalizes the apparent gain back to one.

No theorem found in the primary sources combines the real and p-adic
regulators into a positive surplus on the two-log plane.  The known
Bloch--Kato formulas are determinant-line or lattice identities, not a
strict metric inequality.  Thus the `K5` route remains useful as a source of
weight-three geometry, but it does not pass the nonlinear terminal design
gate in its standard form.

## 1. What is proved about the owner

For a number field `F`, Borel's theorem gives

```text
rank K_(2n-1)(F) = r2       if n is even,
rank K_(2n-1)(F) = r1+r2    if n is odd, n >= 2.
```

For `F=Q`, this gives

```text
rank K3(Q) = 0,
rank K5(Q) = 1.
```

The Borel/Beilinson regulator embeds the free part of `K5(Q)` as a lattice in
a one-dimensional real regulator space.  Its covolume is related, up to the
specified rational and Tate normalizations, to `zeta(3)`.  In mixed-Tate
language, the corresponding extension space is

```text
Ext^1_MT(Z)(Q(0),Q(3)) = K5(Z) tensor Q,
dim_Q = 1.
```

Brown describes the graded motivic Galois Lie algebra over `Z` as free with
one generator `sigma_3,sigma_5,...` in each odd degree at least three.  Thus
the weight-three generator is genuinely distinct from the weight-one unit
generators.

This remains true over `Z[1/6]`.  Quillen localization contains

```text
K5(Z) -> K5(Z[1/6]) -> K4(F2) + K4(F3),
```

and Quillen's finite-field calculation gives `K4(Fq)=0`.  Localization can
change integral torsion or lattices, but it creates no extra rational
weight-three generator.  Therefore the rational owner inventory over the
base used by the path is

```text
weight 1:  two S-unit owners (2 and 3),
weight 3:  one primitive K5 owner.
```

These statements are theorems.  They do not assert algebraic independence of
the corresponding complex periods.  In particular, Apery's theorem proves
that `zeta(3)` is irrational, not transcendental and not algebraically
independent from `log(2)` or `log(3)`.

## 2. The trilogarithmic boundary test

The weight-three polylogarithmic complex begins

```text
B3(F) -> B2(F) tensor F* -> wedge^3 F*,
{x}_3 |-> {x}_2 tensor x,
{x}_2 tensor y |-> x wedge (1-x) wedge y.
```

At `x=1/3`,

```text
delta_3 {1/3}_3 = {1/3}_2 tensor (1/3) != 0.
```

The lower symbol has

```text
delta_2 {1/3}_2 = (1/3) wedge (2/3).
```

In the S-unit exponent basis `(2,3)`, the two vectors are

```text
1/3 -> (0,-1),
2/3 -> (1,-1),
```

and their determinant is one.  This is exactly the primitive two-label
coupling.  The next differential vanishes because the third factor is again
`1/3`, so the three-fold wedge repeats one vector.  Nevertheless the first
differential is nonzero, and `{1/3}_3` is not a global `K5` class.

A rational linear combination representing a global `K5` class must cancel
the complete `B2(F) tensor F*` boundary.  After that cancellation, its class
in `Ext^1(Q(0),Q(3))` is primitive.  Any remaining log products in a chosen
period coordinate depend on a splitting or on adding decomposable periods;
they are not a second intrinsic incidence of the primitive `K5` owner on the
two Kummer labels.

This proves the advertised dichotomy:

```text
two-log coproduct retained  => not a closed K5 owner,
closed primitive K5 owner   => no intrinsic two-log coproduct.
```

It does not rule out a larger non-primitive mixed-Tate object containing all
three owners.  Such an object would have to retain and pay for its complete
extension data; the standard rank-one K5 regulator alone is insufficient.

## 3. Archimedean terminal test

Let `L=<x,y>` be the two-log label plane and let `r3` denote the real
weight-three regulator coordinate.  The direct-sum realization has block
shape

```text
diag(I_2,r3).
```

Its restriction to `L` is exactly `I_2`.  Adding a nonzero third singular
direction does not raise either singular value on `L`.

The simplest attempted coupling is multiplication by the fixed period:

```text
x |-> (x, r3*x),
y |-> (y, r3*y).
```

The raw stacked label matrix is `[I_2; r3 I_2]`, with least singular value
`sqrt(1+|r3|^2)`.  But its exact support operator has the same norm
`sqrt(1+|r3|^2)`.  Hence

```text
beta_normalized = 1.
```

This is the same support-normalized repeated-measurement identity already
proved for same-owner stacks.  The new scalar owner does not make
multiplication by that scalar free.  More general polynomials in `r3,x,y`
are not excluded by this two-block calculation, but they require an
independent Hessian/Jacobian lower bound and an exact height/support ledger.
No such inequality follows from Borel's regulator theorem.

There is also a basic transcendence gap.  The period map is not known to be
injective strongly enough to turn motivic independence of `sigma_3` from the
unit generators into algebraic independence of `zeta(3),log(2),log(3)`.
Using such injectivity here would assume a major period conjecture rather
than prove the required Schanuel case.

## 4. p-adic regulator audit

Besser--de Jeu construct and compute syntomic regulators on the relevant
polylogarithmic complexes.  On weight three, the formulas use p-adic
trilogarithms.  This proves that a local regulator map exists and can be
evaluated on explicit K-theory elements.

It does not provide a uniform nonzero good-prime terminal.

The p-adic Beilinson paper of Besser--Buckingham--de Jeu--Roblot formulates
the comparison of higher K-theory regulators with p-adic L-values.  Its
Conjecture 2.17 includes as a separate assertion the nonvanishing of both the
p-adic L-value and regulator.  The paper proves the rational comparison
parts for totally real Abelian fields, but does not prove this nonvanishing
for all primes.

For `Q,n=3`, Calegari proves

```text
zeta_2(3) and zeta_3(3) are irrational,
```

so these two local values are certainly nonzero.  They are not the local
places presently available to the path-return theorem: the established
integral Smith return for the endpoint `1/3` is at good primes `p>=5`, while
`2` and `3` are the bad primes of `Z[1/6]`.

Recent all-prime results do not repair this fixed-weight mismatch.  The 2025
theorem of Lai--Lupu--Sprang proves that for every `p>=5` at least one odd
weight in an explicit interval has irrational p-adic zeta value; it does not
prove that the fixed value `zeta_p(3)` is nonzero for every `p>=5`.  A
weight depending on `p` is not one global `K5` owner and, in any case, is
still primitive rather than a two-log coupling.

Thus the current local ledger is

```text
p=2,3:  K5 p-adic value nonzero, path integral return open/bad;
p>=5:   path integral return closed, fixed K5 p-adic nonzero theorem missing.
```

Even if fixed-weight nonvanishing were supplied at one good prime, it would
only give a nonzero scalar in the third graded direction.  A further theorem
would still be needed to attach it quantitatively to both logarithm labels.

## 5. Why the global formulas are not a strict surplus

The proved Bloch--Kato/Tamagawa formulas for Dirichlet motives organize a
single determinant line.  Schematically they relate

```text
L-value = archimedean regulator volume
          * product of finite cohomology indices.
```

This is exactly the right framework for unique ownership of lattice costs.
It is not a product formula asserting that an archimedean gain is larger
than all finite return costs.  Nor does it put real and p-adic regulator
values in one ordered field where their magnitudes can be added and compared.

The stronger p-adic/classical regulator comparison is itself formulated as
a p-adic Beilinson conjecture.  Even assuming it, the output is an equality
of determinant-line normalizations up to the prescribed algebraic factor,
not a positive inequality

```text
gain(K5 on <log2,log3>) - cost(K5) > 0.
```

Therefore no strict product-formula surplus is currently justified.

## 6. Theorem / conditional / missing ledger

### Proved

- `rank_Q K5(Q)=1` and the real Borel regulator is nonzero on its free part.
- Localization to `Z[1/6]` creates no additional rational weight-three
  generator.
- `Ext^1(Q(0),Q(3))` is a distinct graded owner from the two unit extensions.
- `{1/3}_3` has nonzero lower coproduct, with primitive two-unit determinant
  one, and therefore is not a closed `K5` class.
- `zeta_2(3)` and `zeta_3(3)` are irrational and nonzero.
- A direct-sum K5 regulator leaves the two-log label singular values
  unchanged; scalar multiplication normalizes to beta one.

### Conditional or conjectural

- Uniform nonvanishing of the fixed syntomic K5 regulator, equivalently the
  relevant fixed `zeta_p(3)`, at all good primes.
- A p-adic/classical Beilinson comparison with all normalizations in the
  form needed by the present terminal ledger.
- Period injectivity strong enough to transfer motivic owner independence
  to algebraic independence of complex periods.

### Missing lemmas for a positive route

1. Construct one larger, non-primitive weight-three mixed-Tate object whose
   full coproduct couples both unit labels and whose boundary is globally
   closed without erasing that coupling from the terminal form.
2. Give it a saturated integral model at at least one prime where both its
   K5 regulator and the `1/3` path return are proved nonzero/integral.
3. Prove a two-dimensional Jacobian, Hessian or polarization lower bound on
   `<log2,log3>` after quotienting splitting changes and decomposables.
4. Charge the exact support, denominator, Borel lattice and finite
   cohomology indices once, and prove a strict positive remainder.
5. Attach that remainder to the same theta/Roy auxiliary object.

Until these lemmas exist, `K5(Q)` is a source candidate, not a strict
terminal certificate.

## 7. Primary sources

- A. Borel, *Stable real cohomology of arithmetic groups*, Ann. Sci. ENS 7
  (1974), 235--272:
  https://www.numdam.org/item/ASENS_1974_4_7_2_235_0/
- A. Borel, *Cohomologie de SL_n et valeurs de fonctions zeta aux points
  entiers*, including the regulator/zeta-value theorem and its erratum:
  https://www.numdam.org/item/ASNSP_1977_4_4_4_613_0/
- D. Quillen, *On the cohomology and K-theory of the general linear groups
  over a finite field*, for `K_(2m)(Fq)=0`:
  https://annals.math.princeton.edu/1972/96-3/p07
- P. Deligne and A. Goncharov, *Groupes fondamentaux motiviques de Tate
  mixte*, especially the `Ext^1=K_(2n-1)` and `Ext^2=0` construction:
  https://arxiv.org/abs/math/0302267
- F. Brown, *Mixed Tate motives over Z*, and the free odd generator
  description:
  https://arxiv.org/abs/1102.1312
- A. Goncharov, *Multiple polylogarithms and mixed Tate motives*, for the
  polylogarithmic Hopf algebra and coproduct:
  https://arxiv.org/abs/math/0103059
- A. Besser and R. de Jeu, *The syntomic regulator for K-theory of fields*:
  https://arxiv.org/abs/math/0110334
- A. Besser, P. Buckingham, R. de Jeu and X.-F. Roblot, *On the p-adic
  Beilinson conjecture for number fields*, especially Theorem 2.2,
  Conjecture 2.17 and Remarks 2.20--2.21:
  https://arxiv.org/abs/0707.3682
- F. Calegari, *Irrationality of certain p-adic periods for small p*:
  https://arxiv.org/abs/math/0408214
- L. Lai, C. Lupu and J. Sprang, *On the irrationality of certain p-adic
  zeta values*:
  https://arxiv.org/abs/2505.23088

## 8. Machine-readable status

```text
K5_Q_RATIONAL_RANK: 1
K5_Z_ONE_SIXTH_EXTRA_RATIONAL_RANK: 0
K5_IS_NEW_GRADED_EXT_OWNER: TRUE
K5_IS_TWO_LOG_CONTROL_OWNER: FALSE_IN_STANDARD_PRIMITIVE_REALIZATION
ONE_THIRD_TRILOG_BOUNDARY_DETERMINANT: 1
ONE_THIRD_TRILOG_IS_CLOSED_K5_CLASS: FALSE
REAL_K5_REGULATOR_NONZERO: TRUE
DIRECT_SUM_TWO_LOG_GAIN: 1
SCALAR_TENSOR_SUPPORT_NORMALIZED_GAIN: 1
ZETA_P_3_NONZERO_P_2_3: TRUE
ZETA_P_3_NONZERO_ALL_GOOD_P: NOT_PROVED_BY_CITED_THEOREMS
REAL_PADIC_STRICT_SURPLUS: NOT_CONSTRUCTED
K5_STANDARD_REGULATOR_PASSES_NONLINEAR_GATE: FALSE
SCHANUEL_PROVED: FALSE
```

## 9. Reproduction

Run

```text
python computations/check_t4_k5_global_regulator_owner.py
```

The checker verifies the Borel rank specialization, the localization residue
rank, the primitive S-unit boundary, the trilogarithmic complex condition and
the direct-sum/scalar-stack terminal calculations.  It does not pretend to
machine-prove the cited K-theory or regulator theorems.
