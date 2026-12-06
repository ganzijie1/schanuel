# Note 1703. Fixed-lowest-chart cancellation is a short colon-ideal problem

## 1. Verdict

Fix the lowest-frequency chart

\[
 B_0=\{\beta_1,\ldots,\beta_N\},\qquad E_0=\{\beta_{N+1},\ldots,\beta_M\}.
\tag{1.1}
\]

Assume the selected-place conditioning of Note 1701 and the individual
terminal residual lower bound of Notes 1696 and 1700. These two inputs do
not by themselves remove cancellation in

\[
 vc=\sum_{e\in E_0}u_eR_e^{B_0}.
\tag{1.2}
\]

All oriented \(R_e^{B_0}\) have the same sign at the selected positive
place. One can therefore force no cancellation by choosing \(u_e\ge0\).
But the obvious symbolic choice \(u=(1,\ldots,1)\), after clearing the
chart denominator, is an adjugate/cofactor vector. Its global coefficient
height can be as large as the determinant height which Siegel's lemma was
introduced to avoid. HCIZ controls the evaluated conditioning at one real
place, not the coefficient height at every place. Thus terminal same-sign
does not combine freely with a Siegel-short vector.

The precise remaining algebraic target is narrower than Note 1691: it is a
short certificate for one fixed chart and one fixed first Ferrers row.

## 2. The fixed-chart bordered family

Put

\[
 D_0(\Theta)=\det A_{B_0}(\Theta)
\tag{2.1}
\]

and, for the first Ferrers row \(v\),

\[
 G_e^v(\Theta)=
 \det\begin{pmatrix}A_{B_0}&A_e\\v_{B_0}&v_e\end{pmatrix},
 \qquad e\in E_0.
\tag{2.2}
\]

Then \(R_e^{B_0}=G_e^v/D_0\). Let

\[
 \gamma_0=\gcd_{e\in E_0}G_e^v,\qquad
 h_0=\gcd(\gamma_0,D_0).
\tag{2.3}
\]

Only \(h_0\) is legal projective content. In the PID \(K_0[\Theta]\),

\[
 (\, (G_e^v:e\in E_0):D_0\,)
 =\left({\gamma_0\over\gcd(\gamma_0,D_0)}\right).
\tag{2.4}
\]

Consequently the exact unit condition is

\[
 ((G_e^v):D_0)=(1)
 \quad\Longleftrightarrow\quad
 \gamma_0\mid D_0.
\tag{2.5}
\]

The one-step colon in (2.4), not the infinite saturation
\((G_e^v):D_0^\infty\), is the correct object: infinite saturation forgets
factor multiplicities which cannot be cancelled from the single
denominator \(D_0\).

## 3. Why same sign does not give a short Siegel vector

The fixed-chart parametrization is

\[
 c_{E_0}=u,\qquad c_{B_0}=-A_{B_0}^{-1}A_{E_0}u.
\tag{3.1}
\]

Taking \(u_e=1\) and multiplying by \(D_0\) gives the polynomial kernel
vector

\[
 C_{E_0}=D_0\mathbf1,\qquad
 C_{B_0}=-\operatorname{adj}(A_{B_0})A_{E_0}\mathbf1,
\tag{3.2}
\]

and

\[
 vC=\sum_{e\in E_0}G_e^v.
\tag{3.3}
\]

At the selected place the summands in (3.3) have one sign, so this vector
has no cancellation. However, every entry in (3.2) is an \(N\)-minor or a
sum of such minors. The selected-place estimate

\[
 \|c\|_\sigma\le e^{O(T\log T)}\|u\|_\sigma
\tag{3.4}
\]

does not bound the coefficient height of (3.2), its other conjugates, or
its polynomial degree. Ordinary Siegel selection supplies a short vector
in a symmetric height body; it does not force its free coordinates into
one prescribed orthant. A cone-constrained Siegel theorem would need a new
quantitative aperture bound and is equivalent in difficulty to controlling
the residual angle.

Thus same sign proves existence of an admissible noncancelling vector, but
not one inside the required height budget.

## 4. A new Desnanot--Jacobi ladder

For a second Ferrers row \(w\), define \(G_e^w\) as in (2.2), and for two
outside columns define the double border

\[
 H_{ef}^{v,w}=
 \det\begin{pmatrix}
 A_{B_0}&A_e&A_f\\
 v_{B_0}&v_e&v_f\\
 w_{B_0}&w_e&w_f
 \end{pmatrix}.
\tag{4.1}
\]

Schur complements, equivalently Desnanot--Jacobi, give the exact identity

\[
 \boxed{
 G_e^vG_f^w-G_f^vG_e^w=D_0H_{ef}^{v,w}.}
\tag{4.2}
\]

This is more structure than a generic list of polynomials. Modulo \(D_0\),
all border vectors are projectively proportional:

\[
 G_e^vG_f^w\equiv G_f^vG_e^w\pmod{D_0}.
\tag{4.3}
\]

If an irreducible \(g\nmid D_0\) divides every \(G_e^v\), then (4.2) forces
\(g\mid H_{ef}^{v,w}\) for every \(e,f,w\). Hence any illegal common factor
propagates from the first border through the entire double-border ladder.
This converts the support part of (2.5) into a rank-growth problem.

There is an equivalent geometric formulation. If \(D_0(\tau)\ne0\), then

