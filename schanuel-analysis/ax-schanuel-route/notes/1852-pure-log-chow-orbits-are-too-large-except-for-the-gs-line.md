# Note 1852. Pure-log Chow orbits are too large except for the Gelfond--Schneider line

## 1. Verdict

Let

\[
 V=B\times\{\beta\},\qquad
 \beta=e^a\in(\overline{\mathbf Q}^{*})^n,
\qquad a_1,\ldots,a_n\text{ are \(\mathbf Q\)-linearly independent}.
                                                               \tag{1.1}
\]

Put

\[
 \Lambda(\beta)=\{q\in\mathbf Z^n:\beta^q=1\}.
                                                               \tag{1.2}
\]

Then

\[
                         \operatorname{rk}\Lambda(\beta)\le1.  \tag{1.3}
\]

Consequently the Zariski closure of the cyclic torus orbit
\(\{\beta^m:m\ge1\}\) has dimension at least \(n-1\). Since the Chow
point of \([m]V=mB\times\{\beta^m\}\) recovers \(\beta^m\), the Chow orbit
has dimension at least \(n-1\). Thus for \(n\ge3\) the dimension-at-most-one
hypothesis in Note 1850 is impossible in the pure-log branch.

For \(n=2\), a nonzero relation is equivalent only to the *toric
projection* having dimension one. It is not by itself equivalent to the
whole Chow orbit having dimension at most one. Precisely,

\[
 \dim\overline{\{\operatorname{Chow}([m]V):m\ge1\}}
 =2-\operatorname{rk}\Lambda(\beta)+\varepsilon_B,     \tag{1.4}
\]

where \(\varepsilon_B=0\) if \(tB=B\) for every \(t\in\mathbf G_m\), and
\(\varepsilon_B=1\) otherwise. Hence in two variables

\[
 \dim\overline{\{\operatorname{Chow}([m]V)\}}\le1
 \quad\Longleftrightarrow\quad
 \operatorname{rk}\Lambda(\beta)=1
 \text{ and }tB=B\text{ for all }t.                   \tag{1.5}
\]

In the defect-one case \(\dim B=1\), the second condition makes \(B\) an
algebraic line through the origin. It makes \([a_1:a_2]\) algebraic, and
Gelfond--Schneider contradicts the algebraicity of both exponentials.
Thus the exceptional one-dimensional Chow case is already impossible.

## 2. The relation lattice has rank at most one

For \(q\in\Lambda(\beta)\), the kernel of the complex exponential gives

\[
 q\cdot a=2\pi i k_q,\qquad k_q\in\mathbf Z.          \tag{2.1}
\]

The case \(k_q=0\) must be separated. Then \(q\cdot a=0\), and the
\(\mathbf Q\)-linear independence of the \(a_i\) forces \(q=0\).
Therefore

\[
 q\ne0\quad\Longrightarrow\quad k_q\ne0.              \tag{2.2}
\]

If \(q,r\in\Lambda(\beta)\) are nonzero, eliminate \(2\pi i\) from
(2.1):

\[
 (k_rq-k_qr)\cdot a=0.                                \tag{2.3}
\]

Independence gives \(k_rq=k_qr\), so \(q\) and \(r\) are proportional
over \(\mathbf Q\). This proves (1.3), including the zero-integer and
proportionality edge cases.

If the rank is one, there is a unique primitive rational direction
\(\lambda\in\mathbf Z^n\), up to sign, and a unique positive integer
\(d\) such that

\[
 \Lambda(\beta)=d\mathbf Z\lambda.                    \tag{2.4}
\]

The generator \(d\lambda\) need not be primitive in \(\mathbf Z^n\).
Equivalently, \(\beta^\lambda\) is a root of unity of exact order \(d\).
Writing

\[
 d\lambda\cdot a=2\pi i k                             \tag{2.5}
\]

gives \(k\ne0\) and \(\gcd(k,d)=1\). Thus “a unique nonzero relation”
must mean a unique rational relation direction; the lattice itself
contains all integral multiples of its generator.

## 3. Torus-orbit dimension

Let \(H_\beta\) be the Zariski closure in \(\mathbf G_m^n\) of
\(\{\beta^m:m\in\mathbf Z\}\). A character \(Y^q\) is identically one on
this cyclic group exactly when \(q\in\Lambda(\beta)\). Character duality
therefore gives

\[
 \dim H_\beta=n-\operatorname{rk}\Lambda(\beta)\ge n-1.             \tag{3.1}
\]

Finite components do not affect this dimension. If \(n\ge3\), (3.1) is
already at least two.

