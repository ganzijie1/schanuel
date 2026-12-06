# A pointed Macaulay--Hermite chain map is the exact endpoint-to-Ax bridge

Status: THEOREM for a contraction-compatible Macaulay dual construction;
MINIMAL COUNTEREXAMPLE to generator-level and levelwise-Cramer shortcuts;
PRECISE REMAINING THEOREM for the Ferrers/Hermite endpoint packet.

This note connects the literal endpoint/Cramer minors to the top-symbol
criterion of Note 992.  It distinguishes three operations which have so far
been conflated: Hermite interpolation, annihilation of a circuit generator,
and annihilation of the full truncated circuit ideal.

## 1. The pointed truncated Macaulay matrix

Let

    A=k[[z_1,...,z_d]],       m=(z_1,...,z_d),
    I=(F_1,...,F_s),          A_N=A/m^(N+1).              (1.1)

Let `M_N` be the full truncated Macaulay map whose rows are all

    z^beta F_i mod m^(N+1),
    |beta|+ord(F_i)<=N.                                  (1.2)

In a homogeneous or filtered-split model one may adjoin all monomials of
degree `<N` as rows:

    M_N^top : (Macaulay multipliers) direct_sum A_(<N)
                  --> A_N.                               (1.3)

Its left kernel is the **top-pure** subspace

    D_N^top={Lambda in A_N^*:
       Lambda(m^(<N))=0,
       Lambda(z^beta F_i)=0 for every allowed beta}.      (1.4)

Therefore, in that split setting, a literal Cramer cofactor of (1.3) which is nonzero on a column
`z^alpha`, `|alpha|=N`, is exactly a Macaulay certificate satisfying

    Lambda_N(I mod m^(N+1))=0,
    Lambda_N(z^alpha)!=0.                                 (1.5)

This is a sufficient strengthened form of Note 992's criterion.  It is not
equivalent for a nonhomogeneous circuit ideal: an annihilating functional
may need lower-degree values in order to cancel a relation whose initial
and higher terms have different degrees.  Note 996 gives the minimal
example `I=(y-x^2)`, where every top-detecting functional has
`Lambda(y)=Lambda(x^2)`.

### Proposition 1.1 -- literal endpoint acceptance test

A Ferrers/Hermite endpoint minor is a **top-pure** Ax certificate if and
only if, after the claimed row and column gauges, it is the pointed Cramer
minor of (1.3), not only of an interpolation submatrix.  For a general
nonhomogeneous ideal the correct acceptance test instead uses the left
kernel of the full `M_N` from (1.2) and asks only that its restriction to
the image of `m^N` be nonzero.

The proof is finite-dimensional duality: the cofactor row annihilates every
row of (1.3), and conversely every functional in (1.4) is a left-kernel
vector of that matrix.  The qualification about nonhomogeneous ideals is
essential.

## 2. The minimal generator-level counterexample

Checking only the displayed circuit generators is insufficient.  Take

    A=k[[x,y]],       I=(y),       N=2,                    (2.1)

and define a functional by

    Lambda(xy)=1,
    Lambda(1)=Lambda(x)=Lambda(y)=Lambda(x^2)=Lambda(y^2)=0. (2.2)

Then

    Lambda(y)=0                                        (2.3)

so it passes a generator-level endpoint test, but

    Lambda(xy)=Lambda(x F)=1.                           (2.4)

Thus it does not annihilate the circuit ideal and is not in the Macaulay
inverse system.  This two-variable, second-order example is minimal: the
missing row is simply the first monomial multiple of the generator.

Ferrers/Hermite determinant nonvanishing does not add (2.4) automatically.
It proves unisolvence for its own evaluation rows.  A chain map identifying
those rows with every multiplication row (1.2) is additional structure.

## 3. The correct compatibility across `N` is contraction

Put `D_N=(A_N)^*`.  Ordinary restriction of a pure top-degree functional
from level `N+1` to `A_N` is zero, so restriction compatibility is the wrong
condition.  The natural inverse-system operators are the transposes of
multiplication:

    C_j:D_(N+1)->D_N,
    (C_j Lambda)(f)=Lambda(z_j f).                        (3.1)

If `Lambda` annihilates `I mod m^(N+2)`, then `C_j Lambda` annihilates
`I mod m^(N+1)`, because `z_j I subset I`.  In divided-power notation,
`C_j` is differentiation in the dual variable.

### Theorem 3.1 -- contraction-compatible top ray

Suppose for every `N>=N_0` there are

    Lambda_N in D_N^top,
    alpha_N in N^d, |alpha_N|=N,                         (3.2)

and a fixed index `j` such that

    alpha_(N+1)=alpha_N+e_j,
    Lambda_N(z^alpha_N)=1,
    C_j Lambda_(N+1)=Lambda_N.                           (3.3)

Then:

1. `m^N not_subset I` for every `N>=N_0`;
2. `A/I` is not Artinian and its germ is positive-dimensional;
3. the sequence is one divided-power ray in the Macaulay inverse module
   `I^perp`.

