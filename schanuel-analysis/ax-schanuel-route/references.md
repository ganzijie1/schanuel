# Primary references

## 2026 Siegel--Shidlovskii preparation matrices

- Boris Adamczewski and Colin Faverjon, *The Siegel--Shidlovskii Method
  Revisited*, arXiv:2611.02907 (2026), especially Theorem 1.1 and Sections
  3.2--3.5.  The paper incorporates functional relations as fixed rows of
  the preparation matrix and obtains a Siegel--Lang type independence
  measure.  Note 241 imports the matrix organization, not a uniform
  quantitative theorem: the published constants concern a fixed
  differential system and do not directly control our growing truncations.

## Bhargava factorial determinant lines

- Manjul Bhargava, *P-orderings and polynomial functions on arbitrary
  subsets of Dedekind rings*, J. Reine Angew. Math. 490 (1997), 101--127.
  Imported input: local `p`-orderings and the associated factorial ideals.
- Brian Diaz, *Bhargava Gamma Functions for Determinant-Admissible Sets*,
  arXiv:2607.26321 (2026 draft).  The determinant-line viewpoint clarifies
  why scalar Vandermonde slopes are factorial ideals; its multivariable
  extension is explicitly outside the paper's completed scope.  Note 242
  uses only the classical `p`-ordering definition, not the draft's open
  analytic completion.

## Ax-Schanuel

1. James Ax, *On Schanuel's conjectures*, Annals of Mathematics 93 (1971),
   252-268. DOI: 10.2307/1970774.

   Imported result: the differential-field Ax-Schanuel theorem for
   exponentiation.  Note 531 uses its rank modulo the constant field and
   records explicitly that nonconstancy alone does not imply the
   `r>=n-1` rank needed for a direct contradiction inside a defect-one
   variety. Note 545 uses Ax--Schanuel only upstream in the
   dimension/isolation reduction and does not infer a scheme-theoretic
   multiplicity statement from it.

2. Jonathan Pila, *Combining the conjectures of Schanuel and Zilber-Pink*,
   Rendiconti Lincei - Matematica e Applicazioni 36 (2025), 653-670.
   DOI: 10.4171/RLM/1086.

   Imported results:

   - Theorem 3.5: complex Ax-Schanuel for the graph of `exp`;
   - Conjecture 3.6: the `Qbar`-Ax-Schanuel strengthening;
   - Proposition 3.8: that strengthening is equivalent to Schanuel's
     conjecture;
   - the proof pattern separating nonconstant functions from affine
     constants, used in Proposition 3.1 of this directory.  Note 531 uses
     this separation to explain why proper-rank rotundity does not replace
     the lower-arity induction when an arc has affine constant rational
     relations. Note 545 uses the same source only at the level of reduced
     component dimensions; neither Ax--Schanuel nor Zilber--Pink is imported
     there as a local-multiplicity theorem.

## Exponential algebraic closure

3. Jonathan Kirby, *Exponential algebraicity in exponential fields*,
   Bulletin of the London Mathematical Society 42 (2010), 879-890;
   arXiv:0810.4285.

   Imported results: exponential algebraic closure is a pregeometry;
   Proposition 7.2 puts every essential counterexample in
   `ecl^F(emptyset)`. Hence essential counterexamples in `C_exp` form a
   countable set. Note 545 also imports the definition of a Khovanskii
   system as a square exponential-polynomial system with nonzero Jacobian,
   while separating that auxiliary nonsingular ideal from the actual
   exponential residual ideal on the algebraic locus.

## Geometric exponential equations

4. Vahagn Aslanyan, Jonathan Kirby, Vincenzo Mantova, *A geometric approach
   to some systems of exponential equations*, International Mathematics
   Research Notices (2023); arXiv:2105.12679.

   Context: geometric control of exponential-equation intersections,
   including structure in zero-dimensional intersections under their stated
   hypotheses. These results concern existence/parametrization and do not by
   themselves imply the arithmetic special-value target `IPS`.

## Arithmetic interpolation and unlikely intersections

5. OpenAI, *The irrationality exponent of pi is 2*, preprint,
   September 24, 2026, OpenAI mathematics release.

   Imported method: centre-uniform separated-weight interpolation, an
   arithmetic lower bound for a nonzero Gaussian-integer determinant, and
   the collision/error dichotomy giving the analytic upper bound. The
   selected main irrationality-exponent statement has an accompanying Lean
   formalization.

6. OpenAI, *The abelian Zilber-Pink conjecture*, preprint,
   September 24, 2026, OpenAI mathematics release.

   Context: maximal-atypical finiteness in abelian varieties over `Qbar`,
   using Ax-type tangent positivity, height-scale decomposition, arithmetic
   positivity, and a product theorem. Its algebraic-point height machinery
   does not directly apply to transcendental points on the exponential graph.

7. Frank Calegari, Vesselin Dimitrov, Yunqing Tang,
   *The linear independence of 1, zeta(2), and L(2,chi_{-3})*,
   arXiv:2408.15403.

   Imported status and method: Section 14 proves linear independence for
   certain products `log(1+1/m)log(1+1/n)` when the integer parameters are
   sufficiently close. The paper explicitly records
   `log(2)log(3)` as open. Its principal tool is an arithmetic-holonomy
   bound for holonomic power series with controlled denominator growth.

8. Frank Calegari, Vesselin Dimitrov, Yunqing Tang,
   *Arithmetic holonomy bounds and effective Diophantine approximation*,
   arXiv:2510.04156.

   Context: quantitative arithmetic-holonomy methods, irrationality
   measures, and a new proof of the transcendence of pi. This is a candidate
   source for quantifying denominator and height terms in `AMF`.

9. Shawn Krisman, *Products of two logarithms and arithmetic holonomy
   bounds*, preprint, 2026.

   Context: combines explicit Hermite--Pade forms with an order-thirteen
   monodromy computation certified by rigorous interval arithmetic. Its
   stated product results do not include `log(2)log(3)`, but the certified
   irreducibility workflow is relevant to `MOD-MON`.

## Modular and period geometry

10. Jonathan Pila, Jacob Tsimerman, *Ax-Schanuel for the j-function*,
    Duke Mathematical Journal 165 (2016), 2587-2605.
    DOI: 10.1215/00127094-3620005.

    Imported context: atypical functional relations for `j` are governed
    by modular relations. This is a structural model for the modular test
    route, not a proof of numerical Schanuel.

11. Annette Huber, Gisbert Wuestholz, *Transcendence and Linear
    Relations of 1-Periods*, Cambridge Tracts in Mathematics 227, 2022.

    Imported boundary: linear relations among 1-periods, including
    logarithms of algebraic numbers, are controlled by 1-motives. The
    tensor product producing `log(2)log(3)` is outside that theorem.

12. A. B. Goncharov, *The double logarithm and Manin's complex for
    modular curves*, Mathematical Research Letters 4 (1997), 617-636.

    Context: double logarithms and products of logarithms occur as
    weight-two mixed-Tate periods and satisfy shuffle relations.

## Algebraic approximation of logarithms

13. Damien Roy, Michel Waldschmidt, *Approximation diophantienne et
    independance algebrique de logarithmes*, Ann. Sci. Ecole Norm. Sup. 30
    (1997), 753-796. DOI: 10.1016/S0012-9593(97)89938-7.

    Imported result: Theorem 0.2 excludes homogeneous quadratic relations
    among logarithms in the transcendence-degree-one case, modulo rational
    linear subspaces.

14. Heinrich Massold, *Diophantine Approximation on varieties III:
    Approximation of non-algebraic points by algebraic points*,
    arXiv:0711.3645. Used only for the general approximation exponent scale.

15. Shawn Krisman, *The product `log(1+1/N)log(1+2/N)` and rational conics
    through two logarithms*, Hexagon 2611.00807v1 (2026).

    Imported result and boundary: explicit two-level Rodrigues
    Hermite--Pade forms exclude rational affine conics through the two
    logarithms for stated large-`N` ranges. The parameter `N=1` is exactly
    `log 2 log 3`; the paper reports a best effective ratio far below the
    required threshold and concludes that a new mechanism is needed.

## Arithmetic foliations and special values

16. Jean-Benoit Bost, *Algebraic leaves of algebraic foliations over number
    fields*, Publications Mathematiques de l'IHES 93 (2001), 161-221.
    DOI: 10.1007/s10240-001-8191-3.

    Imported boundary: the arithmetic algebraization method uses
    `p`-integrability of the reduced foliation. The exponential distribution
    fails this hypothesis, as computed in
    `09-arithmetic-foliation-and-dilation.md`; Note 444 further audits the
    algebraic-center and local-radius hypotheses for the intrinsic circuit
    germ.

17. Patrice Philippon, *Criteres pour l'independance algebrique*,
    Publications Mathematiques de l'IHES 64 (1986), 5-52.
    DOI: 10.1007/BF02699191.

    Context: algebraic-independence criteria convert simultaneous degree,
    height, nonvanishing, and small-value estimates into transcendence-degree
    bounds. The missing `MDIL-UNIT` and `MDIL-SMALL` estimates are of this type.

18. Frits Beukers, *A refined version of the Siegel-Shidlovskii theorem*,
    Annals of Mathematics 163 (2006), 369-379.

    Imported boundary: algebraic relations among special values are
    controlled for E-functions satisfying finite-rank linear differential
    equations. General inverse branches of exponential-polynomial maps are
    nonlinear and need not be holonomic.

19. Wadim Zudilin, *Diophantine problems related to the Omega constant*,
    arXiv:2004.11029 (2020).

    Imported boundary: explicitly asks whether `Omega=W(1)` is non-Liouville
    and requests an irrationality measure. This is the one-dimensional
    quantitative test for nonlinear inverse-branch specialization.

20. Yuri Bilu, Florian Luca, Amalia Pizarro-Madariaga, *Rational Products of
    Singular Moduli*, Journal of Number Theory 158 (2016), 397-410;
    arXiv:1410.1806.

    Imported data: the complete 29-entry table of class-number-two
    discriminants and their exact Hilbert class polynomials. It rigorously
    excludes CM for the quadratic `j`-values in
    `07-modular-form-route.md`.

21. Ricardo Perez-Marco, *Local monodromy formula of Hadamard products*,
    arXiv:2011.10497.

    Imported method: square-root Hadamard products acquire elliptic-integral
    logarithmic monodromy, supporting the explicit no-descent calculation.

22. The Stacks Project, Lemma 50.19.5 (tag `0FW2`), *Frobenius action on
    de Rham cohomology*, and Lemma 51.17.6 (tag `0EC0`), *Kunz*.

    Imported result: relative Frobenius of a smooth `r`-fold in
    characteristic `p` is finite flat of degree `p^r`; equivalently its
    pushed-forward structure sheaf has rank `p^r`.

23. Jacob Lurie, *Full Level Structures on Elliptic Curves*, preprint
    (2018/2020), Section 3, Theorem 3.2.

    Imported result: if `pi` is regular, `pi^p` divides `p`, and the local
    rings along `pi` are regular, then the mixed Frobenius
    `R/pi R -> R/pi^p R` is flat. In relative dimension `r` its local
    finite-flat rank is `p^(r+1)`: the extra factor `p` is the vertical
    ramification thickness and must not be omitted from the determinant
    ledger.

24. Nicholas M. Katz, *p-adic properties of modular schemes and modular
    forms*, in *Modular Functions of One Variable III*, Lecture Notes in
    Mathematics 350, Springer (1973), 69-190.
    Stable URL: https://web.math.princeton.edu/~nmk/old/padicpropMFMS.pdf

    Imported framework: canonical subgroups, Frobenius on p-adic modular
    functions, the Atkin `U` operator, q-expansions, Gauss--Manin
    connections, and the canonical/unit-root direction. These structures are
    candidates for globalizing the divided-power q-jets in
    `18-divided-power-q-jets.md`.  Theorem 1.6.1 and Corollary 1.6.2 say that
    q-expansions at a cusp on every connected component detect a modular form
    and detect whether its coefficients lie in a prescribed coefficient
    submodule.  Note 497 applies this to global divisibility by a base prime;
    it does not infer that evaluation at an interior algebraic point preserves
    a unit coefficient.

25. Robert F. Coleman, *p-adic Banach spaces and families of modular forms*,
    Inventiones Mathematicae 127 (1997), 417-479.

    Imported framework: overconvergent modular forms, finite Frobenius
    morphisms, trace constructions for `U`, and compact-operator slope
    theory. This supports the ordinary-projector formulation but does not by
    itself give the primitive scalar determinant required by `MODULARIZE-DP`.

26. The Stacks Project, Lemma 48.25.5 (tag `0C15`) and Section 49.11
    (tag `0FKX`), *Finite syntomic morphisms*.

    Imported framework: finite flat local complete-intersection morphisms are
    Gorenstein, so their relative dualizing module is invertible. The explicit
    top-coefficient generator and unit pairing used in
    `19-gorenstein-cartier-residue.md` are proved directly there.

27. Jean-Benoit Bost, *Evaluation maps, slopes, and algebraicity criteria*,
    Proceedings of the International Congress of Mathematicians, Madrid 2006,
    Volume II, 537-562.

    Imported framework: arithmetic slope inequalities for evaluation maps,
    infinitesimal neighborhoods and formal germs, with finite-place
    divisibility and archimedean operator norms in one determinant-line
    ledger. In the present route this framework requires the new
    positive-capacity thickening stated in `CAPACITARY-FITTING`; the
    distinguished transcendental complex point is not itself a
    number-field-valued evaluation point.

28. Michel Laurent, *Equations diophantiennes exponentielles*, Inventiones Mathematicae 78 (1984), 299-327.

    Imported result: the torsion closure of a torus subvariety is a finite union of torsion cosets; this is used in note 33.

29. Yuri V. Nesterenko, *Modular functions and transcendence questions*, Sbornik: Mathematics 187:9 (1996), 1319-1348. DOI: 10.1070/SM1996v187n09ABEH000158.

    Imported result and boundary: `pi`, `exp(pi)`, and `Gamma(1/4)` are algebraically independent, but the CM specialization does not eliminate modular values at `tau=i/(2 pi)`.

30. Jonathan Pila and Jacob Tsimerman, *Ax-Schanuel for the j-function*, Duke Mathematical Journal 165:13 (2016), 2587-2605. DOI: 10.1215/00127094-3620005.

    Imported result: atypical functional intersections for `j` are governed by modular relations; this does not specialize arbitrary non-CM numerical parameters.

31. Wayne M. Lawton, *A problem of Boyd concerning geometric means of polynomials*, Journal of Number Theory 16 (1983), 356-362.

    Imported result: multivariable Mahler measure is obtained as a limit of one-variable specializations along increasingly independent exponent vectors. It explains why norms over generic torsion grids record global Mahler energy rather than the distinguished local analytic contraction.

32. Jean-Benoit Bost, *Algebraic leaves of algebraic foliations over number fields*, Publications Mathematiques de l'IHES 93 (2001), 161-221. DOI: 10.1007/s10240-001-8191-3.

    Imported boundary: a leaf through a number-field rational point is algebraic under p-closedness and an archimedean Liouville hypothesis. The exponential foliation has a rational anchor but maximal, not vanishing, p-curvature; note 39 computes the exact projected quotient.

33. Bernard Dwork, *On the rationality of the zeta function of an algebraic variety*, American Journal of Mathematics 82 (1960), 631-648. DOI: 10.2307/2372974.

    Imported framework: p-adic Frobenius and splitting-function methods underlying the integral overconvergent Dwork operator. Note 40 records why the ramified uniformizer alone is adelically critical in the present excess-line problem. Note 549 audits the corresponding rank-one splitting multiplier on one fixed circuit minor and separates unit gauge, Tate factor, and genuine horizontal divisibility.

33a. Steven Sperber, *Newton polygons for general hyperkloosterman sums*,
    Asterisque 119--120 (1984), 267--330.
    Stable URL: https://www.numdam.org/item/AST_1984__119-120__267_0/

    Imported formulas for Note 549: Section 5 takes the Artin--Hasse series
    `E`, chooses `gamma` of valuation `1/(p-1)`, defines the Dwork splitting
    function `theta_infty(z)=E(gamma z)`, proves the coefficient bound
    `ord(B_m)>=m/(p-1)`, and forms its Frobenius-conjugate product. These
    formulas provide an overconvergent unit multiplier; they do not identify
    its nuclear coefficient decay with divisibility of a fixed circuit
    Jacobian minor.

34. Gisbert Wustholz, *Multiplicity estimates on group varieties*, Annals of Mathematics 129 (1989), 471-500. DOI: 10.2307/1971514.

    Imported framework and boundary: high-order vanishing at a finite group packet forces an obstructing algebraic subgroup under explicit degree/multiplicity inequalities. A merely complex subgroup containing the scalar orbit does not contradict the homogeneous rational exception required here.

35. Stephane Fischler, *Interpolation on algebraic groups*, Compositio Mathematica 141 (2005), 907-925. DOI: 10.1112/S0010437X05001351.

    Imported framework and boundary: the jet-evaluation map at finitely generated group points is surjective under subgroup inequalities. Direct application at the transcendental generic point gives complex coefficients; note 44 records the additional descent needed for full dilation subvarieties over `K_0`.

36. Enrico Bombieri and Jeffrey Vaaler, *On Siegel's lemma*, Inventiones Mathematicae 73 (1983), 11-32.

    Imported result: a positive-dimensional kernel of a number-field linear system contains a vector whose height is controlled by the height/covolume of the system. This supplies the kernel-vector step in note 45.

37. Ahmed Abbes and Thierry Bouche, *Theoreme de Hilbert-Samuel arithmetique*, Annales de l'Institut Fourier 45 (1995), 375-401. DOI: 10.5802/aif.1458.

    Imported result: arithmetic Hilbert--Samuel asymptotics for fixed projective arithmetic models. Dividing arithmetic degree by rank gives the linear-in-degree average slope used in note 45.

38. David Blazquez-Sanz, Guy Casale, James Freitag, and Joel Nagloo,
    *A differential approach to Ax-Schanuel, I*, Annals of Mathematics,
    accepted 7 May 2026.

    Imported result and boundary: there is a strong Ax--Schanuel theorem for
    the combination of the derivatives of the `j`-function and the
    exponential function. It classifies functional differential relations;
    it does not supply the number-field anchor or arithmetic specialization
    required in note 46.

39. Tiago J. Fonseca, *Algebraic independence for values of integral
    curves*, revised 22 March 2026, arXiv:1710.00563.

    Imported framework and boundary: arithmetic auxiliary sections from
    Bost's slope method, moderate-growth jet estimates between two disk
    centers, and a geometric generalization of Nesterenko's method for an
    integral curve of a number-field vector field. The scalar exponential
    direction `sum c_i D_i` is not defined over the fixed number field, so a
    commuting-multiderivation relative version is still required.

