# Groebner--Morse controlled-contraction transfer

Date: 2026-11-26

## 1. Status and purpose

This note extracts a proof methodology from three resolution paradigms and
connects it to the BIR--Hasse contraction supplier.  The companion theorem
`T4-BIR-HASSE-CONTRACTION-EXISTENCE.md` now proves existence for the
localized relation factor of a fixed monic, `t`-saturated Rees/Schreyer
package.  This note is not an existence proof for the complete integral
four-face endpoint.  Its output is a conditional, quantitative theorem whose
hypotheses can be checked in the actual forward-closed bases.

The relevant literature supplies three distinct operations:

1. Seiler derives Taylor resolutions by repeated Schreyer steps and relates a
   contracting homotopy to Groebner normal forms; this is an explicit source
   of a based homotopy for monomial ideals.
2. Joellenbeck--Welker extend discrete Morse reduction to free chain complexes
   over a ring; a matched edge is cancellable only when its coefficient is a
   unit in the chosen coefficient ring.
3. Dotsenko--Khoroshkin use a monomial replacement, construct its combinatorial
   resolution, and then deform the differential to the nonmonomial object.

Homological perturbation is the composition law joining these operations: a
small filtration-lowering perturbation converts the associated-graded
contraction into a contraction for the actual differential.  None of the
references by itself supplies the integral denominator, height, Hasse halo,
or four-face compatibility required here.

Primary sources:

- https://arxiv.org/abs/math/0208246
- https://arxiv.org/abs/math/0501179
- https://arxiv.org/abs/0912.4895
- https://doi.org/10.1007/s40062-024-00356-3

## 2. Six-stage supplier

For the normalized nonconstant endpoint complex `E_N`, use the following
stages without changing bases between stages.

```text
fixed localized Schreyer data
  -> associated-graded monomial complex
  -> acyclic unit matching / normal-form contraction h_0
  -> path-sum denominator and height ledger
  -> finite filtration-lowering perturbation H_L
  -> Hasse and signed four-face compatibility audit.
```

The method separates four objects that must not be conflated:

- the leading monomial complex;
- the actual fixed-prime relation complex;
- the localized coefficient ring in which matching weights are units;
- the original integral lattice in which the finite charge is computed.

## 3. Quantitative path theorem

Let `C` be a finite based complex over `Z[1/D_p]`.  Suppose its directed
Morse graph has an acyclic matching and every matched coefficient is an
`S`-unit whose inverse denominator divides `D_p^s`.  Assume every alternating
gradient path has length at most `ell`, at most `b` continuations leave each
vertex, and every unmatched or inverse-matched edge has absolute weight at
most `W` after multiplying by `D_p^s`.

The standard path formulas for inclusion, projection, and homotopy are finite.
After clearing at most `s ell` matched inverses, their column one-norms obey

```text
||h_0||_1 <= (ell+1) b^ell W^ell,
den(h_0) divides D_p^(s ell).                         (3.1)
```

This is only a conservative path bound; cancellations can improve it.  Its
important feature is that the exponent is controlled by maximal path length,
not by the number of cells or a determinant of the whole relation block.

For the intended fixed-resolution windows it is sufficient to prove

```text
ell=O_p(A),
log(b+1)+log(W+1)+s log(D_p+1)=O_p(log(A+B+2)).       (3.2)
```

Then `log(1+||h_0||_1)=O_p(A log(A+B+2))`, which is
subcritical for the current Roy scaling.  The same estimate must hold in the
original shift-correct, forward-closed bases; an abstract minimal resolution
or an unbounded change of basis does not satisfy (3.2).

## 4. Perturbation theorem

Suppose after a single denominator normalization the graded differential and
homotopy satisfy

```text
d_0 h_0+h_0 d_0=D_0 id,                              (4.1)
```

and write the actual differential as `d=d_0+delta`.  If `delta h_0` strictly
lowers a filtration of length `L`, then

