# Note 2252. The Jacobi lift has a sharp weighted-simplex packing constant

**Status correction.**  The formulas below give the sharp packing of the
archimedean Jacobi gain.  Note 2253 shows that its universal factorial
part is repaid in the evaluated moment lattice, so (G^{\max}) cannot be
entered as a net PKHA surplus without additional relation-specific
cancellation.

## 1. Packet geometry

Let the complete reference column simplex have dimension \(D\), and let
the shift direction used by the homogeneous logarithm packet have weight
\(w\).  A Jacobi endpoint packet has output width \(m\) and lift order
\(s=cm+O(1)\), so it consumes a consecutive window of width
\((1+c)m+O(1)\).

Put

\[
 m=\frac{\kappa H}{w}+O(1),
 \qquad 0<\kappa<\frac1{1+c}.                       \tag{1.1}
\]

The number of disjoint transverse packets is asymptotic to

\[
 B_H\sim
 \frac{(H-(1+c)wm)^{D-1}}
 {(D-1)!\prod_{j\ne *}w_j}.                        \tag{1.2}
\]

If one packet has relative logarithmic gain
\(-Jm^2+o(m^2)\), where \(J=-\mathcal J(\lambda,c,R)>0\) is from
Note 2250, then relative to the reference scale \(M_HH\) the aggregate
gain is

\[
 \boxed{
 G_{D,w,c}(\kappa)=
 \frac{JD}{w}\kappa^2
 (1-(1+c)\kappa)^{D-1}.}                           \tag{1.3}
\]

## 2. Sharp optimizer

Differentiating (1.3) gives

\[
 \kappa_*=rac{2}{(1+c)(D+1)}.                    \tag{2.1}
\]

Therefore

\[
 \boxed{
 G^{\max}_{D,w,c}=
 \frac{4JD}{w(1+c)^2(D+1)^2}
 \left(\frac{D-1}{D+1}\right)^{D-1}.}             \tag{2.2}
\]

For large \(D\),

\[
 G^{\max}_{D,w,c}
 \sim\frac{4e^{-2}J}{w(1+c)^2D}.                  \tag{2.3}
\]

Thus the local Jacobi--Selberg gain survives global packing, but its
coefficient is diluted by the actual column weight and dimension.

## 3. Correction to the old parameter order

In arXiv:2611.39117 the auxiliary dimension is
\(m_{\rm ref}=(k+1)T\), while the torus frequency weight is

\[
 \omega=B^{-T},\qquad 0<B<1.                       \tag{3.1}
\]

The Pluecker logarithm cutoff advances through torus frequency columns,
so its shift weight satisfies \(w\ge\omega\).  If \(T\to\infty\) with
the endpoint data fixed, then \(D\gg T\), \(w\ge B^{-T}\), and

\[
 G^{\max}_{D,w,c}\longrightarrow0.                \tag{3.2}
\]

Consequently Lemma 13.2 cannot be used in the naive order "make the
labelled-collision constant arbitrarily large, then attach the relation
packet."  The same choice that enlarges the collision branch destroys
the normalized relation branch.

## 4. Correct joint target

The two-branch norm criterion of Note 2246 must be solved jointly:

\[
 \Gamma(T)>A(T),
 \qquad
 G^{\max}_{D(T),w(T),c}(R)>A(T).                   \tag{4.1}
\]

There are now two possible ways forward.

1. Find finite reference parameters \(T,\theta,A,B,c_0\) for which both
   inequalities hold, using the exact constants rather than the
   \(T\to\infty\) existence lemma.
2. Accelerate the Kummer logarithm coordinate so that
   \(-\log R\), and hence \(J\), grows before the reference parameters
   are chosen.  Algebraic root/Kummer acceleration is a candidate, but
   its conjugate-tuple relation integers and field-degree cost must be
   audited simultaneously.

This scale correction does not invalidate Notes 2250--2251.  It says
their strict local gain must be strong enough after the *actual* weighted
simplex packing; positivity alone is insufficient.

## 5. Verification

Run `python tools/check-note2252-jacobi-packing.py`.
