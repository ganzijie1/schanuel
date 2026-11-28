# Filtered-lattice explicit mod-16 basis audit

Date: 2026-11-28

## 0. Verdict

Let

```text
D=partial_Z+W partial_W,
K_d={P in Z[Z,W]: deg_Z P<=d, deg_W P<=2,
                     (D^hP)(0,1)=0 for 0<=h<d+3}.
```

Thus the filtered lattice relevant to

```text
Q_r=Z^r P_dagger,       T=r+6,       (A,B)=(r+3,2)
```

is `K_(r+3)`.  There is an exact recursive sequence

```text
0 -> K_(d-1) --times Z--> K_d --constant term--> L_d -> 0,       (0.1)
```

where `L_d` is a rank-two sublattice of
`{(a,b,c) in Z^3:a+b+c=0}`.  This gives a clean distinction between
the old shifted part and the two genuinely new directions at each level.

The target lies entirely in the old shifted part.  An explicit basis of
`K_3` can be chosen with `P_dagger` as its first vector, coefficient height
at most `21`, and support at most `12`.  Multiplying all six vectors by
`Z^r` gives a primitive rank-six sublattice

```text
E_r=Z^r K_3 subset K_(r+3)                              (0.2)
```

with the same coefficient height and support.  In particular `Q_r` is
literally the first generator of `E_r`, both over `Z` and modulo `16`.
Therefore no HNF height loss is needed merely to place the marked target in
an explicit filtered mod-16 span.

This does not produce a Roy-small owner.  The explicit vectors have not
been shown to satisfy the non-origin Roy inequalities in the required
shrunk body.  Multiplication by `Z^r` preserves the origin zeros and the
coefficient height, but derivative/evaluation seminorms may grow by a
factor of order

```text
R^r (1+r/R)^H                                           (0.3)
```

on a disk `|Z|<=R` through derivative order `H`.  This can cost
`Theta(H log r+r log R)` and cannot be silently charged as `O(log r)`.

There is also a genuine obstruction to using a full level-compatible HNF
as the small packet.  For every prime `p<=d+2`, every `(a,b,c) in L_d`
satisfies

```text
a+b+c=0,             b+2c=0 (mod p).                 (0.4)
```

Hence the index `I_d` of `L_d` in the full constant-term plane is divisible
by `prod_(p<=d+2) p`.  Any two level-local lifts whose constant terms form
a basis of `L_d` therefore have maximum constant coefficient at least

```text
sqrt(I_d/2) >= sqrt((prod_(p<=d+2)p)/2)
              = exp((1/2+o(1))d).                    (0.5)
```

Thus natural bases which split off the two new directions at every level
have an exponential coefficient-height barrier.  The target-adapted block
avoids this barrier precisely because it remains in `Z^rK_3`; it does not
remove the barrier for a basis of the whole filtered lattice.

```text
FILTERED_KD_RECURSIVE_EXACT_SEQUENCE:                 PROVED
TARGET_ADAPTED_FIXED_RANK_SIX_BLOCK:                  PROVED
TARGET_BLOCK_COEFFICIENT_HEIGHT_UNIFORM:              21
TARGET_BLOCK_SUPPORT_UNIFORM:                         AT_MOST_12
TARGET_QR_IN_EXPLICIT_BLOCK_MOD16:                    PROVED
TARGET_BLOCK_PRIMITIVE_IN_FULL_FILTERED_LATTICE:      PROVED
FULL_FILTERED_LATTICE_MOD16_PARAMETERIZED:            RECURSIVELY_BY_LD
LEVEL_LOCAL_COMPLEMENT_PRIMORIAL_INDEX:               PROVED
LEVEL_LOCAL_COMPLEMENT_POLYNOMIAL_HEIGHT:             FALSE
EXPLICIT_BLOCK_IS_CURRENT_ROY_SMALL_OWNER:            NOT_PROVED
CURRENT_SHRUNK_ROY_BODY_HITS_TARGET_CYLINDER:          OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 1. The recursive integer structure

Write

```text
P=sum_(j=0)^2 p_j(Z)W^j.
```

The origin-jet matrix has entries

```text
O_(h;(i,j))=(h!/(h-i)!) j^(h-i)       if i<=h,
             0                         if i>h.         (1.1)
