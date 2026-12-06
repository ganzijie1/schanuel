# Note 1638. Shmelev's six-target approximation theorem does not fire from one anchored relation

## 1. The question

Assume, for contradiction, that

\[
 \lambda=\log\beta,\qquad \theta=\beta^\alpha=e^{\alpha\lambda},
 \qquad
 \operatorname{trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\lambda,\theta)=1,              \tag{1.1}
\]

where \(\beta\ne0,1\) and the irrational \(\alpha\) are algebraic.  A. A.
Shmelev's 1994 paper proves a striking simultaneous-approximation theorem
for three logarithms of algebraic numbers together with their three
algebraic powers.  Does (1.1) trigger that theorem and contradict the
hypothetical relation?

The answer is no with the presently available input.  Shmelev requires six
coordinates to be approximated simultaneously at the scale

\[
                     \exp\!\left(-W^{40}/\log^2W\right),       \tag{1.2}
\]

whereas (1.1) puts only the specified pair \((\lambda,\theta)\) in a
transcendence-degree-one function field.  The standard function-field
Dirichlet/entropy construction for the other four coordinates has only a
quadratic complexity exponent, \(\exp(-O(W^2))\).  A higher-dimensional
algebraic-direction packet does not supply the missing three algebraic bases:
the algebraic-character lattice in the surviving minimal case has rank at
most one.

The paper therefore provides a genuine six-coordinate exclusion theorem,
but no positive quantitative gain for the current two-coordinate anchor.

## 2. Exact statement of Shmelev's theorem

Shmelev fixes a transcendental number \(t\), writes

\[
                  \mathbf Q_1=\mathbf Q(t),             \tag{2.1}
\]

and lets \(E=\mathbf Q_1^*\) be a fixed finite algebraic extension of
\(\mathbf Q(t)\).  After choosing an integral primitive element
\(\omega\), every \(x\in E\) is represented as

\[
 x=\frac{D_0+D_1\omega+\cdots+D_{\nu-1}\omega^{\nu-1}}{D},
 \qquad D,D_i\in\mathbf Z[t].                            \tag{2.2}
\]

For \(G\in\mathbf Z[t]\), its complexity is

\[
 v(G)=\deg G+\log H(G)+1,                               \tag{2.3}
\]

and \(v(x)\) is the maximum of these complexities over the reduced data in
(2.2).

Let \(a_1,a_2,a_3\) be algebraic numbers such that chosen logarithms
\(\log a_1,\log a_2,\log a_3\) are linearly independent over \(\mathbf Q\),
and let \(\gamma\) be algebraic irrational.  Put

\[
 \delta_j=\log a_j,\qquad
 \delta_{3+j}=a_j^\gamma\qquad(1\le j\le3).             \tag{2.4}
\]

For \(\eta_i\in E\) and \(W=\max_i v(\eta_i)\), Shmelev proves that

\[
 \sum_{i=1}^{6}|\delta_i-\eta_i|
 <\exp(-W^{40}\log^{-2}W)                              \tag{2.5}
\]

has only finitely many six-tuples in \(E^6\).  This is exactly the theorem
on pp. 122--123 of the Russian original.  The proof sets
\(N=W^3\), \(N_1\asymp N^{13/7}\log^{1/2}N\), and
\(N_2\asymp N^{71/40}\), then uses a three-dimensional logarithmic grid and
high Hermite multiplicity.  Its conclusion is finiteness of exceptionally
good approximations, not a bare algebraic-independence assertion.

