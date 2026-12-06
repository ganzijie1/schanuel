# Note 1645. The relation tangent is transverse to the exponential leaf, so the first-order error survives

## 1. The apparent Taylor gain

Under a hypothetical irreducible relation

\[
 P(\lambda,\theta)=0,\qquad
 \lambda=\log b,\qquad \theta=e^{\alpha\lambda},              \tag{1.1}
\]

Note 1640 shows that a sufficiently accurate algebraic approximant
\((\gamma_1,\gamma_2)\) must satisfy

\[
                         P(\gamma_1,\gamma_2)=0.              \tag{1.2}
\]

At a smooth point the two coordinate errors are therefore controlled by
one local parameter.  This looks like a possible second-order collision.
The relevant comparison, however, is not with an arbitrary ambient
direction.  Roy--Waldschmidt compare the algebraic approximant with the
exponential leaf

\[
                         Y=e^{\alpha X}.                      \tag{1.3}
\]

The relation curve is transverse to this leaf, and that transversality
preserves a first-order error.

## 2. Exact local calculation

Assume first that \(P_Y(\lambda,\theta)\ne0\), and write the local branch
of \(P=0\) as \(Y=f(X)\).  Then

\[
 f'(\lambda)=-{P_X(\lambda,\theta)\over P_Y(\lambda,\theta)}. \tag{2.1}
\]

Put \(\gamma_1=\lambda+\delta\) and
\(\gamma_2=f(\lambda+\delta)\), choosing the logarithm near
\(\log\theta=\alpha\lambda\).  The logarithmic discrepancy from the
exponential leaf is

\[
 \begin{aligned}
 \log\gamma_2-\alpha\gamma_1
 &=\left({f'(\lambda)\over\theta}-\alpha\right)\delta
   +O_P(\delta^2)\\
 &=-{P_X(\lambda,\theta)+\alpha\theta P_Y(\lambda,\theta)
       \over \theta P_Y(\lambda,\theta)}\,\delta
   +O_P(\delta^2).                                           \tag{2.2}
 \end{aligned}
\]

With

\[
                         {\cal D}=\partial_X+\alpha Y\partial_Y,
\]

this is

\[
 \boxed{\quad
 \log\gamma_2-\alpha\gamma_1
 =-{({\cal D}P)(\lambda,\theta)\over
       \theta P_Y(\lambda,\theta)}\,\delta+O_P(\delta^2).
 \quad}                                                       \tag{2.3}
\]

Note 1626 proves that an irreducible non-coordinate relation relevant here
cannot satisfy \(P\mid{cal D}P\).  Since \((\lambda,\theta)\) is the
generic point of \(P=0\),

\[
                         ({\cal D}P)(\lambda,\theta)\ne0.      \tag{2.4}
\]

Hence the coefficient in (2.3) is nonzero.  For sufficiently small
nonzero \(\delta\),

\[
             |\log\gamma_2-\alpha\gamma_1|\asymp_P|\delta|.  \tag{2.5}
\]

If \(P_Y=0\) but \(P_X\ne0\), the same calculation using \(X=g(Y)\)
gives the identical transverse conclusion.  On the normalization at a
singular branch, the first nonzero contact order replaces (2.2); infinite
contact would force the branch to be the exponential leaf, impossible for
an algebraic curve except the invariant cases already classified.

## 3. Translation into the quadratic Roy--Waldschmidt packet

Write the quadratic equation of \(\alpha\) as

\[
                         m\alpha^2-b_1\alpha-a=0.             \tag{3.1}
\]

In the proof of their Theorem 2.7, the two perturbed logarithmic points are

\[
 \eta_1=(\gamma_1,\lambda,\log\gamma_2),
\]

\[
 \eta_2=(m\alpha\gamma_1,m\log\gamma_2,
          a\lambda+b_1\log\gamma_2).                         \tag{3.2}
\]

Relative to their ideal points, put

\[
 \delta=\gamma_1-\lambda,qquad
 \ell=\log\gamma_2-\alpha\lambda.                           \tag{3.3}
\]

The error vectors are exactly

\[
 E_1=(\delta,0,\ell),qquad
 E_2=(m\alpha\delta,m\ell,b_1\ell).                         \tag{3.4}
\]

Equation (1.2) makes \(\ell=c_P\delta+O(\delta^2)\) for a fixed
\(c_P=f'(\lambda)/\theta\), so the perturbation family has one scalar
parameter.  But (2.3) says

\[
                         \ell-\alpha\delta
                         =(c_P-\alpha)\delta+O(\delta^2),     \tag{3.5}
\]

with \(c_P-\alpha\ne0\).  Thus the one-parameter perturbation is not an
infinitesimal motion inside the exponential subgroup used by the proof.
Its first-order contribution survives.

## 4. Why no determinant column vanishes for free

For any analytic determinant or minor \(\Delta(X,Y)\), restriction to the
relation branch gives

\[
 \Delta(\lambda+\delta,f(\lambda+\delta))-
 \Delta(\lambda,\theta)
 =({\cal T}_P\Delta)(\lambda,\theta)\delta+O(\delta^2),       \tag{4.1}
\]

where

\[
                         {\cal T}_P=\partial_X+f'(X)\partial_Y
                                                                    \tag{4.2}
\]

is the tangent derivation of the relation curve.  The identity \(P=0\)
annihilates \(P\) and its multiples; it does not annihilate a generic
interpolation determinant.  A quadratic error requires the additional
condition

\[
                         ({\cal T}_P\Delta)(\lambda,\theta)=0. \tag{4.3}
\]

Imposing (4.3), and its higher analogues for an unbounded gain, is exactly
a Hermite tangency condition.  Notes 1625, 1631, and 1637 show that these
conditions consume multiplicity/Hilbert budget; they are not supplied free
by the scalar relation (1.2).

Accordingly, the tangent constraint identified in Note 1640 does not by
itself alter the critical equality

\[
                         S_0S^2\asymp T_0T^2.                \tag{4.4}
\]

Any successful relation-sensitive refinement must exhibit special
cancellation in the actual interpolation determinant beyond generic
restriction to \(P=0\).  The known transversality says such cancellation
cannot be inferred solely from the relation.

## 5. Updated frontier

The quadratic case has therefore been narrowed one step further:

1. Roy--Waldschmidt reaches the critical \(D^2h\) degree scale.
2. A hypothetical relation forces critical approximants onto one fixed
   curve.
3. The resulting coordinate errors have one local parameter.
4. Nevertheless, the relation curve meets the exponential leaf
   transversely, so the logarithmic/exponential discrepancy remains first
   order.
5. Turning it into a second-order determinant collision requires paid
   tangency conditions, and no net unbounded saving has yet been found.

This rules out the naive version of the tangent-collision idea; it does not
rule out a specially structured determinant whose first variation cancels
for an additional arithmetic reason.
