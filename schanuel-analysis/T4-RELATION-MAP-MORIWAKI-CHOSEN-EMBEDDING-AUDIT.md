# Relation map and chosen-embedding height audit

Date: 2026-11-29

## 0. Verdict

Let

```text
x=(y,exp y),
q_x=I_Q(x) subset Q[X_1,...,X_l,Y_1^+-,...,Y_l^+-],
A=Q[X,Y^+-]/q_x,       K=Frac(A),
```

and fix a nonsingular Khovanskii certificate
`F=(F_1,...,F_l) subset q_x`.  There are two explicit maps which use this
counterexample-relative input and are available without a new transcendence
theorem.

1. Node substitution followed by relation normal form gives a based map

   ```text
   E_(q,N): Lambda_Roy,N -> direct_sum_(m,k) A_(<=T(m,k)).       (0.1)
   ```

   It is a genuine `relation_map`, has the same Roy columns, and evaluation at
   the chosen embedding recovers the scalar Roy sampling map.
2. After localizing at the Khovanskii Jacobian

   ```text
   J=det((partial_Xj+Y_j partial_Yj)F_i mod q_x),
   ```

   invariant Hasse translation gives an explicit isomorphism between the
   truncated Koszul complexes on the formal exponential-leaf coordinates and
   on the certificate equations.

Neither object gives the required low-height degree drop.  The map (0.1) is
an algebraic coordinate owner, not a quotient from relation coordinates back
to the Roy lattice.  Its finite height is computable after integral bases are
chosen, but a subcritical uniform bound for arbitrary `q_x` is not presently
proved.  The complete Hasse--Koszul comparison has determinant cancellation,
but its mapping cone is contractible.  Selecting only the Roy packet destroys
that complete cancellation and reintroduces the finite-window halo.  Thus it
does not emit a new nonzero returned determinant.

There is also a precise height obstruction.  If `trdeg_Q K=b>0`, the standard
Moriwaki/Burgos--Philippon--Sombra Archimedean measure is a smooth intersection
measure on an arithmetic model.  A specified complex embedding `sigma_x:K->C`
is one point of this measured space and has mass zero.  Adding
`w Dirac_(sigma_x)` to that measure is not a proper adelic structure: by
itself it breaks the product formula, already on rational constants.  A wholly
new proper adelic structure could in principle contain a positive atom, but
the product formula then forces every nonzero value of size `exp(-S)` at that
atom to carry compensating cost at least `wS` elsewhere.  Hence a legal atom
is not a free Hardy owner.

The surviving new interface is therefore an **anchored relation complex**.
It must either construct a proper adelic structure containing the chosen
embedding, with all compensating terms bounded, or replace the atom by an
exact algebraic norm/trace.  It must also prove that a relation-conditioned
returned determinant retains literal Hardy and `A_fin` while its total
complementary cost is `o(nU)`.  No verified theorem currently supplies this
interface.

```text
EXPLICIT RELATION NORMAL-FORM MAP E_(q,N):             CONSTRUCTED
EVALUATION SQUARE AT THE CHOSEN EMBEDDING:             EXACT
ARBITRARY-q INTEGRAL BASES AND SUBCRITICAL MAP HEIGHT: OPEN
KHOVANSKII HASSE--KOSZUL COMPARISON:                   CONSTRUCTED
COMPLETE KOSZUL COMPARISON CONE:                       CONTRACTIBLE
FINITE SELECTED-PACKET HALO CONTROL:                   OPEN
STANDARD MORIWAKI MASS OF ONE CHOSEN EMBEDDING, b>0:   ZERO
UNILATERALLY ADDED POSITIVE DIRAC MASS:                NOT PROPER
POSITIVE ATOM IN SOME NEW PROPER ADELIC STRUCTURE:     NOT EXCLUDED
POSITIVE ATOM WITH ZERO COMPENSATING COST:             IMPOSSIBLE
ANCHORED RELATION COMPLEX:                             NEW CONJECTURAL INTERFACE
SCHANUEL PROVED:                                       FALSE
```

## 1. The explicit relation map

Put

```text
R_Z=Z[X_1,...,X_l,Y_1^+-,...,Y_l^+-],
q_Z=q_x intersect R_Z.
```

For a grid node `m=(m_1,...,m_l)`, define

```text
theta_m(Z)=sum_i m_i X_i,
theta_m(W)=product_i Y_i^(m_i).                       (1.1)
```

Let `D=partial_Z+W partial_W`.  Once saturated filtered lattices in
`R_Z/q_Z` and compatible integral bases have been declared, define

```text
E_(q,N)[(m,k,gamma),(a,b)]
 = coefficient_gamma NF_q(theta_m(D^k(Z^a W^b))).     (1.2)
```

