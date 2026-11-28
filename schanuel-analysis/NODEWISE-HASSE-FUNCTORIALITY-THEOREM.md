# Nodewise Hasse functoriality and the exact production interface

Date: 2026-11-26

## 1. Verdict

Fix a finite node set `X`.  At each node `x in X`, choose a derivation
`delta_x` of a characteristic-zero integral differential ring `S`, an
evaluation homomorphism `ev_x:S->K_x`, and a jet cutoff `h_x`.  If `C` is
any fixed finite based free `S`-complex, then the nodewise evaluated Hasse
complex

```text
H_X(C)=direct_sum_(x in X) ev_x J_(h_x)^(delta_x)(C)          (1.1)
```

is canonically node graded.  Its differential commutes with every node
projector.  Thus arbitrary-resolution Hasse prolongation, evaluation after
prolongation, direct sum over nodes, and signed tensor totalization performed
fiberwise over the same node do not mix nodes.

This statement is formal but non-vacuous: it applies to an arbitrary fixed
free resolution even when `delta_x` is not tangent to its relation ideal.
In that non-tangent case it is an ambient prolonged complex, not a resolution
of a differential quotient on `H_0`.

The theorem does **not** imply that the current production/four-face object
is node preserving.  Its production columns have labels `(s,m,k)` while the
target rows have labels `(t,j,r)` with no node label `m`.  The production map
therefore folds different nodes into a shared target before the complete
signed differential has been emitted.  Extra node-graded target and face
interfaces are necessary.

## 2. Arbitrary-resolution theorem

For a polynomial matrix `A`, put

```text
J_h^delta(A)_(r,b)=binom(r,b) delta^(r-b)(A),  0<=b<=r<=h,
J_h^delta(A)_(r,b)=0,                         b>r.            (2.1)
```

The binomial identity and Leibniz rule give

```text
J_h^delta(A)J_h^delta(B)=J_h^delta(AB).                 (2.2)
```

Consequently, for every node `x`,

```text
ev_x(J(d_(i-1))) ev_x(J(d_i))
 =ev_x(J(d_(i-1)d_i))=0.                               (2.3)
```

Let `e_x` denote the coordinate projector onto the `x` summand of (1.1).
The nodewise differential is

```text
d_H=direct_sum_x ev_x(J_(h_x)^(delta_x)(d_C)).          (2.4)
```

It follows directly that

```text
d_H e_x=e_x d_H,        e_x e_y=0 for x!=y,
sum_x e_x=id.                                            (2.5)
```

This proves **NodewiseHasseFunctoriality**.  It uses no compatibility between
`delta_x` and `delta_y`; in particular the Roy directions may vary with the
node.  It also uses no tangency of a relation prime.  Non-tangency is retained
in the off-diagonal Hasse blocks before applying `ev_x`.

The word "nodewise" is essential.  A single Hasse matrix with one derivation,
followed by evaluations at several points, is another valid way to construct
the same individual jet values, but node preservation is the direct-sum
statement (2.5), not a property of an unlabelled scalar sum of those values.

## 3. Signed totalization theorem

Let `P_x` be a based chain complex for each node and assume its differential
is internal to that node.  Form the fiberwise totalization

```text
T_X=direct_sum_x Tot(P_x tensor ev_x J_(h_x)^(delta_x)(C)),
D_x(p tensor c)=d_(P_x)p tensor c
                 +(-1)^deg(p) p tensor d_(H_x(C))c.          (3.1)
```

The usual middle-term sign cancellation gives `D_x^2=0`.  Since
`D=direct_sum_x D_x`, it also gives

```text
D e_x=e_x D.                                                (3.2)
```

Hence signed tensor totalization itself cannot mix nodes.  More generally,
if a production complex `P` is already node graded, the following are
equivalent for every differential block `a:P_i->P_(i-1)`:

```text
a preserves every node summand;
a e_x=e_x a for every x;
e_y a e_x=0 for every x!=y.                                (3.3)
```

Equation (3.3), not square-zero or four-face support, is the exact incidence
criterion needed by the Roy-halo theorem.

## 4. Why the actual production fold is not covered

The actual displayed production entry is

```text
Phi[(t,j,r),(s,m,k)]
 =2^(mj) binom(r,t-s) m^(t-s)
    (k)_(r-t+s) j^(k-r+t-s).                               (4.1)
```