```text
H_L=sum_(n=0)^(L-1) (-1)^n D_0^(L-1-n)
                         h_0(delta h_0)^n,            (4.2)
d H_L+H_L d=D_0^L id.                                (4.3)
```

The series is finite; there is no convergence assumption.  It gives

```text
log(1+||H_L||_1)
 <= log(L+1)+L[log(D_0+1)+log(1+||h_0||_1)
                            +log(1+||delta||_1)].     (4.4)
```

Equation (4.3) is the required constructive Bockstein null-homotopy.  It
charges one filtration exponent `D_0^L`; it does not permit a separate copy
for every jet, Betti cell, Hasse layer, or four-face cell.

There is an essential budget qualification.  If `D_0` is already the
level-`T` clearing factor, then `D_0^L` can have quadratic logarithmic cost.
The filtered model

```text
h_0(e_s)=D^(-s)f_s,       eta(f_s)=e_(s-1)
```

has a finite Neumann series but accumulates
`D^(T(T+1)/2)`.  Hence strict filtration lowering proves finiteness, not a
linear denominator budget.  A perturbative application additionally needs a
single path-summability potential bounding total negative valuation by
`O(T)`.  For pure Hasse prolongation, the direct connection-Hasse functor of
the companion theorem avoids this repeated clearing altogether.

## 5. Applicability matrix

| Input family | Base contraction | Perturbation | Integral height | Current status |
|---|---|---|---|---|
| Principal coordinate prime | explicit two-term matching | triangular | polynomial | checked prototype |
| Monomial ideal/Taylor complex | normal-form or Morse path formula | optional | conditional on path ledger | literature-backed conditional |
| Supplied tangent complete intersection | Koszul contraction | finite lower filtration | polynomial under supplied stencil | conditional supplier available |
| Fixed monic localized Rees/Schreyer relation factor | standard-monomial/Schreyer division | direct connection-Hasse | `L(T)=O_p(T)` | closed on stated input |
| Arbitrary fixed prime without emitted monic package | abstract resolution existence only | formal deformation only | no same-basis path/weight proof | open |
| Full Hasse four-face endpoint | functorial lift after base identity | finite if halo closes | adjacency and evaluation still required | open |

The last two rows are the remaining Gate G obligations.  Primality alone does
not emit the required monic package, imply tangent stability under the Roy
derivation, construct an acyclic unit matching, or bound the normal-form path
graph.  Even the closed localized relation-factor row does not identify a
literal common four-face bulk or give primitive descent at primes dividing
the localization denominator.

## 6. Transfer to the RH methodology inventory

This yields a reusable paradigm rather than a Schanuel conclusion:

- **Mechanism:** replace a large global Smith computation by local normal
  forms or unit-edge Morse cancellations, then transfer through a nilpotent
  perturbation.
- **Normalization:** keep the associated-graded and actual complexes in one
  declared based lattice; record localization separately.
- **Budget:** charge maximal path length and path weight, never ambient rank or
  a product of all matched coefficients.
- **Interface:** emit `(d_0,h_0,D_0,delta,F,L)` and machine-check (4.1), strict
  filtration lowering, path summability when perturbation is used, (4.3),
  evaluation, and face compatibility.
- **Failure certificate:** a nonunit matched edge, a directed cycle, an
  unbounded halo, or supercritical path weight is a precise failed hypothesis.
- **Scope boundary:** existence of a free resolution or of a rational
  contraction is weaker than a controlled contraction in the original
  integral bases.
- **Tool:** sparse path enumeration plus exact finite perturbation identities.

The RH-to-Schanuel methodological lesson is the supplier--consumer pattern:
formal functoriality is not enough; the proof object must export its
normalization and quantitative constants in the same representation consumed
by the next layer.

## 7. Exact checker

`computations/grobner_morse_controlled_contraction.py` checks a nontrivial
three-level triangular model exactly.  It enumerates path contributions,
verifies the finite inverse and the two-sided contraction identity, and checks
the path and norm bounds.  This validates formulas (3.1)--(4.4), not the
missing arbitrary-prime matching.
