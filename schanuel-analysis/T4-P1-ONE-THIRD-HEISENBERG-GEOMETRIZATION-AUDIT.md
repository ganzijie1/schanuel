# T4: geometrization of the two-monodromy Heisenberg class

## 0. Result

There is a concrete geometric source for the Betti-de Rham and motivic part
of the formal Heisenberg candidate:

\[
X = P^1 - \{0,1,infinity\},
\qquad
\gamma : \overrightarrow{01} \longrightarrow 1/3.
\]

Its depth-two unipotent path torsor has an integral Heisenberg quotient.  A
unimodular change of the two logarithmic forms gives depth-one periods
exactly equal to \(\log 3\) and \(\log 6\).  The ordered depth-two periods
are explicit combinations of \(Li_2(1/3)\) and products of logarithms.  The
antisymmetric commutator has primitive S-unit cobracket.

This is a genuine positive geometrization of the Betti-de Rham Heisenberg
class.  At the good primes it is also a complete integral p-adic supplier:

* for every prime \(p\ne 2,3\), the point has good reduction and a rational
  crystalline/unipotent realization exists;
* the associated-graded Frobenius slopes are exactly \(1,p,p,p^2\);
* a Frobenius on the path torsor contains endpoint-dependent Coleman path
  corrections, but Chatzistamatiou's integral-path theorem and the
  triangular Smith lemma control them for every `p>=5`;
* the primes 2 and 3 are bad and require a separate log-semistable model.

Thus the outcome is "positive Betti-de Rham/motivic candidate with an exact
good-prime integral p-adic return", not a Schanuel proof.

## 1. The actual path torsor

Work over

\[
R=\mathbf Z[1/6].
\]

The section \(z=1/3\) is an R-point of X because both

\[
z=1/3,
\qquad
1-z=2/3
\]

are units in R.  Let the de Rham alphabet be

\[
\omega_0=dt/t,
\qquad
\omega_1=dt/(1-t).
\]

The depth-one regularized periods from the tangential base point at 0 are

\[
L_0=\int_\gamma\omega_0=\log(1/3)=-\log3,
\]

\[
L_1=\int_\gamma\omega_1=-\log(2/3)=\log(3/2).
\]

Define the new integral alphabet

\[
\eta_3=-\omega_0,
\qquad
\eta_6=-2\omega_0-\omega_1.
\]

Then

\[
\int_\gamma\eta_3=\log3,
\qquad
\int_\gamma\eta_6=\log6.
\]

The change-of-alphabet matrix is

\[
A=\begin{pmatrix}-1&0\\-2&-1\end{pmatrix},
\qquad \det A=1.
\]

Consequently it preserves the integral rank-two word lattice, the integral
free Lie lattice, and the primitive central commutator line.  No rational
rescaling is hidden in the passage from \((L_0,L_1)\) to
\((\log3,\log6)\).

The common source is the constant word \(g=1\).  The depth-two quotient of
the free unipotent path torsor on the two letters is precisely the integral
Heisenberg quotient used in the preceding CE audit.

## 2. Ordered depth-two periods

Use the recursive convention

\[
I_{a_1a_2}(z)
=\int_0^z\omega_{a_1}(t)I_{a_2}(t),
\]

with tangential regularization at 0.  With this convention,

\[
I_{00}(z)=\frac12\log^2 z,
\qquad
I_{01}(z)=Li_2(z),
\]

and shuffle gives

\[
I_{01}(z)+I_{10}(z)=L_0L_1.
\]

In the new alphabet, the two ordered periods are

\[
\boxed{
I_{36}=\int_\gamma\eta_3\eta_6
=2I_{00}+I_{01}
=\log^2 3+Li_2(1/3),}
\]

\[
\boxed{
I_{63}=\int_\gamma\eta_6\eta_3
=2I_{00}+I_{10}
=\log^2 3+L_0L_1-Li_2(1/3).}
\]