```

The first `d+3` rows of the confluent exponential Vandermonde system have
full rational row rank.  Consequently

```text
rank K_d=3(d+1)-(d+3)=2d.                              (1.2)
```

If a member of `K_d` has zero constant term in every `p_j`, it is `ZQ`
with integral `Q`, and the product rule gives

```text
ord_0 (ZQ)(Z,e^Z)>=d+3
    iff ord_0 Q(Z,e^Z)>=d+2.
```

Thus the kernel of the constant-term map is exactly `ZK_(d-1)`.  Its rank
is `2d-2`, so its image `L_d` has rank two and (0.1) is exact over `Z`.

For the congruence restriction, take a prime `p<=d+2` and use the jet row
`h=p`.  Every falling factorial `p!/(p-i)!` with `i>=1` is divisible by
`p`, while `j^p=j (mod p)`.  Reducing that row gives `b+2c=0`; the row
`h=0` gives `a+b+c=0`.  Hence `L_d mod p` has dimension at most one inside
the two-dimensional constant plane, proving `p|I_d`.  Multiplying over
the distinct primes proves the primorial divisor and (0.5).  The checker
also computes

```text
I_1,...,I_12 =
12, 12, 60, 360, 2520, 5040, 15120, 151200,
1663200, 9979200, 129729600, 1816214400.               (1.3)
```

These exact values are verification data; only the primorial divisor is
used in the general theorem.

## 2. A target-adapted basis at level six

Use coefficient order

```text
(1,Z,Z^2,Z^3, W,ZW,Z^2W,Z^3W, W^2,ZW^2,Z^2W^2,Z^3W^2).
```

The following six rows are a `Z`-basis of `K_3`:

```text
(21,15,3,1, -12,0,-15,-10, -9,15,6,-4)
(0,0,-2,-1, 0,0,4,0, 0,0,-2,1)
(0,-2,-3,-1, 0,4,2,-1, 0,-2,1,0)
(0,-2,2,1, 0,4,-2,3, 0,-2,0,0)
(2,-1,-3,-1, -4,0,-1,-2, 2,1,0,0)
(-15,-9,1,1, 0,-12,-2,3, 15,-9,1,0).                (2.1)
```

The first row is exactly `P_dagger`.  Direct row-HNF equality with the
saturated kernel of (1.1) proves that (2.1), rather than merely its rational
span, is the full integer lattice `K_3`.

Multiplying (2.1) by `Z^r` keeps every coefficient unchanged and shifts
the support.  It gives six elements of `K_(r+3)`, and its first row is
`Q_r`.  The sublattice is primitive: if `nP` lies in `Z^rK_3`, then the
coefficients of `P` below `Z`-degree `r` vanish because the ambient
coefficient lattice is torsion-free.  Hence `P=Z^rR`; dividing the exact
origin order by `Z^r` gives `R in K_3`.

This proves that the target residue belongs to an explicit primitive
six-dimensional cylinder with no coefficient-height growth.  It does not
assert that the other two-per-level quotient directions in (0.1) are
small; (0.5) proves the opposite for a filtration-compatible basis.

## 3. Why this is not yet a Roy selection theorem

For every polynomial `P`, Leibniz gives

```text
D^h(Z^rP)=sum_(a=0)^min(h,r)
  binom(h,a) (r!/(r-a)!) Z^(r-a) D^(h-a)P.            (3.1)
```

If `|Z|<=R` and all relevant derivatives of `P` are bounded by `M`, then

```text
|D^h(Z^rP)| <= M R^r (1+r/R)^h.                       (3.2)
```

At the origin, (3.1) gives exactly the desired extra `r` zeros.  Away from
the origin, (3.2) is the honest halo charge.  Therefore the explicit block
settles the algebraic lattice and mod-16 parameterization of the target,
but not the metric incidence

```text
E_r mod 16 intersects image(Roy-small filtered body) at Q_r mod 16.
```

That remains the same-owner affine covering problem.  In particular, a
full lattice basis, an HNF, or the fact that `Q_r` is a basis vector cannot
replace the missing Roy-small witness.

