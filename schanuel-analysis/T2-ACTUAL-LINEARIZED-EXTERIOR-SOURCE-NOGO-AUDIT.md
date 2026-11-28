# T2 actual linearized exterior source: universal linearization and no-go audit

Date: 2026-11-27

## 1. Verdict

The quadratic Pluecker state can be represented linearly after replacing its
input by a tensor, symmetric-square, or divided-power source.  It cannot be
obtained from the original raw additive coefficient source by a based linear
map into any such enlarged source.

This distinction closes the ambiguity in the phrase "linearized exterior
resolution."  For the actual pair state,

```text
beta(x,y)=x wedge y,
```

there is a universal linear map

```text
beta_bar:V tensor V -> wedge^2 V.
```

But the required lift `(x,y) -> x tensor y` is the Segre map and is not
additive.  Likewise a quadratic state `q(u)=A u wedge B u` factors through
`Sym^2 U` or the integral divided power `Gamma^2 U`, but the Veronese/divided
power lift of `u` is a quadratic law, not a homomorphism of free abelian
groups.

Consequently no enlargement by free generators, fixed linear relations,
Koszul terms, or positive complement can produce a diagram

```text
F_raw --S_linear--> F_ext --A_linear--> wedge^2 V
```

whose composite is the nonzero pointwise Pluecker state on all of `F_raw`.
If both arrows are based linear, their composite has degree one; the desired
state has degree two.

There is also an exact metric and owner obstruction.  Pulling a positive
seven-layer Gram through a quadratic state gives a quartic energy, not a
Gram on `F_raw`.  Scaling the raw input by the owner `3` scales the Pluecker
state by `9`, whereas a constant-preserving based source map scales by `3`.
Thus the monomial enlargement cannot preserve the augmented endpoint owner.

```text
TENSOR / SYMMETRIC / DIVIDED-POWER LINEARIZATION     EXISTS
LINEAR LIFT FROM THE ORIGINAL ADDITIVE SOURCE         IMPOSSIBLE
FIXED FREE KOSZUL RESOLUTION REPAIRS THE LIFT          FALSE
POSITIVE COMPLEMENT CONVERTS QUARTIC ENERGY TO GRAM    FALSE
OWNER a=3 PRESERVED BY QUADRATIC LIFT                  FALSE
DETERMINANT-LINE EXTERIOR CHAIN                        REMAINS VALID
FULL-SOURCE SEVEN-LAYER WEIGHTED GRAM                  NOT CONSTRUCTED
SCHANUEL PROVED                                        FALSE
```

## 2. Universal linearizations that do exist

Let `V` be a free module.  Alternation gives the integral linear map

```text
Alt:V tensor V -> wedge^2 V,
Alt(x tensor y)=x wedge y.                            (2.1)
```

The original bilinear map is the composite of (2.1) with

```text
sigma:V direct-sum V -> V tensor V,
sigma(x,y)=x tensor y.                               (2.2)
```

Equation (2.2) is not additive.  Indeed

```text
sigma((x,0)+(0,y))=x tensor y,
sigma(x,0)+sigma(0,y)=0.                             (2.3)
```

For a single raw variable `u in U`, suppose the two state vectors are linear
functions `A u` and `B u`.  Then

```text
q(u)=A u wedge B u                                  (2.4)
```

is a homogeneous quadratic law.  Over a field it factors uniquely through a
linear map on `Sym^2 U`.  Over `Z`, the correct universal object for arbitrary
quadratic laws is the divided-power module `Gamma^2 U`.  In a based rank-two
example,

```text
gamma_2(a e_1+b e_2)
 =a^2 gamma_2(e_1)+ab(e_1 e_2)+b^2 gamma_2(e_2).     (2.5)
```

The right side makes the linearized monomial coordinates explicit, but it
also makes nonadditivity and quadratic scaling explicit:

```text
gamma_2(nu)=n^2 gamma_2(u).                          (2.6)
```

Thus tensor, symmetric, and divided-power constructions linearize the
*polynomial law*.  They do not supply the based linear source map required by
the actual T2--T4 endpoint diagram.

## 3. Enlargement theorem and exact no-go

Let `F,E,W` be modules over an infinite integral domain, let

```text
S:F -> E,       A:E -> W
```

be linear, and let `q:F->W` be homogeneous of degree `d>1`.  If

```text
A S(u)=q(u) for every u in F,                         (3.1)
```

then `q=0`.  Indeed linearity and homogeneity give, for every integer `n`,

```text
n A S(u)=A S(nu)=q(nu)=n^d q(u).                    (3.2)
```

Taking `n=2` forces `(2^d-2)q(u)=0`; torsion-freeness forces `q(u)=0`.

The theorem is independent of the rank of `E`, the number of auxiliary
generators, and the number of fixed linear relations.  Passing to the
homology or cokernel of a fixed linear complex does not help: the quotient
map is linear, so the observable class of `A S` remains linear.  Therefore a
fixed free Koszul resolution can represent exterior algebra identities, but
it cannot make the parameter-dependent Segre/Veronese lift additive.

