# Note 1636. Galois conjugation does not propagate an anchored exponential relation

## 1. Question and answer

Fix a branch

\[
 \lambda=\log\beta\ne0,\qquad
 \beta\in\overline{\mathbf Q}^{\times}\setminus\{1\},\qquad
 \alpha\in\overline{\mathbf Q}\setminus\mathbf Q,
 \qquad \theta=e^{\alpha\lambda},                 \tag{1.1}
\]

and suppose that

\[
                  P(\lambda,\theta)=0,
 \qquad 0\ne P\in\overline{\mathbf Q}[X,Y].       \tag{1.2}
\]

Could conjugating \(\alpha,\beta\), changing the logarithm branch, or taking
Kummer roots turn (1.2) into several independent relations and hence put the
point inside a multivariable Gel'fond--Nesterenko or modular theorem?

In general, no.  There are two sharply different phenomena.

* Field conjugation propagates (1.2) only to algebraic conjugates of
  \(\theta\) over \(\overline{\mathbf Q}(\lambda)\).  It does not identify
  those conjugates with the analytic values
  \(e^{\alpha_i\lambda_i}\).
* Whenever analytic propagation is automatic because an exponent is a
  rational affine function of the original exponent, the new exponential is
  already algebraic over \(\overline{\mathbf Q}(\theta)\).  It supplies a
  transformed equation but no new transcendence direction.

This note gives exact sufficient conditions under which propagation *would*
finish the argument, and shows that none follows from (1.2).  It refines the
symmetric-field and rank-selection obstructions of Notes 1623 and 1629.

## 2. What coefficient conjugation actually says

Let \(K/\mathbf Q\) be a finite Galois field containing the coefficients of
\(P\), \(\alpha\), and \(\beta\).  Since \(\lambda\) is transcendental,
every \(\sigma\in\operatorname{Gal}(K/\mathbf Q)\) extends first to
\(K(\lambda)\) by fixing \(\lambda\), and then to an algebraic closure.  It
gives

\[
 P^\sigma(\lambda,\widetilde\sigma(\theta))=0.       \tag{2.1}
\]

This is the complete field-theoretic conclusion.  There is no reason for

\[
 \widetilde\sigma(\theta)=e^{\sigma(\alpha)\lambda}. \tag{2.2}
\]

An automorphism of the abstract field \(\mathbf C\) need not commute with
the standard analytic exponential.  Alternatively choose a logarithm
\(\lambda_\sigma\) of \(\sigma(\beta)\).  Transcendence of both logarithms
allows an isomorphism
\(K(\lambda)\simeq\sigma(K)(\lambda_\sigma)\), but its extension sends
\(\theta\) to an unspecified root of
\(P^\sigma(\lambda_\sigma,Y)\), not necessarily to
\(e^{\sigma(\alpha)\lambda_\sigma}\).  Thus

\[
 P(\lambda,\theta)=0
 \ \not\Longrightarrow\ 
 P^\sigma(\lambda_\sigma,e^{\sigma(\alpha)\lambda_\sigma})=0. \tag{2.3}
\]

Equation (2.3) is not a technical failure of choosing extensions: it asks
for compatibility with extra analytic structure which is absent from field
conjugation.

## 3. Changing the logarithm branch does not propagate the zero

All branches over the fixed \(\beta\) are

\[
 \lambda_k=\lambda+2\pi i k,\qquad
 \theta_k=e^{\alpha\lambda_k}=\theta q^k,
 \qquad q=e^{2\pi i\alpha}.                            \tag{3.1}
\]

Gel'fond--Schneider applied to the algebraic power
\((-1)^{2\alpha}\) shows that \(q\) is transcendental; in particular it is
not a root of unity.  Write

\[
 P(X,Y)=\sum_{j=0}^{m}p_j(X)Y^j.                     \tag{3.2}
\]

If the same nonzero \(P\) vanished at every branch, then

\[
 0=P(\lambda_k,\theta_k)
   =\sum_{j,r}c_{jr}k^r(q^j)^k\qquad(k\ge0).          \tag{3.3}
\]