For product cycles \(B'\times\{y\}\), the Chow point recovers \(y\) from
the toric projection and recovers \(B'\) from the additive projection.
Therefore projection of the Chow orbit to the toric factor gives

\[
 \dim\overline{\{\operatorname{Chow}([m]V)\}}
 \ge\dim H_\beta\ge n-1.                              \tag{3.2}
\]

This is the promised exclusion for \(n\ge3\).

## 4. The exact two-variable Chow dimension

Let \(C_B\) be the closure of the scalar orbit of \([B]\) in its fixed
Chow component:

\[
 C_B=\overline{\{[tB]:t\in\mathbf G_m\}}.              \tag{4.1}
\]

Because this is a one-dimensional group orbit,

\[
 \varepsilon_B:=\dim C_B\in\{0,1\},                  \tag{4.2}
\]

and \(\varepsilon_B=0\) exactly when \(tB=B\) for every \(t\).

### Lemma 4.1 (no hidden coupling between \(mB\) and \(\beta^m\))

The Zariski closure of

\[
 \{([mB],\beta^m):m\ge1\}
\]

in \(C_B\times H_\beta\) has dimension

\[
                         \varepsilon_B+\dim H_\beta.  \tag{4.3}
\]

### Proof

Pull a hypothetical equation back along the algebraic scalar orbit
\(t\mapsto[tB]\), clear denominators, and expand it into torus characters.
Its values on \((m,\beta^m)\) have the form

\[
                         \sum_q p_q(m)(\beta^q)^m.    \tag{4.4}
\]

On each residue class accounting for the finite components of
\(H_\beta\), Skolem--Mahler--Lech (equivalently, linear independence of
polynomial--exponential sequences after merging root-of-unity ratios)
forces all coefficient polynomials to vanish unless the equation already
vanishes on \(C_B\times H_\beta\). Every residue class is Zariski dense in
the scalar orbit when \(\varepsilon_B=1\). Hence the closure has the full
product dimension. The case \(\varepsilon_B=0\) is immediate. \(\square\)

The product-cycle Chow map is injective on these pairs, because its two
projections recover both entries. Lemma 4.1 and (3.1) prove (1.4).

For \(n=2\), (1.3) leaves two cases:

1. If \(\Lambda(\beta)=0\), the torus orbit already has dimension two.
2. If \(\operatorname{rk}\Lambda(\beta)=1\), its torus orbit has dimension
   one, while the full Chow orbit has dimension \(1+\varepsilon_B\).

This proves (1.5). In particular, existence of the unique relation
direction is necessary but not sufficient for the full Note 1850
hypothesis.

## 5. The remaining line is killed by Gelfond--Schneider

In a minimal pure-log defect-one configuration,

\[
                         \dim B=n-1.                  \tag{5.1}
\]

For \(n=2\), condition \(\varepsilon_B=0\) says that the irreducible
algebraic curve \(B\subset\mathbf A^2\) is stable under all scalar
dilations. Its homogeneous prime ideal defines an irreducible
one-dimensional cone, hence \(B\) is a line through the origin defined
over \(\overline{\mathbf Q}\). Therefore

\[
                         a_2=\gamma a_1
 \quad\text{for some }\gamma\in\overline{\mathbf Q}.  \tag{5.2}
\]

The rational independence of \(a_1,a_2\) implies
\(\gamma\notin\mathbf Q\). Choose \(N\ge1\) such that

\[
 \alpha=e^{a_1/N}\in\overline{\mathbf Q}^{*}
 \quad\text{and}\quad \alpha\ne0,1.                   \tag{5.3}
\]

Such an \(N\) exists: \(e^{a_1/N}\) is an \(N\)-th root of the algebraic
number \(e^{a_1}\), and if \(e^{a_1}=1\), take \(N\) not dividing the
nonzero winding number of \(a_1\). Now \(N\gamma\) is algebraic irrational,
whereas

\[
                         \alpha^{N\gamma}=e^{\gamma a_1}=e^{a_2}
                                                               \tag{5.4}
\]

for the value determined by the logarithm \(a_1/N\). Gelfond--Schneider
says every value on the left is transcendental, contradicting
\(e^{a_2}\in\overline{\mathbf Q}^{*}\).

This also explains the Note 1850 interface. Its dimension-at-most-one
criterion would first force the algebraic projective direction (5.2);
Gelfond--Schneider then closes the branch. The direct orbit computation
shows more: for \(n\ge3\) the criterion cannot occur, and for \(n=2\) its
only geometric possibility is already the forbidden line.

## 6. Reproducibility

Run

    python tools/check-note1852-pure-log-chow-rank.py
    cd lean_checks
    lake env lean PureLogRelationRankCheck.lean

The checker audits the \(k=0\) exclusion, elimination of \(2\pi i\),
rank-one lattice generator and root-of-unity order, the dimension table
for every \(n\), and the exact two-variable condition
\(\operatorname{rk}\Lambda=1\) plus \(\varepsilon_B=0\).
The Lean file separately verifies the abstract rational-linear elimination
step and the fact that a nonzero coefficient relation cannot have zero
period index.  It does not formalize the analytic exponential kernel,
Skolem--Mahler--Lech, Chow varieties, or Gelfond--Schneider.
