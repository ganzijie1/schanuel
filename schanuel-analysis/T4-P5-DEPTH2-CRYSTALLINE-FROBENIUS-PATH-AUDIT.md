# T4: explicit p=5 depth-two Frobenius path audit

## 0. Outcome

Fix

\[
X=P^1-\{0,1,infinity\},
\qquad z=1/3,
\qquad \phi(t)=t^5,
\]

and the covariant Frobenius convention used in the preceding T4 audits.
At word depth at most two, the crystalline/Coleman Frobenius on the path
torsor factors as

\[
F_{tors}=U_L\,\operatorname{diag}(1,5,5,25)\,U_R,
\qquad U_L,U_R\in GL_4(\mathbf Z_5).
\]

Both correction factors are computed below.  Consequently

\[
\boxed{\operatorname{SNF}_{\mathbf Z_5}(F_{tors})=(1,5,5,25).}
\]

The endpoint transport, the tangential KZ gauge, the ordered word lattice,
and the BCH lattice are kept separate.  The explicit conclusion is positive
at the good prime 5.  Independently, Chatzistamatiou's integral-path theorem
closes the same correction-path integrality question at every `p>=5`;
Section 6 checks its hypotheses and conventions.  The report does not settle
the bad-prime ordered lattice at 2 or 3 and does not prove Schanuel's
conjecture.

All displayed residues below are modulo

\[
5^{10}=9765625.
\]

## 1. Forms, lift, and tangential normalization

Use

\[
\omega_0=dt/t,
\qquad \omega_1=dt/(1-t),
\]

and the KZ connection

\[
A=e_0\omega_0+e_1\omega_1
\]

on its two-step nilpotent quotient.  Put

\[
c=[e_0,e_1].
\]

The chosen Frobenius lift satisfies

\[
\phi^*\omega_0=5\omega_0
\]

and

\[
\phi^*\omega_1=5\omega_1+d f_5(t),
\]

where

\[
f_5(t)=\log_5\left(\frac{(1-t)^5}{1-t^5}\right).
\]

Define the Coleman function

\[
h_5(t)=25Li_{2,5}(t)-Li_{2,5}(t^5).
\]

Its derivative is

\[
d h_5=-5f_5\,\omega_0.
\]

Let

\[
H(t)=\exp(f_5(t)e_1+h_5(t)c).
\]

Since the quotient is two-step nilpotent, direct matrix multiplication gives

\[
H^{-1}(5A)H+H^{-1}dH=\phi^*A.
\]

The central term cancels precisely because
\(dh_5=-5f_5\omega_0\).

At the tangential base point 0,

\[
f_5(0)=h_5(0)=0,
\qquad H(0)=1.
\]

Thus the logarithmic tangential fiber functor is fixed by the normalized
crystalline Frobenius, with the expected grading
\(e_i\mapsto5e_i\), \(c\mapsto25c\).  There is no additional Drinfeld
associator constant here: such a constant appears when comparing distinct
tangential base points, whereas this gauge is normalized at the single
base point 0.

## 2. Endpoint return inside one residue disk

Let

\[
a=z^5=1/243,
\qquad b=z=1/3,
\qquad \Delta=b-a=80/243.
\]

Since \(v_5(\Delta)=1\), a and b lie in the same ordinary residue disk,
which avoids 0 and 1.  The two forms are regular on that disk.

The depth-one transport coefficients in the original alphabet are

\[
d_0=\int_a^b\omega_0=\log_5(b/a)=\log_5(81),
\]

\[
d_1=\int_a^b\omega_1
=\log_5\left(\frac{1-a}{1-b}\right)
=\log_5(121/81).
\]

Use the outer-letter-first Chen convention.  The ordered coefficient is

\[
J_{01}=\int_a^b\omega_0\omega_1.
\]

It has both the Coleman form

\[
J_{01}=Li_{2,5}(b)-Li_{2,5}(a)+\log_5(1-a)d_0
\]

and the residue-disk expansion

\[
J_{01}=
\sum_{n\ge1,m\ge0}
\frac{(-1)^m\Delta^{n+m+1}}
{n(n+m+1)(1-a)^n a^{m+1}}.
\]

The latter is directly computable because \(v_5(\Delta)=1\).  Shuffle gives

\[
J_{10}=d_0d_1-J_{01}.
\]

The exact residues and valuations are:

| coefficient | residue mod \(5^{10}\) | \(v_5\) |
|---|---:|---:|
| \(d_0\) | 5245880 | 1 |
| \(d_1\) | 7841790 | 1 |
| \(J_{01}\) | 5023725 | 2 |
| \(J_{10}\) | 4223350 | 2 |

Now change to

\[
\eta_3=-\omega_0,
\qquad \eta_6=-2\omega_0-\omega_1.
\]

The endpoint return coordinates are