The first assertion follows from pairing with `z^alpha_N`; the second is
the Artinian nilpotence criterion; the third is precisely (3.1)--(3.3).

For the model ideal `I=(y)`, take

    Lambda_N=[x^N],       alpha_N=(N,0).                  (3.4)

Then `C_x Lambda_(N+1)=Lambda_N`.  The pointed matrix (1.3) has every
monomial except `x^N` as a pivot, so its endpoint Cramer minor is exactly
one.  This is the simplest literal endpoint realization of the theorem.

Compatibility is not logically necessary for the Ax implication: top
certificates for unbounded `N` already suffice.  It is nevertheless the
right construction target because it proves that all levels come from one
Macaulay module rather than unrelated auxiliary determinants.

## 4. Levelwise nonzero endpoints do not provide compatibility

Even when every levelwise functional already annihilates the full ideal,
the chosen Cramer endpoints need not form one ray.  For `I=0` in
`k[[x,y]]`, set

    Lambda_N=[x^N] for N even,
    Lambda_N=[y^N] for N odd.                            (4.1)

Every `Lambda_N` is primitive and detects an exact top monomial.  But no
fixed `C_x` or `C_y` sends every `Lambda_(N+1)` to a nonzero multiple of
`Lambda_N`.  Thus

    nonzero endpoint minor at every N

does not imply

    one contraction-compatible inverse-system branch.    (4.2)

A canonical ordering of Ferrers pivots does not cure this unless the
filtered comparison is proved to intertwine the multiplication operators.

## 5. What the Ferrers/Newton determinant does supply

For nested one-variable Hermite data, the Newton endpoint polynomial is

    p_N(t)=product_(q<N)(t-t_q).                          (5.1)

It is monic, annihilates all earlier evaluation rows, and satisfies

    p_(N+1)=(t-t_N)p_N.                                  (5.2)

For Cartesian or Ferrers lower sets, the multivariate Newton basis has the
same triangular multiplication law along every added box.  The determinant
theorems of Notes 807 and 817 prove that these interpolation transitions
are nonzero and, after the explicit node divisor, primitive.

Equations (5.1)--(5.2) are the correct model for (3.3), but they live in the
interpolation polynomial module.  They become Macaulay dual certificates
only after a map to `D_N^top` is shown to intertwine Newton multiplication
with contraction and to send every circuit multiple to zero.

The pointed Wronskian has the same limitation.  Its first surviving Cramer
minor proves separation from the preceding jet rows.  It does not show that
the cofactor annihilates all rows `z^beta F_i` of (1.2).

## 6. Exact remaining theorem

Let `E_N` be the endpoint line or endpoint quotient produced by the actual
Ferrers/Hermite--Pade complex, with transition `T_j:E_(N+1)->E_N` induced by
adding one box in a fixed direction.  The required bridge is:

### POINTED MACAULAY--HERMITE CHAIN-MAP THEOREM

Construct maps

    Psi_N:E_N -> D_N^top                                  (6.1)

over the circuit coefficient ring such that:

1. **full ideal annihilation:** `Psi_N(E_N)` annihilates every row
   `z^beta F_i` in (1.2), not merely the generator or period row;
2. **top-symbol unit:** the literal endpoint maps to a functional taking a
   unit value on one specified `z^alpha_N`, `|alpha_N|=N`;
3. **contraction square:** for one fixed direction `j`,

       C_j Psi_(N+1)=Psi_N T_j;                          (6.2)

4. **primitive arithmetic compatibility:** the Hermite node divisor,
   factorial content, and Pade normalization are removed by the same gauges
   on both sides of (6.2), so the top unit remains primitive;
5. **literal-minor identity:** the adelically estimated Cramer minor is the
   pointed minor of (1.3) under `Psi_N`, not merely a determinant with the
   same associated-graded Ferrers symbol.

Items 1--3 give Theorem 3.1.  Items 4--5 make the existing product-formula
estimates apply to that same certificate.

No current Ferrers/Hermite determinant theorem proves Item 1 or the square
(6.2).  Associated-graded nonvanishing controls the interpolation carrier;
it does not manufacture the multiplication closure of the circuit ideal.

## 7. Verdict

`POSITIVE MODEL`: the full pointed Macaulay matrix has a literal Cramer
construction, and `I=(y)` gives an exact contraction-compatible Hermite
ray.

`MINIMAL NO-GO`: annihilating generators, or producing primitive nonzero
endpoint minors separately at every level, does not imply a Macaulay
inverse-system certificate.

`REMAINING THEOREM`: construct the chain maps (6.1) and prove the full
annihilation and contraction square.  This is strictly stronger than
Ferrers/Hermite nonvanishing and strictly more precise than asking for all
jets of one auxiliary scalar to vanish.

The checker `tools/check_pointed_macaulay_hermite_bridge.py` verifies the
minimal counterexample, the model literal Cramer complement, contraction
compatibility, and the alternating-endpoint incompatibility.
