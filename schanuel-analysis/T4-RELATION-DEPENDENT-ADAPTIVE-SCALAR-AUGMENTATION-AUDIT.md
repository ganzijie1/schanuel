# RelationDependentAdaptiveScalarAugmentation audit

Date: 2026-11-27

## 1. Verdict

A relation-dependent high-rank **graph cocycle packet** can be declared before
the Roy-short vector is selected.  For a based relation boundary

```text
J:L -> B
```

and a matrix `H:B->Z^K` of candidate rows, put

```text
d_graph=(J,I_L):L -> B direct-sum L,
E_H=(H,-HJ):B direct-sum L -> Z^K.                  (1.1)
```

Then

```text
E_H d_graph=0,             E_H i=H,                 (1.2)
```

where `i(b)=(b,0)`.  Thus all candidate restrictions can be made relation
cocycles simultaneously, without selecting a winning coordinate.

This does **not** produce the requested same-object adaptive integer.  There
are two independent obstructions.

1. Equation (1.2) preserves the restriction `H` on the old object.  If `H`
   consists of transverse factorial coefficient rows, they remain coefficient
   rows and have no Roy-halo estimate.  If `H` consists of Roy orbit rows,
   they are small, but factorial nonvanishing does not apply to them.
2. The graph target changes the endpoint.  An elementary completion which
   restores the endpoint and normalizes `K` independent integer coordinates
   requires a primitive rank-`K` owner modulo `im J`.  The actual finite SKI
   has one primitive constant owner.  It cannot normalize an adaptive family
   of rank `K>1` without changing the owner.

Selecting one coordinate first reduces the construction to the rank-one
`RoyAdaptedRankOneReturn`, namely DROC.  Selecting it after seeing the
Roy-short vector makes the chain object depend on the Minkowski output and is
not a predeclared actual chain map.  Predeclaring all choices requires a new
high-rank owner and its finite/metric ledger.  Even the fixed rank-one DROC is
not emitted by the current actual label grammar; its smallest packet has the
known modulo-three source obstruction and the normalized same-object SKI
comparison remains open.

```text
PRESELECTION HIGH-RANK GRAPH COCYCLE PACKET             PROVED
GRAPH PACKET PRESERVES OLD RESTRICTIONS                  PROVED
COEFFICIENT ROW BECOMES ROY ORBIT ROW BY TOTALIZATION    FALSE
OWNER-PRESERVING K-COORDINATE COMPLETION NEEDS RANK K    PROVED
COCYCLE/BEZOUT EQUATIONS ALONE PRESERVE SMITH OWNER       FALSE
ACTUAL FIXED CONSUMER OWNER RANK                         1
POSTSELECTION RANK-ONE COMPLETION IS PREDECLARED         FALSE
FIXED PRESELECTION RANK-ONE ROUTE                        EXACTLY DROC
CURRENT ACTUAL GRAMMAR EMITS EVEN RANK-ONE DROC          FALSE
NORMALIZED SAME-OBJECT SKI                               OPEN
RELATION-DEPENDENT ADAPTIVE SCALAR ESCAPE                NOT OBTAINED
SCHANUEL PROVED                                          FALSE
```

## 2. What relation totalization really supplies

Let `J` be the evaluated Hasse/Koszul relation boundary on a finite,
forward-closed based window.  For any predeclared row packet `H`, (1.1) is a
literal integral identity.  No inverse of `J` is used.  For a fixed relation
prime, the entries of `HJ` and their returned Leibniz cells have the already
proved subcritical height

```text
O_p(H_jet log(M+1)+H_jet+log(H_jet+1))=o(N^u).       (2.1)
```

This is useful: relation dependence can cancel the failure of a row to kill
relation boundaries without paying the critical interpolation inverse.

But the equality `E_H i=H` is also a strict invariant.  Totalization has not
changed which functional is read on the old ambient object.  It has only
added conormal coordinates which make that functional closed.  Therefore it
cannot by itself identify the two packets

```text
R(P) = Roy orbit jets of P(z,exp z),
Lambda(P) = coefficients of (D^h P)(V,3).            (2.2)
```

Choosing `H=R` gives closed Roy rows.  Choosing `H=Lambda` gives closed
factorial rows.  The graph formula does not prove `R=Lambda`, nor does it
transfer nonvanishing from one restriction to the other.

## 3. Prime-ideal minimal counterexample

The distinction survives after the relation prime is fixed.  In

```text
S=Q[X,Y],
p=(g),                 g=Y-1-X,
D=partial_X+Y partial_Y,
z=(0,1),
```

the ideal `p` is prime and

```text
g(z)=0,                (Dg)(z)=0.                    (3.1)
```

Thus the order-zero and order-one Roy orbit rows both kill the relation
generator at `z`.  The transverse fixed-`Y=3` polynomials are instead

```text
g(V,3)=2-V,            (Dg)(V,3)=2.                  (3.2)
```

Their coefficient rows do not kill the same relation boundary.  A graph
correction can extend either coefficient row to a cocycle, but by (1.2) its
restriction to the old polynomial remains the value in (3.2), not the orbit
value in (3.1).  Any claim that totalization alone identifies them is already
false for this principal prime.

## 4. Exact rank requirement for a same-endpoint completion

There is a natural high-rank candidate for the elementary DROC completion,
and it displays the missing owner explicitly.  Suppose:

```text
E:Z^K -> B                         is a based owner block,
H E=I_K,
HJ=D B_0,
B_0 A=-I_K,                       D=diag(d_1,...,d_K). (4.1)
```

Here `B_0:L->Z^K` is primitive/surjective and `A:Z^K->L` is an integral
right Bezout section.  Define