\[
x_3=-d_0,
\qquad x_6=-2d_0-d_1,
\]

\[
I_{36}=d_0^2+J_{01},
\qquad I_{63}=d_0^2+J_{10}.
\]

Their values are:

| coefficient | residue mod \(5^{10}\) | \(v_5\) |
|---|---:|---:|
| \(x_3\) | 4519745 | 1 |
| \(x_6\) | 1197700 | 2 |
| \(I_{36}\) | 4185625 | 4 |
| \(I_{63}\) | 3385250 | 3 |
| \(I_{36}-I_{63}\) | 800375 | 3 |

In particular, the endpoint return is an integral unipotent Heisenberg
translation.

## 3. Exact depth-two gauge coefficient

The modified Coleman dilogarithm is

\[
\mathcal L_2^{(5)}(z)
=Li_{2,5}(z)-\frac1{25}Li_{2,5}(z^5).
\]

Hence

\[
h_5(z)=25\mathcal L_2^{(5)}(z).
\]

For \(z\not\equiv1\pmod5\), Coleman's measure formula gives

\[
\mathcal L_2^{(5)}(z)
=\int_{\mathbf Z_5^\times}x^{-2}\,d\mu_z(x),
\]

where

\[
\mu_z(r+5^k\mathbf Z_5)=\frac{z^r}{1-z^{5^k}}.
\]

Approximating \(x^{-2}\) by \(r^{-2}\) on each residue class gives an
error in \(5^k\mathbf Z_5\).  Therefore

\[
h_5(1/3)\equiv
\frac{25}{1-z^{5^8}}
\sum_{\substack{1\le r\le5^8\\5\nmid r}}
\frac{z^r}{r^2}
\pmod{5^{10}}.
\]

The checker evaluates this finite sum exactly in \(\mathbf Z/5^{10}\):

\[
f_5(1/3)\equiv9548670\pmod{5^{10}},
\qquad v_5(f_5(1/3))=1,
\]

\[
h_5(1/3)\equiv300600\pmod{5^{10}},
\qquad v_5(h_5(1/3))=2.
\]

The finite sums with \(k=8\) and \(k=9\) give the same value for
\(h_5\) modulo \(5^{10}\), independently checking the error bound.

After the unimodular change to the \((3,6)\) alphabet, the gauge element has
ordered Heisenberg coordinates

\[
(0,-f_5(1/3),h_5(1/3)).
\]

It is therefore an element of the integral Heisenberg group over
\(\mathbf Z_5\).

## 4. Ordered versus BCH lattice

For an ordered Heisenberg element \((x,y,z_{ord})\), the BCH central
coordinate is

\[
z_{BCH}=z_{ord}-\frac12xy.
\]

For the endpoint return,

\[
z_{BCH}\equiv5283000\pmod{5^{10}},
\qquad v_5(z_{BCH})=3.
\]

Since 2 is a unit in \(\mathbf Z_5\), ordered and BCH/divided-power
coordinates define isomorphic completed \(\mathbf Z_5\)-lattices at depth
two.  The index-2 issue from the integral global CE audit is invisible at
the good odd prime 5.  This argument cannot be reused at p=2.

## 5. Explicit unipotent factors and Smith form

For the group law

