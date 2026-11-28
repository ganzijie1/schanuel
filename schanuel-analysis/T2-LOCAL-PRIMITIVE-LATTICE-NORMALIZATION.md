# T2 local primitive-lattice normalization theorem

Date: 2026-11-26

## 1. Verdict

The rational odd/even terminal frames in
`T2-ALL-PARITY-LOCAL-WEIGHTED-TERMINAL.md` admit primitive integral
normalizations with only polynomial denominator, saturation index and basis
height.  Because all local matrix dimensions are fixed, their complete
logarithmic normalization cost is

```text
O(log(j+1)).                                           (1.1)
```

This closes the possibility of an exponential **local** BIR denominator.  It
does not construct the global stabilized T2 lattice, identify it with the T4
endpoint, or compute the exact minimum denominator or exact BIR index.

## 2. Fixed-dimensional rational-frame lemma

Let `F(j)` be an `n x r` rational matrix, with fixed `n,r`, whose entries are
rational functions in the integer parameter `j>=j0`.  Assume:

1. numerator and denominator degrees and coefficient heights are fixed;
2. every displayed denominator is nonzero on `j>=j0`;
3. `rank F(j)=r` on this range.

After clearing the finitely many rational coefficients, let `Q(j)` be the
product of the entry denominators and put

```text
A(j)=Q(j)F(j) in Mat_(n x r)(Z).                      (2.1)
```

There are constants depending only on the displayed rational matrix such that

```text
1 <= Q(j) <= C(j+1)^d,
||A(j)||_infinity <= C(j+1)^e.                        (2.2)
```

Let

```text
L_0(j)=A(j)Z^r,
L_sat(j)=(span_Q F(j)) intersect Z^n.
```

The standard determinantal-divisor theorem gives

```text
[L_sat(j):L_0(j)]
 = gcd{absolute r-minors of A(j)}.                    (2.3)
```

Hadamard's inequality and (2.2) imply

```text
[L_sat:L_0] <= r^(r/2) C^r(j+1)^(er).                (2.4)
```

Consequently the primitive exterior generator is obtained from any nonzero
column wedge of `A` by division by (2.3), and both the clearing map and the
saturation map have polynomial height.  Fixed-dimensional Hermite reduction
also gives a based matrix for `L_sat` and comparison matrices of polynomial
height.  Thus all their logarithmic norms are `O(log(j+1))`.

This argument is integral.  A nonzero rational minor proves the rank, while
the gcd of the cleared integral minors, not that rational minor itself, owns
the saturation index.

## 3. Application to the all-parity terminal packet

The odd and even terminal constructions use fixed matrices and fixed charts.
Their entries are explicit rational functions of `j`.  The existing audits
prove:

```text
j>=3;
all displayed denominators are nonzero;
terminal rank=4;
the joint compatibility rank is certified by a fixed 6-row chart;
odd/even entry and inverse heights are polynomial in j;
min(|m_A|,|m_C|,|m_AC|) >= 75/(29j^3).                (3.1)
```

Therefore the lemma applies separately to each fixed parity chart and to the
rank-four terminal image.  It produces a primitive local lattice

```text
L_term(j)=span_Q(TerminalImage(j)) intersect Z^n      (3.2)
```

with polynomial clearing denominator, polynomial BIR saturation index and
polynomial based comparison.  Under any ambient positive Gram already defined
on the same rational coordinate space, restriction to (3.2) remains positive;
changing from the cleared columns to a primitive basis contributes only the
`O(log(j+1))` coordinate cost in (1.1).

For any polynomial assignment `j<=N^c`, this becomes `O(log N)`, hence is
strictly subcritical relative to the Roy scale `N^(27/20)`.

## 4. Exact boundary

The theorem closes only the local existence-and-height part of primitive
normalization.  `T2-SEVEN-LAYER-INTEGRAL-LATTICE-BUNDLE-AUDIT.md`
subsequently extends the coordinate lattice to all 45 exterior coordinates
and all seven layers along every shared-mode colour ray.  Its transported
bases make those colour steps integrally equal to the identity and supply a
positive polynomial-height Gram.  It also proves that one fixed invariant
lattice is impossible because the exterior determinant is
`((j+1)/j)^117`.

The following genuinely global parts remain open:

```text
exact minimum local denominator and exact BIR index;
changing-mode attachment to the seven-layer lattice bundle;
cap-to-bottom energy on that lattice;
identification with the actual T4 saturated quotient;
the pullback identity for the actual positive Gram;
CommonRoy Gate I and Schanuel's conjecture.
```

In particular, a primitive lattice canonically associated to a rational
subspace is not yet a based map to a separately constructed T4 lattice.

## 5. Checker

`computations/t2_local_primitive_lattice_normalization.py` verifies the
determinantal-divisor identity, saturation and polynomial bounds on two
nontrivial fixed-dimensional rational polynomial frame families.  The checker
tests the integral lemma; the application to T2 uses the already-certified
fixed rational formulas and rank bounds in (3.1).