40. Ngaiming Mok, Jonathan Pila, and Jacob Tsimerman, *Ax-Schanuel for
    Shimura varieties*, Annals of Mathematics 189 (2019), 945-978. DOI:
    10.4007/annals.2019.189.3.7.

    Imported result: Ax--Schanuel with derivatives for pure Shimura
    uniformization maps, including a jet-space formulation based on
    higher-order contact. This is a model for exceptional-locus
    classification, not a numerical specialization theorem.

41. Stephane Fischler and Michael Nakamaye, *Seshadri constants and
    interpolation on commutative algebraic groups*, Annales de l'Institut
    Fourier 64 (2014), 1269-1289. DOI: 10.5802/aif.2880.

    Imported boundary: Seshadri constants and obstruction subgroups give
    sharp interpolation estimates for structured finite point sets. For an
    unstructured finite set, the subgroup-box theorem reduces to the
    tautological existence of a Seshadri constant; it does not cover the
    positive-dimensional relative functionals of note 49.

42. Stephane Fischler and Michael Nakamaye, *Connecting Interpolation and
    Multiplicity Estimates in Commutative Algebraic Groups*,
    arXiv:1209.2354.

    Imported result and boundary: a chain of algebraic subgroups controls
    the base locus between the interpolation and multiplicity regimes for a
    finitely generated subgroup box. The authors explicitly note that in the
    intermediate degree range no general nontrivial lower rank bound is
    known. The dilation subvarieties `[k]W` are not such a subgroup box.

43. Michael Nakamaye, *Multiplicity estimates and the product theorem*,
    Bulletin de la Societe Mathematique de France 123 (1995), 155-188. DOI:
    10.24033/bsmf.2255.

    Imported framework and boundary: intersection-theoretic multiplicity
    estimates for analytic subgroup contact on varieties with an algebraic
    group action produce a proper obstruction subgroup. Integer dilation of
    a subvariety is an endomorphism orbit, not an algebraic group-translation
    orbit, so an additional relative/dynamical argument is required.

44. Gal Binyamini and Yuval Salant, *Sharp zero estimates for trajectories
    of polynomial vector fields*, arXiv:2609.24148 (2026).

    Imported result and boundary: under an arithmetic global `D`-property,
    a polynomial vector field over a number field admits essentially sharp
    height-sensitive zero and small-value estimates on a compact trajectory.
    A single radial orbit in arity greater than one preserves its projective
    additive direction and is not Zariski dense over `C`; note 52 therefore
    requires a relative orbit-family version.

45. Gal Binyamini, *Multiplicity estimates, analytic cycles and Newton
    polytopes*, arXiv:1407.1183 (2014).

    Imported framework: multiplicity along trajectories of a polynomial
    vector field can be bounded under the `D`-property by constructing
    multiplicity cycles. The published machinery concerns trajectories; it
    does not directly turn the positive-dimensional relative base-point
    certificate of notes 49 and 52 into an invariant differential ideal.

46. Kurt Mahler, *Perfect systems*, Compositio Mathematica 19 (1968),
    95-166.

    Imported framework: distinct exponential functions form the basic
    perfect Hermite--Padé system, so every admissible degree multi-index is
    normal.  Note 54 uses this as the model for the boundary coefficient,
    not as a direct theorem for the linked `s,w,k` matrix.

47. A. J. van der Poorten, *Generalised simultaneous approximation of
    functions*, Journal of the Australian Mathematical Society, Series A 51
    (1991), 50-61. DOI: 10.1017/S1446788700033292.

    Imported result and boundary: a generic matrix of formal series has
    infinite normality zig-zags with all degree components tending to
    infinity, and the construction is motivated by multivariable prescribed
    vanishing.  The paper also warns that natural linked specializations may
    be degenerate; genericity and quadratic slope for the present boundary
    matrix remain to be proved.
48. David Eisenbud and Irena Peeva, *Matrix factorizations for complete
    intersections and minimal free resolutions*, arXiv:1306.2615 (2013).

    Imported framework and boundary: matrix factorizations govern the
    eventual periodic structure of resolutions over hypersurfaces and their
    extensions to complete intersections.  Note 56 uses this only as the
    structural model for the proposed two-periodic cone resolution; the
    actual boundary-annihilator matrices and their exactness remain to be
    constructed.

49. Yi-Jun Yao, *Rankin--Cohen Deformations and Representation Theory*,
    arXiv:0708.1528 (2007).

    Imported framework and boundary: Rankin--Cohen brackets admit an
    `SL_2(R)` representation-theoretic interpretation. Note 61 uses this
    as the natural global model for the binary-form weight strings of note
    59; no published bracket theorem is asserted to coincide automatically
    with the present truncated boundary differential.

50. Ben Kane, *Faber polynomials and Poincare series*,
    arXiv:1010.2176 (2010).

    Imported framework and boundary: weakly holomorphic modular forms have
    canonical bases controlled by their cusp principal parts and Faber
    polynomials. The explicit holomorphic lift in note 61 is proved there
    directly from `Delta^v E_4^(3(B-v))`; Kane's work supplies the broader
    modular-cusp context, not the required boundary chain map.

51. Kurt Mahler, *Perfect systems*, Compositio Mathematica 19 (1968),
    95-166. Stable text: https://www.numdam.org/item/CM_1968__19_2_95_0/

    Imported result and boundary: distinct exponential functions form the
    model perfect system; Mahler constructs reciprocal type-I/type-II
    transfer matrices and proves coprimality of their polynomial tuples.
    Note 80 uses this as the one-variable model for terminal base-point
    freeness. The paper does not perform the cone-chart lattice intersection
    or the finite rectangle truncation required here.

52. Marco Manetti and Giulia Ricciardi, *Universal Lie Formulas for Higher
    Antibrackets*, SIGMA 12 (2016), 053. DOI: 10.3842/SIGMA.2016.053.

    Imported definition and formula: the Koszul numbers `K_n` are the
    coefficients of the iterative logarithm of `exp(t)-1`.  Note 89
    identifies this same iterative logarithm as the transition generator
    between the two cone spectral gauges.  The cited paper does not prove
    the required finite Veronese--Koszul homology calculation.

53. Albert Edrei, *On the generating function of a doubly infinite,
    totally positive sequence*, Transactions of the American Mathematical
    Society 74 (1953), 367-383. DOI: 10.2307/1990808.

    Imported result and boundary: Laurent generating functions containing
    `exp(alpha z+beta/z)` with nonnegative parameters generate two-sided
    totally nonnegative Toeplitz kernels. Note 97 applies this to the
    random-walk core of the exact coefficient matrix. The theorem does not
    by itself control the confluent Taylor coefficient after restriction to
    the lower-jet kernel.

54. Victor Buchstaber and Alexey Glutsyuk, *Total positivity,
    Grassmannian and modified Bessel functions*, Contemporary Mathematics
    733 (2019), 97-107; arXiv:1708.02154.

    Imported result and boundary: matrices of modified Bessel values
    `(I_(n_j)(x_i))`, for increasing positive arguments and increasing
    nonnegative integer indices, have positive maximal minors. Note 97 uses
    this as the strict oscillation model for the angular heat kernel. The
    terminal matrix also has zero arguments, holding-step confluence, and a
    finite-source Schur complement, which still require a separate network
    factorization.

55. Nicolae Crainic, *UR Birkhoff interpolation with rectangular sets of
    derivatives*, Commentationes Mathematicae Universitatis Carolinae 45
    (2004), no. 4, 583-590.

    Imported result and boundary: for a rectangular node set and a
    rectangular uniform derivative set, regularity forces a complete
    rectangular monomial space and reduces to the induced univariate
    interpolation schemes. Note 101 identifies the transformed source with
    this Hermite data module. The paper does not identify the shared radial
    and angular row filtration with the required monomial rectangle; that is
    the new row-comparison target.

56. NIST Digital Library of Mathematical Functions, Section 18.22,
    *Hahn Class: Recurrence Relations and Differences*, especially
    equations 18.22.1--18.22.3. Stable URL: https://dlmf.nist.gov/18.22

    Imported results: the three-term recurrence, node difference equation,
    and finite-difference identities for Hahn polynomials.  Specializing to
    `alpha=beta=0`, translating the nodes to `{-L,...,L}`, and taking the
    monic normalization gives the positive centered Jacobi coefficients in
    note 106 and the quadratic bispectrum in note 109.  Note 110 derives the
    needed finite Laplace factor by summation by parts from the corresponding
    Rodrigues formula.  These classical identities do not prove the new
    filtered Casimir lift or the shared-order terminal determinant.

57. Marius Crainic and Nicolae Crainic, *Birkhoff Interpolation with
    Rectangular Sets of Nodes*, arXiv:math/0302192 (2003).
    Stable URL: https://arxiv.org/abs/math/0302192

    Imported theorem and boundary: for a rectangular Cartesian node set
    and a lower derivative set `A`, regularity holds exactly on the
    rectangular lower-set blow-up `A^(p,q)`.  The paper also exhibits
    fixed-node schemes satisfying natural counting conditions but failing
    regularity.  Note 171 explains why the terminal radial/angular lower
    set is not yet the required blow-up before the A3 comparison.

58. M. Crajnic and N. Crajnic, *Polya Conditions for Multivariate Birkhoff
    Interpolation: From General to Rectangular Sets of Nodes*, Acta
    Mathematica Universitatis Comenianae 79 (2010), 9-18.
    Stable text: https://emis.de/ft/28321

    Imported result and boundary: multivariate Polya inequalities are
    necessary lower-set counts, characterize the stated generic/almost
    regular setup, and admit strengthened forms for rectangular nodes.
    They do not by themselves prove regularity at the special consecutive
    integer nodes of the terminal Appell matrix.

59. A. I. Kechriniotis, K. K. Delibasis, I. P. Oikonomou, and G. N.
    Tsigaridas, *Classical multivariate Hermite coordinate interpolation on
    n-dimensional grids*, arXiv:2301.01833 (2023).
    Stable URL: https://arxiv.org/abs/2301.01833

    Imported result and boundary: full coordinatewise Hermite data on a
    Cartesian grid have the tensor interpolation ideal generated by the
    one-coordinate node polynomials.  The terminal scheme is instead a
    total-radial-order lacunary truncation after angular projection, so the
    tensor theorem applies to its complete blocks but not to the quota
    boundary.

60. Richard Pink and Damian Roessler, *On psi-invariant subvarieties of
    semiabelian varieties and the Manin--Mumford conjecture*, Journal of
    Algebraic Geometry 13 (2004), 771-798.
    DOI: 10.1090/S1056-3911-04-00368-6.

    Context and boundary: invariant subvarieties of a semiabelian variety
    under a finite isogeny are built from invariant semiabelian pieces and,
    in characteristic zero under the relevant hypotheses, translates of
    semiabelian subvarieties.  Note 178 proves the torus projection needed
    here directly by the degree/stabilizer formula because the ambient
    exponential group also contains an additive factor and is not itself
    semiabelian.

61. Andrei Gabrielov, *Multiplicity of a zero of an analytic function on
    a trajectory of a vector field*, arXiv:math/9702229 (1997).
    Stable URL: https://arxiv.org/abs/math/9702229

    Imported result and boundary: trajectory multiplicity is expressed by
    Euler characteristics of Milnor fibres of successive Lie derivatives,
    yielding a polynomial degree bound with singly exponential dependence
    on ambient dimension. It is a pointwise trajectory theorem and does not
    preserve the relative support or anchor functional of note 184. Note
    545 uses it only to delimit effective upper bounds from a
    multiplicity-one theorem.

62. Gal Binyamini, *Multiplicity estimates: a Morse-theoretic approach*,
    Duke Mathematical Journal 165 (2016), no. 1.
    DOI: 10.1215/00127094-3165220.
    Preprint: https://arxiv.org/abs/1406.1858

    Imported result and boundary: polar cycles give essentially sharp
    degree-order multiplicity estimates at one or several points. The
    several-point estimate still concerns restrictions to trajectories,
    rather than coherent vanishing on all of `[k]W`.

63. Gal Binyamini, *Multiplicity estimates, analytic cycles and Newton
    polytopes*, arXiv:1407.1183 (2014).
    Stable URL: https://arxiv.org/abs/1407.1183

    Imported result and boundary: the multiplicity forest terminates on
    invariant varieties and admits toric/Newton-polytope degree bounds
    under the D-property. Note 185 uses its cycle recursion as a candidate
    for geometrizing terminal spectral classes, while recording that the
    permitted invariant terminal support can be the identity-containing
    radial envelope of dimension at least `m+1`.

64. Michel Waldschmidt, *Independance algebrique des valeurs de la
    fonction exponentielle*, Bulletin de la Societe Mathematique de France
    99 (1971), 285-304. DOI: 10.24033/bsmf.1722.

    Imported result and boundary: auxiliary-function criteria prove several
    algebraic-independence statements for exponential values. They require
    quantitative nonvanishing families and do not by themselves settle the
    one-parameter specialization (3.1) of note 187.

65. Guy Diaz, *Generalisation d'un resultat de W. D. Brownawell-M.
    Waldschmidt*, Bulletin de la Societe Mathematique de France 117 (1989),
    no. 3, 267-283. DOI: 10.24033/bsmf.2121.

    Imported result and boundary: for structured algebraic power directions
    and an algebraic exponential base, the method proves roughly half of the
    expected algebraic independence. It does not give full independence or
    cover arbitrary algebraic direction vectors.

66. Alexander R. Miller and Dennis Stanton, *Orthogonal polynomials and
    Smith normal form* (2017 preprint).
    Stable PDF: https://www-users.cse.umn.edu/~stant001/PAPERS/StantonMillerFinal.pdf

    Imported result: the moment Hankel matrix of an arbitrary monic
    three-term recurrence has special Smith form
    `diag(1,lambda_1,lambda_1lambda_2,...)`; the same holds for Gram matrices
    in arbitrary monic polynomial bases. Note 193 uses this to close the
    maximum-slope bound for the abstract Jacobi model. It does not provide
    the integral conormal-to-Jacobi identification for the actual terminal
    radial quotient.

67. Gregorio Baldi, Gal Binyamini, and David Urbanik, *Algebraic Hodge
    generic points are dense*, arXiv:2606.08882v3 (2026).
    Stable URL: https://arxiv.org/abs/2606.08882

    Imported result and boundary: for a geometric variation over a number
    field, algebraic Hodge-generic points are analytically dense; for every
    fixed degree, bounded-degree exceptional period relations are absent on
    an analytically dense set, and under large monodromy this gives the
    Grothendieck period conjecture up to that degree. The proof amplifies
    relations on `n^2+2` shifted factors and closes the resulting codimension
    surplus using the Bombieri--Andre height theorem for G-functions. It does
    not produce a single fibre valid in all degrees and says nothing for a
    constant family.

68. Ben Bakker and Jacob Tsimerman, *Functional Transcendence of Periods
    and the Geometric Andre--Grothendieck Period Conjecture*, Forum of
    Mathematics, Sigma 13 (2025), e87; arXiv:2208.05182v2.
    Stable URL: https://arxiv.org/abs/2208.05182

    Imported result and boundary: an Ax--Schanuel theorem for the flat leaf
    in a period torsor implies the geometric/function-field Andre--
    Grothendieck period conjecture. The authors explicitly show that the
    numerical Andre--Grothendieck conjecture contains classical Schanuel via
    relative cohomology of `(G_m,{1,alpha_1,...,alpha_n})`. Their theorem is
    functional and does not prove the corresponding prescribed numerical
    specialization.

69. Elena Guardo and Adam Van Tuyl, *Powers of complete intersections:
    graded Betti numbers and applications*, Illinois Journal of Mathematics
    49 (2005), no. 1, 253-279; arXiv:math/0409090.
    Stable URL: https://arxiv.org/abs/math/0409090

    Imported result and boundary: the paper gives the graded minimal free
    resolution and Hilbert function of every power of a homogeneous
    complete intersection, including fat-point schemes supported on a
    complete intersection. Note 203 uses this as the undeformed fat-grid
    comparison model. The missing-edge Appell module is not isomorphic to
    two such powers: its filtered Hilbert function already differs at the
    first frequency-relation block, so the paper does not itself prove the
    required asymmetric saturation.

70. Yuxin Lin, *Artinian reduction applied to the Largest Intersection
    Problem*, arXiv:2611.01273v1 (2026).
    Stable URL: https://arxiv.org/abs/2611.01273

    Imported result and boundary: a zero-dimensional intersection problem is
    reduced to the tail of a standard graded Artin algebra; Gorenstein
    quotients, strict Macaulay--Gotzmann growth, and hyperplane recursion give
    sharp tail bounds when the defining ideal contains a regular sequence of
    equal degrees.  Note 213 uses the proof as a model for a residual
    Artin-quotient criterion.  The paper is not about Grothendieck periods and
    does not by itself construct the residual algebra required here.

71. Tian Dong, Xiaoying Wang, Shugong Zhang, and Peng Li, *Bivariate
    Quasi-Tower Sets and Their Associated Lagrange Interpolation Bases*,
    arXiv:1003.2493v2 (2010).
    Stable URL: https://arxiv.org/abs/1003.2493

    Imported result and boundary: the paper constructs degree-reducing
    monomial and Newton bases for quasi-tower point sets and obtains their
    reduced Groebner bases.  Note 216 checks the defining strict-layer-size
    condition and shows that the proper checkerboards are not quasi-towers;
    consequently this result is an interpolation model, not a proof of the
    required checkerboard Rees comparison.

72. Gal Binyamini and Yuval Salant, *Sharp zero estimates for trajectories
    of polynomial vector fields*, arXiv:2609.24148 (2026).
    Stable URL: https://arxiv.org/abs/2609.24148

    Imported result and boundary: under a global arithmetic D-property the
    paper proves essentially optimal number-field height/order estimates,
    global zero counts, and lower bounds away from controlled exceptional
    discs.  Note 230 verifies that a single dense radial orbit closure has
    the strongest local D-property.  The theorem controls scalar trajectory
    zeros, not the Smith/Arakelov slope of the saturated terminal determinant
    required in note 229.

73. Luis Angel Gonzalez-Serrano and Egor Maximenko, *Bialternant formula
    for Schur polynomials with repeating variables*, arXiv:2312.15680
    (2023; revised 2025).
    Stable URL: https://arxiv.org/abs/2312.15680

    Imported result and boundary: generalized confluent Vandermonde
    determinants factor as the ordinary confluent determinant times a Schur
    polynomial evaluated on the repeated-node multiset.  Note 232 applies
    this to identify the residual factor of every partial terminal minor.
    The formula does not bound cancellations among the Plucker-weighted
    Schur factors of an arbitrary terminal subspace.

