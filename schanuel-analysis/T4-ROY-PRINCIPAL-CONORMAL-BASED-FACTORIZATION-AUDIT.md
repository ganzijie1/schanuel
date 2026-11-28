# T4 Roy endpoint to principal conormal flag: based-factorization audit

Date: 2026-11-27

## 1. Verdict

There is a literal same-column based factorization of the existing ordinary
Roy jet packet through the **associated graded principal conormal flag**.  In
a split principal generic-LCI chart, write `p=(f)`, `R=S/p`, choose the
normal-coordinate section `sigma:R->S/(f^H)` used by the endpoint, and let
`delta` be the Roy derivation.  For

```text
J_H(P)=(delta^h P mod p)_(0<=h<H),
Theta_H^sigma(P)=sum_(h=0)^(H-1)
                 f^h sigma(delta^h P mod p) mod f^H,   (1.1)
```

the labelled degree-`h` symbol of `Theta_H^sigma(P)` is exactly

```text
gr_h Theta_H^sigma(P)=[f^h] (delta^h P mod p).          (1.2)
```

In the principal bases `e_h` and `[f^h]`, (1.2) is the identity matrix.  It
is prefix compatible, uses the same raw column `P`, and introduces neither a
factorial nor a transverse power.  Composing it with the integral conormal
readout from `T4-INTEGRAL-TRANSVERSE-CONORMAL-DIVISIBILITY-AUDIT.md` gives

```text
J_H(P) --I_H--> gr_(f) --diag(1,u,...,u^(H-1))--> R^H,
u=delta(f) mod p.                                      (1.3)
```

Thus a unit transverse scalar gives an `R`-based automorphism; over the
original integral lattice it is unimodular only when `u` is an integral
unit.  Otherwise its determinant owner is exactly
`u^(H(H-1)/2)`.

However, the finite matrix

```text
A_H(i,j)=delta^i(f^j) mod p
       =B_H diag(0!,1!,...,(H-1)!)                     (1.4)
```

does **not** provide the factorization (1.2).  It evaluates constant
principal monomials by ambient ordinary derivative rows.  In (1.1), the
coefficient of `f^j` is the moving quantity `delta^j P`; Leibniz derivatives
hit that coefficient as well.  Consequently replacing graded coefficient
extraction by ambient ordinary differentiation changes the actual Roy map.

The six-term endpoint has exactly this form: its coefficient is first
specialized to the normal base (`W=3`) and only then placed in the labelled
`f^h` layer.  Without such a section, the raw expression
`sum f^h delta^h P` need not satisfy (1.2), because lower coefficients can
themselves contain positive powers of `f`.  No unsplit arbitrary-prime claim
is made here.

The smallest counterexample to replacing labelled extraction by ambient
ordinary rows has unit transverse scalar.  Take

```text
S=Z[x,z],   p=(x),   f=x,   delta=partial_x+partial_z,
P=z,        H=2.                                      (1.5)
```

Then `Theta_2^sigma(P)=z+x`.  At `(x,z)=(0,0)`, its graded coefficients are
`(0,1)`, the ordinary Roy jets of `P`, whereas

```text
(Theta_2^sigma(P), delta Theta_2^sigma(P))=(0,2).      (1.6)
```

No integral based row operation recovers the primitive value `1` from the
second coordinate `2`.  Hence the tempting same-owner use of (1.4) is false
already at depth two, before relation syzygies, saturation or metric issues.

```text
ROY_TO_PRINCIPAL_GRADED_FLAG:                         PROVED_IDENTITY
SAME_RAW_COLUMNS_AND_PREFIXES:                        PROVED
FACTORIAL_IN_GRADED_THETA_PLACEMENT:                  NONE
CONORMAL_READOUT_TRANSVERSE_DIAGONAL:                 u^h
AMBIENT_ORDINARY_ROWS_REALIZE_GRADED_EXTRACTION:      FALSE
A_H_FACTORIZATION_IS_ACTUAL_THETA_FACTORIZATION:      FALSE
MINIMAL_UNIT_TRANSVERSE_COUNTEREXAMPLE:               H=2_P=z
CONORMAL_COLUMN_FACTORIAL_EQUALS_ROY_ROW_FACTORIAL:   DETERMINANT_ONLY
AUTOMATIC_FACTORIAL_CANCELLATION:                     FALSE
ARBITRARY_RELATION_TOTALIZED_BASED_FACTORIZATION:     OPEN
SCHANUEL_PROVED:                                      FALSE
```

## 2. The positive based identity

Because `f` is a regular principal generator and `sigma` fixes the chosen
normal-coordinate representatives, multiplication gives based
isomorphisms

```text
R -> (f^h)/(f^(h+1)),       a |-> [a f^h].             (2.1)
```

