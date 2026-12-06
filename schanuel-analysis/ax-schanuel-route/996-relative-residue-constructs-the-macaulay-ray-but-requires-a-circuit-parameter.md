# Relative residue constructs the Macaulay ray but requires a circuit parameter

Status: POSITIVE THEOREM for smooth and finite-flat complete intersections;
CORRECTION to the top-pure formulation in Note 995; MINIMAL OBSTRUCTION to
realizing the construction from an external Pade endpoint.

## 1. The correct truncated dual space

Let

    A=k[[z_1,...,z_d]],       m=(z_1,...,z_d),
    B=A/I,                    A_N=A/m^(N+1).              (1.1)

The order-`N` inverse system is

    D_N(I)={Lambda in A_N^*: Lambda(I mod m^(N+1))=0}.    (1.2)

Top detection means only that the restriction of `Lambda` to the image of
`m^N` is nonzero.  It does **not** require `Lambda` to vanish on all lower
degrees.

This distinction matters for nonhomogeneous ideals.  For

    I=(y-x^2) subset k[[x,y]],                            (1.3)

put

    Lambda_N(h)=[t^N]h(t,t^2).                           (1.4)

Then `Lambda_N` annihilates the full ideal and
`Lambda_N(x^N)=1`.  But

    Lambda_2(y)=Lambda_2(x^2)=1.                         (1.5)

The equality in (1.5) is exactly what annihilates `y-x^2`.  Adding every
lower-degree monomial as a row, as in the top-pure variant of Note 995,
would destroy this valid certificate.  That variant applies only after a
homogeneous or filtered-split comparison has been proved.

## 2. Smooth complete intersections: an explicit residue formula

Suppose `I=(F_1,...,F_c)` is a smooth formal complete intersection of
dimension `q=d-c>0`.  Choose formal coordinates

    u=(u_1,...,u_q),       w=(w_1,...,w_c)                (2.1)

such that the transverse Jacobian `det(partial F_i/partial w_j)` is a unit.
The formal implicit-function theorem gives

    B isomorphic to k[[u]],       w=phi(u).                (2.2)

Define the relative residue/evaluation

    rho_F(h)=h(u,phi(u)).                                  (2.3)

Equivalently, with the standard orientation,

    rho_F(h)=Res_w
      h(u,w) det(partial F/partial w)
      dw_1...dw_c/(F_1...F_c).                            (2.4)

For every `N>=0` set

    Lambda_N(h)=[u_1^N u_2^0...u_q^0] rho_F(h).           (2.5)

### Theorem 2.1 -- smooth relative-residue ray

The functionals (2.5) satisfy

    Lambda_N in D_N(I),
    Lambda_N(u_1^N)=1,
    C_(u_1)Lambda_(N+1)=Lambda_N,                          (2.6)

where `(C_(u_1)Lambda)(h)=Lambda(u_1h)`.

### Proof

Equation (2.3) kills every `F_i` and every one of its multiples, proving
the first assertion.  It fixes `u_1`, proving the second.  Finally

    [u_1^(N+1)]u_1 rho_F(h)=[u_1^N]rho_F(h),              (2.7)

which is the contraction identity.  All operations factor through `A_N`
at the indicated coefficient order.  QED.

Thus a simple complete intersection has the desired `Psi_N` explicitly:
the Hermite endpoint coefficient functional is sent to (2.5).

## 3. A singular finite-flat complete-intersection model

The same construction is not restricted to smooth transverse fibres.  Let

    A=k[[u,w_1,...,w_c]],
    I=(w_1^e_1,...,w_c^e_c),
    delta=sum_i(e_i-1).                                   (3.1)

The quotient is finite free and Gorenstein over `R=k[[u]]`.  Its relative
Grothendieck residue is

    rho(h)=[w_1^(e_1-1)...w_c^(e_c-1)]h mod I.            (3.2)

For `N>=delta`, define

    Lambda_N(h)=[u^(N-delta)]rho(h).                      (3.3)

Then

    Lambda_N(I)=0,
    Lambda_N(u^(N-delta) product_i w_i^(e_i-1))=1,
    C_u Lambda_(N+1)=Lambda_N.                            (3.4)

The detected monomial has exact total degree `N`.  Formula (3.3) is the
relative-Gorenstein version of the endpoint construction.

More generally, if `B` is a filtered finite-flat Gorenstein algebra over
`R=k[[u_1,...,u_q]]`, a chosen generator

    rho in Hom_R(B,R)                                    (3.5)

gives coefficient functionals as in (2.5).  Exact top-monomial detection
requires one element whose initial symbol pairs to a unit under `gr rho`.
This is the genuine role of the Macaulay/Gorenstein top symbol.

## 4. Koszul interpretation