74. Frank Calegari, Vesselin Dimitrov, and Yunqing Tang, *The linear
    independence of 1, zeta(2), and L(2,chi_{-3})*,
    arXiv:2408.15403 (2024).
    Stable URL: https://arxiv.org/abs/2408.15403

    Imported result: Section 3.2 records Hermite's exact construction for
    arbitrary degree vectors and the resulting perfectness inequality for
    systems of pairwise distinct exponential functions.  Note 233 applies
    this to the fixed-direction radial coefficient space.  The result is
    over a fixed frequency field and does not bound the degree of the
    approximants as functions of varying frequency parameters.

75. Johan Rosenkilde Nielsen and Arne Storjohann, *Algorithms for
    Simultaneous Pade Approximations*, arXiv:1602.00836 (2016).
    Stable URL: https://arxiv.org/abs/1602.00836

    Imported result and boundary: minimal approximant bases give reduced
    bases for all solutions with prescribed degree constraints over a
    univariate power-series coefficient field.  The algorithms do not give
    the multivariate arithmetic Forney-index profile over the direction
    cone required in note 233.

76. Huayi Chen, *Majorations explicites de fonctions de Hilbert-Samuel
    geometrique et arithmetique*, arXiv:1401.7632 (2014).
    Stable URL: https://arxiv.org/abs/1401.7632

    Imported result and boundary: the paper gives explicit upper bounds for
    geometric and arithmetic Hilbert--Samuel functions by real filtrations.
    These estimates support fixed-model section-height control, but do not
    select the particular first-survival quotient or bound its projective
    height from total determinant data alone; notes 248--249 isolate the
    additional bounded-pivot requirement.

77. Eric Gaudron and Gael Remond, *Minima, pentes et algebre tensorielle*,
    arXiv:1109.2812 (2011).
    Stable URL: https://arxiv.org/abs/1109.2812

    Imported result and boundary: adelic successive minima are compared with
    slopes, and maximal slopes of tensor, exterior, and symmetric powers are
    bounded. These are general ambient-bundle inequalities; they do not
    manufacture a bounded representative of the distinguished opposite
    pivot in the varying Rees complex of note 249.

78. Huayi Chen, *Maximal slope of tensor product of Hermitian vector
    bundles*, arXiv:0706.0690v2 (2008).
    Stable URL: https://arxiv.org/abs/0706.0690

    Imported result and boundary: maximal slopes of tensor products are
    controlled using invariant theory and arithmetic geometry. The theorem
    bounds a specified tensor construction, whereas the present obstruction
    is the height of a quotient selected by a growing filtered row image;
    local self-duality alone does not put that quotient in a bounded tensor
    subconstruction.

79. OpenAI, *The irrationality exponent of pi is 2*, preprint dated
    September 24, 2026.
    Stable URL: https://github.com/openai/math/tree/main/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026

    Imported mechanism and boundary: a separated-weight interpolation
    theorem supplies a nonzero full-row minor; exact row translation and
    repeated Taylor-degree collisions give a quadratic determinant saving.
    Note 254 adapts the collision lemma abstractly. The paper treats finite
    logarithmic centers with rational approximations, not a
    positive-dimensional Schanuel counterexample locus, so its interpolation
    theorem does not directly prove the differential-jet rank needed here.

80. Ryu Sasaki, *Multivariate Hahn polynomials and difference equations*,
    arXiv:2305.09170 (2023).
    Stable URL: https://arxiv.org/abs/2305.09170

    Imported mechanism and boundary: explicit multivariate Hahn systems are
    common eigenvectors of commuting second-order difference operators, with
    Krawtchouk systems obtained by limits. They motivate the block-Jacobi
    formulation in note 253 but do not give an integral Smith or Forney-index
    theorem for an arbitrary output module.

81. Marius Crainic and Nicolae Crainic, *Birkhoff Interpolation with
    Rectangular Sets of Nodes*, arXiv:math/0302192 (2003).
    Stable URL: https://arxiv.org/abs/math/0302192

    Imported mechanism and boundary: the paper develops regularity criteria,
    lower-set blowups, and Polya-type restrictions for rectangular-node
    Birkhoff interpolation. It explicitly leaves broad regularity questions
    open. The oblique one-direction Hermite problem in notes 256--257 is not
    supplied as a black-box theorem.

82. Aristides I. Kechriniotis, Konstantinos K. Delibasis, Iro P.
    Oikonomou, and Georgios N. Tsigaridas, *Classical multivariate Hermite
    coordinate interpolation on n-dimensional grids*, arXiv:2301.01833
    (2023).
    Stable URL: https://arxiv.org/abs/2301.01833

    Imported mechanism and boundary: coordinate Hermite interpolation on a
    rectilinear grid has explicit unique interpolants and grid ideals. The
    required matrix uses a single oblique derivative after a general frame
    change and a strict presaturation rectangle, so coordinate interpolation
    alone does not settle Target 2.1 of note 257.

83. Stephane Fischler and Tanguy Rivoal, *Zeros of E-functions and of
    exponential polynomials defined over Qbar*, Rendiconti del Circolo
    Matematico di Palermo (2026), arXiv:2503.20345.
    Stable URL: https://arxiv.org/abs/2503.20345

    Imported mechanism and boundary: Ritt--MacColl factorization gives gcds
    for algebraic exponential polynomials, and Theorems 1.7 and 4.1 show,
    conditional on Schanuel, that one common nonzero zero already forces a
    common exponential factor. Note 293 proves that the constant-coefficient
    case is exactly the `m-1` one-column lower bound needed to exclude the
    final toric cylinder. The one-zero theorem is not unconditional.

84. Annette Huber and Gisbert Wustholz, *Transcendence and Linear Relations
    of 1-Periods*, Cambridge Tracts in Mathematics 227 (2022), preprint
    arXiv:1805.10104.
    Stable URL: https://arxiv.org/abs/1805.10104

    Imported mechanism and boundary: all algebraic-coefficient linear
    relations between periods of 1-motives over Qbar are motivic. This proves
    the desired logarithm-column fullness for algebraic torus endpoints, but
    the cylinder endpoint is transcendental over Qbar; see note 290.

85. Benjamin Bakker and Jacob Tsimerman, *Functional Transcendence of
    Periods and the Geometric Andre--Grothendieck Period Conjecture*, Forum
    of Mathematics, Sigma 13 (2025), e97, arXiv:2208.05182v2.
    Stable URL: https://arxiv.org/abs/2208.05182

    Imported mechanism and boundary: Theorems 1.3 and 4.25 prove the period
    inequality over complex function fields using a period-torsor
    Ax--Schanuel theorem. It controls varying meromorphic periods, not the
    isolated relation at a selected numerical generic embedding; see note
    289.

86. Heinrich Massold, *Transcendence degrees of fields generated by
    exponentials of products*, arXiv:2506.01123 (2025).
    Stable URL: https://arxiv.org/abs/2506.01123

    Imported mechanism and boundary: Philippon criteria and unlikely
    intersections give lower bounds for matrices `exp(theta_i kappa_j)`
    when both parameter directions are sufficiently large or Diophantine.
    The cylinder has only one `kappa` column, where these bounds degenerate;
    see note 291.

87. Shawn Krisman, *De Rham--Betti groups of abelian varieties with abelian
    complex multiplication*, Hexagon preprint 2611.01273v1 (2026).
    Stable URL: https://hexagonmath.org/2611.01273v1

    Imported mechanism and boundary: after adjoining abelian varieties for
    all CM types of one abelian CM field, the rational Mumford--Tate character
    module is `Q + Q[G]^-` and is multiplicity-free.  Every odd simple
    constituent contains a `{0,+/-1}` difference of two CM-type weights, so
    full faithfulness in degree `(1,1)` excludes any extra rational
    de Rham--Betti character.  The theorem requires rational coefficients;
    the corresponding `Qbar`-coefficient statement remains open even for
    two non-isogenous CM elliptic curves.  Its period consequence requires
    the relation for the complete Galois orbit; one monomial relation alone
    is still open.  The record is a first, primarily AI-generated preprint
    and has not been independently verified.  See notes 282 and 311.

88. Eric Gaudron, *Minorations simultanees de formes lineaires de
    logarithmes de nombres algebriques*, Bulletin de la Societe Mathematique
    de France 142 (2014), 1--62; arXiv:1004.3652.
    Stable URL: https://arxiv.org/abs/1004.3652

    Imported mechanism and boundary: Theorem 2.1 gives a simultaneous lower
    bound in terms of the minimal rational logarithm span `T_u` and the
    transverse dimension `s`.  For three independent logarithms approaching
    one fixed algebraic-coefficient line, `dim T_u=3` and `s=2`, producing
    the height power `3/2`.  Note 296 shows that bounded-degree approximation
    on a fixed counterexample curve supplies only polynomial smallness and
    therefore cannot contradict this ambient estimate.

89. Gregory V. Chudnovsky, *Linear forms in logarithms of rational numbers:
    an ineffective measure with the best possible exponent*,
    arXiv:2611.30820 (2026).
    Stable URL: https://arxiv.org/abs/2611.30820

    Imported mechanism and boundary: a separated-weight interpolation
    determinant at the multiples of one fixed rational torus point, together
    with an all-arity curve inequality and a low-index collision/high-index
    grade dichotomy, gives the optimal coefficient-height exponent
    `n+epsilon`.  Its constant is nonuniform in the fixed bases and its
    rational general-position slope supply has no analogue for one fixed
    algebraic direction and moving algebraic points on the rank-three
    counterexample curve; see note 297.

90. Gregory V. Chudnovsky, *Irrationality exponents of logarithmic numbers:
    Values, quotients, and graded approximation*, arXiv:2610.28079 (2026).
    Stable URL: https://arxiv.org/abs/2610.28079

    Imported mechanism and boundary: number-field norms multiply the leading
    arithmetic determinant cost by the field degree `d`; compatible
    logarithmic identities at `s` embeddings improve the resulting exponents
    by the ratio `d/s`.  Bounded degree alone is not an error term.  In the
    counterexample-curve specialization only one selected analytic sheet is
    small, so conjugate matching is unavailable; see note 298.

91. Michel Brion and Shrawan Kumar, *Frobenius Splitting Methods in
    Geometry and Representation Theory*, Progress in Mathematics 231,
    Birkhauser (2005), Appendix A.3.
    Stable URL: https://mathweb.tifr.res.in/sites/default/files/publications/ln/tifr84.pdf

    Imported identity: on a smooth variety in characteristic `p`, the
    Cartier operator is `1/p`-linear and satisfies
    `C(df)=0`, `C(dlog f)=dlog f`, and compatibility with wedge products.
    Applied to algebraic-coefficient logarithmic forms, it twists the
    coefficients by inverse Frobenius but creates no positive local
    valuation; see note 303. Note 549 applies the exact-form identity to
    obtain `C(dlog y_i-dx_i)=dlog y_i`, which generally changes rather than
    amplifies the circuit minor.

92. Simon Felten, Matej Filip, and Helge Ruddat, *Smoothing toroidal
    crossing spaces*, Forum of Mathematics, Pi 9 (2021), e7;
    arXiv:1908.11235, with its formulation of Kato's logarithmic Cartier
    isomorphism (Theorem 10.1 in the cited preprint version).
    Stable URL: https://openscience.ub.uni-mainz.de/server/api/core/bitstreams/fb3795da-96a0-4c86-8c77-b598a6383925/content

    Imported identity: the logarithmic Cartier isomorphism is compatible
    with wedge products and sends logarithmic monoid differentials to their
    Frobenius-twisted counterparts.  This supplies the coordinate-free log
    version of the calculation in note 303.

93. Lars Hesselholt and Ib Madsen, *On the de Rham--Witt complex in mixed
    characteristic*, Annales scientifiques de l'Ecole Normale Superieure
    37 (2004), 1--43.
    Stable URL: https://math.mit.edu/~larsh/papers/013/final.pdf

    Imported identities: `FV=p`, `FdV=d`, and the Teichmuller formula
    `F(d[u])=[u]^(p-1)d[u]`.  In particular `F(dlog[u])=dlog[u]`; apparent
    positive valuation from crystalline pullback or Verschiebung is a Tate
    factor or comparison-lattice rescaling, as audited in note 304. Note 549
    applies this degree by degree to show that the factor `p^(Nd)` on a
    `d`-fold cofactor wedge is entirely the unnormalized comparison factor.

94. Lars Hesselholt and Ib Madsen, *The de Rham--Witt complex and p-adic
    vanishing cycles*, Journal of the American Mathematical Society 19
    (2006), 1--36; arXiv:math/0312497.
    Stable URL: https://arxiv.org/abs/math/0312497

    Imported identity: in the logarithmic Witt complex,
    `F(dlog_n lambda(a))=dlog_(n-1) lambda(a)`.  The Frobenius-fixed
    logarithmic part is therefore intrinsic at every Witt level; see note
    304.

95. Paola D'Aquino and Sebastian Eterovic, *Revisiting the conjectures of
    Shapiro and Schanuel*, arXiv:2611.11404 (2026).
    Stable URL: https://arxiv.org/abs/2611.11404

    Imported result and boundary: assuming Schanuel, infinitely many common
    zeros of two polynomial-coefficient exponential polynomials are the
    zero set of another exponential polynomial.  Multiplicative
    Zilber--Pink supplies uniformity and the Skolem--Mahler--Lech step only
    after the numerical Schanuel input; integer multiples of the isolated
    cylinder zero remain finite.  See note 308.

96. Yves Andre, *G-functions and Geometry*, Aspects of Mathematics E13,
    Vieweg (1989), together with the Chudnovsky--Katz structure theorem for
    G-operators.

    Imported result: minimal operators of G-functions are Fuchsian with
    rational local exponents and hence quasi-unipotent local monodromy.
    The algebraic-irrational power connections arising from the Schanuel
    translation deformation violate this necessary condition; see note 309.

97. Jonathan Pila and Jacob Tsimerman, *Ax--Schanuel and the rank one
    Riemann--Hilbert correspondence*, arXiv:2610.09714 (2026).
    Stable URL: https://arxiv.org/abs/2610.09714

    Imported boundary: the rank-one Riemann--Hilbert theorem is a functional
    Ax--Lindemann/Ax--Schanuel statement for algebraic families of
    connections.  A split constant exponential system has no Stokes
    coupling and supplies no arithmetic specialization theorem for one
    selected transcendental zero; see note 312.

98. Gal Binyamini, Avner Kiro, Gady Kozma, and Jonathan Pila, *Counting
    Bessel zeros and applications*, arXiv:2610.28477 (2026).
    Stable URL: https://arxiv.org/abs/2610.28477

    Imported mechanism and boundary: nontrivial Bessel differential
    geometry, o-minimal counting, and an infinite indexed zero set yield a
    weak Manin--Mumford sparsity theorem.  The method counts distinct
    special points and does not exclude one isolated zero of a split
    constant-coefficient exponential polynomial; see note 312.

99. Tobias Kreutz, Mingmin Shen, and Charles Vial, *De Rham--Betti classes
    with coefficients*, preprint (2023), especially Theorem 4.7.
    Stable URL: https://www.math.uni-bielefeld.de/~vial/dRBclasses.pdf

    Imported result: every de Rham--Betti group and period torsor is
    connected.  For a de Rham--Betti subgroup of a torus this makes the
    lattice of trivial characters saturated, closing the finite-character
    ambiguity in the CM relation-lattice argument audited in note 323.

100. Philipp Habegger and Jonathan Pila, *O-minimality and certain
     atypical intersections*, Annales scientifiques de l'Ecole Normale
     Superieure 49 (2016), 813--858.
     Stable URL: https://www.numdam.org/articles/10.24033/asens.2296/

     Imported boundary: algebraic-point/block counting is uniform in the
     height after the algebraic degree is fixed.  The reciprocal Kummer
     family has uniformly bounded height but degree growing with the point
     count, and only one conjugate logarithmic sheet remains in the fixed
     product locus; see note 324.

101. Makoto Kawashima, *Linear independence of periods related to
     polylogarithms*, arXiv:2605.17756v1 (2026), especially Theorem 2.2,
     Corollary 2.3, Proposition 6.1, and Sections 8--9.
     Stable URL: https://arxiv.org/abs/2605.17756

     Imported result and boundary: a Rodrigues-ideal construction gives a
     nonzero simultaneous Pade determinant and a sufficient height
     criterion for linear independence of products of polylogarithms at
     distinct algebraic points.  At `(alpha_1,alpha_2,beta)=(3,4,6)` and
     weight two, the exact criterion is
     `-33 log 2-6 log 3-18<0`, so it does not establish the irrationality
     of `(log 2)(log 3)`; see note 327.

102. Frank Calegari, Vesselin Dimitrov, and Yunqing Tang, *The linear
     independence of 1, zeta(2), and L(2, chi_{-3})*, arXiv:2408.15403,
     especially Section 14.
     Stable URL: https://arxiv.org/abs/2408.15403

     Imported result and construction: products
     `log(1+1/m) log(1+1/n)` are irrational, and together with the two
     logarithms and 1 linearly independent over `Q`, when the two integer
     parameters are sufficiently close.  The underlying Hadamard product
     family contains `(log 2)(log 3)/4` exactly at Legendre parameters
     `(a,b)=(3,2)`, but the published theorem does not cover this endpoint;
     note 329 audits its parity, singularity-separation, and holonomy losses.

## Status boundary

The cited papers do not prove the numerical Schanuel conjecture. Pila's
Proposition 3.8 is especially important for scope: replacing affine rational
translates in ordinary Ax-Schanuel by homogeneous rational subspaces over
`Qbar` is not a routine strengthening; it is equivalent to Schanuel itself.
# Additional period-torsor sources

- Annette Huber and Gisbert Wustholz, *Transcendence and linear relations
  of 1-periods*, arXiv:1805.10104.  Used only for its stated scope:
  classification of algebraic-coefficient linear relations among
  1-periods, not polynomial genericity of the period point.
- Shawn Krisman, *De Rham--Betti groups of abelian varieties with
  abelian complex multiplication*, hexagon:2611.01273v1.  Used for the
  rational de Rham--Betti/Mumford--Tate equality and for its explicit
  period reformulation requiring all Galois translates of a CM-period
  monomial relation.
- Ziyang Gao, *Mixed Ax--Schanuel for the universal abelian varieties and
  some applications*, arXiv:1806.01408.  Imported scope: functional
  Ax--Schanuel for universal abelian varieties and mixed Shimura varieties
  of Kuga type.
- Ziyang Gao, *Enlarged mixed Shimura varieties, bi-algebraic system and
  some Ax type transcendental results*, arXiv:1607.07843.  Imported scope:
  enlarged mixed Shimura varieties and Ax--Schanuel for the unipotent
  part; no numerical specialization statement is imported.
