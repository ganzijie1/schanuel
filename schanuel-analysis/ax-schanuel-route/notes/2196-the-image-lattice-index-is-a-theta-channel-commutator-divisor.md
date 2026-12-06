# Note 2196. The image-lattice index is a theta-channel commutator divisor

## 1. Primitive theta pairs

Let \(K\ge m\), let \(\gcd(p,Q)=1\), and retain Note 2174's cleared
theta map

\[
 R_K=\operatorname{diag}_{1\le j\le K}(Q\ \ p)
 :\mathbf Z^{2K}\longrightarrow\mathbf Z^K.          \tag{1.1}
\]

Write an additional beta/Cayley row map in the same paired columns as

\[
 A_H=(H_0\mid H_1),\qquad H_0,H_1\in M_{m,K}(\mathbf Z), \tag{1.2}
\]

where the notation means that column \(j\) of \(H_0\) and column \(j\)
of \(H_1\) occupy the two coordinates paired by the \(j\)-th theta row.

## 2. Exact kernel image

The saturated kernel of \(R_K\) is generated independently in each pair
by \((-p,Q)^t\).  Hence

\[
 \boxed{
 A_H(\ker R_K)=(QH_1-pH_0)\mathbf Z^K.}              \tag{2.1}
\]

Put

\[
 D_{\theta,H}=QH_1-pH_0.                              \tag{2.2}
\]

If this matrix has row rank \(m\), its image-lattice index is therefore

\[
 \boxed{
 J=[\mathbf Z^m:A_H(\ker R_K)]
   =\Delta_m(D_{\theta,H}),}                          \tag{2.3}
\]

the gcd of the maximal minors of one explicit \(m\times K\) matrix.

## 3. Determinantal-divisor proof

Choose Bezout integers \(a,b\) with \(aQ+bp=1\).  In every theta pair,
the unimodular column matrix with columns \((a,b)^t,(-p,Q)^t\) sends
\((Q,p)\) to \((1,0)\).  After this column operation and integral lower
row elimination, the combined matrix becomes

\[
 \begin{pmatrix}
 I_K&0\\0&D_{\theta,H}
 \end{pmatrix}.                                      \tag{3.1}
\]

Every nonzero maximal minor must use all \(K\) identity columns and an
\(m\)-minor of \(D_{\theta,H}\).  Consequently

\[
 \boxed{
 \Delta_{K+m}\binom{R_K}{A_H}
 =\Delta_m(D_{\theta,H}),}                            \tag{3.2}
\]

which agrees with Note 2187 because \(\Delta_K(R_K)=1\).

## 4. Consequences

The formerly abstract common-completion gate is now a concrete design
problem.

1. A square choice \(K=m\) usually gives
   \(J=|\det D_{\theta,H}|\), which can be exponentially too large.
2. Redundant beta/Cayley columns \(K>m\) are arithmetically useful:
   different maximal minors can have gcd one even when every individual
   determinant is large.
3. A separable attachment makes \(D_{\theta,H}\) a scalar multiple of a
   single block and reproduces the no-go of Note 2176.  The needed
   coupling is exactly the nonseparable discrete commutator
   \(QH_1-pH_0\).

The sharp target replacing the opaque quotient of Note 2187 is

\[
 \limsup_{m\to\infty}
 \frac{\log\Delta_m(QH_1-pH_0)}{m^2}
 <\ell\bigl(2\log(1+\sqrt2)-3/2\bigr).                \tag{4.1}
\]

The next computation must use the actual adjacent Cayley/beta columns,
not arbitrary matrices, and retain enough redundant columns to evaluate
the gcd prime by prime.

Run

```text
python tools/check-note2196-theta-kernel-commutator-divisor.py
```

The checker verifies (2.1)--(3.2) on exact integral models.