For a regular sequence `F_1,...,F_c`, the top cohomology of the dual Koszul
complex is the relative canonical module

    omega_(B/R)=Ext_A^c(B,A).                             (4.1)

The residue in (2.4) or (3.2) is a trivialization

    omega_(B/R) -> R.                                    (4.2)

Composing (4.2) with coefficient extraction on `R` gives `Lambda_N`.
Therefore an actual construction of

    Psi_N:E_N -> D_N(I)                                  (4.3)

has two independent pieces:

1. a chain map from the Hermite/Pade endpoint complex to the top dual
   Koszul class (4.1);
2. a relative residue trivialization and a coefficient direction `u_1`.

The contraction square is automatic once both pieces are linear over
`R`.

## 5. Why this does not yet solve the circuit problem

The construction uses a positive-dimensional parameter `u_1` in `B=A/I`.
For the isolated simple complete intersection

    I=(z_1,...,z_d),       B=k,                           (5.1)

every positive-degree monomial already lies in `I`; hence

    D_N(I)|_(m^N)=0       for every N>=1.                 (5.2)

No nonzero endpoint line can map to a top-detecting Macaulay functional.
This is exactly the isolated minimal-circuit branch which the desired
arithmetic argument is supposed to contradict.

There is an equivalent formal-arc formulation.  A homomorphism

    gamma:B -> k[[t]]                                    (5.3)

gives

    Lambda_N(h)=[t^N]gamma(h).                           (5.4)

It annihilates `I` and is contraction-compatible when a circuit coordinate
maps to `t`.  Conversely, if a sequence of coefficient functionals also
satisfies the coalgebra identities

    Lambda_N(fg)=sum_(a+b=N)Lambda_a(f)Lambda_b(g),
    Lambda_0(1)=1,                                      (5.5)

then `gamma(f)=sum_N Lambda_N(f)t^N` is an algebra homomorphism.  Thus a
multiplicative compatible ray is precisely a formal arc in the circuit
germ.

Constructing (5.3) before the arithmetic contradiction would assume the
positive-dimensional conclusion.  The useful target is therefore a
**linear** Koszul/residue chain map whose nonzero top symbol is forced by
the arithmetic endpoint; its failure in the isolated branch must appear as
the vanishing of the same literal Cramer minor.

## 6. The minimal Pade obstruction

An external interpolation parameter need not define a circuit arc.  For
the smooth circuit ideal (1.3), take the auxiliary path

    x=t,       y=0.                                      (6.1)

Its endpoint coefficient functional is perfectly well defined, but

    gamma(y-x^2)=-t^2,
    [t^2]gamma(y-x^2)=-1.                                (6.2)

It therefore fails full-ideal annihilation.  Replacing `y=0` by `y=t^2`
repairs (6.2), but that replacement is exactly the circuit arc.

The Pade radial/interpolation variable currently plays the role of the
external `t` in (6.1).  Ferrers/Newton unisolvence proves that its endpoint
coefficient is nonzero and primitive.  It does not prove that the induced
path satisfies every circuit generator, which is the residue/Koszul chain
map in (4.3).

## 7. Precise remaining theorem

The constructive target can now be sharpened.

### CIRCUIT KOSZUL--HERMITE RESIDUE THEOREM

Construct, over the completed circuit-period ring and before assuming a
positive-dimensional germ:

1. a chain map from the actual Ferrers/Hermite--Pade complex to the dual
   Koszul complex `Hom(K(F),A)`;
2. a pointed top class whose image in `D_N(I)` is nonzero on `m^N`;
3. commutation of the endpoint transition with multiplication-transpose
   contraction;
4. identification of the literal adelic Cramer minor with that top pairing;
5. primitive integral control of the residue/Jacobian factor.

For a smooth or finite-flat relative complete intersection, Sections 2--4
give the formula once a circuit parameter is known.  In the isolated
branch, (5.2) forces the top pairing to vanish.  Hence a nonzero arithmetic
endpoint satisfying Items 1--5 would itself rule out isolation, without
first choosing a formal arc.

## 8. Verdict

`CONSTRUCTED`: explicit `Psi_N` for smooth positive-dimensional complete
intersections and for monomial finite-flat Gorenstein complete
intersections, with exact contraction formulas.

`MINIMAL OBSTRUCTION`: an external Pade parameter does not annihilate the
circuit ideal; the example `I=(y-x^2)`, `(x,y)=(t,0)` fails at order two.

`LOGICAL BOUNDARY`: choosing the relative parameter or formal arc directly
already assumes the positive-dimensional branch.  The remaining noncircular
step is the Koszul chain map and literal-minor identity of Section 7.

The checker `tools/check_relative_residue_macaulay_ray.py` verifies the
smooth graph formula, the nonhomogeneous top-purity correction, the
monomial complete-intersection residue, contraction, multiplicativity, and
the external-Pade obstruction.