- Francois Brunault, *Regulators of Siegel units and applications*,
  arXiv:1504.08127.  Imported structure: the regulator of two Siegel units
  is alternating and admits an expression through L-values of products of
  weight-one Eisenstein series.
- *P-adic Period Conjectures for 1-motives: Integration and Linear
  Relations*, arXiv:2507.15020.  Imported scope: its depth-two theorems
  classify linear relations among selected p-adic 1-motive period entries;
  depth is an exact-sequence filtration, not polynomial degree.
- Ishai Dan-Cohen, *On Andre periods of mixed Tate motives*,
  arXiv:2502.17404.  Imported scope: comparison of formal p-adic
  mixed-Tate period maps and the fact that the classical mixed-Tate p-adic
  map kills the pure Tate period.
- Go Yamashita, *Bounds for the dimensions of p-adic multiple L-value
  spaces*, Documenta Mathematica, Extra Volume Suslin (2010), 687--723,
  especially Proposition 4.11.
  Stable URL: https://ems.press/content/book-chapter-files/27510

  Imported formula: the syntomic regulator sends a unit `z` to
  `-(1-p^{-1}) log_p(z)` and sends a cyclotomic polylogarithm class of
  weight `n>=2` to
  `-N^(n-1)(1-p^{-n}) Li_n^a(zeta)` in Yamashita's normalization.
- Annette Huber and Jorg Wildeshaus, *Classical Motivic Polylogarithm
  According to Beilinson and Deligne*, Documenta Mathematica 3 (1998),
  27--133, with the published correction on pages 297--299.
  Stable URL: https://ems.press/journals/dm/articles/14271120

  Imported scope: construction of the classical polylogarithm in motivic
  cohomology and compatibility with Deligne and ell-adic regulators.  The
  correction does not affect the negative Tate weights used here.
- Richard M. Hain, *Classical Polylogarithms*, arXiv:alg-geom/9202022;
  published in *Motives* (Seattle, 1991), Proceedings of Symposia in Pure
  Mathematics 55, Part 2 (1994), 3--42.
  Stable URL: https://arxiv.org/abs/alg-geom/9202022

  Imported framework and boundary: logarithm and polylogarithm local systems
  are unipotent variations of mixed Hodge-Tate structure, with successive
  Tate weight quotients and iterated-integral period coordinates. Note 589
  uses this standard framework only to identify the Kummer/Heisenberg object
  as depth-two mixed-Tate data; its displayed rank-four connection and the
  failure of the first filtered quotient are computed directly on the curve.
- Charles Weibel, *Algebraic K-Theory of Rings of Integers in Local and
  Global Fields*, in the Handbook of K-Theory (2005), especially the
  Borel--Quillen rank theorem and localization discussion.
  Stable URL: https://sites.math.rutgers.edu/~weibel/archive/papers-dir/RognesWeibel.pdf

  Imported result: after rationalization, localization at finitely many
  primes does not change higher odd K-ranks; for `Q`, Borel's theorem gives
  rank one in degrees `1 mod 4` above `K_1` and rank zero in degrees
  `3 mod 4`.  Together with the `S`-unit theorem this yields the profile
  `2,0,1,0,...` for `MT(Z[1/6])` Ext-one groups.
- Lean FRO and Mathlib Initiative, *Lean verification of the Riemann
  Hypothesis*, joint statement, 21 November 2026.
  Stable URL: https://leanprover-community.github.io/blog/posts/riemann-hypothesis/

  Imported status only: the released Lean theorem is exactly Mathlib's RH
  statement and has been accepted by Lean's kernel and multiple independent
  proof checkers.
- Michael Rubinstein, *Alpoge/Claude proof of the Generalized Riemann
  Hypothesis*, verification and exposition page, updated November 2026.
  Stable URL: https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/

  Imported status and scope: the original and compact developments prove RH
  and GRH for Dirichlet L-functions and pass independent kernel checks; the
  classical explanatory papers remain works in progress and explicitly do
  not yet prove every formal input on paper.
- Axiom Math, *The extended Riemann hypothesis for totally real fields*,
  Lean 4 repository and Hexagon manuscript 2611.01389v1 (2026).
  Stable URLs: https://github.com/AxiomMath/erh-totally-real and
  https://hexagonmath.org/pdf/2611.01389v1

  Imported scope and architecture: conditional nonvanishing for totally
  real Dedekind zeta functions, norm twists, uniform-sign ray-class
  characters, and CM fields.  The Lean development explicitly imports the
  averaged Colmez theorem and two Brumer--Stark results as axioms.  Its
  determinant proof supplies the finite-divisibility/archimedean-slope/main-
  term-cancellation pattern used in Notes 361 and 365.
- Jan Nekovar and Wieslawa Niziol, *Syntomic cohomology and regulators for
  varieties over p-adic fields*, Algebra & Number Theory 10 (2016),
  1695--1790.
  Stable URL: https://arxiv.org/abs/1309.7620

  Imported scope: syntomic cohomology is a filtered-Frobenius theory with
  functorial period morphisms and products.  Note 366 uses the explicit
  pointwise filtered-`phi` extension presentation from Yamashita, not a
  stronger cross-realization injectivity claim.
- Kenichi Bannai and Guido Kings, *p-adic elliptic polylogarithm,
  p-adic Eisenstein series and Katz measure*, American Journal of
  Mathematics 132 (2010), 1609--1654.
  Stable URL: https://arxiv.org/abs/0707.3747

  Imported scope: the syntomic elliptic polylogarithm and its torsion
  specializations provide Eisenstein classes in symmetric powers of the
  elliptic Gauss--Manin local system.  Note 370 does not dispute these
  distribution structures; it proves that the exact two endpoints needed
  for the logarithm product are not joined by an isogeny correspondence.
  Note 548 uses the base typing: these objects live on the elliptic modular
  base and pull back functorially along a supplied morphism or correspondence;
  the theory does not canonically attach them to an unrelated defect-one
  circuit.
- Guido Kings, *Eisenstein classes, elliptic Soule elements and the
  l-adic elliptic polylogarithm*, in *The Bloch--Kato Conjecture for the
  Riemann Zeta Function* (2015), arXiv:1304.7161.
  Stable URL: https://arxiv.org/abs/1304.7161

  Imported scope: integral elliptic-polylogarithm classes have isogeny and
  norm compatibility.  These compatibilities act along Hecke/isogeny
  correspondences and therefore do not directly connect the nonisogenous
  endpoint fibres computed in Note 370.
- Barry Mazur and Andrew Wiles, *Class fields of abelian extensions of
  Q*, Inventiones Mathematicae 76 (1984), especially Section 7 on the
  action of Hecke correspondences on cusps.
  Stable URL: https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0076/LOG_0020.pdf

  Imported formula: away from the level, the standard cusp is multiplied
  by `p+<p>` under `T_p`.  At level two the diamond operator is trivial;
  together with the commuting transitive `S_3` deck action this yields the
  scalar `p+1` action on all three cusps used in Note 372.
- Kenneth A. Ribet and William A. Stein, *Lectures on Modular Forms and
  Hecke Operators* (2017), especially the q-expansion principle and Sturm
  bound discussion.
  Stable URL: https://wstein.org/books/ribet-stein/main.pdf

  Imported result: two integral modular forms of the same weight and level
  which agree modulo an integer through the Sturm bound agree coefficient-
  wise modulo that integer.  Note 373 applies this at weight 6 and level 4,
  where the bound is 3.
- Matthew Ando, Michael J. Hopkins, and Charles Rezk,
  *Multiplicative orientations of KO-theory and of the spectrum of
  topological modular forms*, Section 10, especially Proposition 10.10.
  Stable URL: https://rezk.web.illinois.edu/koandtmf.pdf

  Imported result: for every prime \(p\) and p-adic unit \(c\), there is a
  modular-form-valued measure on
  \(\mathbb Z_p^\times/\{\mathord\pm1\}\) whose even moments are
  \((1-c^k)G_k^*\), where
  \(G_k^*(q)=G_k(q)-p^{k-1}G_k(q^p)\).  Note 425 uses \(c=2\) to prove that
  the globally Euler-restored p-depleted Eisenstein family satisfies
  generalized Kummer congruences on every Teichmuller branch.
- Bruce Ferrero and Lawrence C. Washington, *The Iwasawa invariant
  \(\mu_p\) vanishes for abelian number fields*, Annals of Mathematics 109
  (1979), 377--395.
  Stable URL: https://annals.math.princeton.edu/1979/190-2/p05

  Imported scope: the cyclotomic Iwasawa \(\mu\)-invariant vanishes for
  abelian number fields.  Note 427 uses this only to exclude a common
  branch-wide p-power in the regularized p-adic zeta function; it explicitly
  does not infer a uniform bound for individual Bernoulli values or for the
  Iwasawa \(\lambda\)-invariants.
- Jeremy Booher, *The Spirit of Moonshine: Connections between the
  Mathieu Groups and Modular Forms*, Harvard undergraduate thesis (2010),
  Section 4.2 and Table 1.
  Stable URL: https://legacy-www.math.harvard.edu/theses/senior/booher/booher.pdf

  Imported standard fact: `eta(2z)^12` spans the one-dimensional
  weight-6 level-4 cusp space and is therefore a normalized Hecke
  eigenform.  The exact mod-256 congruence in Note 373 is proved directly
  by its q-expansion and Sturm's theorem, not imported from this table.
- Francois Brunault, *Regulators of Siegel units and applications*,
  Journal of Number Theory 163 (2016), 542--569.
  Stable URL: https://arxiv.org/abs/1504.08127

  Imported result: the Beilinson regulator of a pair of Siegel units is
  expressed in terms of special values of products of weight-one
  Eisenstein series. Note 375 uses the alternating regulator form, not any
  converse injectivity statement.
- Francois Brunault and Wadim Zudilin, *Modular regulators and multiple
  Eisenstein values* (revised 2026).
  Stable URL: https://arxiv.org/abs/2303.15554

  Imported result: the `K_2` regulator of two Siegel units can be expressed
  by double Eisenstein values, and higher Goncharov regulators by multiple
  Eisenstein values. Note 375 isolates why the exterior `K_2` projection
  discards the symmetric shuffle product.
- Guido Kings, David Loeffler, and Sarah Livia Zerbes,
  *Rankin--Eisenstein classes for modular forms*, American Journal of
  Mathematics 142 (2020), 79--138.
  Stable URL: https://arxiv.org/abs/1501.03289

  Imported scope: Rankin--Eisenstein motivic classes vary in weight, and
  their syntomic regulators are related to p-adic Rankin--Selberg
  `L`-values. This supplies cross-realization arithmetic for those classes,
  but does not identify them with the symmetric ordered Kummer word in
  Note 375.
- Francis Brown, *Multiple Modular Values and the relative completion of
  the fundamental group of M(1,1)* (2014).
  Stable URL: https://arxiv.org/abs/1407.5167

  Imported scope: ordered regularized iterated Eisenstein integrals occur
  as periods of the relative completion and retain noncommutative word
  order. Note 375 uses this only to identify the correct ambient object;
  the needed integral Eisenstein extension is not imported as a theorem.
- Guido Kings, *On p-adic interpolation of motivic Eisenstein classes*,
  in Elliptic Curves, Modular Forms and Iwasawa Theory (2016), 335--371.
  Stable URL: https://arxiv.org/abs/1510.01466

  Imported result: an integral Eisenstein--Iwasawa class has moment maps
  whose rational p-adic etale images are the weight-varying Eisenstein
  classes. Note 377 emphasizes that these parallel moments are not yet a
  chain of maps with additive independent determinant gains.  Note 521 uses
  Definition 5.4.1, Remark 5.4.2, Definition 5.4.3, Proposition 6.3.2, and
  Theorem 6.3.3 more precisely: an `N`-torsion section gives a class in the
  Iwasawa sheaf, the class depends on the declared `N`, integral moment maps
  land in divided-power coefficient systems, and rational comparison carries
  the explicit `N^k` factor.  These statements produce cohomology classes,
  not by themselves scalar packet-evaluation functionals.  Note 523 aligns
  this index with modular weight `w=k+2`: for `N=14`, `14^k` is an analytic
  Iwasawa unit and must be combined with Bannai--Kings Equation (18), not
  counted as a standalone determinant gain.
- Kazuya Kato, *p-adic Hodge theory and values of zeta functions of modular
  forms*, Asterisque 295 (2004), 117--290.
  Stable URL: https://www.numdam.org/item/AST_2004__295__117_0/

  Imported scope: Kato constructs modular zeta elements from modular-unit
  and `K`-theoretic data, their norm-compatible etale images, and explicit
  reciprocity maps relating their p-adic Hodge realizations to modular
  p-adic zeta values. Note 518 uses their Galois/Iwasawa-cohomology type and
  norm compatibility, not an unstated map to the theta Bockstein quotient
  or to a framed exponential period.
- Haruzo Hida, *Galois representations into GL_2(Z_p[[X]]) attached to
  ordinary cusp forms*, Inventiones Mathematicae 85 (1986), 545--613.
  Stable URL: https://doi.org/10.1007/BF01390329

  Imported scope: ordinary modular eigensystems and their Galois
  representations vary over an integral p-adic weight algebra. Note 518
  treats this as a possible ambient ring for a coherent theta line, not as
  a construction of the primitive Bockstein subquotient or the exponential
  circuit regulator.
- David Loeffler and Sarah Livia Zerbes, *Rankin--Eisenstein classes in
  Coleman families*, Research in the Mathematical Sciences 3 (2016), 29.
  Stable URL: https://arxiv.org/abs/1506.06703

  Imported scope: Rankin--Eisenstein Euler-system classes interpolate in
  Coleman families and satisfy an explicit reciprocity law. Note 518 uses
  this to separate genuine analytic variation of Galois classes from the
  still-missing morphism of Yoneda extensions and the missing complex
  exponential coefficient.
- Syed Waqar Ali Shah, *On distribution relations of polylogarithmic
  Eisenstein classes* (2023).
  Stable URL: https://arxiv.org/abs/2309.10938

  Imported result: Kings's integral polylogarithmic Eisenstein classes on
  Siegel modular varieties satisfy adelic distribution relations. This
  supplies the finite-place compatibility cited in Note 377, not the
  missing common archimedean metrized chain.
- Henri Cohen, *Factorizations of Eisenstein Series of Level up to 4*
  (2021).
  Stable URL: https://arxiv.org/abs/2103.07698

  Imported scope: level-four Eisenstein series admit natural
  factorizations into conjugate theta/Eisenstein factors, proved inside
  finite-dimensional modular-form spaces.  Note 398 uses this as support
  for the level-four theta-conjugacy framework, not as a proof of the new
  two-step saturation target.
- Brandon Williams, *Rankin--Cohen brackets and Serre derivatives as
  Poincare series* (2018).
  Stable URL: https://arxiv.org/abs/1801.01906

  Imported result: under the paper's weight and convergence hypotheses,
  Rankin--Cohen brackets and higher Serre derivatives commute with
  Poincare averaging.  Note 398 proposes applying this mechanism to the
  odd Eisenstein seed; no saturation or nonvanishing conclusion is
  imported from the paper.  Note 476 additionally uses the integral
  Fourier-expansion setting and distinguishes it from the much stronger,
  currently unproved preservation of the varying-weight Kubota--Leopoldt
  difference filtration.
- Gal Binyamini, *Multiplicity estimates, analytic cycles and Newton
  polytopes* (2014).
  Stable URL: https://arxiv.org/abs/1407.1183

  Imported result: for a polynomial restricted to a polynomial-vector-
  field trajectory satisfying the D-property, the vanishing order is
  bounded by `(d+a)^n+(2+chi)(d+a)^(n-1)`; a Newton-polytope refinement is
  also proved.  Note 399 applies only the nonsingular, Zariski-dense
  trajectory case `chi=0` and does not import any arithmetic vanishing.
- Gal Binyamini and Dmitry Novikov, *Multiplicities of Noetherian
  deformations* (2014; revised 2026).
  Stable URL: https://arxiv.org/abs/1406.5959

  Imported scope: parameter-dependent Noetherian systems admit effective
  bounds for local numbers of isolated solutions, including degenerating
  parameters.  Note 399 uses this to justify the quantitative formal-arc
  criterion, not to assert that the theta determinant vanishes.
- Andrei Gabrielov, *Multiplicity of a zero of an analytic function on a
  trajectory of a vector field* (1997).
  Stable URL: https://arxiv.org/abs/math/9702229

  Imported scope: the multiplicity of a polynomial along a nonsingular
  polynomial-vector-field trajectory has an algebraic description and an
  effective bound polynomial in the degrees.  This is the local
  multiplicity framework behind the Ax--Schanuel bridge in Note 399.
- OpenAI, *The irrationality exponent of pi is 2* (September 2026).
  Local source: `../openai-math/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/paper.pdf`

  Imported mechanism: the proof combines separated-weight full-simplex
  jet interpolation, an arithmetic determinant lower bound, and a
  Taylor-degree collision upper bound to exclude every approximation
  exponent greater than two.  Note 401 derives the exact exponent-two
  tangency of its parameter inequalities.  The paper does not prove the
  logarithm-product relation transport or the balanced theta covolume
  target formulated there.
- A. Baker, *Linear forms in the logarithms of algebraic numbers (III)*,
  Mathematika 14 (1967), 220--228.
  Stable URL: https://doi.org/10.1112/S0025579300003843

  Imported result: a nonvanishing linear form with algebraic coefficients
  in fixed logarithms of nonzero algebraic numbers cannot be algebraic.
  Note 433 applies exactly this qualitative statement to the integration
  constant of a hypothetical constant circuit-cofactor relation. Note 561
  applies it to an algebraically specialized fixed-y affine ruling: an exact
  exponential collision would make an algebraic linear form in its logarithms
  algebraic, forcing a Qbar-linear dependence incompatible with the circuit's
  Q-linear independence. Note 594 records the complementary boundary: for a
  rank-one unit relation on an algebraic irrational cylinder, Baker forces
  the matched additive algebraic function to be nonconstant, but does not
  prohibit its value at a Qbar-generic point from being the required
  transcendental logarithm.
- E. M. Matveev, *An explicit lower bound for a homogeneous rational linear
  form in the logarithms of algebraic numbers. II*, Izvestiya: Mathematics
  64 (2000), 1217--1269. DOI: 10.1070/IM2000v064n06ABEH000314.

  Imported scope: the explicit homogeneous theorem bounds a nonzero integer-
  coefficient form by a product of logarithmic height parameters and a
  logarithmic coefficient parameter.  Note 570 uses its scale only as a
  favorable surrogate.  The actual ternary wedge is inhomogeneous and has
  moving algebraic coefficients, so the homogeneous theorem does not apply
  to it directly.
