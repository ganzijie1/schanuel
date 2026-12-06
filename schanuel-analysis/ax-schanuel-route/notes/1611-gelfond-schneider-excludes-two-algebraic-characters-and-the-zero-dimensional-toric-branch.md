# Note 1611. Gelfond--Schneider excludes two algebraic characters and the zero-dimensional toric branch

## 1. Statement

Retain

\[
b_i=e^{\alpha_i\lambda},
\]

where \(\lambda\ne0\) and the algebraic numbers
\(\alpha_1,\ldots,\alpha_n\) are rationally independent.  Define the lattice
of characters having algebraic values

\[
\Lambda_{\overline{\mathbf Q}}
=\{m\in\mathbf Z^n:b^m\in\overline{\mathbf Q}^{\times}\}.
\]

### Theorem 1.1

\[
\operatorname {rank}_{\mathbf Z}\Lambda_{\overline{\mathbf Q}}\le1.
                                                               \tag{1.1}
\]

Consequently the fixed toric closure

\[
B=\operatorname {Zcl}_{\overline{\mathbf Q}}(b)
\]

cannot be a torus coset of codimension at least two.  In particular, in the
minimal \(n=2\) algebraic-direction branch one necessarily has

\[
\dim B=1,\qquad
\lambda\in\overline{\overline{\mathbf Q}(b_1,b_2)}^{\,\rm alg}.
                                                               \tag{1.2}
\]

The alternative \(\dim B=0\) is impossible.

## 2. Proof

Suppose independent \(m,m'\in\mathbf Z^n\) belong to
\(\Lambda_{\overline{\mathbf Q}}\).  Put

\[
\beta=m\cdot\alpha,\qquad
\beta'=m'\cdot\alpha,\qquad
c=e^{\beta\lambda},\qquad d=e^{\beta'\lambda}.
\]

Rational independence of the \(\alpha_i\) gives \(\beta,\beta'\ne0\).
Moreover

\[
\gamma={\beta'\over\beta}
\]

is algebraic and irrational.  Indeed, if \(\gamma\in\mathbf Q\), then
\((m'-\gamma m)\cdot\alpha=0\), forcing \(m'=\gamma m\).

The number \(d\) is the value

\[
d=e^{\gamma\beta\lambda}
\]

of the algebraic power \(c^\gamma\) determined by the logarithm
\(\beta\lambda\).  If \(c\ne1\), Gelfond--Schneider says that every value of
\(c^\gamma\) is transcendental, contradicting the algebraicity of \(d\).
If \(c=1\), then \(\beta\lambda=2\pi i k\) for a nonzero integer \(k\), and

\[
d=e^{2\pi i k\gamma}=(-1)^{2k\gamma}
\]

for the corresponding logarithm of \(-1\).  Since \(2k\gamma\) is
algebraic irrational, Gelfond--Schneider again makes \(d\) transcendental.
This proves (1.1).

A codimension-\(c\) torus coset is cut out by \(c\) independent character
equations \(Y^{m_j}=\zeta_j\) with algebraic constants \(\zeta_j\).
If \(c\ge2\) and it contains \(b\), this contradicts (1.1).

For \(n=2\), Note 1608 gives \(\dim B\le1\), while a zero-dimensional
irreducible toric variety over \(\overline{\mathbf Q}\) is an algebraic
point and hence a codimension-two torus coset.  Thus \(\dim B=1\).
Since

\[
\operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\lambda,b_1,b_2)=1,
\]

\(\lambda\) is algebraic over \(\overline{\mathbf Q}(b_1,b_2)\), proving
(1.2).

## 3. Scope

The theorem removes the most special toric possibility but not a general
codimension-two toric variety.  For \(n\ge3\), a non-coset variety of
dimension \(n-2\) may satisfy all the frame-uniform projection conditions
of Note 1610 and have trivial stabilizer.  Gelfond--Schneider controls
constant characters, not arbitrary Laurent equations.

For \(n=2\), the remaining configuration is now exact:

\[
B\subset\mathbf G_m^2\text{ is an irreducible curve},\qquad
b\text{ is generic on }B,\qquad
\lambda\in\overline{\mathbf Q}(b)^{\rm alg},
\]

and \(B\) meets the analytic one-parameter subgroup
\(q\mapsto(e^{q\alpha_1\lambda},e^{q\alpha_2\lambda})\) at the isolated
generic point \(b\).  Proving that such an isolated generic intersection is
impossible is precisely the two-dimensional numerical Ax--Schanuel gap; it
does not follow from Gelfond--Schneider.

The checker tools/check-gelfond-schneider-character-rank.py verifies the
rational-independence implication, the codimension ledger, and the \(n=2\)
dimension split.
