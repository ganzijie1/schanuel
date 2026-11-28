# CRC-1 finite forward-closure theorem

Date: 2026-11-26

## 1. Purpose and boundary

The first unconditional CommonRoy blocker is the all-window actual saturated
endpoint family.  One part of that blocker is purely combinatorial: a finite
production window must be enlarged so that every differential arrow lands in
the retained window.  The four faces cannot be checked one at a time and then
silently combined.

This note proves that a simultaneous finite enlargement always exists for a
bounded finite-support complex, and gives its exact halo bound.  It does not
prove that the resulting degree-zero quotient is the required saturated
relation lattice, that the constant class is primitive, that all added columns
are Roy-small, or that adjacent windows have a common based summand.  Thus it
closes one field of `UniversalActualSaturatedEndpoint`, not CRC-1 itself.

## 2. Finite-support setup

Let `Gamma=Z^d`.  For `0<=i<=r`, let `F_i` be free on labelled cells
`(i,g,a)` with `g in Gamma` and `a` in a fixed finite role set `A_i`.  Suppose
the differential `d_i:F_i->F_(i-1)` has finite translation support `S_i`:

```text
d_i(i,g,a) is supported on labels (i-1,g+s,b),  s in S_i.       (2.1)
```

The coefficients and role changes may be arbitrary integers.  Assume the
ambient maps form a complex, `d_(i-1)d_i=0`.  Let `U_i` be any finite set of
initial labels requested in degree `i`.

Define, descending in `i`,

```text
W_r=U_r,
W_i=U_i union support(d_(i+1)(W_(i+1)))     (0<=i<r).          (2.2)
```

Equivalently, on translation labels,

```text
W_i subset union_(j=i)^r
  (U_j+S_j+S_(j-1)+...+S_(i+1)),                           (2.3)
```

where the empty sum for `j=i` is zero and role labels are transported along
the corresponding paths.

## 3. The theorem

**FiniteForwardClosure theorem.**  The sets `W_i` in (2.2) are finite and the
restricted modules `F_i[W_i]` form a based subcomplex:

```text
d_i(F_i[W_i]) subset F_(i-1)[W_(i-1)],
(d_(i-1)|W_(i-1))(d_i|W_i)=0.                              (3.1)
```

If every translation in `S_i` has `l_infinity` norm at most `h_i`, then every
cell added below an initial cell in degree `j` lies within halo

```text
h_j+h_(j-1)+...+h_(i+1) <= sum_(k=1)^r h_k.                 (3.2)
```

In particular there is no multiplier equal to the number of cells or to the
Hilbert rank in the halo width.

**Proof.**  Finiteness follows by descending induction: a finite-support map
sends a finite set of based cells to a finite set.  Equation (2.2) gives the
first containment in (3.1) by construction.  The restricted composite is the
restriction of the ambient composite, hence is zero.  Expanding the recursion
shows that a label reached from degree `j` is translated by one member of each
successive support set, which proves (2.3); the triangle inequality gives
(3.2).  QED.

The bounded homological degree is essential.  Closing an arbitrary directed
operator graph with a degree-preserving cycle can be infinite.  Here every
differential step lowers total homological degree, so a path has length at
most `r`.

## 4. Application to the Hasse totalization

For a fixed hypothetical relation prime `p`, choose a finite based free
resolution over `Q`, clear its finitely many coefficient denominators once,
and apply the proved Hasse prolongation

```text
J_h(A)_(r,b)=binom(r,b) delta^(r-b)(A).                       (4.1)
```

The relation resolution is finite and every polynomial matrix in (4.1) has
finite monomial support for fixed `h`.  The production, multiplier, jet and
signed face complexes are also bounded and finite-support.  Their signed
totalization therefore satisfies the hypotheses of the theorem for every
fixed `(p,N,P_N)`.

If the relation matrices have fixed degree and the derivation has polynomial
degree bounded independently of `N`, the support radius of derivatives up to
order `h_N` is `O_p(h_N)`.  Since the total-complex length is fixed after `p`
is fixed, (3.2) gives an adaptive simultaneous halo `O_p(h_N)`.  This is a
single closure for all face components, rather than four incompatible local
closures.

This proves the following CRC-1 subfield:

```text
for each fixed (p,N,P_N), a finite based forward-closed signed endpoint
complex exists after one explicit finite-support closure.                 (4.2)
```

It does not prove that a predetermined rectangular Roy window is itself
closed.  It also does not say that evaluation of the added halo is controlled
by the original small-value box.  Those are quantitative consumer statements,
not consequences of finite closure.

## 5. Remaining fields of UniversalActualSaturatedEndpoint

After (4.2), the first blocker separates into five concrete obligations:

1. `SATURATED-H0`: identify the torsion-free degree-zero quotient with the
   actual saturated filtered coordinate lattice of `p`;
2. `PRIMITIVE-CONSTANT`: prove that the labelled constant survives as the
   specified primitive class;
3. `ROY-HALO`: express every evaluated halo column through jets inside a box
   carrying the required `exp(-N^u)` bound, with subcritical coefficient cost;
4. `ADJACENT-BULK`: exhibit literal common based summands for adjacent
   production windows and retain the residual returned faces;
5. `FINITE-OWNER`: assign the cleared relation denominators, saturation index
   and endpoint torsion to the single existing `D_fin(p,N)` owner.

Only after these five obligations are bound to the same object key may CRC-1
be upgraded.  In particular, the theorem does not imply BIR strictness, FFR
metric compatibility, `WeightedTerminalEstimate`, Gate I, or Schanuel.

## 6. Machine check

`computations/crc1_finite_forward_closure.py` checks (2.2)--(3.2) on exact
finite labelled complexes with several simultaneous support directions.  The
general proof is the descending induction above; the computation is a
regression test and does not replace it.
