# Modular forms and the vertical Frobenius quotient

## 1. Verdict

Modular forms can supply integral Frobenius operators, q-expansion
coordinates, Hecke correspondences, unit-root splittings, and primitive
lattices. These are relevant to `VERTICAL-QUOTIENT`. They do not by
themselves turn an arbitrary exponential-algebraic point into an algebraic
or CM modular point, and standard normalized trace operators pay exactly the
factor that must be saved in the defect-one case.

Thus the viable modular route is narrow:

```text
modular integral structure
        -> primitive vertical quotient
        -> nonzero dilation minor with p-adic gain
        -> product-formula contradiction.
```

Modularity without the middle two arrows is only a change of language.

## 2. The q-coordinate and its limitation

Writing

```text
q=exp(2 pi i tau)
```

identifies multiplicative dilation with a modular-looking operation:

```text
q |-> q^n,   tau |-> n tau.
```

For an exponential point `y=exp(c)`, one may set

```text
tau=c/(2 pi i).
```

But this introduces the period `2 pi i`. In general `tau` is neither
algebraic nor CM, so the algebraicity theorems for singular moduli and CM
periods do not apply. Modular polynomials relate `j(tau)` and `j(n tau)`;
they do not imply algebraicity of either value at this arbitrary point.

For the test value `y=1/2`, for example,

```text
tau=i log(2)/(2 pi).
```

No CM anchor is present. This is why a direct appeal to modularity cannot
prove the irrationality of `log(2)log(3)`.

## 3. Exact local q-expansion ledger

Consider the mixed-Frobenius local model with one modular parameter. On the
associated graded it is

```text
A=k[[q]]  -->  B=k[epsilon]/(epsilon^p)[[q]],
q |-> q^p.
```

As an `A`-module, `B` has basis

```text
epsilon^j q^a,  0<=j,a<p,
```

and therefore rank `p^2`. The `q` residue classes contribute one factor
`p`; the vertical nilpotent thickness contributes the other.

The ordinary q-expansion operators see the horizontal factor clearly:

```text
V_p f(q)=f(q^p),
U_p(sum a_n q^n)=sum a_(pn) q^n.
```

They do not canonically remove the `epsilon` factor. Reduction modulo
`epsilon` removes it, but may also kill a determinant divisible by the
uniformizer. A q-expansion principle detects nonzero modular forms; it does
not automatically prove that a newly constructed auxiliary determinant is
primitive at every required prime.

## 4. Why the normalized trace is critical, not winning

For a finite flat degree-`p` horizontal Frobenius, the trace is typically
divisible by `p`, and `U_p` is modeled by a normalized trace `Tr/p` on the
appropriate ordinary correspondence. The division by `p` costs `log p`.

In a hypothetical minimal Schanuel counterexample with `m-r=1`, the raw
Frobenius rank gain is also exactly `log p` per block. Consequently the
standard normalization leaves zero strict gain:

```text
gain - normalization cost = log p - log p = 0.
```

This agrees with the mixed-Kunz rank `p^(r+1)` in
`16-frobenius-prank-defect.md`. Ordinary projection or unit-root invertibility
can reorganize the same lattice, but it is useful for this route only if its
integral saturation cost is strictly smaller than `log p`.

## 5. What the standard modular tools really contribute

### q-expansion principle

It can certify primitivity if one explicitly exhibits a Fourier coefficient
which is a unit. It does not produce such a coefficient for the auxiliary
determinant automatically.

### Hasse invariant

Since the Hasse invariant has q-expansion congruent to `1 mod p`, it can
shift weights without changing a mod-`p` q-expansion. This is valuable for
placing different determinant entries in a common weight, but it does not
remove vertical ramification thickness.

### Ordinary unit-root splitting

It gives a Frobenius-stable direct summand of the Gauss--Manin object and can
prevent some denominators. It acts on cohomological or differential data;
an additional argument is needed to show that the scalar interpolation
minor lands primitively in that summand.

### Hecke correspondences

They generate many algebraically related sample points and may replace a
rectangular dilation grid by an arithmetic correspondence packet. Their
degrees, bad reduction, and trace normalizations must all be included in the
height ledger.

## 6. TARGET MODULAR-VQ

Construct a family of modular or automorphic auxiliary sections `s_p` and a
functional `lambda_p` such that, for a positive-density set of primes:

1. `lambda_p(s_p)` is the required complex tensor-confluent minor and is
   nonzero after quotienting genuine subgroup collisions;
2. its q-expansion has an explicitly identified unit coefficient, proving
   vertical primitivity rather than merely mod-`p` nonvanishing;
3. Frobenius or Hecke rank is at most `p^r` for the `p^m` dilation packet;
4. all weight shifts, traces, levels, and ramification have total cost
   `<(m-r) log p` per block;
5. the construction is uniform enough in `p` for a global product formula.

The strict inequality in clause 4 is the decisive test. Standard `Tr/p`
meets it with equality when `m-r=1`, so a new primitive projector, a
determinant-level cancellation, or a multi-prime collective saving is
required.

## 7. Relation to symplectic geometry

The Gauss--Manin bundle of an abelian family carries a symplectic pairing,
and the Hodge and unit-root pieces are Lagrangian in the ordinary setting.
This can make a determinant self-dual and can cancel paired elementary
divisors. Such a cancellation would be useful only if it removes the single
vertical elementary divisor responsible for the extra factor `p`.

This yields a concrete symplectic subtarget:

### TARGET LAGRANGIAN-CANCEL

Prove that the relevant mixed-Frobenius determinant on a self-dual
Gauss--Manin lattice has vertical elementary divisors in paired form, while
the interpolation functional selects a primitive half-determinant whose
valuation is smaller by at least one full `log p` block.

Without this integral elementary-divisor statement, symplectic geometry
does not change the arithmetic balance.
