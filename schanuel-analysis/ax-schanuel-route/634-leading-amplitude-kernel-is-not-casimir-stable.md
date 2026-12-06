# Leading amplitude kernel is not Casimir-stable

## 1. Formal leading block

Write the finite amplitude matrix as a radial series

```text
M(tau)=A0+tau A1+tau^2 A2+...
```

For `L=1`, `A0` is `36 x 36` and has rank `30`, hence a six-dimensional right
kernel. Let `Lambda_x`, `Lambda_y` be the diagonal Casimir matrices on the source
columns.

## 2. Exact modular obstruction

Over the exact finite field `F_(1000003)`, compute a basis `K` of `ker(A0)`. The
two leading Casimir defects are

```text
rank(A0 * Lambda_x * K) = 3,
rank(A0 * Lambda_y * K) = 3.
```

The products have respectively 14 and 7 nonzero entries in the chosen nullspace
basis. Since all matrix denominators are inverted modulo the prime, a nonzero
residue is evidence that the characteristic-zero rational coefficient is nonzero.

## 3. Consequence

If a regular row operator `R0` satisfied the strict leading descent equations

```text
R0 A0 = A0 Lambda_x,
R0 A0 = A0 Lambda_y,
```

then `A0 Lambda_*` would vanish on `ker(A0)`. The ranks above contradict this.
Thus no strict regular descent exists even before central Taylor compression.

This is stronger than the future-row obstruction of Note 633. It shows that the
required amplitude-compensated lift must alter the chain representative itself,
for example by adding a Koszul boundary/homotopy term before taking the leading
amplitude block. A row-basis change or a formal regular operator on the unchanged
`A0` cannot solve the problem.

## 4. Relation to the filtered target

The right target is a chain-level equation modulo boundaries:

```text
A0 Lambda_* - R0 A0 = d_K H_* + H'_* d_K,
```

with the defect lying in the image of the Koszul differential. The modular rank
calculation identifies the nonzero defect that the homotopy must absorb; it does
not prove that absorption is possible. The next constructive step is therefore
to compute the relevant boundary quotient and test whether these rank-three
defects vanish there.
