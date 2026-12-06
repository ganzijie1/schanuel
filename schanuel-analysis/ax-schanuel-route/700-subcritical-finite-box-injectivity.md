# 700. Reflected order 的 finite-box injectivity

## 1. One-variable lemma

Let `K` be a characteristic-zero field and put

```text
Z(A)=exp(A)-1 = A + A^2/2! + ... .
```

For every `B>=1`, the truncated functions

```text
1, Z(A), Z(A)^2, ..., Z(A)^(B-1)
```

are linearly independent modulo `A^B`.

### Proof

The formal change of coordinate `A -> Z(A)` is invertible because its linear
coefficient is one. If `sum_(u=0)^(B-1) c_u Z(A)^u` had order at least `B`, let
`u0` be the least index with `c_u0 != 0`. Its leading term is
`c_u0 A^u0`, with `u0<B`, a contradiction. QED.

## 2. Tensor form

For two cone coordinates `A,C`, the products

```text
Z(A)^u Z(C)^v,       0<=u,v<B
```

are independent in every coefficient rectangle with individual degrees
`<B`. This follows by applying the one-variable lemma in each coordinate,
or by the tensor product of the two unitriangular change-of-basis matrices.

## 3. Application to the reflected order

In the lower chart of the cone, the finite frequency factors are

```text
(exp(A)-1)^u,       A=s^2 z,
```

with `0<=u<B`; the upper chart has the reflected `C` factor. Note 210 proves
that the reflected order satisfies `q0<B` for every `L>=3`. Consequently every
coefficient row visible at order `q0` has individual cone degree `<B`, and the
finite frequency box introduces no new linear relation at this order.

This removes the finite-box part of the potential reflected mapping-cone
torsion. It is stronger than merely saying that the characteristic polynomial
`P(D)` has no annihilator: it also rules out a relation created by replacing
`A^u` with `(exp(A)-1)^u`.

## 4. Remaining gluing statement

Combining this lemma with Notes 72--75 gives the following conditional local
conclusion at `q0`:

```text
punctured-cone Cech H^1 = 0,
vertex term = the known rectangle Koszul module,
finite frequency box = injective,
normal-ordering correction = conjugate to xi J(s).
```

Thus any remaining reflected homology must be a genuinely global comparison
class between the two chart representatives, not a local finite-box or
frequency-primary relation. The unresolved part of Target 1.1 is now the
explicit overlap chain map preserving this truncation and the opposite-parity
duality shift.

## 5. Exact symbolic check

The first `B` powers of `exp(A)-1` have a lower-triangular coefficient matrix
with diagonal entries `1`. A direct rational-series check for `B=1,...,8`
is included in `tools/check-subcritical-finite-box.py`.