- Jean-Benoit Bost and Antoine Chambert-Loir, *Analytic curves in
  algebraic varieties over number fields* (2007).
  Stable URL: https://arxiv.org/abs/math/0702593

  Imported scope: an A-analytic formal curve through an algebraic point
  is algebraic under positivity of its metrized tangent Arakelov degree.
  Note 444 records that this positivity is the missing adelic capacity
  inequality, not an automatic consequence of the circuit collision.
- Carlo Gasbarri, *Analytic subvarieties with many rational points*
  (2008).
  Stable URL: https://arxiv.org/abs/0811.3195

  Imported scope: LG-germ and finite-growth uniformization criteria give
  algebraicity or restrictions on algebraic points for germs based at
  closed algebraic points.  They do not provide a Liouville lower bound
  at the selected transcendental circuit point.
- Mathilde Herblot, *Algebraic points on meromorphic curves* (2012).
  Stable URL: https://arxiv.org/abs/1204.6336

  Imported scope: one-dimensional arithmetic formal germs at closed
  points, uniformized with finite order, obey dimension/algebraization
  inequalities.  Restricting Note 440 to a curve loses its growing
  Macaulay rank and still does not identify the transcendental selected
  point with an arithmetic evaluation center.
- Bernd C. Kellner, *On irregular prime power divisors of the Bernoulli
  numbers*, Mathematics of Computation 76 (2007), 405--441.
  Stable URL: https://arxiv.org/abs/math/0409223

  Imported result: for a nonsingular irregular pair, all higher irregular
  lifts are unique and the associated p-adic zeta branch has one simple
  zero with valuation given by p-adic distance to that zero.  Note 452
  uses the resulting nested residue classes, not the unproved assertion
  that every irregular pair is nonsingular.
- William Hart, David Harvey, and Wilson Ong, *Irregular primes to two
  billion* (2016).
  Stable URL: https://arxiv.org/abs/1605.02398

  Imported scope: exhaustive verification below `2^31` of Kummer--Vandiver
  and the simplest class-group structure compatible with the irregularity
  index.  This is finite computational evidence and supplies no asymptotic
  valuation bound.
- Daniel Delbourgo and Heiko Knospe, *On Iwasawa lambda-invariants for
  abelian number fields and random matrix heuristics*, Mathematics of
  Computation 92 (2023), 1817--1836.
  Stable URL: https://arxiv.org/abs/2207.06287

  Imported boundary: the paper predicts distributions and gives numerical
  evidence for lambda-invariants.  Note 452 does not treat those heuristics
  as an unconditional average estimate.
- Christian Krattenthaler, *Advanced Determinant Calculus*, Seminaire
  Lotharingien de Combinatoire 42 (1999), Article B42q.
  Stable URL: https://arxiv.org/abs/math/9902004

  Imported result: the consecutive Bernoulli Hankel determinant has the
  factorial product used in Note 466.  The formula does not cover sparse
  weight progressions or reciprocal p-adic-zeta samples.
- Cristiana Bertolin, *Biextensions of 1-motives by 1-motives* (2004).
  Stable URL: https://arxiv.org/abs/math/0402080

  Imported scope: bilinear morphisms between 1-motives are represented by
  biextension classes.  Note 465 distinguishes the resulting torsor and
  its monodromy from a canonical scalar holomorphic trivialization.
- Cristiana Bertolin and Patrice Philippon, *Mumford--Tate groups of
  1-motives and Weil pairing* (2022; published 2024).
  Stable URL: https://arxiv.org/abs/2210.16301

  Imported scope: period matrices of a 1-motive and its Cartier dual are
  related through the Weil/Poincare realization pairing.  This does not
  canonically pair two unrelated Kummer motives into their logarithm
  product.
- Carolina Rivera Arredondo, *Height pairings of 1-motives*, Rendiconti
  del Seminario Matematico della Universita di Padova 149 (2023),
  151--181.
  Stable URL: https://doi.org/10.4171/RSMUP/116

  Imported scope: the global p-adic pairing is between rational points of
  a 1-motive and its dual and uses local rho-splittings.  It is not a
  canonical complex holomorphic pairing of two independent Kummer logs.
- Patrick Brosnan and Gregory Pearlstein, *Jumps in the Archimedean
  Height* (2017).
  Stable URL: https://arxiv.org/abs/1701.05527

  Imported scope: the canonical biextension height and metric are real
  mixed-Hodge-theoretic data.  Note 465 uses this realization-type
  boundary, not any positivity assertion as a logarithm-product theorem.
- Cristiana Bertolin, *Extensions and biextensions of locally constant
  group schemes, tori and abelian schemes* (2010).
  Stable URL: https://arxiv.org/abs/1007.3875

  Imported boundary: semiabelian biextensions reduce to the abelian
  components in the relevant setting; two bare torus variables do not
  supply the nontrivial algebraic Poincare class imagined in Note 467.
- Kenichi Bannai, Shinichi Kobayashi, and Takeshi Tsuji, *On the
  de Rham and p-adic realizations of the elliptic polylogarithm for CM
  elliptic curves*, Annales Scientifiques de l'Ecole Normale Superieure.
  Stable URL: https://www.numdam.org/item/10.24033/asens.2119.pdf

  Imported scope: the Kronecker theta transformation law realizes a
  section of the elliptic Poincare bundle.  Note 467 separates its flat
  bilinear exponential factor from the divisor and mixed curvature which
  carry the nontrivial geometry.  The same paper identifies prime-to-p
  torsion specializations of the p-adic elliptic polylogarithm with p-adic
  Eisenstein--Kronecker numbers; Note 496 records that this value formula
  contains no joint Weierstrass-order bound as the torsion packet grows.
- Johannes Sprang, *Eisenstein--Kronecker series via the Poincare bundle*
  (2018).
  Stable URL: https://arxiv.org/abs/1801.05677

  Imported scope: the Kronecker section has a purely algebraic Poincare-
  bundle construction, and Corollary 8.2 realizes Eisenstein--Kronecker
  series as moments of its two-variable Amice measure.  Theorem 11.1 gives
  the exact depletion formula.  Note 529 aligns its two moment indices and
  proves that the present holomorphic `e_(0,w)` packet has first index zero,
  so its Frobenius correction is not suppressed by the large modular weight.
  Note 526 turns that audit into explicit formulas for the two finite Katz
  coefficient matrices and a Poincare-theta algorithm on the original and
  canonical 59-isogenous fibres.  Note 537 records that this Fourier identity
  exchanges moment directions at one fixed total weight; it does not exchange
  the `K_0=4` and `K_0=32` weight branches or force their determinants to have
  a common zero.
  Algebraicity of the whole section still does not make its isolated
  universal-cover exponential factor an algebraic scalar.

- A. O. L. Atkin and Joseph Lehner, *Hecke operators on Gamma_0(m)*,
  Mathematische Annalen **185** (1970), 134--160.
  DOI: 10.1007/BF01359701

  Imported scope: Atkin--Lehner involutions act on modular forms at a fixed
  weight and level.  Note 537 uses only this typing fact: such an involution
  may permute cusp or level data but does not by itself identify two distinct
  Teichmuller weight branches.

- Jacques Velu, *Isogenies entre courbes elliptiques*, C. R. Acad. Sci.
  Paris Ser. A-B **273** (1971), A238--A241.

  Imported scope: the explicit quotient equation and normalized isogeny for
  a finite subgroup of a Weierstrass curve.  Note 535 specializes the
  standard `v_Q,w_Q` formulas to a short Weierstrass model and separates
  Velu's differential-one normalization from the factor-59 Igusa gauge of
  Katz's canonical-subgroup quotient.  The formulas alone do not justify
  computing Laurent traces from a kernel known only modulo `59^3`; the
  integral quotient or guard-precision step remains necessary.
- Jose Ignacio Burgos Gil, Souvik Goswami, and Gregory Pearlstein,
  *Height Pairing on Higher Cycles and Mixed Hodge Structures* (2020;
  published 2022).
  Stable URL: https://arxiv.org/abs/2007.06036

  Imported result: in the explicit zero-dimensional pair of Kummer
  classes, the oriented-biextension interaction height is zero even though
  the individual real-splitting invariants contain logarithmic norms.
- Jose Ignacio Burgos Gil, David Holmes, and Robin de Jong, *Singularities
  of the biextension metric for families of abelian varieties* (2016).
  Stable URL: https://arxiv.org/abs/1604.00686

  Imported scope: height jumps of polarized Poincare biextensions are
  controlled by homogeneous recession functions of boundary monodromy
  data.  Note 468 uses this framework to distinguish the jump coefficient
  from the lower-order fixed-logarithm term in a Tate degeneration.
- Don Zagier, *Modular forms and differential operators*, Proceedings of the
  Indian Academy of Sciences (Mathematical Sciences) 104 (1994), 57--75.
  Stable URL: https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1007/BF02830874/fulltext.pdf

  Imported result: the standard Rankin--Cohen bracket is a finite sum of
  separated derivative channels with binomial weight coefficients.  Notes
  475--476 use the formula, not any unstated arithmetic preservation theorem.
- Ferdinand Georg Frobenius and Ludwig Stickelberger, *On the differentiation
  of elliptic functions with respect to the periods and invariants* (English
  translation, 2026).
  Stable URL: https://arxiv.org/abs/2603.27466

  Imported scope: the classical sigma-function and elliptic determinant
  identities underlying the Frobenius--Stickelberger confluent determinant.
  Note 481 uses the consecutive-jet product and explicitly does not extend it
  to a sparse step-six derivative packet without an additional factor.
- Hjalmar Rosengren and Michael Schlosser, *Elliptic determinant evaluations
  and the Macdonald identities for affine root systems* (2005).
  Stable URL: https://arxiv.org/abs/math/0505213

  Imported scope: elliptic Cauchy-type determinant evaluations and their
  theta-product structure.  These identities justify the product-formula
  framework for complete/consecutive packets, not automatic nonvanishing of
  the root-of-unity-filtered sparse minor in Note 481.
- Kenichi Bannai and Guido Kings, *p-adic elliptic polylogarithm, p-adic
  Eisenstein series and Katz measure* (2007; revised 2026).
  Stable URL: https://arxiv.org/abs/0707.3747

  Imported scope: on the ordinary locus of the universal modular curve, the
  syntomic Eisenstein class is expressed through Katz's p-adic
  Eisenstein--Kronecker measure, and the Gauss--Manin equation is translated
  into character twist on measure space.  Note 487 uses the measure and this
  compatibility, not an unstated unit-determinant theorem.  Note 496 further
  distinguishes torsion-specialization and distribution formulas from a
  conductor-uniform bound for the determinant's Iwasawa `lambda` invariant.
  Note 521 uses Theorem 5.11 to pass, on the ordinary locus and after the
  unit-root/syntomic choice, from the torsion Eisenstein class to scalar
  Eisenstein--Kronecker moments of Katz's two-variable measure.  The theorem
  does not identify that integral measure lattice with the project's raw
  derivative-polynomial/Hasse--Bockstein lattice.  Note 523 audits
  Proposition 3.8 Equation (18), Equation (24), Proposition 5.2, Remark 5.3,
  Lemma 5.7, and Theorem 5.11: factorials are nonunit divided-power
  modifications, the bounded measure carries `1-[a,b]`, and holomorphic
  p-depletion is the moduli operator `1-phi^*`.  Evaluation at the project's
  non-CM `lambda=-1/2` fibre is not closed under that Frobenius operator.
  Note 537 therefore treats a cross-weight common root as a new resultant
  condition, not as a consequence of the measure or regularizer formulas.
- Kenichi Bannai and Shinichi Kobayashi, *Algebraic theta functions and
  p-adic interpolation of Eisenstein--Kronecker numbers* (2006/2007).
  Stable URL: https://arxiv.org/abs/math/0610163

  Imported scope: translated reduced Kronecker theta functions generate
  Eisenstein--Kronecker numbers, and at ordinary primes their integral power
  series define two-variable p-adic measures.  The paper does not provide the
  varying-level primitive Amice-Wronskian estimate required in Note 487.
  Note 493 uses the translation/distribution framework only to distinguish
  torsion-sheet translation from weight-space character decomposition.
- Nicholas M. Katz, *The Eisenstein Measure and p-adic Interpolation* (1977).
  Stable URL: https://web.math.princeton.edu/~nmk/old/eismeasure.pdf

  Imported scope: construction of the Eisenstein measure whose moments are
  Eisenstein series.  Note 487 applies the formal Mahler/binomial transform to
  those moments; it does not attribute primitive-component transversality to
  Katz.  Note 493 uses the finite Teichmuller-character decomposition of its
  weight variable and the even parity constraint; neither forces the two
  even weight classes modulo four to coincide.  Note 537 further observes
  that character inversion sends `K_0` to `-K_0 mod 58`, so it does not
  exchange the observed classes `4` and `32`.  Note 825 uses Katz's stronger
  locally constant test-function interpolation and the explicit positive
  q-expansion coefficients to exhibit one non-Teichmuller residue disk on
  which a fixed twist of the measure is nonzero modulo `p`.
- Nicholas M. Katz, *p-adic Interpolation of Real Analytic Eisenstein Series*,
  Annals of Mathematics 104 (1976), 459--571.
  Stable URL: https://annals.math.princeton.edu/1976/104-3/p06

  Imported scope: ordinary p-adic interpolation and differential operators
  for real-analytic Eisenstein series, underlying the measure realization used
  in Note 487.  Note 496 emphasizes that the construction and moment formulas
  contain no uniform bound for the Weierstrass degree of a growing torsion-
  component determinant.
- Yvette Amice, *Interpolation p-adique*, Bulletin de la Societe Mathematique
  de France 92 (1964), 117--180.
  Stable URL: https://www.numdam.org/articles/10.24033/bsmf.1606/

  Imported scope: Mahler/Amice interpolation and the power-series description
  of continuous p-adic functions and measures.  Note 496 uses the transform
  correspondence; coefficient convergence does not bound the index of the
  first unit coefficient.
- Yvette Amice, *Mesures p-adiques*, Seminaire Delange--Pisot--Poitou 6
  (1964--1965), expose 16.
  Stable URL: https://www.numdam.org/item/SDPP_1964-1965__6_2_A7_0.pdf

  Imported scope: the measure/power-series and p-adic character transform
  formalism.  It supplies the existence of the bounded measure represented by
  an integral Amice series, not a bound on that series' Weierstrass degree.
- Yvette Amice and Jacques Velu, *Distributions p-adiques associees aux series
  de Hecke*, Asterisque 24--25 (1975), 119--131.
  Stable URL: https://www.numdam.org/article/AST_1975__24-25__119_0.pdf

  Imported scope: construction and uniqueness of finite-order p-adic
  distributions interpolating critical Hecke values, with analytic growth
  controlled by the chosen Frobenius root.  Note 496 distinguishes this
  distribution order from an Iwasawa `lambda` bound.
- M. M. Vishik, *Non-Archimedean measures connected with Dirichlet series*,
  Mathematics of the USSR-Sbornik 28 (1976), 216--228.
  Stable URL: https://doi.org/10.1070/SM1976v028n02ABEH001648

  Imported scope: finite-order distributions interpolating critical values of
  modular-form Dirichlet series.  The theorem controls admissibility and
  growth, not the Weierstrass degree of the resulting Mellin transform.
- Michel Lazard, *Les zeros d'une fonction analytique d'une variable sur un
  corps value complet*, Publications Mathematiques de l'IHES 14 (1962),
  47--75.
  Stable URL: https://www.numdam.org/article/PMIHES_1962__14__47_0.pdf

  Imported scope: factorization and zero counting for a fixed nonarchimedean
  analytic function on closed subdiscs.  Note 496 uses it only after a series
  is given; it supplies no uniform family bound for its first unit coefficient.
- Warren Sinnott, *On the mu-invariant of the Gamma-transform of a rational
  function*, Inventiones Mathematicae 75 (1984), 273--282.
  Stable URL: https://doi.org/10.1007/BF01388565

  Imported scope: the `mu` invariant of the p-adic `Gamma` transform is
  controlled by reduction of an underlying rational-function measure.  This
  is not a `lambda` bound and does not identify a matrix determinant of Katz
  component transforms with one rational input.
- Steven J. Rosenberg, *On the Iwasawa invariants of the Gamma-transform of a
  rational function*, Journal of Number Theory 109 (2004), 89--95.
  Stable URL: https://doi.org/10.1016/j.jnt.2004.06.016

  Imported scope: an upper bound for the scalar `lambda` invariant in the
  rational-function `Gamma`-transform setting.  Note 496 records that no cited
  theorem gives the primitive elliptic packet determinant such a scalar
  presentation or promotes this result to a conductor-uniform packet bound.
- Sean Howe, *A unipotent circle action on p-adic modular forms* (2020).
  Stable URL: https://arxiv.org/abs/2003.11129

  Imported scope: the formal multiplicative-group action on ordinary p-adic
  modular forms integrates the unit-root Gauss--Manin theta operator and
  admits a Fourier/continuous-functional-calculus interpretation.  It does
  not force unit rank after restriction to the primitive torsion packet.
- Spencer Bloch and Helene Esnault, *Homology for irregular connections*
  (2000; published 2004).
  Stable URL: https://arxiv.org/abs/math/0005137

  Imported scope: rapid-decay-type homology for irregular connections on
  curves and its perfect integration pairing with algebraic de Rham
  cohomology.  Note 488 uses this as evidence that irregular periods have a
  rigorous complex category, not that they carry the required adelic Fitting
  lattice.
- Marco Hien, *Periods for rank 1 irregular singular connections on surfaces*
  (2005).
  Stable URL: https://arxiv.org/abs/math/0505474

  Imported scope: rapid-decay homology and period duality for rank-one
  irregular connections on surfaces.  This does not choose the selected
  exponential path or construct compatible finite-place integral structures.
- Claude Sabbah and Jeng-Daw Yu, *On the irregular Hodge filtration of
  exponentially twisted mixed Hodge modules* (2014).
  Stable URL: https://arxiv.org/abs/1406.1339

  Imported scope: irregular Hodge filtrations for exponential twists and
  strictness under projective pushforward.  Note 488 distinguishes this
  archimedean/filtered realization from the missing adelic torsion cone.
- Javier Fresan and Peter Jossen, *Exponential motives* (monograph).
  Stable URL: https://javier.fresan.perso.math.cnrs.fr/expmot.pdf

  Imported result: construction of a neutral Tannakian category of
  exponential motives with rapid-decay Betti, exponentially twisted de Rham,
  comparison, D-module, and ell-adic realizations.  Note 489 uses the
  rank-one motive whose period is `exp(-x)`; the monograph does not turn a
  selected vanishing period coefficient at a transcendental embedding into
  an integral Fitting morphism.  Note 492 further uses the Artin--Schreier and
  Fourier--Deligne construction of the ell-adic realization; the monograph
  supplies neither a crystalline realization nor a canonical integral
  lattice for that selected coefficient.  Note 548 also emphasizes that a
  common Tannakian ambient category does not create a morphism from the Katz
  defect object to the framed exponential coefficient; an invariant tensor
  must be supplied separately.
