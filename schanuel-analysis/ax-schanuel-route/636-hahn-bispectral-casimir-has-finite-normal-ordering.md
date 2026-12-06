# Hahn bispectral Casimir and finite normal ordering

## 1. Difference Casimir in the node variable

On the centered nodes `a=-L,...,L`, define

```text
B(a)=(L-a)(L+a+1),
C(a)=(L+a)(L-a+1),
```

and

```text
(L_H f)(a)=B(a)(f(a+1)-f(a))+C(a)(f(a-1)-f(a)).
```

The monic centered Hahn polynomial `p_k` satisfies

```text
L_H p_k = -k(k+1) p_k.                         (1.1)
```

This is the standard uniform Hahn difference equation; the boundary factors
`B(L)=0` and `C(-L)=0` make it an operator on the finite node set.

## 2. Exponential transform

For

```text
Phi_k(z)=sum_(a=-L)^L p_k(a) exp(a z),
D=d/dz,
```

the transformed operator is

```text
L_z = exp(-z) B(D-1) + exp(z) C(D+1) - B(D) - C(D).  (2.1)
```

Indeed, in the first shifted sum put `b=a+1`, and in the second put `b=a-1`:

```text
sum_a B(a)p_k(a+1)e^(az) = e^(-z)B(D-1)Phi_k,
sum_a C(a)p_k(a-1)e^(az) = e^(z)C(D+1)Phi_k.
```

Consequently

```text
L_z Phi_k = -k(k+1) Phi_k.                       (2.2)
```

This gives an explicit bispectral realization of the Casimir labels used in
Notes 630--635.

## 3. Finite commutator expansion

For every polynomial `F(D)`,

```text
[F(D),z]=F'(D),
```

and multiplication by `exp(+-z)` commutes with `z`. Hence

```text
[L_z,z]
 =e^(-z)B'(D-1)+e^(z)C'(D+1)-B'(D)-C'(D),     (3.1)
```

while

```text
[[L_z,z],z]
 =e^(-z)B''(D-1)+e^(z)C''(D+1)-B''(D)-C''(D),  (3.2)
```

and

```text
[[[L_z,z],z],z]=0.                               (3.3)
```

The last equality holds because `B` and `C` are quadratic. Therefore, for every
`r>=0`,

```text
L_z(z^r Phi_k)
 =z^r L_z Phi_k
  +r z^(r-1)[L_z,z]Phi_k
  +binom(r,2) z^(r-2)[[L_z,z],z]Phi_k.            (3.4)
```

The right side is a finite lower-Appell-degree correction. It is exactly the
normal-ordering mechanism required to make the Casimir act on the quotient
`E/zE` and on its finite Jordan thickenings.

## 4. Consequence for the amplitude lift

The raw diagonal Casimir fails on the leading amplitude kernel because it ignores
the commutator terms in (3.4). Replace it on the chart complex by the operator
whose action is given by the right side of (3.4), and use the same construction
in the second frequency coordinate. Then:

1. the correction is finite at every amplitude depth;
2. it preserves the `zE` submodule modulo the explicitly displayed lower terms;
3. its action on the constant section `E/zE` is the desired eigenvalue
   `-k(k+1)`;
4. all correction terms lower the Appell/Jordan filtration, so the associated
   graded action remains the Casimir multiplication used in Note 630.

## 5. Remaining verification

The formula closes the local bispectral part, but two finite checks remain before
claiming a global lift:

- verify that the lower terms in (3.4) agree with the cone matrix-factorization
  differential on both angular charts;
- verify that the two chart normal-orderings glue across the overlap and preserve
  the rectangle Gorenstein pairing.

These are explicit polynomial identities in `D,z,e^z` and can be checked at each
finite Jordan height. The former abstract lift target has therefore been reduced
to a finite, formula-driven chart-gluing calculation.
