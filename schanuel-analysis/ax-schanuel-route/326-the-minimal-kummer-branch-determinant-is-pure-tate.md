# The minimal Kummer branch determinant is pure Tate

## Status

- `CALCULATION` evaluates the smallest branch-covariant determinant that
  contains the tensor entry \(XY\).
- `BARRIER` shows that its entire determinant is universal Tate content;
  after normalization the residual is a unit.
- `TARGET` identifies the extra cross-object coupling needed for a
  nontrivial tensor-period residual.

## 1. The filtered tensor vector

Put

\[
t=2\pi i
\]

and let \(X,Y\) be two Kummer logarithms.  The smallest weight-two vector
closed under independent branch changes is

\[
W(X,Y)=(t^2,tX,tY,XY).
\tag{1.1}
\]

For \((m,n)\in\mathbb Z^2\), write

\[
W_{m,n}=W(X+mt,Y+nt).
\]

Then

\[
W_{m,n}=
\left(
t^2,
tX+mt^2,
tY+nt^2,
XY+ntX+mtY+mnt^2
\right).
\tag{1.2}
\]

Thus the branch group acts through integral unipotent matrices on the four
filtered entries.  This is the minimal concrete realization of the target
proposed in note 325.

## 2. The branch rectangle

Choose two distinct integers \(m_0,m_1\) and two distinct integers
\(n_0,n_1\).  Form the four-by-four matrix

\[
M=
\begin{pmatrix}
W_{m_0,n_0}\\
W_{m_1,n_0}\\
W_{m_0,n_1}\\
W_{m_1,n_1}
\end{pmatrix}.
\tag{2.1}
\]

Set

\[
\Delta m=m_1-m_0,\qquad \Delta n=n_1-n_0.
\]

Replace the rows by the base row, the two first differences, and the mixed
second difference:

\[
\begin{aligned}
R_{00}'&=R_{00},\\
R_{10}'&=R_{10}-R_{00},\\
R_{01}'&=R_{01}-R_{00},\\
R_{11}'&=R_{11}-R_{10}-R_{01}+R_{00}.
\end{aligned}
\tag{2.2}
\]

The row transformation has determinant one.  Formula (1.2) gives

\[
\begin{pmatrix}
t^2&*&*&*\\
0&\Delta m\,t^2&0&*\\
0&0&\Delta n\,t^2&*\\
0&0&0&\Delta m\Delta n\,t^2
\end{pmatrix}.
\tag{2.3}
\]

Therefore

\[
\boxed{
\det M=(\Delta m)^2(\Delta n)^2t^8.
}
\tag{2.4}
\]

In particular, for the unit rectangle \((m,n)\in\{0,1\}^2\),

\[
\det M=(2\pi i)^8.
\tag{2.5}
\]

## 3. No logarithmic residual remains

The determinant (2.4) is independent of \(X,Y\), and hence independent of
the candidate algebraic tensor value \(XY\).  Dividing by the forced Tate
factor and the two discrete Vandermonde factors gives

\[
\frac{\det M}
{(\Delta m)^2(\Delta n)^2(2\pi i)^8}=1.
\tag{3.1}
\]

**THEOREM.**  The minimal filtered determinant that is invariant under a
two-dimensional rectangle of Kummer branch changes has unit residual after
universal branch and Tate content is removed.

This is the tensor-period analogue of notes 319--321:

- the branch differences play the role of scalar Vandermonde factors;
- the weight filtration supplies the triangular confluent matrix;
- the top determinant records only the universal collision content;
- the proposed geometric/arithmetic residual is a unit.

The calculation is exact, not asymptotic.  No choice of \(X,Y\), and in
particular no hypothesis \(XY\in\overline{\mathbb Q}\), changes it.

## 4. Representation-theoretic explanation

The four entries in (1.1) are the tensor product of the two rank-two
unipotent Kummer representations

\[
(t,X)\otimes(t,Y).
\]

Taking the two branch values in each factor forms the tensor product of two
two-by-two determinants.  Each factor contributes

\[
\det
\begin{pmatrix}
t&X+m_0t\\
t&X+m_1t
\end{pmatrix}
=(m_1-m_0)t^2
\]

and similarly for \(Y\).  The determinant of a Kronecker product squares
the two factor determinants, yielding exactly (2.4).  Hence the pure Tate
answer is forced by decomposability of the branch rectangle; it is not an
accident of the row calculation.

## 5. Consequence for possible determinants

**BARRIER.**  Repeating branches of one fixed pair of Kummer extensions
cannot detect an algebraic relation between their logarithms.  The full
exterior determinant factors into the determinants of the two separate
rank-two extensions and contains no mixed residual.

To retain \(XY\), the rows cannot be generated solely by the product of
independent branch orbits.  Some non-product coupling must link distinct
Kummer objects, arithmetic places, or differential operators before the
top exterior power is taken.

**TARGET (nondecomposable filtered packet).**  Construct a packet of
Kummer tensor periods satisfying all of:

1. branch changes still act by determinant-one integral operations;
2. the packet is not a Cartesian product of two rank-two branch packets;
3. after removing the forced Tate and Vandermonde factors, its determinant
   has a residual factor depending nontrivially on \(XY\);
4. algebraicity of \(XY\) makes that residual algebraic or small at enough
   coefficient-field embeddings to activate a norm argument.

Possible sources of nondecomposability are a common algebraic curve of
Kummer parameters, a Gauss--Manin connection coupling the two extensions,
or an auxiliary interpolation operator mixing the two logarithmic
directions.  Merely taking more branches of the fixed pair cannot work.

## Bottom line

The first branch-covariant determinant exists and is exactly computable,
but it is exhausted by universal Tate content.  A useful determinant must
break the external tensor-product structure before taking its top wedge.
This is now the precise low-rank design constraint for any period proof of
the irrationality of \((\log2)(\log3)\).
