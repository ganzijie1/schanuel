# Note 2033: tensor-period lifting linearizes the relation but leaves the 1-motive category

## 1. Target and verdict

Let

\[
 e^{a_i}=\beta_i\in\overline{\mathbf Q}^{\times},\qquad
 a_1,\ldots,a_n\text{ linearly independent over }\mathbf Q,       \tag{1.1}
\]

and suppose that a nonzero

\[
 F\in\overline{\mathbf Q}[X_1,\ldots,X_n],\qquad
 F(a_1,\ldots,a_n)=0                                             \tag{1.2}
\]

has least total degree \(d\). There is an exact tensor linearization: every
monomial \(a^\nu\) is a matrix coefficient of a tensor power of the Kummer
1-motive, and also a degree-\(|\nu|\) relative period of a product of
punctured lines. Thus (1.2) becomes one \(\overline{\mathbf Q}\)-linear
relation among period coordinates of a truncated tensor object.

This does **not** put (1.2) under the Huber--Wustholz theorem. From tensor
degree two onward the object has weight \(-4\), hence is no longer a Deligne
1-motive; moreover their theorem controls the additive vector space of
1-periods, not the multiplication map on that vector space. Tensoring also
does not manufacture a larger motivic Galois orbit: because the truncated
object contains the original motive, it generates the same Tannakian
subcategory, of expected dimension \(r+1\), although it displays
\(\binom{n+d}{d}\) monomial coordinates.

The weakest exact missing input is the selected-coordinate statement
\(\mathrm{DTP}_d\) defined below: injectivity of numerical period evaluation
only on the span of logarithmic monomials of degree at most \(d\). It rules
out a least-degree-\(d\) counterexample, but is not known for any general
\(d\ge2\). For every fixed \(d\) it is a bounded-degree fragment of
algebraic-logarithm Schanuel (ALS); all \(d\) together are exactly ALS. Full
generalized period conjectures imply it and substantially more.

## 2. The Kummer 1-motive and the degree-one period

Use the toric Kummer 1-motive

\[
 M_\beta=[u:\mathbf Z^n\longrightarrow\mathbf G_m],\qquad
 u(e_i)=\beta_i.                                                 \tag{2.1}
\]

Equivalently one may use the direct sum of the individual Kummer motives
\(M_i=[\mathbf Z\to\mathbf G_m]\). The common Tate factor must then be
identified when doing the dimension ledger; taking spurious independent
copies of \(2\pi i\) would overcount.

Choose a path \(\gamma_i\) in \(\mathbf G_m(\mathbf C)\) from \(1\) to
\(\beta_i\) representing the selected branch. Then

\[
 a_i=\int_{\gamma_i}\frac{dz}{z}.                               \tag{2.2}
\]

This is the pairing of the de Rham class \(dz/z\) with relative Betti
homology for the pair \((\mathbf G_m,\{1,\beta_i\})\). In 1-motive language
it is an entry of the comparison matrix of \(M_i\). The other basic entries
are algebraic constants and the Tate period \(2\pi i\).

The realization of \(M_\beta\) has weights \(0\) and \(-2\) (up to the
opposite sign convention after dualizing). Huber--Wustholz therefore gives
the complete \(\overline{\mathbf Q}\)-linear relation theory among

\[
 1,\quad 2\pi i,\quad a_1,\ldots,a_n.                            \tag{2.3}
\]

It is exactly the degree-one layer.

## 3. Exact tensor and relative-cohomology realization of a monomial

For a multi-index \(\nu=(\nu_1,\ldots,\nu_n)\in\mathbf N^n\), put
\(k=|\nu|\). Choose a word \(i_1,\ldots,i_k\) in which \(i\) occurs
\(\nu_i\) times and set

\[
 X_\nu=(\mathbf G_m)^k,
 \qquad
 D_\nu=\bigcup_{j=1}^k
 \{z_j=1\text{ or }z_j=\beta_{i_j}\}.                           \tag{3.1}
\]

The product chain and product form are