Primary source: A. A. Shmelev,
[*On a simultaneous approximation of logarithms and algebraic powers of
algebraic numbers*](https://www.mathnet.ru/eng/mzm2231), *Mat. Zametki* 56:1
(1994), 122--134; the
[full text](https://www.mathnet.ru/links/b88c91aee54f6516b4813b34bd924cb2/mzm2231.pdf)
states (2.1)--(2.5) and the proof parameters explicitly.

## 3. The contradiction field does fit the field-theoretic input

The notation \(\overline{\mathbf Q}(\lambda,\theta)\) in (1.1) is not
itself a finite extension of \(\mathbf Q(t)\), since its constant field is
infinite.  This is not the main obstruction.  Choose a number field \(K\)
containing \(\alpha,\beta\) and the coefficients of a relation
\(P(\lambda,\theta)=0\), and put

\[
                         E_0=K(\lambda,\theta).        \tag{3.1}
\]

Then \(E_0/\mathbf Q\) is finitely generated of transcendence degree one.
For a suitable transcendence basis element \(t\in E_0\), it is a finite
extension of \(\mathbf Q(t)\), so it is a legitimate Shmelev field after
fixing an integral primitive-element model.  In particular,

\[
                          \lambda,\theta\in E_0.       \tag{3.2}
\]

Thus the finite-extension condition can be met.  The failure is in producing
six approximants at (2.5), not in Noether normalization.

## 4. Only two of the six targets are controlled

Set

\[
                  a_1=\beta,\qquad \gamma=\alpha.     \tag{4.1}
\]

Then

\[
                  \delta_1=\lambda\in E_0,qquad
                  \delta_4=\theta\in E_0.             \tag{4.2}
\]

One can choose algebraic \(a_2,a_3\) so that the three logarithms are
\(\mathbf Q\)-linearly independent.  If \(\beta\) is not torsion, choose
two algebraic numbers which, together with \(\beta\), are multiplicatively
independent modulo roots of unity and use compatible branches.  If \(\beta\)
is a root of unity, then \(\lambda\in2\pi i\mathbf Q\); two distinct positive
rational primes work, by separating real and imaginary parts and using their
multiplicative independence.  But (1.1) gives no membership or approximation
statement for

\[
          \log a_2,\quad\log a_3,\quad a_2^\alpha,
          \quad a_3^\alpha.                            \tag{4.3}
\]

Putting the two known entries exactly equal to their targets does not itself
contradict Shmelev.  It leaves four coordinates to approximate, and the
theorem permits finitely many solutions, including a fixed exact tuple.
One needs infinitely many *distinct* tuples with \(W\to\infty\) satisfying
(2.5).

This logical point matters: Shmelev's theorem does not say that the six
targets cannot all belong to a transcendence-degree-one field.  It says that
they cannot admit infinitely many approximations of the specified extreme
quality relative to his complexity.

## 5. The function-field Dirichlet scale is quadratic, not fortieth power

The complexity ball for one polynomial

\[
 G(t)=\sum_{j=0}^{m}g_jt^j,qquad m+\log H(G)\le W,    \tag{5.1}
\]

contains at most

\[
 (2H+1)^{m+1}
 =\exp\bigl(O(m\log H+m)\bigr)                        \tag{5.2}
\]

elements.  Since

\[
                 m\log H\le (m+\log H)^2/4\le W^2/4, \tag{5.3}
\]

the logarithmic entropy is \(O(W^2)\).  A fixed extension degree \(\nu\),
the \(\nu\) numerator polynomials, and one denominator change only the
constant:

\[
       \#\{x\in E_0:v(x)\le W\}\le\exp(C_{E_0}W^2)   \tag{5.4}
\]

after imposing any fixed bounded-value and normalization conditions needed
to make the count finite.

Even under the optimistic assumption that the bounded-complexity values are
distributed well enough around the prescribed target, a pigeonhole or volume
argument in one complex coordinate has only the information-theoretic
resolution

\[
                         \exp(-C W^2).                 \tag{5.5}
\]

For the four missing complex coordinates, taking independent numerators or
a common denominator changes constants and the real ambient dimension
(from two to eight), but not the power of \(W\): even an optimistic
simultaneous Dirichlet scale is only

\[
             \sum_{i\in\{2,3,5,6\}}|\delta_i-\eta_i|
                         <\exp(-C'W^2).                \tag{5.6}
\]

Here “only” is an entropy ceiling on what the standard coefficient-counting
method can force; inhomogeneous approximation to a prescribed complex target
may be worse if the values are not suitably distributed.  It is not a lower
bound forbidding a particular Liouville-type target from having exceptional
approximants.  Obtaining such exceptional approximants for the four special
values in (4.3) would be a new theorem, not a consequence of (1.1).

Comparison with (2.5) gives the exact scale gap

\[
 \frac{W^{40}/\log^2W}{W^2}
                  =\frac{W^{38}}{\log^2W}\longrightarrow\infty. \tag{5.7}
\]

Since \(\exp(-CW^2)\) is vastly larger than
\(\exp(-W^{40}/\log^2W)\), ordinary function-field Dirichlet approximation
does not enter the forbidden range.

## 6. Three algebraic bases cannot be extracted from the radial packet

Could a higher-dimensional algebraic direction provide the required
\(a_1,a_2,a_3\)?  In the surviving radial setup one has

\[
        x_i=\rho_i\lambda,qquad b_i=e^{x_i},qquad
        \rho_i\in\overline{\mathbf Q},                 \tag{6.1}
\]

but the \(b_i\) are generally transcendental.  A Shmelev base must itself be
algebraic.  Algebraic bases obtainable as characters of this packet are
indexed by

\[
 L_{\rm alg}=\{m\in\mathbf Z^n:b^m\in\overline{\mathbf Q}^{\times}\}.
                                                               \tag{6.2}
\]

Notes 1610--1611 prove, using the algebraic direction and
Gel'fond--Schneider, that

\[
                           \operatorname{rank}L_{\rm alg}\le1. \tag{6.3}
\]

Three \(\mathbf Q\)-independent logarithms of algebraic character values
would require three independent character directions, hence rank at least
three.  This contradicts (6.3).  Taking rational powers of the single base
does not help: their logarithms lie in the span of \(\lambda\) and the period
\(2\pi i\), of dimension at most two, and the corresponding powers remain
algebraic over \(\theta\).

Choosing two unrelated algebraic bases externally restores the
three-logarithm hypothesis but returns exactly to the four uncontrolled
targets (4.3).  Conjugating \(\beta\) also does not transport the anchored
relation, by Note 1636.

## 7. What would make Shmelev useful

There are two precise sufficient additions.

1. Construct, for fixed algebraic \(a_2,a_3\), infinitely many elements of
   \(E_0\) simultaneously approximating all four values in (4.3) with error
   \(\exp(-W^{40}/\log^2W)\).  Shmelev would then contradict (1.1).
2. Find three algebraic bases with independent logarithms for which all six
   targets inherit a common high-quality approximation packet from the
   assumed relation, with Shmelev's exact height \(v\) controlled.

The first requires improving the uniform function-field entropy exponent
from \(2\) to \(40\) for these special targets.  The second is incompatible
with the current algebraic-character rank bound unless a genuinely new
source of algebraic bases is found.  Neither is supplied by the relation
\(P(\lambda,\theta)=0\).

## 8. Verdict

Shmelev's theorem is relevant but does not advance the current proof
unconditionally.  It gives a powerful target-side exclusion once a
six-coordinate superapproximation packet already exists.  Our contradiction
hypothesis controls two coordinates exactly, ordinary function-field
Dirichlet approximation controls the other four only on the
\(\exp(-O(W^2))\) scale, and the high-dimensional algebraic-direction packet
cannot furnish three independent algebraic bases.  The net positive gain is
therefore **zero at present**; the audit instead isolates a new, much stronger
conditional bridge with an exact missing exponent of \(38\) (up to
\(\log^2W\)).
