# Universal incidence discriminant target

## 1. The correct global family

Let `L_(A,B)` be the coefficient lattice of bidegree `(A,B)` polynomials and
let `X=V(G)` be the hypothetical fixed curve through `(log 2,log 3)`.  For

```text
q_(m,k)(U,V)=D^kP(mU+V,3*2^m),
0<=m<M, 0<=k<K,
```

form over `Z` the universal incidence scheme

```text
I_N={(P,x) in P(L_(A,B)) x X : q_(m,k)(P)(x)=0 for all m,k}.
```

The complex multiplicity estimate proves that the characteristic-zero fiber
of `I_N` is empty once `K>A`, `M>AB/K`, and the optimized parameter
inequalities hold.  This statement uses every translation node; one or two
fixed nodes do not suffice.

## 2. Arithmetic discriminant

Because the generic fiber is empty, the image of `I_N` in `Spec Z` is
supported on finitely many primes, apart from the fixed bad-reduction primes
of `G`.  Define `Delta_N` to be an annihilator of the corresponding universal
incidence/Koszul torsion.  Then, for every primitive specialization `P`, a
prime at which the full curve-conditioned jet ideal acquires a common zero
must divide `Delta_N`.

This removes the coefficient height from the *support* problem.  The desired
quantitative theorem is stronger:

```text
log ||torsion certificate line||
 <= O_G(N^kappa polylog N + M^2 + AB/K polylog N),         (UD)
```

uniformly in primitive `P`.  Every exponent on the right is below `u` for
the optimized Roy parameters.

Equivalently, arrange the coefficients of `P` in a vector `a`.  The full jet
tuple is

```text
q(P)=E_N(U,V) a,
```

where the rectangular orbit-evaluation matrix `E_N` is independent of `P`.
The empty generic incidence says that `E_N` has full column rank at every
complex point.  Its determinantal ideal controls which reductions can lose
this property.

## 3. Finite-characteristic heuristic

If a Philippon--Ghidelli multiplicity estimate is available in
characteristic `p` above the degree and jet ranges, a common zero for the
whole orbit forces either small characteristic or a short orbit.  A coarse
candidate support is

```text
p<=K,
or p divides product_(d<=AB/K)(2^d-1),
or p is a fixed bad prime of G.
```

The logarithm of the radical of this set is at most

```text
O(K+(AB/K)^2)=N^(max(kappa,2(t_0+t_1-kappa))+o(1)),
```

which is subcritical.  Ghidelli's quoted theorem is stated over `C`, so this
finite-characteristic transfer is not yet proved.  Frobenius phenomena make
the restriction on `p` essential.

## 4. The unresolved multiplicity of bad primes

A small radical is not enough.  The local certificate index can contain high
powers even when all input entries are p-adic units; the cancellation family
in `TROPICAL-PLUCKER-LIPSCHITZ-TARGET.md` demonstrates this.  The missing
part of `(UD)` is therefore a bound on torsion *length*, not merely its
support.

Standard universal Macaulay determinants multiply the structural entry
height by the coefficient dimension `AB` and are supercritical.  A valid
proof must exploit the overdetermined orbit complex, for example through:

- a divided-power integral model whose denominators are controlled by
  `K!` and orbit-collision factors;
- determinant-of-cohomology cancellation in the universal Koszul complex;
- an arithmetic moving lemma selecting many independent node subsets and
  taking their primitive gcd;
- a finite-characteristic multiplicity forest with quantitative lifting.

There is also a logical restriction.  A low-evaluation-norm identity

```text
B_N E_N=Delta_N I
```

over the ambient polynomial ring would reconstruct every coefficient of `P`
from the Roy-small jets and give an unconditional contradiction.  Such a
subcritical full left inverse is impossible.  The estimate must be made only
after reduction modulo the hypothetical `G`, and only for the rank-one
certificate quotient needed at `(log 2,log 3)`.

`computations/orbit_evaluation_minor_gcd.py` illustrates the distinction.  A
square block using `B+1` nodes has a nonconstant determinant in `U`, while
adding one extra node makes the gcd of all structured square-block
determinants equal to one in the tested `(A,B)=(1,1),(2,1),(1,2)` cases.
Thus oversampling removes the geometric base locus very quickly, but the
resulting ambient Bezout coefficients need not have subcritical norm.

## 5. Proof interface

Proving the curve-conditioned rank-one form of `(UD)` would give the
subcritical upper bound for the same rank-one
certificate quotient whose Roy-small evaluation has lower bound `N^u`.
That contradiction would prove the two-logarithm algebraic-independence step.
The extension to arbitrary Schanuel dimension would then require the
corresponding multi-parameter incidence complex, as already encoded in Roy's
criterion.

The coefficient-height part of this interface is now isolated by
`BASEPOINT-FREE-PLUCKER-HEIGHT-DECOMPOSITION.md`: once a uniform curve
Macaulay cutoff makes the full growing packet basepoint-free, the adjacent
Plucker line bundles have degrees `r` and `r-1`, so coefficient height
cancels with favorable sign.  The remaining problem is the structural metric
height difference of those adjacent determinant lines.