The shuffle identity is exact:

\[
I_{36}+I_{63}=\log3\log6.
\]

The antisymmetric commutator period is

\[
\boxed{
A_{36}=I_{36}-I_{63}
=2Li_2(1/3)-L_0L_1.}
\]

Since \(Li_2(1/3)>0\), \(L_0<0\), and \(L_1>0\), this displayed real
period is strictly positive.  This proves nonvanishing as a complex number;
it does not prove any new algebraic independence statement.

## 3. Motivic and S-unit boundary

The point \(1/3\) lies in the mixed Tate fundamental groupoid over
\(\mathbf Z[1/6]\).  The depth-two dilogarithmic symbol has boundary,
up to the standard global sign convention,

\[
\delta\{z\}_2=z\wedge(1-z).
\]

Write an S-unit by its exponent vector in the basis \((2,3)\).  Then

\[
z=1/3\longleftrightarrow(0,-1),
\qquad
1-z=2/3\longleftrightarrow(1,-1).
\]

Their wedge determinant is

\[
\det\begin{pmatrix}0&-1\\1&-1\end{pmatrix}=1.
\]

Thus the depth-two cobracket is primitive in
\(\bigwedge^2\mathbf Z\langle2,3\rangle\).  The class is not a new
primitive Ext generator: its cobracket is nonzero and is built from the two
depth-one Kummer classes.  It is nevertheless not a symmetric product;
the antisymmetric commutator information is exactly what the Heisenberg CE
class records.

The possible vanishing of a primitive weight-two Ext group does not kill
this class.  These are different statements.  A primitive weight-two Ext
class would lie in the kernel of the cobracket.  The present symbol has the
nonzero boundary

\[
(0,-1)\wedge(1,-1),
\]

so it is dual to the Lie bracket of the two weight-one S-unit directions.
In the free mixed Tate Lie algebra over \(\mathbf Z[1/6]\), a bracket of two
weight-one generators can be nonzero even when there is no additional
primitive generator in weight two.  Five-term/Bloch relations cannot send
this symbol to zero while preserving its nonzero boundary.

For this base the primitive Ext calculation is in fact zero rationally:

\[
Ext^1(\mathbf Q(0),\mathbf Q(2))
\cong K_3(\mathbf Z[1/6])^{(2)}\otimes\mathbf Q=0.
\]

This follows from the standard K-theory rank calculation for a rational
number field; localizing at 2 and 3 does not add rational rank in this K3
eigenspace.  The zero says that there is no extra weight-two generator.
It does not say that the bracket

\[
[\sigma_{\log2},\sigma_{\log3}]
\]

vanishes in the free mixed Tate Lie algebra.  The primitive wedge computed
above is exactly the dual certificate for this bracket direction.

This distinction is essential:

* "primitive integral cobracket" is verified;
* "new motivic Ext in weight two" is not claimed;
* vanishing of such a primitive Ext would not remove this bracket class;
* "new transcendence theorem" is not claimed.

## 4. Betti and de Rham integral lattices

The Betti source is the lower-central-series depth-two quotient of the free
group on small loops around 0 and 1.  Its central commutator is an integral
primitive generator.

The de Rham source is the word-length-two quotient of the KZ connection

\[
dG=(e_0\omega_0+e_1\omega_1)G.
\]

The integral ordered-word lattice and the integral free Lie lattice are
preserved by the matrix A because \(A\in SL_2(\mathbf Z)\).  On the
Heisenberg quotient, the central generator transforms by \(\det A=1\).
This geometrizes the formal derivations \(N_3,N_6\) and their commutator.

The ordered coordinate and the BCH coordinate are different lattices:

\[
z_{BCH}=z_{ord}-\frac12xy.
\]

