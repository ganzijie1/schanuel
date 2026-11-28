# T4 fixed-B q-tower control audit

## 0. Outcome

There are two different q-directions, and conflating them creates a false
Iwasawa-style tower.

For fixed `B,T`, higher jet order gives canonical inclusions

```text
P_(q+1) subset P_q,   A_(q+1) subset A_q.                 (0.1)
```

They induce a natural map

```text
Gbar_(q+1) -> Gbar_q.                                    (0.2)
```

The map is compatible with the Delta-stable relation closure, but it need not
be surjective.  At

```text
(q,B,T,p)=(7,7,23,2),                                   (0.3)
```

the source has trivial 2-primary part, the target is `(Z/2)^8`, and

```text
coker=(Z/2)^8.                                           (0.4)
```

The terminal residual simultaneously drops from one to zero.  Thus no
surjective terminal-character control theorem can be extracted from this
tower.

For the moving maximal half-rank cutoff `T_q=B floor(q/2)`, every odd-to-even
step also changes the coefficient space.  The obvious truncation map fails to
preserve the Hasse-integral lattice already at `q=3 -> 4, B=4`.  Hence these
moving-cutoff objects do not form a natural inverse system by coefficient
truncation.

## 1. Fixed-degree functoriality

Write

```text
P_q=I_B^q(T),
A_q=sum_(k=1)^T Delta^k P_q,
N_q=W_q^+ + L_T D_der(P_q),
Nbar_q=sum_(j>=0) Delta^j N_q,
Gbar_q=A_q/Nbar_q.                                      (1.1)
```

All polynomials have degree at most `T`.  Requiring Hasse jets of orders
`0,...,q` to be integral is stronger than requiring orders `0,...,q-1`, so
`P_(q+1) subset P_q`.  Difference operators, the new-node inclusion, and the
cleared logarithmic derivative construction commute with the identity map on
the rational coefficient space.  Consequently

```text
A_(q+1) subset A_q,   N_(q+1) subset N_q.               (1.2)
```

Applying each power of `Delta` to (1.2) proves

```text
Nbar_(q+1) subset Nbar_q.                               (1.3)
```

Thus (0.2) is well-defined.  This proof does not require raw `N_q` itself to
be Delta-stable.

The reverse direction has no analogous identity-induced map: generally
`P_q` is not contained in `P_(q+1)`.  A map `Gbar_q -> Gbar_(q+1)` would need
an extra, noncanonical lifting or projection choice.

## 2. Exact kernel and cokernel

Let `i:A_(q+1)->A_q` be the inclusion.  The induced map has the basis-free
control formulas

```text
ker = i^(-1)(Nbar_q intersect i(A_(q+1)))/Nbar_(q+1),
coker = A_q/(i(A_(q+1))+Nbar_q).                        (2.1)
```

Therefore a genuine control theorem would have to bound both the failure of
relations to descend exactly and the failure of `A_(q+1)` to cover `A_q`
modulo `Nbar_q`.  Delta-closure compatibility alone controls neither term.

For (0.3), exact HNF/SNF computation gives

```text
Gbar_7[2^infinity] = (Z/2)^8,
Gbar_8[2^infinity] = 0,
ker[2^infinity] = 0,
coker[2^infinity] = (Z/2)^8.                            (2.2)
```

The ambient inclusion has positive Smith exponents

```text
1,1,1,1,3,3,3,3,                                      (2.3)
```

while both raw relation lattices are already Delta-stable.  Thus the failure
is not an artifact of the closure repair.

## 3. Terminal functional obstruction

Let `eta_q(B,T,p)` denote the terminal residual length after the factorial
baseline is removed.  At (0.3),

```text
eta_7(7,23,2)=1,     eta_8(7,23,2)=0.                   (3.1)
```

The target therefore carries a surjective terminal character to `Z/2`, while
the source has no 2-primary quotient from which that character could be
controlled.  Pullback along (0.2) is zero on the relevant primary part.

In the declared lexicographic box

```text
2<=q<=7, 2<=B<=7, 2<=T<=floor(qB/2), p<=B,              (3.2)
```

(0.3) is the first exact terminal-residual drop.  This is bounded-scan
minimality, not an unbounded theorem about every `B`.

## 4. Moving half-rank cutoff

Set `T_q=B floor(q/2)`.  At even-to-odd steps, `T_q` is unchanged and the
fixed-degree map applies.  At odd-to-even steps, the cutoff rises by `B`, so
one would need a map from the larger coefficient space back to the smaller
one.  Coefficient truncation is the obvious candidate, but it is false on
the integral lattices.

Take `q=3`, `B=4`, so `T_3=4` and `T_4=8`.  The polynomial

```text
f(x)=(-7 x^4-4 x^5-2 x^6-4 x^7+x^8)/8                 (4.1)
```

has integral Hasse jets of orders `0,1,2,3` at `0,1,2,3`; hence
`f in I_4^4(8)`.  Its degree-four truncation is `-7x^4/8`, whose value at
`x=1` is `-7/8`.  Therefore

```text
trunc_4(f) notin I_4^3(4).                              (4.2)
```

The failure occurs before forming `A`, `Nbar`, or `Gbar`.  Delta closure and
terminal functionals cannot repair a transition map that is undefined on
the underlying `P` lattice.

## 5. Eventual stabilization and consequence

For fixed `T`, all Hasse derivatives of a degree-at-most-`T` polynomial above
order `T` vanish.  Hence

```text
P_q=P_(T+1), A_q=A_(T+1), Nbar_q=Nbar_(T+1), Gbar_q=Gbar_(T+1)
for q>T.                                                (5.1)
```

Thus every fixed-`T` q-tower is eventually constant.  It contains only
finitely many nontrivial transitions and cannot by itself supply an
unbounded Iwasawa variable.  The moving half-rank family avoids stabilization
only by changing `T`, but then loses the natural truncation transition.

What survives is a finite comparison method: (2.1) gives exact kernel and
cokernel targets at each fixed degree.  What fails is a uniform surjective
control system capable of transporting terminal characters through all q.

## 6. Status

```text
FIXED_T_NATURAL_MAP_GBAR_QPLUS1_TO_GBAR_Q: PROVED
FIXED_T_DELTA_CLOSURE_COMPATIBILITY: PROVED
FIXED_T_SURJECTIVE_CONTROL: FALSE
FIXED_T_COUNTEREXAMPLE: (q,B,T,p)=(7,7,23,2), coker=(Z/2)^8
FIXED_T_TERMINAL_CHARACTER_CONTROL: FALSE
MOVING_HALFRANK_TRUNCATION_PRESERVES_P: FALSE
FIXED_T_STABILIZES_FOR_Q_GREATER_THAN_T: PROVED
IWASAWA_STYLE_Q_TOWER_AVAILABLE: FALSE
DELTA_SATURATED_HALFRANK_MAXIMAL_CYCLIC_IMAGE_LEMMA: OPEN
SCHANUEL_PROVED: FALSE
```

## 7. Reproduction

Run:

```powershell
python computations/check_t4_fixed_b_q_tower_control.py
```

The checker retains only the two degree-23 levels needed for (2.2); the
bounded minimality scan uses DVR row saturation and does not cache exact HNF
levels.