The sequences \(k^r z^k\), for distinct nonzero \(z\), are linearly
independent (apply the commuting difference operators
\(E-z\), or use the confluent Vandermonde determinant).  Since the
\(q^j\) are distinct, (3.3) forces every \(p_j=0\).  Therefore

\[
 \boxed{\text{no nonzero algebraic polynomial vanishes on all log branches}.}
                                                               \tag{3.4}
\]

A zero at \(k=0\) gives no second zero.  Translating the polynomial would
use the transcendental constants \(2\pi i\) and \(q\), so it does not
produce another relation over \(\overline{\mathbf Q}\).

## 4. The exact positive case: rational-affine exponent transport

Let \(\gamma=r+s\alpha\) with \(r,s\in\mathbf Q\), and put
\(\eta=e^{\gamma\lambda}\).  For any common denominator \(N\),

\[
                  \eta^N=\beta^{Nr}\theta^{Ns}.      \tag{4.1}
\]

Thus \(\eta\) is algebraic over
\(\overline{\mathbf Q}(\theta)\).  Eliminating \(Y\) between
\(P(X,Y)\) and \(Z^N-\beta^{Nr}Y^{Ns}\) (after clearing a negative power)
does give a polynomial relation at \((\lambda,\eta)\).  But

\[
 \operatorname{trdeg}_{\overline{\mathbf Q}}
   \overline{\mathbf Q}(\lambda,\theta,\eta)
 =\operatorname{trdeg}_{\overline{\mathbf Q}}
   \overline{\mathbf Q}(\lambda,\theta).             \tag{4.2}
\]

Hence automatic propagation is rank-neutral.

