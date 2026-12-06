# Modular cusp jets and the boundary complex

## 1. The boundary operator is an Euler falling factorial

Let

```text
q=exp(a z),        theta=q d/dq=(1/a) partial_z,
B=2L+1.
```

The frequency space and its square-free annihilator from notes 56 and 58
become

```text
E_B=span {1,q,...,q^(B-1)},
P(partial_z)=a^B (theta)_B,
(theta)_B=theta(theta-1)...(theta-B+1).             (1.1)
```

Equivalently,

```text
(theta)_B=q^B d^B/dq^B.                            (1.2)
```

Thus the boundary recurrence is already written in the local differential
language of a modular cusp.  The higher generalized-frequency blocks are

```text
direct_sum_(v=0)^(B-1) q^v K[log(q)]_(<h),          (1.3)
```

and `P^h` kills (1.3).  This is the logarithmic, unipotent thickening of a
length-`B` cusp jet.

### THEOREM 1.1 -- CUSP-COORDINATE IDENTIFICATION

Equations (1.1)--(1.3) identify every layerwise annihilator chain in the
lower boundary chart with `B` ordinary nilpotent Jordan chains for the Euler
operator at a cusp.  The same statement holds in the reflected upper chart.

### Proof

On `q^v K[log(q)]`, the operator `theta-v` is differentiation with respect
to `log(q)`.  In `(theta)_B`, all factors other than `theta-v` are invertible
on the associated generalized `v`-eigenspace.  Consequently

```text
ker((theta)_B^h)
 = direct_sum_(v=0)^(B-1) q^v K[log(q)]_(<h).
```

This also proves that the result is independent of the nonzero scale `a`.

## 2. An exact modular lift of the finite frequency box

Let `E_4` and `Delta` be the normalized Eisenstein series and discriminant,
so that

```text
E_4=1+O(q),        Delta=q+O(q^2),
```

with integral Fourier coefficients.  For `0<=v<B` put

```text
F_v=Delta^v E_4^(3(B-v)) in M_(12B)(SL_2(Z)).       (2.1)
```

Then

```text
F_v=q^v+O(q^(v+1)).                                (2.2)
```

### THEOREM 2.1 -- UNITRIANGULAR MODULAR-JET LIFT

Reduction modulo `q^B` maps the span of the `F_v` isomorphically onto

```text
K[q]/(q^B).                                        (2.3)
```

Over `Z`, its matrix in the ordered bases `(F_0,...,F_(B-1))` and
`(1,q,...,q^(B-1))` is unit upper triangular.  Hence the finite frequency
box has a denominator-free lift to modular forms of one common weight.

### Proof

Equation (2.2) makes the truncated Fourier-coefficient matrix upper
triangular with diagonal entries one.  Its determinant is one, proving all
claims.

This theorem gives modular forms a concrete role in the present route: they
can globalize the local frequency basis while preserving its integral cusp
jets.

### THEOREM 2.2 -- TRUNCATED HEIGHT COST

Uniformly for `0<=v<B`,

```text
log max_(0<=n<B) |[q^n]F_v| = O(B log B).          (2.4)
```

### Proof

For `n<B`, the coefficients of `E_4` are bounded by `O(B^3)`. A coefficient
of `E_4^(3(B-v))` is a sum over weak compositions of an integer at most `B`
into at most `3B` parts. There are `exp(O(B))` such compositions, and every
product is at most `exp(O(B log B))`. In
`Delta^v=q^v product_(m>=1)(1-q^m)^(24v)`, a term of degree below `B` uses at
most `B` nonconstant factors, each bounded by a power of `24B`; the same
bound follows. Convolution preserves `exp(O(B log B))`.

The checker

```text
tools/check-modular-cusp-jet-lift.py
```

verifies the unitriangular matrices over the integers for `1<=B<=8`. The
height bound shows that the modular lift costs the same `B log B` scale
already allowed in the jet--Siegel ledger; it does not yet give a strict
archimedean gain.

## 3. What is not preserved automatically

The lift in Theorem 2.1 is a vector-space lift, not yet a lift of the
boundary complex.  There are three obstructions.

1. A polynomial in `q` is not normally a modular form.  Each `F_v` has an
   infinite Fourier tail, so `(theta)_B F_v` is not zero.
2. The raw operator `theta` is not a fixed-weight modular covariant
   derivative.  Serre derivatives introduce `E_2`, while Rankin--Cohen
   brackets cancel the same anomaly through weight-dependent lower terms.
3. The rational anchor corresponds to evaluation at cusp parameters such
   as `q=1/2` and `q=1/3`.  The associated points
   `tau=i log(2)/(2 pi)` and `i log(3)/(2 pi)` are not known CM or
   Hecke-related points.  Modular lifting therefore does not make the
   anchor algebraic.

### BARRIER 3.1 -- JET-LIFT IS NOT COMPLEX-LIFT

Agreement modulo `q^B` proves agreement of the finite cusp-jet quotient,
but it does not imply that the full boundary differential, its terminal
cokernel, or anchor evaluation is preserved.  Any modular proof must
construct an actual chain map and control its Fourier tails.

## 4. Rankin--Cohen brackets and the Hamiltonian weights

Rankin--Cohen brackets are the projectively `sl_2`-equivariant
bidifferential operators on modular forms.  Representation-theoretically
they are transvectants between binary-form weight modules.  This is the
same `sl_2` structure that appears in note 59:

```text
Sym^b: weights -b,-b+2,...,b.
```

The match explains two features of the computed boundary resolution:

- even and odd `b` cannot mix;
- a new extremal line can occur only when passing
  `Sym^b -> Sym^(b+2)`.

It does not by itself prove the observed `4,2` homology law, because the
frequency annihilator and the truncation `0<=i,j<=L` must also be
intertwined.

### TARGET RC-TAIL-CHAIN-MAP

Using the unitriangular basis (2.1), construct modular covariant operators
whose maps on `q`-jets are the lower and upper boundary differentials of
notes 56--58.  The required construction must prove:

1. its associated graded operators are the relevant Rankin--Cohen
   transvectants on each `Sym^b`;
2. its Fourier-tail correction is triangular and has unit diagonal;
3. its odd homology consists of one new lowest-weight line at
   `b=1,3,5,...`, while its even complex is exact;
4. cusp-residue duality agrees with the Macaulay pairing of note 60.

If this target holds, modular representation theory proves
`HAMILTONIAN-SELF-DUALITY`, and the unitriangular Fourier correction is a
candidate mechanism for `FREQUENCY-UNIT-STABILITY`.

## 5. Arithmetic use after exactness

The forms (2.1) have integral expansions and a common weight.  Once an
exact chain map is available, the valence formula and cusp metrics can be
used to compare high-order vanishing with global size.  This is precisely
the kind of arithmetic input used by Nesterenko's method.

The order of work is essential:

```text
boundary exactness
 -> integral modular chain lift
 -> cusp/global norm estimate
 -> relative D-property and two-radius contradiction.
```

Using a valence or slope estimate before proving the chain lift would count
the infinite modular tails rather than the original finite frequency
system.

## 6. Verdict

Modular forms can be used in the main line in two serious ways:

```text
Rankin--Cohen/sl_2 structure -> candidate proof of tail exactness,
integral cusp jets           -> candidate arithmetic height control.
```

They do not currently provide a direct special-value proof of the
irrationality of `pi+e` or `log(2)log(3)`.  For those numbers the missing
step remains elimination at non-CM modular parameters.  The immediate
research target is therefore `RC-TAIL-CHAIN-MAP`, tested first on the exact
`b=1` and `b=3` blocks already isolated computationally.