\[
 \Gamma_\nu=\gamma_{i_1}\times\cdots\times\gamma_{i_k},
 \qquad
 \omega_\nu=\frac{dz_1}{z_1}\wedge\cdots\wedge\frac{dz_k}{z_k}.
                                                                    \tag{3.2}
\]

Here \(\Gamma_\nu\) is a class in
\(H_k(X_\nu,D_\nu;\mathbf Q)\), while \(\omega_\nu\) supplies the matching
relative de Rham class (or, equivalently, pairs with that relative homology
class). Kunneth and Fubini give the exact identity

\[
 \int_{\Gamma_\nu}\omega_\nu
 =\prod_{j=1}^k\int_{\gamma_{i_j}}\frac{dz_j}{z_j}
 =a^\nu.                                                         \tag{3.3}
\]

On the motivic side the same number is a matrix coefficient of

\[
 M_{i_1}\otimes\cdots\otimes M_{i_k},                            \tag{3.4}
\]

and symmetry lets it descend to the appropriate summand of
\(\operatorname{Sym}^k M\). To treat an inhomogeneous polynomial, use

\[
 T_{\le d}(M)=\bigoplus_{k=0}^d\operatorname{Sym}^k M,
 \qquad \operatorname{Sym}^0M=\mathbf Q(0).                     \tag{3.5}
\]

Writing \(F=\sum_{|\nu|\le d}c_\nu X^\nu\), equation (1.2) is now the
linear period relation

\[
 \sum_{|\nu|\le d}c_\nu\,
 \langle\omega_\nu,\Gamma_\nu\rangle=0.                        \tag{3.6}
\]

This linearization is genuine, but the word *linear* refers to coordinates
of a higher tensor motive. It does not reduce tensor degree.

## 4. Why tensor degree two exits the proved category

The weights in the \(k\)-fold tensor power include

\[
 0,-2,-4,\ldots,-2k.                                            \tag{4.1}
\]

Deligne 1-motives have only weights \(0,-1,-2\). Already
\(M^{\otimes2}\) contains a \(\mathbf Q(2)\) piece of weight \(-4\). Thus
(3.4) is naturally a higher mixed Tate/relative motive, not another
1-motive. Rewriting the products by shuffle or iterated integrals merely
moves them to a higher unipotent length; it does not return them to the
degree-one theorem.

The precise logical gap can also be stated without weights. If

\[
 V_1=\operatorname{span}_{\overline{\mathbf Q}}
 \{1,2\pi i,a_1,\ldots,a_n\},                                   \tag{4.2}
\]

Huber--Wustholz determines \(\ker(V_1^{\rm formal}\to\mathbf C)\). The
desired assertion asks for injectivity on selected vectors after the
multiplication maps

\[
 \operatorname{Sym}^k V_1^{\rm formal}\longrightarrow
 \mathcal P^{\rm formal},\qquad 2\le k\le d.                    \tag{4.3}
\]

A theorem about the kernel before multiplication says nothing automatic
about the kernel after multiplication. The phrase “the period conjecture
for 1-periods” must therefore not be read as “the period conjecture for the
tensor category generated by all 1-motives.”

The later dimension-formula work of Huber--Kalck still describes linear
period spaces. Its mixed-Tate estimates do not give numerical injectivity
for the particular products (3.3). Likewise a theorem in *cohomological
degree* two is not a theorem in polynomial or tensor degree two.

## 5. The coordinate count and the motivic-orbit count are different

The numbers of logarithmic monomials are

\[
 N_k(n)=\binom{n+k-1}{k},\qquad
 N_{\le d}(n)=\sum_{k=0}^dN_k(n)=\binom{n+d}{d}.                 \tag{5.1}
\]

Now define the torsion-character lattice

\[
 \Lambda_\beta=
 \{u\in\mathbf Z^n:\beta^u\text{ is a root of unity}\},
 \qquad s=\operatorname{rank}\Lambda_\beta,\qquad r=n-s.       \tag{5.2}
\]

The \(\mathbf Q\)-linear independence of the selected branches forces
\(s\le1\): two independent torsion characters would give two independent
relations \(u\cdot a\in2\pi i\mathbf Q\), whose elimination gives a rational
linear relation among the \(a_i\).