\[
(x,y,z)(x',y',z')=(x+x',y+y',z+z'+xy'),
\]

right and left translations act on the point-coordinate vector
\((1,x,y,z)^T\) by

\[
R(a,b,c)=
\begin{pmatrix}
1&0&0&0\\
a&1&0&0\\
b&0&1&0\\
c&b&0&1
\end{pmatrix},
\]

\[
L(a,b,c)=
\begin{pmatrix}
1&0&0&0\\
a&1&0&0\\
b&0&1&0\\
c&0&a&1
\end{pmatrix}.
\]

Both have determinant 1 over \(\mathbf Z_5\).  Modulo \(5^{10}\), the
endpoint factor is

\[
U_R=R(4519745,1197700,4185625),
\]

and one consistent column/point convention takes the gauge factor as

\[
U_L=L(0,216955,300600),
\]

where \(216955\equiv-f_5(1/3)\pmod{5^{10}}\).

In this convention,

\[
F_{tors}=U_L\operatorname{diag}(1,5,5,25)U_R
\]

is congruent modulo \(5^{10}\) to

\[
\begin{pmatrix}
1&0&0&0\\
3067475&5&0&0\\
6205455&0&5&0\\
7284975&645625&0&25
\end{pmatrix}.
\]

Changing row/column, left/right, or inverse-path conventions replaces this
matrix by integral unimodular factors, a transpose, or an inverse correction;
the Smith result is unchanged.

The valuations of the determinantal ideals of sizes 1,2,3,4 are

\[
(0,1,2,4).
\]

Their successive differences are

\[
(0,1,1,2),
\]

which proves

\[
\operatorname{SNF}_{\mathbf Z_5}(F_{tors})=(1,5,5,25).
\]

Because both correction factors are integral unimodular, they preserve
primitive and saturated sublattices.  In particular, the primitive
Heisenberg CE class from the preceding report remains primitive after this
good-prime Frobenius comparison.

## 6. The theorem-level closure for every p>=5

The explicit calculation above is a numerical witness at `p=5`, but the
Smith conclusion does not depend on evaluating any logarithm or dilogarithm.
The relevant integral theorem is A. Chatzistamatiou, *On integrality of
p-adic iterated integrals*, Theorem 4.3 and Proposition 4.5:

https://arxiv.org/abs/1501.05760

Here is the hypothesis check for the present path.

* Take `W=W(F_p)=Z_p` and `X=P1_W`.  This is exactly one of the two proper
  curves allowed by Theorem 4.3.
* The three disjoint sections `0,1,infinity` form a finite etale divisor
  over `W` at every prime.
* The theorem is stated for the full category of unipotent logarithmic
  connections, not merely for depths below `p`.  Thus its integral natural
  isomorphism restricts to the required depth-two quotient.
* Section 3.5 constructs the allowed F-fibre functor at a nondegenerate
  tangential base point.  The unit tangent at 0 used here is such a point.
* For `p>=5`, `1/3` is a `W`-point whose reduction avoids the divisor, so it
  gives the good-point F-fibre functor of Section 3.1.
* Theorem 4.3 produces an integral Frobenius-invariant tensor path between
  these two fibre functors.  Proposition 4.5 identifies its rationalization
  with Besser's Frobenius-invariant path, so this is the Coleman path used in
  the calculation, not an unrelated integral lift.
* Section 5.2 evaluates this path on the universal truncated word connection
  `E_r`.  Its displayed formula identifies the coefficients with ordered
  Coleman iterated integrals in the integral tensor-word lattice.  Hence the
  abstract integral natural isomorphism has exactly the lattice convention
  required by the triangular Smith lemma.

Consequently both path corrections in the functorial Frobenius factorization
are integral unipotent translations in the ordered depth-two lattice.  The
triangular-Frobenius Smith lemma therefore promotes the p=5 calculation to

\[
\operatorname{SNF}_{\mathbf Z_p}(F_{tors})=(1,p,p,p^2)
\qquad (p\ge5).
\]

There is no hidden `r<p` condition in this application.

At `p=2,3`, the point `1/3=[1:3]` reduces to a component of the divisor
(at 1 and infinity, respectively).  The paper also constructs bad-point
fibre functors, but identifying those branch-dependent logarithmic lattices
with the chosen global ordered packet, including the index-two BCH issue at
`p=2`, is not carried out here.

## 7. What is and is not closed

Closed explicitly at p=5:

* the Frobenius lift and its KZ gauge;
* the tangential-base-point normalization;
* the endpoint return from \((1/3)^5\) to \(1/3\);
* ordered and BCH depth-two lattice comparison;
* exact coefficients modulo \(5^{10}\) and their valuations;
* the coefficient-module Smith form and saturation.

Closed by theorem for every `p>=5`:

* correction-path integrality in the ordered word lattice;
* the exact Smith form `(1,p,p,p^2)` and preservation of saturation.

Not closed here:

* the bad-prime 2 and 3 ordered/log-semistable lattice comparison;
* any height gain beyond the already balanced F/V return ledger;
* any Schanuel or algebraic-independence conclusion.

The calculation removes the narrow good-prime integral-Frobenius gap.  It
does not remove the larger need for an archimedean/p-adic comparison
argument that turns the surviving mixed class into a new transcendence
inequality.

## 8. Reproducibility

`check_t4_p5_depth2_frobenius.py` performs exact rational and modular
computations.  It checks:

* convergence bounds for p-adic logarithms and the local Chen series;
* every residue and valuation in the tables;
* Coleman's finite measure sum at levels 8 and 9;
* ordered/BCH conversion;
* integral unipotence of both correction matrices;
* determinantal ideals and the final Smith exponents.

## 9. Machine-readable status

```text
P5_ENDPOINT_COLEMAN_MODULUS: 5^10
P5_F5_VALUATION: 1
P5_H5_VALUATION: 2
P5_ORDERED_BCH_LOCALLY_ISOMORPHIC: TRUE
P5_EXPLICIT_FROBENIUS_SNF: (1,5,5,25)
INTEGRAL_PATH_THEOREM_DEPTH_RESTRICTION: NONE
ALL_GOOD_PRIME_FROBENIUS_SNF: (1,p,p,p^2)
BAD_PRIME_2_3_LATTICE: OPEN
POST_RETURN_POSITIVE_GAIN: NOT_OBTAINED
SCHANUEL_PROVED: FALSE
```
