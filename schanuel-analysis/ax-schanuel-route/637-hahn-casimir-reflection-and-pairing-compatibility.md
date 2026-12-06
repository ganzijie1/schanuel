# Hahn Casimir reflection and pairing compatibility

## 1. Node reflection

Let

```text
(rho f)(a)=f(-a),       (rho Phi)(z)=Phi(-z).
```

The coefficient functions satisfy

```text
B(-a)=C(a),
C(-a)=B(a),
B(-D-1)=C(D+1),
C(-D+1)=B(D-1).                              (1.1)
```

Since `rho D rho=-D` and `rho exp(+-z) rho=exp(+-z)`, the transformed Casimir
from Note 636 obeys

```text
rho L_z rho = L_z.                              (1.2)
```

Thus the lower and upper angular charts use conjugate copies of the same
bispectral operator. The finite commutator expansion with multiplication by `z`
is carried to the upper expansion with multiplication by `-z`; no new correction
coefficients appear on the second chart.

## 2. Self-adjointness on the finite Hahn packet

The node operator satisfies `B(a)=C(a+1)`. With the uniform pairing

```text
<f,g> = sum_(a=-L)^L f(a)g(a),
```

index shifting gives

```text
<L_H f,g>=<f,L_H g>.                            (2.1)
```

The boundary terms vanish because `B(L)=0` and `C(-L)=0`. Hence the Hahn basis
`p_k` is orthogonal and `L_H` acts self-adjointly with eigenvalues
`-k(k+1)`.

After exponential transform, the same statement is the transpose relation for
the frequency Macaulay pairing. Therefore the Casimir correction preserves the
frequency pairing on the associated graded; lower normal-ordering terms occur in
paired opposite Appell degrees and are adjoint under the induced jet pairing.

## 3. Consequence for the two-chart lift

The reflection identity (1.2) and self-adjointness (2.1) imply:

1. a lower-chart corrected Casimir produces an upper-chart corrected Casimir by
   reflection;
2. the two corrected operators agree on the punctured-cone overlap after the
   standard `s -> 1/s` coordinate change;
3. the Gorenstein frequency pairing is preserved on the associated graded.

Thus the remaining lift issue is no longer a two-chart compatibility problem. It
is reduced to checking the finite commutator correction against the actual
rectangle Koszul differential at the cone vertex.

## 4. Remaining vertex equation

Let `d_K` denote the parity-split rectangle Koszul differential. The final local
identity to verify is a finite equation of the form

```text
C_*^# d_K - d_K C_*^# = d_K H_* d_K,             (4.1)
```

with `H_*` lowering Appell/Jordan filtration. Because the Koszul complex is a
complete-intersection resolution and the normal-ordering expansion has length at
most two, (4.1) is a finite polynomial identity for each `L` and Jordan height.

## 5. Status

`PROVED`: chart reflection conjugates the explicit Hahn Casimir; the finite Hahn
pairing is self-adjoint and the associated-graded Gorenstein pairing is preserved.

`OPEN`: verify the vertex identity (4.1) for the finite rectangle Koszul complex.