For this toric Kummer motive the motivic Galois group has the expected form

\[
 \mathbf G_a^r\rtimes\mathbf G_m,
 \qquad \dim G_{\rm mot}(M_\beta)=r+1=n+1-s.                    \tag{5.3}
\]

This agrees with the multiplicative-rank dimension formulas for 1-motives.
It must not be confused with the dimension \(r+2\) of the **linear vector
space of period numbers** generated by \(1,2\pi i,a_i\).

Because \(T_{\le d}(M)\) contains \(M\) and is built functorially from it,
the two objects generate the same Tannakian subcategory. Consequently

\[
 \dim G_{\rm mot}(T_{\le d}(M))=r+1,                            \tag{5.4}
\]

not \(N_{\le d}(n)\). Tensor lifting changes the representation and exposes
more matrix coefficients; it does not add motivic parameters.

For the selected \(a\)-coordinates alone, the expected Zariski dimension is
\(n\). If \(s=0\), the full period torsor has one extra Tate parameter; if
\(s=1\), the nonzero character equation \(u\cdot a=2\pi iq\) already puts
the Tate period in the field generated by \(a\). Hence the ledger is

\[
\begin{array}{c|c|c|c|c}
s&r&\dim G_{\rm mot}&\dim\operatorname{span}_{\overline{\mathbf Q}}
 \{1,2\pi i,a_i\}&\text{expected dimension of selected }a\\ \hline
0&n&n+1&n+2&n\\
1&n-1&n&n+1&n
\end{array}                                                     \tag{5.5}
\]

There is no contradiction between an \(n\)-dimensional orbit and
\(\binom{n+d}{d}\) coordinates. The Veronese coordinates obey universal
nonlinear identities such as

\[
 z_0z_{20}-z_{10}^2=0,                                         \tag{5.6}
\]

but their coordinate functions
\(1,X_1,\ldots,X_n,\ldots,X^\nu\) are linearly independent in the
polynomial ring. Dimension alone cannot exclude an accidental
\(\overline{\mathbf Q}\)-linear hyperplane through the actual period point;
period-genericity is the missing assertion.

## 6. What is actually known at tensor degree two

Degree one is unconditional: Baker's theorem, or its 1-period formulation,
rules out every unexpected \(\overline{\mathbf Q}\)-linear relation.

Roy--Waldschmidt prove a genuine but sharply guarded quadratic result. If
\(\lambda_1,\ldots,\lambda_n\) are \(\mathbf Q\)-linearly independent
logarithms of algebraic numbers and

\[
 \operatorname{trdeg}_{\mathbf Q}
 \mathbf Q(\lambda_1,\ldots,\lambda_n)=1,                       \tag{6.1}
\]

then no nonzero **homogeneous quadratic form with rational coefficients**
vanishes at \(\lambda\). This does not cover algebraic coefficients, linear
and constant terms, or the general least-counterexample situation with
transcendence degree \(n-1>1\). For two variables a homogeneous quadratic
over \(\overline{\mathbf Q}\) factors into linear forms and Baker already
settles it; the inhomogeneous quadratic is the hard residue.

There is no known general theorem \(\mathrm{DTP}_2\), and no known universal
bounded-tensor-degree theorem for any \(d\ge2\). A useful sanity check is

\[
 \log2\,\log3\in\overline{\mathbf Q}
 \quad\Longrightarrow\quad
 X_1X_2-\log2\log3
\text{ is an algebraic-coefficient quadratic relation}.        \tag{6.2}
\]

Thus general \(\mathrm{DTP}_2\) would already prove the presently open
transcendence (indeed non-algebraicity) of \(\log2\log3\). Six-exponentials
and matrix-rank theorems provide important existential or rank lower bounds,
but not the universal selected-coordinate injectivity needed here.

## 7. The weakest sufficient statement: \(\mathrm{DTP}_d\)

Let \(\mathcal P^{\rm form}(\langle M_\beta\rangle^\otimes)\) be the formal
period algebra of the Tannakian category generated by \(M_\beta\), with its
functoriality, change-of-variables, Kunneth and Stokes relations imposed. Let
\(A_i\) denote the selected formal Kummer period whose numerical value is
\(a_i\), and define

