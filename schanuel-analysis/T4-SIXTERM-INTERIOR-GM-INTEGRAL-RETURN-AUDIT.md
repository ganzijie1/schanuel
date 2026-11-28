# T4 six-term interior Gauss--Manin integral-return audit

## 0. Verdict

For the six-term family

```text
P_(A,b) = A Z + b YZ^2 - 1 - XY^4Z^7 + X^-1 - Y^-1
```

at `(A,b)=(32,3)`, the primes

```text
11, 13, 1249, 16844371
```

are genuine bad-reduction primes of the full toric Gauss--Manin system.
They cannot be removed by saturating the relation lattice: that lattice is
already primitive.  At each prime the special fibre has an ordinary toric
node and the discriminant is crossed transversally.  Hence these are not
apparent singularities of the full middle-cohomology local system.

There is nevertheless a precise class-specific partial cancellation.  The
dominant-monomial constant-term branch has an explicit expansion whose
terms, including every finite logarithmic Euler jet, have only powers of
two in their denominators at `A=32`.  Thus none of the four auxiliary primes
is forced by the coefficients of this selected complex period branch.
This does **not** construct an odd-prime unit-root continuation: at every
auxiliary prime `A=32` is a p-adic unit, so the dominant-monomial series is
not certified to converge p-adically, and the fibre is singular.

The facet Steinberg calculation is also exact after inverting two.  Its
non-torsion residue is zero and the remaining root-of-unity residue has
exponent dividing two.  Literal extension over `Z`, rather than
`Z[1/2]`, is not established.

Consequently the proposed removals separate as follows:

```text
primitive relation lattice:          NO (already saturated)
apparent singularity of full GM:     NO (ordinary nodes)
selected complex CT-period branch:   auxiliary primes absent termwise
smooth unit-root crystal at aux p:   NO (singular reduction)
log/relative p-adic class repair:    NOT SUPPLIED
facet coordinate K3 extension:       YES after inverting 2 only
all-place integral regulator return: NOT SUPPLIED
```

This is a strict no-go for deleting the primes from the **full**
Gauss--Manin system, but not a proof that every individual normal function
must pay them.

## 1. Primitive GKZ system

In the support order `(v0,v1,v2,v3,p,q)`, the affine relation lattice has
basis

```text
r1 = ( 0, 0, 0, 1,-2,1),
r2 = (-1,-1,-1,-1, 1,3).
```

The gcd of all nonzero `2 x 2` minors of this matrix is one.  Therefore it
is a saturated rank-two sublattice of `Z^6`; there is no larger primitive
relation lattice that divides the discriminant multiplicity.  The two box
operators are

```text
Box_1 = d_3 d_q - d_p^2,
Box_2 = d_p d_q^3 - d_0 d_1 d_2 d_3.
```

These annihilate the corresponding toric residue periods before
specialization.  The circuit characters are

```text
z1 = c3*cq/cp^2,
z2 = cp*cq^3/(c0*c1*c2*c3).
```

Their projection to the two coefficient directions still has determinant
seven.  Saturation of the six-coordinate relation lattice therefore does
not erase the previously found index-seven comparison cost.

## 2. The four bad primes are ordinary nodes

At a torus critical point the six term-values lie in the affine-relation
kernel.  Since the constant term is `-1`, they can be written

```text
w_i = t*r1_i + r2_i.
```

Eliminating the torus coordinates gives

```text
A^2(t-1)(t+3) + b(1-2t)^2 = 0,
(1-2t)(t+3)^3 - A*b^3(t-1) = 0.
```

The resultant is `-A^2 b^3 Delta(A,b)`.  At `(32,3)`, exact finite-field
gcds give one common root at each auxiliary prime.  The logarithmic Hessian

```text
H = sum_i w_i v_i v_i^T
```

and a transverse discriminant derivative have the following residues:

| `p` | common `t` | `det H mod p` | `(Delta_A,Delta_b) mod p` |
|---:|---:|---:|---:|
| 11 | 0 | 1 | (5,6) |
| 13 | 3 | 8 | (1,8) |
| 1249 | 123 | 728 | (703,747) |
| 16844371 | 7247998 | 9799236 | (8724785,14438408) |

