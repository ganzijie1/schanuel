# Note 2013. Known logarithm measures stop before general \(TLM_2\)

## 1. Question and normalization

Note 2011 isolated the desired estimate.  Let

\[
 a=(a_1,\ldots,a_n),\qquad e^{a_i}=\beta_i\in\overline{\mathbf Q}^*,
\]

with the \(a_i\) linearly independent over \(\mathbf Q\).  For fixed
\(r=d-1\), \(TLM_r\) asks for an effective lower bound

\[
 0\ne P(a),\quad\deg P\le r
 \quad\Longrightarrow\quad
 -\log|P(a)|\le\Phi_{a,K,r}(h(P)).                         \tag{1.1}
\]

This is a linear-form estimate in the finite list

\[
 \mathcal M_r(a)=\{a^\nu:|\nu|\le r\},\qquad
 |\mathcal M_r|=\binom{n+r}{n}.                            \tag{1.2}
\]

Here \(h(P)\) is logarithmic coefficient height.  The issue is whether the
classical Philippon--Nesterenko--Waldschmidt theory supplies (1.1) for a
fixed \(r\ge2\).

It does not.  Fixed polynomial degree does not turn the unknown algebraic
independence of logarithms into a known linear-form theorem.

## 2. What is known unconditionally

### 2.1 Baker and Waldschmidt: \(TLM_1\)

For

\[
 P(X)=c_0+c_1X_1+\cdots+c_nX_n
\]

with algebraic coefficients, inhomogeneous Baker theory gives both
nonvanishing and an explicit lower bound.  Waldschmidt's authoritative
monograph and lecture notes develop interpolation determinants and
Philippon's zero estimate precisely to produce measures of **linear**
independence of logarithms.

Thus \(TLM_1\) is available.  Its coefficient-height dependence is linear
up to the familiar logarithmic and algebraic-data factors.  It does not
apply after replacing the variables by all products \(a^\nu\): those
products are not logarithms of algebraic numbers.

Primary/authoritative sources:

- M. Waldschmidt,
  [*Linear independence of logarithms of algebraic numbers*](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/LIL.pdf),
  Chapters 7--12;
