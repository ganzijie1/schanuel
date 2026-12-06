# Note 1825. General Siegel avoidance reaches the last minimum, not the short kernel

## 1. Question and answer

Note 1823 isolates the mixed Hermite kernel

\[
 W=\ker[J_H\ J_B]\subset\mathbf Q^n
\]

and its forbidden subspace

\[
 V=W\cap\{B=0\}.
\]

Ordinary Bombieri--Vaaler can produce a very short nonzero point of \(W\),
but that point may lie in \(V\).  This note asks whether Fukshansky's
Siegel lemma with additional conditions supplies the missing
\(B\ne0\) vector with the \(o(T)\) logarithmic height required by
(7.2)--(7.3) of Note 1823.

The answer is no for the general theorem.  Over \(\mathbf Q\), its bound is
linear in the multiplicative subspace height \({\cal H}(W)\), rather than
\({\cal H}(W)^{1/\dim W}\).  For avoidance of a hyperplane this dependence
is explicitly stated to be sharp: the first vector outside the forbidden
space may occur only at the last successive minimum.

This does not rule out a special saving for the orbit--Hermite matrix.
It says precisely that such a saving must use its Smith content,
convolution structure, or projection lattice; it is not furnished by the
general additional-conditions theorem.

## 2. The two theorems have different exponents

Let \(W\subset K^n\) have dimension \(w_0\).  The Bombieri--Vaaler
subspace theorem gives a basis \(x_1,\ldots,x_{w_0}\) satisfying

\[
 \prod_{i=1}^{w_0}H(x_i)
 \le C_{K,n,w_0}{\cal H}(W).
\tag{2.1}
\]

In particular, without an avoidance condition, one obtains

\[
 H(x)\ll_{K,n}{\cal H}(W)^{1/w_0}.
\tag{2.2}
\]

Fukshansky's Theorem 1.2 is different.  If
\(V_1,\ldots,V_m\) have dimensions at most \(s<w_0\), then

\[
 H(x)\le
 {\cal C}_{K,n}(w_0,s){\cal H}(W)^d
 \left\{
 \left(\sum_{i=1}^m{\cal H}(V_i)^{-d}\right)^{
 1/((w_0-s)d)}
 +m^{1/((w_0-s)d+1)}
 \right\},
\tag{2.3}
\]

where \(d=[K:\mathbf Q]\).

For \(K=\mathbf Q\) and one forbidden subspace \(V\), put
\(k=w_0-s\).  Formula (2.3) becomes

\[
 H(x)\le
 {\cal C}_{\mathbf Q,n}(w_0,s){\cal H}(W)
 \left({\cal H}(V)^{-1/k}+1\right)
 \le2{\cal C}_{\mathbf Q,n}(w_0,s){\cal H}(W),
\tag{2.4}
\]

because subspace heights are at least one.  The constant in the paper is

\[
 {\cal C}_{\mathbf Q,n}(w_0,s)
 =2^{4w_0}
 \left(
 w_0^{w_0}
 {n\choose\lfloor n/2\rfloor}^{1/2}
 \right)^{1/k}.
\tag{2.5}
\]

Hence, in logarithmic height,

\[
 h(x)\le h(W)+
 O\left(
 w_0+{w_0\log w_0+n\over k}
 \right).
\tag{2.6}
\]

The essential loss is the coefficient one in front of \(h(W)\), compared
with \(1/w_0\) in (2.2).  A large height of the forbidden space does not
repair it, because of the \(+1\) in (2.4).

## 3. Application to the mixed Hermite kernel

Let

\[
 n=M_H+k,\qquad
 M_H=IJ,
\]

where \(k=w+1\) is the number of allowed coefficients of
\[
 B(Y)=Y^\mu\sum_{v=0}^{w}b_vY^v.
\]

Assume the \(T\) jet rows have full rank and the rational projection to
the \(B\)-coordinates is onto.  Then

\[
 \dim W=M_H+k-T,\qquad
 \dim V=M_H-T,\qquad
 \operatorname {codim}_W V=k.
\tag{3.1}
\]

Thus Fukshansky applies with

\[
 w_0=M_H+k-T,\qquad s=M_H-T.
\]

Let \(J=[J_H\ J_B]\) be a primitive integer row matrix and let
\(D_J\) be the gcd of its full-row minors.  The Bombieri--Vaaler invariant
identity gives

\[
 {\cal H}(W)
 ={ \sqrt{\det(JJ^{\mathsf T})}\over D_J}.
\tag{3.2}
\]

If every row has Euclidean norm at most
\(\exp(\lambda)\sqrt n\), Hadamard gives

\[
 h(W)\le
 T\left(\lambda+\tfrac12\log n\right)-\log D_J.
\tag{3.3}
\]

