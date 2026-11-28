# T4 global bridge: basis-free annihilator criterion

## 0. Outcome

The moving-character congruences admit an exact basis-independent
reformulation.  Let `A` be the old global difference-image lattice, let `N`
contain the new-window lattice and the cleared-log image, and let `D` be the
first-difference image.  A bridge exists if and only if the terminal
functional lies in the restriction to `D` of the mod-`p^eta` annihilator of
`N` in `A`.

Across all fifteen audited positive-residual families, the image

```text
H=(D+N)/N inside G=A/N
```

has a much stronger common structure:

```text
H is cyclic and exponent(H)=exponent(G).             (0.1)
```

Hence `H` is a direct summand of `G`.  The terminal functional is well
defined and surjective on `H`, so it extends by zero on a complement.  This
constructs the moving character without referring to the dimension of the
larger global state.

The half-rank hypothesis has not yet been proved to imply (0.1) and the
kernel condition.  The general bridge therefore remains open, but its proof
obligation is now a basis-free maximal-cyclic-image lemma rather than a large
matrix feasibility problem.

## 1. Three intrinsic lattices

For

```text
P_-=I_B^q(T),                  P_+=I_(B+1)^q(T),
W^-=sum_(k=1)^T Delta^k P_-,
W^+=sum_(k=1)^T Delta^k P_+,                        (1.1)
```

inside the zero-window coefficient space `Q_p[x]_(<=T-1)`, put

```text
A=W^-,
D=Delta P_-,
N=W^+ + L_T D_der(P_-),                             (1.2)
```

where `D_der=d/dx` and `L_T=lcm(1,...,T)`.  The exact logarithm identity
shows `L_T D_der(P_-) subset A`, so (1.2) is intrinsic.

Let

```text
G=A/N,                    H=(D+N)/N subset G.       (1.3)
```

Both are finite `Z_p`-modules.  The canonical leading-coefficient residual
`rho_T:P_->C_T=Z/p^eta` kills constants, so it induces a functional

```text
rho_D:D -> C_T.                                    (1.4)
```

## 2. Exact annihilator criterion

For `M=p^eta`, define

```text
Ann_M(N;A)
 ={chi in Hom_Zp(A,Z/M): chi(N)=0}.                 (2.1)
```

Then a global moving character exists exactly when

```text
rho_D belongs to image(
  Ann_M(N;A) -> Hom_Zp(D,Z/M)).                     (2.2)
```

Indeed, a character `chi` in (2.1) descends to `G=A/N`; condition (2.2)
says precisely that its restriction to the first-difference image recovers
the terminal class.  Since `L_TD_der(P_-) subset N`, the same character kills
the cleared logarithm automatically.

There is an equivalent dual-lattice inclusion.  Write

```text
A^*=Hom_Zp(A,Z_p),          N^*=Hom_Zp(N,Z_p).
```

Represent `rho_D` by its class in `D^*/M D^*`.  Then (2.2) is

```text
rho_D in
 res_D(A^* intersect M N^*) + M D^*    inside D^*. (2.3)
```

Formula (2.3) is independent of every HNF or Smith basis.  In coordinates it
is exactly the earlier congruence system

```text
wX=0,                 wA_1=r,
```

after the cleared-log columns have been adjoined to the relation lattice
`N`.

## 3. Separate consistency from extension

The restriction problem has two logically distinct parts.

First, `rho_D` defines a homomorphism on `H` if and only if

```text
rho_D(D intersect N)=0.                             (3.1)
```

Second, that homomorphism must extend from `H` to `G`.  Thus (2.2) is
equivalent to

```text
(i)  the kernel condition (3.1), and
(ii) the induced map H->C_T lies in the restriction image
     Hom(G,C_T)->Hom(H,C_T).                        (3.2)
```

This formulation exposes the actual obstruction hidden by raw matrix
solving.

## 4. Maximal cyclic image lemma

The following elementary sufficient criterion explains all audited
solutions.

### Maximal cyclic image lemma

Let `G` be a finite abelian `p`-group of exponent `p^h`.  If a subgroup `H`
is cyclic of order `p^h`, then `H` is a direct summand of `G`.

