# Note 2026. Fixed arithmetic slices of the full-torus orbit are all or nothing

## 1. The excess-one problem

Let

\[
 a=(a_1,\ldots,a_n),\qquad \beta=e^a\in(\overline{\mathbf Q}^*)^n,
 \qquad \operatorname {ldim}_{\mathbf Q}(a)=n,
\]

and assume the full-torus branch

\[
 \rho=\dim\overline{\langle\beta\rangle}^{\,Zar}=n.       \tag{1.1}
\]

Over a field containing $a$, the cyclic graph orbit

\[
 m\longmapsto (ma,\beta^m)                                \tag{1.2}
\]

is dense in

\[
 L_a\times\mathbf G_m^n,
 \qquad L_a=\mathbf C a,
 \qquad \dim=n+1.                                         \tag{1.3}
\]

The desired perfectly rotund dimension is $n$.  This note tests whether
Rees or Cayley packaging, homogenization, Gauss maps, Chow quotients,
rational character quotients, or finitely many time samples can provide a
fixed codimension-one subvariety over \(\overline{\mathbf Q}\) containing
infinitely many selected orbit points.

The answer is an all-or-nothing theorem.  After all automatic equations of
the chosen embedding have been removed, a fixed algebraic divisor meets the
selected cyclic orbit only finitely often or contains its complete orbit
closure.  Thus it cannot make the required proper cut.  Moving divisors do
contain every selected point, but packaging their motion introduces the
scale parameter that the cut was supposed to remove.

## 2. Full torus means nondegenerate frequencies

Condition (1.1) is equivalent to

\[
 \beta^v\text{ is not a root of unity for every }
 0\ne v\in\mathbf Z^n.                                   \tag{2.1}
\]

Indeed, if \((\beta^v)^q=1\), then \(qv\) belongs to the character
lattice of the identity component of the toric closure.  Consequently,
for distinct integer vectors $w,w'$,