```text
X=E D+J A,
D' = [ J    X ] : L direct-sum Z^K -> B direct-sum Z^K,
     [-B_0  0 ]

epsilon=(H,D).                                           (4.2)
```

Then

```text
epsilon D'=0.                                            (4.3)
```

This proves the simultaneous cocycle equations.  It does **not**, from the
displayed hypotheses alone, prove that `D'` is integrally equivalent to
`diag(J,I_K)`.  Such a based equivalence, or an equivalent primitive
common-owner theorem, is an additional requirement.

The failure already occurs in rank one.  Take

```text
J=(1,2)^T,       E=(1,0)^T,       h=(1,0),
d=b=1,           a=-1.                                  (4.4)
```

Then `hE=1`, `hJ=db`, `ba=-1`, and the DROC formula gives

```text
D' = [ 1   0 ]
     [ 2  -2 ]
     [-1   0 ].                                         (4.5)
```

The nonzero Smith factors of `D'` are `(1,2)`, while those of
`diag(J,1)` are `(1,1)`.  The cocycle is normalized and closed, but a new
`Z/2Z` owner has appeared.  Therefore the abstract Bezout formula cannot be
called owner-preserving without a further saturation/Smith hypothesis.  The
actual finite DROC packet may have extra structure, but that must be checked
on the actual labelled matrix.

The normalization `HE=I_K` forces

```text
rank(E mod im J)>=K.                                     (4.6)
```

In particular a single primitive constant owner `E:Z->B` has
`rank(HE)<=1`; it cannot normalize two or more independent candidate
coordinates.  Duplicating that owner creates a new rank-`K` endpoint rather
than an owner-preserving augmentation.  Its Smith, metric and Roy comparison
must be proved anew.

This rank statement is separate from the size of the relation resolution.
A large Hasse/Koszul target supplies many labels, but labels are not
independent normalized owners.  Totalization cannot promote one consumer
line to `K` consumer lines by copying it.

## 5. Reduction to DROC and normalized SKI

For `K=1`, (4.1)--(4.3) are the cocycle part of the rank-one row-adapted
return isolated as DROC.  It is the right candidate when one Roy row `h` is
fixed before the auxiliary vector is chosen, provided the actual Smith and
same-owner comparison is also supplied:

```text
epsilon d'=0,
epsilon(E)=1,
epsilon i=h.                                            (5.1)
```

The fixed six-term row in the actual finite SKI is of this form.  If its six
ambient values are literally the proved Roy-polydisc rows, the analytic cost
is only its fixed `l1` norm.  This is the known scalar DROC route and does not
use adaptive factorial extraction.

The counterexample (4.4)--(4.5) adds a finite-owner condition to this known
route; it does not invalidate an actual matrix-specific DROC certificate.

For the adaptive factorial proposal, the winning row depends on which
coefficient of `JP` is nonzero.  There are only two options:

1. Build the rank-one completion after inspecting `P`.  Then the endpoint,
   incidence matrix and augmentation depend on `P`, so they were not present
   in the lattice problem which selected `P`.
2. Build all candidates beforehand.  Then (4.6) requires the corresponding
   high-rank owner, while the actual endpoint provides only the constant
   line.  A direct sum of rank-one DROC copies changes the owner and repeats
   the comparison problem.

Furthermore, the current actual grammar does not emit the required rank-one
pair.  In the smallest checked packet every existing source column has
constant coordinate in `3Z`, whereas the DROC Bezout return column has
constant coordinate `1`.  Thus it is not in the existing integral source
span.  Admitting the new elementary pair is an endpoint-category extension,
not a consequence of prime totalization.

Even after admitting it abstractly, the actual-labelled theorem must still
identify (5.1) with the same Roy rows and the normalized SKI consumer.  This
is precisely the existing `CONORMAL-CORRECTED-ROY-SMALL-NORMALIZED-COCYCLE`
and `NORMALIZED-EVALUATION-COMPATIBLE-SKI` gap.

## 6. Why adaptivity does not evade the earlier rank-one inverse theorem

The present result does not contradict the rank-one interpolation lower
bound.  A genuine DROC uses a relation-dependent arithmetic chain identity;
it does not recover an integer by analytically inverting the small Roy
packet.  Such an identity remains a logically possible proof mechanism.

What is ruled out here is obtaining the identity for an adaptively selected
factorial coordinate merely by placing all coefficient rows in a relation
totalization.  The old restrictions remain coefficient rows.  If a later
linear comparison turns one into a Roy row on the selected vector, it is
again a post-hoc intertwiner and incurs the critical inverse cost.  If the
comparison is literal and predeclared, it is exactly the missing DROC/SKI
same-object map and requires the owner data of Section 4.

## 7. Status

Closed here:

```text
all candidate rows admit a preselection graph-cocycle completion;
graph completion alone is not a same-endpoint construction;
relation correction preserves each old ambient restriction;
a K-coordinate owner-preserving completion requires K primitive owners;
the cocycle and Bezout identities alone do not preserve the Smith owner;
the actual rank-one owner cannot host a growing adaptive packet;
the surviving fixed-scalar construction is DROC, not a new adaptive route.
```

Still open:

```text
an actual-labelled rank-one DROC constructor for every admissible relation;
its literal normalized comparison with the existing SKI consumer;
or a genuinely new high-rank owner with complete finite and metric ledger.
```

## 8. Exact checker

Run

```powershell
python computations/check_t4_relation_dependent_adaptive_scalar_augmentation.py
```

The checker verifies the graph-cocycle identity, the restriction invariant,
the principal-prime counterexample, a rank-two elementary completion with a
genuine rank-two owner, the rank-one Smith counterexample to unconditional
owner preservation, failure of rank-two normalization through a rank-one
owner, and the existing modulo-three actual-grammar obstruction.
