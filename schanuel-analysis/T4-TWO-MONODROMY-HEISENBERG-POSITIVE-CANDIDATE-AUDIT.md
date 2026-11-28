# T4 two-monodromy Heisenberg positive-candidate audit

## 0. Scope and conclusion

This audit replaces a single nilpotent operator by two noncommuting
operators `N3,N6` whose commutator is central.  It gives the first primitive
mixed free class found in the current arithmetic models.  The result is
strictly limited to an integral Heisenberg Chevalley--Eilenberg (CE) model.
It is not yet a geometric path-torsor construction and it is not a proof of
Schanuel's conjecture.

The ordinary two-variable Koszul sequence is curved because
`[N3,N6]=C != 0`.  The correct complex is the CE complex of the Heisenberg
Lie algebra.  In its `p^4` Frobenius block the class

    kappa = q X*Y* + v X*Z*

is an integral primitive cocycle and is not a boundary.  The remaining
obligation is to realize this class by a genuine unipotent path torsor with
periods `log(3), log(6), I_36`, integral comparison lattices and a terminal
return whose gain is not repaid by divided powers or F/V.

## 1. Integral Heisenberg module

Use the integral Heisenberg multiplication

    (x,y,z)(x',y',z') = (x+x', y+y', z+z'+xy').

Its left-invariant derivations are

    X = d/dx,
    Y = d/dy + x d/dz,
    Z = d/dz,

with

    [X,Y]=Z,  [X,Z]=[Y,Z]=0.

On

    M = Z<g,u,v,q> = Z<1,x,y,z>

put `N3=X|M`, `N6=Y|M`, and `C=Z|M`.  The nonzero actions are

    N3(u)=g,
    N6(v)=g,
    N6(q)=u,
    C(q)=g.

Thus `C=[N3,N6]` has rank one.

## 2. Frobenius grading

Let

    F = diag(1,p,p,p^2).

Direct matrix calculation gives

    N3 F = p F N3,
    N6 F = p F N6,
    C F  = p^2 F C.

The two first-order derivations lower one Frobenius level and their
commutator lowers two.  A Tate twist translates all slopes and does not
remove this relative grading.

## 3. Why the ordinary Koszul complex is invalid

The apparent two-variable sequence

    M --(N3,N6)--> M^2 --(-N6,N3)--> M

does not square to zero.  Its composite is

    -N6 N3 + N3 N6 = C != 0.

Consequently a commuting-residue Koszul argument cannot be used here.  The
central generator must be retained in the Heisenberg CE differential.

## 4. Heisenberg CE complex

For the Lie algebra

    h=<X,Y,Z | [X,Y]=Z, [X,Z]=[Y,Z]=0>

take

    C0=M,
    C1=M<X*,Y*,Z*>,
    C2=M<X*Y*,X*Z*,Y*Z*>,
    C3=M<X*Y*Z*>.

The differentials are

    d0(m)=(N3 m,N6 m,C m),

    d1(a,b,c)=(N3 b-N6 a-c, N3 c-C a, N6 c-C b),

    d2(r,s,t)=C r-N6 s+N3 t.

The `-c` term exactly cancels the curvature.  Exact Smith computations give

    SNF(d0)=(1,1,1),
    SNF(d1)=(1,1,1,1,1,2),
    SNF(d2)=(1,1).

Therefore

    H0_CE = Z,
    H1_CE = Z^3,
    H2_CE = Z^4 + Z/2,
    H3_CE = Z^2.

The isolated `Z/2` is the integral warning associated with ordered versus
BCH/divided-power coordinates.

## 5. Frobenius on CE cohomology

Give `X*,Y*,Z*` weights `1,1,2`.  On `M tensor omega_S` use

    F_CE = p^(weight(S)) F.

The free cohomology eigenvalues are

    degree 0: 1,
    degree 1: p^2,p^2,p^2,
    degree 2: p^4,p^4,p^4,p^5,
    degree 3: p^5,p^6.

Thus a three-dimensional free resonant block occurs at `p^4` in degree two.

## 6. Primitive mixed class in the p^4 block

The relevant integral pieces are

    C1[p4] = Z<q Z*>,

    C2[p4] = Z<q X*Y*, u X*Z*, v X*Z*, u Y*Z*, v Y*Z*>,

    C3[p4] = Z<g X*Y*Z*>.

In these bases,

    d1 = (-1,0,0,1,0)^T,
    d2 = (1,0,-1,1,0).

Both nonzero Smith factors are units.  Define

    kappa = q X*Y* + v X*Z*.

Its coordinate vector is `(1,0,1,0,0)`, so `d2(kappa)=1-1=0`.  It is not a
multiple of the sole boundary vector, and the gcd of its coordinates is one.
Hence `kappa` is a primitive nonboundary mixed class.

This is materially stronger than the earlier linear chain `q->u->g`, whose
resonant free classes were pure.  It still does not prove that a required
period label occurs in geometry.

## 7. p^4 mapping fiber

For

    Fib(F_CE-p^4)^n = Cn + C(n-1)

with differential

    d_Fib(x,y)=(dx,(F_CE-p^4)x-dy),

the exact integral cohomology is

    H0_Fib = 0,
    H1_Fib = Z/(p^4-1),

    H2_Fib = Z^3 + Z/2 + (Z/[p^2(p^2-1)])^3,

    H3_Fib = Z^3 + Z/2 + Z/[p^4(p-1)],

    H4_Fib = Z/[p^4(p-1)] + Z/[p^4(p^2-1)].

Its free-rank profile is `(0,0,3,3,0)`.  The degree-two free part is the
`p^4` eigenkernel, including `kappa`; the degree-three free part is the
shifted eigen-cokernel.

## 8. Ordered and BCH period coordinates

For a genuine two-letter path torsor the ordered central period should be
an iterated integral `I_36`, with shuffle identity

    I_36 + I_63 = log(3) log(6).

The antisymmetric central period is

    A_36 = I_36-I_63 = 2 I_36-log(3)log(6).

The BCH central coordinate is

    z_BCH = z - xy/2.

Thus the ordered lattice may keep `z=I_36` integral, whereas a symmetric
BCH/divided-power lattice introduces the factor `1/2`.  The `Z/2` in CE
cohomology is consistent with this comparison.  It cannot be ignored in a
height or return ledger.

## 9. F/V and return ledger

On the coefficient module take

    V=p^2 F^(-1)=diag(p^2,p,p,1),
    FV=VF=p^2 I4.

The determinant valuation ledger is `4+4-8=0`.  Across the CE degrees, the
Frobenius determinant valuations are `(4,28,44,20)`, whose alternating sum
is zero.  The corresponding V and scalar-return ledgers also have zero
alternating sum.  The resonance of `kappa` preserves a free class; it does
not by itself create a positive post-return height.

## 10. Missing geometric supplier

To use `kappa` in a Schanuel argument one still needs all of the following:

1. A genuine depth-two unipotent fundamental-group path torsor, for example
   on `P1-{0,1,infinity}` or `M_0,5`.
2. Betti, de Rham and p-adic realizations with compatible integral lattices.
3. Abelian periods exactly representing the selected `log(3),log(6)`.
4. A central ordered period representing `I_36`, together with a proof that
   `A_36` supplies the required nondecomposable label rather than a
   lower-depth product.
5. A realization of the two noncommuting operators and central commutator.
6. A terminal primitive return whose gain survives the factor two,
   comparison indices, branch choices and the exact F/V return.

Normal-crossings logarithmic residues commute, so they do not automatically
provide this supplier.  A path torsor or unipotent fundamental group is the
natural target.

## 11. Reproducible verification

`check_t4_two_monodromy_heisenberg.py` verifies for `p=2,3,5,7`:

- the Heisenberg relation and Frobenius compatibilities;
- failure of the ordinary Koszul differential;
- `d^2=0`, Smith factors and integral CE cohomology;
- induced Frobenius eigenvalues;
- the restricted `p^4` block and primitivity/nonboundary of `kappa`;
- the complete mapping-fiber invariants; and
- the coefficient and CE F/V/return zero ledgers.

## 12. Machine-readable status

    TWO_MONODROMY_RELATION: [N3,N6]=C
    ORDINARY_TWO_KOSZUL_COMPLEX: CURVED_NOT_A_COMPLEX
    HEISENBERG_CE_COHOMOLOGY: (Z,Z^3,Z^4+Z/2,Z^2)
    P4_MIXED_CLASS: kappa=qXY+vXZ
    P4_MIXED_CLASS_PRIMITIVE: TRUE
    P4_MIXED_CLASS_BOUNDARY: FALSE
    P4_MAPPING_FIBER_FREE_RANKS: (0,0,3,3,0)
    DIVIDED_POWER_INDEX_TWO: ISOLATED
    F_V_TWO_MONODROMY_POST_RETURN_NET: ZERO
    GEOMETRIC_PATH_TORSOR_SUPPLIER: NOT_CONSTRUCTED
    SCHANUEL_PROVED: FALSE
