# Algebraic closed-point specialization of the collision minor

## 1. The selected Plucker coordinate is a regular function

Let `Delta_(n,x)` be the nonzero Newton-column Plucker coordinate supplied
by notes 265--267.  After clearing the fixed frame, Noether, and exceptional
divisors, it is a nonzero regular function on a dense open subset of the
fixed algebraic model of `W`.

Add to its zero divisor:

1. the singular and branch divisors of the fixed Noether chart;
2. the divisor where the selected radial/tangent `2 x 2` frame minor
   vanishes; and
3. all fixed denominators used in the divided Newton/Hasse lattice.

The resulting divisor depends on `(n,x)`, but is still proper because
`Delta_(n,x)` is nonzero in the function field.

## 2. Bounded-height avoidance

### LEMMA 2.1

For every `(n,x)` there is a closed point

```text
w_(n,x) in W(Qbar)                                        (2.1)
```

outside the divisor of Section 1, with normalized absolute height

```text
h(w_(n,x))=O_W(1).                                        (2.2)
```

### Proof

Use the fixed finite Noether normalization of note 249.  On its base
torus, torsion points are Zariski dense and have height zero.  The norm of
the proper divisor in Section 1 is a proper divisor on the base, so some
torsion point avoids it.  Choose any point in the finite fibre.  Height
functoriality for the fixed finite morphism gives (2.2). `square`

The degree of the avoided divisor is irrelevant: the torsion point may
have growing order and field degree, while normalized height remains zero.

## 3. The same determinant on both sides

At `w=w_(n,x)`, the selected frame and Newton columns are defined and

```text
Delta_(n,x)(w)!=0.                                        (3.1)
```

The entries of the global jet matrix at `w` are the radial divided
Hasse--Taylor tests of the corresponding entire trajectory functions.
Changing the global section rows to the tangent Hasse frame at `w` gives
exactly the block moment rows used to define `Delta_(n,x)`.  Thus (3.1) is simultaneously:

1. a nonzero algebraic number to which the product formula applies; and
2. the analytic full-row determinant to which the collision lemma of note
   254 applies.

No transport from the transcendental counterexample point to the identity
is used.  The counterexample point is needed to define the irreducible
counterexample locus and its differential restriction map; the determinant
is evaluated at a separate algebraic point of that same locus.

The analytic saving here is the collision saving of note 254: within one
tangent group, distinct determinant rows must use distinct Taylor degrees.
It is not a common order-`T` zero of every selected column function.

## 4. Uniformity over conjugates

The number fields containing `w` may grow.  This causes no loss because all
heights are normalized by field degree.  Fixed rational functions of `w`
have average logarithmic size `O_W(1)` by (2.2).  Summing the analytic
collision estimate over the archimedean embeddings therefore gives

```text
sum_(sigma|infinity) log|Delta(w)^sigma|
 <=-[K:Q] c nT^2 log x
   +[K:Q] O_W(nT^2+nTn+nTU).                              (4.1)
```

Finite places are controlled by the primitive divided-power lattice and
the explicit fixed divisors already included in note 267.  Its height
bound gives the opposite product-formula estimate

```text
sum_v log|Delta(w)|_v=0,
negative finite/local contributions
 >=-[K:Q] O_W(nT^2+nTn+nTU).                              (4.2)
```

## 5. Conditional noncharacteristic collision contradiction

Choose fixed `kappa>=2`, set

```text
U=kappa n,          T=xn,
```

fix `x`, and then let `n` be sufficiently large for the rank theorem of
note 265.  Equations (4.1)--(4.2) contradict the product formula once `x`
is sufficiently large, because the negative coefficient contains
`log x` while all normalized arithmetic and frame constants are bounded
independently of `x`.

### CONDITIONAL THEOREM 5.1

Subject to the minimal-envelope reduction, principal-symbol
identification, and the normalization-scalar estimate (5.1) of note 267,
the noncharacteristic minimal-envelope branch is impossible.

### Proof

Notes 265--266 give full row rank and the collision lower count.  Note 267
gives the projective row-lattice height, while its additional scalar target
identifies that primitive coordinate with the analytic normalization.
Lemma 2.1 specializes that same minor at a bounded-height algebraic point.
The collision upper bound and product-formula lower bound are (4.1)--(4.2),
and `x->infinity` gives the contradiction. `square`

## 6. Scope

This closes the two-center specialization audit for the full-row route,
but not the normalization-scalar audit.
It does not by itself exclude the characteristic/additive-cylinder branch,
where the radial/tangent `2 x 2` frame minor vanishes identically and the
two-frequency reduction of note 266 is unavailable.  That branch must be
returned to the toric-cylinder reduction of notes 246--247 with the new
full-row determinant method adapted to a toric tangent coordinate.
