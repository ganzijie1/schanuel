# The degenerate three-layer Smith denominator is uniformly linear

## 1. Result

Keep the degenerate functions from Note 1863,

\[
 g=1-e^{-V},\qquad b^g_{i,j}={g^i\over i!}{V^j\over j!}
 \quad(0\le i\le2,\ 0\le j<D),
\]

and let \(K_D^g\) be their first \(3D\) ordinary jets.  If
\(s_D\) denotes the largest two-adic Smith exponent of \(K_D^g\), then

\[
 \boxed{s_D\le 2D-1.}                                      \tag{1.1}
\]

This is an all-order theorem, not finite evidence.  In particular the
primitive denominator of the degenerate three-layer system is \(O(D)\),
which is stronger than the \(O(D\log D)\) bound requested in Note 1860.

Exact computations continue to give

\[
 s_D=D-1+v_2((D-1)!),                                    \tag{1.2}
\]

but (1.2) is not needed for (1.1) and is not proved here.

The theorem does **not** yet transfer to the actual system
\(f=(e^{2g}-1)/2\).  The obstruction is exactly the one isolated in Note
1863: higher powers of \(g\) leave the three-layer rectangle, so the
change from \((1,g,g^2/2)\) to \((1,f,f^2/2)\) is not a square integral
column operation on this finite matrix.

## 2. The exponential comparison matrix

For \(a\in\{0,-1,-2\}\) and \(0\le j<D\), put

\[
 E_{a,j}=e^{aV}{V^j\over j!}.
\]

Let \(W_D\) be the first \(3D\) jets of these columns.  Its entries are

\[
 (W_D)_{n,(a,j)}={n\choose j}a^{n-j}.                     \tag{2.1}
\]

For every fixed \(j\),

\[
 E_{0,j},\qquad E_{0,j}-E_{-1,j},\qquad
 {E_{0,j}-2E_{-1,j}+E_{-2,j}\over2}                       \tag{2.2}
\]

are respectively the columns \(b^g_{0,j},b^g_{1,j},b^g_{2,j}\).  Thus

\[
 K_D^g=W_D C_D,                                           \tag{2.3}
\]

with one copy, for each \(j\), of

\[
 C=\begin{pmatrix}1&1&1/2\\0&-1&-1\\0&0&1/2\end{pmatrix},
 \qquad
 C^{-1}=\begin{pmatrix}1&1&1\\0&-1&-2\\0&0&2\end{pmatrix}. \tag{2.4}
\]

The important point is that \(C_D^{-1}\) is integral.  Therefore an
upper bound for the two-primary denominator of \(W_D^{-1}\) is also an
upper bound for that of \((K_D^g)^{-1}\).

## 3. Integral Hermite interpolation

Transpose (2.1).  The map \(W_D^t\) sends a polynomial
\(P\in\mathbf Z[X]_{<3D}\) to all divided derivatives

\[
 {P^{(j)}(a)\over j!},\qquad a=0,-1,-2,\quad 0\le j<D.     \tag{3.1}
\]

We construct its inverse and track only powers of two.  For a fixed node
\(a\), set

\[
 Q_a(X)=\prod_{b\ne a}(X-b)^D.
\]

Let \(R_{a,m}\) be the Taylor polynomial through degree \(m\), in
\(X-a\), of \(Q_a(X)^{-1}\).  The standard Hermite cardinal polynomial
for the datum \((a,j)\) is

\[
 H_{a,j}(X)=(X-a)^jQ_a(X)R_{a,D-1-j}(X).                  \tag{3.2}
\]

Indeed,

\[
 Q_aR_{a,D-1-j}\equiv1\pmod{(X-a)^{D-j}},                 \tag{3.3}
\]

so at \(a\) the only nonzero divided derivative below order \(D\) is
the \(j\)-th one, equal to one.  At either other node, \(Q_a\) is
divisible by the \(D\)-th power of its maximal ideal.  Hence the
\(H_{a,j}\) are precisely the columns of \(W_D^{-t}\).

At the middle node \(a=-1\), the two factors of \(Q_a\), expanded in
\(T=X+1\), are \((-1+T)^D\) and \((1+T)^D\).  Their inverse power
series have integral coefficients.  Thus every \(H_{-1,j}\) is integral.

At \(a=0\),

\[
 Q_0(X)^{-1}=(1+X)^{-D}(2+X)^{-D}
 =2^{-D}(1+X)^{-D}(1+X/2)^{-D}.                           \tag{3.4}
\]

The coefficient of \(X^m\) in the second inverse factor has denominator
dividing \(2^m\), while the first inverse factor has integral
coefficients.  Therefore the coefficient through degree \(m\) in (3.4)
has denominator dividing \(2^{D+m}\).  Since
\(m\le D-1-j\), all coefficients of \(H_{0,j}\) have denominator
dividing

\[
 2^{2D-1-j}\mid2^{2D-1}.                                 \tag{3.5}
\]

The node \(a=-2\) is symmetric.  Consequently

\[
 2^{2D-1}W_D^{-1}\in M_{3D}(\mathbf Z).                   \tag{3.6}
\]

Combining (2.3), (2.4), and (3.6) gives

\[
 2^{2D-1}(K_D^g)^{-1}=C_D^{-1}\bigl(2^{2D-1}W_D^{-1}\bigr)
 \in M_{3D}(\mathbf Z).                                  \tag{3.7}
\]

For a nonsingular integral matrix, the largest two-adic Smith exponent is
the least exponent clearing the two-primary denominators of its inverse.
Equation (3.7) proves (1.1).

## 4. What this changes, and what remains

Note 1863 already proves
\(v_2(\det K_D^g)=D(D-1)\).  The new point is that this total quadratic
index is spread across many invariant factors: no primitive solve in the
degenerate system pays more than a linear two-adic denominator.  Thus the
full adjugate cost in Note 1860 is genuinely artificial in this model.

For the actual \(f\)-matrix, the desired conclusion would follow from an
integral comparison whose inverse has \(2^{O(D\log D)}\) denominator.
Coefficientwise filtered bounds do not provide such a comparison (Note
1863, Section 3).  One still needs an exact packet identity using

\[
 \left[{g^r\over r!}\right]{f^2\over2}
 =2^{r-2}(2^{r-1}-1),
\]

or a direct Hermite interpolation model for the actual three-layer
columns.  Hence this note closes the degenerate Smith gate, but does not
claim that the conditional construction of Note 1860 is unconditional.

## 5. Reproducibility

Run

```text
python tools/check-note1867-degenerate-smith-bound.py
```

The checker verifies the factorization, the cardinal Hermite inverse,
the uniform denominator bound, and the finite exact Smith formula through
the stated audit range.  The finite formula is checked only as evidence;
the theorem used above is (3.7).
