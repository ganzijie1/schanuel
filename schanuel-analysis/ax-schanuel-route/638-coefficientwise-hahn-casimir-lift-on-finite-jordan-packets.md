# Coefficientwise Hahn Casimir lift on finite Jordan packets

## 1. The finite frequency basis

Let

```text
E_h = direct_sum_(v=-L)^L exp(v z) K[z]_(<h),
```

and define

```text
Phi_k(z)=sum_(v=-L)^L p_k(v) exp(v z),   0<=k<=2L.
```

The matrix `(p_k(v))_(k,v)` is invertible because the `p_k` form a polynomial
basis on the `2L+1` distinct nodes. Hence every element of `E_h` has a unique
expansion

```text
f(z)=sum_k Phi_k(z) q_k(z),   deg q_k<h.          (1.1)
```

## 2. Definition of the corrected Casimir

Define the coefficientwise operator

```text
C_x^flat(Phi_k q)=k(k+1) Phi_k q.                (2.1)
```

and analogously for the second frequency coordinate. This operator agrees with
the bispectral difference Casimir on the constant layer `q in K`, because

```text
L_z Phi_k=-k(k+1)Phi_k.
```

On higher Jordan layers it differs from the raw differential operator `L_z` by
exactly the finite commutator terms of Note 636. It is therefore the canonical
normal-ordered extension of the Casimir to the finite packet.

## 3. Exact commutation with the chart complex

From (2.1), `C_x^flat` acts only on the index `k` and leaves the polynomial
coefficient `q(z)` unchanged. Therefore

```text
[C_x^flat,z]=0.                                  (3.1)
```

The cone differential on a chart is `delta=z J(s)`, where `J(s)` acts only on
the parity/Veronese factor. Consequently

```text
[C_x^flat,delta]=0.                              (3.2)
```

The same holds for the second frequency Casimir and for the rectangle Koszul
differential, provided the latter acts only on the amplitude variables. Thus the
finite vertex equation from Note 637 is solved on the coefficientwise packet with

```text
H_x=H_y=0.                                       (3.3)
```

## 4. Pairing and reflection

The Hahn basis is orthogonal for the uniform node pairing, so (2.1) is
self-adjoint. Node reflection sends `Phi_k(z)` to `(-1)^k Phi_k(-z)` and leaves
the eigenvalue `k(k+1)` unchanged. Hence `C_x^flat` preserves both the
Gorenstein frequency pairing and the lower/upper chart reflection.

## 5. What this does and does not prove

This gives an explicit amplitude-compensated Casimir lift on the finite local
cone/Koszul complex. It removes the raw bispectral commutator obstruction on
the `z`-Jordan filtration: the raw `L_z` produces the terms of Note 636,
whereas `C^flat` acts coefficientwise and commutes with `z`. It does **not** by
itself remove the central-map defect `A0 Lambda ker(A0)` from Note 634, because
that defect concerns the separate Taylor intertwining map.

It does **not** yet prove central Taylor descent. The remaining map

```text
rho_T : E_h -> central Taylor rows
```

need not intertwine `C^flat` with a filtration-preserving row operator. The final
finite target is therefore the intertwining equation

```text
R_* rho_T = rho_T C_*^flat,                      (5.1)
```

after adding the already explicit cone/Koszul boundary quotient. If (5.1) holds
on the associated graded, Note 630 supplies the nonzero Ferrers determinant.
