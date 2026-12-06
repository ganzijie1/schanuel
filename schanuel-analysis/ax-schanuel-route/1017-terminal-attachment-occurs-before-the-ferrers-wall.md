# Terminal attachment occurs before the Ferrers wall

Status: theorem for the grading and for the chart-to-terminal boundary map;
no-go for attaching the right-capped Ferrers states to the first finite-source
crossing.  The remaining map from the terminal carrier to the circuit
Macaulay inverse system is not supplied by this attachment.

Actual-matrix update: Note 1020 proves for `2<=L<=5` that the contracted
Ferrers columns span the complete preterminal kernel and that this boundary
map has the asserted rank inside the new terminal kernel.  It also computes
the complementary relation quotient `Ex_L`; `Ex_L` is not the carrier
`P_L`.

## 1. The critical vertices after Ferrers contraction

Let `B=2L+1`, and use the unit contraction of Notes 1015--1016.  In layers
`H<=3` its lower-chart survivor is `V_(0,H)`.  For `H>=4` it is

```text
V_(u_0(H),H),
u_0(H)=H-1-2 floor((H-1)/3),                    (1.1)
```

until the artificial right cap `c=L-1` is reached.  Put `r_*(H)` for the
power of `P` on this survivor.  Direct substitution in Note 1013 gives

```text
r_*(0)=r_*(1)=1,  r_*(2)=2,  r_*(3)=3,

H=3k+1: r_*(H)=2k+1,
H=3k+2: r_*(H)=2k+2,
H=3k+3: r_*(H)=2k+3                     (H>=4). (1.2)
```

Equivalently, the critical vertices of operator order `r` are

```text
r=1:             H=0,1,
r=2m:            H=3m-1,
r=2m+1 >=3:      H=3m,3m+1.                     (1.3)
```

Thus one chart has two states in block one, one state in every positive
even block, and two states in every odd block.  This is the literal
Ferrers realization of the minimal `2,1,2,1,...` one-chart profile.

## 2. The first source crossing cannot see the cap

Let `Q_L` be the first terminal radial shell of Note 198.  Its Euclidean
division has the form

```text
Q_L=L B+s_L,          0<s_L<B.                  (2.1)
```

A relation `P^r F`, shifted by a nonnegative coefficient index `q`, first
meets shell `Q_L` precisely when

```text
q=Q_L-rB.                                      (2.2)
```

Consequently the active terminal Ferrers states are exactly

```text
A_L={H:r_*(H)<=L}.                              (2.3)
```

They form an initial interval.  If `L=2m` or `2m+1`, respectively,

```text
L=2m:       A_L={0,...,3m-1},   |A_L|=3m,
L=2m+1:     A_L={0,...,3m+1},   |A_L|=3m+2.     (2.4)
```

### Theorem 2.1 -- terminal-before-wall

For every `L>=2`, no member of `A_L` is a right-wall or capped survivor.

### Proof

The low-layer matching `H<=3` retains `c=0`, so it is not capped.  For
`H>=4`, solve `u_0(H)>=L-1` in the three residue classes of (1.2).  The
least possible operator orders are

```text
H=3k+1:  r_* >=2L-1,
H=3k+2:  r_* >=2L-2,
H=3k+3:  r_* >=2L-3.                            (2.5)
```

For `L>=4` all exceed `L`.  The cases `L=2,3` are read directly from
(1.2): their active sets are `{0,1,2}` and `{0,1,2,3,4}`, and the low
matching or (1.1) keeps `c<L-1`.  Hence no capped state admits the
nonnegative terminal shift (2.2).  QED.

In particular, a proposed map from the capped states to the first terminal
shell has the wrong grading: it would require `q<0`.  The cap belongs to a
formal continuation beyond finite-source saturation, not to the terminal
attachment.

## 3. The actual boundary map

