# Boundary torsion is killed by the full Koszul finite difference

## 1. Arithmetic dimension and the missing rank count

Let `W` be a projective arithmetic model of the counterexample locus.  Its
generic fibre has dimension `m-1`, so its arithmetic dimension is `m`.
In the noncharacteristic branch, every nonterminal boundary contribution
to the pointed Rees cone carries:

1. the exterior Koszul packet of the `m-1` tangential Hasse directions;
2. one active normal Koszul factor from the radial/curvilinear comparison.

Thus its class in the filtered Grothendieck group is divisible by

```text
lambda_(-1)(E_tan^*) lambda_(-1)(N_act^*),                  (1.1)
```

whose total rank is `m`.  The terminal socle is excluded from (1.1): it is
the boundary quotient left after the active normal factor has been removed.

## 2. Finite-difference cancellation

For a line-bundle shift `L`, multiplication by `1-[L^(-1)]` acts on an
arithmetic Hilbert polynomial as one finite difference.  More generally,
the splitting principle turns (1.1) into an `m`-fold finite difference.

### THEOREM 2.1 -- TOTAL BOUNDARY DETERMINANT HAS NO HILBERT GROWTH

Let `M_T` be any coherent boundary homology family arising from the
nonterminal radial comparison, with radial thickness at most `T` and fixed
geometric support.  After the normal and frame divisors of notes 228 and
243 are saturated, the determinant-of-cohomology contribution of

```text
M_T tensor lambda_(-1)(E_tan^*)
    tensor lambda_(-1)(N_act^*)                             (2.1)
```

has logarithmic height

```text
O_W(T+U+V),                                                 (2.2)
```

independent of the tangential Hilbert state count.

### Proof

The arithmetic Hilbert polynomial on an arithmetic scheme of dimension
`m` has degree at most `m`.  Each exterior factor in (2.1) takes one finite
difference, with its fixed line-bundle degree recorded in the difference
step.  The total of `m` factors therefore annihilates every positive-degree
term.  The remaining constant is an intersection number of fixed tangent,
normal, and boundary classes.

The curvilinear quotient `O[z_1]/(z_1^T)` has a filtration with `T`
rank-one graded pieces.  Additivity of the determinant functor makes its
contribution at most `T` times the fixed constant.  Source shifts and the
fixed compactification gauges contribute linearly in `U+V`; vertical bad
primes are finite and their local lengths obey the same filtration.  This
proves (2.2). QED.

Equivalently, under the arithmetic Chern character,

```text
ch(lambda_(-1)(E_tan^*) lambda_(-1)(N_act^*))              (2.3)
```

starts in codimension `m`.  Only its top fixed intersection survives on
the arithmetic `m`-fold.  This is the coordinate-free form of the same
finite-difference proof.

## 3. Why the terminal line is not cancelled

The terminal class is the socle `z_1^(T-1)` paired with the anchor row.
Passing to it removes the active normal Koszul factor.  Its class therefore
contains only `m-1` finite differences, and an arithmetic degree-one term
can survive.  That surviving term is exactly the pointed rank-two/Jacobi
string of notes 193 and 221.

Thus Theorem 2.1 cancels boundary torsion without cancelling the desired
terminal coefficient.  This distinction is lost if one bounds all terms
of the Rees complex separately.

## 4. What the determinant statement does not prove

Theorem 2.1 controls the alternating determinant of all boundary torsion.
It does not by itself bound the maximum slope of the single first-survival
line.  A lattice may have a small total degree while one quotient carries
nearly all of it, exactly as explained in note 191.

### TARGET 4.1 -- SELF-DUAL BOUNDARY SATURATION

Use the curvilinear Gorenstein pairing to identify the first-survival
quotient with the dual of an integrally saturated opposite terminal
subline, with comparison slope `O_W(T+U+V)`.  Equivalently, prove that the
finite source image and its annihilator are primitive opposite flags in
the canonical socle pairing.

Under this target, Theorem 2.1 removes the determinant contribution of all
other boundary pieces and Reduction 3.1 of note 244 applies.  Without the
integral opposite subline, the total determinant cancellation cannot be
used as a pointed height bound.

Notes 224--225 prove Target 4.1 for the explicit arity-two checkerboard
model.  Its all-arity or arbitrary toric-codimension-two version remains
the active global boundary theorem.

Note 248 proves the height-one local part: saturated opposite quotients
pair primitively under the curvilinear Gorenstein form, so no hidden
finite-prime Smith factor remains. It also gives a self-dual arithmetic
lattice with total degree zero and arbitrarily large maximum slope. Thus
the unresolved part of Target 4.1 is specifically the bounded global
Newton/Hasse realization of the opposite quotient after determinant of
cohomology, not local primitive duality.

## 5. Exact scope

The theorem concerns the total determinant of nonterminal boundary
homology, which retains all `m` Koszul differences.  It does not control an
individual terminal quotient, and it does not manufacture the missing
frequency direction when `dh_1(a)=0`.
