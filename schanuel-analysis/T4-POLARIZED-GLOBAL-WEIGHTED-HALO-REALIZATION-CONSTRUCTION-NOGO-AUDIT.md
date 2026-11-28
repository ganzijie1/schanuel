# T4 Polarized Global Weighted Halo Realization: construction/no-go audit

## 0. Verdict

The current T2/Roy/Arakelov package does **not** define a
`PolarizedGlobalWeightedHaloRealization`.

There is a strict obstruction to the most direct construction.  The Roy and
Hasse coefficient packets are linear in their coefficient variables, whereas
the available T2 metric is a metric on an exterior state

\[
       (x,y)\longmapsto x\wedge y.
\]

No linear map from the raw pair space to the exterior space agrees with this
map, and the pullback of a positive quadratic T2 energy through the wedge is
homogeneous of degree four, not degree two.  Consequently it cannot be the
polarization of the existing raw rational coefficient complex.

This is a no-go for the **naive common linear realization**, not for every
possible global realization.  A logically valid repair is to replace the raw
Roy source by a genuinely linear exterior/determinant source and then build an
actual global assembly map on that new source.  That map is not present in the
current artifacts.

The next analytic target is therefore not a general period comparison theorem.
It is the projected-halo frame/determinant inequality in Section 6, after the
exteriorized assembly maps have been constructed.

### Post-audit restricted construction

`T4-SINGLE-PRIME-REPEATED-T2-LINE-WEIGHTED-HALO-BRIDGE-AUDIT.md`
implements the restricted determinant-line repair described below.  It does
not contradict this no-go: its source generators are genuine exterior-line
states, not raw pairs silently sent through the nonlinear wedge.  Repeating
one actual weighted T2 line over the Hasse grades gives the exact Gram
`q_* U_p^t U_p` and projected determinant `q_*^r`.  The raw global
`PolarizedGlobalWeightedHaloRealization` remains absent.

## 1. The two partial realizations that already exist

### 1.1 Raw rational realization

For a finite raw coefficient packet the existing SKI bridge gives rational
linear maps of the form

\[
       T_qM_q=D_{\mathrm{raw},q}S_q,
       \qquad G_{\mathrm{raw}}=S_q^tS_q.
\]

This is a legitimate common rational object.  It supports Smith invariants,
saturation, and ordinary coefficient specialization.  Its archimedean metric
is the raw identity pullback.  It is not the seven-layer weighted T2 metric.

### 1.2 Exterior T2 realization

For a T2 state space \(V\), the weighted local metric is legitimate on
\(\bigwedge^2V\).  If \(F:V\to V\) is the relevant frame, the induced map is
the linear compound matrix

\[
       \bigwedge^2F:\bigwedge^2V\longrightarrow\bigwedge^2V,
\]

and a local Gram such as

\[
       G_{45}=(\bigwedge^2F)^{-t}(\bigwedge^2F)^{-1}
\]

is a genuine positive polarization on the exterior vector space.  What is
missing is a based linear map from the actual Roy/Hasse source into this
exterior source.

Thus the present package contains two correct partial realizations, but no
map proving that they are realizations of one global rational complex.

## 2. Strict linear-wedge no-go

Let \(V\) have dimension at least two.  There is no linear map

\[
       L:V\oplus V\longrightarrow\bigwedge^2V
\]

such that \(L(x,y)=x\wedge y\) for all \(x,y\).

Indeed, \(L(x,0)=0\) and \(L(0,y)=0\).  By linearity,

\[
       L(x,y)=L(x,0)+L(0,y)=0,
\]

contradicting \(e_1\wedge e_2\ne0\).

There is an independent metric obstruction.  For any positive Gram \(H\) on
\(\bigwedge^2V\), put

\[
       E(x,y)=\langle x\wedge y,H(x\wedge y)\rangle.
\]

Under simultaneous scaling,

\[
       E(tx,ty)=t^4E(x,y).
\]

Every quadratic form \(Q\) on the raw linear space satisfies
\(Q(tx,ty)=t^2Q(x,y)\).  Hence a nonzero exterior T2 energy cannot be the
pullback of a polarization on the raw Roy coefficient space.

This obstruction is over \(\mathbf Q\), \(\mathbf R\), and \(\mathbf Q_p\);
changing completion does not remove it.

## 3. What Arakelov and p-adic data can and cannot do

Arakelov degree identities compare norms on an already identified global
line or complex.  They do not manufacture the missing rational identification.
Likewise, a p-adic Hasse/Nygaard/filtered structure can constrain the finite
place realization once a global object and its comparison maps are supplied.
It cannot select the archimedean cross-pairing from coefficient labels alone.

In particular, declaring a positive form after choosing a single Roy seed is
not a construction of the required realization.  It is tautological: infinitely
many positive extensions have the same algebraic maps and the same old/halo
marginal norms but different Schur complements.  For example

\[
       G_t=\begin{pmatrix}1&t\\t&1\end{pmatrix},\qquad |t|<1,
\]

