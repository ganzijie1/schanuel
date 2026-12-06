# One common zero, exponential gcd, and the final cylinder

## Status

- `THEOREM` (Fischler--Rivoal, conditional on Schanuel): two exponential
  polynomials over `Qbar` sharing a nonzero zero have a non-unit common
  exponential factor vanishing there.
- `EQUIVALENCE`: for constant-coefficient exponential polynomials, this
  one-common-zero principle is equivalent to a precise `m-1`
  transcendence-degree lower bound for one algebraic-frequency column.
- `REDUCTION`: that principle excludes the final codimension-two cylinder.

## 1. The one-common-zero principle

Let `EP_Qbar` be the ring of exponential polynomials

```text
f(z)=sum_j P_j(z) exp(beta_j z),
P_j in Qbar[z], beta_j in Qbar.
```

Ritt--MacColl factorization defines gcd's in this ring.  Consider:

### TARGET OCG -- ONE-COMMON-ZERO GCD

If nonzero `f,g in EP_Qbar` have a common zero `alpha!=0`, then their gcd
has a non-unit factor that vanishes at `alpha`.

Fischler--Rivoal, Theorems 1.7 and 4.1, prove `OCG` assuming Schanuel.
Their proof writes both functions as polynomials in `z` and exponentials of
a basis of the frequency module.  Schanuel forces the evaluation kernel to
have height at most one; a height-one prime in the polynomial UFD is
principal, giving the common factor.

This is much stronger than Shapiro's classical common-zero conjecture,
which assumes infinitely many common zeros.  Algebraicity of all frequencies
and coefficients is what makes one zero conjecturally sufficient.

## 2. Constant-coefficient form and an exact equivalence

The cylinder needs only the subring of constant-coefficient sums.  Define:

### TARGET WAMS -- WEAK ALGEBRAIC-MULTIPLE SCHANUEL

For `Q`-linearly independent `a_1,...,a_m in Qbar` and `alpha!=0`,

```text
trdeg_Qbar Qbar(exp(a_1 alpha),...,exp(a_m alpha)) >= m-1. (2.1)
```

Then `WAMS` is equivalent to `OCG` restricted to constant-coefficient
exponential polynomials.

### Proof that WAMS implies OCG

Let the combined frequencies of `f,g` span a `p`-dimensional `Q`-space.
After replacing a basis by a common rational subdivision and multiplying by
units, write

```text
f(z)=F(exp(b_1z),...,exp(b_pz)),
g(z)=G(exp(b_1z),...,exp(b_pz))                            (2.2)
```

with Laurent polynomials `F,G`.  At a common nonzero zero `alpha`, let

```text
t=(exp(b_1alpha),...,exp(b_palpha)).
```

By (2.1), the prime evaluation kernel

```text
I_t={H in Qbar[X_1^+-,...,X_p^+-] : H(t)=0}
```

has height at most one.  If it is nonzero, it is a height-one prime in a
UFD and hence principal.  Therefore `F` and `G` have a common irreducible
Laurent factor, which gives a common exponential factor vanishing at
`alpha`.

### Proof that OCG implies WAMS

If (2.1) failed, `I_t` would have height at least two.  Choose a nonzero
`F in I_t`.  Since the height-two prime `I_t` is not contained in any of
the finitely many height-one prime factor ideals of `F`, choose

```text
G in I_t
```

not divisible by any irreducible factor of `F`.  Then `F,G` are coprime,
while the corresponding exponential polynomials in (2.2) share `alpha`,
contradicting `OCG`.

This proves the equivalence.

## 3. Application to the cylinder

The final branch has

```text
y_i=exp(a_i alpha),
a_1,...,a_m Q-linearly independent,
y generic in Y/Qbar,
dim Y=m-2.                                                 (3.1)
```

Hence

```text
trdeg_Qbar Qbar(y_1,...,y_m)=m-2,                          (3.2)
```

which violates `WAMS` by exactly one.

There is also a direct gcd proof.  The prime Laurent ideal `I(Y)` has
height two.  Choose coprime `P,Q in I(Y)` and put

```text
f(z)=P(exp(a_1z),...,exp(a_mz)),
g(z)=Q(exp(a_1z),...,exp(a_mz)).                           (3.3)
```

The `Q`-independence of the `a_i` makes the substitution from Laurent
polynomials to exponential sums injective, so `f,g` are nonzero.  Both
vanish at `alpha`.

## 4. No finite-cover factor loophole

Ritt factorization may subdivide the frequency lattice: for example
`exp(z)-1` factors using `exp(z/N)`.  We must therefore check that coprime
`P,Q` in (3.3) remain coprime in the full exponential-polynomial ring.

Suppose they had a non-unit common exponential factor `h`.  All frequency
differences of `h` lie in the rational span of `a_1,...,a_m`; after choosing
a common denominator `N` and multiplying by a unit,

```text
h(z)=H(exp(a_1z/N),...,exp(a_mz/N))                        (4.1)
```

for a nonconstant Laurent polynomial `H`.  Since the functions in (3.3)
have no polynomial dependence on `z`, additivity of `z`-degree in the
exponential-polynomial domain shows that their factors also have
`z`-degree zero.

Thus `H` divides both

```text
P(U_1^N,...,U_m^N),       Q(U_1^N,...,U_m^N).              (4.2)
```

The divisor `Z=V(H)` in the covering torus maps finitely under

```text
[N]: (U_i) |-> (U_i^N)
```

to a divisor `D`.  Equations (4.2) imply

```text
D subset V(P,Q).
```

Hence `P` and `Q` vanish on a common divisor downstairs and have a common
irreducible Laurent factor, contrary to their choice.  Therefore (3.3) are
coprime even after all rational frequency subdivisions.

### CONDITIONAL THEOREM 4.1

`OCG` for constant-coefficient exponential polynomials excludes every
minimal additive cylinder.

## 5. Why this reformulation is useful

The previous endpoint was a maximum-slope assertion about a large auxiliary
jet lattice.  The new endpoint is a scalar factorization statement:

```text
one common nonzero zero
       -> one common exponential factor.                  (5.1)
```

It captures exactly the missing single unit of transcendence degree, no
more.  It also exposes two possible proof architectures:

1. prove the height-one property of the evaluation kernel directly; or
2. prove that an accidental common zero of coprime exponential polynomials
   violates a product formula.

The second is the scalar shadow of the toric pointed determinant route,
but Ritt factorization removes irrelevant high-dimensional terminal minors.

## 6. Remaining boundary

Known unconditional cases do not cover (3.3):

- an algebraic common zero is controlled by refined Siegel--Shidlovskii;
- rank-one frequency support reduces to logarithms of algebraic numbers and
  Gel'fond--Schneider;
- infinitely many common zeros belong to the Shapiro/Ritt theory.

The cylinder has one transcendental common zero and frequency rank at least
three.  Proving `OCG` in precisely this constant-coefficient, coprime case
is now the cleanest scalar target for the Ax--Schanuel route.

## References

- S. Fischler and T. Rivoal, *Zeros of E-functions and of exponential
  polynomials defined over Qbar*, Rend. Circ. Mat. Palermo (2026),
  arXiv:2503.20345, especially Theorems 1.7 and 4.1.
- J. F. Ritt, *A factorization theory for functions sum a_i exp(alpha_i x)*,
  Trans. Amer. Math. Soc. 29 (1927), 584--596.
- `288-toric-one-motive-coefficient-obstruction.md`.
- `291-one-column-exponential-product-boundary.md`.
