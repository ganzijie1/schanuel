# A15 weighted assembly and kernel-complement theorem

Date: 2026-11-26

## 1. Claim boundary

This note extracts from RH packages A07, A11 and A15 the smallest general theorem
that could be used by a future `WeightedT2AssemblyAndKernelComplement` provider.
It proves a linear-algebraic implication from typed hypotheses.  It does **not**
construct the T2 assembly, the changing-mode transport, the rank-28 defect
attachment, the cap-to-bottom energy, or a bridge to the actual T4 quotient.

The three RH inputs are used only at the following level:

- A07: saturation-first and one based determinant line for finite and Gram data;
- A11: local estimates do not compose without one global assembly and one joint
  energy certificate;
- A15: determinant increments must be endpoint potential differences on the same
  line, so intermediate presentations are not charged separately.

## 2. Typed data

Let (L\cong\mathbb Z^r) be a saturated lattice in
(V=L\otimes_{\mathbb Z}\mathbb R), with a fixed primitive based line

\[
  \Lambda=\det(L).
\]

Let (S) be a finite set of visited fibres.  For every (s\in S), let

\[
  A_s:V\longrightarrow W_s,
  \qquad H_s=H_s^T>0
\]

be the assembly component and the positive fibre Gram.  Write

\[
  A=(A_s)_s:V\longrightarrow\bigoplus_s W_s,
  \qquad H_W=\bigoplus_s H_s.
\]

Let (C:V\to U) be a kernel-complement observation and put (K=C^TC\).
The use of a factor (C), rather than an arbitrary matrix called `K`, makes
positive semidefiniteness executable and prevents a hidden negative direction.

The candidate global Gram is

\[
  G=A^TH_WA+C^TC
   =\sum_{s\in S}A_s^TH_sA_s+C^TC.                 \tag{2.1}
\]

All matrices in (2.1) must use the displayed basis of the **same** (L).  Local
coordinate charts may be used only through explicit based maps into this source.

## 3. Minimal hypothesis

Besides (H_s>0), require exactly the kernel-separation condition

\[
  \ker A\cap\ker C=0.                              \tag{KC}
\]

Equivalently, (C^TC) is positive on the invisible directions (ker A), or
the stacked observation map

\[
  \begin{bmatrix}A\\C\end{bmatrix}:V\to
  \left(\bigoplus_sW_s\right)\oplus U
\]

has column rank (r).  It is not necessary for (C^TC) to be positive on all
of (V), and it is not enough to state that each (H_s) is positive.

## 4. The theorem

**Weighted assembly and kernel-complement theorem.**  Under the data of Section 2
and `(KC)`:

1. (G) is a positive-definite Gram on the same lattice (L).
2. Its energy is the exact once-assembled sum

   \[
     \operatorname{tr}G
       =\sum_s\operatorname{tr}(H_sA_sA_s^T)+\|C\|_{HS}^2.       \tag{4.1}
   \]

3. Relative to the fixed generator of (Lambda), its squared covolume is the
   single determinant

   \[
     \operatorname{covol}_G(L)^2=\det G>0.                        \tag{4.2}
   \]

   A unimodular based change (U\in GL_r(\mathbb Z)) replaces (G) by
   (U^TGU) and leaves (4.2) unchanged.  Thus local fibre determinants are not
   separate determinant charges.
4. If (E=\operatorname{tr}G), then

   \[
     \lambda_{\max}(G)\le E,
     \qquad \det G\le(E/r)^r.                                    \tag{4.3}
   \]

   More refined estimates may replace (4.3), but they must be estimates of the
   same (G), not products of unrelated local condition numbers.

**Proof.**  For (x\in V),

\[
 x^TGx=\sum_s(A_sx)^TH_s(A_sx)+\|Cx\|^2.
\]

Every term is nonnegative.  Equality forces (A_sx=0) for all (s) and
(Cx=0), hence (x=0) by `(KC)`.  This proves positive definiteness.  Equation
(4.1) follows from cyclicity of trace, and (4.2) is the Gram determinant formula
on the fixed based lattice.  Equation (4.3) is the spectral trace bound and the
arithmetic-geometric mean inequality for the positive eigenvalues.  QED.

### 4.1 Necessity

For positive (H_s), `(KC)` is also necessary for (2.1) to be positive definite.
If (0\ne x\in\ker A\cap\ker C), then (x^TGx=0).  Thus a failed kernel
complement cannot be repaired by increasing local fibre weights.

## 5. Once-paid determinant extension

Suppose a finite chain of assemblies has global Grams (G_i) on the same based
line (Lambda).  Define the archimedean determinant potential

\[
  h_i=\tfrac12\log\det G_i.
\]

If a finite-index contribution is present, it must be represented by a single
endpoint potential (f_i) on this same based line.  The permitted transition
charge is

\[
  \delta_i=(h_{i+1}+f_{i+1})-(h_i+f_i).             \tag{5.1}
\]

Then

\[
  \sum_{i=0}^{m-1}\delta_i
    =(h_m+f_m)-(h_0+f_0),                            \tag{5.2}
\]

