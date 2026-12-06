# Note 1618. The only low-toric-rank exception is a single torsion character, and it still costs the sample count

## 1. Setting

Keep the algebraic-direction minimal-counterexample notation

\[
 a_i=\alpha_i\lambda,\qquad b_i=e^{a_i},
 \qquad z_i=e^{a_i/Q},\qquad z_i^Q=b_i,
\]

where the algebraic numbers \(\alpha_1,\ldots,\alpha_n\) are linearly
independent over \(\mathbf Q\).  The fixed-denominator orbit is

\[
 P_j=\left(\left(1+{j\over Q}\right)a,bz^j\right),
 \qquad j\geq0.                                      \tag{1.1}
\]

Note 1612 leaves open the case in which the cyclic torus orbit of \(z\)
has rank less than \(n\).  This note identifies that exception exactly and
computes its finite-block cost.

## 2. The torsion-character lattice has rank at most one

Define the saturated lattice

\[
 \Lambda_{\rm tor}(b)
 =\{m\in\mathbf Z^n:b^m\text{ is a root of unity}\}. \tag{2.1}
\]

Because \((z^m)^Q=b^m\), one has

\[
 z^m\text{ is a root of unity}
 \quad\Longleftrightarrow\quad
 b^m\text{ is a root of unity}.                       \tag{2.2}
\]

### Proposition 2.1

\[
                  \operatorname {rank}\Lambda_{\rm tor}(b)\leq1. \tag{2.3}
\]

### Proof

Suppose independent \(m,m'\) belong to (2.1).  Put
\(c=m\cdot\alpha\) and \(c'=m'\cdot\alpha\).  Rational independence of the
\(\alpha_i\) gives \(c,c'\ne0\).  Since

\[
 e^{c\lambda},e^{c'\lambda}\in\mu_\infty,
\]

there are nonzero \(r,r'\in\mathbf Q\) with

\[
 c\lambda=2\pi i r,\qquad c'\lambda=2\pi i r'.        \tag{2.4}
\]

Thus \(c/c'=r/r'\in\mathbf Q\), and

\[
 \left(m-{r\over r'}m'\right)\cdot\alpha=0.
\]

The independence of the \(\alpha_i\) makes \(m\) and \(m'\) rationally
proportional, a contradiction.  This proves (2.3).  Notice that this
torsion statement needs no Gelfond--Schneider input.  \(\square\)

Consequently the closure of (1.1) has exactly one of two dimensions:

\[
 \dim\operatorname {Zcl}_{\overline{\mathbf Q}}\{P_j:j\ge0\}
 =\begin{cases}
 n+1,&\Lambda_{\rm tor}(b)=0,\\
 n,&\operatorname {rank}\Lambda_{\rm tor}(b)=1.
 \end{cases}                                           \tag{2.5}
\]

Indeed the additive index contributes one dimension and the identity
component of the cyclic torus closure has dimension
\(n-\operatorname {rank}\Lambda_{\rm tor}(b)\).

## 3. Exact form of the rank-one exception

Assume \(\Lambda_{\rm tor}(b)=\mathbf Zm_0\) with \(m_0\) primitive, and
write

\[
 b^{m_0}=\zeta,\qquad \operatorname {ord}(\zeta)=s.    \tag{3.1}
\]

Then (2.4) says more concretely that

\[
 {\lambda\over2\pi i}\in\overline{\mathbf Q}^{\,*}.  \tag{3.2}
\]

After a unimodular change of torus coordinates, \(m_0\) is the first
character.  For the analytic root \(\eta=z^{m_0}\), the block (1.1)
satisfies

\[
                         Y_1=\zeta\eta^j.              \tag{3.3}
\]

Write the exact logarithmic relation in (2.4) as
\((m_0\cdot\alpha)\lambda=2\pi i u/s\), with
\(u\in\mathbf Z\) and \(\gcd(u,s)=1\); unlike \(\zeta\), this retains the
integer part of the chosen logarithm.  Choose \(Q\) coprime to \(u\).
Then \(\eta\) has order \(sQ\).  Hence the first \(N\le Q\) values in
(3.3) are distinct.

Together with the \(n-1\) linear equations cutting out the additive line
\(L_\alpha\), the equation

\[
             \prod_{j=0}^{N-1}(Y_1-\zeta\eta^j)=0      \tag{3.4}
\]

defines over \(\overline{\mathbf Q}\) an envelope of dimension \(n\),
degree \(O_{\alpha,m_0}(N)\), and logarithmic height
\(O_{\alpha,m_0}(N\log(sQ))\), containing the whole block.  Conversely,
every nonzero polynomial in the single character \(Y_1\) which vanishes on
these \(N\) points has degree at least \(N\).  Thus the linear sample-count
cost is sharp inside the character-only ansatz.

One may instead use \(Y_1^{sQ}-1\), but that has degree \(sQ\), which is
worse when \(N<Q\).

## 4. Comparison with the accumulating unisolvent block

For Note 1609's block,

\[
 N_R=\Theta_n(R^{n+1}),\qquad Q_R=O_{P,n}(R^{n+2}).    \tag{4.1}
\]

In the full-rank case, Note 1617 proves that the shared Newton support has
the genuine mixed-volume obstruction \((N_R-1)^n\).  In the only possible
rank-deficient case, (3.4) improves the envelope degree all the way to

\[
                         O(N_R)=O(R^{n+1}).             \tag{4.2}
\]

But Note 1605 forces only degree greater than \(R\).  Therefore even the
exceptional torsion character misses the required contradiction by the
factor \(R^n\).  It does not supply a hidden bounded-degree envelope.

This closes the toric-rank loophole in the shared-root strategy:

1. full rank pays the sharp \(N^n\) Newton mixed volume;
2. rank can drop by at most one;
3. that drop is exactly a torsion character and pays the sharp finite
   sample count \(N\);
4. neither cost is below the present interpolation lower bound.

The remaining bridge must therefore use arithmetic smallness or a new
anchor-compatible recurrence, not toric-rank compression alone.
