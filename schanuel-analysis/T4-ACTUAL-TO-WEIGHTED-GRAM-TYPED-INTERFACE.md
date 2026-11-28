# Actual endpoint to weighted Gram: typed interface audit

## Verdict

The finite actual conormal endpoint, its minimal evaluated target, and the
finite raw T2 coefficient block can be placed in one exact diagram. The
target comparison is not the identity on `Cone(3)`: it is the chain map

\[
  F:\operatorname{Cone}(3)\longrightarrow\operatorname{Cone}(1),
  \qquad (F_1,F_0)=(3,1).
\]

This is forced by Smith content and exactly matches the known index-three
controlled source map. It is the smallest new verifiable construction.

It still does not attach the T2 seven-layer Gram to the CommonRoy endpoint.
The first missing global maps are now identifiable by type. In particular,
the evaluated \(\mathbb Z/3\) target is never used as the torsion-free
actual-coordinate quotient.

## 1. Finite chain-valued evaluation square

Let

\[
 a_1:\mathbb Z^{108}\to\mathbb Z^{16}
\]

be the constant-four-face block of the actual \(144\times1164\) endpoint,
and let

\[
 P_{\rm raw}:\mathbb Z^{108}\to\mathbb Z^{16}
\]

be the stabilized raw production block. The already emitted block diagonal
map \(S_{\rm raw}\), with repeated block

\[
 U_6=\begin{pmatrix}3&-9&0&0&-3&9\\&1&&&&\\&&1&&&\\&&&1&&\\&&&&1&\\&&&&&1\end{pmatrix},
\]

satisfies

\[
 P_{\rm raw}S_{\rm raw}=a_1.
\]

For the same scalar evaluation row \(\lambda\), exact calculation gives

\[
 \operatorname{cont}(\lambda a_1)=3,
 \qquad
 \operatorname{cont}(\lambda P_{\rm raw})=1.
\]

Hence the primitive degree-one rows are

\[
 \eta_{\rm act}=\frac{\lambda a_1}{3},
 \qquad
 \eta_{\rm raw}=\lambda P_{\rm raw}.
\]

They obey

\[
 \lambda a_1=3\eta_{\rm act},
 \qquad
 \lambda P_{\rm raw}=1\eta_{\rm raw},
 \qquad
 \eta_{\rm raw}S_{\rm raw}=3\eta_{\rm act}.
\]

Thus the complete commuting diagram is

\[
\begin{array}{ccc}
 \mathbb Z^{108} & \xrightarrow{a_1} & \mathbb Z^{16}\\
 \downarrow S_{\rm raw} && \downarrow I\\
 \mathbb Z^{108} & \xrightarrow{P_{\rm raw}} & \mathbb Z^{16}
\end{array}
\qquad
\begin{array}{ccc}
 \operatorname{Cone}(3)_1 & \xrightarrow{3} &
 \operatorname{Cone}(3)_0\\
 \downarrow 3 && \downarrow 1\\
 \operatorname{Cone}(1)_1 & \xrightarrow{1} &
 \operatorname{Cone}(1)_0.
\end{array}
\]

The two chain-valued evaluations intertwine these diagrams. Requiring the
raw block to use `Cone(3)` would demand divisibility of
\(\lambda P_{\rm raw}\) by 3, contradicted by its content one. Therefore
the target-complex isogeny is mandatory, not optional notation.

The extension four-face summand evaluates to zero, so the same statement
extends by the identity to the full finite endpoint.

## 2. Separation from actual-coordinate rho

There are two independent targets:

1. the evaluated target has
   \(H_0(\operatorname{Cone}(3))=\mathbb Z/3\) and detects the primary
   conormal class;
2. the actual-coordinate target \(L_T\) is free and is supplied, on the
   monic Groebner--Schreyer subclass, by
   \(\rho_T:C_{0,T}\twoheadrightarrow L_T\).

Every homomorphism \(\mathbb Z/3\to L_T\) is zero. The same holds for the
free rank-45 seven-layer lattice. Consequently neither `Cone(3)` nor its
map to `Cone(1)` can serve as \(\rho_T\), a coordinate comparison, or a
Gram-bearing lattice identification.

For a valid CommonRoy bridge the coordinate square must be emitted
separately:

\[
\begin{array}{ccc}
 C^{\rm act}_{0,N,p}&\xrightarrow{T_{N,p}}&R^{\rm T2}_{N,p}\\
 \downarrow\rho^{\rm act}_{N,p}&&\downarrow\rho^{\rm T2}_{N,p}\\
 L^{\rm act}_{N,p}&\xrightarrow{J_{N,p}}&L^{\rm T2}_{N,p},
\end{array}
\]