- Pierre Deligne and James S. Milne, *Tannakian Categories*, in *Hodge
  Cycles, Motives, and Shimura Varieties*, Lecture Notes in Mathematics 900,
  Springer, 1982, 101--228.
  Stable URL: https://www.jmilne.org/math/xnotes/tc.pdf

  Imported result: for a neutral Tannakian category, morphisms of objects are
  precisely the equivariant linear maps between their fibre-functor
  representations, equivalently invariant tensors for the Tannaka group.
  Note 548 uses this to separate placing two objects in one category from
  supplying the invariant morphism needed to compare them.
- Johan Commelin and Annette Huber, *Exponential periods and o-minimality II*
  (2020).
  Stable URL: https://arxiv.org/abs/2007.08290

  Imported result: comparison of naive, cohomological, and exponential-Nori
  notions of exponential periods.  This supports the period interpretation
  in Note 489, not the missing arithmetic specialization theorem.
- Kiran S. Kedlaya, *Notes on isocrystals* (2016).
  Stable URL: https://arxiv.org/abs/1606.01321

  Imported scope: overconvergent `F`-isocrystals are coefficient objects over
  a p-adic fraction field.  Note 492 uses this rational coefficient category
  and does not infer a canonical integral `F`-crystal or lattice from it.
- Christine Huyghe, *Comparison theorem between Fourier transform and Fourier
  transform with compact support*, Journal de Theorie des Nombres de Bordeaux
  25 (2013), 79--97.
  Stable URL: https://www.numdam.org/article/JTNB_2013__25_1_79_0.pdf

  Imported scope: arithmetic Fourier transform is defined using the Dwork
  exponential module over a coefficient field containing `pi` with
  `pi^(p-1)=-p`, and comparison with compactly supported Fourier transform is
  proved in the rational arithmetic-D-module category.  It does not provide
  the framed integral lattice required in Note 492.
- Shizhang Li and Dingxin Zhang, *Exponentially twisted de Rham cohomology
  and rigid cohomology* (2021).
  Stable URL: https://arxiv.org/abs/2111.05689

  Imported result: for an algebraic regular function with suitable good
  reduction, exponentially twisted algebraic/rigid-analytic de Rham
  cohomology is compared with rigid cohomology having coefficients in the
  pullback of a Dwork isocrystal; on a dense open set of primes the latter
  has the same dimension as the complex twisted de Rham realization. Note
  522 uses this to correct the claim that no p-adic cohomological avatar
  exists. It does not import a Betti-to-p-adic period isomorphism, a
  functorial integral lattice, or a realization of a selected period-matrix
  coefficient.
- Peigen Li, *Exponential sums and rigid cohomology*, Finite Fields and
  Their Applications 81 (2022), Article 102031.
  Stable URL: https://arxiv.org/abs/2110.08694

  Imported result: a dagger version of Adolphson--Sperber Dwork cohomology
  on a torus is compared with rigid cohomology of the Dwork isocrystal. Note
  522 uses this rational cohomological comparison, not an unstated integral
  rapid-decay-frame or syntomic-regulator comparison.
- Helene Esnault and Michael Groechenig, *Rigid connections and F-isocrystals*
  (2017).
  Stable URL: https://arxiv.org/abs/1707.00752

  Imported scope: suitable irreducible rigid connections admit crystalline
  companions in the form of `F`-isocrystals at sufficiently large primes.
  Note 492 uses this only to delimit what rigidity can supply: a rational
  isocrystal, not a canonical integral lattice or a p-adic realization of a
  selected Betti/de Rham matrix coefficient.
- Nicholas M. Katz and Barry Mazur, *Arithmetic Moduli of Elliptic Curves*,
  Princeton University Press (1985), Chapter 8, especially Sections 8.7--8.8
  and Theorem 8.11.10.
  Stable URL: https://math.bu.edu/people/jsweinst/AWS/Files/KatzMazurArithmeticModuli.pdf

  Imported result: the Tate curve has the canonical torsion extension
  `0 -> mu_N -> Tate(q)[N] -> Z/NZ -> 0`, and completed cusp schemes are
  obtained from Tate-curve level structures by normalization.  Note 497 uses
  this to identify `zeta_Q^b q^(a/Q)` as the full-level cusp coordinates and
  separates the base with `Q` inverted from the integral level-prime model.
- Pierre Deligne and Michael Rapoport, *Les schemas de modules de courbes
  elliptiques*, in *Modular Functions of One Variable II*, Lecture Notes in
  Mathematics 349 (1973), 143--316, Chapter VII.
  Stable URL: https://publications.ias.edu/book/export/html/367

  Imported scope: compactified modular curves and their Tate-curve cusp
  charts.  This is the geometric source of the fractional q-parameters used
  in Note 497, not a theorem that a characteristic-zero leading coefficient
  is integral or primitive at a bad-level prime.
- Brian Conrad, *Arithmetic moduli of generalized elliptic curves*, Journal
  of the Institute of Mathematics of Jussieu 6 (2007), 209--278, Section 2.5.
  Stable URL: https://virtualmath1.stanford.edu/~conrad/papers/kmpaper.pdf

  Imported result: the formal `n`-gon Tate curve over `Z[[q^(1/n)]]`
  algebraizes to a flat generalized elliptic curve and its smooth n-torsion is
  `mu_n x Z/nZ`.  Note 497 uses this integral bad-level cusp model; it does
  not treat the full level cover as etale at primes dividing `n`.
- Claude Chevalley, *On the Theory of Local Rings*, Annals of Mathematics,
  Second Series 44 (1943), 690--708, especially Lemma 7.
  Stable URL: https://doi.org/10.2307/1969105

  Imported result: in a complete Noetherian local ring, a decreasing
  sequence of ideals is cofinal, modulo its intersection, with the powers of
  the maximal ideal. Note 506 uses this to identify the adic limit of a
  descending cross-`Q` chain with its intersection, while emphasizing that
  this does not preserve separately asserted radical containments.
- The Stacks Project, Section 15.8 (tag `07Z6`), *Fitting ideals*, Section
  10.20 (tag `07RC`), *Nakayama's lemma*, Section
  30.23 (tag `0EHN`), *Coherent formal modules*, Lemma 10.51.4 (tag `00IP`),
  *Krull's intersection theorem*, and Section 31.14 (tag `01WQ`), *Effective
  Cartier divisors*.
  Stable URLs: https://stacks.math.columbia.edu/tag/07Z6,
  https://stacks.math.columbia.edu/tag/07RC,
  https://stacks.math.columbia.edu/tag/0EHN,
  https://stacks.math.columbia.edu/tag/00IP, and
  https://stacks.math.columbia.edu/tag/01WQ

  Imported results: Fitting ideals are generated by presentation minors,
  commute with arbitrary base change, and cut out the support of a finite
  module; Nakayama's lemma identifies the minimal number of generators of a
  finite module over a local ring with the dimension of its residue fibre;
  compatible coherent modules over all adic thickenings effectivize
  to a finite module over the completed affine ring; a regular section of an
  invertible sheaf defines an effective Cartier divisor. Note 497 uses the
  Cartier/Fitting facts for specialized divisibility. Note 506 uses formal
  effectivity and Fitting base change to isolate the exact uniform residual
  condition missing from cross-`Q` multiplicity. Note 531 applies base
  change after taking the strict horizontal filtered quotient and observes
  that compatibility of its zeroth Fitting ideals is weaker than
  effectivity of the full filtered module. Note 542 combines the presentation-
  minor definition with Nakayama to prove
  `mu(M)>=q iff Fitt_(q-1)(M) subset m`, and separates this module-fibre
  criterion from the scalar cross quotient after `I_exp=m` is imposed.
- Robert C. Gunning and Hugo Rossi, *Analytic Functions of Several Complex
  Variables*, Prentice-Hall, 1965.

  Imported results: the holomorphic constant-rank theorem and the local
  Frobenius theorem for a constant-rank involutive holomorphic distribution.
  Note 544 applies constant rank to the local logarithmic residual map.  The
  required constant-rank hypothesis comes from algebraic genericity of the
  selected point; the theorem is not applied to a singular rank-dropping
  distribution.
- Hans Grauert and Reinhold Remmert, *Coherent Analytic Sheaves*, Grundlehren
  der mathematischen Wissenschaften 265, Springer, 1984.

  Imported scope: Noetherian local analytic rings, finite zero-dimensional
  analytic germs, and their local algebras.  Note 544 distinguishes an
  isolated finite germ from a reduced length-one germ; no analytic
  Nullstellensatz statement is used to infer reducedness.
- Michael Artin, *On the solutions of analytic equations*, Inventiones
  Mathematicae 5 (1968), 277--291.
  Stable URL: https://mathweb.ucsd.edu/~toal/artin.pdf

  Imported result: a formal solution of finitely many convergent complex
  analytic equations can, to any prescribed finite order, be approximated by
  a convergent solution of the same equations.  Note 503 chooses the order
  beyond the first nonzero arc coefficient, thereby retaining nonconstancy;
  it does not claim that the convergent solution equals the formal one.
- Michael Artin, *Algebraic approximation of structures over complete local
  rings*, Publications Mathematiques de l'IHES 36 (1969), 23--58.
  Stable URL: https://archive.numdam.org/articles/10.1007/BF02684596/

  Imported scope: algebraic approximation and algebraization require an
  algebraic system and additional hypotheses.  Note 503 explicitly does not
  apply this theorem to algebraize the analytic graph of the exponential.
- The Stacks Project, Section 33.41 (tag `0C44`), *Normalization of one
  dimensional schemes*, and Section 54.10 (tag `0BG1`), *Formal arcs*.
  Stable URLs: https://stacks.math.columbia.edu/tag/0C44 and
  https://stacks.math.columbia.edu/tag/0BG1

  Imported results: normalization of a one-dimensional Noetherian branch has
  Dedekind/DVR local branches, with finite normalization in the Nagata case;
  a formal arc is a morphism from the spectrum of a complete DVR.  Note 503
  combines these with excellence of complete local rings to construct an arc
  from a fixed positive-dimensional completed ideal. Note 531 uses the same
  normalization only for the general pro-Fitting criterion; its actual
  simple-circuit contradiction is already finite-level because
  `I_exp=m`.
- The Stacks Project, Sections 30.24--30.25 (tags `087V` and `0886`),
  *Grothendieck's existence theorem*, and Section 17.26 (tag `0B37`),
  *Rank and determinant*.
  Stable URLs: https://stacks.math.columbia.edu/tag/087V,
  https://stacks.math.columbia.edu/tag/0886, and
  https://stacks.math.columbia.edu/tag/0B37

  Imported results: compatible coherent formal modules on a proper scheme
  over one complete Noetherian base algebraize, and the rank of a finite
  locally free module is locally constant. Note 530 uses these to prove the
  conditional finite-flat horizontal length-transfer theorem. They do not
  compare torsion lengths on distinct arithmetic and complex fibres.
- Jack Hall, *GAGA theorems*, Journal de Mathematiques Pures et Appliquees
  175 (2023), 109--142.
  Stable URL: https://arxiv.org/abs/1804.01976

  Imported scope: unified GAGA criteria for coherent sheaves and proper
  morphisms over a fixed base. Note 530 does not read this as a
  cross-characteristic length-preservation theorem.
- Mauro Porta, *Derived complex analytic geometry I: GAGA theorems*.
  Stable URL: https://arxiv.org/abs/1506.09042

  Imported scope: derived complex analytification is derived-flat and
  satisfies derived GAGA under the paper's hypotheses. Note 530 uses this
  only to delimit what derived GAGA can preserve after a complex object and
  common base already exist; it does not create a complex realization of a
  p-adic integral lattice.
- Bhargav Bhatt, Matthew Morrow, and Peter Scholze, *Integral p-adic Hodge
  theory*, Publications Mathematiques de l'IHES 128 (2018), 219--397.
  Stable URL: https://arxiv.org/abs/1602.03148

  Imported scope: the `A_inf` complex and its crystalline, de Rham, and
  etale specializations give integral comparisons in p-adic geometry. Note
  530 emphasizes that this does not supply the selected complex
  rapid-decay frame or turn a vertical p-primary Fitting length into a
  complex formal-intersection length.
- Pierre Berthelot and Arthur Ogus, *Notes on Crystalline Cohomology*,
  Princeton University Press, 1978.

  Imported scope: crystalline cohomology and divided-power envelopes are
  defined relative to specified PD thickenings.  Note 510 uses this only to
  distinguish a universal formal PD coordinate from an adelic comparison
  realization of that coordinate.
- Bhargav Bhatt and Peter Scholze, *Prisms and Prismatic Cohomology*, Annals
  of Mathematics 196 (2022), 1135--1275.
  Stable URL: https://arxiv.org/abs/1905.08229

  Imported scope: prismatic cohomology gives integral p-adic cohomology and
  comparison maps relative to prisms.  No theorem from the paper is taken to
  provide one cross-prime integral torsor carrying a selected complex
  exponential-period coefficient and the Katz lattice; Note 510 records
  that additional realization as a separate target.

- A. A. Beilinson, *How to glue perverse sheaves*, in *K-theory,
  arithmetic and geometry*, Lecture Notes in Mathematics 1289 (1987),
  42--51.
  Stable URL: https://people.mpim-bonn.mpg.de/gaitsgde/grad_2009/Beilinson%20--%20How%20to%20glue%20perverse%20sheaves.pdf

  Imported result: shifted unipotent nearby cycles preserve the perverse
  heart and fit into the nearby/vanishing-cycle gluing formalism. Note 538
  uses this as a possible t-exact transport mechanism inside one geometric
  degeneration; it does not infer faithfulness on the project's selected
  Yoneda span or coherent Fitting compatibility.
- David Hansen and Peter Scholze, *Relative perversity* (2021).
  Stable URL: https://arxiv.org/abs/2109.06766

  Imported result: over a connected geometrically unibranch base, generic-
  fibre restriction from the relative ULA perverse category is exact and
  fully faithful, with image stable under subquotients. Note 538 records
  that this can preserve already constructed relative objects, but does not
  put the Katz and exponential objects into one family or turn vertical
  `59`-torsion into a horizontal Cartier branch.
- William Fulton, *Intersection Theory*, second edition, Springer (1998),
  Chapter 5.
  Stable URL: https://link.springer.com/book/10.1007/978-1-4612-1700-8

  Imported scope: deformation to the normal cone is built from a Rees
  construction and specializes to normal-cone/associated-graded data. Note
  538 distinguishes retaining the full Rees family and extension morphism
  from taking the special fibre, which splits the two graded pieces of the
  primitive transmitter filtration.
- The Stacks Project, Section 15.62 (tag `065Y`), *Tor independence*.
  Stable URL: https://stacks.math.columbia.edu/tag/065Y

  Imported result: derived base-change comparison is an isomorphism under
  Tor independence, while it need not be one in general. Note 538 uses this
  to delimit derived intersection: for the regular pair `(59,D)` higher Tor
  vanishes although the primitive `Ext^1` class is nonzero, so derived
  incidence does not select the required Yoneda orientation.
- The Stacks Project, Sections 15.29 and 15.31 (tags `0621` and `062D`),
  *The Koszul complex* and *Koszul regular sequences*, Section 37.63 (tag
  `06BB`), *Exact sequences of differentials and conormal sheaves*, and
  Section 43.16 (tag `0B01`), *Computing intersection multiplicities*.
  Stable URLs: https://stacks.math.columbia.edu/tag/0621,
  https://stacks.math.columbia.edu/tag/062D,
  https://stacks.math.columbia.edu/tag/06BB, and
  https://stacks.math.columbia.edu/tag/0B01

  Imported results: the Koszul complex is the exterior differential graded
  algebra attached to a sequence, a regular sequence gives a resolution,
  conormal exact sequences realize the corresponding cotangent-complex
  triangles, and proper intersection multiplicity is an alternating sum of
  Tor lengths. Note 541 applies these facts to the exact simple-circuit
  normal form: its excess line is `H_1`, not a second copy in `H_0`, and
  conormal or Tor directions do not inject into the ordinary residual
  quotient.
- Gunter Scheja and Uwe Storch, *Uber Spurfunktionen bei vollstandigen
  Durchschnitten*, Journal fur die reine und angewandte Mathematik 278/279
  (1975), 174--190.
  Stable URL: https://doi.org/10.1515/crll.1975.278-279.174

  Imported result: in characteristic zero, the Jacobian determinant of a
  zero-dimensional complete intersection generates the one-dimensional
  socle of its Artinian local algebra. Note 546 uses this to identify the
  Jacobian quotient length exactly as `length(A)-1`; it does not apply that
  formula to an overdetermined residual ideal without first proving a
  complete-intersection reduction.
- David Burns, Masato Kurihara, and Takamichi Sano, *On Iwasawa theory,
  zeta elements for G_m, and the equivariant Tamagawa number conjecture*,
  Algebra & Number Theory 11 (2017), 1527--1571.
  Stable URL: https://msp.org/ant/2017/11-7/p04.xhtml

  Imported result: Definition 5.13 constructs a Bockstein map from the
  exact triangle associated with an augmentation ideal and lands in the
  next cohomology group tensored with `P/P^2`; Proposition 5.14 identifies
  it with a reciprocity map. Note 541 uses this only as a correctly typed
  example of what a Bockstein supplies. It does not give a theta-to-circuit
  morphism or an injection of an extension middle object into degree-zero
  residual functions.
- Dan Abramovich, *Subvarieties of semiabelian varieties*, Compositio
  Mathematica 90 (1994), 37--52.
  Stable URL: https://www.numdam.org/item/CM_1994__90_1_37_0/

  Imported scope: a semiabelian subvariety modulo its connected stabilizer
  is of logarithmic general type; the paper's finite ordinary Gauss-map
  theorem is for smooth subvarieties of abelian varieties. Note 550 does not
  transfer that finite-fibre statement to the nonproper mixed cofactor map.
- Farid Madani and Mounir Nisse, *Generalized logarithmic Gauss map and its
  relation to (co)amoebas*, Mathematische Nachrichten 286 (2013),
  1510--1513.
  Stable URL: https://arxiv.org/abs/1205.2917

  Imported scope: definition of the generalized logarithmic tangent Gauss
  map for arbitrary-codimension torus subvarieties and its relation to the
  critical loci of logarithm and argument maps. Note 550 distinguishes that
  tangent map from the relation line among `dlog(y_i)-dx_i`.
