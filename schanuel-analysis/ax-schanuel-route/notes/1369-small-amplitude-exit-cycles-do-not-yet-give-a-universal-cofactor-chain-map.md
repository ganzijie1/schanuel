# Small amplitude exit cycles do not yet give a universal cofactor chain map

## 1. The chain-map question

In the clean defect-one model of Notes 1366--1367, the Koszul complex of
the restricted equations is locally equivalent to

\[
 K(z_1,\ldots,z_n)\otimes K(0).
\]

After passing to the residue field and contracting the regular Koszul
factor, its derived excess summand is the one-term complex

\[
                         \ell_D[1],                       \tag{1}
\]

where `ell_D` is the `D`-Jacobian cofactor line.  This line is intrinsic up
to the usual determinant orientation and nonzero scalar.

For the special amplitude model of Note 1362, use the relative exit complex

\[
 C_2=\ker(I,E)\longrightarrow C_1\xrightarrow{E}
 \operatorname {im}E.                                  \tag{2}
\]

A chain map from (1) to (2) is exactly a choice of

\[
 c\in\ker E.                                            \tag{3}
\]

It is nonzero on homology precisely when `I(c) != 0`, because two choices
represent the same exit class exactly when their difference belongs to
`ker(I,E)`.  Thus the exact question is not whether the two vector spaces
have comparable dimensions, but whether the cofactor construction itself
selects a functorial class `[c] in H_exit`.

## 2. Exact lifts in the small amplitude model

For `L=1,2`, Note 1362 proves that

\[
 \iota:H_{\rm exit}\longrightarrow\ker A,qquad[c]\mapsto I(c) \tag{4}
\]

is an isomorphism.  We computed `ker A` over `Q`, split it under the exact
reflection

\[
 (i,j,a,b)\longmapsto(j,i,b,a),                          \tag{5}
\]

and solved `I(c)=k` for every reflection eigenvector `k`.  The result is

\[
\begin{array}{c|ccc}
L&\dim H_{\rm exit}&\dim H^+_{\rm exit}&\dim H^-_{\rm exit}\\ \hline
1&2&0&2\\
2&1&0&1.
\end{array}                                             \tag{6}
\]

Every displayed odd class has an exact rational chain lift satisfying
`E(c)=0`; it is non-boundary because `I(c)` is nonzero.  Hence:

* at `L=1`, there is a projective line of possible nonzero maps
  `ell_D[1] -> H_exit`; even reflection parity does not select one;
* at `L=2`, a nonzero map exists and is unique up to scalar **after** the
  amplitude presentation, window, reflection character, and identification
  of the source ground field have been chosen.

The `L=2` result is a genuine chain-level compatibility, not just a rank
comparison.  It is nevertheless obtained by solving the amplitude linear
system `I(c)=k`; the cofactor formula itself does not produce the solution.

## 3. A decisive limitation of the singularity interpretation

The clean derived excess has rank one in every arity.  The `L=1` amplitude
exit homology has rank two.  Therefore

\[
                 H_{\rm exit}\not\simeq\ell_D            \tag{7}
\]

even in the first exact window.  One may interpret (7) as one excess line
tensored with a two-dimensional boundary-multiplicity space, but that
multiplicity is supplied by the Ferrers window and is not an invariant of
the clean singularity.

Consequently the current evidence supports only the following restricted
statement:

> In the chosen rational amplitude circuit model, the contracted clean
> excess generator admits nonzero lifts to relative exit cycles; at `L=2`
> the target happens to be a line.

It does **not** support the stronger statement that the A1 window
functorially transports the universal derived excess class.  In particular,
singularity theory alone does not determine which of the two `L=1` odd
classes should receive the cofactor line.

## 4. What a universal transport theorem would require

For an arbitrary minimal algebraic locus `V`, the cofactor line belongs to
the determinant of the conormal-to-exponential-distribution map.  The exit
complex additionally depends on:

1. an amplitude/A1 circuit presentation;
2. the logarithmic jet coordinate and box size `B`;
3. the selected two-parity Ferrers observation;
4. a contraction from the full Koszul complex to its excess summand.

No natural transformation from the cotangent-complex construction to this
windowed circuit complex has been defined.  Such a transformation would
have to commute with changes of local equations, base change, and window
enlargement, and send the symbolic cofactor vector to a compatible primitive
exit cycle.  Its nonvanishing would then be the arithmetic amplification
theorem sought in Note 1367.

Until those compatibilities are supplied, the `L=2` map is a special-model
existence result and the `L=1` ambiguity is a concrete obstruction to
calling it universal.

## 5. Verification

Run

```text
python tools/check-cofactor-to-exit-chain-map.py --max-L 2
```

The checker constructs `A` and `I` over `Q`, computes the reflection
eigenspaces of `ker A`, and uses exact RREF to construct a rational lift
`c` with `I(c)=k` for every basis vector (the lift supports are also
reported).  Equation `AI+E=0` then gives `E(c)=0`.
The checker establishes the special-model lifts in (6); it does not claim a
functorial map for a general algebraic locus.
