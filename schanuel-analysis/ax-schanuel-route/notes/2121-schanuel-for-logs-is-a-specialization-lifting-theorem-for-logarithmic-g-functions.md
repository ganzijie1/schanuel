# Note 2121. Schanuel for logs is a specialization-lifting theorem for logarithmic G-functions

## 1. A one-parameter functionalization that always exists

Let \(\beta_1,\ldots,\beta_n\in\overline{\mathbf Q}^{\,*}\) be
multiplicatively independent.  Put

\[
 c_i=\beta_i-1,\qquad
 L_i(z)=\log(1+c_i z),                                \tag{1.1}
\]

with analytic continuation from \(z=0\) to \(z=1\) along paths realizing
the chosen logarithm branches.  Then

\[
 L_i(1)=a_i,\qquad e^{a_i}=\beta_i.                  \tag{1.2}
\]

Each \(L_i\) is a G-function:

\[
 L_i(z)=\sum_{m\ge1}{(-1)^{m+1}c_i^m\over m}z^m,    \tag{1.3}
\]

and it satisfies the regular-singular first-order system

\[
 (1+c_i z)L_i'(z)=c_i.                               \tag{1.4}
\]

The point \(z=1\) is ordinary because \(\beta_i\ne0\).

Thus the selected logarithm tuple is already a specialization of a very
simple algebraic differential system.  No auxiliary Hodge variation needs
to be invented.

## 2. Functional algebraic independence is elementary

Multiplicative independence implies that the \(\beta_i\) are pairwise
distinct and none equals one, so the poles

\[
 \rho_i=-1/c_i                                       \tag{2.1}
\]

are distinct.  Analytic continuation around \(\rho_i\) acts by

\[
 L_i\longmapsto L_i+2\pi i,\qquad
 L_j\longmapsto L_j\quad(j\ne i).                    \tag{2.2}
\]

Suppose

\[
 P(z,L_1(z),\ldots,L_n(z))=0,
 \qquad P\in\mathbf C(z)[X_1,\ldots,X_n].            \tag{2.3}
\]

Looping \(k\) times around \(\rho_i\) gives

\[
 P(z,L_1,\ldots,L_i+2\pi i k,\ldots,L_n)=0
 \quad\text{for every }k\in\mathbf Z.                \tag{2.4}
\]

At a generic base point this is a polynomial in \(k\) with infinitely many
zeros.  Every coefficient vanishes, so \(P\) is independent of \(X_i\).
Repeating for all \(i\) gives \(P=0\).  Hence

\[
\boxed{L_1(z),\ldots,L_n(z)
\text{ are algebraically independent over }\mathbf C(z).} \tag{2.5}
\]

The function-field Ax--Schanuel input is therefore already stronger than
needed here; monodromy alone proves the functional statement.

## 3. The exact missing specialization theorem

Let

\[
 \operatorname{ev}_1:
 \overline{\mathbf Q}(z)[L_1,\ldots,L_n]
 \longrightarrow\mathbf C,\qquad z\mapsto1.          \tag{3.1}
\]

Equation (2.5) says the source is a polynomial ring in the \(L_i\).
The weak Schanuel assertion for logarithms of algebraic numbers says
precisely that

\[
 \ker(\operatorname{ev}_1)\cap
 \overline{\mathbf Q}[L_1,\ldots,L_n]=0.             \tag{3.2}
\]

Therefore:

> **Logarithmic G-function specialization lifting (LGSL).**  
> Algebraic independence of the functions \(L_i(z)\) over
> \(\overline{\mathbf Q}(z)\) is preserved at every ordinary nonzero
> algebraic specialization at which their endpoints are nonzero algebraic
> numbers.

For the family (1.1), LGSL is equivalent to algebraic independence of
\(\mathbf Q\)-independent logarithms of algebraic numbers.  It is not a
known G-function theorem; proving it in this generality is already the
target conjecture.

## 4. Tensor linearization of a hypothetical relation

If \(F(a_1,\ldots,a_n)=0\) has degree \(d\), let

\[
 M_\nu(z)=\prod_iL_i(z)^{\nu_i},\qquad |\nu|\le d.   \tag{4.1}
\]

Products of G-functions are G-functions, and the number of these monomials
is

\[
 N(n,d)=\binom{n+d}{d}.                              \tag{4.2}
\]

The nonlinear relation becomes one linear specialization relation

\[
 \sum_{|\nu|\le d}f_\nu M_\nu(1)=0,
 \qquad f_\nu\in\overline{\mathbf Q}.                \tag{4.3}
\]

By (2.5), the functions \(M_\nu(z)\) are linearly independent over
\(\overline{\mathbf Q}(z)\).  Hence it would suffice to prove a
**linear specialization-lifting theorem for this finite tensor packet**:
every algebraic linear relation among \(M_\nu(1)\) must lift to a rational
function relation among the \(M_\nu(z)\).

This is exactly the selected-coordinate tensor-period gate \(DTP_d\) from
Note 2033, now represented by explicit logarithmic G-functions.

## 5. Relation to known specialization methods

Siegel--Shidlovsky and its refinements provide powerful lifting theorems
for E-functions.  ABP criteria provide analogous lifting for suitable
function-field motives with a Frobenius difference equation.  Neither
applies here:

1. the \(L_i\) are G-functions, not E-functions;
2. the complex logarithm system has no arithmetic Frobenius semilinear
   equation;
3. known 1-motive period theorems classify linear relations among
   \(1,a_1,\ldots,a_n,2\pi i\), not linear relations among tensor monomials
   of degree \(d\ge2\).

The recent p-adic period results for 1-motives remain at this linear depth.
Thus no published result found in the audit supplies (4.3) \(\Rightarrow\)
a functional relation.

## 6. Revised proof program

The Ax--Schanuel geometry has reduced the problem to the same bridge from
the opposite side.  Note 2120 says external parameters cannot identify the
logarithm divisor for free; this note says the required identification is
exactly specialization lifting for the tensor packet (4.1).

The most concrete remaining program is therefore:

1. exploit the triangular Fuchsian system (1.4) on the finite symmetric
   tensor packet;
2. construct a specialization determinant at \(z=1\);
3. prove a zero estimate from the independent local monodromies (2.2);
4. obtain an all-place denominator/height bound strong enough to lift a
   zero at \(z=1\) to an identically zero functional relation.

Step 4 is the arithmetic ingredient absent from Ax--Schanuel.  Catalan
determinants and interpolation determinants are relevant precisely here,
not as substitutes for the period-torsor dimension theorem.

Run: python tools/check-note2121-log-g-function-specialization.py