Here `(a,b)` labels the original Roy coefficient columns and `gamma` labels a
chosen relation-quotient basis.  Formula (1.2) is finite and explicit for each
`N`.  In a fixed integral monic Groebner subclass it is an integer matrix.
For a general prime ideal, clearing, saturation and compatible bases are real
extra data; primeness alone does not provide a canonical integral matrix.

The chosen embedding

```text
epsilon_x:A -> C,       [G] |->G(x)                  (1.3)
```

is injective because `q_x` is the full ideal of rational polynomial
relations of `x`.  Applying it rowwise to (1.2) gives

```text
epsilon_x E_(q,N)[(m,k,*),(a,b)]
 =D^k(Z^aW^b)(m.y,exp(m.y)).                         (1.4)
```

Thus the algebraic and analytic maps commute on the same Roy columns.
This is the strongest unconditional positive result of this audit.

It is important not to reverse (1.2).  A normal-form section lifts relation
coordinates into a polynomial ring; it is not a section of `E_(q,N)`, and it
does not map relation coordinates to the original coefficient vector.
Neither the rank nor the singular values of (1.2) follow from monicity of a
Groebner basis.

### 1.1 Exact one-relation model

For

```text
q=(Y-2),       x=(log 2,2),
```

normal form sends `Y` to `2`.  At node `m`, order `k=0`,

```text
E_(q,N)(Z^aW^b)=m^a 2^(mb) X^a.                     (1.5)
```

At order one,

```text
E_(q,N)(D(Z^aW^b))
 =a m^(a-1)2^(mb)X^(a-1)+b m^a2^(mb)X^a.            (1.6)
```

Evaluation at `X=log 2` is exactly the corresponding derivative of
`z^a exp(bz)` at `z=m log 2`.  The coefficient height in this model is
explicit: it already contains the term `mb log 2`.  This term can be
subcritical on a particular Roy parameter ray, but no degree drop follows
from that fact; it merely prices the node substitution.

## 2. The explicit Khovanskii quotient complex

Let

```text
delta_j=partial_Xj+Y_j partial_Yj,
G_i(H)=sum_(0<|alpha|<=T) delta^alpha(F_i)H^alpha/alpha!,
B_T=A_J[H_1,...,H_l]/(H)^(T+1).                     (2.1)
```

The Khovanskii condition says that the linear coefficient matrix of `G` has
determinant `J`, a unit in `A_J`.  The formal inverse function theorem gives
an automorphism

```text
Psi_T:B_T -> B_T,       H_i |->G_i(H).               (2.2)
```

Writing `G=U(H)H`, exterior powers of `U` give a based chain isomorphism

```text
K_B_T(H_1,...,H_l) ~= K_B_T(G_1,...,G_l).            (2.3)
```

For `l>1`, its complete determinant exponent is

```text
sum_(r=1)^l (-1)^r binom(l-1,r-1)=0.                (2.4)
```

This is a legitimate once-paid derived cancellation.  It is not a degree
upper bound: the cone of a chain isomorphism is contractible and its
determinant line has the canonical unit trivialization.  It contains no new
nonzero scalar that can simultaneously receive the Hardy lower bound and a
relation-geometric upper bound.

On all positive monomials of degree at most `T`, the ordinary coordinate
automorphism (2.2) instead has

```text
det(Psi_T)=J^binom(l+T,l+1).                         (2.5)
```

Hence selecting degree-zero coordinates or an incomplete Roy subpacket
before taking the determinant repeats the Jacobian.  Truncation also gives
top-degree Koszul homology because every `H_i` kills part of the boundary.
The needed relative window complex must retain and cancel this halo in the
same bases as the literal `A_fin` map.  That construction is open.

## 3. What Moriwaki height measures

Let `b=trdeg_Q K`.  In the standard construction choose a normal projective
arithmetic model `B` of `K` and nef smooth Hermitian line bundles
`H_1,...,H_b`.  The Archimedean place space is a generic subset of `B(C)` with
measure

```text
mu_infinity=c_1(H_1) wedge ... wedge c_1(H_b).       (3.1)
```

The finite divisorial places and (3.1) satisfy the measured product formula.
For `b>0`, (3.1) is non-atomic; in particular

```text
mu_infinity({sigma_x})=0.                            (3.2)
```

Consequently a pointwise Hardy estimate at `sigma_x` disappears from the
Moriwaki integral.  Integrating over a shrinking neighborhood does not fix
this: continuity controls a ball of radius proportional to the small value,
so its mass decays at the same exponential scale raised to real dimension.

When `b=0`, `K` is a number field and Archimedean places are discrete atoms
with the standard local-degree weights.  That familiar case must not be used
as though it applied to a positive-transcendence-degree counterexample.