Every Hessian determinant is nonzero, and at least one transverse
derivative is nonzero.  Thus all four fibres have an ordinary isolated
toric node with multiplicity one.  Picard--Lefschetz monodromy on the full
middle cohomology is nontrivial.  This proves that the four factors are not
artefacts of a nonprimitive resultant and are not removable apparent
singularities of the full connection.

## 3. What the constant-term branch does remove

Divide by the dominant term `AZ`:

```text
AZ/P = 1/(1+F_b/(AZ))
     = sum_(n>=0) (-1)^n (F_b/(AZ))^n.
```

Each constant term `CT(F_b^n)` is an integral polynomial in `b`.
Applying `(b d/db)^j` only multiplies a monomial `b^k` by `k^j`.
Therefore at `(A,b)=(32,3)`, every individual coefficient of every finite
Euler jet belongs to

```text
Z[1/2].
```

The checker constructs the multivariate constant terms through order 30
and verifies this directly.  The first nonzero orders are

```text
2,4,6,7,8,9,10,11,...
```

Order seven is the first order at which the second independent circuit can
enter; the lower even orders are repetitions of the first circuit.

Over the complex unit torus, the four boundary terms and the `b` term have
total modulus at most seven.  At the target,

```text
|P| >= 32-7 = 25.
```

Hence this fixed-cycle branch is holomorphic in a complex neighbourhood of
the target even though the algebraic fibre has other, off-cycle singular
points.  This explains why a full Gauss--Manin discriminant can be invisible
to one complex period branch.

It is not a p-adic unit-root argument.  For each odd auxiliary prime,
`|32|_p=1`; the expansion parameter is not p-adically small merely because
it is complex-small.  Moreover the exact special fibre is nodal, so the
usual smooth-crystalline unit-root construction is unavailable.  A
semistable/log-crystalline or relative-cohomology projection would have to
prove that the intended regulator class has zero vanishing-cycle component.
No such projection has been constructed.

## 4. Integral facet residue

Every facet polynomial has three coefficients in `mu_2={+1,-1}`.  After
monomial and root-of-unity normalization, the non-torsion tame symbol is a
Steinberg symbol `{u,1-u}` and vanishes integrally.  Undoing the signs can
leave symbols of the form

```text
{-1,u}.
```

In Milnor `K_2`,

```text
2{-1,u} = {(-1)^2,u} = {1,u} = 0.
```

Thus every remaining facet residue has exponent dividing two.  The
coordinate `K_3` class is unramified at the toric boundary after tensoring
with `Z[1/2]` (and hence rationally).  The calculation does not prove that
the integral two-torsion residue is literally zero.

This 2-primary boundary defect is disjoint from the four odd discriminant
primes, but it still has to be included in an integral all-place owner.

## 5. Consequence for the Schanuel route

The calculation improves the accounting but does not close the owner gate:

```text
FULL_GM_AUXILIARY_PRIMES_REAL: YES
SELECTED_COMPLEX_CT_BRANCH_PAYS_THEM_TERMWISE: NO
TARGET_K3_NORMAL_FUNCTION_ZERO_VANISHING_CYCLE: NOT_PROVED
ODD_PRIME_LOG_CRYSTALLINE_RETURN: NOT_PROVED
FACET_TORSION_CONTROL: EXPONENT_DIVIDES_2
ALL_PLACE_HEIGHT_IDENTIFICATION: NOT_PROVED
THETA_ROY_STRICT_SURPLUS: NOT_PROVED
SCHANUEL_PROVED: FALSE
```

The next valid positive target is therefore very specific: construct two
independent relative `K_3`/normal-function classes and prove that their
vanishing-cycle pairings are zero at all four nodal primes.  Without that
class-specific statement, the termwise `Z[1/2]` expansion cannot be promoted
to an integral regulator return.

## 6. Reproducibility

Run

```text
python computations/check_t4_sixterm_interior_gm_integral_return.py
```

The checker verifies saturation of the relation lattice, the two GKZ box
relations, the exact discriminant factorization, the unique nodal root and
nondegenerate logarithmic Hessian at each auxiliary prime, transverse
discriminant crossing, termwise two-primary denominators for finite Euler
jets, the complex zero-free margin, and the exponent-two facet residue
bound.
