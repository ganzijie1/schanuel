# Hardy exterior versus finite repeated-T2 owner: adelic determinant audit

Date: 2026-11-28

## 0. Verdict

There is a canonical common adelic determinant line at the level of the
actual derivative orbit.  It requires neither a post-hoc evaluation point
nor a defining rescaling.  Put

```text
O_Q=span_Q(P,DP,...,D^(n-1)P),       n=2r,
L=det_Q O_Q,
omega_orb=P wedge DP wedge ... wedge D^(n-1)P.       (0.1)
```

At the Archimedean place give `L_C` the Hardy **column-exterior** norm
induced by `Q -> Q(z,e^z)` on the predeclared Roy circle.  At every finite place give
it the pullback lattice norm induced by the literal integral map

```text
A_fin=diag(M_T(p),M_(T-r)(p)) A_Z                  (0.2)
```

to the `n` actual repeated-T2 lines.  Thus

```text
||omega_orb||_(infinity,ext)^2=det Gram_H(f,f',...,f^(n-1)),
||omega_orb||_ell=|det A_fin|_ell                  (0.3)
```

in the displayed orbit bases, with orbit saturation and every clearing
factor retained by changing the rational section rather than deleting an
index.  This is an honest adelic metrized line.

The scalar Wronskian-Hardy owner is a second legitimate metric on the same
one-dimensional line:

```text
||omega_orb||_(infinity,Wr)
 =||Wr(f,f',...,f^(n-1))||_(H2).                   (0.3a)
```

The two metrics must not be identified.  Both are nonzero and both have
upper bound `exp(-nU+o(nU))`; the column-exterior metric is the one to which
the exact primal/dual Gram inequality below applies.  The scalar
Wronskian metric gives the same lower obstruction directly on the
one-dimensional line.

The construction does **not** yield a product-formula contradiction.  For
either Archimedean metric its arithmetic degree is the missing comparison
height itself:

```text
deg_hat(Lbar)
 =-log ||omega_orb||_(infinity,*)-sum_ell log||omega_orb||_ell
 =log(|det A_fin|/||omega_orb||_(infinity,*)).      (0.4)
```

The proved bounds imply, for
`d=v_p(det A_fin)=2rT-r^2`,

```text
deg_hat(Lbar)>=nU+d log p-o(nU).                    (0.5)
```

Consequently a direct comparison determinant of cost `o(nU)` is
impossible.  More generally, for every predeclared Hilbert realization of
the coefficient space, exterior Cauchy--Schwarz forces the dual norm of the
literal finite functional to satisfy the same lower bound.  This includes
Hardy, Paley--Wiener moment, de Branges, reproducing-kernel, Toeplitz and
Hankel-Gram realizations.  Beurling--Malliavin multipliers cannot change
the conclusion: after the multiplier is fixed, the same inequality applies;
choosing it from the particular `P` is an adaptive metric.

Arakelov determinant of cohomology and Deligne pairings can package (0.4)
only after a genuine proper algebraic realization is supplied.  Their
functorial isomorphisms and metric anomaly formulae record the comparison
height; they do not prove the new upper bound

```text
deg_hat(Lbar)=o(nU).                                (0.6)
```

Thus the strict positive result is the same-line adelic construction
(0.1)--(0.4).  The strict no-go is that none of the named analytic
comparison mechanisms can make its literal transition subcritical.  A
future geometric route must prove (0.6) from an independently constructed
canonical algebraic family; it cannot define (0.6) by renormalizing the
Archimedean metric.

```text
COMMON ORBIT ADELIC DETERMINANT LINE:                 CONSTRUCTED
HARDY METRIC ON THE LITERAL ORBIT SECTION:            CONSTRUCTED
ALL FINITE A_fin PULLBACK NORMS ON THE SAME SECTION:  CONSTRUCTED
RATIONAL-SCALAR INVARIANCE:                           PROVED
UNIVERSAL HILBERT DUAL-EXTERIOR LOWER BOUND:          PROVED
DIRECT COMPARISON COST o(nU):                         IMPOSSIBLE
DE BRANGES/PALEY-WIENER/BM ESCAPE:                    FALSE
TOEPLITZ/HANKEL/RESULTANT ESCAPE:                     FALSE
ARAK/DOLBEAULT/DELIGNE AUTOMATIC DEGREE UPPER BOUND:  FALSE
REQUIRED NEW THEOREM:                                 CANONICAL GEOMETRIC DEGREE UPPER BOUND
SCHANUEL PROVED:                                      FALSE
```