has fixed marginal blocks and halo Schur complement \(1-t^2\), which can be
arbitrarily close to zero.

Therefore a valid polarization must be inherited from an actual global
construction, not chosen to make the desired inequality true.

## 4. Minimal admissible construction

The degree obstruction disappears if the source itself is exteriorized.
The following data would be sufficient.

1. A based rational complex \(C_{\mathrm{Roy}}\) containing the old and
   high-precision halo packets.
2. A based rational **linearized exterior complex** \(E_{\mathrm{Roy}}\).
   Its generators represent exterior states directly; it is not the raw pair
   space with the nonlinear wedge map silently treated as linear.
3. A typed rational chain map
   \[
       U:E_{\mathrm{Roy}}\longrightarrow C_{\mathrm{T2,ext}}
   \]
   whose local blocks are the actual compound/exterior T2 maps.
4. A complementary map \(C\) controlling directions missed by the local
   windows, and a global Gram
   \[
       G_E=U^tG_{\mathrm{T2,ext}}U+C^tC.
   \]
5. Integral lattices and determinant-line comparison maps at every prime,
   with the high-precision Hasse halo represented by the same based columns
   that occur in \(U\), not merely by isomorphic labels.
6. A polarization whose Betti/archimedean realization is exactly \(G_E\) and
   whose p-adic realization is the stated Hasse/filtered complex.

Exterior powers are functorial for linear maps, so this construction is
formally coherent.  The unresolved step is item 3: the current Roy orbit is
given in raw coefficient variables, and its production of a T2 exterior state
is quadratic.  A presentation of \(E_{\mathrm{Roy}}\), including all relations
needed to make \(U\) a chain map, has not yet been produced.

One possible restricted route is to exteriorize a selected rank-two Roy
subcomplex and map its determinant line.  This is linear on the determinant
line and avoids the degree error.  It only controls that line; it does not by
itself control the full halo complement or its cross terms.

## 5. Exact metric identity after a valid construction

Suppose the exteriorized construction has finally supplied a real assembly
operator

\[
       B=\begin{bmatrix}G_W^{1/2}U\\ C\end{bmatrix}
        =[B_0\ B_H],

where \(B_0\) contains old columns and \(B_H\) contains halo columns.  Then
the actual global Gram is \(B^tB\), and the halo quotient Gram is exactly

\[
       Q_H=B_H^t(I-P_0)B_H,
       \qquad
       P_0=B_0(B_0^tB_0)^{-1}B_0^t.
\]

Equivalently, if \(\Pi_0^\perp=I-P_0\),

\[
       \det Q_H
       =\prod_i\sigma_i(\Pi_0^\perp B_H)^2.
\]

This equality includes all old/halo cross terms.  Neither separate local
Grams nor Smith data imply it without the common assembly columns.

## 6. The next inequality to prove

After constructing \(E_{\mathrm{Roy}},U,C\), the next sharply stated target is
the **Projected Exterior Halo Determinant Bound**:

\[
 \left|
   \log\det\!\left(
      H_{\mathrm{ref}}^{-1/2}
      B_H^t(I-P_0)B_H
      H_{\mathrm{ref}}^{-1/2}
   \right)
 \right|=o(\mathcal G_{N,p}),
\]

uniformly over the selected prime pool.  Here \(H_{\mathrm{ref}}\) is the
literal reference halo Gram on the same determinant line, and
\(\mathcal G_{N,p}\) is the intended single-prime logarithmic gain scale.

A sufficient, more checkable frame version is

\[
 e^{-\varepsilon_{N,p}}H_{\mathrm{ref}}
 \preceq B_H^t(I-P_0)B_H
 \preceq e^{\varepsilon_{N,p}}H_{\mathrm{ref}},
 \qquad
 \operatorname{rank}(H)\,\varepsilon_{N,p}=o(\mathcal G_{N,p}).
\]

The rank factor is essential; a per-direction \(o(\mathcal G_{N,p})\) bound
does not automatically give a determinant error of that size when halo rank
grows.

This is the first inequality that simultaneously sees the actual T2 metric,
the old/halo cross pairing, and the selected high-precision determinant line.
Proving a p-adic or Arakelov inequality before constructing the typed columns
would still leave the same-object gap open.

## 7. Machine audit

Run

```text
python schanuel-analysis/computations/check_t4_polarized_global_weighted_halo_realization.py
```

The checker verifies:

- the linear-wedge contradiction on a basis;
- quartic exterior scaling versus quadratic polarization scaling;
- functoriality of the valid exterior compound construction;
- nonuniqueness of polarization extensions with fixed marginal data;
- the projected-halo Schur identity and its determinant interpretation.

## 8. Status

`NAIVE_RAW_POLARIZED_GLOBAL_REALIZATION = STRICT_NO_GO`

`EXTERIORIZED_GLOBAL_REALIZATION = FORMALLY_COHERENT_BUT_UNCONSTRUCTED`

`NEXT_TARGET = PROJECTED_EXTERIOR_HALO_DETERMINANT_BOUND`
