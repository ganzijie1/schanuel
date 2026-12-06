# 702. Frequency reflection preserves the finite row lattice

## 1. Reflection operator

For an arithmetic frequency packet with roots `lambda_v=a v`, `0<=v<B`, put

```text
c=a(B-1),
R f(z)=exp(c z) f(-z).
```

It sends the `v`-th exponential block to the `(B-1-v)`-th block. On a Taylor
series `f(z)=sum_j f_j z^j`,

```text
(R f)_q = sum_(j=0)^q c^(q-j)/(q-j)! * (-1)^j f_j.       (1.1)
```

## 2. Hasse-row form

Use divided/Hasse coefficients `F_j=j! f_j`. Then

```text
(R_H F)_q
 = sum_(j=0)^q binom(q,j)c^(q-j)(-1)^j F_j.               (2.1)
```

Thus the matrix of `R_H` on rows `0,...,T-1` is lower triangular with diagonal

```text
((-1)^0,(-1)^1,...,(-1)^(T-1)).                           (2.2)
```

Its determinant is `(-1)^(T(T-1)/2)`, and for integral `a` it lies in
`GL_T(Z)` because every off-diagonal entry is an integer.

### Proof

Expand `exp(cz)` and compare coefficients. In Hasse coordinates the factorials
combine to the binomial coefficient in (2.1). Only `j<=q` occurs, proving the
triangularity; the `j=q` coefficient is `(-1)^q`. QED.

## 3. Compatibility with terminal rows

The row reflection induced by `R_H` preserves the order filtration and sends
the angular character `n` to its reflected character (with the forced parity
sign from Note 62). Therefore the finite row lattice used at the reflected
order `q0` is carried to the opposite-parity row lattice without a hidden
denominator or rank loss.

Combined with Note 701, this supplies the algebraic part of the overlap map:

```text
chart exchange S       : exact on the Veronese matrix factorization,
frequency reflection R : integral lower-unitriangular on Hasse rows,
finite box             : injective when q0<B.
```

The remaining arithmetic issue is not row-lattice compatibility; it is the
construction of the branch-labelled comparison functional and its return
square in the fixed complex fibre.

## 4. Exact symbolic audit

`tools/check-reflection-row-lattice.py` constructs (2.1), checks its diagonal,
determinant, and inverse over the integers for several `a,T`.