## 1. The common line without a scalar fold

Let `E_Z` be the declared coefficient lattice containing every
`Q_h=D^hP`, and let `C_P:Q^n -> E_Q` have these columns.  The exponential
substitution

```text
Phi:E_C -> Hol(D_R),       Phi(Q)(z)=Q(z,e^z)        (1.1)
```

is injective because `e^z` is transcendental over `C(z)`.  Pulling the
Hardy inner product on the predeclared circle back through `Phi` gives a
positive Gram form `G_H` on `E_C`.  Hence

```text
H_P^2=det(C_P^* G_H C_P)
     =||omega_orb||_(infinity,ext)^2.               (1.2)
```

Hadamard's inequality and the Cauchy bounds for the columns give

```text
H_P <= product_(h<n)||f^(h)||_(H2)
    <= exp(-nU) product_(h<n) h! rho^(-n(n-1)/2)
    = exp(-nU+o(nU)).                               (1.2a)
```

Separately, the alternating Wronskian map

```text
Lambda^n E_C -> H^2,       Q_0 wedge ... wedge Q_(n-1)
  |-> Wr(Phi Q_0,...,Phi Q_(n-1))                  (1.2b)
```

is linear and is nonzero on `omega_orb`.  Pulling the `H^2` norm along
(1.2b) gives (0.3a), with the already-proved Roy-small bound.  It is not the
Gram norm in (1.2), but on the one-dimensional line all subsequent adelic
degree and rational-scalar arguments apply verbatim.

The full finite map is a fixed rational row map on the same coefficient
space.  After the already-declared factorial clearing and the two power
blocks, write it as

```text
L_fin:E_Q -> Q^n,       L_fin C_P=A_fin.             (1.3)
```

The target `Q^n` is not an invented coordinate space: its standard lines
are the primitive lines in the `n` actual copies of the `B=5` T2 exterior
chain.  Give those lines their integral local norms.  Pullback through
`L_fin|O_Q` gives (0.3) at every finite prime.

If the ordered orbit lattice has index `s` in its saturation, then
`omega_orb=s omega_prim`.  Replacing `omega_orb` by `omega_prim` changes
every local coordinate by the same rational scalar `s^(-1)` and changes
neither (0.4) nor the adelic isomorphism class.  Thus saturation cannot be
silently discarded, but it also creates no ambiguity.

The fixed repeated-T2 squared length `q_*` can be included by tensoring the
target with its declared rank-one metrized line.  It adds the explicit term
`(n/2)log q_*` to the Archimedean pullback and the matching rational local
ledger.  It cannot cancel (0.5), and no cross Gram is omitted because the
map itself is the literal `A_fin`.

## 2. Exact arithmetic degree and rational-scalar test

Only finitely many finite norms in (0.3) are nonunit.  The rational product
formula gives

```text
-sum_ell log |det A_fin|_ell=log|det A_fin|.         (2.1)
```

Combining (1.2), (1.3) and (2.1) proves (0.4).  Since

```text
p^d divides det A_fin,       d=2rT-r^2,
H_P<=exp(-nU+E_an),          E_an=o(nU),             (2.2)
```

equation (0.5) follows for `*=ext` and for `*=Wr`.

This also handles arbitrary rational normalization.  For `a in Q^*`,
replacing the section by `a omega_orb` adds `-log|a|` at infinity and
`-sum_ell log|a|_ell` at finite places.  Their sum is zero.  Downweighting
`p^d` by `a=p^(-d)` therefore introduces exactly the missing denominator
at `p`; it does not lower (0.4).  A nonrational scalar can make one complex
norm convenient, but then it is not a rational section and has no finite
coordinates to which the rational product formula applies.

