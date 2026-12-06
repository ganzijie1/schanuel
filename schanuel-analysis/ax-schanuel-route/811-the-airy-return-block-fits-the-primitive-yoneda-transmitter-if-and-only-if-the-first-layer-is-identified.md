# The Airy return block fits the primitive Yoneda transmitter iff the first layer is identified

## Status

- **THEOREM:** over a DVR, a primitive upper-right entry turns a transverse
  pair of quotient modules `O/(varpi^a)` and `O/(mu)` into one cyclic
  quotient `O/(varpi^a mu)`.
- **THEOREM:** the Airy two-level return block supplies the required
  primitive upper-right entry after one fixed local rescaling, provided its
  first Smith layer is identified with the pre-existing theta/circuit
  quotient.
- **REDUCTION:** the exact missing global statement is now an equivalence of
  filtered quotient modules, not merely nonvanishing of an Airy determinant.
- **OPEN:** construct that filtered identification over the common
  framed-period base and prove compatibility at all places.

## 1. The local Yoneda block

Let `O` be a DVR with uniformizer `varpi`, and let `mu` be the selected
circuit residual parameter in a regular two-parameter local ring.  For an
integer `a>=1` and a coefficient `c`, consider

\[
 Q_{a,c}=\begin{pmatrix}\varpi^a&c\\0&\mu\end{pmatrix}.       \tag{1.1}
\]

If `c` is a unit modulo `(varpi,mu)`, elementary row and column operations
give

\[
 Q_{a,c}\sim\operatorname{diag}(1,\varpi^a\mu).              \tag{1.2}
\]

Indeed, after multiplying the first row by `c^{-1}`, subtracting suitable
multiples of the second row and first column clears the off-diagonal unit;
the remaining determinant is `varpi^a mu`.  Thus

\[
 \operatorname{Fitt}_0\operatorname{coker}(Q_{a,c})
   =(\varpi^a\mu),
 \qquad
 \operatorname{Fitt}_1\operatorname{coker}(Q_{a,c})=O.       \tag{1.3}
\]

The split block `diag(varpi^a,mu)` has the same zeroth Fitting ideal but
has first Fitting ideal `(varpi^a,mu)`.  The upper-right unit is exactly the
primitive Yoneda class of

\[
 0\to O/(\mu)\to O/(\varpi^a\mu)\to O/(\varpi^a)\to0.       \tag{1.4}
\]

## 2. Airy input after fixed local normalization

At the good fibre of Notes 806--809, the two consecutive framed return rows
form

\[
 K_N=K_0F_0^N,qquad K_0\in GL_2(K).                         \tag{2.1}
\]

The cyclicity condition makes `K_0` invertible.  Clearing its fixed
denominator and then applying the unimodular horizontal jet gauge of Note
808 gives an integral primitive first row and a second row whose elementary
divisors are

\[
 \varpi^{a_N},\qquad \varpi^{b_N},qquad
 a_N=N\lambda_1+O(1),\quad b_N=N\lambda_2+O(1).             \tag{2.2}
\]

For the ordinary cubic fibre, `lambda_1=1/3` and `lambda_2=2/3`.

The Airy block can therefore supply a primitive coefficient `c` in (1.1),
but only after a choice of which existing quotient is to be called
`O/(varpi^a)`.  The block itself does not decide whether that quotient is the
theta Bockstein module, the old circuit module, or an auxiliary Airy module.

## 3. Exact comparison criterion

Let `J_theta` be the first saturated theta/circuit quotient on the global
Hermite complex, and let `P_exp=O/(mu_exp)` be the framed exponential
residual quotient.  A local comparison map is called **Yoneda-compatible** if
there are isomorphisms of filtered modules

\[
 J_{\rm theta}\simeq O/(\varpi^a),
 \qquad
 P_{\rm exp}\simeq O/(\mu_{\rm exp}),                     \tag{3.1}
\]

and the Airy return map induces a class

\[
 [c]\in
 \operatorname{Ext}^1_O(P_{\rm exp},J_{\rm theta})
 \simeq O/(\varpi^a,\mu_{\rm exp})                       \tag{3.2}
\]

which is a unit.

### Proposition 3.1 -- exact iff criterion

The following are equivalent:

1. the localized Airy/Hermite comparison retains a primitive same-line
   transmission with elementary divisor `varpi^a mu_exp`;
2. the comparison is Yoneda-compatible in the sense of (3.1)--(3.2); and
3. after fixed unimodular gauges its bordered presentation contains (1.1)
   with `c` primitive modulo `(varpi,mu_exp)`.

### Proof

`(2) => (3)` is the standard two-term presentation of the extension (1.4).
`(3) => (1)` follows from the reduction (1.2).  For `(1) => (2)`, the
cyclic quotient and its two principal filtrations recover the submodule and
quotient uniquely up to units; the off-diagonal class is the resulting
generator of (3.2).  This is the DVR classification of finite-length
modules together with the extension presentation. QED.

## 4. What the current Airy work proves

The preceding notes prove the following local half of Proposition 3.1:

- `K_0` is invertible at a selected good fibre;
- its first row can be made primitive after one fixed rescaling;
- the two positive Airy slopes are separated and survive all finite Hasse
  orders; and
- the complex and finite-place phases have the same marked residual
  parameter after the fixed `x=-pi a` change.

Consequently, if the first Airy elementary divisor is supplied with an
identification `J_theta`, the Airy return row is a valid candidate for the
primitive class (3.2).

## 5. The exact unresolved map

What is **not** proved is the filtered isomorphism in (3.1), especially the
first one.  It must be a map over one integral framed-period base, not a
pointwise identification at one prime.  It must satisfy:

1. its complex realization sends the second quotient to the coefficient
   `y exp(-x)-1`;
2. its finite realization sends the first quotient to the primitive theta
   Bockstein module; and
3. its transition maps in Hermite level preserve the Yoneda class rather
   than replace it by a split direct sum.

Without (1)--(3), inserting the Airy elementary divisor into a determinant
would merely multiply by a globally balanced scalar and would not prove
Schanuel.

## 6. Verdict

`PROVED`: the Airy return block is exactly the local shape required by the
primitive Yoneda transmitter once the first quotient is identified.

`PROVED`: the criterion is iff and is checkable by a bordered Smith/Fitting
calculation.

`OPEN`: the global theta-to-exponential filtered identification (3.1).