- M. Waldschmidt,
  [*Diophantine Approximation on Linear Algebraic Groups*](https://link.springer.com/book/10.1007/978-3-662-11569-5).

### 2.2 Roy--Waldschmidt: a sharp qualitative quadratic exception

Roy and Waldschmidt prove the following structural theorem.  If a point
\(\lambda\in\mathcal L^n\), where
\(\mathcal L=\{\ell:e^\ell\in\overline{\mathbf Q}^*\}\), lies on the zero
locus of a **homogeneous** rational polynomial of degree at most two, then
either it lies in a rational linear subspace contained in that zero locus,
or

\[
 \operatorname {trdeg}_{\mathbf Q}
 \mathbf Q(\lambda_1,\ldots,\lambda_n)\ge2.                \tag{2.1}
\]

Consequently, in transcendence degree at most one, a nonzero homogeneous
quadratic cannot vanish on a \(\mathbf Q\)-linearly independent logarithm
tuple.

This is a genuine positive theorem, but it is not \(TLM_2\):

1. it is qualitative, not a height-dependent lower bound for a small
   nonzero value;
2. it assumes transcendence degree at most one;
3. it treats homogeneous rational quadrics, not arbitrary inhomogeneous
   polynomials with algebraic coefficients.

The third restriction is decisive.  The paper explicitly states that
removing homogeneity is unknown and would imply transcendence results such
as that of \(e^{\pi^2}\).

Source: D. Roy and M. Waldschmidt,
  [*Approximation diophantienne et independance algebrique de logarithmes*](https://www.numdam.org/item/ASENS_1997_4_30_6_753_0/),
Theorem 0.2 and the remark following its proof.

### 2.3 Why even general \(TLM_2\) is presently out of reach

Suppose \(e^{\pi^2}\) were algebraic and set

\[
 \lambda_1=i\pi,\qquad \lambda_2=-\pi^2.
\]

Then both \(\lambda_i\) are logarithms of algebraic numbers:
\(e^{\lambda_1}=-1\) and
\(e^{\lambda_2}=e^{-\pi^2}\).  They are \(\mathbf Q\)-linearly independent
and satisfy

\[
                   \lambda_2-\lambda_1^2=0.                \tag{2.2}
\]

The polynomial \(X_2-X_1^2\) has degree two but is not homogeneous.
Therefore a general qualitative \(TLM_2\) nonvanishing theorem would prove
the still-open transcendence of \(e^{\pi^2}\).  A fortiori, no general
quantitative \(TLM_2\) is currently known.

Homogenizing (2.2) gives \(X_0X_2-X_1^2\), but the extra coordinate
\(X_0=1\) is not a logarithm of an algebraic number because \(e\) is
transcendental.  Thus Roy--Waldschmidt's homogeneous theorem cannot be
invoked by formal homogenization.

## 3. What the Philippon and Nesterenko theorems actually provide

### 3.1 Philippon is a criterion, not a pointwise logarithm measure

Philippon's main criterion starts from a sequence of algebraic ideals or
polynomials with controlled degree and height, very small nonzero values,
and a local zero-dimensionality/isolation condition.  Under a strict
smallness inequality it rules out such a sequence or forces a lower bound
on transcendence degree.

It does not construct the auxiliary ideals for a prescribed logarithm
tuple.  Substituting a single Hermite determinant from Note 2011 omits the
essential hypotheses:

- a scale-indexed family;
- enough simultaneous equations to isolate the point locally;
- a proved nonzero small tail at the selected embedding.

Source: P. Philippon,
  [*Criteres pour l'independance algebrique*](https://www.numdam.org/item/PMIHES_1986__64__5_0/),
especially Theorem 2.11 and Corollary 0.6.

### 3.2 Nesterenko likewise needs two-sided auxiliary estimates

Nesterenko's sufficient criterion derives algebraic independence from a
sequence of integer polynomials for which upper and lower estimates at the
point are already available.  His ideal measures and differential
applications turn special functional constructions into independence
measures; they do not give (1.1) for arbitrary logarithms.

His theorem on algebraic powers proves independence rank for the special
tuple
\(\alpha^\beta,\alpha^{\beta^2},\ldots\), not for
\(\log\beta_1,\ldots,\log\beta_n\) or their monomials.

Primary sources:

- Yu. V. Nesterenko,
  [*A sufficient condition for algebraic independence of numbers*](https://www.mathnet.ru/eng/vmumm3515);
- Yu. V. Nesterenko,
  [*On algebraic independence of algebraic powers of algebraic numbers*](https://www.mathnet.ru/eng/sm2030);
- Yu. V. Nesterenko,
  [*Measures of algebraic independence of numbers and functions*](https://www.numdam.org/item/AST_1987__147-148__141_0/).

Thus Philippon and Nesterenko are acceptance theorems for a successful
auxiliary packet.  They do not fill Note 2011's missing lower-bound row.

## 4. Exact comparison with the Note 2011 height

For the multiplication-grid algebraic core, Note 2011 proves

\[
 \mathcal H_N=
 N\bigl(Q\log M+MUh(\beta)\bigr)+\log(N!)                 \tag{4.1}
\]

as an upper bound for determinant height.  If a hypothetical \(TLM_r\)
had the fixed-degree form

\[
 -\log|P(a)|\le C_{a,K,r}\bigl(h(P)+1\bigr),               \tag{4.2}
\]

then a selected analytic estimate
\(|P(a)|\le e^{-S_N}\) would need the strict slope surplus

\[
 S_N>C_{a,K,r}\bigl(\mathcal H_N+1\bigr).                  \tag{4.3}
\]

For fixed \(Q,U\) and \(M\asymp N\asymp R\),

\[
 \mathcal H_N=\Theta(R^2);
\]

if \(U\asymp R\), then

\[
 \mathcal H_N=\Theta(R^3).                                \tag{4.4}
\]

This comparison separates three situations:

| input | lower-bound slope against (4.1) | verdict |
|---|---:|---|
| Baker, \(r=1\) | effectively linear in coefficient height | usable only for DLL already linear |
| Roy--Waldschmidt homogeneous quadratic | qualitative nonvanishing only | no small-value slope |
| general fixed \(r\ge2\) | no unconditional \(\Phi\) known | slope unavailable |
| Philippon/Nesterenko criterion | conditional on a full auxiliary family | cannot be inserted as a lower bound |

Moreover, the unmodified Note 2011 multiplication determinant has no
selected gain \(S_N\): after extracting \(a^{\sum\nu}\), its algebraic core
is simply a nonzero generalized Vandermonde.  Thus its certified ratio is

\[
 \frac{S_N}{\mathcal H_N}=0,                              \tag{4.5}
\]

before any transcendence measure is applied.

## 5. Relation to the earlier repository audits

Notes 1633 and 1669 concern one-number measures such as
\(P(\beta^\alpha)\).  Their best verified general bounds have cubic cost
in the growing polynomial degree.  Note 1817 finds special logarithmic
improvements when resultant support width is small.  None is a
multivariable measure for

\[
 P(\log\beta_1,\ldots,\log\beta_n).
\]

Fixing \(r\) removes the degree-growth exponent from those ledgers, but it
does not repair the domain mismatch.  A theorem about one algebraic power
or one logarithm cannot be applied to an arbitrary algebraic linear form
in the products \(a^\nu\).

## 6. Verdict and smallest valid target

The literature gives:

- quantitative \(TLM_1\) by Baker's theory;
- a remarkable qualitative homogeneous-quadratic theorem in
  transcendence degree at most one;
- general algebraic-independence criteria conditional on auxiliary
  families;
- special independence measures for modular, differential, or
  algebraic-power tuples.

It does not give \(TLM_r\) for arbitrary fixed \(r\ge2\).  The first
missing case \(TLM_2\) already contains the open \(e^{\pi^2}\) problem.

The minimal new estimate remains exactly:

\[
 -\log|P(a)|\le C_{a,K,r}(h(P)+1)
 \quad(0\ne P,\ \deg P\le r),                             \tag{6.1}
\]

or any explicit substitute \(\Phi\) for which the Hermite selected gain
strictly exceeds \(\Phi(\mathcal H_N)\).  To use Philippon or Nesterenko,
one must first construct a scale-indexed, locally isolating algebraic
packet with two-sided value estimates.  The existing lattice determinant
does not do so.

Run

    python tools/check-note2013-tlm-literature-ledger.py

The checker audits monomial counts, the homogeneous/inhomogeneous boundary,
the \(e^{\pi^2}\) implication, and the quadratic/cubic height regimes.  It
does not verify the cited theorems or prove a new transcendence measure.
