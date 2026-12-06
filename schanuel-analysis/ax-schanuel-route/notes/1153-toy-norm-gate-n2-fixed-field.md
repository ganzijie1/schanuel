# A runnable `n=2` fixed-field interpolation certificate

This note instantiates the arithmetic gate of Note 1152 in a toy system.  It
is deliberately finite and does not claim an Ax--Schanuel consequence.

## 1. Fixed field and determinant

Take

\[
 K=\mathbf Q(\sqrt2),\qquad \mathcal O_K=\mathbf Z[\sqrt2],
\]

with embeddings `sigma_+` and `sigma_-` sending `sqrt(2)` to `+sqrt(2)` and
`-sqrt(2)`.  Use the two interpolation rows

\[
 A=\begin{pmatrix}1&\alpha\\1&\beta\end{pmatrix},
 \qquad
 \alpha={\sqrt2\over2},\quad
 \beta=1+{\sqrt2\over3}.
\]

Then

\[
 \Delta=\det A=1-\frac{\sqrt2}{6},
 \qquad D=6,
 \qquad I=D^2\Delta=36-6\sqrt2\in\mathcal O_K.
\]

The two conjugates are

\[
 \sigma_+(I)=36-6\sqrt2,\qquad
 \sigma_-(I)=36+6\sqrt2,
\]

and therefore

\[
 N_{K/\mathbf Q}(I)=36^2-2\cdot6^2=1224.
\]

The norm inequality is visible without approximation:
`|N(I)|=1224>=1`.  The determinant itself has conjugate product
`|N(Delta)|=1224/6^4=17/18`.

## 2. Exact contradiction threshold

For this `2x2` example, the denominator exponent is `M=2`; the norm gate
would contradict a vanishing assumption if the analytic estimates supplied

\[
 |\sigma_+(\Delta)|\,|\sigma_-(\Delta)|<6^{-4}=1/1296.
\]

The toy determinant does not satisfy this strict bound (`17/18` is much
larger), which is exactly the point: integrality alone is not enough; the
conjugate product saving must be proved quantitatively.

## 3. General denominator bookkeeping for a finite packet

Suppose an `m x m` interpolation matrix has entries

\[
 a_{ij}=b_{ij}/D^e,\qquad b_{ij}\in\mathcal O_K,
\]

with one fixed field `K` and one fixed integer `D`.  Then every Leibniz term
has denominator `D^{em}`, so

\[
 I=D^{em}\det(a_{ij})\in\mathcal O_K,
 \qquad M=em.
\]

For nonuniform exponents `e_{ij}`, a safe uniform choice is

\[
 M=\max_{\pi\in S_m}\sum_i e_{i,\pi(i)}
 \le m\max_{i,j}e_{ij}.
\]

If `K` has degree `d`, the exact target estimate is

\[
 \prod_{\sigma:K\hookrightarrow\mathbf C}
 |\sigma(\Delta)|<D^{-dM}.
\]

Any estimate at only one embedding, or an `O(1)` estimate with no strict
`D^{-dM}` saving, is insufficient.

## 4. Executable check

Run

```text
python tools/check-n2-fixed-field-norm-gate.py
```

The checker uses exact pairs `(a,b)` for `a+b*sqrt(2)`, computes the two
embeddings, the cleared integral determinant, its norm, and the exact gap to
the contradiction threshold.