Let `S_L^-` be the free space on the lower critical states `e_H`,
`H in A_L`, and let `S_L^+` be its reflected copy.  Use the unmatched raw
vertex `G_(u_0(H),H)` (and `G_(0,H)` in the low layers) as the section of
the Schur cokernel.  One may equivalently use the corrected triangular HPL
section; the difference is a combination of Ferrers edge syzygies.
Applying the actual Hermite relation map and using the shift (2.2) gives a
relation through shell `Q_L`.  Define

```text
beta_L(e_H)=res_(Q_L) kappa(G_(u(H),H),Q_L-r_*(H)B),      (3.1)
```

and define it on `S_L^+` by chart reflection.

Write `J_<` for all rows below `Q_L`, `J_*` for the shell map, and

```text
P_L=V_L/im(J_<).                                (3.2)
```

Since the full lifted column is an actual relation,

```text
J_* beta_L(e_H) in im(J_<).                     (3.3)
```

Therefore `beta_L` is a chain map

```text
S_L^- direct_sum S_L^+  --->  [ H_* -> P_L ],           (3.4)
```

with the source placed in the kernel degree and with zero source
differential.  This is the canonical terminal attachment of the reduced
Ferrers complex.

### Theorem 3.1 -- triangular injectivity

The map `beta_L` is injective.  Its image has dimension

```text
2|A_L|=3L+(L mod 2)=delta_L.                    (3.5)
```

### Proof

The monic term of `P^r` in the lower chart contributes with nonzero
coefficient `Q_L!/(Q_L-rB)!` to the ordinary coefficient-row label

```text
ell_(Q_L, H-L-Q_L).                             (3.6)
```

After the derivative-row normalization of Note 1001 and removal of the
common shift factorial, this diagonal coefficient is one.  A corrected
Schur/HPL section is the identity on its critical vertex plus terms of
strictly lower `H`; hence (3.6) remains the diagonal entry of a triangular
terminal restriction matrix.  Different `H` give different labels.
Reflection gives labels `ell_(Q_L,L+Q_L-H)` on the upper chart; the two
sets have opposite signs and are disjoint.  Thus every diagonal entry is
a unit and `beta_L` is injective.  Formula (3.5) follows from (2.4).
QED.

At shell `q` Note 94 removes

```text
delta_(floor(q/B))=3 floor(q/B)+(floor(q/B) mod 2)       (3.7)
```

rows from the raw central interval.  Since `floor(Q_L/B)=L`, (3.5) is
exactly the terminal chart-boundary deficit.  For `L=2,3` it gives `6,10`,
the spaces called `Bdry_L` in Note 1004.

## 4. What this does not map to

The chain map (3.4) removes the intrinsic chart boundary from the terminal
shell.  If finite-source saturation is known, it participates in the exact
sequence

```text
0 -> Ex_L -> H_*/im(beta_L) -> P_L -> 0.         (4.1)
```

It does not identify any wall state with `P_L`, and it does not produce a
map from `P_L` to the circuit Macaulay inverse system.  Indeed:

1. the wall/capped states are absent by Theorem 2.1;
2. `im(beta_L)` is in the relation kernel, whereas the pointed anchor is a
   nonzero class in the quotient `P_L` (Note 1004);
3. coordinate deletion of the terminal shell is not Macaulay contraction;
4. full circuit-ideal annihilation still requires the multiplication-linear
   comparison `Psi` of Notes 995--1000.

Thus the Ferrers-to-terminal source map is now explicit, but the next arrow

```text
pointed quotient of P_L  --->  D_N(I)                    (4.2)
```

remains a separate relative-Hom/Koszul obstruction.  No capped-state
identification can supply (4.2), because those states occur only after the
source has already crossed saturation.

## 5. Verification

Run

```text
python tools/check-terminal-ferrers-attachment.py
```

The checker verifies (1.2)--(3.7), cap exclusion, nonnegative shifts, and
the disjoint terminal pivots for `2<=L<=200`.  It constructs the literal
Ferrers survivor columns through `L=5`.  For `L=2,3` and two prime fields,
it also checks that their terminal restrictions have ranks `6,10` and span
the same terminal subspace as the independently constructed minimal chart
columns.