Its source records `m`, but its target row `(t,j,r)` does not.  The smallest
two-node witness is

```text
q=0, M=2, E=1, B=0, R=0,
Phi[(0,0,0),(0,0,0)]=1,
Phi[(0,0,0),(0,1,0)]=1.                                   (4.2)
```

Thus one target coordinate receives nonzero contributions from two distinct
node summands.  There cannot be mutually orthogonal target projectors with
the same node set that make this literal matrix commute with all source node
projectors.  This is a fold map

```text
direct_sum_m source_m -> shared coefficient target,          (4.3)
```

not a node-degree-zero differential.  Hasse functoriality neither causes nor
repairs this loss of grading.

This does not prove that a node-preserving replacement is impossible.  One
may first duplicate the coefficient target nodewise and postpone the fold.
But the fold kernel, saturation, primitive constant, evaluation, Smith charge
and weighted metric would then have to be carried on the same enlarged
complex.  No current theorem supplies those comparisons.

## 5. Sufficient production/four-face interface

The production and all four face blocks become node preserving if the same
actual based object supplies the following six conditions.

1. **Integral node grading.**  Every chain module has a specified based
   decomposition `P_i=direct_sum_x P_(i,x)` and integral coordinate
   projectors `e_(i,x)`.
2. **Block incidence.**  Every production, Spencer, conormal, relation-lift
   and face block satisfies `d_i e_(i,x)=e_(i-1,x)d_i`.
3. **Fiberwise Hasse decoration.**  The copy attached to node `x` is exactly
   `ev_x J_(h_x)^(delta_x)(C)`; no external tensor product pairs node `x`
   with a different node.
4. **Node-graded truncation.**  Window projections, forward-closure maps,
   homotopies and adjacent collars commute with every `e_x`.
5. **Unfolded evaluation.**  The quantitative halo estimate is applied to
   `direct_sum_x ev_x` before any scalar sum or common-target fold.
6. **Controlled fold comparison.**  If the production endpoint must use the
   shared target (4.3), an explicit chain comparison must carry its kernel,
   saturation, constant, finite charge and metric distortion.  Its height
   must be subcritical and charged once.

Conditions 1--5 imply node preservation of the unfolded signed totalization
by (3.2)--(3.3).  Condition 6 is additionally required to identify that
unfolded object with the actual production endpoint.  A four-face support
statement, `D^2=0`, or equality of ranks does not imply any of these clauses.

For the displayed diagonal Spencer arrow

```text
(s,m,k)->(s-1,m,k-1),                                   (5.1)
```

Condition 2 holds: `m` is unchanged.  For arbitrary-resolution Hasse blocks,
Conditions 2--3 hold by construction in (1.1).  For the complete actual
production/four-face differential, Conditions 1, 2, 4 and 6 have not been
emitted; (4.2) shows that they fail for the literal shared-target production
matrix unless an unfolded target and a new comparison are added.

## 6. Exact status

```text
NodewiseHasseFunctoriality for arbitrary fixed resolutions     CLOSED;
fiberwise signed tensor totalization preserves nodes           CLOSED;
displayed diagonal Spencer arrow preserves m                   CLOSED;
literal shared-target Phi is node graded                       FALSE;
node-unfolded actual production/four-face replacement          OPEN;
controlled comparison back to the actual endpoint              OPEN;
CRC-1 ROY-HALO                                                  OPEN;
CRC-1 / Gate I / Schanuel conjecture                            OPEN.
```

The new theorem closes the formal incidence question for the relation Hasse
factor.  It sharpens the remaining supplier: the missing object is not a new
higher-Hasse coherence law, but a node-unfolded production/four-face complex
and a controlled comparison with the actual folded endpoint.

## 7. Reproducible certificate

Run

```text
python computations/nodewise_hasse_functoriality.py
```

The checker verifies Hasse functoriality for two distinct node derivations on
a non-Koszul Hilbert--Burch complex, block-diagonality after evaluation,
node preservation of a signed fiberwise totalization, equivalence of the
projector and off-diagonal-block criteria, and the exact production-fold
witness (4.2).  The arbitrary-order proof is (2.2); finite matrices are a
regression certificate rather than the source of the theorem.