with

\[
 \rho^{\rm T2}_{N,p}T_{N,p}=J_{N,p}\rho^{\rm act}_{N,p}.
\]

The monic subclass supplies the left vertical map and its primitive Smith
form. It does not supply \(T_{N,p}\), \(J_{N,p}\), or the right vertical
map for the global weighted T2 object.

## 3. The first missing T2 weighted object

The seven-layer result supplies a moving free lattice

\[
 \Lambda^{(7)}_{j,m}\cong\mathbb Z^{45}
\]

and a positive fibre Gram \(G^{(7)}_{j,m}\), with exact shared-mode colour
pullback. It explicitly does not supply the positive Gram
\(G_{\rm T2,N,p}\) on the stabilized coefficient source
\(F^{\rm T2}_{N,p}\).

The earliest missing internal T2 data are therefore a weighted assembly map

\[
 A_{N,p}:F^{\rm T2}_{N,p}\longrightarrow
 W_{N,p}:=\bigoplus_{\text{visited bulk cells}}
 \Lambda^{(7)}_{j,m},
\]

together with a positive form \(K_{N,p}\) on the invisible kernel directions
such that

\[
 G_{\rm T2,N,p}
 =A_{N,p}^{T}G^{(7)}_{W,N,p}A_{N,p}+K_{N,p},
\]

where \(K_{N,p}\) is positive on \(\ker A_{N,p}\). An equivalent based
isomorphism to a direct sum with a positive complementary lattice would
also suffice. Without this map, pulling a rank-45 fibre Gram back to the
stabilized coefficient source is not a typed operation and may be only
semidefinite.

The required quantitative identity must additionally encode the complete
28-dimensional defect attachment, changing-mode transport, and cap-to-bottom
energy. A direct sum of local Grams without the assembly map does not provide
that control.

## 4. First complete external bridge

Once \(G_{\rm T2,N,p}\) exists, the first complete external group of maps is

\[
 S_{N,p}:C^{\rm act}_{1,N,p}\to F^{\rm T2}_{N,p},
 \quad
 T_{N,p}:C^{\rm act}_{0,N,p}\to R^{\rm T2}_{N,p},
 \quad
 J_{N,p}:L^{\rm act}_{N,p}\to L^{\rm T2}_{N,p},
\]

plus a target-complex map

\[
 F_{N,p}:G^{\rm eval,act}_\bullet
 \longrightarrow G^{\rm eval,T2}_\bullet.
\]

They must satisfy, on the same bases,

\[
\begin{aligned}
 T_{N,p}M_{N,p}&=D_{N,p}S_{N,p},\\
 T_{N,p}E_{N,p}&=e_{N,p},\\
 \rho^{\rm T2}_{N,p}T_{N,p}&=J_{N,p}\rho^{\rm act}_{N,p},\\
 (\gamma^{\rm T2}_1S_{N,p},\gamma^{\rm T2}_0T_{N,p})
   &=F_{N,p}(\gamma^{\rm act}_1,\gamma^{\rm act}_0),\\
 G_{\rm act,N,p}&=S_{N,p}^{T}G_{\rm T2,N,p}S_{N,p}.
\end{aligned}
\]

The fourth identity is the degree-one strengthening of the older scalar
evaluation equation. The finite calculation proves that \(F_{N,p}\) cannot
silently be set to the identity even in the smallest actual packet.

The maps must also preserve the seven-step filtration and the rank-28 defect
image, and have one denominator/height owner. Those are quantitative fields
on this same diagram, not substitutes for it.

## 5. Exact metric no-go from current data

Keeping the finite raw production map, coordinate data, evaluation target,
and all integral maps fixed, the identity source metric gives constant
leverage

\[
 32317/2337,
\]

while replacing it by \(2I\) gives twice this value. Therefore the actual
rho and evaluated cone data do not determine a weighted Gram. The local
rank-45 Gram cannot choose between them until \(A_{N,p}\) and the
cap-to-bottom energy identity are supplied.

Accordingly the present status is:

```text
finite actual-to-raw endpoint map:                 closed;
finite chain-valued evaluation target comparison: closed via Cone(3)->Cone(1);
monic-subclass torsion-free actual rho:            closed separately;
seven-layer moving fibre Gram:                     closed locally;
stabilized weighted source Gram and assembly:      open;
global S,T,J,F same-object bridge:                 open;
weighted CommonRoy endpoint:                       open.
```

## Reproducible audit

Run:

```text
python computations/t4_actual_to_weighted_gram_typed_interface.py
```

Expected marker:

```text
T4_ACTUAL_TO_WEIGHTED_GRAM_TYPED_INTERFACE=PASS
```
