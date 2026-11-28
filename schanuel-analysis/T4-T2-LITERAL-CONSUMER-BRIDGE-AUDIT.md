# T4 literal packet to T2 consumer bridge audit

Date: 2026-11-26

## 1. Minimal functorial augmentation

The repaired attachment `S_f,q` is the first map in the two-step complex

```text
Z^(2q) --S_f,q--> X_f,q --P'_f,q--> Y_f,q.
```

A distinguished constant belongs to `Y_f,q`, not to `X_f,q`.  Therefore the
minimal functorial consumer augmentation is

```text
P_hat_f,q=[P'_f,q|-E],       E=e_(t=0,c=0,j=0),       (1.1)
```

and its oriented rank-one quotient is

```text
ker(P_hat_f,q)/(ker(P'_f,q) direct-sum 0).            (1.2)
```

Appending an evaluation row directly to `96S_f,q` would mix adjacent chain
degrees and is not a CommonRoy consumer.

## 2. Exact Smith obstruction

For both faces, `E` has an explicit integral preimage supported in source
degrees zero and one.  The B and R preimages have `l1` norms 171 and 269.
Their labels and coefficients are emitted literally by
`computations/t4_literal_consumer_augmentation.py`.  Direct multiplication
gives

```text
P'_B,q x_B=E,       P'_R,q x_R=E                     (2.1)
```

for every `q>=1`.  This is an all-`q` statement: the vectors already live in
the `q=1` packet, and production support `0<=t-s<=j` gives no output outside
that local row window when it is embedded at larger `q`.

Consequently

```text
im(P'_f,q) intersect Z E = Z E,
positive constant-image generator a_f=1.             (2.2)
```

The Smith factors of `P'_f,q` and `[P'_f,q|-E]` are identical.  At `q=1`
they are

```text
B: 1^12,2,8,8,
R: 1^10,2^6,8.                                      (2.3)
```

Thus the minimal literal augmentation has a split primitive constant, not a
nontrivial finite constant consumer.

The existing actual T2 endpoint used by CommonRoy has

```text
im(D_T2) intersect Z E_T2 = 3 Z E_T2.                (2.4)
```

Any based augmented diagram

```text
T [P'|-E]=[D_T2|-E_T2] diag(S,1)                    (2.5)
```

that fixes the last scalar coordinate and preserves the oriented constant
must preserve the positive generator of the constant-image ideal.  Equations
(2.2)--(2.4) give the exact obstruction `1 != 3`.  It occurs before any
orientation-sign or Gram comparison and cannot be repaired by a change of
basis.  Rescaling the constant by three would violate the primitive-constant
and orientation requirement of (2.5).

## 3. Why the terminal four-bundle cannot remove it

The current T2 terminal four-bundle is a `Q(e)`-rational invariant subbundle
with transfer `C_1(e) tensor C_3(e)`.  Its checker supplies neither a based
integral endpoint lattice nor a positive-definite coefficient/falling Gram
on that rank-four bundle.  Its fixed terminal two-form has rational
coordinates with denominators, and colour closure expands it to all 45
exterior coordinates.  Therefore it cannot presently serve as the right
side of (2.5), independently of (2.2).

The hierarchy of obstructions is consequently:

```text
first:  constant-image Smith generator 1 versus 3;
second: no integral based terminal-four-bundle endpoint;
third:  no pullback identity for the weighted T2 Gram.
```

## 4. Provable replacement bridge

The primitive preimage in (2.1) splits a based constant pair over `Z` after
an integral source change.  A valid replacement is therefore:

1. split the contractible primitive constant pair from `P'_f,q`;
2. compare only the reduced nonconstant complex with the relation-free raw
   T2 production endpoint by the existing Spencer bridge;
3. retain the actual T2 `3Z E_T2` consumer as a separate endpoint block;
4. require an explicit extension equation before recombining the blocks.

This replacement preserves the finite T4 complex and avoids falsely
identifying a split `a=1` constant with the nontrivial `a=3` consumer.  It is
a reduced-complex bridge, not a completed CommonRoyCertificate: the extension
map and weighted Gram pullback remain required.

## 5. Checker

Run `python computations/t4_literal_consumer_augmentation.py`.  It verifies
the two explicit integer preimages, unchanged augmented Smith factors and
the primitive constant-image ideal through `q=4`; the support argument above
is the all-`q` proof.

## 6. Reduced metrized follow-up

`T4-LITERAL-REDUCED-COMPLEX-METRIZED-BRIDGE.md` now performs item 1 of the
replacement bridge explicitly.  It gives integral all-q changes splitting the
unit pair, exact norm pairs `172/170` for B and `270/269` for R, proves the
attachment descends to the reduced complex, and computes the standard-Euclidean
quotient Gram by Schur complement.  The independent `a=3` consumer may then be
adjoined with `C_N=X_N=Y_N=0` without changing its finite generator.

The coefficient-evaluation node `(u0,colour,jet)=(3,0,0)` is now emitted on
the literal packet as well.  Exact integral source/target shears put both
evaluation rows in the form `[1,0]`; their coefficients are bounded by
`3^(q+2)` and their logarithmic height is
`O(q)=o(N^(27/20))` under `q<=N^(6/5)`.  This closes evaluation on the
literal all-q packet only.  Arbitrary-relation descent, the weighted T2 Gram
and same-endpoint chain identification remain open, so the follow-up does not
close `MetrizedAugmentedEndpointBridge` or Gate I.

## 7. Actual-endpoint obstruction

`T4-LITERAL-ACTUAL-SAME-ENDPOINT-AUDIT.md` proves that the reduced literal map is
not a based direct summand of the actual `144x1164` endpoint.  At `q=2`, B/R have
free cokernel ranks `3/7` and multiple 2-primary factors through `8`, whereas the
actual cokernel has free rank two and 2-primary part `Z/2`.  Moreover 38 repaired
source labels are absent from the actual source.  Therefore a genuine bridge must
emit a nonzero coupling `C_N`; the earlier `C_N=0` direct sum is only an artificial
stabilization.
