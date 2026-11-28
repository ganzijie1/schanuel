# Production-collar attachment lattice criterion

Date: 2026-11-28

## 1. Verdict

The finite label-grammar chain-map equations and the relative-DROC
production-collar congruence combine into one finite integer lattice problem.
This yields an exact necessary-and-sufficient arithmetic attachment test.

Let `u in Z^n` contain every free incidence, comparison and raw-row
coefficient allowed by a fixed finite linear grammar.  After stacking all
chain-map, support-mask and requested raw-restriction equations, write

```text
G u=g.                                                (1.1)
```

Let the transported target row be affine in those parameters,

```text
h(u)=h_0+sum_i u_i h_i.                              (1.2)
```

Let `D^+=[D A]:S_old direct_sum S_collar -> T` be the actual endpoint with
new production collar `A`, let `D^+ z=3E`, and fix the reference row
`lambda(E)=1`.  Introduce an integer source row `t`.  A grammar-respecting,
owner-normalized relative-DROC attachment exists exactly when the following
integer system has a solution:

```text
G u                                      =g,
h(u)E                                   =1,
(h(u)-lambda)D^+ -3t                    =0.          (1.3)
```

Every entry is linear in `(u,t)`.  Thus (1.3) is a single block system
`K(u,t)=r`, and feasibility is exactly the lattice-membership condition
`r in Col_Z(K)`.  Smith or Hermite normal form decides it.  Over
`Z[1/S]`, the same invariant-factor divisibilities are required away from
the inverted primes.

Once the old source passes, the only new arithmetic condition is

```text
(h(u)-lambda)A=0 mod 3.                              (1.4)
```

The fixed global resolution makes (1.1) finite and gives the primitive
relation-side owner needed to state (1.3).  It does not force (1.4) on the
production collar.

Feasibility, height and analytic rank are three different gates.  The
shortest integral lift is an optimization problem on the affine solution
lattice of (1.3).  Full analytic rank is a nonvanishing-minor condition on
the actual Roy packet.  Neither follows from the other two.

```text
COMBINED PRODUCTION-COLLAR LATTICE CRITERION          NECESSARY_AND_SUFFICIENT
INTEGER FEASIBILITY TEST                              SMITH_OR_HERMITE_MEMBERSHIP
OWNER-THREE COLLAR CONDITION                          qA=0_MOD_3
SHORTEST INTEGRAL LIFT                               SEPARATE_AFFINE_LATTICE_OPTIMIZATION
ANALYTIC PACKET RANK                                 SEPARATE_DETERMINANTAL_GATE
FIXED GLOBAL RESOLUTION ALONE CLOSES CRITERION        FALSE
CURRENT LITERAL SIX-ROW CANDIDATE TYPED AS ROY        FALSE
DIRECT B3 FOLDED PACKET FULL RANK                     FALSE
ARBITRARY-WINDOW ACTUAL ATTACHMENT                    OPEN
SCHANUEL PROVED                                       FALSE
```

## 2. Block matrix theorem

Put

```text
a_i=h_i E,
Q_0=(h_0-lambda)D^+,
Q_i=h_i D^+.                                         (2.1)
```

Regard the rows `Q_i` as the columns of a matrix `Q`.  If `s=rank(S)`, then
(1.3) is

```text
K = [ G   0   ],       r = [ g                 ],
    [ a   0   ]            [ 1-h_0 E           ],
    [ Q  -3I_s]            [ -Q_0^T            ].   (2.2)
```

Here the first block of unknowns is `u` and the second is `t^T`.  By
construction, solutions of the first row block are exactly the maps allowed
by the label grammar.  The second row is exactly owner normalization.  The
last block says both that the mod-three obstruction vanishes and that `t` is
the integral correction witnessing its vanishing.  This proves necessity
and sufficiency without an additional saturation assumption.

For any solution, put

```text
q=h(u)-lambda,
P=I+E q,
S_rel=I+z t.                                         (2.3)
```

Then `qE=0`.  Moreover

```text
t z=qD^+z/3=qE=0,                                   (2.4)
```

so both rank-one shears have determinant one, fix `E,z`, and satisfy

```text
P D^+=D^+ S_rel.                                     (2.5)
```

Conversely, a grammar-respecting owner-fixing relative shear forces an
integral row `t=qD^+/3`, hence produces a solution of (2.2).

The notation `G u=g` is the finite-label-grammar system previously written
as `M z=q`.  It is renamed here to avoid collision with the actual endpoint
map and its primitive certificate.

## 3. Incremental production-collar form

Suppose `u_0,t_0` solve the old-window system for `D`.  Write the next
parameters as `u=u_0+v`.  The retained-source and new-collar equations are

