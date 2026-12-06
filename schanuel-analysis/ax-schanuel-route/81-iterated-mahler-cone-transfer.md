# The mixed-discriminant barrier and iterated Mahler transfer

## 1. Why the full mixed packet is too expensive

After expanding both centered frequency boxes, the lower chart contains the
nodes

```text
mu_(u,v)=u s^2+a v,       0<=u,v<B.               (1.1)
```

They are distinct over `K(s)`, so the corresponding exponentials form a
perfect system.  It is nevertheless quantitatively wrong to feed all `B^2`
nodes into one Mahler transfer matrix.

Let `x=s^2`.  Up to a nonzero constant, its Vandermonde discriminant is

```text
Disc_B(x)=product_((u,v)<(u',v'))
          ((u'-u)x+a(v'-v)).                       (1.2)
```

### THEOREM 1.1 -- MIXED DISCRIMINANT LEDGER

One has

```text
deg_x Disc_B                 =B^3(B-1)/2,
ord_(x=0) Disc_B             =B^2(B-1)/2,
number of finite nonzero
collision factors            =B^2(B-1)^2/2.        (1.3)
```

### Proof

A pair contributes degree one exactly when `u!=u'`.  Subtracting the
`B binom(B,2)` pairs with equal `u` from `binom(B^2,2)` gives the first
formula.  A factor vanishes at zero exactly when `v=v'`, giving
`B binom(B,2)` and the second formula.  The remaining degree comes from
pairs with both coordinates different, proving the third formula.

The checker

```text
tools/check-mixed-frequency-discriminant.py
```

verifies these counts through the requested finite range.

### BARRIER 1.2 -- FULL-PACKET MAHLER TRANSFER LOSES THE SLOPE

The `Theta(B^4)` finite collision divisor in (1.3) is larger than the
quadratic jet scale that the proof must preserve.  A full `B^2`-frequency
transfer matrix introduces irrelevant torsion at

```text
s^2=-a(v'-v)/(u'-u)                               (1.4)
```

and cannot prove the desired height/rank estimate with the correct leading
order.  Generic perfectness over `K(s)` is therefore insufficient.

## 2. The efficient one-packet system

Keep the first centered factor unexpanded and apply Mahler only to

```text
E_B=span{exp(avz):0<=v<B}.                        (2.1)
```

Its nodes have constant Vandermonde

```text
product_(0<=v<v'<B) a(v'-v)
 =a^(B(B-1)/2) product_(j=1)^(B-1) j!.            (2.2)
```

There are no finite `s`-collision divisors, and

```text
log |product_(j<B)j!|=O(B^2 log B).               (2.3)
```

This is the same arithmetic scale as the divided-power CRT lattice already
isolated in notes 69 and 75.

## 3. The first packet is a Rees filtration

Retain

```text
Z=exp(s^2z)-1=s^2 z times a unit.                 (3.1)
```

The powers `0<=U<B` are filtered by their exact `s`-valuation `2U`.  Their
associated graded is

```text
s^(2U)z^U,                                        (3.2)
```

and the change from (3.2) to (3.1) is unitriangular.  Thus this direction
should be treated as the Rees module of the shared cone coordinate, not as a
second independent exponential packet.  It introduces only the lower/upper
boundary valuations already controlled by the Veronese matrix factorization
and the rectangle Koszul correction.

## 4. Corrected Mahler--cone target

### TARGET ITERATED-MAHLER-CONE-TRANSFER

Perform the following operations in this order:

1. construct Mahler's reciprocal type-I/type-II transfer matrices for the
   constant packet (2.1), including its confluent polynomial layers;
2. tensor them with the filtered `Z`-box without expanding `Z` into its
   `u`-frequencies;
3. intersect the result with the two amplitude lattices

   ```text
   span s^(L+i-j)(1+sz)^(i+j),       0<=i,j<=L;
   ```

4. identify the lower/upper lattice discrepancy with the odd Veronese
   matrix factorization and its finite vertex Koszul module;
5. prove that the terminal type-II tuple projects to a base-point-free
   system in `K[X,Y]`.

Only the constant discriminant (2.2) and monomial boundary valuations may
enter the determinant.  No factor from (1.4) is allowed.

## 5. Expected consequences

If the target holds, Mahler's reciprocal matrix identity supplies the two
missing facts simultaneously:

```text
no extra lattice torsion
  -> rank J_L(T)=min(M^2,G_L(T));

coprime terminal type-II tuple after cone descent
  -> ideal(pi_00(K_(L,T_L-1)))=(1).               (5.1)
```

The second line is exactly `BASEPOINT-FREE-LOWEST-WEIGHT` from note 80.
This route preserves the efficient degree-`B` annihilator and avoids the
quartic discriminant cost of the superficially natural full mixed packet.