The universal Koszul complex over the polynomial ring is not a counterexample.
Its differential contains the coordinate variables.  After specialization
at `u`, one obtains a family of differentials `d_u`; one has not produced a
single based `Z`-linear map out of the original coefficient lattice.  Treating
all monomials as independent generators returns to `Sym^2 F` or `Gamma^2 F`
and again loses the linear lift.

For the actual Pluecker pair, nonzeroness is elementary: independent `x,y`
have `x wedge y !=0`.  Any route intended to reach a nonzero bottom closure
must retain such a nonzero state.  Hence (3.1) cannot hold for the current
pair-to-seven-layer assignment.

## 4. Metric and joint-frame obstruction

Let `H>0` be the seven-layer Gram and let `C:F->K` be any linear complement
factor.  The natural proposed energy on the raw source is

```text
E(u)=q(u)^T H q(u)+||Cu||^2.                         (4.1)
```

Under integer scaling,

```text
E(nu)=n^4 q(u)^T H q(u)+n^2||Cu||^2.                (4.2)
```

If (4.1) were `u^T G u` for a fixed Gram `G`, it would instead scale by
`n^2`.  Comparing at `n=2` forces `q(u)^T Hq(u)=0`, hence `q(u)=0`.  Thus no
positive complement cancels the degree-four term.  The same conclusion
follows from the parallelogram identity: a nonzero Pluecker energy generally
violates it.

One may put a positive Gram on `Gamma^2 F` and add a complement there.  That
gives a valid joint-frame problem on the enlarged monomial lattice.  Its
pullback along `gamma_2` is quartic and cannot be written

```text
G_actual=S^T G_ext S
```

for a based linear `S`.  Nor can it satisfy a scale-uniform comparison with
`||u||^2`: the ratio of its visible energy to `||u||^2` grows like `n^2`
along `nu`.  Therefore this construction does not close the actual global
Gram condition audit.

## 5. Owner and evaluation incompatibility

The augmented endpoint comparison requires a linear source map and leaves
the scalar owner coordinate unchanged:

```text
T [M|-E]=[D|-e] diag(S,1).                           (5.1)
```

On a linear source line, multiplying a representative by the primitive owner
`a=3` multiplies its image by `3`.  A degree-two monomial lift instead obeys

```text
gamma_2(3u)=9 gamma_2(u).                            (5.2)
```

Before the central defect, a fourth exterior power has degree four in a
simultaneously scaled frame and produces an even larger mismatch.  These are
not finite changes of basis or denominator charges; they change the degree of
the owner action.  Rescaling by `1/3` at this one value would fail for other
integer multiples, break integrality, and still not make the lift additive.

Thus a quadratic monomial source cannot be inserted into (5.1) while
claiming preservation of the existing `a=3` consumer.  The already proved
rank-one target shear fixes `E` and does not alter this conclusion.

## 6. What remains viable

Two routes remain mathematically well typed.

First, retain the actual exterior determinant-line chain

```text
det S_top -> wedge^4 Q^10 -> wedge^2 Q^10 -> ... -> Q.
```

It is linear because its source is already an exterior line.  Its varying
metric telescope is exact.  It does not contain the transverse raw
coefficient directions and therefore cannot by itself define a positive
full-source Gram or the T4 pullback.

Second, construct a genuinely linear raw assembly using vector states and
equation residuals, equip those linear fibres with a positive Gram, and prove
a separate determinant/exterior comparison theorem for the one line consumed
at the endpoint.  Such a theorem need not identify raw vectors pointwise with
their Pluecker monomials.  It must instead compare determinant-line energy,
preserve the augmented owner/evaluation diagram, and provide a joint-frame
bound on the actual raw source.

A tangent or first-variation linearization of the Pluecker map is also
linear, but it is only infinitesimal around a chosen base plane and does not
equal the global state.  It cannot serve as the exact all-source endpoint
map without a separately bounded nonlinear remainder, which is absent.

Accordingly the previous placeholder "based linearized exterior source" is
now narrowed:

```text
ruled out:
  any exact pointwise Segre/Veronese/Koszul lift from F_raw by based linear
  maps, with the seven-layer Gram pulled back as a source Gram;

still possible but unconstructed:
  a linear vector/residual full-source Gram plus a determinant-line comparison,
  or a new endpoint whose native additive source is already exterior and whose
  relation to the actual T4 source is proved without a pointwise monomial lift.
```

## 7. Exact checker

Run

```powershell
python computations/check_t2_actual_linearized_exterior_source_nogo.py
```

The checker verifies the tensor alternation factorization, Segre
nonadditivity, symmetric/divided-power factorization of a nonzero quadratic
Pluecker example, the scaling no-go, failure of the parallelogram identity,
quartic metric scaling, and the owner `3 -> 9` mismatch.  It also anchors the
valid determinant-line alternative and the existing raw-source type boundary.

