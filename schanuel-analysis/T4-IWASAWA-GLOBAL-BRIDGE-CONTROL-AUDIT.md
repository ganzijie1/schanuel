# T4 Iwasawa view of the global bridge: control audit

## 0. Outcome

Classical one-variable Iwasawa theory does not currently prove the
Delta-saturated half-rank maximal cyclic image lemma.

There are two independent obstructions.

First, for fixed `(q,B)` the half-rank range is finite:

```text
T<=B floor(q/2).                                    (0.1)
```

Hence the relevant cutoff tower has no infinite direction from which to form
an Iwasawa inverse limit.  Letting `q` or `B` vary creates different Hasse
lattices, but no compatible surjective control maps have been constructed.

Second, even a perfectly controlled cyclic module over
`Lambda=Z_p[[Delta]]` need not be cyclic as an additive `Z_p`-module at
finite level.  The standard example

```text
M=Lambda/(p),       M_n=M/(Delta^n)=F_p[Delta]/Delta^n
```

is cyclic over `Lambda`, while `M_n=(Z/p)^n` additively.  Its classical
Iwasawa invariants and characteristic ideal therefore cannot force a
distinguished terminal image to be a maximal additive cyclic subgroup.

The useful Iwasawa-style statement is conditional: a separately controlled
finite rank-one `Z_p` summand produces the required terminal cyclic layer.
That summand is pseudo-null as a `Lambda`-module and is invisible to the
classical characteristic ideal.  Constructing and controlling it is exactly
new mathematics required by the T4 problem.

## 1. What classical Iwasawa algebra supplies

Let

```text
Lambda=Z_p[[X]],                 X=gamma-1.          (1.1)
```

The following are standard commutative-algebra facts and may be used once an
appropriate `Lambda`-module has actually been constructed:

```text
1. Lambda is a complete Noetherian regular local ring of dimension two,
   with maximal ideal (p,X).
2. A finitely generated torsion Lambda-module has a structure theorem up to
   pseudo-isomorphism.
3. Its height-one characteristic ideal defines the mu and lambda invariants.
4. Nakayama's lemma tests the number of Lambda-generators from M/(p,X)M.
5. Fitting ideals can be computed from a finite presentation and specialize
   functorially only after Tor/control errors are accounted for.            (1.2)
```

These facts are directly applicable algebra **conditional on** finite
generation, torsion, and a genuine `Lambda` action.  They do not construct an
inverse system or prove a control theorem.

Arithmetic Iwasawa control theorems are additional theorems: they compare an
infinite-level object with finite-level invariants and bound or identify the
kernel and cokernel.  No analogous theorem for the global zero-window Hasse
lattices is presently available.

## 2. Why the half-rank family is not an Iwasawa tower

For fixed jet order `q` and node count `B`, half rank gives exactly (0.1).
Thus

```text
G_1 <- G_2 <- ... <- G_(B floor(q/2))              (2.1)
```

is at most a finite diagram.  An inverse limit of (2.1) does not create a
new compact module with an asymptotic `Lambda` direction.

There are three possible enlargements, none currently covered by a classical
theorem:

```text
- continue T beyond half rank: the required endpoint estimate is then false
  in general, so asymptotics leave the theorem's valid range;
- increase q: the jet lattices become strictly tighter and the ambient
  presentations change; no norm-like surjections or bounded control kernels
  have been proved;
- increase B: a new node is appended at every level, which is the endpoint
  operation being estimated, not a pre-existing pro-p group action.        (2.2)
```

A two-parameter or non-Noetherian completion built from changing `(q,B)`
would be a new construction.  The Noetherian structure theorem and standard
one-variable control results cannot be cited for it without separately
proving their hypotheses and analogues.

## 3. Perfect control still does not imply additive cyclicity

Take the genuine inverse system

```text
M_n=F_p[X]/(X^n),
M_(n+1)->M_n by truncation.                          (3.1)
```

The maps are surjective and commute with `X`; moreover

```text
inverse_limit M_n=F_p[[X]]=Lambda/(p).              (3.2)
```

Thus control is exact, the inverse limit is a cyclic torsion `Lambda`-module,
and its characteristic ideal is `(p)` with

```text
mu=1, lambda=0.                                     (3.3)
```

Nevertheless

```text
M_n=(Z/p)^n                                         (3.4)
```

is not additively cyclic for `n>1`.  The subgroup

```text
H_n=X^(n-1)M_n=Z/p                                 (3.5)
```

is cyclic of maximal exponent, but this conclusion uses the distinguished
socle line (3.5), not the invariants (3.3).  Choosing the distinguished image
to be all of `M_n` gives a noncyclic image in the same tower with the same
`mu`, `lambda`, and characteristic ideal.

Therefore

```text
CYCLIC_LAMBDA_MODULE + PERFECT_CONTROL
 does not imply
DISTINGUISHED_FINITE_LEVEL_IMAGE_IS_ADDITIVELY_CYCLIC. (3.6)
```

