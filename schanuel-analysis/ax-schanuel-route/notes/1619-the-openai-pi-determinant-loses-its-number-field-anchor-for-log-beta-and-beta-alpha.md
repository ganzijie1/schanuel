# Note 1619. The OpenAI pi determinant loses its number-field anchor for log beta and beta to the alpha

## 1. Scope and status

This note audits the September 24, 2026 OpenAI Math Release preprint
*The irrationality exponent of pi is 2* against the target

\[
 x=\log\beta,\qquad y=\beta^\alpha=e^{\alpha x},\qquad
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(x,y)=2,                         \tag{1.1}
\]

where a nonzero branch of the logarithm is fixed,
\(\beta\in\overline{\mathbf Q}^{\times}\setminus\{1\}\), and
\(\alpha\in\overline{\mathbf Q}\setminus\mathbf Q\).

The source is a 2026 preprint and its proof is not treated here as an
independently established theorem.  The present result is an interface audit:
even granting every theorem in that manuscript, its determinant does not
presently prove (1.1).  This note neither proves nor disproves Schanuel's
conjecture or Gel'fond's algebraic-independence conjecture.

There is also a local source-integrity issue.  The file named
`literature/products-two-logs-2611.00703.pdf` is not parseable by the local
PDF extractor, and arXiv:2611.00703 is in fact *The e-Property for Quantum
Markov Semigroups*, not a paper about products of logarithms.  It is therefore
excluded from the mathematical evidence below.  The extraction in this note
uses the readable LaTeX sources under the OpenAI preprint directory.

The manuscript's method is best described as a weighted multivariate
Hermite--Pade determinant, rather than as a classical one-variable Pade
fraction.  It has four logically separate parts:

1. separated-weight jet interpolation supplies a nonzero square minor;
2. rational approximants to pi put that minor in a fixed number field and
   permit explicit denominator clearing;
3. translation to the exact period \(2\pi i\) makes entries exponentially
   close to holomorphic test rows;
4. repeated Taylor degrees force a collision saving which exceeds the
   arithmetic lower bound.

Only items 1 and 4 survive formally at a general transcendental anchor.

## 2. The exact interpolation object

Assume, for contradiction in the preprint, that a fixed \(\nu>2\) admits
arbitrarily good rational approximants

\[
 \left|\pi-\frac{p_i}{q_i}\right|\le q_i^{-\nu},
 \qquad w_i=\lceil\log q_i\rceil,
 \qquad r_i=\frac{2ip_i}{q_i}.                         \tag{2.1}
\]

Put \(\omega=2\pi i\), choose \(0\le j<K\), and use centers
\(c_{ji}=jr_i\).  With

\[
 T_i=\left\lceil\frac{F_0w_i}{v_0}\right\rceil,
 \qquad
 G_i(t)=\sum_{1\le k<T_i}\frac{(-1)^{k+1}}{k}t^k,    \tag{2.2}
\]

the columns are weighted monomials

\[
 P(Y,X)=Y^hX^\gamma,qquad w_0h+w\gamma\le H,         \tag{2.3}
\]

and the rows are triples \(\rho=(j,s,\delta)\) satisfying

\[
 v_0s+\frac{w\delta}{\theta}<H.                       \tag{2.4}
\]

The matrix entry is the coefficient of \(t^su^\delta\) in

\[
 P\bigl(1+t,jr_1+G_1(t)+u_1,\ldots,
              jr_m+G_m(t)+u_m\bigr).                 \tag{2.5}
\]

The separated-weight interpolation theorem says that, after choosing the
coordinate weights successively and taking sufficiently large divisible
\(H\), this jet map is surjective.  Its hypotheses are

\[
 K\theta^m<1,qquad K\frac{w_0}{v_0}\theta^m<1,       \tag{2.6}
\]

together with coordinatewise distinct centers.  Consequently a square
minor \(\Delta_H\ne0\) using every row exists.  If its size is \(M\), set

\[
 \bar b=\frac1{MH}\sum_{\rho=(j,s,\delta)}w\delta.
\]

Then

\[
 M\sim\frac{K\theta^mH^{m+1}}
 {(m+1)!v_0\prod_iw_i},
 \qquad 0\le\bar b\le\theta.                         \tag{2.7}
\]