This is stronger than the elementary observation that an integer divisible
by `p^d` has complex absolute value at least `p^d`: it proves that the
obstruction persists after every rational change of determinant
trivialization.

## 3. Universal Hilbert exterior obstruction

The obstruction is independent of the Hardy formula.  Let `G` be any
positive definite Hermitian form on `E_C`, predeclared independently of the
particular auxiliary polynomial.  Define

```text
H_G(C)=det(C^* G C)^(1/2),
K_G(L)=det(L G^(-1) L^*)^(1/2).                     (3.1)
```

Here `K_G(L)` is the dual norm of the row exterior
`ell_1 wedge ... wedge ell_n`.  Exterior Cauchy--Schwarz, equivalently
Cauchy--Binet after inserting `G^(1/2)`, gives

```text
|det(LC)| <= H_G(C) K_G(L).                         (3.2)
```

Taking `C=C_P`, `L=L_fin` and using (2.2),

```text
log K_G(L_fin)
 >= nU+d log p-E_an                                 (3.3)
```

whenever `H_G(C_P)` has the proved Roy-small upper bound.  Equality holds
when the ambient coefficient space is exactly the orbit space.  In a larger
space, unused orthogonal directions can only make (3.2) weaker; they do not
produce a subcritical upper bound for `K_G`.

This theorem closes a possible loophole in which a clever analytic metric
was expected to make both exteriors small.  If the metric keeps the actual
orbit Roy-small, the literal finite row exterior is forced to be large in
the dual metric.  If it makes the finite dual exterior small, it must make
the orbit exterior large enough to preserve (3.2).

## 4. Paley--Wiener moments and de Branges spaces

On an imaginary interval one may use the ambient exponential-polynomial
basis

```text
phi_(j,a)(t)=(it)^a exp(ijt).                        (4.1)
```

Its `L^2[-pi,pi]` Gram matrix is an explicit confluent Fourier moment
matrix.  The finite Hasse/coefficient rows are an explicit matrix `L_fin`
in the same basis.  This gives a completely explicit period comparison:

```text
|det A_fin|^2
 <=det(C_P^* G_PW C_P) det(L_fin G_PW^(-1)L_fin^*). (4.2)
```

Thus Paley--Wiener moments do construct the comparison determinant, but
(3.3) proves that its determinant is at least critical.  Computing the
moments more accurately cannot alter this inequality.

The same statement holds in a de Branges space whenever the transformed
finite-dimensional exponential-polynomial space embeds continuously.
Sampling theorems identify frames of reproducing kernels and their frame
bounds; they do not identify the Hasse row exterior with a unit dual
exterior.  For context, al-Sa'di--Weber construct sampling frames in de
Branges spaces through Naimark dilation:
https://arxiv.org/abs/1602.01821.  Applying such a frame merely factors
`G` in (3.1), so (3.2) remains exact.

There is also a type mismatch: polynomial times positive real exponentials
are not themselves `L^2(R)` Paley--Wiener functions.  Rotation, finite
windows or an outer multiplier is needed.  Each choice changes `G`; none
changes the exterior inequality.

## 5. Beurling--Malliavin does not supply arithmetic normalization

The multiplier theorem produces nonzero entire functions of small
exponential type under logarithmic-integral hypotheses.  Effective versions
estimate the multiplier from the prescribed weight; for example:
https://arxiv.org/abs/2502.04859.

For this problem there are only two possibilities.

1. The multiplier is fixed from the active scale before `P` is known.  It
   defines another positive Gram form `G_M`, and (3.2)--(3.3) apply
   verbatim.
2. The multiplier is chosen after inspecting `P`, its zeros or the finite
   rows.  Then the metric is adaptive and can encode the desired
   comparison.  It is not the required predeclared adelic owner.

