# Projective syzygy-ratio lemma

## 1. Exact inequality retaining the certificate value

Let `M(P)=[c(P);B(P)]` be the integral curve Macaulay matrix and let

```text
a(P)=delta(M(P))/delta(B(P)),
d(P)=distance(c(P),row_R(B(P))).
```

For any integral certificate vector `x` with

```text
B(P)x=0,       E=c(P)x!=0,
```

we have the sharper inequality

```text
covol(Q(P))=a(P)/d(P)
 <= a(P) ||x||_2/|E|.                                  (1)
```

The earlier dual-certificate norm bound replaced `|E|/a` by the trivial
lower bound one. That is sufficient but can lose the decisive projective
height cancellation.

## 2. Homogeneous projective family

Suppose there are finitely many polynomial certificate vectors `x_i(P)` such
that

```text
B(P)x_i(P)=0,
deg_P x_i=r_i,
E_i(P)=c(P)x_i(P),       deg_P E_i=r_i+1,
```

and the `E_i` have no common nonzero complex zero. On the unit coefficient
sphere define

```text
C_x=max_i sup ||x_i(P)||,
delta_E=inf_(||P||=1) max_i |E_i(P)| > 0.
```

For arbitrary nonzero `P`, choose an index attaining the maximum after
normalization. Homogeneity and (1) give

```text
covol(Q(P))
 <= a(P) (C_x/delta_E) / ||P||.                         (2)
```

Consequently

```text
log covol(Q(P))
 <= log a(P)-h(P)+log(C_x/delta_E)+O(log dim P).         (PSR)
```

The coefficient degree `r_i` cancels exactly. It may grow proportionally to
`A` without creating an `A h(P)` term.

## 3. Correct two-part theorem

It is enough to prove

```text
log a(P)
 <= O_G(K log K+B^2 log(B+2)+L^2+h_orbit),               (F)

log(C_x/delta_E)
 <= O_G(K log K+B^2 log(B+2)+L^2+h_orbit).               (A)
```

Then `(PSR)` is the required `(DLA)` with a favorable `-h(P)` term. Part
`(F)` is the Hasse--Smith local torsion-length problem. Part `(A)` is a
projective syzygy-cover condition number; unlike a small-certificate theorem,
it is compatible with certificate degree growing along the global-syzygy
ladder.

## 4. Relation to the exact low-degree calculations

For `A=1,2`, coefficient-linear syzygies have quadratic constants with no
common projective zero, so `(PSR)` applies directly with `r=1`. For `A=3`,
their common zero set is exactly the plane `P=a+cW`; on that plane the orbit
generators themselves are nonzero constants. Higher-degree global syzygies
can cover this stratum, and every such certificate still has constant degree
one larger than vector degree.

At `A=4`, no coefficient-linear boundary syzygy exists, but exact modular
rank certificates prove at least 67 genuinely active coefficient-quadratic
directions. At `A=5`, an exact integer rank computation proves 80 active
quadratic directions. Thus the expected degree ladder begins

```text
A=1,2,3: degree-one boundary rows,
A=4,5:   degree-two boundary rows.
```

The live asymptotic task is to construct a projectively basepoint-free ladder
with structural condition number `(A)`, not to keep its coefficient degree
bounded.

The finite and archimedean parts can be controlled by one object. If the
integral syzygy constants satisfy an arithmetic Nullstellensatz identity
`D p_j^nu=sum_i F_(j,i)E_i`, then primitivity gives `a(P)|D`, while the same
identity bounds their archimedean nonvanishing. See
`SYZYGY-RESULTANT-PRINCIPLE.md`.

Global polynomial syzygies are not needed for pointwise existence. On each stratum
`rank B(P)=r`, signed `r`-minors of a spanning row chart give a pointwise
kernel vector, and its certificate value is the adjacent `(r+1)`-minor of
`[B;c]`. Taking all charts gives a finite pointwise cover with the same
degree shift `r -> r+1`, but its condition number can diverge near a rank
drop because special-fibre kernel vectors need not lift. The asymptotic issue
is therefore kernel-sheaf saturation plus the structured condition number.
See
`STRATIFIED-COFACTOR-COVER.md`.

In the actual curve Macaulay model, uniform projective basepoint-freeness
gives a cutoff `E=D+O_G(1)` for which `M` and `B` have constant full row rank.
The signed maximal cofactors of `B` are then global syzygies and their values
are exactly the basepoint-free maximal minors of `M`. Hence the projective
cover exists unconditionally once the projective zero estimate, including
points at infinity, is supplied. See
`UNIFORM-RANK-KERNEL-BUNDLE-LEMMA.md`.