\[
 G_e^v(\tau)=0\ \hbox{for every }e\in E_0
\quad\Longleftrightarrow\quad
 v(\tau)\in\operatorname{rowspan}A(\tau).
\tag{4.4}
\]

The implication uses \(A_{B_0}(\tau)^{-1}\) and then checks every outside
column. ECT excludes (4.4) at the selected positive real point, but not at
arbitrary complex \(\tau\). Thus positivity alone cannot prove the
polynomial unit ideal.

Identity (4.2) suggests a real route: propagate every illegal factor along
successive Ferrers rows until a known full-rank terminal minor is reached.
To prove (2.5), multiplicities must also be tracked; radical saturation is
insufficient.

## 5. The exact short-certificate target

Let

\[
 \widetilde G_e=G_e^v/h_0,\qquad
 q=\max\{2,|E_0|,\max_e\deg\widetilde G_e\},
\tag{5.1}
\]

and let \(B\) bound their primitive logarithmic coefficient heights over
the fixed number field \(K_0\). The fixed-chart theorem still needed is:

1. \(\gamma_0\mid D_0\), including multiplicities;
2. there are \(A_e\in K_0[\Theta]\) and
   \(0\ne d\in{\cal O}_{K_0}\) such that
   \[
   \sum_{e\in E_0}A_e\widetilde G_e=d;
   \tag{5.2}
   \]
3. after integral clearing,
   \[
   \max_e\{h(A_e)+\deg A_e\}+h(d)
   \le C_{K_0}\{B+q^2\log(q+2)\}.
   \tag{5.3}
   \]

The leading constant in (5.3) must be independent of \(S,T\). Generic
Sylvester elimination gives \(qB\) and is still too expensive.

A useful sufficient mechanism would be a Desnanot--Jacobi ladder in which
each exact division is by the visible preceding chart pivot, illegal
factors propagate to a terminal unit, and the coefficient-height increment
per step is only \(O(q\log q)\). Over \(O(q)\) steps this would yield the
\(q^2\log q\) term while charging the input height \(B\) only once. Identity
(4.2) supplies the exact divisions, but no uniform terminal-unit ladder or
height telescoping theorem is presently proved.

## 6. Larger finite audit

Direct exact determinants over
\(\mathbf Q(\sqrt2)[\Theta]\) become slow already at \(r=4\). The new
checker therefore uses the split prime \(1009\), the root
\(\sqrt2\mapsto439\), evaluates determinants over \(\mathbf F_{1009}\),
and reconstructs their \(\Theta\)-polynomials by exact finite-field
interpolation. A coprime reduced pair proves that the corresponding
characteristic-zero pair cannot have identically zero resultant.

For \(b=2\), the enlarged packets give:

| \((S,T,r)\) | \(\deg D_0\) | residual degrees | reduced coprime pair |
|---|---:|---|---|
| \((2,3,4)\) | 4 | \(4,4,5,6,4,5,6,5,6,6\) | \((0,1)\) |
| \((3,2,4)\) | 7 | \(7,8,10,12,8,10,12,10,12,12\) | \((0,1)\) |
| \((2,4,4)\) | 5 | \(6,7,5,6,7,6,7,7\) | \((0,1)\) |

In all three cases the reduced family gcd is one modulo \(1009\). These
data extend Note 1691 to larger \(T\) and \(r\), and support a two-generator
phenomenon in the lowest chart. They do not bound the characteristic-zero
certificate height and therefore do not prove (5.3).

## 7. Status

Fixed-chart conditioning and individual terminal lower bounds are now
separate from cancellation. Same sign offers a high-height escape, not a
Siegel-short one. The exact unresolved theorem is the one-step colon/unit
condition (2.5) plus the additive certificate bound (5.3). The new
Desnanot--Jacobi identity (4.2) gives a concrete fraction-free ladder to
attack both factor propagation and height telescoping, but the uniform
ladder remains open.

tools/check-fixed-chart-cancellation.py verifies (3.2)--(3.3), the exact
double-border identity (4.2), and the three larger finite-field packets.
Neither the selected-place lemma nor Schanuel's conjecture is claimed.

## 8. Later correction (Notes 1706--1708)

The active-set Casoratian and exterior-incidence arguments subsequently
prove the valuation part of (2.5) for every irreducible factor other than
`Theta`; the remaining common `Theta`-power is favourable at the actual
specialization `theta=b^alpha>1`.  Thus the local fixed-chart border ideal
is no longer the main obstruction.

There is, however, a module-theoretic gap in treating (5.2)--(5.3) as the
whole cancellation problem.  The `G_e` in this note are residuals of the
fundamental circuit vectors (3.2), whose coordinates contain `D_0` and
`adj(A_B0) A_E` and need not satisfy the Siegel height budget.  A short
Bezout identity among these `G_e` does not by itself make the resulting
kernel vector short.  For an already-short symbolic kernel family with
free-coordinate matrix `U`, its residual row is `G U`; a unit ideal for
`G` need not remain a unit ideal for `G U`.  The remaining target is
therefore a saturated short-kernel-module transition, with a
height-controlled right inverse or equivalent Popov/Smith basis theorem,
in addition to the additive certificate bound.  Note 1707 gives the exact
two-dimensional counterexample to the unsupported ideal transfer.
