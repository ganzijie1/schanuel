# Note 1616. The \(n=2\) algebraic direction is an open relative algebraic-independence problem

## 1. Exact remaining configuration

After dividing by \(\alpha _1\), write

\[
 b=(b_1,b_2)=(e^\lambda,e^{\alpha\lambda}),\qquad
 \alpha\in\overline{\mathbf Q}\setminus\mathbf Q,\qquad \lambda\ne0. \tag{1.1}
\]

Note 1611 leaves exactly the hypothetical configuration

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(b_1,b_2)=1,\qquad
 \lambda\in\overline{\mathbf Q}(b_1,b_2)^{\rm alg}.          \tag{1.2}
\]

Thus \(b\) is the generic point of an irreducible curve
\(B\subset\mathbf G_m^2\).  A height-one prime in the Laurent polynomial
ring is principal, so \(B\) has an irreducible equation \(F(Y_1,Y_2)=0\).
The function

\[
 h(q)=F(e^{q\lambda},e^{q\alpha\lambda})                    \tag{1.3}
\]

is a nonzero exponential polynomial: its frequencies \(m_1+m_2\alpha\)
are distinct.  Hence \(q=1\) is an isolated zero, of multiplicity at most
the number of monomials of \(F\) minus one.

The transcendence-degree ledger is

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\lambda,e^\lambda,e^{\alpha\lambda})=1. \tag{1.4}
\]

Schanuel applied to the rationally independent pair
\((\lambda,\alpha\lambda)\) would make this at least two.  The exact
assertion needed to eliminate the branch is therefore

\[
 \boxed{
 e^\lambda,e^{\alpha\lambda}\text{ algebraically dependent}
 \Longrightarrow
 \lambda\text{ transcendental over }
 \overline{\mathbf Q}(e^\lambda,e^{\alpha\lambda}).}         \tag{RAI_2}
\]

This relative algebraic-independence assertion is open.  It is precisely
the algebraic-direction, two-variable numerical Schanuel subcase, not a
known consequence of the named classical theorems below.

## 2. What is already excluded

### 2.1 Algebraic \(\lambda\)

If \(\lambda\) were algebraic, expansion of \(F\) would give

\[
 \sum_{m\in S}c_m e^{(m_1+m_2\alpha)\lambda}=0,              \tag{2.1}
\]

where the exponents are distinct algebraic numbers.
Lindemann--Weierstrass says that their exponentials are linearly
independent over \(\overline{\mathbf Q}\), a contradiction.  Therefore
\(\lambda\) is transcendental.

### 2.2 Two algebraic character values

Gelfond--Schneider, in the form proved in Note 1611, says that two
independent characters of \(b\) cannot both be algebraic.  In particular
\(b_1,b_2\) cannot both be algebraic.  It does not prove that they are
algebraically independent.

The sharp boundary is visible in the model

\[
 \lambda=\log 2,\qquad b_1=2,\qquad b_2=2^\alpha.            \tag{2.2}
\]

Gelfond--Schneider proves \(2^\alpha\) transcendental.  No known theorem
proves, for general algebraic irrational \(\alpha\), that

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\log2,2^\alpha)=2.                    \tag{2.3}
\]

Thus even the one-algebraic-coordinate boundary still contains the
missing relative statement.

## 3. Audit of the proposed transcendence tools

### 3.1 Six exponentials: proved, but too qualitative

The six exponentials theorem starts with \(d\) rationally independent
\(x_i\)'s and \(\ell\) rationally independent \(y_j\)'s satisfying
\(d\ell>d+\ell\), and concludes that at least one of the \(d\ell\) numbers
\(e^{x_i y_j}\) is transcendental.  Its first cases are \(2\times3\) and
\(3\times2\).

Our packet supplies only the \(2\times1\) rectangle

\[
 x=(1,\alpha),\qquad y=(\lambda).                            \tag{3.1}
\]

There is neither a third independent scalar with controlled exponential
values nor a hypothesis that all six entries are algebraic.  More
fundamentally, the conclusion is only existence of a transcendental
entry; (2.2) already has one.  It gives no contradiction to algebraic
dependence between two transcendental entries.

### 3.2 Four exponentials: conjectural and still too weak

The four exponentials conjecture replaces \(d\ell>d+\ell\) by a
\(2\times2\) rectangle and again predicts at least one transcendental
entry.  It remains unproved.  Even granting it does not eliminate (1.2):
\(b_1,b_2\) may already be transcendental, so its conclusion can hold
while they are algebraically dependent.  Adjoining \(y_2=1\), for
example, puts \(e\) among the four entries and makes the conclusion
automatic.  A stronger algebraic-independence conjecture would be needed.

### 3.3 Baker's linear forms in logarithms: wrong coefficient field

