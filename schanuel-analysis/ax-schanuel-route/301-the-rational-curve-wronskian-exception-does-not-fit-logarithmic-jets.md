# The rational-curve Wronskian exception does not fit logarithmic jets

## Status

- `THEOREM` computes the Wronskian divisor of a complete linear series and
  isolates its unique genus-zero constant-determinant case.
- `AUDIT` compares that intrinsic determinant with the logarithmic and radial
  jets required by the rank-three cylinder.
- `BARRIER` shows that logarithmic residues and the fixed two-dimensional
  annihilator space prevent the genus-zero exception from closing WAMS_3.

## 1. The genuine constant Wronskian

Let `L` be a line bundle of degree `d` on a smooth projective curve of genus
`g`, and let `s_1,...,s_M` be a basis of an `M`-dimensional linear series.
The full jet determinant is a section of

```text
det J^(M-1)(L) = L^M tensor K_C^(M(M-1)/2).
```

Its divisor has degree

```text
M d+M(M-1)(g-1).                                  (1.1)
```

For the complete series `L=O_(P1)(M-1)`, this degree is zero.  In the affine
coordinate `t`, the Wronskian of

```text
1,t,...,t^(M-1)
```

is the nonzero constant `product_(j=0)^(M-1) j!`.  This really removes every
moving evaluation-point denominator after the appropriate divided-derivative
normalization.

For a nonspecial complete series of large degree on a curve of positive
genus, substituting `M=d+1-g` into (1.1) gives a positive degree.  Thus the
constant case is a genuine genus-zero exception.

## 2. The cylinder does not use intrinsic rational jets

The cylinder interpolation is governed by the invariant ambient vector
field

```text
D_a=sum_i a_i X_i partial_(X_i).
```

This vector field is generically transverse to `C`.  It does not descend to
a derivation of `Qbar(C)`: if `F` lies in the ideal of `C`, then `D_a F`
need not vanish on `C`.  Therefore its curvilinear jet matrix is a normal
Rees-thickening matrix, not the intrinsic jet bundle `J^(M-1)(L)` whose
Wronskian is constant on `P1`.

Replacing `D_a` by differentiation in a rational parameter `t` changes the
matrix.  The analytic small quantities then enter through local primitives

```text
Lambda_2(t)=a_2 log R_1(t)-a_1 log R_2(t),
Lambda_3(t)=a_3 log R_1(t)-a_1 log R_3(t),
```

where `R_i(t)` parametrize the torus coordinates of a rational curve.
These are not rational sections on `P1`.

## 3. Logarithmic residues forbid rational primitives

For example

```text
d Lambda_2=a_2 dR_1/R_1-a_1 dR_2/R_2.
```

At a point `p in P1` its residue is

```text
a_2 ord_p(R_1)-a_1 ord_p(R_2).                    (3.1)
```

The two orders are integers.  Since `a_1/a_2` is irrational algebraic,
(3.1) can vanish only when both orders vanish.  If all residues vanished,
both `R_1` and `R_2` would have trivial divisors and hence would be constant.
For a nonconstant counterexample curve, `d Lambda_2` therefore has a nonzero
logarithmic residue; likewise for the other nontrivial annihilator form.

Thus `Lambda_i` has logarithmic monodromy and cannot be a rational parameter
on `P1`.  The model Wronskian identity

```text
Wr(1,Lambda,...,Lambda^(M-1))
 = (product_j j!) (dLambda/dt)^(M(M-1)/2)
```

retains the divisor and denominator of the logarithmic differential.  Its
determinant is not constant, even though the underlying curve is rational.

## 4. Fixed annihilator directions still fail general position

All algebraic linear forms vanishing on the fixed direction `a` lie in the
two-dimensional coefficient plane

```text
a^perp subset Qbar^3.
```

After the normalization used in the optimal fixed-logarithm determinant,
three such coefficient vectors are still linearly dependent.  Hence one
cannot select arbitrarily many slope forms satisfying the requirement that
every set of at most three be in general position.  Repeating or taking
linear combinations of `Lambda_2,Lambda_3` only increases an isotypic
multiplicity; it does not create new directions.  This is the rank-three
instance of the multiplicity obstruction in Note 283.

## 5. No rational-curve closure

The genus-zero constant Wronskian removes moving-point height only for a
complete system of intrinsic rational jets.  The Schanuel determinant needs
either transverse ambient jets or logarithmic primitives.  The former do
not descend to the curve; the latter have unavoidable residue divisors.
Moreover the fixed line supplies only two independent annihilator forms.

Therefore the presently available Wronskian trivialization does not prove
WAMS_3 even under the additional assumption that the counterexample curve
is rational.  A successful genus-zero argument would still require a new
normal-jet trivialization compatible with logarithmic monodromy and a way to
replace the missing general-position slope supply.

## Sources

- The determinant formula for principal-parts/jet bundles on a curve and the
  classical ramification divisor of a linear series.
- The residue formula `res_p(dR/R)=ord_p(R)`.
- Notes 283, 296--300 for the slope-multiplicity and moving-base setup.

