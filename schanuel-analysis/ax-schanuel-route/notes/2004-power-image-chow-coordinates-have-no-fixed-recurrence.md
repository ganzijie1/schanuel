# Note 2004. Power-image Chow coordinates have no fixed recurrence

## 1. Verdict

The semigroup identity \([mn]V=[m]([n]V)\) and Note 1847's
quasi-polynomial degree formula do not make the Chow coordinates of
\([m]V\) exponential-polynomial functions of \(m\).  There are two separate
obstructions.

1. If \(\deg[m]V\) is unbounded, the cycles do not lie in one fixed Chow
   variety, and no common scalar normalization changes this.
2. Even after embedding all coefficient vectors in an infinite coefficient
   space and aligning them by distance from an edge, their projective
   coefficient ratios need not satisfy any fixed-order constant-coefficient
   recurrence.

The second obstruction already occurs for the free line

\[
 V:\quad x+y=1\subset\mathbf G_m^2.                    \tag{1.1}
\]

Consequently a coefficient normalization or fixed recurrence cannot compress
the positive-degree-growth Chow orbit to a one-dimensional algebraic family.
The positive exception is the zero-growth branch: for a torus coset
\(V=cH\), one has \([m]V=c^mH\), and its fixed-support coefficients are
finite sums of algebraic exponentials in \(m\).

## 2. The explicit power-image equation

Put \(X=x^m\), \(Y=y^m\).  Eliminating \(x=t\), \(y=1-t\) gives

\[
 H_m(X,Y)=\operatorname {Res}_t(t^m-X,(1-t)^m-Y).       \tag{2.1}
\]

The map \(t\mapsto(t^m,(1-t)^m)\) is generically one-to-one.  Indeed, if
\(t'=\zeta t\) and \(1-t'=\eta(1-t)\) with
\(\zeta^m=\eta^m=1\), then for a generic \(t\) the resulting linear equation
forces \(\zeta=\eta=1\).  Hence the resultant is, up to sign, the reduced
irreducible equation of \([m]V\), not a power of it.

At the boundary \(X=0\), the resultant specializes exactly to

\[
 \boxed{H_m(0,Y)=(1-Y)^m.}                             \tag{2.2}
\]

Thus, after normalizing the coefficient of \(Y^m\) to one, the coefficient
at distance \(j\) from that endpoint is

\[
                         (-1)^j\binom mj.              \tag{2.3}
\]

These are projective ratios: multiplying the whole Chow or implicit form by
an arbitrary scalar \(c_m\) does not alter them.

For a plane hypersurface, its defining form and its Chow form determine one
another by the standard incidence substitution.  Specializing the Chow form
to the coordinate-line pencil recovers (2.2).  Therefore a fixed recurrence
for normalized Chow coordinates would in particular give one for the
ratios (2.3).

## 3. Central coefficients are not exponential-polynomial

Take the central boundary coordinate.  On the even subsequence it is

\[
                         a_n=\binom{2n}{n}.             \tag{3.1}
\]

Its generating function is

\[
             A(z)=\sum_{n\ge0}a_nz^n=(1-4z)^{-1/2}.   \tag{3.2}
\]

A sequence over a characteristic-zero field satisfies a fixed-order
constant-coefficient linear recurrence if and only if its ordinary generating
function is rational.  The function in (3.2) is not rational: if
\(A=P/Q\), then

\[
                         (1-4z)P(z)^2=Q(z)^2,          \tag{3.3}
\]

but the valuation at \(z=1/4\) is odd on the left and even on the right.
This is impossible.

Hence \(a_n\), and therefore
\(\binom m{\lfloor m/2\rfloor}\), satisfies no fixed constant-coefficient
recurrence.  Equivalently it is not an exponential polynomial
\(\sum_iP_i(m)\alpha_i^m\).

This conclusion is invariant under common coefficient normalization because
the central-to-leading ratio is unchanged.  Allowing a separate normalization
for every coordinate would make the claim vacuous: dividing (2.3) by its own
binomial coefficient turns it into one.  Moreover that proposed normalizer
already contains the non-C-finite central-binomial obstruction, so it has not
compressed the Chow orbit into a fixed recurrence; it has merely encoded the
whole orbit in the normalization.

## 4. Why the degree recurrence is insufficient

Note 1847 proves

\[
 \deg([m]V)=rac1{m^s|\Phi[m]|}
   \sum_j\binom djm^j\delta_j(V).                     \tag{4.1}
\]

After splitting into residue classes modulo the exponent of \(\Phi\), this
is a polynomial in \(m\), hence is C-finite.  Formula (4.1) concerns only
intersection numbers, a finite numerical shadow of the Chow point.  The
example (1.1) has trivial stabilizer and \(\deg([m]V)=m\), while its
coefficient ratio (3.1) is not C-finite.  Thus

\[
 \boxed{\text{C-finite multidegrees do not imply C-finite Chow coordinates}.}
                                                               \tag{4.2}
\]

There is also no fixed finite-type algebraic curve containing the complete
orbit in a fixed Chow parameter space.  In any finite-type family under a
fixed projective polarization, cycle degrees are bounded on the finite set of
irreducible parameter components (and locally constant in a flat family).
The unbounded degree \(m\) already forbids such a family.  Passing to a
disjoint union of Chow varieties of all degrees does not create a
finite-type one-dimensional family.

This explains exactly why Note 1850 assumes a bounded-degree subsequence.
Note 1847 proves that such a subsequence exists only in the zero-growth
product branch.  Coefficient recurrences cannot bypass that hypothesis.

## 5. Exact positive boundary

If \(V=cH\) is a translate of a subtorus, then

\[
                         [m]V=c^mH.                   \tag{5.1}
\]

Choose fixed character equations for \(H\).  Their translated constants are
monomials \((c^u)^m\).  Every fixed-support coefficient is consequently an
algebraic exponential in \(m\), and finite collections satisfy one common
constant-coefficient recurrence whose characteristic roots are the finitely
many \(c^u\).

Thus the recurrence picture is not wholly false; it detects precisely the
already-understood coset/zero-growth branch.  In the positive-growth branch,
new coefficient positions continually enter, and even one projectively
invariant diagonal of the simplest free curve is non-C-finite.

## 6. Consequence for the Ax--Schanuel route

The proposed shortcut

\[
 \text{semigroup law} + \text{coefficient normalization}
 \Longrightarrow \text{one-dimensional Chow orbit}                \tag{6.1}
\]

is false.  It cannot supply ACE, the little-\(o\) Chow-height bound of
Note 1864, or the efficient Chow packet of Note 1866.  Those routes still
need exact standard-exponential equations with controlled normalized height;
the power-map recurrence only controls degree and support transport.

Run `python tools/check-note2004-power-chow-recurrence.py`.  The checker
computes the resultants, verifies (2.2), audits the central-binomial generating
function, and exhibits growing Hankel rank for the central sequence.
