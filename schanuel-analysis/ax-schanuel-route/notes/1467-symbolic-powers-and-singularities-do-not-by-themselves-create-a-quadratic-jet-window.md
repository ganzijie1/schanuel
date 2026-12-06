# Symbolic powers and singularities do not by themselves create a quadratic jet window

## 1. The exact local question

Let `R` be the local ring of a smooth ambient variety at a point `p`, let
`I` define a subvariety through `p`, and let

\[
 \gamma(t)=(a+t,b e^t),\qquad b=e^a,                 \tag{1.1}
\]

be the exponential leaf through `p=(a,b)`.  Pullback to the completed
one-dimensional local ring gives an ideal

\[
                 \gamma^*I\,\mathbf C[[t]]=(t^\nu), \tag{1.2}
\]

provided the leaf is not contained in the variety.  Here

\[
        \nu=\min_{g\in I}\operatorname {ord}_{t=0}g(\gamma(t))   \tag{1.3}
\]

is the contact order.  Since `C[[t]]` is a DVR,

\[
 \boxed{\gamma^*(I^T)\,\mathbf C[[t]]=(t^{T\nu}).}   \tag{1.4}
\]

Thus membership in `I^T` forces exactly the first `T nu` Taylor
coefficients to vanish, and not more in general.  If a generator attaining
`nu` is available in the degree box, its `T`-th power witnesses sharpness.
If the leaf is contained in the variety, `nu=infinity` and every
coefficient vanishes; that is an all-order exponential-germ conclusion,
not an automatic consequence of singularity theory.

## 2. Lines and parabolas

Write a line through `(a,b)` as

\[
 g=(Y-b)-\lambda(X-a).
\]

Along (1.1),

\[
 g\circ\gamma=(b-\lambda)t+{b\over2}t^2+{b\over6}t^3+\cdots .   \tag{2.1}
\]

The generic line has `nu=1`; the tangent line `lambda=b` has `nu=2`.
Consequently `g^T` forces only `T` or `2T` zero coefficients.

For a parabola through the centre,

\[
 h=(Y-b)-\lambda(X-a)-\mu(X-a)^2,
\]

one has

\[
 h\circ\gamma=(b-\lambda)t+({b\over2}-\mu)t^2
                  +{b\over6}t^3+\cdots .             \tag{2.2}
\]

Its contact is `1` generically, `2` after imposing `lambda=b`, and `3`
after also imposing `mu=b/2`.  The osculating parabola therefore gives
`3T`, but `deg_X(h^T)=2T`.  Under a balanced degree cap `D`, it permits
only `T<=D/2`, hence at most `3D/2` forced coefficients.  This is linear,
whereas the restricted exponential-polynomial space has

\[
                 r=(D+1)^2                            \tag{2.3}
\]

dimensions.  Its forced fraction tends to zero.

There is also an arithmetic warning.  The tangent and osculating choices
use the coefficients `b` and `b/2`.  At the actual exponential centre
`b=e^a` these need not belong to the fixed number field.  They are valid
symbolic calculations over `Q(a,b)`, but they do not manufacture a
number-field auxiliary polynomial to which Liouville can be applied.

## 3. Smooth complete intersections and differential powers

Suppose that `I=(g_1,...,g_c)` is a smooth complete intersection at `p`.
Put

\[
 \nu_i=\operatorname {ord}_0(g_i\circ\gamma),\qquad
 \nu=\min_i\nu_i.                                    \tag{3.1}
\]

Every degree-`T` product of the generators has order at least `T nu`, and
the power of a generator attaining `nu` has order exactly `T nu`.  This is
the generator form of (1.4); cancellations can raise the order of a
particular element but cannot raise the universal forced order.

In characteristic zero, for a radical prime in a regular ring, the
Zariski--Nagata theorem identifies the differential power

\[
 I^{\langle T\rangle}={f:\partial^\alpha f\in I
                    \text{ for all }|\alpha|<T\}
\]

with the symbolic power `I^(T)`.  At a smooth point of a complete
intersection, localization also gives

\[
             I^{\langle T\rangle}_p=I^{(T)}_p=I_p^T. \tag{3.2}
\]

Accordingly symbolic or differential powers do not provide a hidden
quadratic-length window on the smooth locus.  They encode order `T` in the
normal directions; the leaf converts it to `T nu`.

## 4. Where singularity theory really can enter

At a singular point, symbolic and ordinary powers can differ, and arcs,
jet schemes, Rees valuations, integral closures, log resolutions, polar
multiplicities, and the Nash blow-up can compute the discrepancy.  This is
useful for finding components on which contact jumps and for proving
uniform contact bounds.  But two safeguards are mandatory.

First, a raw Jacobian generator may contain a saturation factor.  For the
cusp `y^2=x^3`, the conormal along `(t^2,t^3)` is
`t^3(-3t,2)`; the factor `t^3` disappears from the primitive Nash
conormal.  Counting it as free vanishing produces a false gain, as already
recorded in Note 1459.

Second, even genuine singular contact has to beat the degree cost.  If a
fixed generator of degree `delta` has finite contact `nu`, then
`g^T` under degree `D` has

\[
              T\le D/\delta,\qquad T\nu=O(D).         \tag{4.1}
\]

To force a window comparable with `r asymp D^2`, one needs a family whose
contact-to-degree ratio itself grows like `D`, or an all-order contained
leaf.  A fixed singularity with fixed Rees/contact data does not do this.

## 5. Symbolic centre versus the exponential centre

There are two distinct computations.

1. Over `Q(a,b)`, one may impose that `(a,b)` lies on an algebraic model
   and calculate jets, symbolic powers, and contact schemes exactly.
2. After imposing the analytic relation `b=e^a`, the same formal Taylor
   identities remain true, but their coefficients generally lie in
   `Q(a,e^a)`, not in a controlled number field.

The first computation can prove geometric high contact.  It cannot by
itself provide the coefficient-height or product-formula input needed by
the Schanuel route.  Conversely, Note 1466 shows that once a genuine
number-field exponential polynomial is constructed, its entire finite
window can be tested without declaring the values at the transcendental
centre algebraic.

## 6. Verdict

Singularity theory is useful as a **detector and accountant**:

- arc spaces and jet schemes detect exceptional high-contact strata;
- symbolic/differential powers state normal multiplicity invariantly;
- Rees valuations measure how that multiplicity pulls back to a leaf;
- Nash and polar constructions remove fake Jacobian factors.

For the present route it does not yet construct the required whole window.
On a smooth complete intersection the exact output is only `T nu`, and for
the line/parabola toys this is `O(D)=o(r)`.  A productive singularity-
theoretic target is therefore a theorem producing algebraic auxiliaries
whose contact-to-degree ratio is unbounded while their coefficient field
and height stay controlled.  Without that extra arithmetic statement,
singularity theory does not close Schanuel.

`tools/check-symbolic-power-exponential-contact.py` verifies the line,
parabola, complete-intersection, degree-window, and local differential-
power toy calculations.
