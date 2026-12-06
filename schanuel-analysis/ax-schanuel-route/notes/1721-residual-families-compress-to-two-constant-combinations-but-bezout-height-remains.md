# Note 1721. Residual families compress to two constant combinations, but Bezout height remains

## 1. A sharp subcover bound in one variable

Let `K` be an infinite field and let `h_1,...,h_m in K[Theta]` be nonzero
polynomials of degree at most `D`.  Put

\[
 g=\gcd(h_1,\ldots,h_m),\qquad a=\deg g.                   \tag{1.1}
\]

There is a subfamily of at most

\[
 \boxed{D-a+1}                                             \tag{1.2}
\]

original polynomials with the same gcd.  Start with any nonzero member and
add a polynomial only when it strictly decreases the current gcd after
division by `g`.  Every addition lowers its degree at least once, so at most
`D-a` additions occur.

The bound is sharp.  For `D+1` distinct linear primes `p_i`, the polynomials

\[
 h_i=\prod_{k\ne i}p_k                                    \tag{1.3}
\]

have unit gcd, while every proper subfamily has a nonconstant gcd.

Applied to Note 1720, this proves that the normalized Pluecker residual ideal
can always be witnessed by finitely many original charts with a bound linear
in their maximum `Theta`-degree.  It does not select adjacent or
layer-separated charts and says nothing about arithmetic height.

## 2. Two constant combinations suffice

After replacing the family by the subcover, divide by `g` and write the
result as `f_1,...,f_s`, with unit gcd and degree at most `d=D-a`.  Choose a
nonzero member

\[
 F=f_1.                                                     \tag{2.1}
\]

For every distinct root `tau` of `F`, the vector
`(f_1(tau),...,f_s(tau))` is nonzero.  Hence the coefficient vectors `b` for
which

\[
 G=\sum_{i=1}^s b_i f_i                                   \tag{2.2}
\]

vanishes at `tau` form a proper hyperplane.  There are at most `d` such
hyperplanes, so their union cannot cover `K^s`.  Thus `b` can be chosen with

\[
 \gcd(F,G)=1.                                               \tag{2.3}
\]

If `K` contains the rationals, the coefficients can be chosen from
`{0,1,...,d}`.  Indeed, a proper hyperplane contains at most
`(d+1)^{s-1}` points of this grid; the union of at most `d` hyperplanes has
strictly fewer than `(d+1)^s` points.  Therefore each `b_i` has bit length
`O(log(d+2))`.

Returning the common factor, two constant combinations of the original
residuals have gcd exactly `g`.  For normalized cofactor lifts `c_i` of
Note 1720, the same constants give two genuine kernel vectors

\[
 c_F, c_G\in\ker A,qquad vc_F=gF,quad vc_G=gG.             \tag{2.4}
\]

Thus an arbitrarily large residual family can be compressed to two kernel
vectors without a coefficient-height loss proportional to the number of
charts.

## 3. Why this is not yet a short lift

To obtain residual `g` one still needs

\[
 U F+V G=1.                                                 \tag{3.1}
\]

Euclid gives `deg U<deg G` and `deg V<deg F`, but generic Sylvester bounds
permit

\[
 h(U),h(V)=O\bigl(d(B+\log(d+2))\bigr)                     \tag{3.2}
\]

when `F,G` have height `B`.  This is exactly the multiplicative loss that the
Hermite argument is trying to avoid.  Constant-combination compression
solves the number-of-generators problem, not the Bezout-height problem.

The loss is genuinely unavoidable for general pairs.  Take

\[
 F=\Theta^d,\qquad G=1-H\Theta,qquad H\in\mathbf Z,\ H>1. \tag{3.3}
\]

Every identity `UF+VG=1`, reduced modulo `Theta^d`, forces

\[
 V\equiv1+H\Theta+\cdots+H^{d-1}\Theta^{d-1}
 \pmod{\Theta^d}.                                          \tag{3.4}
\]

Thus one coefficient of `V` has size at least `H^{d-1}`.  The input height
is `log H`, while every certificate has height at least
`(d-1)log H`.  An additive bound is therefore impossible without using the
special Hermite relations among the two compressed residuals.

The structured target is now only a **two-residual** theorem: choose the
constant combinations so that the resultant/Euclidean certificate exploits
the high--low layer gap or the Pascal displacement and has additive height
`O(T log T+poly(r)log r)`.

## 4. A fixed adjacent star need not detect the global ideal

Pluecker incidence does not imply that the borders of one selected old chart
already generate the global residual ideal.  Over `K[Theta]`, take

\[
 A=\begin{pmatrix}
 1&1&0&0\\0&\Theta&1&0
 \end{pmatrix},qquad v=(0,0,0,1).                          \tag{4.1}
\]

The old maximal-minor divisor is one, and the augmented minor on columns
`{1,3,4}` is one.  Hence the global normalized residual ideal is the unit
ideal.  But for the old base `B={1,2}`, its two border minors are

\[
 \det(A;v)_{123}=0,qquad \det(A;v)_{124}=\Theta,           \tag{4.2}
\]

so its entire adjacent star generates only `(Theta)`.  Modulo `Theta`, this
base loses old rank; switching to the adjacent old base `{1,3}` repairs it.

This is exactly the phenomenon at a nonzero root of the unit factor of a
high--low chart determinant.  Incidence identities permit chart switching,
but a proof still has to select enough switches and control their heights.
There is no purely matroidal theorem that one fixed layer-separated star is
enough.

## 5. Consequence for the Hermite residual lift

For the two-node box, the degree estimate of Note 1720 gives an abstract
`O(Tr)` original-chart subcover, followed by the two-combination compression
above.  The remaining gap has therefore narrowed to:

1. select/compress charts while retaining the high--low height bounds for
   their normalized cofactor vectors;
2. prove an additive-height Bezout identity for the resulting two residuals.

The first task is not automatic because the gcd-decreasing charts can be
root-dependent and need not remain in one layer-separated star.  The second
is not implied by small coefficients in the constant compression.

No short Bezout theorem or Schanuel consequence is claimed.

## 6. Exact checker

`tools/check-two-residual-compression.py` verifies the sharp subcover family,
constructs a small-grid two-combination certificate exactly, and checks the
sharp generic Bezout-height loss and the fixed-star counterexample
(4.1)--(4.2).