\[
 \frac{\beta^w}{\beta^{w'}}=\beta^{w-w'}
 \quad\hbox{is not a root of unity}.                      \tag{2.2}
\]

This is precisely the nondegeneracy hypothesis in the
Skolem--Mahler--Lech theorem for generalized power sums.

## 3. One formula covers all finite multi-time constructions

Take finitely many integral matrices

\[
 M_j\in\operatorname {Mat}_{k_j\times n}(\mathbf Z)
\]

and integral affine times $q_jm+r_j$.  Rational matrices and rational
times reduce to this form after restricting $m$ to one arithmetic
progression and clearing denominators.  Consider the finite-product map

\[
 \Phi(m)=\left(
 M_j(q_jm+r_j)a,
 (\beta^{M_j})^{q_jm+r_j}
 \right)_{j=1}^s.                                        \tag{3.1}
\]

It includes ordinary rational quotients, repeated time samples, finite
products, affine shifts, and every monomial torus map.  Let $P$ be a
Laurent polynomial on the target, with coefficients in any characteristic
zero field, in particular in \(\overline{\mathbf Q}\).  Substitution and
collection of equal torus characters gives

\[
 P(\Phi(m))=\sum_{w\in W}p_w(m)(\beta^w)^m,               \tag{3.2}
\]

where $W\subset\mathbf Z^n$ is finite and every $p_w$ is a polynomial.
Explicitly, a target character \(u=(u_1,\ldots,u_s)\) has effective
frequency

\[
 w(u)=\sum_jq_jM_j^tu_j,                                  \tag{3.3}
\]

while the offsets contribute only the algebraic constant
$\beta^{\sum_jr_jM_j^tu_j}$.  Characters with the same $w(u)$ are
exactly the automatic toric relations of the product embedding and must be
collected before asking for a new cut.

### Fixed-slice theorem

If $P(\Phi(m))=0$ for infinitely many integers $m$, then

\[
                         p_w=0\quad(w\in W).              \tag{3.4}
\]

Hence $P$ vanishes on the whole Zariski closure of $\Phi(\mathbf Z)$.

To prove this, (3.2) is a linear recurrence sequence.  By
Skolem--Mahler--Lech its zero set is a finite union of complete arithmetic
progressions and a finite set.  An infinite zero set therefore contains
one progression $m=m_0+qh$.  On that progression the bases are
\((\beta^w)^q\), and their pairwise ratios remain non-roots of unity by
(2.2).  Polynomial--exponential independence gives
$p_w(m_0+qh)=0$ identically in $h$, hence $p_w=0$.

The same conclusion holds for a rational map and a divisor in its target:
pull back a local defining equation and clear its denominator.  Poles remove
at most a proper exceptional subsequence; any remaining infinite
intersection is governed by (3.2).

Thus **every fixed divisor is finite or automatic**.  The argument is not
merely a dimension count, and it covers arbitrary finite products and all
rational character quotients simultaneously.

## 4. Quotients and contractions do not cure the excess

For a matched rational quotient of rank $k$, the projected logarithms
remain rationally independent and the projected torus is full.  Its cyclic
closure therefore has dimension

\[
                         1+k,                             \tag{4.1}
\]

still one above the perfectly rotund target dimension $k$.  A finite
product has effective toric rank

\[
 R=\operatorname {rank}_{\mathbf Z}
   \left\langle\sum_jq_jM_j^tu_j:u_j\in\mathbf Z^{k_j}\right\rangle
\]

and closure dimension $1+R$, after its automatic cross-time equations
are imposed.  It has the same excess one.

A contraction can of course lower the numerical dimension.  Projection to
the torus discards the additive line and therefore discards $F(a)=0$.
Discarding one torus character produces $L_a\times\mathbf G_m^{n-1}$,
which is no longer a matched exponential graph in arity $n$.  Every
matched rank-$k$ quotient returns to (4.1).  Moreover a
$\overline{\mathbf Q}$-linear quotient cannot kill $L_a$: a nonzero
rational covector annihilating $a$ would contradict the rational linear
independence of its coordinates.

This also describes the Chow-quotient alternative.  A quotient may forget
the moving direction, but then it forgets either the logarithmic relation
or one of the graph coordinates.  Pulling a divisor back to recover that
information returns to the fixed-slice theorem.

## 5. Rees, Cayley, and homogenization package motion

Let $B=Z(F)$ be the irreducible $\overline{\mathbf Q}$-hypersurface of
which $a$ is the generic point, and write $d=\deg F$.  The selected
multiple $ma$ lies tautologically in the moving hypersurface $mB$, whose
equation is

\[
                         F(X/m)=0.                         \tag{5.1}
\]

The Rees/homogenized incidence variety is cut out by

\[
 H(T,X)=T^dF(X/T),\qquad H(m,ma)=m^dF(a)=0.               \tag{5.2}
\]

The scale $T$ has converted a moving divisor into one fixed family, but
it is an additional coordinate.  Eliminating $T$ asks whether infinitely
many $mB$ share a fixed divisor; retaining $T$ retains the missing
dimension.  A Cayley embedding of finitely many $B_{q_jm+r_j}$ is the
same construction with several marked fibres and one common scale.  Its
cross-fibre equations are automatic and its effective orbit still has
dimension $1+R$.

The Chow point gives an especially transparent ledger.  The map

\[
                         m\longmapsto[mB]                  \tag{5.3}
\]

is either nonconstant, in which case its image retains a one-dimensional
parameter, or it is constant at two scales whose ratio is not a root of
unity.  (Constancy at infinitely many integer scales certainly supplies
such a pair.)  In the latter case $mB=rB$, so

\[
                         F((m/r)X)=cF(X),                  \tag{5.4}
\]

and comparison of homogeneous pieces forces $F$ to be homogeneous.  The
Chow quotient has therefore either remembered the moving scale or assumed
the desired propagation.

## 6. The Gauss map supplies no arithmetic slice

At the corresponding marked points of the moving fibres,

\[
 T_{ma}(mB)=mT_aB,
 \qquad [\nabla(F(X/m))]_{X=ma}=[\nabla F(a)].              \tag{6.1}
\]

Thus the projective normal is constant.  But its value depends on the
transcendental generic point $a$; equality to that value is not a slice
defined over \(\overline{\mathbf Q}\).  Any algebraic condition over
\(\overline{\mathbf Q}\) on finitely many Gauss coordinates, after
substitution and clearing denominators, is again a fixed rational pullback
and falls under Section 3.  Using the Gauss map of the one fixed variety
$B$ at $ma$ instead would first require $ma\in B$, which is exactly
the missing return statement.

## 7. Fixed versus moving: the exact propagation boundary

There are only two possibilities.

* A fixed \(\overline{\mathbf Q}\)-subvariety contains infinitely many
  selected multi-time points.  Section 3 says it contains their complete
  orbit closure, so it is not a proper codimension-one cut there.
* A moving subvariety $D_m$ is chosen so that the $m$-th selected point
  lies on $D_m$.  Rees/Cayley/Chow packaging records $m$ as a parameter
  and does not lower dimension.

If the proposed fixed cut is required to come from the original minimal
relation $F$, then success says

\[
                         F(ma)=0                            \tag{7.1}
\]

for infinitely many $m$.  Since $a$ is generic on $B=Z(F)$, each
such nonzero $m$ gives $mB=B$.  Already one integer $|m|\geq2$ yields

\[
                         F(mX)=c_mF(X),                    \tag{7.2}
\]

and comparison of homogeneous degrees makes $F$ homogeneous.  Thus an
$F$-compatible successful slice is not weaker than same-locus
propagation; it is that propagation in another presentation.

A fixed slice unrelated to $F$ cannot help either.  If it has infinitely
many selected points, it is automatic on the orbit closure; if it has only
finitely many, it supplies no density.  The genuine missing input in the
full-torus branch is therefore arithmetic branch propagation, not another
finite algebraic packaging of the integer powers.

Run

    python tools/check-note2026-full-torus-fixed-slice.py

to audit the effective-character formula, quotient and product dimensions,
Rees identity, Gauss covariance, and scaling/homogeneity boundary.
