# Singularity tools can control transport, but not arithmetic specialization

## 1. Exact object

Notes 1366--1368 show that a hypothetical minimal Schanuel counterexample
does not give a classical singular point.  Its classical intersection with
the exponential leaf is a reduced point.  What survives is the rank-one
derived excess module

\[
Q=\operatorname {coker}\bigl(\mathcal D|_V\longrightarrow N_{V/G}\bigr),
\qquad H_1(K(F_0,\ldots,F_n))\simeq Q_p\simeq\mathbf C. \tag{1.1}
\]

The signed maximal minors of the logarithmic Jacobian give an algebraic
presentation of `Q` over the number field of definition of `V`.

## 2. Useful singularity-theoretic operations

There are three relevant operations.

1. The Fitting ideal of the logarithmic Jacobian stratifies the locus where
   the rank-one cokernel ceases to be a line.  At a generic minimal point
   this locus is absent; otherwise Frobenius gives a positive-dimensional
   exponential leaf in `V`.
2. Cotangent complexes and determinant lines carry (1.1) through singular
   auxiliary models without replacing the original locus by an unrelated
   `A_1` singularity.
3. After the nonexact Hermite/Macaulay window functor, Fitting lengths,
   polar cycles, and relative exit homology measure whether the excess line
   is killed at a boundary.  This is the legitimate place for vanishing
   cycles and determinantal singularity theory.

Multiplicity-cycle methods for polynomial or Pfaffian foliations can also
bound the order of contact of the equations with logarithmic leaves; see
<https://arxiv.org/abs/1407.1183> and
<https://arxiv.org/abs/1501.03247>.  Such bounds can control exceptional
contact loci and the degrees of logarithmic jet ideals.

## 3. The proposed transport theorem

The singularity-theoretic target can now be stated without referring to a
large Milnor number.

> **EXCESS-LINE TRANSPORT.**  For every truncation order `L`, construct a
> comparison from the algebraic cokernel line `Q` to the relative exit
> homology of the full Hermite circuit.  Prove that the cofactor generator
> maps to a primitive nonzero class, compatibly under `L -> L+1`, and that
> failure can occur only on the determinantal/polar exceptional locus.

This would establish the geometric and homological survival needed by the
interpolation-determinant route.

## 4. Remaining arithmetic obstruction

Even a complete proof of EXCESS-LINE TRANSPORT does not finish Schanuel.
Although the cofactor section is defined over a number field, its value at
the transcendental point `p` need not be algebraic.  A separate theorem must
produce a trace, norm, or algebraic specialization of the transported class
with both controlled height and a nonzero archimedean estimate.  Neither
Milnor fibres nor Fitting ideals supply this product-formula input.

There is a precise reason that an ordinary trace does not solve this.  If
`K` is the field of definition and `dim V=d>0`, then `K(V)/K` is
transcendental, so it has no finite field trace to `K`.  After a Noether
normalization

\[
             K(t_1,\ldots,t_d)\subset K(V),             \tag{4.1}
\]

the extension is finite and one may take a trace or norm, but the result is
still a rational function in `K(t_1,...,t_d)`, not an element of `K`.
Specializing the `t_i` to algebraic values produces a closed algebraic point
of a fibre; it is unrelated to evaluation at the original generic complex
point `p` unless one supplies an additional interpolation/approximation
theorem.  Extracting a nonzero coefficient of the norm does give an
algebraic number, but no archimedean smallness estimate for that coefficient
follows from the value at `p`.

Thus singularity theory is useful and structurally central, but its precise
role is to preserve and localize the unique excess class.  The present main
bottleneck remains arithmetic specialization of that class, followed by
uniform interpolation nonvanishing.
