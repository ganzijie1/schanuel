# T4 evaluation-compatible augmented null-homotopy audit

Date: 2026-11-26

## 1. Verdict

The tensor/Koszul construction does **not** canonically kill the augmented
extension class.  This already fails for the global integral prime

```text
P=(x) in Z[x],        f=x,        theta=d/dx,        z=0,
```

with Hasse cutoff one.  Thus neither regularity of the sequence, transverse
evaluation, nor literal Hasse totalization implies

```text
d C=P X'+Y' R.                                      (1.1)
```

The obstruction is not caused by localization or by integral torsion: the
counterexample remains nonsplit over `Q`.  What the totalization supplies is
a cocycle.  Null-homotopy is the additional assertion that its class in the
appropriate Hom complex vanishes.

For the actual Roy endpoint this is a boundary result, not a negative
conclusion.  Its emitted coupling could have extra structure which kills the
class.  The present construction does not yet emit that coupling and hence
does not prove the required extra structure.

## 2. Why Koszul and Hasse functoriality are insufficient

Let `K(f)` be the Koszul resolution of `S/(f)`.  It is exact after its
augmentation, but it is not generally contractible as a complex of
`S`-modules: an `S`-linear contraction would split `S -> S/(f)`.  Tensor
totalization preserves the chain identities; it does not manufacture such a
splitting.

Specialization at a quotient point makes this more visible.  In codimension
one the order-`h` Hasse differential is

```text
J_h(f)[r,b]=binom(r,b) theta^(r-b)f(z),       0<=b<=r<=h.  (2.1)
```

For `f=x`, `theta=d/dx`, and `z=0`, only the first subdiagonal survives:

```text
J_h(x)|_0[r,b] = r       if r=b+1,
                  0       otherwise.                         (2.2)
```

For every `h>=0` this square matrix has rank `h`, hence a one-dimensional
kernel and cokernel over `Q`.  Non-tangency removes interior Hasse cells, but
it leaves the two endpoint classes.  Therefore the evaluated Hasse--Koszul
factor is not rationally acyclic and has no identity contraction.

Equivalently, a tensor differential is a canonical chain map, not a
canonical null-homotopy.  A filtration split can move its cross term into an
extension cocycle, but functoriality alone says only that the cocycle is
closed.

## 3. Minimal transverse counterexample

At cutoff `h=1`, (2.2) is

```text
R = [0 0;
     1 0].                                             (3.1)
```

Take a raw target with a primitive constant coordinate and one
augmentation-zero coordinate:

```text
P = [1;0],
C = [0 0;
     0 1].                                             (3.2)
```

The extension equation `C=P X+Y R` is impossible even over `Q`.  Its second
row would require

```text
(0,1)=y R,
```

but every row of `Y R` is a multiple of `(1,0)`.  With

```text
lambda_raw=(1,0),        lambda_ext=(0,0),             (3.3)
```

the constant is fixed and the evaluation constraint
`lambda_raw Y+lambda_ext=0` is compatible with the system.  Thus the
obstruction is genuinely in the surviving Hasse endpoint, not in the
constant augmentation.

This example is minimal in the relevant sense: cutoff zero gives the still
smaller zero differential, while cutoff one is the first case
which simultaneously has a nonzero transverse Hasse arrow and a surviving
endpoint class.  It is already global, integral, and attached to the actual
prime `(x)`.

## 4. Exact hypothesis needed

For the two-term endpoint presentation

```text
D=[P C;0 R],
```

the exact integral condition is

```text
[C]=0 in coker(delta),
delta(X,Y)=P X+Y R.                                  (4.1)
```

The controlled-isogeny condition is

```text
d[C]=0 in coker(delta),                               (4.2)
```

where `d` must divide the already charged finite exponent.  Evaluation adds
the linear constraint

```text
lambda_raw Y'+d lambda_ext=0.                         (4.3)
```

For a multidegree complex, (4.1) is precisely vanishing of the degree-one
class in the Hom complex.  Over a field, after splitting complexes into
homology plus contractible pairs, it is equivalent to vanishing of the
induced map on the surviving homology summands.  The example in Section 3
is the map between the two surviving endpoint summands.

Any one of the following supplies the missing vanishing, provided it is
proved in the actual based endpoint coordinates.

1. `R` is the **complete reduced nonconstant complex**, is rationally
   acyclic, and has a labelled contraction
   `d_R h+h d_R=d id` compatible with evaluation.  Then composition with
   `h` gives the denominator-labelled null-homotopy.
2. The coupling `C` factors through a retained contractible common-bulk
   cone whose contraction preserves the augmentation and the endpoint
   decomposition.
3. The induced coupling on every Hasse/Koszul homology summand is zero, and
   the remaining contractible-pair contraction has the required integral
   denominator and height bounds.

Regular sequence, Koszul exactness before augmentation, `D^2=0`,
non-tangency, evaluation being a chain specialization, and forward closure
do not individually or jointly imply any of these statements.

## 5. Consequence for the production--Hasse totalization

`T4-REGULAR-SEQUENCE-PRODUCTION-HASSE-TOTALIZATION.md` correctly constructs
the literal total differential and the adjacent `P/C/R` interface.  Its
common bulk can be cancelled only where an actual `Cone(id)` contraction is
displayed.  The relation Hasse factor cannot itself be used as that
contraction after evaluation.

Therefore the next actual-endpoint obligation is sharper than merely
writing a generic Koszul homotopy:

```text
emit the post-cancellation C_N in the same bases as P_N and R_N;
separate every surviving Hasse/Koszul homology summand into P_N or the
  retained endpoint;
prove that C_N induces zero on those summands;
contract only the remaining rationally acyclic reduced complex;
verify (4.3) and a subcritical bound for the labelled contraction.
```

The tensor/Koszul construction supplies no shortcut around the first three
items.

## 6. Localization, integrality, and arbitrary primes

The logical layers are distinct.

```text
fixed localized regular sequence:
    totalization and cocycle closure are proved;
    augmented null-homotopy is not automatic.

global integral regular sequence:
    the example P=(x) shows failure even with no descent denominator.

actual arbitrary fixed prime:
    the generic-LCI bridge gives a localized regular sequence, but neither
    integral descent nor the actual coupling proves (4.1)--(4.3).
```

Consequently localization descent cannot repair this obstruction by itself.
Conversely, the counterexample does not show that the actual arbitrary-prime
coupling is nonzero: that question is undecidable until its matrix is
emitted and its action on the surviving endpoint is checked.

## 7. Height boundary

If a labelled contraction exists, the finite perturbation formula in
`T2-T4-AUGMENTED-EXTENSION-BLOCK-REDUCTION.md` can provide the desired
`O_p(A log(A+B+2))` height, subject to its local polynomial coefficient
bound.  This quantitative statement begins only after rational acyclicity
and homology-level vanishing have been established.  No height estimate can
turn the nonsplit rational class of Section 3 into a null-homotopy.

Thus this audit neither closes `H_change`, Gate I, nor Schanuel's conjecture.

## 8. Exact checker

Run

```text
python computations/t4_evaluation_compatible_augmented_nullhomotopy.py
```

It verifies the evaluated Hasse matrices for all cutoffs through six,
their persistent kernel/cokernel, the transverse cutoff-one counterexample
over both `Z` and `Q`, augmentation compatibility, and a positive control in
which adjoining the missing endpoint arrow makes `R` invertible and gives a
literal contraction.