This contains all of the genuine degree-two transport.  If \(\alpha'\) is
the other conjugate, then

\[
 \alpha'=\operatorname{Tr}(\alpha)-\alpha,
 \qquad e^{\alpha'\lambda}=\beta^{\operatorname{Tr}(\alpha)}/\theta. \tag{4.3}
\]

The reciprocal polynomial of Note 1623 is therefore a transformed copy of
the original equation, not a second independent constraint.  Integer powers
\(e^{m\alpha\lambda}=\theta^m\) and rational Kummer powers have the same
defect.

More generally, an additive relation

\[
       n_0+\sum_i n_i\alpha_i=0\quad(n_i\in\mathbf Z) \tag{4.4}
\]

gives only the multiplicative relation

\[
                  \beta^{n_0}\prod_i\theta_i^{n_i}=1. \tag{4.5}
\]

For all conjugates \(\alpha_1,\ldots,\alpha_d\), the trace supplies

\[
       \prod_{i=1}^{d}\theta_i=eta^{\operatorname{Tr}(\alpha)}
       \in\overline{\mathbf Q}^{\times}.             \tag{4.6}
\]

This is one dependence, not a Galois orbit over a number field.  Indeed, if
all elementary symmetric functions of the \(\theta_i\) were algebraic,
then every \(\theta_i\) would be algebraic; Gel'fond--Schneider forbids
this.  The conjugate-power orbit polynomial can therefore never be a
polynomial in \(\overline{\mathbf Q}[T]\).

## 5. Why a Kummer norm does not create branchwise smallness

For \(z^Q=\theta\), coefficient conjugation over
\(\overline{\mathbf Q}(\theta)\) does control the roots
\(z,\zeta_Qz,\ldots,\zeta_Q^{Q-1}z\), and

\[
 \operatorname{Norm}(F(z))
   =\prod_{j=0}^{Q-1}F(\zeta_Q^jz)
   =\operatorname{Res}_Z(Z^Q-\theta,F(Z))
   \in\overline{\mathbf Q}(\theta).                  \tag{5.1}
\]

But the fixed field still contains the transcendental \(\theta\), and a
small selected factor \(F(z)\) gives no smallness for the other
\(Q-1\) factors.  A further norm in the relation field pays exactly those
uncontrolled factors and the increased degree and height, as quantified in
Note 1627.  Analytic log branches (3.1) are not this Kummer Galois orbit.

## 6. Two exact sufficient bridges

The preceding no-go statements identify what would actually be enough.

### Bridge A: two propagated relations plus theta-rank two

Let \(\eta_1,\eta_2\) be analytic exponential values known to be
algebraically independent.  If one could deduce from (1.2) nonzero
relations

\[
 P_i(\lambda,\eta_i)=0\quad(i=1,2),                  \tag{6.1}
\]

then each \(\eta_i\) would be algebraic over
\(\overline{\mathbf Q}(\lambda)\), so

\[
 \operatorname{trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\eta_1,\eta_2)\le1,            \tag{6.2}
\]

a contradiction.  For a cubic \(\alpha\), Gel'fond's theorem supplies a
real candidate pair
\((\beta^\alpha,\beta^{\alpha^2})\).  What is missing is precisely the
second relation in (6.1): neither coefficient conjugation nor changing a
log branch produces it.

### Bridge B: maximal anchored rank modulo the trace relation

For the conjugates \(\alpha_i\), let \(\theta_i=e^{\alpha_i\lambda}\).
Because of (4.6), the largest possible rank of

\[
                  (\lambda,\theta_1,\ldots,\theta_d) \tag{6.3}
\]

is \(d\).  If (1.2) holds, \(\theta_1\) is algebraic over
\(\overline{\mathbf Q}(\lambda)\), and (4.6) eliminates \(\theta_d\).
Consequently

\[
 \operatorname{trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\lambda,\theta_1,\ldots,\theta_d)
 \le d-1.                                             \tag{6.4}
\]

Thus the coordinate-specific lower bound

\[
 \operatorname{trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\lambda,\theta_1,\ldots,\theta_d)\ge d \tag{6.5}
\]

would disprove (1.2).  A theta-only rank bound, even the optimal
\(d-1\), does not imply (6.5): it need not show that the named logarithm
adds a new direction.  Bridge B is exactly an anchored maximal-rank theorem,
not a consequence of an unanchored Nesterenko rank count.

## 7. The genuine modular/CM exception

There is a proved subfamily, but its extra structure is present before any
propagation.  Take

\[
 \beta=-1,\qquad \lambda=\pi i,\qquad
 \alpha=-i\sqrt D\quad(D\in\mathbf Z_{>0}).           \tag{7.1}
\]

Then \(\theta=e^{\pi\sqrt D}\), and Nesterenko's modular theorem gives the
algebraic independence of \(\pi\) and \(e^{\pi\sqrt D}\); hence
\((\lambda,\theta)\) is already algebraically independent.  The conjugate
power \(e^{-\pi\sqrt D}=\theta^{-1}\) is rank-neutral, exactly as (4.3)
predicts.

This mechanism does not extend by replacing \(-1\) with a generic
algebraic \(\beta\).  If \(\lambda/(\pi i)\) were algebraic, then
Gel'fond--Schneider applied to \((-1)^{\lambda/(\pi i)}=\beta\) would force
that ratio to be rational; hence \(\beta\) would be a root of unity.
Therefore, for algebraic \(\beta\) which is not a root of unity,

\[
                         \lambda/(\pi i)
 \quad\text{is transcendental}.                      \tag{7.2}
\]

The torsion period which feeds the modular/CM proof is absent.  A successful
extension would require a new modular parametrization whose CM period is
provably tied to this particular logarithm; conjugating (1.2) does not
construct one.

## 8. Conclusion

The four proposed amplifiers have now been separated exactly:

| operation | what is obtained | new transcendence rank? |
|---|---|---:|
| coefficient-field conjugation | a relation at an unspecified algebraic conjugate of \(\theta\) | not an analytic packet |
| logarithm branch change | no propagated algebraic relation; all-branch propagation forces \(P=0\) | no |
| rational-affine exponent/conjugate | an explicit resultant relation | no, the value is algebraic over \(\theta\) |
| Kummer norm | a norm in \(\overline{\mathbf Q}(\theta)\) with uncontrolled other factors | no |

Thus a single relation \(P(\log\beta,\beta^\alpha)=0\) does not enter a
known multivariable Gel'fond--Nesterenko theorem by Galois propagation.
The first usable new theorem must prove either Bridge A's second anchored
relation or Bridge B's maximal coordinate-specific rank.  On the CM locus
the desired pair is already known independent; away from torsion, the
period needed for that modular argument is itself transcendental relative
to \(\pi i\).

