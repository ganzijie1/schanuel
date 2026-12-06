# Note 1901. Unbounded shears cannot help hypersurfaces, but exact codimension alone is not enough

## 1. Question left by Note 1899

Note 1899 leaves one honest geometric branch: integer matrices may have
bounded transverse kernel and unbounded unimodular shear.  A target equation
can then have very large ordinary degree although its pullback has much
smaller degree.  The question is whether genuinely new generators can turn
that apparent degree into a real normalized-height saving while retaining an
efficient exact packet.

For reduced irreducible hypersurfaces the answer is no, uniformly and
without a conjecture.  In higher codimension, expected codimension inside
the torus is not enough: there are exact regular-sequence packets with all
degrees arbitrarily large and coefficient heights bounded.  Their cost is a
large Bezout ledger and severe degeneration at the compactification
boundary.

This note concerns only the shear window.  It does not construct the missing
small-height packet and does not prove Schanuel's conjecture.

## 2. Laurent-ring formulation

Let

\[
 R=k[x_1^{\pm1},\ldots,x_n^{\pm1}]
\]

and let `U` belong to `GL_n(Z)`.  Monomial substitution defines a ring
automorphism `alpha_U` of `R`.  It has three elementary but decisive
properties:

1. it bijects ideals and preserves primality, radicality, codimension and
   the minimal number of generators;
2. it sends distinct exponent vectors to distinct exponent vectors, so it
   preserves the coefficient multiset and every placewise coefficient
   height;
3. its inverse is `alpha_(U^{-1})`, so pullback after target transport is
   exactly the identity.

Thus for `C=phi_U(B)` one has, up to the convention for `U` versus its
transpose,

\[
                         I(C)=\alpha_{U^{-1}}(I(B)),
 \qquad \alpha_U(I(C))=I(B).                                \tag{2.1}
\]

Every allegedly new target generator is therefore the transport of a
unique element of the original ideal.  Matrix norm alone supplies no lower
bound for its degree after cancellation.

## 3. Uniform hypersurface theorem

### Theorem 3.1

Let `B` be a reduced irreducible hypersurface in `T=G_m^n`, with primitive
irreducible Laurent equation `f`, and let `C=phi_U(B)` for any
`U in GL_n(Z)`.  Then:

1. `I(C)=(g)`, where `g=alpha_(U^{-1})(f)` up to a nonzero scalar and a
   Laurent monomial;
2. `g` and `f` have the same coefficient multiset and exactly the same
   coefficient height at every place;
3. `alpha_U(g)=f` up to a Laurent unit, so the actual post-cancellation
   amplification of the reduced defining equation is one;
4. every equation `H` vanishing on `C` is `H=gK`; after pullback it is
   `f alpha_U(K)`.  If `H` has the same reduced zero set and is itself
   reduced and irreducible, then `K` is a Laurent unit.

The proof is immediate from (2.1) and the fact that the Laurent polynomial
ring is a unique factorization domain.  The Newton-polytope identity

\[
 \operatorname {Newt}(\alpha_U(H))
 =\operatorname {Newt}(f)+
   \operatorname {Newt}(\alpha_U(K))                         \tag{3.1}
\]

also shows exactly where any genuine post-cancellation degree can come
from: it is an extra factor.  For one equation that factor gives an extra
component (or a nonreduced power), rather than a better equation of the same
reduced hypersurface.

The theorem applies separately to every power image `B_r=[r]B` that is an
irreducible hypersurface.  If `f_r` is its primitive reduced equation, then
an arbitrary `r`-dependent unimodular shear preserves the complete
placewise height ledger of `f_r` and pulls back to `f_r`.  Hence the
hypersurface shear route cannot turn an `Omega(r)` normalized-height wall
into little-oh by using the large target degree.

### Example 3.2: apparent degree which cancels

For

\[
 B: f(x,y)=x+y-1=0,
 \qquad (z_1,z_2)=(xy^Q,y),                                  \tag{3.2}
\]

a polynomial representative of the target equation is

\[
                  g_Q(z_1,z_2)=z_1+z_2^{Q+1}-z_2^Q.          \tag{3.3}
\]

Its ordinary target degree is `Q+1`, but

\[
                  g_Q(xy^Q,y)=y^Q(x+y-1).                   \tag{3.4}
\]