- Jorg Franecki and Mikhail Kapranov, *The Gauss map and a noncompact
  Riemann--Roch formula for constructible sheaves on semiabelian varieties*,
  Duke Mathematical Journal 104 (2000), 171--180.
  Stable URL: https://arxiv.org/abs/math/9909088

  Imported scope: Gaussian degrees of conormal cycles in semiabelian
  varieties and their Euler-characteristic formula. The conormal
  Lagrangian and its Gauss map are not the cofactor classifying map of Note
  550, so no dominance or fibre theorem is imported for `kappa_W`.
- Rainer Weissauer, *On subvarieties of abelian varieties with degenerate
  Gauss mapping* (2011).
  Stable URL: https://arxiv.org/abs/1110.0095

  Imported result and boundary: for an irreducible subvariety of an abelian
  variety, nondominance of the conormal Gauss map is equivalent to
  invariance under a nontrivial abelian subvariety. Note 550 uses this as a
  typing boundary only; the theorem does not apply to a mixed
  additive--multiplicative cofactor map on a nonproper circuit.
- C. Douglas Haessig, *L-functions of symmetric powers of cubic exponential
  sums*, Journal fur die reine und angewandte Mathematik 631 (2009), 1--57.
  Stable URL: https://arxiv.org/abs/math/0608521

  Imported result: the relative Dwork cohomology of `x^d+ax`, its connection,
  and Frobenius are constructed explicitly. Theorem 3.2 computes the fibre
  Newton polygon; for the cubic family, `p=1 mod 3`, and nonzero parameter, the
  two slopes are `1/3` and `2/3`. Note 552 uses the invariant slope gap as a
  concrete higher-rank positive-slope candidate, not as a coefficient map to
  the circuit minor.
- Alan Adolphson and Steven Sperber, *Exponential sums and Newton polyhedra:
  cohomology and estimates*, Annals of Mathematics 130 (1989), 367--406.
  Stable URL: https://annals.math.princeton.edu/1989/130-2/p04

  Imported result: for nondegenerate Laurent polynomials the Dwork complex is
  controlled by the Newton polyhedron, with cohomological concentration and
  Newton-polygon estimates. Note 552 uses this as the general source of
  higher-rank exponential-sum slope candidates; no framed circuit return map
  is inferred from the slope estimate.
- Kiran S. Kedlaya, *Slope filtrations revisited*, Documenta Mathematica 10
  (2005), 447--525; erratum, Documenta Mathematica 12 (2007), 361--362.
  Stable URL: https://arxiv.org/abs/math/0504204

  Imported result: Frobenius modules over the Robba ring admit a functorial
  slope filtration with pure graded pieces. Together with the
  Dieudonne--Manin decomposition at a closed fibre, this gives the same-slope
  channel lemma in Note 552: a Frobenius morphism from or to a pure rank-one
  object cannot pass through a distinct-slope piece.
- Antonio J. Di Scala and Carlos Olmos, *The relative nullity of complex
  submanifolds and the Gauss map*, Proceedings of the American Mathematical
  Society 144 (2016), 3565--3574.
  Stable URL: https://doi.org/10.1090/proc/13012

  Imported result: on the constant-rank locus of a Gauss map, the relative
  nullity distribution is autoparallel by the Codazzi equations; its leaves
  are locally totally geodesic.  Note 558 uses only this local statement for
  a holomorphic immersion into flat complex affine space, where the leaves
  are open subsets of affine linear spaces.  No completeness or global
  splitting theorem is used.
- Enrico Bombieri and Walter Gubler, *Heights in Diophantine Geometry*,
  Cambridge University Press, 2006, Chapters 1 and 2.

  Imported framework: the weighted product formula, local degrees, Weil
  heights, and functorial height growth under a finite morphism of curves.
  Note 554 uses these only to type the one-variable determinant ledger. It
  explicitly keeps the selected complex sheet as one weighted place and
  does not infer smallness of the full field norm from that one embedding.

- Charles A. Weibel, *The K-book: An Introduction to Algebraic K-theory*,
  Graduate Studies in Mathematics 145, American Mathematical Society, 2013,
  Sections III.6.3--III.6.5.
  Stable URL: https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.pdf

  Imported result: for a discrete valuation the boundary on `K_2` is the
  tame symbol, and for a Dedekind domain these local symbols occur in the
  localization sequence.  Notes 575--577 use this to distinguish a Milnor
  symbol whose de Rham two-form vanishes on an affine curve from its
  possibly nontrivial boundary units.  No injectivity of a regulator or
  transport from the boundary to the selected transcendental point is
  inferred.

- Patrick Brosnan and Gregory Pearlstein, *On the algebraicity of the zero
  locus of an admissible normal function*, Compositio Mathematica 149
  (2013), 1913--1962.
  Stable URL: https://arxiv.org/abs/0910.0628

  Imported result and boundary: the zero locus of an admissible normal
  function on a smooth complex algebraic variety is algebraic over `C`.
  Note 579 does not infer that this locus descends to the number field of
  the variation; a transcendental closed point on a curve is not excluded
  by complex algebraicity alone.

- Jeffrey D. Achter, Sebastian Casalaina-Martin, and Charles Vial, *Normal
  functions for algebraically trivial cycles are algebraic for arithmetic
  reasons*, Forum of Mathematics, Sigma 7 (2019), e36.
  Stable URL: https://arxiv.org/abs/1810.07404

  Imported result: for a smooth projective family and a fiberwise
  algebraically trivial cycle defined over `F`, the associated Abel--Jacobi
  normal function is algebraic and defined over `F`; its zero locus is
  defined over `F`.  In particular, vanishing at an `F`-very general point
  forces generic, hence identical, vanishing on an irreducible base.  Note
  579 uses no such conclusion for arbitrary higher `K_2` regulators.

- Johannes Sprang, *The algebraic de Rham realization of the elliptic
  polylogarithm via the Poincare bundle* (2018).
  Stable URL: https://arxiv.org/abs/1802.04996

  Imported scope: the universal vectorial extension `E^dagger` represents
  degree-zero rigidified lines with integrable connection, the universal
  Poincare bundle with connection is pulled back from `E x E^vee`, and the
  geometric logarithm sheaves are obtained by restriction to infinitesimal
  neighbourhoods of the zero section of `E^dagger`. Note 553 uses these
  constructions to distinguish the additive connection parameter from the
  elliptic point controlling the Kronecker divisor: placing `x` in the vector
  fibre changes the connection but cannot move the antidiagonal to
  `log(y)-x=0`.

- Matt Kerr, James D. Lewis, and Stefan Muller-Stach, *The Abel--Jacobi map
  for higher Chow groups*, Compositio Mathematica 142 (2006), 374--396;
  arXiv:math/0409116.
  Stable URL: https://arxiv.org/abs/math/0409116

  Imported scope: the higher-Chow regulator maps motivic cohomology to
  Deligne homology/cohomology with the motivic degree shift preserved. For a
  base symbol in `H_M^2(U,Z(2))`, this gives a degree-two Deligne class on
  `U`; it does not by itself supply a nontrivial degree-one normal-function
  value on each point of `U`.

- Herbert Gangl, Alexander B. Goncharov, and Andrey Levin, *Multiple
  polylogarithms, polygons, trees and algebraic cycles*, arXiv:math/0508066.
  Stable URL: https://arxiv.org/abs/math/0508066

  Imported result and boundary: the Totaro curve
  `C_a=[t,1-t,1-a/t]` has cubical boundary `[a,1-a]`, and the explicit
  double- and multiple-logarithm cycles have the corresponding decomposable
  lower-weight boundaries. Note 586 uses these formulas to distinguish an
  explicit relative polylogarithmic bounding chain from a closed
  fiberwise-homologically-trivial higher cycle. No value-zero statement is
  inferred from the iterated-integral differential formula.

- Jianqiang Zhao, *Variations of mixed Hodge structures of multiple
  polylogarithms*, arXiv:math/0302055.
  Stable URL: https://arxiv.org/abs/math/0302055

  Imported result and boundary: multiple logarithms, including the double
  logarithm, have explicit good unipotent mixed-Hodge--Tate variations with
  logarithmic integrable connections, integral unipotent monodromy, and
  canonical extensions at infinity. Note 590 uses the explicit
  weight-triangular period/connection structure. The bottom double-logarithm
  coordinate is a depth-two period and is not thereby a horizontal scalar
  quotient of the full variation.

- Sergey Fomin, Lauren Williams, and Andrei Zelevinsky, *Introduction to
  Cluster Algebras, Chapter 6: Cluster structures in commutative rings*,
  arXiv:2008.09189, especially Section 6.5.
  Stable URL: https://arxiv.org/abs/2008.09189

  Imported result and use: the coordinate ring for a maximal-unipotent
  quotient is generated by flag minors, with generalized Plucker relations.
  Note 593 applies the rank-three instance directly to the common right
  Heisenberg action on all node-value and Hermite-jet rows. In that instance
  the generators are the first-column entries, the first-two-column minors,
  and the full three-column minors.

- T. A. Springer, *Linear Algebraic Groups*, second edition, Progress in
  Mathematics 9, Birkhauser, 1998, Chapters 2 and 14.

  Imported framework: rational representations and Zariski closures of
  subgroups of unipotent algebraic groups, including additive and
  Heisenberg groups. Note 592 uses only the elementary consequence that a
  polynomial invariant under a lattice is invariant under its Zariski
  closure; the displayed invariant rings are then computed directly by
  locally nilpotent derivations.

- Donu Arapura, *The Leray spectral sequence is motivic*, Inventiones
  Mathematicae 160 (2005), 567--589; arXiv:math/0301140.
  Stable URL: https://arxiv.org/abs/math/0301140

  Imported framework: the Leray filtration and spectral sequence for an
  algebraic map are compatible with mixed Hodge structures and geometric
  realizations. Note 587 uses this compatibility to distinguish the base
  `(2,0)` piece from the normal-function `(1,1)` edge; it does not infer an
  inverse transgression between those pieces.

- Gregory Pearlstein and Christian Schnell, *The zero locus of the
  infinitesimal invariant*, arXiv:1207.6918 (2012).
  Stable URL: https://arxiv.org/abs/1207.6918

  Imported result and boundary: for an admissible normal function, the full
  directional zero locus of its infinitesimal invariant in the tangent
  bundle is Zariski constructible. On a compactification the proof realizes
  it as the zero locus of an algebraic coherent-sheaf section on the tangent
  bundle, built from filtered regular holonomic `D`-modules. The theorem does
  this for a polarizable integral variation pure of weight `-1`; it does not
  directly cover `R^1 pi_*Q(2)`, which has weight `-3`, or a coefficient with
  mixed weights `-3,-2`. It also does not produce a canonical scalar
  component or coherent quotient on the base. Note 588 proves separately
  that the open Section 3 linear-system argument extends under explicit
  strict algebraic filtered hypotheses, while refusing to infer an automatic
  compactified mixed-weight extension. The paper's theorem alone supplies
  neither that extension, arithmetic descent, nor the required component
  choices.

- Morihiko Saito, *Normal functions and spread of zero locus*, in Matt Kerr
  and Gregory Pearlstein (eds.), *Recent Advances in Hodge Theory: Period
  Domains, Algebraic Cycles, and Arithmetic*, Cambridge University Press
  (2016), 264--274; arXiv:1304.3923.
  Stable URL: https://arxiv.org/abs/1304.3923

  Imported result and boundary: an irreducible component of the zero locus
  of an admissible normal function is defined over an algebraically closed
  subfield `k subset C` of finite transcendence degree if that component has
  a `k`-rational point. Note 580 emphasizes that the selected generic point
  gives only the tautological choice `k=Qbar(b_0)^alg`, not descent to
  `Qbar`.

- Johann Bouali, *Complex vs etale Abel Jacobi map for higher Chow groups and
  algebraicity of the zero locus of etale normal functions*, preprint,
  arXiv:2211.15317v11 (2023).
  Stable URL: https://arxiv.org/abs/2211.15317

  Imported claim and boundary: for a smooth projective family over a field
  `k` of finite type over `Q` and a flat, fiberwise homologically trivial
  relative higher cycle, the preprint compares etale and complex
  Abel--Jacobi maps. Corollary 2(ii) states that a nonempty etale
  normal-function zero locus implies that the complex zero locus is defined
  over `kbar`. Note 580 records this only as a preprint theorem and does not
  apply it to Note 577: the mixed symbol is not yet such a relative cycle,
  its algebraic correction is not yet motivic, and a complex infinitesimal
  zero at `b_0` is not an etale value zero at an arithmetic point.

- Benjamin Bakker, Yohan Brunebarbe, Bruno Klingler, and Jacob Tsimerman,
  *Definability of mixed period maps*, Journal of the European Mathematical
  Society 26 (2024), 2191--2209; arXiv:2006.12403.
  Stable URL: https://arxiv.org/abs/2006.12403

  Imported result and boundary: period maps of admissible integral
  graded-polarized variations of mixed Hodge structure are definable in
  `R_an,exp`; as a consequence, zero loci of admissible normal functions are
  algebraic over `C`. This does not provide descent to the arithmetic field
  of definition.

- Spencer Bloch, *The moving lemma for higher Chow groups*, Journal of
  Algebraic Geometry 3 (1994), 537--568.

  Imported result: the localization theorem identifies the cone of the
  restriction of higher-cycle complexes to an open subscheme with the cycle
  complex supported on the complement. Note 585 applies its codimension-one
  long exact sequence to `H_M^2(U,Z(2))`; the boundary of a Milnor symbol is
  the packet of tame symbols in `H_M^1(D,Z(1))`.

- Jose Ignacio Burgos Gil, *Arithmetic Chow rings and Deligne--Beilinson
  cohomology*, Journal of Algebraic Geometry 6 (1997), 335--377.
  Stable preprint URL:
  https://archive.mpim-bonn.mpg.de/id/eprint/1127/1/preprint_1994_50.pdf

  Imported framework: Deligne--Beilinson cohomology is computed by the
  Deligne complex of logarithmic forms and satisfies the standard exact
  sequences relating Betti cohomology, the Hodge filtration, and periods.
  Note 585 specializes those sequences to a compact curve and a finite
  boundary, and defines relative Deligne cohomology by the mapping cone for
  the pair `(Bbar,D)`.

- Martin Bays, *SEAC from EAC modulo Schanuel: reduction to algebraic
  exponentials*, arXiv:2610.27963 (2026).
  Stable URL: https://arxiv.org/abs/2610.27963

  Imported scope and boundary: assuming the generalized Schanuel property,
  failure of strong exponential-algebraic closedness can be reduced to dense
  intersections with finitely generated graph subgroups whose exponential
  coordinates are algebraic. Note 595 compares its algebraic-exponential
  reduction with the matched character `e^c=q`; because Schanuel is an
  explicit hypothesis there, the result cannot supply the relative
  logarithm independence target needed to prove Schanuel.

- Fabrizio Barroero, Laura Capuano, Tangli Ge, and Francesco Tropeano,
  *Degeneracy loci and unlikely intersections in abelian schemes*,
  arXiv:2610.06518 (2026).
  Stable URL: https://arxiv.org/abs/2610.06518

  Imported mechanism and boundary: outside the degeneracy locus, bounded
  height, large Galois orbits, o-minimal counting, and mixed Ax--Schanuel
  give finiteness for intersections with flat subgroup schemes.  Note 602
  checks that the theorem would close the Schanuel cylinder only after an
  arithmetic period realization supplies an algebraic or finite-complexity
  image of the selected transcendental point.

- Ben Bakker, Jonathan Pila, and Jacob Tsimerman, *Periods in Families and
  Derivatives of Period Maps*, arXiv:2410.01248 (2024).
  Stable URL: https://arxiv.org/abs/2410.01248

  Imported mechanism and boundary: period and quasi-period function fields
  have the same algebraic closure as the corresponding Hodge-flag coordinates
  and their derivatives.  This is a function-field statement; it does not
  specialize the selected `log(q)` fibre to an algebraic point or supply a
  height/Galois-orbit lower bound, as recorded in Note 608.

- Cristiana Bertolin, *Schanuel conjecture for 1-motives*, arXiv:2509.08700
  (2026).
  Stable URL: https://arxiv.org/abs/2509.08700

  Imported boundary: ordinary toric Schanuel is equivalent to the
  Grothendieck--Andre period conjecture for a 1-motive without abelian part;
  the proved CM/torsion period cases do not supply the generic selected
  logarithmic fibre.  See Note 611.

- Shawn Krisman, *The product log(1+1/N) log(1+2/N) and rational conics
  through two logarithms*, Hexagon preprint 2611.00807v1 (2026), and
  *Products of two logarithms and arithmetic holonomy bounds*, Hexagon
  preprint 2611.00703v1 (2026).
  Stable URLs:
  https://hexagonmath.org/pdf/2611.00807v1,
  https://hexagonmath.org/pdf/2611.00703v1

  Imported mechanism and boundary: two-level Hermite--Padé/Rodrigues forms,
  creative-telescoping recurrences, characteristic-root certificates, and
  arithmetic holonomy produce explicit irrationality ranges for products of
  nearby logarithms.  The endpoint `log(2)log(3)` remains open because the
  decay-versus-denominator margin is below one; Note 604 translates this
  margin requirement to the relative RLI-2 target.

- Gal Binyamini, Noriko Hirata-Kohno, Makoto Kawashima, and Yuval Salant,
  *Counting Theorems for Algebraic Relations*, arXiv:2604.15189 (2026).
  Stable URL: https://arxiv.org/abs/2604.15189

  Imported theorem and boundary: for a compact trajectory of a number-field
  polynomial vector field satisfying the arithmetic `D`-property, relation
  points lying on `k`-dimensional varieties of bounded degree and height are
  covered by polynomially many exponentially small disks when
  `k<sqrt(n)-1`. Note 729 constructs, from a hypothetical algebraic value of
  `log(2)log(3)`, a reduced three-dimensional trajectory satisfying the
  structural hypotheses; the needed pair `(n,k)=(3,1)` lies strictly outside
  the proved range.

- Mohammadreza Mohajer, *Rational Elliptic Period Relations Across
  Realizations: Complex Lattices, Local p-adic Periods, and Drinfeld
  Modules*, arXiv:2611.25399 (2026).
  Stable URL: https://arxiv.org/abs/2611.25399

  Imported theorem and boundary: degree-`D` relations among local
  filtration-one comparison entries are detected modulo `t^(D+1)`.
  Proposition 10.4 states truncated local relations as sufficient extra
  compatibility, while Example 10.5 shows that transporting cycles through
  an arbitrary embedding of a finitely generated complex coefficient field
  need not preserve even a holomorphic period relation. Notes 728--729 use
  these two facts to separate finite local detection from the still-open
  cross-realization zero transfer.