Apply (2.1) to every labelled summand of (1.1).  Projection to the `h`th
associated-graded coordinate records exactly its reduced coefficient,
proving (1.2).  This is
an identity of output-coordinate lattices, not merely an equality of ranks
or determinants.  Truncating from height `H+1` to `H` commutes with it, so
all finite prefixes use the same bases.

Let `rho_h` be the integral symmetric-conormal readout.  By its defining
identity,

```text
rho_h([a f^h])=(a mod p)u^h.                           (2.2)
```

Equations (1.2) and (2.2) prove (1.3).  In particular, factorial exact
divisibility of `delta^h(f^h a)` is not needed to define this map: the
associated-graded coefficient is extracted before applying ambient
ordinary derivatives.

This closes the principal, generic-LCI, coordinate-level factorization that
was left open in the earlier audit.  It does not yet construct the dual
cocycle on the complete arbitrary-relation Koszul/Spencer/four-face
endpoint.  Nor does it prove that the boundary exterior, saturation and
weighted metric use this same principal chart.

## 3. Why `A_H` has the wrong owner

For arbitrary section-valued coefficients `a_j` in the split linear model

```text
delta=u partial_f+delta_parallel,                      (3.0)
```

where `delta_parallel` preserves the chosen section, the ambient ordinary
readout is

```text
delta^i(sum_j f^j a_j) mod f
 =sum_(j=0)^i (i)_j u^j delta_parallel^(i-j)(a_j),     (3.1)
```

where `(i)_j=i!/(i-j)!`.  The notation `delta_parallel` is essential:
the transverse `delta` itself does not descend to `R`.  Matrix (1.4) is
recovered only when every `a_j` is `delta_parallel`-constant.  On the split
test sector with `P` in the section, the Roy placement has
`a_j=delta_parallel^j P`; substituting this in (3.1) gives

```text
delta^i Theta_H^sigma(P) mod f
 =c_i(u) delta_parallel^i P,
c_i(u)=sum_(j=0)^i (i)_j u^j.                         (3.2)
```

For `u=1`, the first values are

```text
c_0,c_1,c_2,c_3,c_4 = 1,2,5,16,65.                   (3.3)
```

They are neither the factorial sequence nor units.  Formula (1.6) is the
`i=1` instance.  This proves a stronger obstruction than a mismatch of
determinants: the proposed ambient row map changes the values of the same
raw Roy columns.

For a nonlinear normal coordinate, higher `delta^r(f)` add further Bell
polynomial terms.  They do not repair (3.2); the linear model is already a
counterexample to a universal identity.

## 4. Exact factorial ownership

There are three separate finite maps:

```text
(a) Roy ordinary jets -> conormal graded coefficients: I_H;
(b) principal monomial columns -> ambient ordinary rows: A_H;
(c) Roy ordinary rows -> Roy divided rows: F_H^(-1),
    F_H=diag(0!,1!,...,(H-1)!).                       (4.1)
```

In (b), `F_H` is a **source-column** Smith factor:
`A_H=B_H F_H`.  In (c), the same diagonal is a
**target-row** lattice index.  Their determinants agree in a synchronized
square flag because both equal `product_h h!`; this does not identify the
maps.  Moving the factor from one side to the other uses `F_H^(-1)`, which
is nonintegral from depth three onward.  Therefore one may charge the
ordinary/divided factorial once when a later analytic Wronskian requires
that conversion, but one may not cancel it against (b) or declare both
lattices primitive.

The transverse diagonal is independent:

```text
det diag(u^h)=u^(H(H-1)/2).                            (4.2)
```

It remains even when factorials are absent from the graded placement.  If
`u` is not an integral unit, (4.2) is a genuine Smith/height owner.  If one
localizes at `u`, its inverse has the corresponding cumulative denominator.

## 5. Consequence for the active route

The correct split-principal-interface diagram is

```text
ordinary Roy jet coordinates
       --identity--> principal conormal associated graded
       --u^h-------> returned graded coordinates.      (5.1)
```

It is not

```text
ordinary Roy jet coordinates --A_H--> ambient jets.    (5.2)
```

Thus the factorial baseline cannot be used to manufacture extra
multiplicity at this interface.  The useful gain is instead that the
existing specialized `Theta_H` already carries every ordinary Roy jet into a separate
primitive conormal grade without a factorial loss.  The remaining theorem
must extend (5.1), with the same bases, across the actual arbitrary-prime
resolution, all returned faces, saturation, the boundary exterior and the
weighted metric.  Schanuel's conjecture is not proved.

## 6. Reproduction

Run:

```powershell
python computations/check_t4_roy_principal_conormal_based_factorization.py
```

The checker verifies the identity placement, the exact transverse diagonal,
the constant-column factorization (1.4), the differential-coefficient
formula (3.1), the sequence (3.3), the depth-two primitive obstruction and
the independent determinant owners.
