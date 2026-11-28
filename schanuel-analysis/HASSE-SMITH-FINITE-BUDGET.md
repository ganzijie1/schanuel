# Hasse--Smith finite-place budget

## 1. Large-prime support reduction

Let `K` be the number of retained ordinary invariant jets and let `L` be the
number of early orbit nodes. Work on a good integral model of the hypothetical
curve `G`. At a prime `p>K`, ordinary jets of orders `<K` and invariant Hasse
jets are equivalent because every `k!`, `k<K`, is a unit.

The characteristic-zero Philippon argument therefore has the following exact
positive-characteristic interface:

```text
(Hasse transfer)
p>K, G has good reduction at p, and the L orbit points are distinct mod p
    => the reduced growing jet packet is basepoint-free on G_Fp.
```

For the orbit multiplier `2`, failure of distinctness among the first `L`
nodes implies

```text
p divides 2^d-1 for some 1<=d<L.
```

Modulo the Hasse-transfer lemma, every prime in the support of the adjacent
Smith index belongs to

```text
p<=K;
p | product_(1<=d<L)(2^d-1);
or p is a fixed bad-reduction prime of G or the initial point.
```

The transfer is not supplied verbatim by Ghidelli's theorem, which is stated
over `C`. Its proof target is nevertheless precise: redo the product theorem
with the truncated formal curve

```text
x -> x+t,
y -> y * sum_(j<K) t^j/j!,
```

over `Z[1/(K-1)!]`. The subgroup classification for the reduced connected
subgroups of `Ga x Gm` remains the two coordinate axes. This isolates all
possible new denominators in `(K-1)!`; it does not yet bound their powers in
the certificate line.

## 2. Radical budget

Chebyshev's estimate and the elementary product bound give

```text
log product_(p<=K) p = O(K),
log product_(d<L) |2^d-1| = O(L^2).
```

For the optimized values

```text
K=N^1.225,     L=N^0.475,     u=1.3,
```

both terms are `o(N^u)`. Thus support is no longer the critical issue once
Hasse transfer is established.

## 3. Torsion-length target

What is still needed is a bound on prime powers. A sufficient finite Smith
lemma is

```text
log a(P)
 <= log(K!)+O_G(B^2 log(B+2)+L^2+h_entry).                (HSL)
```

The `K!` term is deliberately weaker than the `A!` behavior seen in the
quadratic-curve experiments. It is enough: with

```text
B=N^0.5,       h_entry=N^(1.225+o(1)),
```

every term in `(HSL)` is `N^(1.225+o(1))=o(N^1.3)`.
The `B^2 log B` allowance covers one spectral discriminant among the Euler
eigenvalues `0,...,B`; what must be excluded is repetition of this cost across
`A` or `AB` coefficient directions.

## 4. Exact model evidence

On `Z[U,V]/(V^2-U-1)`, with `B=1`, three nodes, and `A+1` jets, exhaustive
scans give

```text
A=1, initial c=1,2,3,5: indices {1}, {1,2}, {1,3}, {1,5};
A=2, initial c=1:       indices {1,2};
A=2, initial c=3:       indices {1,2,3,6}.
```

Six hundred exact `A=3` samples give `{1,2}` for `c=1` and `{1,2,3,6}` for
`c=3`. All observed indices divide `c*A!`, a stronger pattern than `(HSL)`.
Changing the orbit ratio from `2` to `3` introduces the additional factor
`2=3-1`, confirming that orbit-collision factors belong in the structural
part. See `computations/rank_one_bad_prime_scan.py`.

## 5. Remaining proof object

The finite problem is now a local length statement for one elementary
modification, not a resultant-size problem. At each bad prime, construct the
dual kernel vector from `RANK-ONE-LOCAL-FACTORIAL-TARGET.md` directly from
ordinary mixed-direction jets, and prove that its value divides one copy of

```text
K! * spectral_discriminant_B * orbit_collision_L * fixed_curve_factor.
```

This would prove `(HSL)`, but the stronger and cleaner endpoint is to bound
the projective certificate ratio in
`PROJECTIVE-SYZYGY-RATIO-LEMMA.md`. The rank-free exponent lemma explains why
a *constructed* comparison lattice would cost only one factorial rather than
a determinant power. It does not construct an integral divided-jet lattice
for the mixed direction: that claim fails already in order two. Thus `(HSL)`
still requires a direct local Smith/content proof for ordinary jets. Newton
orbit normalization retains its single collision-exponent interpretation.
See `DIVIDED-POWER-EXPONENT-LEMMA.md` and
`PD-DIRECTIONAL-LIFT-OBSTRUCTION.md`.

One arithmetic block is now exact. After a filtration has isolated a fixed
spectral weight `j`, the ordinary jets `(partial_Z+j)^k` map to additive
divided derivatives through a shifted Pascal matrix with Smith diagonal
`0!,1!,...,A!`. Its cokernel exponent is exactly one `A!`, independently of
`j`; direct sums do not repeat this exponent. The unresolved issue is thus
not the small-characteristic content of an isolated layer, but integral
strictness of the filtration that separates the raw mixed packet into those
layers. See `ORDINARY-JET-PASCAL-SMITH-LEMMA.md`.
