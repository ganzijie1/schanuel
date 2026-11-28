# T4: global coefficient cover and coefficient/Euler endpoint

## 1. Integral coefficient normalization

Fix the actual top additive part

```text
P(Z,W)=sum_(i=0)^a p_i(W)Z^i,       p_a(W)=sum_(r=0)^b a_r W^r.
```

Put

```text
g_a=gcd(a_0,...,a_b),       a_r=g_a bar(a_r),
gcd(bar(a_0),...,bar(a_b))=1.                         (1)
```

The top row need not itself be primitive even when `P` is primitive.  The
content `g_a` must therefore be retained.  It is common to the adjacent
`A/B` systems and satisfies

```text
log g_a <= log H(P).                                  (2)
```

The primitive row `bar(a)=(bar(a_0),...,bar(a_b))`
defines the augmented Koszul complex

```text
C_coeff=K_Z(bar(a_0),...,bar(a_b)) -> Z.              (3)
```

Because the row is unimodular, (3) is split exact over `Z`.  Its local
contractions on the charts `bar(a_r)!=0` are merely local descriptions of
one global based complex.  No product of the nonzero `a_r`, and no Bezout
height, is an invariant of its determinant line.

## 2. The Euler selector has exponent `b!`, not determinant cost

Let

```text
V_b=(r^k)_(0<=k,r<=b).
```

Integral row operations replace `r^k` by the falling factorial
`r^(under k)=k! binom(r,k)`.  The binomial matrix is unitriangular after the
columns are ordered `0,...,b`.  Hence

```text
SNF(V_b)=diag(0!,1!,...,b!),
exp(coker V_b)=e_b=b!,
det(V_b)=product_(k=0)^b k!.                          (4)
```

At the axis node `e_j`, multiplication of column `r` by the Laurent unit
`A_j^r` does not change (4).  Therefore an integral Laurent matrix `R_j`
exists with

```text
R_j (r^k A_j^r)_(k,r)=e_b I.                         (5)
```

Applied to the top symbols, (5) gives all rows

```text
e_b g_a bar(a_r) Y_j^a.                              (6)
```

The Koszul complex (3) then gives `e_b g_a Y_j^a` without selecting or
dividing by one coefficient.  For all `ell` axes the selector is a direct
sum of copies of (5), whose cokernel exponent is still `e_b`, not
`e_b^ell` and not `det(V_b)^ell`.  Thus

```text
log e_b=log(b!)=O(B log(B+2)).                        (7)
```

Formula (7) is the rank-one Smith cost.  The larger quantity
`log det(V_b)=O(B^2 log B)` appears only if one takes a full determinant
before forming the adjacent primitive quotient.

## 3. Global chart gluing in the determinant line

Specialize to the primitive integer row `bar(a)`.  The exact sequence

```text
0 -> ker(bar(a)) -> Z^(b+1) --bar(a)--> Z -> 0        (8)
```

gives the canonical based determinant-line identity

```text
det Z^(b+1)=det ker(bar(a)) tensor det Z.             (9)
```

Every coefficient chart chooses a splitting of (8).  Two choices differ by
a homotopy of `C_coeff`, so they induce the same map (9).  Consequently:

1. chart transition denominators do not multiply;
2. the archimedean factor of (8) is the single primitive row norm
   `||bar(a)||_2`, not a product over charts;
3. when (8) occurs identically in the adjacent `A` and `B` bulk, even that
   norm cancels; if one copy reaches the endpoint, it costs at most
   `log H(P)+O(log(B+2))` once.

This proves coefficient-chart globalization after specialization to each
auxiliary polynomial.  It does not assert a universal Bezout polynomial in
the indeterminates `a_r`; none is needed.

## 4. One combined based complex

Use the following integral based objects:

```text
C_coeff : the primitive coefficient Koszul complex (3),
C_Eul   : the mapping cones of the ell Euler matrices in (5),
C_rel   : the fixed graded free resolution of G_p,
C_Y     : K(Y_1^a,...,Y_ell^a),
C_win   : the finite Rees window and its truncation boundary.              (10)
```

The actual axis-symbol map supplies a morphism from the Roy source into the
total complex assembled from (10).  Do not invert a coefficient and do not
contract `C_Eul` separately.  Keep its finite Smith homology inside the
total complex.  The relation calculation in
`T4-RELATION-REES-DEFECT.md` shows that, above the universal window width,
the only additional relation width is `beta_p`; the missing strands form
part of `C_win`.

Let `N` denote the resulting common total bulk, with all its displayed
bases.  The adjacent systems have the form

```text
K_A = N glued to E_A,
K_B = N glued to E_B,                                 (11)
```