The factor `y^Q` is a unit on the torus.  Thus the target degree growth is a
coordinate artifact and the actual amplification is one.

## 4. Exact higher-codimension counterexample

Expected codimension inside the torus does not prevent artificial high
degrees.  In

\[
 R=\mathbf Q[x^{\pm1},y^{\pm1}],
 \qquad f=x-a,quad g=y-b,
\]

put `t=x^Q` and

\[
 M_Q=\begin{pmatrix}t&t^2+1\\1&t\end{pmatrix},
 \qquad \det M_Q=-1.                                        \tag{4.1}
\]

Define

\[
 \binom{h_1}{h_2}=M_Q\binom f g,
\]

so

\[
 h_1=t f+(t^2+1)g,
 \qquad h_2=f+t g.                                          \tag{4.2}
\]

Because `M_Q` is invertible over the Laurent ring,

\[
                         (h_1,h_2)=(f,g)                     \tag{4.3}
\]

scheme-theoretically.  The two equations are a regular sequence and cut
the same codimension-two point exactly in the torus.  Nevertheless

\[
                         \deg h_1=2Q+1,
 \qquad                 \deg h_2=Q+1,                       \tag{4.4}
\]

while their coefficients are bounded by `max(1,|a|,|b|)` independently of
`Q`.

There is a moving-height version.  Take `a=2^r`, `b=3^r`.  Both coefficient
heights are `O(r)`, while choosing `Q=Q_r` gives the formal ratios
`O(r/Q_r)`.  Yet the ordinary Bezout product is

\[
                         (2Q_r+1)(Q_r+1),                    \tag{4.5}
\]

whereas the point has degree one.  The packet is therefore violently
inefficient.  Its homogenizations acquire boundary/base-locus excess; the
large degrees do not represent new transverse intersection information.

This example distinguishes two phenomena:

* Example 3.2 is a transported reduced generator and has actual
  post-cancellation amplification one;
* (4.2) consists of genuinely different high-degree generators of the same
  fixed ideal and has large actual degrees, but the gain is purchased by an
  equally large and redundant Bezout ledger.

It also disproves any proposed theorem saying that exact generation,
regular-sequence status, or expected codimension *inside the torus* forces
bounded generator degree.

## 5. What can be proved with compactified properness

There is a clean conditional closure in projective space.  Let the closure
of a codimension-`c` variety `B` be the complete scheme-theoretic
intersection of hypersurfaces of degrees `delta_1,...,delta_c`, with no
other component and no boundary excess.  Projective Bezout gives

\[
                         \deg B=\prod_{j=1}^c\delta_j.        \tag{5.1}
\]

Consequently an efficient packet with product `O(deg B)` cannot hide an
unbounded post-cancellation factor.  In a toric compactification the
corresponding statement uses the mixed intersection number of the divisor
classes (or mixed volumes of their Newton polytopes), together with a
no-boundary-excess/nondegeneracy hypothesis.

This is a real theorem once those hypotheses are supplied, but those
hypotheses are exactly what the counterexample violates.  They do not follow
from expected codimension in the open torus.  Nor do they give a uniform
lower bound in terms of `||U||`: Example 3.2 has unbounded `||U||` and actual
amplification one.

For a general higher-codimension `B_r`, the still-missing uniform input is
therefore not

\[
                   \text{large shear}\Rightarrow
                   \text{large pullback degree},
\]

which is false.  It must instead be a statement of the form

\[
 \begin{array}{c}
 \text{all pulled-back generators have a genuine large mixed degree}\cr
 +\ \text{exact component isolation}\cr
 +\ \text{uniform boundary nondegeneracy}
 \end{array}
 \Longrightarrow
 \text{a proportionally large mixed intersection budget}.  \tag{5.2}
\]

## 6. Verdict

The bounded-kernel unbounded-shear window is now closed for reduced
irreducible hypersurfaces.  In higher codimension, a matrix-norm lower bound
is impossible, and even exact expected-codimension Laurent generators admit
the explicit counterexample (4.2).  The viable quantitative target must
measure actual pulled-back Newton polytopes and exclude compactification
boundary excess.  Without that extra hypothesis, apparent normalized-height
dilution can be manufactured algebraically but is never an efficient Chow
packet.

Run

    python tools/check-note1901-unbounded-shear-hypersurface.py