This part is geometric.  The theorem even makes its weight thresholds
independent of the locations of the interpolation points.  It can therefore
be reused at many complex configurations, including one built around
\((x,y)\).  Surjectivity alone, however, says nothing about the arithmetic
field or height of the resulting minor.

## 3. The arithmetic lower bound is the first indispensable anchor

Let

\[
 L_i=\operatorname {lcm}(1,\ldots,T_i-1),
 \qquad
 D_H=\prod_iL_i^{\lfloor H/w_i\rfloor}.               \tag{3.1}
\]

Scale the column \(Y^hX^\gamma\) by \(\prod_iq_i^{\gamma_i}\)
and the row indexed by \(\delta\) by
\(\prod_iq_i^{-\delta_i}\).  Two exact facts then meet:

\[
 q_i j r_i=2ijp_i\in\mathbf Z[i],
 \qquad [t^k]G_i(t)\in L_i^{-1}\mathbf Z.             \tag{3.2}
\]

Thus multiplying every scaled entry by \(D_H\) gives a matrix over
\(\mathbf Z[i]\).  Since the chosen determinant is nonzero, the resulting
Gaussian integer has absolute value at least one.  The preprint packages the
denominator and row/column scales into

\[
 E_{\rm ar}=
 \frac{(4\log2)F_0m}{v_0}
 +(4\log2)\sum_i\frac1{w_i}
 +\frac{\theta}{w_*},                                 \tag{3.3}
\]

and obtains

\[
 \frac{\log|\Delta_H|}{MH}
 \ge -(1-\bar b)-E_{\rm ar}.                          \tag{3.4}
\]

This is the product-formula step in its concrete form.  It is not merely a
formal assertion that a determinant is nonzero: after scaling, it is a
nonzero algebraic integer in a fixed number field.  A general number-field
version could replace \(\mathbf Q(i)\) and \(\mathbf Z[i]\), but it still
requires every entry to be algebraic and requires all finite-place costs to
be bounded.

## 4. Exact period translation and the analytic upper bound

For a column polynomial \(P\), define

\[
 f_{a,P}(z)=[u^a]P(e^z,z+u_1,\ldots,z+u_m).           \tag{4.1}
\]

For \(P=Y^hX^\gamma\), this is explicitly

\[
 f_{a,P}(z)=\binom\gamma a e^{hz}z^{|\gamma|-|a|}
\]

when \(a\le\gamma\), and zero otherwise.  Write

\[
 \epsilon_i=j(r_i-\omega),
 \qquad \tau_i(t)=G_i(t)-\log(1+t).                  \tag{4.2}
\]

The torsion identity

\[
 e^{j\omega}=1                                       \tag{4.3}
\]

translates every original row exactly into test rows formed from

\[
 [t^\ell]f_{a,P}\bigl(j\omega+\log(1+t)\bigr).       \tag{4.4}
\]

The scalar multiplying such a row has the estimate

\[
 |\xi|\le
 \exp\{-\nu w(a-\delta)+HE_{\rm tr}\},              \tag{4.5}
\]

where

\[
 E_{\rm tr}=\frac\nu{F_0}+\frac{\log2}{v_0}
 +\frac{\log4+\log(2K)+\nu}{w_*}.                   \tag{4.6}
\]

Now group test rows by the transverse index \(a\), and Taylor-expand each
\(f_{a,P}\) in degree \(d\).  Two rows with the same pair \((a,d)\) are
identical coefficient rows, so their determinant contribution vanishes.
If a group has \(n_a\) rows, all nonzero terms therefore pay at least

\[
 \sum d\ge\sum_a\binom{n_a}{2}.                      \tag{4.7}
\]

Cauchy's estimate turns this combinatorial fact into

\[
 |\det T|\le
 \exp\left\{-\frac{\log2}{4}\sum_an_a^2
       +MH(E_{\rm hol}+\rho_H)\right\},              \tag{4.8}
\]

where \(\rho_H\to0\) and

\[
 E_{\rm hol}=\frac{100K}{w_0}+\frac{\log2}{v_0}
              +\frac{\log(200K)}{w_*}.               \tag{4.9}
\]

