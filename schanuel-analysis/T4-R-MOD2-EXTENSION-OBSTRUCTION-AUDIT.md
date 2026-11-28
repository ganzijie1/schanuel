# R-face mod-2 extension obstruction audit

Date: 2026-11-26

## Verdict

The integral R-face failure in
`T4-CANONICAL-EXTENSION-CLASS-SOLVER.md` is a stable, rank-growing
two-primary obstruction, not a low-window accident and not an evaluation
failure.  In the canonical coordinates, for every audited `1 <= q <= 4`,

```text
d_K = 0 (mod 2),
rank_F2 [C_q : H1(P_q;F2) -> H0(K_q;F2)] = q.       (1)
```

There are explicit independent cycles, indexed by `0 <= r < q`,

```text
z_r = (r,0,0)+(r,0,2)+(r,1,0)+(r+1,1,1),           (2)
```

and the induced extension class sends them to distinct tail coordinates:

```text
[C_q](z_r) = [(r+2,0,2)] in H0(K_q;F2).             (3)
```

Thus each adjacent window retains all earlier obstruction components and adds
one new component.  Equations (2)-(3) are label formulas and explain the
observed stable pattern.  A separate exploratory run observed the same formula
through `q=20`, but the retained low-memory checker verifies only `q<=4`.
An all-q
formal induction through every upstream matrix constructor has not yet been
packaged, so the universal statement remains a formula-level conjecture rather
than a claimed theorem.

## 1. Correction to the earlier rank wording

The old solver reported

```text
rank(A_q | rhs_q) = rank(A_q)+1.
```

That proves inconsistency, but a single adjoined right-hand-side column can
increase matrix rank by at most one.  It therefore does **not** count the
number of independent components inside the extension class.  Computing the
correct homological projection directly gives rank `q`, as in (1).

This is also much cheaper: it avoids the Kronecker matrix for all entries of
`H1,H0` and computes only `H1(P;F2) -> H0(K;F2)`.

## 2. Halo and evaluation-zero stabilization

The natural R halo is already present in (1).  Turning that zero target into a
contractible pair by adding a source with unit boundary does not change
`H1(P)`, and the obstruction rank remains `q` in every audited window.

Likewise, adjoining an evaluation-zero contractible pair to `K` replaces

```text
K by K direct-sum [Z --1--> Z].
```

The new summand has zero homology and its Hom contribution is contractible.
The old class maps isomorphically to the stabilized Hom cohomology; the checker
again obtains rank `q`.  A shear or a new coupling through the contractible
pair can alter representatives only by a coboundary.  It cannot kill the old
class.  Changing the old coupling itself would define a different extension,
not a stabilization of this one.

The evaluation condition remains automatic:

```text
epsilon_K = 0.
```

Hence allowing only evaluation-zero stabilization supplies no additional
freedom relevant to this obstruction.

## 3. What multiplication by two proves

Multiplying `C_q` by two kills the entire mod-2 projection, but this is only a
necessary condition for an integral nullhomotopy.  An exact row-Hermite lattice
test proves at `q=1`

```text
[C_1] != 0,       2[C_1] = 0                         (4)
```

in the integral Hom cohomology.  Therefore the first R obstruction has exact
order two.  For `q>=2`, the checker deliberately avoids the large growing HNF
system; whether `2[C_q]=0` integrally is still **OPEN**.  No statement that the
whole family has exponent two is used downstream.

## 4. Three distinct naturality statements

These must not be conflated:

1. **Coupling naturality:** the already-established maps satisfy the repaired
   adjacent-window identity for `C_q`.  This is proved.
2. **Obstruction-family persistence:** formulas (2)-(3) identify the old `q`
   mod-2 components inside the next window and one new component.  This is
   retained checker verifies this for `q<=4`; an exploratory, non-retained run
   reached `q=20`.  The pattern has a stable label formula.
3. **Nullhomotopy-family naturality:** independently existing rational
   solutions `(H1_q,H0_q)` need not commute with window transitions.  The
   simultaneous affine compatibility system remains **OPEN** over `Q`.
   Over `Z` it is impossible already windowwise because (1) is nonzero.

Consequently coupling naturality is useful structural evidence, but it cannot
be cited as a natural choice of splittings.

## 5. Consequence for the Schanuel route

Contractible stabilization cannot turn the current R extension into an
integrally split extension.  A viable next step must instead do at least one
of the following:

- carry the rank-`q` two-primary class into the finite defect ledger;
- construct an opposite-parity global block whose induced class cancels (3);
- prove an integral exponent bound for `[C_q]` and pay that bound without
  double-counting the existing determinant kernel.

The present result does not prove such cancellation and does not close
`CRC-1`, Gate I, or Schanuel's conjecture.

## Checker

Run:

```text
python computations/t4_r_mod2_extension_obstruction.py
```

It emits `T4_R_MOD2_EXTENSION_OBSTRUCTION=PASS`.