\[
 W_d(\beta,a)=
 \operatorname{span}_{\overline{\mathbf Q}}
 \{A^\nu:|\nu|\le d\}.                                         \tag{7.1}
\]

Any motivically forced identifications are made before taking this span.
Define

\[
 \boxed{\mathrm{DTP}_d(\beta,a):
 \operatorname{ev}_{\rm per}|_{W_d}:W_d\longrightarrow\mathbf C
 \text{ is injective}.}                                        \tag{7.2}
\]

Equivalently, for these selected coordinates,

\[
 P\in\overline{\mathbf Q}[X_1,\ldots,X_n],\quad
 \deg P\le d,\quad P(a)=0
 \quad\Longrightarrow\quad P=0.                               \tag{7.3}
\]

The equivalence uses that the formal monomial functions themselves are
independent after the known character/Tate relations are correctly charged;
it is not obtained from the numerical relation theorem for degree one.

If \(F\) in (1.2) has least degree \(d\), then
\(\mathrm{DTP}_{d-1}\) already holds by minimality and
\(\mathrm{DTP}_d\) is exactly the first missing gate. One does not need the
full period conjecture for every matrix coefficient of \(T_{\le d}(M)\):
(7.2), restricted to the indicated logarithmic monomials, is strictly the
weakest tensor-period assertion tailored to this counterexample.

Its strength is precisely

\[
 \begin{array}{c}
 \text{generalized period conjecture for }\langle M_\beta\rangle^\otimes\\
 \Downarrow\\
 \mathrm{DTP}_d\text{ for every fixed }d\\
 \Downarrow\\
 \text{no algebraic-logarithm relation of degree at most }d,
 \end{array}                                                     \tag{7.4}
\]

while

\[
 \bigl(\mathrm{DTP}_d\text{ for all }d\ge1\bigr)
 \Longleftrightarrow \mathrm{ALS}                               \tag{7.5}
\]

for the selected pure-log tuple. A single fixed \(\mathrm{DTP}_d\) is only
a bounded-degree fragment and is not known equivalent to ALS. Conversely,
even all selected-coordinate statements (7.5) do not automatically give the
full generalized period conjecture, which also governs Tate coordinates,
all comparison-matrix entries, tensor constructions and motivic cycles.

## 8. Route verdict

Tensor lifting is the cleanest way to say exactly what the nonlinear
relation asks of period theory. It supplies:

1. a canonical geometric period for every monomial;
2. an exact linear relation in a finite tensor representation;
3. a finite count \(\binom{n+d}{d}\) of selected coordinates; and
4. the minimal conjectural gate \(\mathrm{DTP}_d\).

It supplies no unconditional descent back to a 1-motive. The first new case,
tensor degree two, already contains famous open logarithmic-product problems.
The correct research target is therefore not another application of the
linear 1-period theorem, but a bounded-degree numerical injectivity theorem
for the selected Kummer tensor periods. Such a theorem would be a real
advance, though still weaker than full ALS if proved for only one fixed
degree.

## References

- A. Huber and G. Wustholz, [*Transcendence and linear relations of
  1-periods*](https://arxiv.org/abs/1805.10104), 2018; Cambridge Tracts in
  Mathematics 227, 2022.
- A. Huber and M. Kalck, [*Dimension formulas for period spaces via motives
  and species*](https://arxiv.org/abs/2405.21053), 2024, revised 2025.
- C. Bertolin, [*Dimension of the motivic Galois group of a
  1-motive*](https://arxiv.org/abs/2604.24128), 2026.
- D. Roy and M. Waldschmidt, [*Quadratic Relations between Logarithms of
  Algebraic Numbers*](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/ProjectEuclid/ProcJapanAcad71-1995.pdf),
  Proc. Japan Acad. Ser. A **71** (1995), 151--153.
- D. Roy and M. Waldschmidt, [*Approximation diophantienne et independance
  algebrique de logarithmes*](https://doi.org/10.1016/S0012-9593(97)89938-7),
  Ann. Sci. ENS **30** (1997), 753--796.

