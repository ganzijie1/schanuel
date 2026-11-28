# Minimal adjacent external typed diagram

## Verdict

On each fixed finite production window, all four external maps can be emitted
simultaneously:

\[
 (S_q,T_q,J_q,F_q)
 =\bigl(S_q,I,I_2,(3,1)\bigr).
\]

They satisfy the endpoint square, a torsion-free saturated-coordinate square,
the complete degree-zero/degree-one evaluated square, and exact Gram pullback.

For the smallest adjacent pair \(q=0\to1\), however, the naive window
inclusion induces the zero map on the saturated free coordinate quotient.
Thus no injective or primitive adjacent \(J_{0,1}\) exists. The first typed
obstruction is not the evaluated `Cone(3)` target and not the Gram: it is the
failure of the top free cokernel coordinates to persist under window growth.

## 1. Fixed-window construction

Let

\[
 M_q:C^{\rm act}_{1,q}\to C_{0,q},
 \qquad
 D_q:C^{\rm raw}_{1,q}\to C_{0,q}
\]

be respectively the actual conormal/four-face endpoint and the stabilized
raw T2 endpoint. In the displayed bases,

\[
 M_q=[I_{K_0}\otimes a_{1,q}\mid d_K\otimes I],
 \qquad
 D_q=[I_{K_0}\otimes P_q\mid d_K\otimes I].
\]

The repeated six-role matrix \(U_6\) gives

\[
 S_q=\operatorname{diag}(I_{K_0}\otimes S_{{\rm rel},q},I),
 \qquad T_q=I,
 \qquad T_qM_q=D_qS_q.
\]

### Torsion-free coordinate square

For ordinary order one, the two rows

\[
 (q+1,0,0),\qquad(q+1,1,0)
\]

are the exact rational free cokernel of both \(a_{1,q}\) and \(P_q\).
Projection from the constant four-face coordinate onto these rows defines

\[
 \rho_q:C_{0,q}\twoheadrightarrow L_q=\mathbb Z^2.
\]

It has an integral section, kills both endpoints, and the endpoints have rank
\(\operatorname{rank}C_{0,q}-2\). Therefore

\[
 \ker\rho_q=(\operatorname{im}M_q)^{\rm sat}
            =(\operatorname{im}D_q)^{\rm sat}.
\]

Taking \(J_q=I_2\) gives the literal coordinate square

\[
 \rho_qT_q=J_q\rho_q.
\]

This is the canonical saturated free cokernel of this finite endpoint. It is
not asserted to be the eventual relation-prime normal-form lattice for all
windows.

### Chain-valued evaluation square

The actual side has target `Cone(3)`, the raw side has target `Cone(1)`, and

\[
 F_q:\operatorname{Cone}(3)\to\operatorname{Cone}(1),
 \qquad(F_{q,1},F_{q,0})=(3,1).
\]

Writing \((\eta^{\rm act}_q,\lambda_q)\) and
\((\eta^{\rm raw}_q,\lambda_q)\) for the two chain maps, the checker verifies

\[
 \eta^{\rm raw}_qS_q=3\eta^{\rm act}_q,
 \qquad \lambda_qT_q=\lambda_q.
\]

The `Cone(3)` target remains separate from \(L_q=\mathbb Z^2\).

### Gram pullback

Assign the identity Gram to the finite raw source. Then

\[
 G^{\rm act}_q=S_q^TS_q
\]

is positive definite and is the exact fixed-window pullback. Thus all four
typed fields coexist on one finite diagram.

## 2. The adjacent-window obstruction

Let

\[
 I_0:C_{0,0}\hookrightarrow C_{0,1},
 \qquad I_1:C_{1,0}\hookrightarrow C_{1,1}
\]

be the literal global-label inclusions. They satisfy both endpoint squares:

\[
 I_0M_0=M_1I_1,
 \qquad I_0D_0=D_1I_1.
\]

The source maps, evaluated chain maps, and pullback Grams are also natural:

\[
 I_1S_0=S_1I_1,
\]

\[
 \lambda_1I_0=\lambda_0,
 \quad
 \eta^{\rm act}_1I_1=\eta^{\rm act}_0,
 \quad
 \eta^{\rm raw}_1I_1=\eta^{\rm raw}_0,
\]

\[
 I_1^TG^{\rm act}_1I_1=G^{\rm act}_0.
\]

But the coordinate quotient is not natural. The two free rows of the left
window occur at \(t=1\). After adding the \(s=1\) production columns, those
rows lie in the rational image of the right endpoint. The new free rows occur
at \(t=2\). Exact calculation gives

\[
 \rho_1I_0=0.
\]

If a coordinate transition \(J_{0,1}:\mathbb Z^2\to\mathbb Z^2\) satisfied

\[
 \rho_1I_0=J_{0,1}\rho_0,
\]

then composing with the emitted section of \(\rho_0\) forces

\[
 J_{0,1}=0.
\]

Hence no injective, finite-index, primitive, or controlled-isogeny
coordinate transition exists for the naive forward inclusions.

## 3. Consequence

The fixed-window external diagram is fully consistent. What fails is its
assembly into a persistent all-window torsion-free coordinate system.
Any global CommonRoy construction must change at least one of the following:

1. replace the top-row quotient by a stable normal-form lattice supplied by
   the relation prime;
2. enlarge each window by a forward halo so that the chosen coordinate
   classes persist;
3. use a reverse/restriction transition rather than the naive forward
   inclusion;
4. build a mapping telescope whose stable quotient is not the individual
   top free cokernel.

The evaluated target needs no such repair: its `Cone(3)->Cone(1)` map,
degree-one rows, and Gram pullback are already natural across this adjacent
pair. This cleanly separates the coordinate persistence obstruction from
the primary evaluation charge.

## Reproducible audit

Run:

```text
python computations/t4_adjacent_external_typed_diagram.py
```

Expected marker:

```text
T4_ADJACENT_EXTERNAL_TYPED_DIAGRAM=PASS
```

