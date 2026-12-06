# Cartier descent detects rank but creates no divisibility

## Status

- `THEOREM` records the Cartier action on logarithmic differentials.
- `CALCULATION` identifies Frobenius-orbit descent and the associated Moore
  determinant.
- `BARRIER` applies these facts to the ordinary logarithmic-jet determinant:
  Cartier detects nonsplit projective rank but supplies no new positive
  `p`-adic valuation.

This is an audit of the present finite-place mechanism, not a theorem
excluding every possible crystalline or syntomic construction.

## 1. The relevant differential is logarithmic

On the torus put

```text
omega_b=sum_i b_i dlog X_i.
```

For the two transverse logarithmic forms in the rank-three problem one may
take, for example,

```text
b=(a_2,-a_1,0),
omega_b=a_2 dlog X_1-a_1 dlog X_2=d Lambda_2.
```

After reduction at a good prime `mathfrak p` with perfect residue field `k`,
the Cartier operator is `1/p`-linear and satisfies

```text
C(dlog f)=dlog f,
C(c omega)=c^(1/p) C(omega).
```

Consequently

```text
C(omega_b)=omega_(b^(1/p)),
C^j(omega_b)=omega_(b^(p^(-j))).                 (1.1)
```

Thus Cartier does produce the inverse-Frobenius orbit of the coefficient
direction.  It does not multiply a logarithmic differential by `p`: the
whole logarithmic part is the unit-root part of this calculation.

## 2. Orbit trace only descends to a rational direction

Suppose `k=F_(p^f)`.  Summing a complete orbit gives

```text
eta=sum_(j=0)^(f-1) C^j(omega_b),
C(eta)=eta.
```

Its coefficients are Frobenius traces and therefore lie in `F_p`.  Hence
`eta` is an `F_p`-linear combination of the `dlog X_i`; after choosing
integer representatives, it is the logarithmic differential of one
rational monomial.

More generally, semilinear descent produces an `F_p`-basis of the same
coefficient space.  It repackages the `f` conjugate coordinates but does
not create more jet conditions or a larger valuation.  Taking a norm of
the complete orbit similarly multiplies both the valuation ledger and the
arithmetic height/denominator ledger by `f`.

## 3. The Moore determinant is normally a unit

The determinant of Frobenius-conjugate coefficient rows is a Moore
determinant.  For coefficients `c_1,...,c_r`,

```text
M(c_1,...,c_r)=det(c_i^(p^j))_(i,j=0,...,r-1).
```

It is nonzero exactly when the `c_i` are linearly independent over `F_p`.
At the good primes where the reduced projective direction has rank `r`, the
relevant nonzero Moore minor is a residue-field unit.  It detects the rank
but contributes valuation zero.  Primes where every such minor vanishes
are controlled by the fixed discriminants/minors of the coefficient field;
apart from the already counted reduction phenomena, they form only the
exceptional finite-place ledger.

There is also a dimensional warning.  On the normalization of the
counterexample curve, `Omega_C^1` has rank one, so exterior products of two
restricted one-forms vanish identically.  Nonzero Moore wedges live in the
ambient torus coefficient space, not as additional independent
differentials on the curve.

## 4. Hasse--Witt does not change this local slope

Passing to logarithmic de Rham cohomology makes the same feature
coordinate-free.  Cartier carries `dlog` classes isomorphically across the
Frobenius twist.  These classes have slope zero for the normalized
Cartier/de Rham--Witt operator (equivalently after the natural Tate twist).
The unnormalized crystalline Frobenius convention inserts a factor `p` in
degree one; note 304 checks that this is exactly the Tate-weight factor and
not an additional divisibility gain.  A Hasse--Witt or Cartier matrix can therefore record rank
loss, but on the ordinary/good locus its relevant determinant is a unit.

Extra divisibility could occur at exceptional nonordinary primes, but a
fixed Hasse invariant or determinant has only a fixed divisor.  Without a
new growing family of cohomology classes, this gives `O(S)` rather than the
missing `S log S` main term.

## 5. Consequence for the rank-three program

Notes 302 and 303 now separate the two possible benefits of nonsplit
Frobenius:

```text
Euler-jet digit decomposition  -> more Frobenius directions, same row count;
Cartier descent                -> detects their F_p-rank, no p-adic gain;
orbit trace/norm               -> rational descent, same degree cost;
Moore/Hasse--Witt determinant  -> generically a unit.
```

Therefore ordinary Cartier/Frobenius coupling cannot restore the missing
`[L:Q]` factorial copies.  A viable cohomological route would have to leave
the unit-root `dlog` subspace and produce a growing positive-slope object
whose integral structure is still tied to the selected complex logarithmic
branch.  That last compatibility, not Frobenius rank by itself, is the
unresolved requirement.

## Sources

- Brion--Kumar, *Frobenius Splitting Methods in Geometry and
  Representation Theory*, Appendix A.3: Cartier isomorphism and
  `C(dlog f)=dlog f`.
- Kato's logarithmic Cartier isomorphism, as summarized in the log-toroidal
  formulation cited in reference 92.
- Note 302 for the residue-projection factorial count.