To see this, decompose `G` into cyclic invariant factors.  A generator of
`H` has a unit coordinate in a factor of maximal order `p^h`; elementary
automorphisms send it to the generator of that factor.  The remaining
factors give a complement.

Consequently, the global bridge follows from the three intrinsic statements

```text
1. H=(D+N)/N is cyclic;
2. exponent(H)=exponent(G=A/N);
3. rho_D(D intersect N)=0.                          (4.1)
```

Under (4.1), `rho_D` descends to `H` and extends by zero on a direct-sum
complement.  No bound on the number of Smith factors of `G` is needed.

## 5. Fifteen-family structure

The checker computes the `p`-Smith exponents of `G`, `H`, and `G/H` and
constructs the induced map `H->C_T`.  Here exponents are written with
multiplicity.

```text
(q,B,T,p;eta)       G                         H    G/H
(8,7,27,2;1)        1^8                       1    1^7
(9,6,22,2;1)        1^7                       1    1^6
(9,7,23,2;1)        1^8                       1    1^7
(9,7,27,2;1)        1,2^7                     2    1,2^6
(9,8,28,2;1)        1^9                       1    1^8
(10,5,25,2;2)       2^6                       2    2^5
(10,7,27,2;1)       1^8                       1    1^7
(10,7,33,2;1)       2^8                       2    2^7
(10,7,34,3;2)       2^8                       2    2^7
(10,8,40,2;2)       2^9                       2    2^8
(10,8,35,3;2)       1,2^8                     2    1,2^7
(11,6,30,2;2)       2^7                       2    2^6
(11,10,46,3;2)      1,2^10                    2    1,2^9
(12,8,47,3;1)       1^9                       1    1^8
(12,10,55,3;3)      1^10,3^10                 3    1^10,3^9
```

Thus every `H` is cyclic and its sole exponent equals the largest exponent
of `G`.  The invariant factors of `G/H` are exactly those of `G` with one
maximal factor removed, as predicted by direct splitting.

The induced terminal map is surjective in all fifteen families.  Its target
can be shorter than `H`: for `(9,7,27,2)`, `H=Z/4` while `C_T=Z/2`.
Therefore the common structure is maximal cyclicity, not equality `H=C_T`.

## 6. Half-rank proof attempt and remaining lemma

The half-rank hypothesis supplies a common balanced Pade anchor and makes the
first-difference image full rank.  The exact logarithm places
`L_TD_der(P_-)` in `A`.  These facts prove that (1.2)-(1.3) are finite and
functorial, but they do not yet prove (4.1).

The missing statement can now be isolated.

### Half-rank maximal cyclic image lemma

After removal of the Newton-paid subgroup, the image of `Delta P_-` in

```text
W^-/(W^+ + L_TD_der(P_-))                           (6.1)
```

is cyclic, has the same exponent as (6.1), and the terminal leading-
coefficient functional kills its relation kernel.

If this lemma holds, the maximal cyclic image lemma constructs the desired
moving character and proves the global bridge.  The fifteen-family table is
exact evidence, not a proof that half rank forces the lemma.

## 7. Status

```text
BASIS_FREE_ANNIHILATOR_CRITERION: PROVED
DUAL_LATTICE_RESTRICTION_CRITERION: PROVED
MAXIMAL_CYCLIC_IMAGE_SUFFICIENT_LEMMA: PROVED
MAXIMAL_CYCLIC_STRUCTURE_IN_15_FAMILIES: VERIFIED
TERMINAL_KERNEL_CONDITION_IN_15_FAMILIES: VERIFIED
HALFRANK_MAXIMAL_CYCLIC_IMAGE_LEMMA: OPEN
GENERAL_GLOBAL_ZEROWINDOW_ANTIDIFFERENCE_BRIDGE: OPEN
GENERAL_ONE_LCM_ANNIHILATOR: OPEN
SCHANUEL_PROVED: FALSE
```

## 8. Reproduction

Run:

```powershell
python computations/check_t4_global_bridge_annihilator_criterion.py
```