Beurling--Malliavin density controls completeness or the existence of a
minorant/multiplier.  It supplies neither a rational lattice, a selected
prime valuation, nor an upper bound for the determinant of the specific
finite row exterior.  Its type cost is therefore secondary to the exact
lower bound (3.3).

## 6. Toeplitz, Hankel and resultant identities

Hardy and Paley--Wiener Gram matrices can be represented by Toeplitz or
Hankel moment matrices.  Borodin--Okounkov type identities factor Toeplitz
determinants into an explicit scalar and a Fredholm determinant; see the
primary account https://arxiv.org/abs/math/9909010.  In the present finite
problem such identities can compute `H_G(C)` or `K_G(L)` but cannot change
their product constraint (3.2).

A polynomial resultant is useful only if an algebraic pair of polynomials
whose Sylvester/Bezout determinant is the required finite coordinate is
specified.  If that resultant is `det A_fin`, it has the same factor
`p^d`; if it is the analytic Wronskian, it is a different Pluecker
coordinate.  An identity between them necessarily contains the comparison
factor in (3.3).  Calling this factor a Toeplitz constant, a Hankel
determinant, a Fredholm determinant or a resultant does not bound it.

## 7. Arakelov determinant of cohomology and Deligne pairing

The metrized line in Section 1 is already a legitimate rank-one adelic
object.  Arakelov formalism records (0.4) exactly.  What is absent is an
independent geometric upper bound (0.6).

Determinant of cohomology and Deligne pairing do provide canonical line
isomorphisms for proper flat algebraic morphisms.  An explicit construction
of the Deligne pairing from determinants of cohomology is given in
https://arxiv.org/abs/1911.05367, and a general Deligne--Riemann--Roch
isomorphism in https://arxiv.org/abs/2509.05077.  These results require the
algebraic family and line bundles as input.  The map
`Q(Z,W)->Q(z,e^z)` and the Roy-selected coefficient packet have not been
realized as the cohomology of such a proper flat family.

Even under a hypothetical realization, a determinant-line isomorphism is
not a small-height theorem.  Quillen metrics, analytic torsion and anomaly
terms are precisely the Archimedean comparison data.  Rescaling a Hermitian
metric changes those terms while leaving the finite model fixed.  A
Deligne-pairing formula faithfully transports this change; it does not bound
it by `o(nU)`.

The exact sufficient new theorem is therefore:

```text
CanonicalRoyOrbitDegreeBound:
  construct a proper arithmetic/geometric object X_N before choosing P;
  identify det RGamma(X_N,F_N) with det O_Q in the literal orbit basis;
  identify its Quillen/Deligne metric with the predeclared Hardy exterior;
  identify every integral local realization with the literal A_fin map to
    the actual repeated-T2 lines, including F_L and saturation;
  prove by geometric positivity/cancellation, not metric declaration, that
    deg_hat det RGamma(X_N,F_N)=o(nU).                (7.1)
```

Together with (0.5), (7.1) would give the desired contradiction.  No
currently identified de Branges, Paley--Wiener, Beurling--Malliavin,
Toeplitz/Hankel, resultant, Arakelov or Deligne-pairing theorem constructs
the first four clauses and proves the fifth.

## 8. Consequence for the active bridge

The appropriate remaining target is not a direct subcritical norm
transition: Section 3 proves that target false for the literal finite map.
The only viable adelic formulation is a two-sided arithmetic-degree
argument:

```text
local Hardy + A_fin owners  -> deg_hat >= nU+d log p-o(nU),
new canonical geometry      -> deg_hat <= o(nU).     (8.1)
```

The first arrow is now rigorous and uses the same determinant line.  The
second arrow is a genuinely new height theorem.  It cannot be replaced by
choosing a convenient norm, a sampling frame or a determinant identity.

## 9. Reproduction

Run

```powershell
python computations/check_t4_hardy_finite_adelic_determinant_period_comparison.py
```

The checker verifies the exterior duality inequality and its sharp square
case, the exact adelic degree/product-formula identity, invariance under
nontrivial rational section changes, the selected-prime/repeated-line lower
bound, and the active exponent comparison.
