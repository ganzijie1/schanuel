# Note 1791. A simple Khovanskii zero does not propagate radially

## 1. Audit question and verdict

Notes 01, 02, and 08 reduce a minimal Schanuel counterexample to a
\(\mathbf Q\)-linearly independent simple zero

\[
 P_i(c,e^c)=0\quad(1\le i\le m),\qquad
 J_P(c)=\bigl(D_jP_i(c,e^c)\bigr)\in\operatorname{GL}_m(\mathbf C),
                                                               \tag{1.1}
\]

of a square Laurent-polynomial system over \(\mathbf Q\), while retaining
negative predimension. Notes 1759 and 1762 show that one fixed non-additive
exact equation on accumulating radial samples would finish the
contradiction.

The shortest tempting bridge is to reuse (1.1) at rational radial scalings

\[
                 [q](c,e^c)=(qc,e^{qc}),\qquad q\in\mathbf Q.  \tag{1.2}
\]

That bridge fails for two exact reasons.

1. Simplicity makes the original system *transverse* to the radial
   direction. It isolates \(q=1\); it does not propagate it.
2. Transporting an individual exact equation through \(q=r/s\) requires a
   Kummer elimination whose Laurent support has width at least \(s\) even
   in the one-equation model \(Y-2=0\). Rational samples accumulating at a
   nonzero point have unbounded denominators, so they do not lie in one
   fixed finite support space.

Thus parameter-free coefficients solve the coefficient-flattening problem,
but not radial exactness. Small values cannot replace the missing exact
zeros.

This note also isolates a statement strictly weaker than OTCRC which Ax
equality does close: one fixed low-dimensional variety containing a
*local radial analytic germ*. OTCRC implies it by the identity theorem.
The Khovanskii simple-zero data do not imply it because of the
transversality calculation above. Weak CIT still cannot create that germ.

## 2. Simplicity gives radial isolation

Define

\[
 \Phi(q)=
 \begin{pmatrix}
 P_1(qc,e^{qc})\\ \vdots\\ P_m(qc,e^{qc})
 \end{pmatrix}.
                                                               \tag{2.1}
\]

The chain rule gives the exact identity

\[
                         \Phi'(1)=J_P(c)c.                    \tag{2.2}
\]

Since \(J_P(c)\) is invertible and \(c\ne0\), this vector is nonzero.
Consequently at least one equation has a simple first-order radial
departure, and there is a neighbourhood of \(1\) in which \(q=1\) is the
only common zero of the unchanged system.

This is stronger than saying that radial propagation is unproved:

> The same parameter-free Khovanskii equations cannot vanish on an
> accumulating sequence \(q_\nu\to1\).

The nonsingular Jacobian used in Note 08 to preserve a negative
predimension defect points in the opposite direction from OTCRC. It makes
the numerical zero rigid.

## 3. Rational scaling forces unbounded Kummer support

The obstruction already occurs in arity one. Take

\[
                              P(Y)=Y-2,\qquad c=\log2.          \tag{3.1}
\]

For \(q=r/s\) in lowest terms, \(e^{qc}=2^{r/s}\). Its exact Kummer
equation is

\[
                              Y^s-2^r=0.                       \tag{3.2}
\]

The Newton segment has endpoints \((0,r)\) and \((s,0)\). Since
\(\gcd(r,s)=1\), its primitive slope gives irreducibility over
\(\mathbf Q_2\) by the one-segment Newton-polygon criterion. Hence

\[
                         [\mathbf Q(2^{r/s}):\mathbf Q]=s.     \tag{3.3}
\]

Every nonzero rational polynomial vanishing at \(2^{r/s}\) has degree at
least \(s\). After multiplying a Laurent polynomial by a monomial, this
says that its exponent width is at least \(s\).

Any infinite rational sequence converging to a nonzero rational or
algebraic scalar and containing distinct terms has unbounded reduced
denominators. Therefore the transported exact equations (3.2) cannot all
belong to a fixed Laurent support. Integer powers avoid Kummer roots but
have no finite nonzero accumulation point.

For a general \(P_i\), eliminating the old toric variables \(Z\) from

\[
 P_i(c,Z)=0,\qquad Y^s=Z^r                              \tag{3.4}
\]