Substitution into (2.6) yields only

\[
 h(x)\le
 T\left(\lambda+\tfrac12\log n\right)-\log D_J
+O\left(
 M_H+{M_H\log(M_H+2)+n\over k}
 \right).
\tag{3.4}
\]

This is a cofactor/subspace-height scale.  It does not contain the
ordinary Siegel factor

\[
 {T\over n-T}
\]

which can make the first kernel vector very short when there are many
columns.

For the conditional window of Note 1823, one takes
\(M_H\asymp d_0^2\) and \(d_0\ll T<M_H\), and needs

\[
 h(x)=o(T)
\tag{3.5}
\]

with \(B\ne0\) and bounded width.  Neither (3.4) nor its dimension
constant is \(o(T)\).  When \(k\) is bounded, the explicit constant alone
has logarithm of order \(M_H\log M_H\); even ignoring that constant, the
\(h(W)\) term is not divided by \(\dim W\).

Taking \(k\) large reduces only the \(1/k\) part of the constant.  The
term \(4w_0\log2\) and the full \(h(W)\) remain, while the resultant width
becomes \(w=k-1\) and Note 1817 charges its square.  Fukshansky's theorem
therefore does not resolve the narrow-width/low-avoidance-height conflict.

## 4. Why the exponent cannot improve in general

For integers \(D\ge2\) and \(r\ge2\), use coordinates

\[
 (x_1,\ldots,x_{r-1},h,b)\in\mathbf Q^{r+1}
\]

and define

\[
 W_D=\{b=Dh\},\qquad
 V_D=\{h=b=0\}\subset W_D.
\tag{4.1}
\]

The primitive integer lattice in \(W_D\) has basis

\[
 e_1,\ldots,e_{r-1},\quad
 (0,\ldots,0,1,D).
\tag{4.2}
\]

In the sup norm its successive minima are

\[
 1,\ldots,1,D.
\tag{4.3}
\]

The first \(r-1\) basis vectors span \(V_D\).  Every primitive integral
point outside \(V_D\) has \(h\ne0\), hence

\[
 |b|=D|h|\ge D.
\]

The final vector in (4.2) attains height \(D\).  Moreover

\[
 {\cal H}(W_D)\asymp D,
\]

and the projection of \(W_D\cap\mathbf Z^{r+1}\) onto the \(b\)-coordinate
is \(D\mathbf Z\), of index \(D\).

Therefore

\[
 \min_{x\in W_D\setminus V_D}H(x)
\asymp{\cal H}(W_D).
\tag{4.4}
\]

This is simultaneously:

* the last-successive-minimum example described after Fukshansky's
  Theorem 1.2;
* a projection-index obstruction of exactly the type occurring for
  \(B\ne0\);
* a proof that no general theorem can replace the exponent one in (2.4)
  by the ordinary Siegel exponent \(1/\dim W\).

It does not show that the special Hermite projection index is large.
That remains the structural question.

## 5. What would still be enough

The general theorem being insufficient leaves three matrix-specific
possibilities:

1. prove that the projection lattice
   \[
   \Lambda_B=\{b\in\mathbf Z^k:J_Bb\in J_H\mathbf Z^{M_H}\}
   \]
   has subexponential index and admits lifts of height \(o(T)\);
2. prove that the large gcd \(D_J\) in (3.2) cancels all but \(o(T)\) of
   the determinant height, while retaining \(B\ne0\);
3. construct an explicit Smith/Popov lift whose last relevant successive
   minimum is \(o(T)\), rather than controlling only the first minimum.

Any of these uses information absent from a theorem about arbitrary
subspaces.  Fukshansky's sharpness statement is therefore a routing
result: the next proof obligation is a special orbit--Hermite quotient
theorem, not another application of general Siegel avoidance.

## 6. Finite checker

Run

    python tools/check-siegel-avoidance-last-minimum.py

The checker verifies the Gram determinant, projection index, and last
successive minimum of (4.1)--(4.4), and compares the ordinary
Bombieri--Vaaler exponent with the additional-conditions exponent in a
sample mixed scaling.  These exact finite examples illustrate sharpness;
they do not prove that the Hermite matrix realizes the bad lattice.

## Primary references

* L. Fukshansky,
  [Siegel's lemma with additional conditions](https://arxiv.org/abs/math/0409375),
  Theorem 1.2 and the sharpness paragraph immediately following it;
  published in *Journal of Number Theory* **120** (2006), 13--25.
* E. Bombieri and J. D. Vaaler,
  [On Siegel's lemma](https://doi.org/10.1007/BF01393823),
  *Inventiones Mathematicae* **73** (1983), 11--32.
