# Arithmetic syzygy-resultant principle

## 1. Integral projective cover

Let `p=(p_1,...,p_s)` be the coefficient vector of `P`. Suppose integral
homogeneous certificate vectors `x_i(p)` satisfy

```text
B(p)x_i(p)=0,
E_i(p)=c(p)x_i(p),
deg E_i=deg x_i+1.
```

After multiplying lower-degree pairs by monomials, assume all `E_i` have
degree `d` and all `x_i` degree `d-1`. Suppose their homogeneous ideal has no
projective zero over `Q`. Then there are an integer `D!=0`, an exponent `nu`,
and integral forms `F_(j,i)` such that

```text
D p_j^nu = sum_i F_(j,i)(p) E_i(p)       for every j.     (1)
```

This is the arithmetic projective Nullstellensatz for the syzygy-constant
ideal. Call the least controlled choice of `D` its arithmetic syzygy
resultant.

## 2. Finite Smith consequence

For a primitive integer vector `p`, the adjacent Smith index `a(p)` divides
every `E_i(p)`, because each `x_i(p)` is an integral kernel vector. Therefore
`a(p)` divides every `D p_j^nu` by (1). Since

```text
gcd_j p_j^nu=1,
```

we obtain the exact uniform divisibility

```text
a(p) | D.                                                (2)
```

Thus the full finite torsion length, not just its prime support, is bounded by
one structural integer independent of the height of `P`.

## 3. Archimedean consequence

Choose `j` with `|p_j|>=||p||_2/sqrt(s)`. Equation (1) gives

```text
max_i |E_i(p)|
 >= |D| |p_j|^nu / sum_i |F_(j,i)(p)|.                  (3)
```

Homogeneity bounds the denominator in (3) by its coefficient norm times the
appropriate power of `||p||`. Combining (3), the degree-one gap between
`E_i` and `x_i`, and the projective syzygy-ratio lemma yields

```text
log covol(Q(p))
 <= -h(p)+O(log|D|+h(F)+h(x)+nu log s).                 (4)
```

The coefficient degree `d` cancels; it contributes only combinatorial terms
such as `d log s`.

## 4. New single proof target

It is sufficient to construct the orbit-Krylov syzygy cover together with
(1) so that

```text
log|D|+h(F)+h(x)+nu log s
 <= O_G(K log K+B^2 log(B+2)+L^2+h_orbit).               (ASR)
```

Then (2) proves the Hasse--Smith finite bound and (4) proves the
archimedean/projective bound simultaneously. This is more precise than
bounding a universal Macaulay resultant: only the rank-one syzygy-constant
ideal is used.

## 5. Evidence and limitations

For `A=1,2`, the exact linear syzygy constants span all quadratics, so (1) is
obtained by fixed linear algebra. For `A=3`, their radical is exactly the
low-degree plane `P=a+cW`. On that stratum the packet itself contains nonzero
constant generators, so universal higher-degree minors must supply the
missing global charts; the stratum-only trivial certificates cannot simply be
inserted as global syzygies. For `A=4,5`, exact rank calculations prove active
quadratic syzygies exist. For `A=6`, there is no quadratic syzygy, confirming
that the cover degree must grow.

None of these finite calculations bounds the height of `(1)` asymptotically.
Generic effective Nullstellensatz estimates can still multiply entry height
by the coefficient-space dimension. The unresolved theorem is the structured
bound `(ASR)`, exploiting the confluent orbit/Krylov form rather than generic
elimination.

There is now a structural reason not to require `(ASR)` globally. In the
retained sparse-node packet, active lower-degree-fibre certificate directions
can be obstructed from lifting to global polynomial syzygies even though the
adjacent primitive Plucker quotient extends after its common base divisor is
cancelled. Thus `(ASR)` remains sufficient, but the weaker and better-adapted
target is equality of the integral closures of the adjacent determinantal
ideals after the one-degree coefficient shift. See
`GLOBAL-SYZYGY-LIFT-BARRIER.md` and
`ADJACENT-INTEGRAL-CLOSURE-TARGET.md`.

For the finite index, full `(ASR)` can be weakened. The divided-power lattice
comparison in `DIVIDED-POWER-EXPONENT-LEMMA.md` proves that ordinary jets add
at most one `(K-1)!`; orbit Newton normalization similarly adds one collision
exponent. Thus a characteristic-free saturation theorem for the normalized
packet would prove the required finite bound without estimating the full
syzygy resultant `D`.
