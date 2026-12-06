# 726. Repelling Mahler dynamics reconstructs the Kummer branch gap

The logarithm satisfies an exact polynomial dynamical equation, suggesting a
Mahler-type attack.  The direction of the dynamics is wrong, however, and
its inverse tree is exactly the Kummer branch packet of Note 723.

## 1. Exact Schroeder equation

For an integer `r>=2`, set

```text
Phi_r(z)=(1+z)^r-1,       f(z)=log(1+z).
```

On a chosen branch near zero,

```text
f(Phi_r(z))=r f(z).                                      (1.1)
```

Thus `f` is the Koenigs linearizing coordinate of the fixed point `z=0`.
The multiplier is `Phi_r'(0)=r>1`, so zero is repelling.  This is the
opposite of the standard Mahler situation, where the forward orbit of a
regular algebraic evaluation point contracts toward the power-series origin.

For example, the forward orbit of `z=1` is

```text
Phi_r^n(1)=2^(r^n)-1,
```

which escapes every fixed analytic disc around zero.

## 2. The inverse tree is Kummer theory

The `r^n` inverse images of `1` satisfy

```text
1+z_(n,k)=zeta_(r^n)^k 2^(1/r^n),       0<=k<r^n.
```

Their logarithmic lifts are

```text
f(z_(n,k))=(log 2+2 pi i k)/r^n                         (2.1)
```

after compatible branch choices.  Equation (1.1) sends every value in (2.1)
to `log 2`, but an algebraic automorphism of the roots does not by itself
transport the selected complex logarithm.  Exploiting the full inverse tree
therefore requires precisely the complex--etale branch compatibility called
`KGC` in Note 723.

The same construction for `z=2` gives the Kummer roots of `3`, so the pair
`log 2,log 3` produces the product of the two Kummer trees, not a new finite
Mahler system.

## 3. Degree--height balance

For primes and levels at which `X^(r^n)-2` is irreducible,

```text
[Q(2^(1/r^n)):Q]=r^n,
h(2^(1/r^n))=(log 2)/r^n.
```

Consequently

```text
degree * height = log 2.                                 (3.1)
```

The growing algebraic orbit is exactly offset by shrinking height.  A norm
argument gains many conjugates only if the analytic relation is known on
those conjugates; (2.1) shows that this is again the missing branch
propagation.  Iterating inverse branches alone creates no surplus capable of
forcing a polynomial relation to vanish.

## 4. Why standard Mahler lifting does not apply

Standard one-variable Mahler theory uses

```text
g(z^r)=A(z)g(z)
```

with `g` analytic at zero and an algebraic point `alpha`, `0<|alpha|<1`,
whose forward orbit `alpha^(r^n)` tends to zero while staying in a fixed
number field.  This supplies:

1. a finite difference module;
2. a contracting algebraic orbit;
3. controlled heights and denominators along that orbit; and
4. a zero estimate which lifts value relations to functional relations.

For (1.1), forward iteration expands.  Inverse iteration contracts but
passes through extensions of unbounded degree and introduces all root-of-
unity branch labels.  Replacing `w=1+z` by `w^{-1}` makes the algebraic point
contract under `w -> w^r`, but `log w` is singular at the attracting fixed
point `w=0`, so it is not a Mahler power series there.

The E/Mahler lifting theorem of Adamczewski--Faverjon and the 2026 linear-
disjointness theorem for Mahler values therefore do not cover this repelling
logarithm system.

## 5. Relation to arithmetic dynamics

Poincare/Koenigs and Boettcher-coordinate results classify many functional
dependencies and some special values for nonexceptional polynomial maps.
The power map is exceptional.  Its local linearizer is the exponential and
its inverse is the logarithm, so a general algebraic-independence theorem for
its inverse-coordinate values at algebraic points would contain the
logarithmic case of Schanuel.

The arithmetic-dynamics viewpoint is still useful: it shows that a viable
new input must break the exact balance (3.1), for example by producing extra
finite-place divisibility or a branch-compatible norm.  Without such an
input, repelling dynamics is only KGC in different coordinates.

## Primary sources

- Adamczewski--Faverjon, algebraic relations between E- and Mahler values:
  https://arxiv.org/abs/2303.05997
- Adamczewski--Faverjon, linear disjointness of Mahler value algebras:
  https://arxiv.org/abs/2611.12396
- Pakovich, algebraic dependencies between Poincare functions:
  https://arxiv.org/abs/2106.05770
- Xie, arithmetic dynamics and Boettcher-coordinate transcendence:
  https://arxiv.org/abs/2202.09032

## Status

- `THEOREM`: the inverse tree of the logarithmic Schroeder equation is the
  Kummer root tree with the usual additive branch labels.
- `THEOREM`: its degree--height product remains constant at every level.
- `BARRIER`: repelling Mahler dynamics supplies neither a contracting
  fixed-field orbit nor complex--etale branch propagation.
- `TARGET`: find an arithmetic gain beyond (3.1), not merely another
  reparametrization of the same inverse tree.
