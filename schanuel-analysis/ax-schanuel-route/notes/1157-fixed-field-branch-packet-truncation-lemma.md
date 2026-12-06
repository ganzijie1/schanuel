# A conditional finite branch-packet truncation lemma over a fixed field

This note isolates the extra hypothesis needed to connect local
Khovanskii/simple-zero branches to the norm gate of Note 1152. It is
conditional: ordinary analytic inverse-function theory does not put branch
Taylor coefficients in a fixed number field.

## 1. Setup

Let `K` be a number field of degree `d`, `O_K` its integers, and let
`Phi=(Phi_1,...,Phi_m)` be analytic near a simple zero `c`, with invertible
Jacobian. Let `B` be a finite set of local inverse branches, stable under all
embeddings of `K`. For a branch `f_nu(z)` write

\[
 u_{nu,alpha}=[z^alpha]f_nu(z).
\]

Assume:

* **(F1) Fixed-field coefficients:** every `u_(nu,alpha)` belongs to `K`.
* **(F2) Uniform denominator recursion:** for fixed `D,e`, independent of
  `alpha,nu`, `D^{e|alpha|}u_(nu,alpha)` lies in `O_K`.
* **(F3) Galois-stable packet:** branches and selected functionals are
  permuted by every embedding `sigma:K->C`.
* **(F4) Conjugate analytic bound:** on every conjugate polydisc of radius
  `r`, `|sigma(f_nu(z))|<=C_sigma`, uniformly in `nu`.
* **(F5) Defect annihilation:** the hypothetical arithmetic defect makes the
  infinite interpolation functional vanish on every branch in `B`.

Conditions (F1)--(F3) are arithmetic input; they do not follow from the
complex inverse function theorem.

## 2. Finite truncation lemma

Let `I_T` be a square determinant formed from Taylor coefficients of total
order at most `T`, after multiplying a row of order `q` by `D^{eq}`. If
`M_T` is the largest denominator exponent of a Leibniz term, then the safe
bound is

\[
 M_T\le e\sum_{q\text{ selected}}q,
 \qquad D^{M_T}I_T\in\mathcal O_K.
\]

Under (F1)--(F3), this is an algebraic-integer statement in one fixed field.
Under (F4), Cauchy's estimate gives, for each embedding,

\[
 |\sigma(I_T-I_\infty)|
 \le D^{M_T}m!\left({C_\sigma\over r^{T+1}}\right)^m
 \sum_{q>T}N_qr^q,
\]

where `N_q` counts selected jet entries of order `q`. By (F5), the infinite
determinant is zero. If the displayed tail is strictly smaller than the
finite leading determinant in every embedding, then `I_T` is a nonzero
algebraic integer, and

\[
 \prod_{\sigma:K\hookrightarrow\mathbf C}|\sigma(I_T)|\ge1
\]

contradicts the product upper bound from the tail estimates.

The proof is just row-wise denominator clearing, the Leibniz expansion,
Galois-stable conjugation, and Cauchy's coefficient bound on each conjugate
polydisc.

## 3. Why this does not yet prove the bridge

For a generic simple-zero system, inverse-branch coefficients lie naturally
in the residue field `K(c,exp(c))`, not a preassigned `K`; (F1) fails.
The packet may grow with `T`, invalidating a fixed denominator law, and (F4)
must hold simultaneously for all conjugate embeddings. Thus the lemma is a
precise interface, not an unconditional arithmetic argument. The missing
Ax--Schanuel theorem is a packet construction satisfying (F1)--(F5) with a
strict conjugate-product saving as `T` grows.