This collision mechanism is portable.  It depends on holomorphy, weighted
row counts, and antisymmetry of a determinant, not on pi itself.

## 5. The two-alternative gap

Introduce a transverse cutoff \(AH\) and a fraction \(\eta\).  If at least
\(\eta M\) rows have \(wa\le AH\), Cauchy--Schwarz and the bounded number of
groups give a collision saving.  Otherwise the rows with \(wa>AH\) give an
approximation saving from (4.5).  With

\[
 g=\nu\bigl(A(1-\eta)-\theta\bigr)-(1-\theta),
 \qquad
 L=\frac{\eta^2K\theta^m}{(m+1)v_0A^m},              \tag{5.1}
\]

the contradiction closes if

\[
 g>0,qquad E_{\rm ar}+E_{\rm an}<g,
 \qquad \frac{\log2}{4}L>1+E_{\rm ar}+E_{\rm an},  \tag{5.2}
\]

where \(E_{\rm an}=E_{\rm tr}+E_{\rm hol}\).

The parameter order matters.  The manuscript first chooses
\(0<\theta<A<B<1\), then \(C>1\), then takes

\[
 K=\lfloor C^m\rfloor,
 \qquad w_0=B^{-m},
 \qquad v_0=2K\theta^mw_0.                           \tag{5.3}
\]

It next takes \(m\) large, then \(F_0\) large, then successively chooses
very large approximation denominators \(q_i\), and only then sends
\(H\) to infinity.  In particular, the proof consumes an unlimited sequence
of approximants of exponent \(\nu>2\); interpolation does not manufacture
those approximants.

## 6. Attempted migration to log beta and beta to the alpha

Set \(x=\log\beta\) and \(y=e^{\alpha x}\).  Suppose, toward the target,
that a nonzero polynomial \(F\in\overline{\mathbf Q}[X,Y]\) satisfies
\(F(x,y)=0\).  This hypothesis supplies an exact relation at one
transcendental point.  It does not supply the arithmetic data used in
Sections 3--5.

### 6.1 Exact centers lose the product formula

Using centers \(jx\) preserves

\[
 e^{jx}=\beta^j\in\overline{\mathbf Q},               \tag{6.1}
\]

but detecting the second coordinate introduces

\[
 e^{\alpha jx}=y^j.                                   \tag{6.2}
\]

The latter is transcendental by Gel'fond--Schneider already for \(j=1\).
The determinant consequently lies in
\(\overline{\mathbf Q}(x,y)\), not in a number field.  Nonvanishing in this
field gives no analogue of the Gaussian-integer inequality \(|N|\ge1\).
Taking a norm under the assumed algebraic relation only produces a norm over
the function field \(\overline{\mathbf Q}(x)\); evaluating that function at
the transcendental number \(x\) still has no Weil-height lower bound.

This is the first fatal failure.

### 6.2 Algebraic approximate centers lose the exponential coordinate

One may instead approximate \(x\) by algebraic or rational numbers \(r_i\).
Then the additive centers belong to a number field, but for nonzero algebraic
\(\alpha r_i\), Lindemann--Weierstrass gives

\[
 e^{\alpha r_i}\notin\overline{\mathbf Q}.            \tag{6.3}
\]

Thus the coordinate needed to see \(y\) again leaves every number field.
Approximating \(y\) independently does not help: no known theorem supplies
simultaneous algebraic approximants \((r_i,s_i)\) which are compatible with
\(s_i\approx e^{\alpha r_i}\), have controlled field degree and height, and
give an exponent large enough to beat the arithmetic loss.

### 6.3 Algebraic dependence supplies no irrationality-exponent packet

For pi, the contradictory hypothesis \(\mu(\pi)>2\) directly yields every
\(q_i\) in (2.1) with one fixed surplus \(\nu-2>0\).  The hypothesis
\(F(x,y)=0\) supplies no denominators \(q_i\), no estimate of the form
\(e^{-\nu w_i}\), and no counterpart of

\[
 \nu\bigl(A(1-\eta)-\theta\bigr)>1-\theta.            \tag{6.4}
\]

The exact zero \(F(x,y)=0\) cannot simply replace a small nonzero algebraic
determinant: an arithmetic lower bound applies only after nonvanishing has
been proved, while an identically zero auxiliary value has no lower bound.