has the same denominator growth. Multivariable resultants can increase the
support further; they cannot remove the lower-bound example (3.1).
Parameter-free coefficients do not mean parameter-free support after
rational dilation.

## 4. The fixed-space evaluation obstruction

Let \(E\) be a fixed finite-dimensional
\(\overline{\mathbf Q}\)-space of Laurent polynomials and quotient out its
purely additive part:

\[
                         \bar E=E/(E\cap J_cR),\qquad D=\dim\bar E. \tag{4.1}
\]

Every class restricts to an exponential polynomial

\[
 f(q)=\sum_{u\in U}p_u(q)e^{q(u\cdot c)}.                    \tag{4.2}
\]

Distinct frequencies are linearly independent over \(\mathbf C[q]\).
It follows by elementary analytic linear algebra that, for every open
disc, there exist \(D\) sample points \(q_1,\ldots,q_D\) in that disc for
which the evaluation map

\[
                 \bar E\longrightarrow\mathbf C^D,\qquad
                 f\longmapsto(f(q_1),\ldots,f(q_D))             \tag{4.3}
\]

is injective. Indeed, if every \(D\times D\) evaluation determinant
vanished on an open set, the evaluation functionals would span a space of
dimension below \(D\), forcing a linear dependence among the functions.
Since the nonvanishing locus is open and rational points are dense, the
samples may be chosen rational.

The toric calculation is especially explicit. For
\(E=\langle1,Y,\ldots,Y^{D-1}\rangle\), choose

\[
                         q_k=1+{k\over Q}\quad(0\le k<D).
\]

Writing \(\theta=2^{1/Q}\), and removing nonzero column factors, the
evaluation determinant is

\[
                  \det(\theta^{ku})_{0\le k,u<D}
                  =\prod_{0\le u<v<D}(\theta^v-\theta^u)\ne0. \tag{4.4}
\]

Taking \(Q\) arbitrarily large places all samples arbitrarily close to
\(1\). Thus rational freedom supplies full-rank exact evaluations; it
does not supply a persistent kernel.

This yields the precise linear-algebra obstruction to the proposed bridge:
dimension counting in one fixed support space cannot force a non-additive
exact equation on arbitrarily many freely chosen radial samples. A
construction must provide a special rank defect. That defect is exactly
the missing arithmetic content, not a consequence of (1.1).

## 5. Why changing exact equations do not stabilize

Suppose for each \(M\) one has an equation \(F_M\) vanishing at the first
\(M\) samples.

* If all \(F_M\) lie in one fixed \(E\), Note 1762's descending-kernel
  theorem applies. A persistent non-additive kernel would already prove
  OTCRC; (4.3) shows it is not forced by the simple-zero data.
* If the Kummer denominators make the supports grow, there is no descending
  chain in one finite-dimensional space and no stabilization theorem.
* If only \(|F_M([q_j]P)|\) is small, there is no exact kernel at all.
  A Liouville inequality with a strict height surplus, as in Note 1768,
  is required before “small” can become “zero.”

Taking limits of coefficient vectors while the supports or heights grow
does not repair any of these failures. It produces at most a formal or
analytic relation, not a fixed Laurent polynomial over
\(\overline{\mathbf Q}\).

## 6. A strictly weaker post-identity target

OTCRC includes an accumulating exact sample set in order to invoke the
identity theorem. Its logically weaker consequence is the following.

> **Local radial compression (LRC).** There is a fixed
> \(\overline{\mathbf Q}\)-subvariety \(W\) containing
> \(\gamma_c(U)=\{(tc,e^{tc}):t\in U\}\) for a nonempty analytic
> neighbourhood \(U\), with
> \(\dim W\le n+1\), and in the algebraic-direction equality case \(W\)
> is not the full cylinder \(L_c\times\mathbf G_m^n\).

OTCRC implies LRC, but LRC no longer asks where the analytic germ came
from. It is immediately contradictory. The radial closure has dimension

\[
                             n+1+\rho,                         \tag{6.1}
\]

where \(\rho=\operatorname{trdeg}_{\overline{\mathbf Q}}[c]\). If
\(\rho>0\), (6.1) exceeds the LRC bound. If \(\rho=0\), equality
classification gives exactly the irreducible cylinder
\(L_c\times\mathbf G_m^n\), excluded by LRC.

This is the shortest noncircular Ax-equality bridge after the isolated
point:

\[
\text{isolated point}\dashrightarrow\text{LRC}
\Longrightarrow\text{radial-closure contradiction}.          \tag{6.2}
\]

The first arrow remains wholly open. Equation (2.2) proves that the
Khovanskii witness does not provide it.

Weak CIT does not weaken the missing arrow. It can restrict subgroup
directions only after a positive-dimensional atypical component or germ
has been supplied. LRC supplies such a germ; at that stage the explicit
radial-closure calculation already finishes the argument. Applying weak
CIT to the original isolated zero has no component on which to act.

A sample-count-weaker but geometrically stronger alternative would be one
positive-dimensional atypical germ tangent to the radial direction whose
weak-CIT controlling subgroup has a proper toric projection. Its toric
character would force \(m\cdot c=0\), contradicting rational independence.
No current theorem promotes the simple zero to such a germ.

## 7. Why the interpolated Hasse principle does not repair the bridge

Papas's recent proof of Zilber--Pink for curves in \(Y(1)^3\) uses an
interpolated Andre--Bombieri Hasse principle. Its genuinely useful new
feature is that the places of proximity of **one algebraic point** may be
partitioned into classes, with a different system of equations on each
class. This does not identify varying equations attached to different
radial parameters.

The arithmetic input is explicit in the paper:

* the moving point is \(s\in S(\overline{\mathbf Q})\), with
  \(d=[K(s):K]\) and absolute Weil height \(h_S(s)\);
* one chooses a number field \(L_s\) containing \(s\) and the moving
  isogenies, then its normal closure \(M_s\);
* proximity is summed over weighted embeddings
  \(\rho:M_s\hookrightarrow\Omega_q\), and one class must carry
  \(\gg h/d\) of that sum;
* the coefficient and tail estimates use algebraic heights, conjugates,
  local norms, a factorial cutoff, and the product formula.

These are not incidental bookkeeping. They are the mechanism producing
one class with enough proximity and then converting local vanishing into a
global height bound. See the proof outline and the selection estimate in
[Papas, arXiv:2611.39180, Sections 1.2 and 5.4--5.5]
(https://arxiv.org/abs/2611.39180).

For our simple zero \(P=(c,e^c)\), the coordinates \(c\) are precisely the
potentially transcendental quantities under investigation. There is no
finite number field \(K(P)\), no degree \([K(P):K]\), no set of its places
or Galois conjugates, and no absolute Weil height to decompose into local
proximities. The defining equations of \([q]V\) do vanish exactly at
\([q]P\), but the coordinates of that point and the auxiliary values whose
sizes would enter a Hasse estimate are generally transcendental. They have
no algebraic conjugate packet, norm, or product formula. Exact membership
in each moving variety therefore supplies none of the arithmetic height
mechanism used by the theorem.

Thus the exact point of failure is **before** the interpolated equations
are selected: the place-weighted arithmetic packet to which the theorem
applies does not exist. Even when every \([q]V\) is defined over
\(\overline{\mathbf Q}\), a family indexed by rational \(q\)'s is not a
partition of the places of one algebraic point. Papas's method therefore
does not turn the changing Kummer equations of Section 3 into a fixed
exact toric cut, and it does not turn small complex values into zeros.

## 8. Exact dependency conclusion

The shortest audited chain is therefore

\[
\begin{array}{c}
\text{minimal defect-one isolated point}\\
\Downarrow\quad\text{Note 08: simple numerical Khovanskii zero}\\
\text{radially transverse zero by }J_P(c)c\ne0\\
\dashrightarrow\quad\text{open: create LRC or fixed exact cut}\\
\text{Ax equality / Note 1762 contradiction}.
\end{array}                                                   \tag{8.1}
\]

The rational-dilation proposal does not fill the dashed arrow:

* unchanged equations have an isolated radial zero;
* exact transported equations have unbounded Kummer support;
* fixed-support evaluation maps are generically injective;
* changing-support or small-value packets are not exact fixed cuts.

No character theorem or OTCRC has been hidden in a change of notation.

## 9. Reproducibility

Run

    python tools/check-khovanskii-radial-exactness-obstruction.py

The checker verifies the adjugate form of (2.2), the denominator/support
width ledger for \(q=(s+1)/s\), the exact Vandermonde factorization (4.4)
through \(D=7\), and the radial-closure dimension inequality.
