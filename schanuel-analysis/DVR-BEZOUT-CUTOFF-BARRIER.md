# DVR Bezout cutoff barrier

## 1. A unit ideal with height-dependent multiplier degree

Let `V` be a DVR with uniformizer `pi`, and take

```text
f(t)=1+pi t^D,       g(t)=pi^n.                        (1)
```

The ideal `(f,g)` is the unit ideal. An explicit relation is

```text
f(t) sum_(k=0)^(n-1) (-pi t^D)^k
 + (-1)^n pi^n t^(nD) = 1.                            (2)
```

However, every relation

```text
a(t)f(t)+b(t)g(t)=1                                   (3)
```

satisfies

```text
deg a >= (n-1)D.                                      (4)
```

Indeed, modulo `pi^n`, `a` must be the inverse of `1+pi t^D`. Its unique
inverse contains the nonzero term
`(-pi)^(n-1)t^((n-1)D)`. Thus the degree lower bound (4) is exact.

## 2. Consequence

No theorem can deduce an `O(D)` integral Bezout cutoff from the facts that
the generic and special fibres are basepoint-free and that the generators
have degree at most `D`. Standard field-valued polynomial-matrix coprimeness
does not control this DVR phenomenon.

The exponent `n log|pi|` is coefficient height. At a fixed multiplier cutoff,
part of this finite-place defect remains in the adjacent Smith index, while
the archimedean size of the same coefficient grows by the product formula.
It is therefore incorrect to demand that the finite index and the
archimedean condition number are separately independent of coefficient
height in complete generality.

## 3. Corrected use of the integral-closure identity

The characteristic-zero identity

```text
overline(I_R(M))=overline(m I_(R-1)(B))                 (5)
```

remains the right infinite-cutoff or normalized-blow-up statement. At finite
cutoff, the error must be estimated adelically in the primitive Plucker
ratio, so the finite `n log|pi|` contribution cancels the matching
archimedean/projective coefficient height.

The remaining structural theorem must therefore bound the *global metrized
determinant-line anomaly* by

```text
O_G(K log K+B^2 log(B+2)+L^2+A log A),                 (6)
```

after product-formula cancellation. A finite Smith bound independent of
`h(P)` is still possible for the special orbit-jet family, but it cannot be
inferred from unit-ideal or polynomial-matrix theory alone.

