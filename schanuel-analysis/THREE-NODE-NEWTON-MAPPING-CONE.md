# Three-node Newton mapping cone

## 1. Exact node interpolation

The node-number operator has spectrum `0,1,2`. Therefore its spectral
scaling is exactly

```text
q^M = I+(q-1)M+(q-1)^2 binom(M,2).                    (1)
```

There are no higher terms. This is the Newton interpolation basis on the
three nodes, and `binom(M,2)` is an integral diagonal projector.

## 2. Conversion to additive differences

In the ordinary-jet basis, put

```text
H(A)=L_V A+A K_partial,
```

where `K_partial` is the ordinary derivative-lowering matrix and `L_U,L_V`
multiply the output polynomial by `U=V^2-1,V`. The common recurrence is

```text
A_(i+1)=H(A_i)+L_U A_i M.                             (2)
```

Define the first additive difference

```text
Delta_1 A_i=A_(i+1)-H(A_i)=L_U A_i M.                 (3)
```

Applying (2) twice gives

```text
Delta_2^square A_i
 =A_(i+2)-2H(A_(i+1))+H^2(A_i)
 =L_U^2 A_i M^2.                                      (4)
```

Hence the second Newton difference is

```text
Delta_2 A_i
 =(Delta_2^square A_i-L_U Delta_1 A_i)/2
 =L_U^2 A_i binom(M,2).                               (5)
```

The numerator in (5) is entrywise even. Combining (1), (3), and (5) yields

```text
L_U^2 A_i q^M
 =L_U^2 A_i
  +(q-1)L_U Delta_1 A_i
  +(q-1)^2 Delta_2 A_i.                               (6)
```

After right multiplication by `exp(K_partial)`, (6) is the complete
ordinary-basis spectral operator `B=q^M exp(K_partial)`.  The integral
falling-Stirling change then converts this last factor to `I+K_Delta`.
The two lowering matrices are conjugate descriptions of different
operations and need not be identified term by term.

There is no hidden loss in the two factors of `L_U`. On
`Z[V]/(V^(2n))`, multiplication by `U=V^2-1` is lower triangular with
diagonal `-1`, so `det(L_U)=1` and its inverse

```text
-1-V^2-...-V^(2n-2)
```

is integral. Thus (6) can be divided by `L_U^2` inside the output lattice:

```text
A_i q^M=A_i+(q-1)L_U^(-1)Delta_1 A_i
              +(q-1)^2 L_U^(-2)Delta_2 A_i.           (7)
```

Equation (7) is a genuine width-two band relation among additive levels,
not merely an identity after localization by an output polynomial.

## 3. Meaning for mixed strictness

Equation (6) proves that the three-node orbit has an additive mapping cone
of width exactly two. The zeroth packet is the balanced six-block chart,
the first packet is the adjacent jet-lowering correction, and the only new
extension is the quadratic Newton packet. This explains why the first
`A=2` chart defect has dimension three: it is `Sym^2`, the color space of
the second Newton layer.

The factor `1/2` in (5) is not an accidental denominator. It is the same
factorial content detected by the Smith invariant `(1,1,2)` of the second
`3 x 3` Pascal compound. Thus node interpolation introduces no primes beyond
the existing Hasse/factorial budget.

For `d` nodes the identical argument has width `d-1` and uses
`binom(M,k)`. Here `d=3` is special: no cubic or higher correction can occur.

Reproducible verification through `n=10`:
`computations/node_newton_mapping_cone.py`.
