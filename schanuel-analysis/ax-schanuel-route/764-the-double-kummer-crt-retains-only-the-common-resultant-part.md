# 764. The double Kummer CRT retains only the common resultant part

The separate resultant product of Note 763 does not divide the primitive
Chinese-remainder lattice for the simultaneous double Kummer ideals. On a
Farey edge that lattice has only a small `2`-primary obstruction, whose total
chain size is below the required degree scale.

## 1. Pairwise double ideals

For two rational times put

```text
I=(A^n-2^m, B^m-3^n),
I'=(A^(n')-2^(m'), B^(m')-3^(n')).                             (1.1)
```

The pairwise CRT exact sequence has cokernel

```text
Z[A,B]/(I+I').                                                 (1.2)
```

The two univariate resultants lie in the sum ideal:

```text
R_A=Res(A^n-2^m,A^(n')-2^(m')) in I+I',
R_B=Res(B^m-3^n,B^(m')-3^(n')) in I+I'.                       (1.3)
```

Hence (1.2) is killed by `gcd(R_A,R_B)`, not by their product. This is the
basic distinction missed by treating the two univariate channels
independently.

## 2. Exact Farey-edge cokernel

Assume

```text
m/n<m'/n',
m'n-mn'=1.                                                     (2.1)
```

Note 763 gives, with `e=mn'`,

```text
R_A=2^e,
R_B=2*3^e.                                                     (2.2)
```

Therefore `2` belongs to `I+I'`, and the cokernel (1.2) is an
`F_2`-algebra. Modulo two,

```text
A^n-2^m=A^n,
A^(n')-2^(m')=A^(n'),

B^m-3^n=B^m-1,
B^(m')-3^(n')=B^(m')-1.                                       (2.3)
```

The Farey determinant condition implies

```text
gcd(m,m')=gcd(n,n')=1.                                        (2.4)
```

Thus, in `F_2[A,B]`,

```text
(A^n,A^(n'))=(A^min(n,n')),
(B^m-1,B^(m')-1)=(B-1).                                      (2.5)
```

It follows that

```text
Z[A,B]/(I+I')
 is isomorphic as an additive group to
 F_2[A]/(A^min(n,n')),

|Z[A,B]/(I+I')|=2^min(n,n').                                 (2.6)
```

This is the exact primitive obstruction on one Farey edge.

## 3. Chain scale

There are `Theta(epsilon H^2)` edges in the cusp Farey chain, and each has
`min(n,n')<=H`. Consequently

```text
log |CRT torsion along the chain|
 <=O(epsilon H^3).                                             (3.1)
```

The desired Kummer-degree scale is

```text
Theta(epsilon^2 H^4).                                         (3.2)
```

In the uniform Farey regime `epsilon H -> infinity`, the ratio of (3.1) to
(3.2) is `O(1/(epsilon H))` and tends to zero. Thus ordinary double-ideal CRT
cannot retain the `5/6` separated-resultant mass of Note 763.

## 4. General pair lesson

For a non-neighbour pair, the primitive double-ideal obstruction is supported
only at primes common to the two univariate resultants. After removing base
powers, these primes divide simultaneous expressions of the form

```text
gcd(2^u-1,3^v-1).                                              (4.1)
```

Multiplicative independence of `2` and `3` makes a degree-scale lower bound
for (4.1) implausible and places the problem in the territory of gcd bounds
for `S`-unit sequences. A proposed content gain must therefore specify an
integral complex that keeps the two channels separate; the ordinary ideal
sum necessarily intersects them through their common prime support.

## 5. Revised arithmetic alternatives

Three options remain logically open:

1. construct a vector-valued/two-channel interpolation complex whose
   determinant is the product, rather than the gcd, of the two univariate
   resultants;
2. find a different finite-place divisor already common to both channels;
3. obtain the strict Philippon gain archimedeanly, using the ECT determinant,
   without claiming extra double-CRT content.

Option 1 changes the coefficient-space ledger and must be audited before it
can be used.

## Machine check

`tools/check_farey_double_crt_cokernel.py` verifies (2.2), computes the two
mod-two polynomial gcds, and checks the predicted dimension `min(n,n')` for
small Farey edges.

## Status

- `THEOREM`: the Farey-edge double CRT cokernel has exact order (2.6).
- `RETRACTION`: the separated product `2*6^e` is not primitive content of
  the simultaneous double Kummer ideal.
- `NO-GO`: the ordinary Farey CRT chain has sub-degree-scale content.
- `TARGET`: test a genuinely two-channel resultant complex and charge its
  increased coefficient dimension in the RTAI ledger.