where `E_A,E_B` contain the constant certificate row, the top and bottom
window commutators, and the finite relation/Euler endpoint modules.  In the
comparison cone, the common part is

```text
Cone(id_N).                                           (12)
```

It has an integral contraction with determinant one, independently of the
internal differential of `N`.  In particular, (12) cancels common
`g_a`-multiplications, Euler Smith blocks, relation-resolution blocks, and
coefficient-Koszul blocks before any determinant is taken.  This is why no
factor can be repeated by the Hilbert rank.

## 5. Split-relation refinement

**Proposition.**  Assume:

1. the axis-symbol map is represented by the integral complexes (3)--(10);
2. the fixed relation model admits the coefficient-flat resolution used to
   define `beta_p`;
3. the two finite windows contain every strand through
   `beta_p+ell*(a-1)+1` and use the same bases off their truncation boundary;
4. lower filtered terms lift the symbol map without additional `z`-torsion
   outside the bounded relation/window endpoint;
5. the relation-derived endpoint in the integral lifted complex is
   annihilated by the chosen one-copy exponent `D_p`.

Then `(K_A,K_B)` has a based integral adjacent presentation whose common
bulk is (12).  Its residual complex `E_boundary` is supported only on the
constant row and the Euler, relation, and window endpoints.  On the
rank-one certificate line, the finite comparison between the unnormalized
and normalized presentations has exponent dividing

```text
D_endpoint=g_a e_b D_p D_fixed,                       (13)
```

where `D_p` is chosen as an annihilating exponent for the fixed
relation-model endpoint modules, and `D_fixed` contains the already recorded
fixed integral-model and jet-conversion exponents.  Therefore the
certificate index pays

```text
v_q(D_endpoint)                                       (14)
```

at a prime `q`, at most once.  It does not pay this valuation times a chart
count, the number of axes, or a Hilbert-function rank.

**Proof.**  Sections 1--3 replace the chartwise rational cover by one
integral based complex and show that the selector quotient has exponent
`e_b`.  The relation resolution and bounded Rees defect put all failure of
strictness into `E_A,E_B`.  The common based summand in (11) contributes
`Cone(id_N)`, whose standard contraction is integral and has torsion one.
The filtered adjacent-cancellation lemma therefore reduces the determinant
line to `E_boundary`.  Finally, the exponent comparison lemma on the
rank-one constant line says that an index changes by at most one copy of the
exponent (13), rather than by the order of the full cokernel.  `square`

The Rees power `z^(beta_p+ell*(a-1)+1)` is a window width, not an integer
factor in (13): after specialization `z=1` it becomes a boundary
commutator.  Mixing it into `D_endpoint` would double-count the truncation.

For a general fixed relation, Assumption 5 is false in general.  The
unconditional theorem replaces (13) by

```text
D_endpoint_general
 =g_a e_b D_fixed D_p^L_p,
L_p<=ell*(a-1)+beta_p+O_p(1).                         (14a)
```

This follows from the filtered-extension argument and counterexample in
`T4-RELATION-PRIME-POWER-BARRIER.md`.  Formula (14a), not the one-copy
refinement (13), is the default T4 result.

## 6. General cost and optional split refinement

The structural contribution for a general fixed relation is

```text
log g_a + log e_b + L_p log D_p
 <= log H(P)+O(B log(B+2))+O_p(A),                    (15)
```

plus one finite endpoint of width

```text
ell*(a-1)+1+beta_p=O(ell*A)+O_p(1).                  (16)
```

Equations (15)--(16) contain no Hilbert-rank multiplier.  Coefficient-chart
gluing and the one-copy coefficient/Euler Smith bookkeeping are proved by
(3)--(14); relation primes use (14a) unless the additional splitting
condition is verified.

`T4-LOWER-ORDER-SPENCER-LIFT.md` now proves Assumption 4 after the single
structural localization: the infinite-window contraction is obtained by a
finite perturbation sum, and its truncation commutator factors through the
four multiplier/jet faces.  Its integral bicomplex calculation also proves
that `g_a`, `b!`, and `D_fixed` occur only once.  Assumption 5 is only the
optional split refinement.  The localized relation homotopy controls prime
support, while the filtration theorem controls all higher powers by
`D_p^L_p`; therefore the general finite-place presentation is unconditional
under the fixed-model hypotheses.  A relation lift killed by one copy of
`D_p` would improve the bound, but
`T4-RELATION-PRIME-POWER-BARRIER.md` shows that this is false for an
arbitrary fixed relation prime.  The default `O_p(A)` relation-extension
cost has no Hilbert-rank multiplier.  The separate archimedean endpoint
metric problem is listed in `T4-PRIMITIVE-ADJACENT-MASTER-AUDIT.md`; no
Schanuel conclusion follows here.
