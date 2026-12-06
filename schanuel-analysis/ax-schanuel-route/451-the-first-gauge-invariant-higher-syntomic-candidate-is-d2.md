# The first gauge-invariant higher syntomic candidate is d2

## Status

`THEOREM` for the length-three gauge calculation and derived
classification.  `BARRIER` for producing the required class from the
symmetric second fundamental form alone.

## 1. General length-three object

For three rank-one Tate objects, write

\[
 F=M\sigma,
 \qquad
 M=\begin{pmatrix}
 \lambda_0&a&c\\0&\lambda_1&b\\0&0&\lambda_2
 \end{pmatrix},
\]

and

\[
 \nabla=d+A,
 \qquad
 A=\begin{pmatrix}
 0&\alpha&\gamma\\0&0&\beta\\0&0&0
 \end{pmatrix}.
\]

Flatness and Frobenius horizontality give

\[
 d\alpha=d\beta=0,
 \qquad d\gamma+\alpha\wedge\beta=0,
\]

\[
 da+\lambda_1\alpha=\lambda_0\sigma(\alpha),
 \qquad
 db+\lambda_2\beta=\lambda_1\sigma(\beta),
\]

and

\[
 dc+\alpha b+\lambda_2\gamma
 =\lambda_0\sigma(\gamma)+a\sigma(\beta).
\]

Under the unipotent gauge

\[
 G=\begin{pmatrix}1&x&z\\0&1&y\\0&0&1\end{pmatrix},
\]

one obtains

\[
 a'=a+\lambda_0\sigma x-\lambda_1x,
 \qquad
 b'=b+\lambda_1\sigma y-\lambda_2y,
\]

\[
 c'=c+\lambda_0\sigma z-\lambda_2z-bx+a\sigma y
      +\lambda_2xy-\lambda_1x\sigma y,
\]

and

\[
 \alpha'=\alpha+dx,
 \quad \beta'=\beta+dy,
 \quad
 \gamma'=\gamma+dz+\alpha y-x\beta-x,dy.
\]

Therefore \(c\), \(\gamma\), and elementary cross minors such as a
linear combination of \(ab\) and \(c\) are not intrinsic arithmetic
scalars.

## 2. Derived invariant

Let \(e_{01}\) and \(e_{12}\) be the adjacent syntomic
\(\operatorname{Ext}^1\) classes.  A length-three object exists only when
their Yoneda product is null in
\(\operatorname{Ext}^2(L_2,L_0)\); the pair \((c,\gamma)\) chooses a
null-homotopy.  Its choices form an \(\operatorname{Ext}^1(L_2,L_0)\)
torsor modulo the usual Massey indeterminacy.

Hence the first possible gauge-invariant cross divisor is the Fitting
ideal of the syntomic spectral-sequence differential

\[
 d_2:E_2^{2,q}\longrightarrow E_2^{0,q+1}.
\]

If source and target are free rank-one \(\mathcal O\)-modules and
\(d_2\) is multiplication by \(\mu\), then \((\mu)\), rather than any
chosen matrix entry, is invariant.  A useful higher extension would need

\[
 \mu\ne0,
 \qquad v_p(\mu)>0,
\]

after natural Tate normalization.

If the associated-graded cones are acyclic in the relevant degrees, block
triangular elimination reduces total torsion to the product of the graded
torsions.  If the spectral sequence degenerates before \(d_2\), there is
likewise no higher divisor.

## 3. Type mismatch with the circuit carrier

The intrinsic circuit form is

\[
 B=dc\cdot dh\in\operatorname{Sym}^2(T^*).
\]

The length-three connection obstruction is

\[
 \alpha\wedge\beta\in\Lambda^2(T^*).
\]

The natural map from the symmetric square to the alternating square is
zero.  Contracting \(B\) with a chosen vector field can produce a
one-form used in a representative \(\gamma\), but this depends on the
choice and does not define the Massey or \(d_2\) class.

On the present formal polydisc, below the Cartier boundary, the de Rham
complex has an integral contracting homotopy and its local cross
obstruction vanishes.  At the boundary, Note 447 restores the omitted
Frobenius pivot.  Thus \(Q\), its Rees derivatives, and \(B\) alone give
\(d_2=0\).

## 4. Refined cohomological target

`TARGET.` Supply an external but genuinely residual-coupled crystalline
extension-of-extensions for which:

1. two separated associated-graded positions retain rank-one integral
   cohomology;
2. the adjacent \(d_1\) maps vanish on those classes without splitting
   both extensions;
3. the resulting \(d_2=\mu\) is nonzero and p-divisible; and
4. \((\mu)\) remains nontrivial after every allowed integral filtered
   gauge and is coupled to the selected-sheet interpolation columns.

This is the minimal higher syntomic object not already excluded by the
ordinary Kummer, Cartier-box, and pure-Tate determinant calculations.  It
is not presently constructed.