with no tower-length multiplier.  Equations (5.1)--(5.2), rather than a list of
per-level determinant upper bounds, are the minimal `DET-COCYCLE` required by
`OncePaidDeterminantTower`.

For a controlled finite-index map (S:L'\to L), the identity

\[
  \det(S^TGS)=\det(S)^2\det(G)                       \tag{5.3}
\]

links the finite index and Gram change on the same line.  The factor
(|\det S|) must have one owner: either it is already in the finite endpoint
potential or it is introduced by this transition.  Counting it in both places is
exactly the A15 double-charge failure.

## 6. Joint-energy interface

For one assembly the exact joint energy is

\[
  E_{\rm asm}=\sum_s\operatorname{tr}(H_sA_sA_s^T)+\|C\|_{HS}^2.
\]

For a chain or branching family, the required provider is one inequality

\[
  \sum_i \omega_i E_{{\rm asm},i}\le E_{\rm joint},              \tag{6.1}
\]

with fixed nonnegative occupation weights (omega_i).  A polynomial number of
fibres or levels is harmless only after (6.1) has been proved with the required
asymptotic size.  Multiplying a local inverse norm or local energy bound by the
number of visits is not an once-paid energy certificate.

## 7. Proposed provider interface

The future T2 theorem should return the following record.

```text
WeightedT2AssemblyAndKernelComplement(N,p):
  source_lattice_key        : stable key for saturated L_N,p
  primitive_line_key        : det(L_N,p), same key as every consumer
  fibre_index               : finite visited-cell set
  fibre_gram(s)             : exact positive H_s
  assembly_component(s)     : A_s on the displayed source basis
  kernel_complement_factor  : C
  kernel_separation         : rank([A;C]) = rank(L_N,p)
  global_gram               : G = sum A_s^T H_s A_s + C^T C
  energy_identity           : equation (4.1)
  determinant_owner         : one owner for det(L_N,p) and each finite index
  filtration_compatibility  : changing modes, rank-28 image, cap and bottom
  uniform_bound             : log det G and required reciprocal height are subcritical
```

The first seven fields make a positive global Gram well-typed.  The energy,
owner, filtration and uniform fields are additionally required before the record
can enter `MetrizedAugmentedEndpointBridge` or `OncePaidDeterminantTower`.

## 8. Failure certificates

Reject a proposed instance with the indicated typed failure:

| Failure | Certificate |
|---|---|
| local (H_s>0), but no assembly map | `LOCAL_GRAM_WITHOUT_ASSEMBLY` |
| (A^TH_WA) used as positive while `ker A` is nonzero | `SEMIDEFINITE_PULLBACK` |
| complement is positive on a chosen subspace but not all of `ker A` | `INCOMPLETE_KERNEL_COMPLEMENT` |
| `rank([A;C])<r` | `GLOBAL_GRAM_SINGULAR` |
| fibre blocks use incompatible source bases without based transition | `SOURCE_OBJECT_DRIFT` |
| same rank/Smith data used to identify metrics | `INVARIANT_ONLY_JOIN` |
| local determinants multiplied as independent global charges | `FIBRE_DETERMINANT_RECHARGE` |
| finite index appears in both `D_fin` and metric transition | `FINITE_ARCHIMEDEAN_DOUBLE_CHARGE` |
| local energies are multiplied by visit count without (6.1) | `NO_JOINT_ENERGY` |
| terminal four-bundle bypasses changing modes or rank-28 defect | `FILTRATION_BYPASS` |
| fixed packet is reported uniform in (N,p) | `QUANTIFIER_MISMATCH` |
| global Gram exists but is not bound to actual T4/Roy consumer | `TERMINAL_CONSUMER_UNBOUND` |

None of these failures implies a Schanuel contradiction or a hidden symmetry.
They identify the missing provider.

## 9. Executable certificate interface

`computations/rh_a15_weighted_assembly_kernel_complement_audit.py` accepts an exact
rational JSON certificate.  It checks:

- dimensions and strict positive definiteness of every fibre Gram;
- exact rank of the stacked assembly/complement map;
- exact reconstruction and positive definiteness of the global Gram;
- exact determinant and trace/energy identity;
- equality of source-lattice and primitive-line keys;
- uniqueness of finite and archimedean charge identifiers.

The bundled certificate
`computations/rh_a15_weighted_assembly_kernel_complement_toy.json` is deliberately
a rank-two toy example.  A `PASS` proves only that the checker implements this
contract.  It is not a T2, T4, RH or Schanuel instance.

## 10. Current status

```text
general local-to-global Gram theorem:             PROVED ABOVE;
exact rational checker interface:                 IMPLEMENTED;
toy contract certificate:                         PASS;
WeightedT2 assembly A_N,p:                        OPEN;
positive complement for every invisible mode:    OPEN;
changing-mode/rank-28/cap-bottom joint energy:    OPEN;
same-object bridge to actual T4 quotient:         OPEN;
Schanuel Gate I consequence:                      OPEN.
```