- Mathilde Herblot, *Algebraic points on meromorphic curves*,
  arXiv:1204.6336 (2012).
  Stable URL: https://arxiv.org/abs/1204.6336

  Imported theorem and boundary: a family of one-dimensional
  `alpha_j`-arithmetic formal germs of residue degrees `d_j`, uniformized
  with total order `rho` and Zariski closure dimension `r>1`, satisfies
  `sum 1/(alpha_j d_j) <= (r/(r-1))rho`. For the reciprocal exponential
  curve of Note 729 this degree sum would diverge, but the germ at each
  algebraic Kummer image point has transcendental tangent slope proportional
  to `log(3)/log(2)`, so the required arithmetic formal germ is absent
  already at first order.
# Recent total-positivity and Bessel structures used in Notes 745--749

- Steven N. Karp, *Wronskians, total positivity, and real Schubert
  calculus*, arXiv:2110.02301.
  Stable URL: https://arxiv.org/abs/2110.02301

  Imported scope: characterizations of polynomial Markov/ECT flags by
  Wronskian nonvanishing and total positivity.  The reciprocal functions are
  not polynomials, so the theorem supplies the flag model, not their missing
  all-degree nonvanishing.

- Victor Buchstaber and Alexey Glutsyuk, *Total positivity, Grassmannian and
  modified Bessel functions*, arXiv:1708.02154.
  Stable URL: https://arxiv.org/abs/1708.02154

  Imported scope: strict total positivity for specified matrices of modified
  Bessel values.  Note 745 independently proves the product-kernel positivity
  it uses; the paper does not cover the independently translated supports and
  boundary atoms in the reciprocal measures.

- Lun Zhang, *Mixed type multiple orthogonal polynomials associated with the
  modified Bessel functions and products of two coupled random matrices*,
  arXiv:1605.01899.
  Stable URL: https://arxiv.org/abs/1605.01899

  Imported scope: existence, explicit formulas, and differential/recurrence
  structure for mixed systems built from common-support `I` and `K` Bessel
  weights.  This is a structural comparison only; its hypotheses do not match
  the shifted half-lines of Note 745.

- Manuel Manas, *Bessel-Like Multiple Orthogonal Polynomials of Mixed Type*,
  arXiv:2608.00781.
  Stable URL: https://arxiv.org/abs/2608.00781

  Imported scope: reciprocal-Gamma moments, near-diagonal normality,
  Gamma--Vandermonde determinants, and Christoffel bidiagonal factorization
  for a unit-circle/Exton multiple-Bessel system.  Notes 745 and 749 use it as
  a model for an eventual whole-sum factorization; it does not establish AT
  perfectness for `exp(kappa/log(1+X))` or its translated atomic measures.

# Confluent Vandermonde bounds used in Note 753

- Walter Gautschi, *On inverses of Vandermonde and confluent Vandermonde
  matrices*, Numerische Mathematik 4 (1962), 117--123.
  Stable URL: https://gdz.sub.uni-goettingen.de/download/pdf/PPN362160546_0004/PPN362160546_0004.pdf#page=124

  Imported scope and boundary: explicit Hermite-interpolation formulas and
  inverse-norm estimates for confluent Vandermonde matrices. Applied after
  absolute values, their products over inverse node separations are
  exponential in our total multiplicity and do not prove a polynomial cusp
  radius.

- Dmitry Batenkov, *On the norm of inverses of confluent Vandermonde
  matrices*, arXiv:1212.0172.
  Stable URL: https://arxiv.org/abs/1212.0172

  Imported scope and boundary: a row-wise upper bound for general confluent
  inverse matrices in terms of separation and multiplicity. It confirms that
  a black-box inverse norm loses the triangular connected cancellation; Note
  753 instead targets traces after summing the equispaced levels.

# Generalized Wronskians and Schur calculus used in Notes 754--757

- Alin Bostan and Philippe Dumas, *Wronskians and linear independence*,
  American Mathematical Monthly 117 (2010), 722--727; arXiv:1301.6598.
  Stable URL: https://arxiv.org/abs/1301.6598

  Imported scope: the leading monomial of an analytic Wronskian is the
  Wronskian of the leading monomials, whose coefficient is a Vandermonde.
  This supports the cusp alternant division but does not give a quantitative
  remainder bound.

- Letterio Gatto and Inna Scherbak, *Linear ODEs, Wronskians and Schubert
  Calculus*, Moscow Mathematical Journal 12 (2012), 275--291;
  arXiv:1310.3345.
  Stable URL: https://arxiv.org/abs/1310.3345

  Imported scope: generalized Wronskians are Schur operations on the ordinary
  Wronskian and satisfy Giambelli and Pieri formulae. Note 757 imports the
  add-one-box organization; the required norm bound for our regularized cusp
  edge weights is new and is not asserted by the paper.

- Luis Angel Gonzalez-Serrano and Egor A. Maximenko, *Bialternant formula for
  Schur polynomials with repeating variables*, arXiv:2312.15680.
  Stable URL: https://arxiv.org/abs/2312.15680

  Imported scope: a confluent bialternant quotient for repeated variables.
  It supplies the correct algebraic language for the triangular repeated
  nodes; it does not by itself bound the cusp deformation coefficients.

# Farey distribution used in Note 763

- Shigeru Kanemitsu, *Some Sums involving Farey fractions*, RIMS Kokyuroku
  958 (1996), 14--22.
  Stable URL: https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/0958-3.pdf

  Imported scope: parametrization of consecutive Farey denominators and
  weighted sums over the Farey triangle. Note 763 uses the standard region
  `0<x,y<=1, x+y>1` and coprime density.

- Florin P. Boca, Radu N. Gologan, and Alexandru Zaharescu, *On the index of
  Farey sequences*, Quarterly Journal of Mathematics 53 (2002), 377--391.
  Stable URL: https://academic.oup.com/qjmath/article-abstract/53/4/377/1537634

  Imported scope: asymptotic distribution via the area-preserving Farey
  triangle map. For a shrinking interval the route additionally needs the
  uniform incomplete-Kloosterman error; Note 763 does not treat a fixed-window
  asymptotic as automatically uniform.

# S-unit gcd bounds audited in Note 767

- Yann Bugeaud, Pietro Corvaja, and Umberto Zannier, *An upper bound for the
  G.C.D. of `a^n-1` and `b^n-1`*, Mathematische Zeitschrift 243 (2003),
  79--84.  DOI: https://doi.org/10.1007/s00209-002-0449-z

  Imported scope: for fixed multiplicatively independent integers `a,b`,
  `log gcd(a^n-1,b^n-1)=o(n)`.  This is a same-exponent, ineffective
  Subspace-Theorem estimate; it does not directly control independently
  varying exponents or growing valuation weights.

- Pietro Corvaja and Umberto Zannier, *A lower bound for the height of a
  rational function at S-unit points*, Monatshefte fuer Mathematik 144
  (2005), 203--224; arXiv:math/0311030.
  Stable URL: https://arxiv.org/abs/math/0311030

  Imported scope: generalized gcd/height estimates for points in a finitely
  generated multiplicative group outside a proper algebraic exceptional set.

- Aaron Levin, *Greatest common divisors and Vojta's conjecture for blowups
  of algebraic tori*, Inventiones Mathematicae 215 (2019), 493--533.
  DOI: https://doi.org/10.1007/s00222-018-0831-z

  Imported scope: multivariable gcd bounds for coprime polynomials evaluated
  on finitely generated `S`-unit groups, outside finitely many proper torus
  translates.  Note 767 applies this only to the fixed polynomials `X-1` and
  `Y-1`; the source does not supply the growing multiplicity-weighted packet
  estimate required there.

# Relative exponential periods used in Note 783

- Ben Snodgrass, *Periods of E-operators*, arXiv:2608.06005v2 (2026).
  Stable URL: https://arxiv.org/abs/2608.06005

  Imported scope: rapid-decay cohomology for E-operator connections and a
  cyclotomic rational structure under the paper's sector hypothesis.  This
  gives a rational period carrier, not a canonical integral lattice or a
  specialization-height theorem.

- Christopher D. Long and Antoine-Auguste Le Blanc, *Relative Exponential
  Fixed Parts and Functional Periods: An Exponential Nori--Ayoub Theorem*,
  Hexagon preprint 2612.00056v1 (2026).
  Stable URL: https://hexagonmath.org/2612.00056v1

  Imported scope and caution: Proposition 3.20 states a horizontal tensor
  comparison between the chosen rapid-decay and algebraic fibres; Theorem
  1.4 is a functional-period injectivity statement.  The paper explicitly
  excludes numerical relations created by specialization, works over
  `Qbar` after complexification rather than with integral jet lattices, and
  reports that its text is primarily AI-generated without independent
  refereeing or formal verification.  Note 783 therefore uses it to identify
  a candidate carrier and not as proof of the missing arithmetic theorem.

- Marco Hien and Céline Roucairol, *Integral representations for solutions
  of exponential Gauss--Manin systems*, Bulletin de la Société Mathématique
  de France 136 (2008), 505--532.
  Stable URL: http://www.numdam.org/item/BSMF_2008__136_4_505_0/

  Imported scope: relative rapid-decay integrals give horizontal solutions
  of exponential Gauss--Manin systems.  The word "integral" in the title
  means integral representation; it does not assert a `Z`-lattice with
  uniform Fitting control.

# Fourier--Laplace and theta periodization used in Note 791

- Andrea D'Agnolo and Masaki Kashiwara, *A microlocal approach to the
  enhanced Fourier--Sato transform in dimension one*, Advances in Mathematics
  339 (2018), 1--59; arXiv:1709.03579.
  Stable URL: https://arxiv.org/abs/1709.03579

  Imported scope: the stationary-phase theorem transports exponential factors
  under Fourier--Laplace transform by Legendre transform.  Note 791 uses this
  only to confirm that Fourier transform preserves, rather than erases, the
  linear/quadratic phase mismatch; the elementary Weyl-algebra cases are
  proved directly in the note.

- Kiyoshi Takeuchi, *Fourier transforms of irregular holonomic D-modules,
  singularities at infinity of meromorphic functions and irregular
  characteristic cycles*, arXiv:2211.04113.
  Stable URL: https://arxiv.org/abs/2211.04113

  Imported scope: a higher-dimensional stationary-phase description of
  exponential factors and irregularities of Fourier transforms.  It does not
  supply the integer-lattice periodization or the circuit coefficient map.

- Dario Beraldo, *Loop group actions on categories and Whittaker invariants*,
  arXiv:1310.5127, Section 5.1.
  Stable URL: https://arxiv.org/abs/1310.5127

  Imported scope: Fourier transform as pull--tensor--push with the exponential
  pairing kernel and the identity that the pushed-forward kernel is a delta
  object.  Note 791 specializes this formalism to the explicit rank-one Weyl
  modules; it does not infer an elliptic Poincare kernel from the affine one.

# Legendre monodromy used in Note 793

- Jakob Stix, *On birational sections with local conditions*, Journal fuer
  die reine und angewandte Mathematik 726 (2017), 1--34;
  arXiv:1203.3236, Lemma 16.
  Stable URL: https://arxiv.org/abs/1203.3236

  Imported scope: the explicit topological Legendre monodromy matrices around
  `0` and `1`.  Note 793 derives Zariski density from their two opposite
  unipotent logarithms and then uses the elementary finite-index pullback
  argument; no arithmetic equidistribution theorem is imported.

# Elliptic Fourier--Mukai transform used in Note 795

- Shigeru Mukai, *Duality between `D(X)` and `D(Xhat)` with its application
  to Picard sheaves*, Nagoya Mathematical Journal 81 (1981), 153--175.
  Stable URL: http://projecteuclid.org/euclid.nmj/1118786312

  Imported scope: the Poincare-kernel derived equivalence and its square
  formula.  Note 795 uses the elliptic specialization
  `Phi_P(O_E)=k(0)[-1]`; the subsequent circuit pullback and Fitting
  calculation are proved directly.

- Ugo Bruzzo, Giovanni Marelli, and Filippo Pioli,
  *A Fourier transform for sheaves on Lagrangian families of real tori*,
  arXiv:math/0105196, Proposition 3.5.
  Stable URL: https://arxiv.org/abs/math/0105196

  Imported scope: a rank-one flat local system on a torus is WIT in top
  degree and transforms to the skyscraper at its dual point.  For elliptic
  fibres this is degree one.  The source supplies no claim about a second
  circuit Fitting incidence.

# Relative cubic Airy Dwork theory used in Note 802

- C. Douglas Haessig, *L-functions of symmetric powers of cubic exponential
  sums*, arXiv:math/0608521v4, especially Sections 2.3, 2.4, and 3.1.
  Stable URL: https://arxiv.org/abs/math/0608521

  Imported scope: the splitting function
  `theta(t)=exp(pi(t-t^p))`, the cochain Frobenius
  `alpha=psi_x F`, its right inverse `alpha^(-1)=F^(-1)Phi_x`, the
  commutation relation with `D_a`, freeness of primitive Airy cohomology on
  `[x],[x^2]`, and the cubic fibre slopes.  Note 802 adds the marked-point
  mapping cone and proves its strict endpoint Frobenius directly; Haessig
  does not assert the integral primitivity of that new relative return row.

- Alan G. B. Lauder and Daqing Wan, *Computing Zeta Functions of
  Artin--Schreier Curves over Finite Fields*, LMS Journal of Computation and
  Mathematics 5 (2002), DOI: 10.1112/S1461157000000681, Lemma 7.
  Stable URL:
  https://www.cambridge.org/core/journals/lms-journal-of-computation-and-mathematics/article/computing-zeta-functions-of-artinschreier-curves-over-finite-fields/C5764A39354E5BA3C63463BBA742CFF7

  Imported result for Note 860: if
  `theta(t)=exp(pi(t-t^p))=sum lambda_m t^m` with
  `ord_p(pi)=1/(p-1)`, then
  `ord_p(lambda_m)>=(p-1)m/p^2`.  Hence
  `v_pi(lambda_m)>=(p-1)^2m/p^2`.  For odd `p`,
  `theta(t)^(-1)=theta(-t)`, so the identical estimate applies to the
  inverse splitting kernel used in the marked return calculation.

# Relative exponential functional periods used in Note 812

- Christopher D. Long and Antoine-Auguste Le Blanc, *Relative Exponential
  Fixed Parts and Functional Periods: An Exponential Nori--Ayoub Theorem*,
  arXiv:2612.00056v1 (November 2026).
  Stable URL: https://hexagonmath.org/2612.00056v1

  Imported scope: the relative exponential Nori category, the fixed-part
  theorem for algebraic horizontal sections, and injectivity of the generic
  relative formal exponential-period map after constant-period relations.
  The paper explicitly separates generic functional relations from new
  numerical relations after algebraic specialization.  Note 812 uses this
  separation as a no-go for a generic horizontal theta-to-exponential
  Yoneda bridge; it does not import any numerical specialization theorem.

# Syntomic normalization target used in Note 815

- Jan Nekovář and Wiesława Nizioł, *Syntomic cohomology and regulators for
  varieties over p-adic fields*, arXiv:1309.7620.
  Stable URL: https://arxiv.org/abs/1309.7620

  Imported scope: syntomic cohomology as a filtered Frobenius mapping fiber,
  its crystalline/de Rham and étale period morphisms, and the compatibility
  needed to regard a Tate-period normalization as a line-valued comparison
  datum.  The paper does **not** provide the marked Airy integral lattice or
  the theta-to-circuit Fitting identification required here.

# Fixed-prime Dwork algebraization used in Note 816

- Daniel Caro and David Vauclair, *Dwork modules and p-adic Fourier transform*,
  arXiv:1607.04852.
  Stable URL: https://arxiv.org/abs/1607.04852

  Imported scope: for a fixed additive character, the Dwork parameter
  \(\pi_\psi\) is algebraic and satisfies \(\pi_\psi^{p-1}=-p\) in the
  prime-field case; the Dwork module and Frobenius structure are defined over
  the corresponding local coefficient field.  Note 816 uses this only for
  finite algebraic truncations; it does not assume an untruncated p-adic
  analytic evaluation is a global algebraic number.

# Hypergeometric confluence audited in Note 823

- Masaaki Yoshida, *Construction of a Moduli Space of Gauss Hypergeometric
  Differential Equations*, Funkcialaj Ekvacioj 24 (1981), 1--10.
  Stable URL:
  https://fe.math.kobe-u.ac.jp/FE/FE_pdf_with_bookmark/FE21-30-en_KML/fe24-001-010/fe24-001-010.pdf

- Keiji Matsumoto, *Intersection Numbers for 1-Forms Associated with
  Confluent Hypergeometric Functions*, Funkcialaj Ekvacioj 41 (1998),
  291--308.
  Stable URL: https://da.lib.kobe-u.ac.jp/da/kernel/0100500015/0100500015.pdf

  Imported scope: Gauss hypergeometric equations admit confluent degenerations
  including Airy-type twisted de Rham systems. Note 823 derives the specific
  simple-turning-point scale and its p-adic denominator directly; neither
  source asserts the integral cancellation required by the present route.

# Factorial Hankel determinant used in Note 951

- Karen Habermann, *An explicit formula for the inverse of a factorial
  Hankel matrix*, arXiv:1808.02880; Australasian Journal of Combinatorics
  79 (2021), 250--255.
  Stable URL: https://arxiv.org/abs/1808.02880

- Christian Krattenthaler, *Advanced Determinant Calculus*, Seminaire
  Lotharingien de Combinatoire 42 (1999), Article B42q.
  Stable URL: https://www.mat.univie.ac.at/~kratt/artikel/detsurv.html

  Imported scope: reciprocal-factorial Hankel matrices have explicit product
  determinants and inverses. Note 951 still needs an internal block reduction
  from its paired truncated-exponential evaluation matrix to two such Hankel
  factors; the references do not supply that circuit-specific reduction.
# Period-thickened Kummer jets used in Note 2055

- Jean-Marc Fontaine, *Le corps des periodes p-adiques*, Asterisque 223
  (1994), 59--101, especially Sections 1.4--1.5 and 4.2--4.3.
  Stable URL: https://www.numdam.org/item/AST_1994__223__59_0/

  Imported result and boundary: a compatible cyclotomic system maps
  injectively to `B_dR^+` by `epsilon -> log[epsilon]=t`; `t` is a
  uniformizer and its class modulo `t^2` is the compatible logarithmic
  differential.  Compatible Kummer branches differ by an integral multiple
  of `t`.  This constructs the period-ring branch jet, but does not transport
  an arbitrary complex numerical polynomial relation into that realization.

- Annette Huber and Stefan Mueller-Stach, *On the relation between Nori
  motives and Kontsevich periods*, arXiv:1105.0865.
  Stable URL: https://arxiv.org/abs/1105.0865

  Imported result and boundary: formal periods form a motivic torsor, while
  injectivity of numerical evaluation is a period-conjectural input.  Note
  2055 uses this only to identify the missing cross-realization bridge; it
  does not assume the conjecture unconditionally.