The ordered word \(I_{36}\) is integral in the bar/word lattice.  A Hopf
lattice written in BCH coordinates must include the divided power
\(xy/2\), or pay an index 2.  This is the same \(\mathbf Z/2\) detected in
the full Heisenberg CE homology audit.  The geometric path does not remove
that index; it identifies where it comes from.

## 5. Frobenius and p-adic realization

For \(p\ne2,3\), X, the tangential base point, and the section \(1/3\) have
good reduction over \(\mathbf Z_p\).  The unipotent path torsor therefore
has de Rham and crystalline realizations over \(\mathbf Q_p\).  Coleman and
p-adic KZ iterated integration supply p-adic analogues of the coefficients
\(L_0,L_1,I_{01},I_{10}\).

On the associated graded for word length,

\[
gr_1(F)=pI_2,
\qquad
gr_2(F)[e_0,e_1]=p^2[e_0,e_1]
\]

in the covariant convention of the formal audits.  Hence the coefficient
slopes \((0,1,1,2)\) and the CE commutator resonance \(p^4\) are genuinely
geometric associated-graded data.

However, a Frobenius lift such as \(t\mapsto t^p\) sends the endpoint
\(1/3\) to \((1/3)^p\), not to \(1/3\).  Returning to the original endpoint
requires a Frobenius/Coleman path.  In depth at most two, the resulting
torsor Frobenius has the schematic triangular form

\[
F_{tors}=
\begin{pmatrix}
1&*&*&*\\
0&p&0&*\\
0&0&p&*\\
0&0&0&p^2
\end{pmatrix},
\]

where the stars are p-adic logarithmic and dilogarithmic path coefficients.
They depend on the Frobenius path and on the chosen ordered/BCH lattice.

Therefore the following implication is invalid:

\[
\text{associated-graded slopes }(0,1,1,2)
\quad\Longrightarrow\quad
\text{integral diagonal Smith matrix }(1,p,p,p^2).
\]

Rational comparison alone would not control these stars.  Chatzistamatiou's
integrality theorem does.  His Theorem 4.3 applies to `P1_W` minus a finite
etale divisor and to F-fibre functors attached to good, bad or tangential
points; Proposition 4.5 identifies the resulting integral path with the
Frobenius-invariant Coleman/Besser path.  For every `p>=5`, the divisor
`{0,1,infinity}`, the tangential source and `1/3` satisfy the hypotheses.

The structural triangular-Frobenius lemma then shows that integral left and
right endpoint translations force the central mixing entries to be
`p`-divisible.  Hence the actual ordered depth-two matrix has Smith factors

\[
(1,p,p,p^2)
\]

for every `p>=5`, without evaluating the logarithmic or dilogarithmic stars.
At p=2 and p=3 the chosen point has bad reduction relative to the divisor;
the cited theorem has bad-point fibre functors, but matching those lattices
to the global ordered packet and its index-two BCH comparison is not audited
here.

## 6. Relation to the formal CE class

Let \(x,y,z\) be the ordered Heisenberg coordinates associated with
\(\eta_3,\eta_6,I_{36}\).  The left-invariant derivations are

\[
N_3=\partial_x,
\qquad
N_6=\partial_y+x\partial_z,
\qquad
[N_3,N_6]=\partial_z.
\]

They act on \(\mathbf Z\langle1,x,y,z\rangle\) by exactly the matrices used
in `T4-TWO-MONODROMY-HEISENBERG-POSITIVE-CANDIDATE-AUDIT.md`.
Consequently the primitive CE cocycle

\[
\kappa=zX^*Y^*+yX^*Z^*
\]

now has an actual Betti-de Rham period interpretation.  Its ordered central
coordinate is \(I_{36}\), and its antisymmetric projection is controlled by
\(A_{36}\).

The complex path, Heisenberg derivations and good-prime integral Smith return
are therefore all constructed.  The remaining local supplier issue is the
bad-prime `p=2,3` log lattice, not good-prime endpoint integrality.

## 7. Supplier verdict