Baker's theorems control nonzero linear forms in logarithms of algebraic
numbers, with algebraic coefficients; effective refinements use
number-field degrees and heights.  Here \(b\) is a generic transcendental
point of \(B\).  Saying that \(\lambda\) is algebraic over
\(\overline{\mathbf Q}(b)\) neither makes \(b\) algebraic nor turns the
nonlinear polynomial relation between \(\lambda\) and \(b\) into a linear
form in logarithms of algebraic numbers.  Baker applies on the already
excluded algebraic-point boundary, not at the surviving generic point.

### 3.4 Wüstholz's analytic subgroup theorem: no algebraic endpoint

The analytic subgroup theorem extracts an algebraic subgroup when the
relevant analytic subgroup contains a nonzero algebraic point of an
algebraic group defined over a number field.  Here the endpoint \(b\) is
transcendental and generic on \(B\).  Replacing the ground field by
\(\overline{\mathbf Q}(b)\) is invalid: it is not an algebraic extension
of \(\mathbf Q\), and \(B\) is generally a curve, not an algebraic
subgroup.  The theorem does not start.  If \(b\) were algebraic,
Gelfond--Schneider would already have disposed of it.

### 3.5 Ax--Schanuel: exact equality, then an isolated specialization

The radial analytic curve

\[
 q\longmapsto(q\lambda,q\alpha\lambda,
              e^{q\lambda},e^{q\alpha\lambda})              \tag{3.2}
\]

has over \(\overline{\mathbf Q}\) the Zariski closure

\[
 L_\alpha\times\mathbf G_m^2,                               \tag{3.3}
\]

of dimension \(1+2=3\).  This is exactly the Ax lower bound, as classified
in Note 1604.  Intersecting (3.3) with \(F=0\) gives the two-dimensional
cylinder \(L_\alpha\times B\), but (1.3) shows that the radial curve meets
it only at isolated parameters.  Differential Ax--Schanuel constrains
positive-dimensional analytic germs; it does not promote one isolated
constant specialization into such a germ.

The extra relation expressing \(\lambda\) algebraically over
\(\overline{\mathbf Q}(b)\) makes the algebraic locus of the single point
one-dimensional in the three coordinates \((T,Y_1,Y_2)\).  That numerical
excess is exactly the missing arithmetic assertion \((RAI_2)\), not a
contradiction to the differential theorem.

## 4. Exact conclusion and next useful target

| input | status | actual consequence | why it stops |
|---|---|---|---|
| Lindemann--Weierstrass | proved | \(\lambda\) is transcendental | no relative algebraic independence over \(\overline{\mathbf Q}(b)\) |
| Gelfond--Schneider | proved | at most one independent algebraic character | permits one algebraic coordinate and dependent transcendental coordinates |
| six exponentials | proved | one entry in a \(2\times3\) packet is transcendental | only a \(2\times1\) packet is controlled; conclusion is too weak |
| four exponentials | conjectural | one entry in a \(2\times2\) packet is transcendental | even its conclusion is compatible with the branch |
| Baker logarithms | proved | linear forms in logs of algebraic numbers | \(b\) is a transcendental generic point |
| analytic subgroup theorem | proved | subgroup forced by an algebraic endpoint | endpoint \(b\) is not algebraic |
| Ax--Schanuel | proved | radial closure has dimension at least three | equality occurs; \(F=0\) only at an isolated parameter |

Accordingly, the next honest target is to prove \((RAI_2)\), or first its
concrete one-algebraic-coordinate test case

\[
 \operatorname {trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(\log\beta,\beta^\alpha)=2             \tag{4.1}
\]

for algebraic \(\beta\ne0,1\) and algebraic irrational \(\alpha\), with a
fixed choice of logarithm.  This is still open and must be advertised as a
new transcendence input, not as a corollary of the classical toolkit.

## 5. Sources

- J. Ax, [*On Schanuel's conjectures*](https://annals.math.princeton.edu/1971/93-2/p03), Annals of Mathematics 93 (1971), 252--268.
- A. Baker, [*Linear forms in the logarithms of algebraic numbers I*](https://doi.org/10.1112/S0025579300003971), Mathematika 13 (1966), 204--216.
- G. Wüstholz, [*Algebraische Punkte auf analytischen Untergruppen algebraischer Gruppen*](https://annals.math.princeton.edu/1989/129-3/p03), Annals of Mathematics 129 (1989), 501--517.
- M. Waldschmidt, [survey containing the precise six-exponentials theorem and four-exponentials conjecture](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/SurveyTrdceEllipt2006.pdf), in *Transcendence of Elliptic Integrals* (2008), pp. 143--153.

The checker tools/check-n2-algebraic-direction-theorem-boundary.py audits
the frequency, zero-multiplicity, transcendence-degree, theorem-threshold,
and Ax-dimension ledgers.  It verifies those algebraic ledgers; it does
not purport to prove the open assertion \((RAI_2)\).
