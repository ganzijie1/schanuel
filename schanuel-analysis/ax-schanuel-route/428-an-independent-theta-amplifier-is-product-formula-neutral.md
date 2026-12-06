# An independent theta amplifier is product-formula neutral

## 1. Tensoring two determinant packets

Let \(A\) be an \(r\times r\) rational evaluation matrix attached to a
defect-one circuit, and let \(B\) be an \(s\times s\) rational theta or
Kummer carrier matrix that is independent of the circuit variables.  The
evaluation matrix of the external tensor-product packet is, up to row and
column ordering,

\[
 A\otimes B.
\]

The elementary Kronecker identity gives

\[
 \det(A\otimes B)
 =\det(A)^s\det(B)^r.                                   \tag{1.1}
\]

After replacing the source lattices by their saturated exterior lattices,
the same identity holds for the corresponding determinant lines: saturation
commutes with an external tensor product up to the already visible source
indices.

## 2. Product-formula neutrality

### THEOREM 2.1

An independent rational carrier \(B\) contributes zero net adelic slope to
the circuit determinant inequality.

### Proof

Put \(b=\det B\in\mathbb Q^\times\).  At the finite places, the carrier
contribution to (1.1) is

\[
 r\sum_p v_p(b)\log p.
\]

At the real place it is

\[
 r\log|b|.
\]

The product formula says

\[
 \log|b|-\sum_p v_p(b)\log p=0,                         \tag{2.1}
\]

where a negative valuation records a denominator.  Hence every finite
divisibility gain supplied by \(B\) is exactly matched by its archimedean size
after all denominator places are included.  Raising it to the circuit rank
\(r\) does not change this equality. \(\square\)

The conclusion also holds over a fixed number field after summing with local
degrees.

## 3. Consequence for universal theta amplification

Appending the fixed target

\[
 \lambda=-1/2
\]

and a theta Hankel block to every circuit does not prove Target 5.1 of
Note 426.  Even if that block has:

1. full complex rank;
2. large p-adic Kummer divisibility;
3. strong archimedean contraction; and
4. exact rational target values,

its independent determinant line is adelically neutral.  Counting its
finite-place divisibility without its source and archimedean factors repeats
the error corrected in Notes 421 and 423.

This also explains the exact factorization of Note 419.  The carrier factor

\[
 \prod_s w_s(-1/2)^{q_{m,s}}
\]

is useful for rank and for coupling different \(H\)-levels, but as a
standalone rational factor it cannot create a contradiction.  Note 420's
observed archimedean expansion is one concrete manifestation of Theorem 2.1.

## 4. What a nonneutral coupling must do

The carrier must enter the same, nonseparable matrix as the selected-sheet
residual.  Algebraically, the matrix must not be reducible by rational
unimodular row and column operations to

\[
 A\otimes B
\quad\hbox{or}\quad
 \bigoplus_j A_j\otimes B_j
\]

with independently metrized factors.

A viable coupling must satisfy all three conditions:

1. **shared source Pluecker lattice:** the theta columns and circuit sections
   have common integral relations, so the relevant local index is a relative
   Smith invariant rather than the content of \(B\);
2. **shared analytic collision:** the selected exponential sheet forces
   cancellation between different theta weights inside one determinant,
   rather than multiplying by a pre-existing small rational number; and
3. **nonfactorable metric:** after all rational changes of basis, the finite
   and infinite norms do not split into separate theta and circuit degrees.

The shifted primitive Hankel block of Notes 424--427 is a candidate for such a
coupling only in the special logarithm-product model, where its weights are
convolved with the \(H\)-adic quotient multiplicities.  A general circuit
still lacks the shared filtration that would make this convolution intrinsic.

## 5. Sharpened Ax--Schanuel target

Clause 3 of Target 5.1 in Note 426 must therefore be read as:

### TARGET 5.1' (nonseparable circuit carrier)

Construct, from the algebraic functions \(x_i(t),y_i(t)\) on the finite
circuit chart and the residuals

\[
 y_i(t)-e^{x_i(t)},
\]

a mixed filtered matrix whose associated graded is not an external tensor
product, and prove a positive *relative* adelic slope after saturating its
complete source lattice.

Theorem 2.1 rules out a broad false shortcut but does not rule out mixed
Rankin--Cohen, Gauss--Manin, or spectral constructions in which carrier
weights act on the circuit residual filtration itself.