| Requirement | Status | Reason |
|---|---|---|
| Actual algebraic path torsor | PASS | \(X\), tangential 0, and \(1/3\) are explicit over \(\mathbf Z[1/6]\). |
| Periods exactly \(\log3,\log6\) | PASS | Unimodular change A gives them exactly. |
| Ordered \(I_{36},I_{63}\) | PASS | Explicit dilogarithm formulas and shuffle identity. |
| Integral Betti/de Rham commutator | PASS | Free-group/free-Lie lattices and \(\det A=1\). |
| Primitive S-unit cobracket | PASS | Wedge determinant is 1. |
| Rational crystalline realization for \(p\ge5\) | PASS | Good reduction and unipotent p-adic comparison. |
| Exact integral crystalline Smith return for `p>=5` | PASS | Integral Frobenius-invariant path plus triangular Smith stability. |
| p=2,3 log-semistable lattice | OPEN | These are bad primes for the chosen R-point. |
| Schanuel consequence | NOT CLAIMED | No algebraic-independence theorem follows from this audit. |

The minimal next supplier is therefore not M0,5.  The single curve X supplies
both labels and an actual integral good-prime Smith return.  The remaining
tasks are the bad-prime lattice and, more importantly, a terminal inequality
strictly stronger than the critical equality of the joint label-kappa map.

## 8. Primary references

* Deligne--Goncharov, mixed Tate motivic fundamental groups:
  https://arxiv.org/abs/math/0302267
* Goncharov, motivic iterated integrals and coproducts:
  https://arxiv.org/abs/math/0208144
* Furusho, p-adic polylogarithms and the p-adic KZ equation:
  https://arxiv.org/abs/math/0304085
* Vologodsky, de Rham unipotent paths and p-adic comparison:
  https://arxiv.org/abs/math/0108109
* Katz--Litt, Frobenius and monodromy for semistable iterated integration:
  https://arxiv.org/abs/2202.05340
* Chatzistamatiou, integral Frobenius-invariant paths including tangential
  fibre functors on `P1` (Theorem 4.3 and Proposition 4.5):
  https://arxiv.org/abs/1501.05760

## 9. Reproducibility

`check_t4_p1_one_third_heisenberg.py` verifies exactly:

* the SL2(Z) label change;
* the two log labels;
* the ordered depth-two formulas and shuffle;
* strict positivity of \(A_{36}\);
* the primitive S-unit wedge determinant;
* the integral Heisenberg derivations and commutator;
* good reduction of the endpoint for sample primes \(p\ge5\);
* the associated-graded Frobenius compatibility.

The checker verifies the explicit algebraic and associated-graded inputs.
The exact integral Smith PASS for `p>=5` additionally uses
Chatzistamatiou's Theorem 4.3 and Proposition 4.5 together with the
triangular-Frobenius Smith lemma; that literature implication is not a
finite arithmetic assertion implemented by the checker.

## 10. Machine-readable status

```text
P1_PATH_OBJECT: P1_MINUS_0_1_INFINITY
P1_PATH_ENDPOINT: 1/3
LOG36_ALPHABET_CHANGE_DETERMINANT: 1
LOG36_FIRST_PERIODS: (log3,log6)
S_UNIT_COBRACKET_DETERMINANT: 1
BETTI_DERHAM_HEISENBERG_SUPPLIER: CONSTRUCTED
WEIGHT2_PRIMITIVE_EXT_RANK: 0
WEIGHT2_LOG_BRACKET_KILLED_BY_EXT_ZERO: FALSE
GOOD_PRIME_GRADED_FROBENIUS: (1,p,p,p^2)
EXACT_INTEGRAL_CRYSTALLINE_SMITH_RETURN: PROVED_FOR_P_GE_5
BAD_PRIME_2_3_LOG_SEMISTABLE_LATTICE: OPEN
SCHANUEL_PROVED: FALSE
```
