# Genericity forces every algebraic Jacobi spectral incidence to contain the residual section

## Status

- **THEOREM:** let the selected cofactor/modular point be generic on its
  algebraic image `X`.  Any algebraic Jacobi spectral equation `F(q,zeta)`
  over the number field which vanishes at the selected point with `zeta=1`
  must vanish on the entire section `zeta=1`.
- **THEOREM:** consequently `zeta-1` divides `F`.  If the spectral equation
  has nonzero first elliptic derivative—the condition needed to recover the
  logarithmic minor—its remaining factor is a local unit, so it defines
  exactly the original residual divisor and has cross-length one.
- **NO-GO:** no finite-type algebraic moving Jacobi spectral cover can both
  meet the generic exponential section transversely and provide a second
  circuit incidence.
- **REDUCTION:** a surviving bridge must use a coefficient not algebraic over
  the cofactor base (an exponential-period/irregular realization), or an
  arithmetic specialization class whose descent to the common function
  field is itself the theorem producing the contradiction.

## 1. Algebraic setup

Let `k=Qbar` and let `X` be the irreducible Zariski closure of the chosen
cofactor/modular map of the defect-one circuit.  Let

\[
 \eta\in X(\Omega)                                             \tag{1.1}
\]

be the image of the selected `k`-generic circuit point.  By definition, the
evaluation map

\[
 k[X]\longrightarrow\Omega,qquad f\longmapsto f(\eta)       \tag{1.2}
\]

is injective after replacing `X` by that image closure.

Introduce an independent Jacobi multiplicative coordinate `zeta` and the
residual section

\[
 D= X\times\{1\}\subset X\times\mathbf G_m.                  \tag{1.3}
\]

Analytically the circuit normal function would pull this coordinate back as

\[
 \zeta=y e^{-x},                                               \tag{1.4}
\]

so the selected exponential point lies at `(eta,1)`.  The point of the
argument is that (1.4) need not be algebraic: we first test every algebraic
spectral divisor on the ambient product.

## 2. Generic factor theorem

Let

\[
 F\in k[X][\zeta,\zeta^{-1}]                                  \tag{2.1}
\]

and suppose

\[
 F(\eta,1)=0.                                                  \tag{2.2}
\]

Then `F(-,1) in k[X]` vanishes at the generic point `eta`.  Injectivity of
(1.2) gives

\[
 F(q,1)=0\quad\text{identically on }X.                        \tag{2.3}
\]

Multiplying by a power of `zeta` reduces to an ordinary polynomial; the
factor theorem now yields

\[
 \boxed{F(q,\zeta)=(\zeta-1)G(q,\zeta)}                       \tag{2.4}
\]

for a Laurent polynomial `G`.  Thus every algebraic spectral divisor through
the selected point contains the whole residual section `D`.

The conclusion is unchanged after a finite algebraic cover of `X`, provided
`eta` is replaced by the generic point of the irreducible component it
selects.  It also applies to algebraic modular forms after choosing a local
line-bundle frame; transition units do not affect divisibility by the
Cartier equation `zeta-1`.

## 3. Same-minor transversality makes the quotient a unit

Differentiate (2.4) in the elliptic direction.  Along `D`,

\[
 \left.\partial_\zeta F\right|_{\zeta=1}=G(q,1).              \tag{3.1}
\]

To recover the Kronecker same-minor equation of Note 553, this derivative
must be nonzero at `eta`; otherwise the first normal Jacobian vanishes and
cannot equal a unit times `M_I`.  Therefore

\[
 G(\eta,1)\ne0.                                                \tag{3.2}
\]

After shrinking around the generic point, `G` is a unit.  Hence

\[
 (F)=(\zeta-1)                                                 \tag{3.3}
\]

in the local ring at `(eta,1)`.  Pulling back through any analytic or period
coordinate with `zeta-1=unit times mu+O(mu^2)` gives exactly `(mu)`.

If instead `G(eta,1)=0`, then `(zeta-1)^2` divides the first nonzero normal
term after repeating the argument on the generic section, or the divisor has
additional base-supported factors.  The former is a Rees power and loses the
nonzero first minor; the latter either misses the generic point or contains
the entire base and is already a common factor.  Neither supplies a new
transverse incidence.

## 4. Rectangular matrices and Fitting ideals

Let `A(q,zeta)` be an algebraic matrix and suppose a declared collection of
maximal minors vanishes at `(eta,1)`.  Apply Section 2 to every such minor.
Each belongs to `(zeta-1)`.  There are then only two possibilities:

1. after removing their common factor, one residual minor is a unit at the
   generic point; the Fitting ideal is locally exactly `(zeta-1)`;
2. every residual minor still vanishes generically, so another common
   factor or a higher power remains and the first normal rank is deficient.

Thus rectangular theta evaluation, Schur complements, and finite spectral
matrix factorizations obey the same dichotomy.  A determinant presentation
does not evade generic factorization.

Complete Hasse or principal-parts prolongation also adds nothing.  Since
`F(q,1)=0` identically, every base derivative of that identity is zero.
The first elliptic derivative is the unit `G`; higher jet matrices are block
triangular with the same diagonal residual equation, as in Notes 474 and
787.

## 5. Why an independent theta divisor cannot be made incident

Suppose the spectral equation is pulled back only from the algebraic
cofactor/modular base.  Then it is `F(q)` with no `zeta`.  Vanishing at the
generic point forces `F=0` identically, so it cannot define a transverse
theta divisor.  This recovers Note 498's generic-point argument.

Allowing algebraic dependence on `zeta` creates the factorization (2.4), but
then all transverse incidence is the already-known residual section.  Hence
the two natural algebraic choices are exhausted:

\[
 \begin{array}{c|c}
 \text{base-only theta divisor} & \text{misses generic point or is identically zero}\\
 \text{Jacobi divisor through }(\eta,1)
   & (\zeta-1)\times\text{unit, hence the same residual}.
 \end{array}                                                   \tag{5.1}
\]

This explains why neither a moving algebraic spectral cover nor the fixed
support objects of Notes 795--797 can provide the strict surplus.

## 6. Arithmetic meaning of the remaining loophole

The theorem applies to finite-type algebraic coefficients over the common
number field.  A `p`-adic Iwasawa determinant can vanish at an arithmetic
weight without being the specialization of one fixed algebraic function on
`X`; an irregular exponential period can similarly provide a nonalgebraic
coefficient.  These are not counterexamples to the theorem.  They are exactly
the remaining comparison problem.

To prove Schanuel by this route one would need to show that such an arithmetic
class has a strict descent to the circuit local algebra.  If the descent were
an ordinary algebraic Jacobi equation, Sections 2--4 would force it to be the
same residual and cap the cross-length.  Therefore a finite-place lower bound
exceeding that cap would immediately contradict the hypothetical
counterexample.  The missing theorem is precisely the strict descent, not a
new algebraic spectral polynomial.

## 7. Verdict

`CLOSED`: every finite-type algebraic Jacobi spectral divisor or Fitting
matrix through the generic selected exponential point as a source of a
second transverse incidence.

`PROVED`: same-minor transversality forces the local spectral equation to be
a unit multiple of the original residual.

`OPEN`: strict descent of a genuinely arithmetic/irregular class whose
finite-place Fitting length is larger than the algebraic cap.  Establishing
that descent would now itself complete the contradiction rather than merely
construct another candidate divisor.

