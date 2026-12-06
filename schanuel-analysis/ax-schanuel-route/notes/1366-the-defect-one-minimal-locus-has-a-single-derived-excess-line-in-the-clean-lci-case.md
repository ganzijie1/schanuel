# The defect-one minimal locus has a single derived excess line in the clean LCI case

## 1. The universal singular object is the minimal algebraic locus

Let `a=(a_1,...,a_n)` be a hypothetical minimal-arity Schanuel
counterexample and put

\[
p=(a,e^a),\qquad V=\operatorname {Zcl}_{\overline{\mathbf Q}}(p)
 \subset G_a^n\times G_m^n.
\]

The defect-one theorem gives

\[
\dim V=n-1.                                               \tag{1.1}
\]

The ambient graph space has dimension `2n`, while the exponential graph
`Gamma_n` has dimension `n`.  Thus

\[
\operatorname {codim}V=n+1.                              \tag{1.2}
\]

Any point of `V intersect Gamma_n` is therefore an excess intersection by
one equation: the expected dimension is `-1`, although the point exists.
This is the universal singularity-theoretic shadow of predimension `-1`.
It is attached to the original `Qbar`-locus and should not be confused with
the square simple Khovanskii witness of Note 1365.

## 2. Clean local complete-intersection normal form

Assume first that `V` is smooth/local-complete-intersection at `p`, and that
the differential of its equations after restriction to `Gamma_n` has maximal
rank `n`.  In graph-local coordinates the completed ring of `Gamma_n` is

\[
A=\mathbf C[[z_1,\ldots,z_n]].                            \tag{2.1}
\]

Choose `n+1` local equations of `V`; their restrictions are

\[
F_1,\ldots,F_{n+1}\in\mathfrak m_A.                      \tag{2.2}
\]

After reordering, `dF_1,...,dF_n` are independent.  The formal inverse
function theorem makes `F_1,...,F_n` a regular parameter system.  Since
`F_{n+1}` belongs to their maximal ideal, write

\[
F_{n+1}=b_1F_1+\cdots+b_nF_n.                             \tag{2.3}
\]

An invertible elementary change of the `n+1` Koszul generators sends

\[
(F_1,\ldots,F_n,F_{n+1})longmapsto(F_1,\ldots,F_n,0).    \tag{2.4}

Hence its Koszul complex is

\[
K(F_1,\ldots,F_n)\otimes K(0).                           \tag{2.5}

The first factor resolves the residue field and the second has zero
differential.  Therefore

\[
\boxed{H_0\simeq\mathbf C,\qquad H_1\simeq\mathbf C,
       \qquad H_i=0\ (i\ge2).}                           \tag{2.6}

The one-dimensional `H_1` is the **derived excess line**.  In the original
generators it is represented by

\[
(-b_1,\ldots,-b_n,1).                                    \tag{2.7}

At the cotangent level it is the kernel of the conormal map

\[
N^*_{V/G,p}\longrightarrow T_p^*\Gamma_n,               \tag{2.8}

which maps an `(n+1)`-space onto an `n`-space in the clean case.

## 3. What this class does not imply

Equation (2.6) coexists with

\[
A/(F_1,\ldots,F_{n+1})\simeq\mathbf C.                   \tag{3.1}

Thus the ordinary intersection is still an isolated reduced point.  The
excess line is a degree-one derived class; it does not create positive
Macaulay top symbols in degree zero.  This reconciles Notes 1364 and 1365:

- QKC simplicity correctly gives an isolated `H_0`;
- defect one supplies one redundant **equation direction**, hence `H_1`;
- an arithmetic proof must convert or propagate this primitive `H_1` class
  into an unbounded horizontal/top-symbol obstruction.

Formal singularity theory alone cannot perform that conversion.  It does,
however, identify the unique class which a theta lift, interpolation
determinant, regulator, or product-formula construction would have to carry.

## 4. Singular and non-LCI points

The clean hypotheses are not automatic for a minimal counterexample.  If
`V` is singular or not LCI at `p`, use the cotangent complex and the derived
tensor product

\[
\mathcal O_{V,p}\otimes^{\mathbf L}_{\mathcal O_{G,p}}
\mathcal O_{\Gamma,p}.                                  \tag{4.1}

The virtual dimension is still `-1`, but its negative-degree homology may
have dimension greater than one and need not be concentrated in degree one.
A proof cannot assume smoothness merely to obtain (2.6).  It must either:

1. reduce a minimal counterexample to the clean LCI stratum over `Qbar`;
2. show that extra singular homology only strengthens the arithmetic
   contradiction; or
3. work directly with the determinant line of the cotangent complex.

## 5. Corrected Ax--singularity target

The universal route should now be formulated as follows.

> **DEFECT-LINE ARITHMETIC AMPLIFICATION.**  Starting from the derived excess
> determinant of the original minimal `Qbar`-locus against the exponential
> graph, construct over a fixed number-field lattice a compatible sequence
> of Hermite/Macaulay dual classes.  Prove that the primitive excess class
> survives every truncation, detects unbounded top degree, and that any
> affine Ax exception descends to a proper rational subspace of the original
> minimal tuple.

The amplitude `A_1` circuit is useful insofar as its boundary homology models
how one degree-one excess class can be transported through a nonexact finite
window.  The Cauchy--Stirling positivity of Note 1361 controls one special
transport.  What remains universal is not the `A_1` equation itself, but the
rank-one derived excess determinant (2.6).

## 6. Verification

`tools/check-defect-one-koszul-excess.py` constructs the graded Koszul
complex of `(z_1,...,z_n,0)` and verifies through the displayed finite ranges
that its only homology is one copy of the ground field in homological degrees
zero and one.  With the checker convention assigning degree one to each
Koszul generator, these occur in internal total degrees zero and one
respectively (both have coefficient-polynomial degree zero).