This is the Iwasawa analogue of the earlier finite
`F_p[Delta]/(Delta^2)` counterexample.

## 4. Characteristic ideals are blind to the terminal layer

The desired terminal group is finite.  Over the two-dimensional ring
`Lambda`, a finite module is supported in codimension two and is pseudo-null.
The one-variable torsion structure theorem is only up to pseudo-isomorphism,
so adjoining or removing such a finite module does not change the
height-one characteristic ideal or `mu/lambda` invariants.

For example,

```text
M and M direct_sum Lambda/(p,X)                     (4.1)
```

have the same characteristic ideal, although the second module has an extra
finite terminal line.  Thus the object needed for the global bridge lies
precisely in the part discarded by characteristic-ideal bookkeeping.

This does not mean all Iwasawa methods are irrelevant.  It means a proof must
retain a finite-error/control module in addition to the characteristic ideal.

## 5. Fitting ideals do not determine cyclicity

Zeroth Fitting ideals retain more finite presentation data than
characteristic ideals, but a scalar Fitting ideal still does not determine
the invariant factors.  Over `Z_p`,

```text
(Z/p)^n          has presentation diag(p,...,p),
Z/p^n            has presentation [p^n].            (5.1)
```

Both have

```text
Fitt_0=(p^n),                                      (5.2)
```

while only the second group is cyclic.  A Fitting ideal can recover total
length here, not the largest invariant factor or a distinguished cyclic
subgroup.

Higher Fitting ideals or the full Smith/Fitting filtration do distinguish
(5.1), but proving their specialization across the proposed tower is itself
a new control theorem.  The single characteristic/Fitting ideal is
insufficient for the maximal cyclic image lemma.

## 6. A valid conditional Iwasawa control lemma

The following statement is elementary but identifies exactly what an
Iwasawa construction would need to supply.

### Rank-one finite-error control lemma

Let `M` be a compact `Lambda`-module with a decomposition

```text
M=L direct_sum K,
L isomorphic to Lambda/(p^e,X-a),   a in p Z_p,      (6.1)
```

so `L` is additively `Z/p^e`.  Suppose finite-level control gives

```text
G_n=M/I_nM,
I_n L=0,
exponent(K/I_nK)<=p^e.                              (6.2)
```

Then the image `H_n` of `L` in `G_n` is cyclic of order `p^e`, has the
exponent of `G_n`, and is a direct summand.  Any terminal functional on
`H_n` extends by zero on the controlled complement.

The proof is immediate from (6.1)-(6.2).  Importantly,
`Lambda/(p^e,X-a)` is finite and pseudo-null, so its presence is not implied
by the characteristic ideal of `M`.  The lemma is a control interface, not a
consequence of `mu/lambda` theory.

For the T4 bridge one would need to construct `L` from the moving leading-
coefficient class, prove it survives the `Delta`-stable closure, and establish
(6.2) uniformly under half rank.  None of these assertions is a classical
Iwasawa theorem.

## 7. Possible new framework

A legitimate Iwasawa-style research program would require four new steps:

```text
1. construct an infinite tower varying q or B with explicit transition maps;
2. prove those maps commute with the Delta-stable closure and have bounded
   kernel/cokernel;
3. prove the inverse limit is finitely generated torsion over a specified
   Noetherian completed operator ring;
4. retain and control the finite rank-one error module L separately from the
   height-one characteristic ideal.                              (7.1)
```

If the natural completion is non-Noetherian, the classical structure theorem,
characteristic ideal, and `mu/lambda` formalism are not automatically
available.  Any substitutes would be newly defined tools and would require
new proofs of finiteness, specialization, and control.

## 8. Status

```text
FIXED_Q_B_HALFRANK_TOWER_IS_INFINITE: FALSE
CLASSICAL_LAMBDA_STRUCTURE_THEOREM_CONDITIONALLY_AVAILABLE: TRUE
T4_IWASAWA_MODULE_FINITE_GENERATION_AND_TORSION: NOT_CONSTRUCTED
T4_CONTROL_THEOREM: NOT_CONSTRUCTED
MU_LAMBDA_FORCE_TERMINAL_ADDITIVE_CYCLICITY: FALSE
CHARACTERISTIC_IDEAL_DETECTS_FINITE_TERMINAL_LAYER: FALSE
ZEROTH_FITTING_IDEAL_FORCES_CYCLICITY: FALSE
RANK_ONE_FINITE_ERROR_CONTROL_LEMMA: PROVED
IWASAWA_ROUTE_REQUIRES_NEW_FINITE_ERROR_CONTROL: TRUE
DELTA_SATURATED_HALFRANK_MAXIMAL_CYCLIC_IMAGE_LEMMA: OPEN
GENERAL_ONE_LCM_ANNIHILATOR: OPEN
SCHANUEL_PROVED: FALSE
```

## 9. Reproduction

Run:

```powershell
python computations/check_t4_iwasawa_global_bridge_control.py
```