```text
G_new v                                      =g_new,
(h(u_0+v)-h(u_0))E                           =0,
(h(u_0+v)-h(u_0))D                           =0 mod 3,
(h(u_0+v)-lambda)A                           =0 mod 3.  (3.1)
```

These again form one integer system after adding slack rows multiplied by
three.  If the transported row is prefix-fixed, `v` has no row component
and (3.1) reduces exactly to (1.4).  This is the computable local acceptance
test for each production collar.

The criterion also identifies the failure certificate.  If (2.2) has no
integer solution, Smith/Hermite reduction emits a covector or invariant
factor witnessing either:

```text
grammar failure:       the required chain map is outside the label lattice;
owner failure:         no allowed transported row takes E to one;
collar failure:        a production column has nonzero q-value modulo three.
```

No analytic estimate can repair one of these arithmetic failures.

## 4. Exact shortest-lift layer

Assume (2.2) is feasible and choose one integral solution `w_0=(u_0,t_0)`.
All solutions form the affine lattice

```text
L_att=w_0+ker_Z(K).                                  (4.1)
```

For declared positive weights, define for example

```text
H(w)=max(||W_u u||_infinity, ||W_t t||_infinity),   (4.2)
```

or use the corresponding weighted `l1` norm.  The least-height attachment is

```text
H_min=min_{w in L_att} H(w).                         (4.3)
```

This minimum exists because the norm balls contain finitely many lattice
points.  Hermite normal form parametrizes `ker_Z(K)`; exact integer linear
programming or bounded closest-vector enumeration computes (4.3).  LLL or
floating-point least squares may suggest a witness but do not certify the
minimum.

It is useful to include `t` directly in (2.2): minimizing only grammar
coefficients can select a small comparison whose relative-DROC correction is
large.  Conversely, minimizing only `t` can hide large incidence or raw-row
coefficients.  The weights in (4.2) must charge every coefficient entering
the eventual determinant and Roy-height ledger.

A finite minimum is not automatically subcritical in a growing window.  A
uniform theorem must prove a bound for `H_min(q)` at every cutoff, with a
prefix-compatible choice of minimizers or near-minimizers.

## 5. Analytic rank is a separate gate

Let `R(u)` be the actual raw Roy packet supplied by the attachment.  The
required analytic rank `r` means

```text
rank R(u)>=r,                                        (5.1)
```

equivalently, at least one `r` by `r` minor is nonzero.  Equations (1.3)
only constrain chain incidence, owner normalization and a reduction modulo
three.  They contain no lower bound for a complex or archimedean minor.

Accordingly, the complete candidate test is ordered as follows:

```text
1. arithmetic feasibility: solve (2.2) over Z;
2. height feasibility: find a solution in the declared height ball;
3. analytic rank: evaluate and certify a required minor of R(u);
4. analytic smallness: prove the selected raw rows obey the Roy bound.
```

The order is computationally efficient, but the logical conditions are
independent.  Two raw packets of ranks one and two can be paired with the
same arithmetic system.  A shortest arithmetic lift can therefore remain
analytically rank deficient.  Conversely, a full-rank packet does not remove
a nonzero collar obstruction modulo three.

For a bounded height budget `B`, the fully combined finite decision problem
is still exact: enumerate or solve for the finite set

```text
{w in L_att : H(w)<=B}
```

and test the required minors.  What is not supplied here is a uniform
subcritical bound or a uniform nonvanishing minor for all relation primes.

## 6. Existing actual candidates

At actual window one, the literal six-total-row candidate satisfies the
combined arithmetic endpoint equations.  Its source correction has ledger

```text
(nnz,max,l1)=(40,18,232).                            (6.1)
```

It is prefix-stable in the checked later windows, but the six total rows are
not typed as the analytic Roy halo.  It therefore passes gates 1--2 in the
finite algebraic model and has no established input for gates 3--4.

The normalized direct-B3 folded candidate also passes the owner and
mod-three equations at window one.  Its correction ledger is

```text
(nnz,max,l1)=(24,108,640).                           (6.2)
```

However, the six-row raw packet has rank three.  This is an explicit actual
example in which arithmetic attachment succeeds while the requested full
bivariate analytic provider is absent.  Its growing checked height is a
second, independent failure mode.

Thus neither current finite candidate closes the production-collar
attachment theorem.  The criterion states exactly what a new comparison or
grammar constructor must prove and which parts cannot be inferred from
Smith divisibility alone.

## 7. Exact checker

Run

```powershell
python computations/check_t4_production_collar_attachment_lattice_criterion.py
```

The checker constructs the block system (2.2), verifies passing and failing
collars, enumerates a tiny affine solution lattice to certify its shortest
correction, exhibits rank-one and rank-two packets over identical arithmetic
data, and checks the two actual window-one ledgers without materializing
square shear matrices.