The measured-place construction and product formula are in
Burgos Gil--Philippon--Sombra, Proposition 1.2 and Theorem 2.4,
<https://arxiv.org/abs/1408.3222>.  The underlying polarized height theory is
Moriwaki, <https://arxiv.org/abs/math/9809016>.  The abstract proper adelic
curve formalism, where the product formula is part of the structure, is in
Chen--Moriwaki, <https://arxiv.org/abs/1903.10798>.

## 4. Can the chosen embedding be assigned positive mass?

There are three different statements.

### 4.1 Adding one atom to the standard measure is illegal

Let `mu` be the standard proper measure and set

```text
mu'=mu+w Dirac_(sigma_x),       w>0.                 (4.1)
```

For every `a in K^*`, properness would require

```text
0=integral log|a| dmu'=w log|sigma_x(a)|.            (4.2)
```

Taking `a=2` contradicts (4.2).  Thus (4.1) is not a legal modification,
independently of any subtle geometry.

### 4.2 A different globally balanced adelic structure is not ruled out

The definition of a proper adelic curve permits repetitions and general
measured families of absolute values.  It is therefore too strong to claim
that no proper structure on `K` can ever give positive mass to `sigma_x`.
Such a structure would have to alter other places and weights so that the
product formula holds for every element of `K^*`, and it would need the
integrability and domination hypotheses required by slope theory.

No cited Moriwaki or Chen--Moriwaki theorem supplies such a structure with a
prescribed transcendental embedding as a positive atom and with the height
bounds required here.  Its construction is a new input, not a choice of
normalization.

### 4.3 A legal atom pays the full precision

Suppose nevertheless that a proper adelic curve contains `sigma_x` with
mass `w>0`.  For every nonzero `eta in K`, the product formula gives

```text
w(-log|eta|_(sigma_x))
 <= integral_(omega!=sigma_x) log^+|eta|_omega dmu.  (4.3)
```

Thus `|eta|_(sigma_x)<=exp(-S)` forces complementary cost at least `wS`.
The same statement for a metrized determinant line says that rescaling its
norm by `exp(S)` at an atom changes its Arakelov degree by exactly `wS`.
Bost slopes can consume this ledger, but cannot turn it into `o(S)`.

Equation (4.3) leaves one possible escape: the relation complex might force
an exact rank defect or cancellation before a nonzero scalar `eta` is formed.
That is precisely the missing relation-conditioned theorem; it is not
provided by assigning mass to the embedding.

## 5. Why norm, trace and specialization do not yet anchor the branch

The inclusion `sigma_x:K->C` has positive-transcendence-degree source in the
case at issue.  It is not a finite field embedding over `Q`, so there is no
number-field norm whose one conjugate is the specified value.  Specializing
the transcendence basis to algebraic values can create such a norm, but to
transfer a Roy value of size `exp(-U)` the specialization must approximate
the chosen branch at comparable precision.  Standard height/product-formula
estimates then charge that precision; no verified subcritical specialization
theorem is available.

Similarly, the Khovanskii certificate provides a local analytic inverse near
`x`, but local isolation does not turn `x` into an algebraic closed point of
the arithmetic model.  It supplies no discrete global trace.

## 6. The precise new interface

The remaining statement should be exposed as a new conjectural supplier:

```text
AnchoredRelationComplex(N,x,q_x,F,P_N):
  integral_owner:
    saturated models and based lattices for E_(q,N), the Hasse--Koszul
    relative window complex, and the literal A_fin/repeated-T2 map;

  anchor_owner, one of:
    (a) a proper adelic structure in which sigma_x has fixed positive mass,
        together with every compensating place and integrability bound; or
    (b) an exact norm/trace/resultant encoding evaluation at sigma_x;

  analytic_square:
    the returned determinant is the declared fixed-circle Hardy exterior,
    including comparison and anomaly terms;

  zero_estimate:
    the returned determinant is nonzero, proved independently of Schanuel;

  height_bound:
    relation normal forms, localization by J, saturation, finite-window halo,
    anchor compensation and metric anomaly total o(nU);

  degree_drop:
    Bost/Arakelov applied to this same determinant yields degree <=o(nU).
```

The first algebraic arrow in this interface is (1.2), and the completed local
derived comparison is (2.3).  `anchor_owner`, finite-window compatibility,
nonvanishing and the subcritical bound remain open.  The interface is not a
proved lemma and must not be used as one.

## 7. Reproduction

Run

```powershell
python computations/check_t4_relation_map_moriwaki_chosen_embedding.py
```

The checker verifies the exact normal-form/evaluation square for
`q=(Y-2)`, the truncated two-variable Hasse determinant, complete Koszul
determinant cancellation, failure of a unilateral Dirac modification of the
product formula, the full compensating cost of a legal atom, and the report's
status boundary.  These are finite algebraic checks, not a proof of the new
interface.
