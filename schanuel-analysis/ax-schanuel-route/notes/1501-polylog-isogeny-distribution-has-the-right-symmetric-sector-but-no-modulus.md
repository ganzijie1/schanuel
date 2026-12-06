# Polylog isogeny distribution has the right symmetric sector but no modulus

## 1. Candidate

Note 1500 shows that a depth-one relation
\[
                         g=\alpha f+Mh                 \tag{1.1}
\]
puts the complete modulus into the symmetric logarithm-product target only
when the residual line \((1,\alpha)\) is isotropic for
\(q(x,y)=4x^2-2xy\), equivalently \(M\mid2(2-\alpha)\).

The topological polylogarithm has an isogeny distribution relation which
superficially has exactly the missing scalar.  For an isogeny \(\varphi\)
of degree \(d\), Beilinson--Kings--Levin define
\[
        \alpha_\varphi=d\delta_0-sum_{u\in D}\delta_u,
        \qquad D=L'/\varphi(L),\quad |D|=d,             \tag{1.2}
\]
and prove
\[
 \operatorname {Eis}^k_{\alpha_\varphi}(t)
 =d\operatorname {Eis}^k(t)
  -\operatorname {Eis}^{\prime k}(\varphi(t)).         \tag{1.3}
\]
If \(d\equiv2\pmod M\), the displayed scalar line is isotropic modulo
\(M\).  The question is whether (1.3) supplies the required divisibility by
\(M\).

It does not.  The residue defining the right-hand difference is primitive:
its nonzero coordinates are \(d,-1,\ldots,-1\).  Thus the isogeny
distribution provides a genuinely symmetric class but no growing modulus.

Primary source: A. Beilinson, G. Kings, A. Levin, *Topological
polylogarithms and p-adic interpolation of L-values of totally real
fields*, arXiv:1410.4741, Definition 1.10.3, Proposition 1.10.4 and
Corollary 1.10.5.

## 2. Exact residue-content obstruction

Let \(A\) be any coefficient ring in which the construction is defined and
let \(M>1\) be a nonunit.  In the free residue module on \(D\), the vector
of \(\alpha_\varphi\) is
\[
                         (d-1,-1,\ldots,-1)             \tag{2.1}
\]
if the sum in (1.2) includes \(0\), or equivalently
\((d,-1,\ldots,-1)\) before combining the \(0\)-coordinate.  In either
presentation its coefficient ideal is the unit ideal:
\[
                         (\alpha_\varphi(u):u\in D)=A.  \tag{2.2}
\]
Consequently
\[
                         \alpha_\varphi\notin M A[D].   \tag{2.3}
\]

The polylogarithm class is characterized by this residue through the
residue isomorphism used in the proof of Proposition 1.10.4.  Therefore its
class cannot equal \(M\) times an integral polylogarithm class in the same
lattice.  Formula (1.3) has the shape
\[
                         g=df-r,                        \tag{2.4}
\]
with a primitive remainder \(r\), not the shape \(g=df+Mh\).

Choosing \(M\mid d-2\) makes the scalar \(d\) satisfy the isotropic-line
congruence but does not make \(r\) divisible by \(M\).  Isotropy is a
necessary target-sector condition, not a substitute for integral source
divisibility.

## 3. Localization and symmetric moments do not change the conclusion

The isogeny comparison identifies logarithm sheaves after inverting
\(d=\deg\varphi\).  This does not help.  If an odd prime divides
\(M\mid d-2\), it is coprime to \(d\), so it remains a nonunit in
\(\mathbf Z[1/d]\), while the residue coordinate \(-1\) remains a unit.
For the possible factor two, localization can only make the desired modulus
a unit, in which case it carries no Smith or height gain.

Projection to the symmetric moment
\[
 \operatorname {Eis}^k_{\alpha_\varphi}(t)
 \in H^{n-1}(\Gamma,\operatorname {TSym}^kL_A\otimes\lambda)
\]
is linear in the residue class.  It can annihilate the primitive class in a
particular quotient, but it cannot certify an \(M\)-multiple without an
additional theorem that its kernel contains the reduction of
\(\alpha_\varphi\) modulo \(M\).  The distribution identity itself supplies
no such kernel or congruence.

Trace compatibility has the same ledger.  Pushforward sums coefficients
over isogeny fibres; it preserves the residue description and may create
fibre cardinalities in selected coordinates, but the primitive negative
coordinates in (1.2) prevent a uniform common factor.  Any further
projection that removes them is a new connecting morphism and must be
checked on its integral cokernel.

## 4. Consequence

Topological polylogarithms are closer to the required sector than the
alternating \(K_2\) regulator: their moments already live in symmetric
tensors and possess integral/Iwasawa realizations.  Nevertheless the basic
isogeny relation does not close the arithmetic gap.  It supplies the right
scalar \(d\) and can be arranged to satisfy the isotropic congruence
\(d\equiv2\pmod M\), but the accompanying residue class is primitive.

A viable polylogarithmic refinement must therefore prove a new statement:
after a specific higher-rank symmetric projection, the primitive residue
\(\alpha_\varphi\) dies modulo a growing \(M\) while its logarithm-product
coordinate remains nonzero.  That is precisely a nontrivial integral
connecting morphism, not the ordinary distribution law.

## 5. Reproducibility

`tools/check-polylog-isogeny-residue.py` verifies the primitive residue
content for all tested degrees, the coprimality forced by
\(M\mid d-2\) away from two, and the distinction between scalar-line
isotropy and residue divisibility.