### 6.4 Coefficient height fails in the opposite direction as well

If one imposes jets at the exact anchor \((x,y)\), the interpolation linear
system has transcendental entries, so a selected solution need not have
algebraic coefficients of controlled height.  If one insists from the start
on \(\overline{\mathbf Q}\)-coefficient auxiliary polynomials, the geometric
surjectivity theorem still proves a complex rank statement, but it does not
force high-order cancellation at this distinguished anchor with controlled
arithmetic coefficients.  These are two forms of the same missing
arithmetic specialization theorem.

### 6.5 Conjugates do not create a replacement packet

Algebraic conjugates of \(\alpha\) and \(\beta\) do not solve the problem.
An automorphism of \(\mathbf C/\overline{\mathbf Q}\) need not commute with
the analytic exponential or with the selected logarithm branch.  Hence the
relation \(y=e^{\alpha x}\) cannot be transported into a finite packet of
standard exponential anchors to which a number-field norm can be applied.

## 7. Portable and nonportable modules

The migration ledger is therefore:

| module | pi preprint | target pair | status |
|---|---|---|---|
| separated-weight jet surjectivity | yes | yes, over \(\mathbf C\) | portable |
| nonzero full-row minor | yes | yes, analytically | portable |
| collision from distinct Taylor degrees | yes | yes | portable |
| Cauchy holomorphic upper bound | yes | yes | portable |
| centers in one fixed number field | \(r_i\in\mathbf Q(i)\) | fails if both coordinates are retained | missing |
| controlled denominator clearing | explicit \(q_i,L_i,D_H\) | no analogue | missing |
| product-formula lower bound | Gaussian integer | determinant is transcendental/function-field valued | missing |
| small-error packet | follows from \(\mu(\pi)>2\) | not implied by \(F(x,y)=0\) | missing |
| positive exponent gap | \(\nu>2\) funds (5.2) | no available \(\nu\) | missing |

This also clarifies the role of interpolation determinants in the larger
project.  They are useful and the collision estimate is genuine, but neither
nonvanishing nor large multiplicity creates arithmetic height.  The method
becomes relevant to (1.1) only after an additional theorem supplies a family
of nonzero algebraic minors with controlled finite-place denominators and an
archimedean saving that beats their heights.

## 8. A precise positive replacement target

A sufficient new input would be an anchor-compatible packet indexed by
\(i\), consisting of number fields \(K_i\) of controlled degree and algebraic
data \((r_i,s_i)\in K_i^2\), such that

\[
 |r_i-x|+|s_i-y|\le e^{-\nu W_i},
 \qquad h(r_i)+h(s_i)\le cW_i,                         \tag{8.1}
\]

with controlled finite-place denominators, together with a strict inequality
in which the analytic saving \(\nu\) exceeds all degree and height costs.
Alternatively, one could replace the packet by a direct theorem asserting
two-sided nonzero estimates for algebraic auxiliary polynomials at \((x,y)\).

Neither statement follows from known algebraic dependence, Baker theory,
Gel'fond--Schneider, or the interpolation theorem in the pi preprint.  In
special modular CM cases, extra modular functions do provide an arithmetic
ambient system; Note 1621 records why that mechanism proves special pairs but
does not specialize to arbitrary \(\beta\).

## 9. Conclusion

The OpenAI pi argument contributes two reusable ideas to the Schanuel route:
separated-weight Hermite interpolation and a quadratic collision saving.
Its decisive arithmetic engine, however, is inseparable from rational
approximants whose centers remain in a fixed number field and whose error has
exponent \(\nu>2\).  For \((\log\beta,\beta^\alpha)\), retaining the second
coordinate moves the determinant outside every number field, while replacing
the anchor by algebraic approximants makes its exponential coordinate
transcendental.  Algebraic dependence supplies neither a substitute packet
nor a positive small-value exponent.

Accordingly, this route currently stops before the product-formula lower
bound, and even a hypothetical repair of that first break would still have to
produce the analogue of the positive gap (6.4).  The obstruction is not the
absence of a clever enough Ferrers determinant; it is the simultaneous lack
of a number-field anchor, controlled height, and a small-value surplus.
