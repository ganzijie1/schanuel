# A=2, z=1: precision-four successor audit

Date: 2026-11-27

## 0. Conclusion

The 133-state theorem supplies an exact coefficient transfer

```text
T_rho(q) in M_133(F_2[q]/(q^5)),       rho=0,1,2,3,
```

not a Boolean assignment-support graph.  With the generalized-corner
states and the exact bottom-determinant cancellation used in its checker,
it proves the transition clause of `ExpandedBoundaryClosure(4)`: every
coefficient-active state of relative degree at most four stays in one fixed
133-state family, including the finite preperiod.

It does not by itself prove `BinaryDoubleHasseStrictness`,
`TwoPrimaryPrimitiveContent`, or either PBH rank.  The first missing object
for the binary route is the 133-coordinate normalized boundary vector and
the output coordinate which recovers `H_n mod 2`, followed by an all-order
nonvanishing invariant.  The PBH matrices in the trimmed-boundary reduction
are a different state-space construction and cannot be inferred from this
transfer.

## 1. Correct coefficient operator

Put `R=F_2[q]/(q^5)` and order the 133 generalized-corner states.  For a
source `sigma` and target `tau`, define

```text
T_rho(q)[tau,sigma]
  = q^Gamma(tau,sigma) b_r(tau,sigma) mod q^5,
```

where `b_r` is the normalized exact `12 by 12` bottom determinant.  This is
the coefficient stored as the five-bit integer in the closure checker.  An
assignment with `Gamma<=4` is not an edge when this polynomial is zero.

For an ordinary binary matrix, expand multiplication on `R^133` in the
basis

```text
(sigma,1),(sigma,q),...,(sigma,q^4).
```

If `T[tau,sigma]=sum_k a_k q^k`, the lifted operator `L(T)` has

```text
L(T)[(tau,d+k),(sigma,d)] = a_k,       d+k<5.       (1.1)
```

Thus `L(T)` is `665 by 665`.  It is the coefficient operator; replacing
every nonzero polynomial by one would instead produce the invalid support
operator.

## 2. Exact rank audit

One post-anchor phase was rebuilt for each residue.  Its edge count and
canonical hash agree with the corrected closure certificate.  Bit-packed
Gaussian elimination over `F_2` gives

```text
rho   nonzero entries   rank T(0)   rank L(T)   nullity L(T)
 0          887              1          22           643
 1          962              5          48           617
 2          569              5          46           619
 3         2101              2          35           630
```

All four coefficient operators are therefore highly singular.  This is not
a failure of closure: closure only says that the image remains in the state
family.

It also gives a sharp counterexample to treating `T_rho` as a hidden SISO
PBH realization.  For a field-valued state operator `A` with `m` input
columns, the controllable space is contained in

```text
im B + im A,
```

so controllability requires `m>=nullity(A)`.  Dually, observability requires
at least `nullity(A)` output rows, because the output must be injective on
`ker A`.  Applied to `L(T_rho)`, at least 643, 617, 619, and 630 binary
inputs and outputs are required respectively.  In particular, no one-input,
one-output PBH interpretation of these four operators is possible.

## 3. Successor implications

### ExpandedBoundaryClosure(4)

The coefficient-aware transition statement is proved.  The 14 added states
are exactly the states forced at degree four, exact parity cancellation is
performed inside the bottom determinants, and both the stable period and
the source orders `r=7,...,13` are closed.  This is the requested fixed
window and parity-preserving cancellation reduction.

This conclusion is only a closure theorem.  It does not assert that a
particular determinant coordinate is nonzero in the window.

### BinaryDoubleHasseStrictness

No implication follows from closure alone.  The earlier precision-three
transfer already supplies the concrete warning: in residue two the whole
119-coordinate vector is shifted by `q` and eventually disappears from the
truncated window.  A finite closed module may therefore carry only zero
information about the first nonzero coefficient at later orders.

The earliest missing finite data are

```text
x_r^(5) in R^133                  normalized anchor/source vectors;
ell_rho in Hom_R(R^133,R)         output recovering H_n mod 2;
ell_rho T_rho^j x_r^(5)           exact determinant identity.
```

After these are constructed, fixed precision five can test only whether the
leading coefficient remains inside degrees zero through four.  An all-order
proof additionally needs a nonvanishing invariant, a renormalized eigenline,
or an unbounded-precision valuation recurrence.  Without that step,
`ord_0^{F_2}(H_n mod 2)<infinity` is not proved, and equality with the
rational order is unavailable.

### TwoPrimaryPrimitiveContent

The established reduction says that `BinaryDoubleHasseStrictness(n)`, with
the separately closed order `n=5`, is sufficient for
`TwoPrimaryPrimitiveContent`.  Since strictness is still open, the 133-state
closure does not prove primitive content.

There are two legitimate continuations.  The binary route must supply the
missing boundary vectors/output and all-order nonvanishing invariant above.
A direct content route would instead require an integral or 2-adic lift of
the transfer together with saturated boundary maps; the truncated mod-two
matrix has no Smith-content data and cannot certify this by itself.

### PBH

PBH requires a triple `(A,B,C)`, or equivalently specified input and output
maps.  The 133-state closure theorem supplies only `T_rho`; it contains no
`B_rho` or `C_rho`.  Arbitrarily declaring a state to be an input or output
would change the theorem.

Moreover, the PBH problem already defined in
`A2-Z1-TRIMMED-BOUNDARY-PBH.md` uses the rational `3n`-state matrices

```text
A_n, b_n, c_n,
```

conditional on invertibility of the row-leading matrix `L_n`.  Its open
obligations remain

```text
det L_n != 0;
rank [b_n,A_nb_n,...,A_n^(3n-1)b_n] = 3n;
rank [c_n;c_nA_n;...;c_nA_n^(3n-1)] = 3n.
```

There is currently no proved comparison morphism from that system to the
133-state truncated parity transfer.  The first missing PBH matrices are
therefore the existing all-order `L_n,A_n,b_n,c_n` certificates, not a
choice of coordinates in `T_rho`.

## 4. Status

```text
correct 133-state coefficient operator T_rho(q)          CONSTRUCTED;
665-dimensional binary coefficient lift L(T_rho)         CONSTRUCTED;
one-phase graph hashes and ranks                          VERIFIED;
ExpandedBoundaryClosure(4), transition clause            PROVED;
133-state anchor vectors/output at precision five         MISSING;
all-order binary nonvanishing invariant                   MISSING;
BinaryDoubleHasseStrictness                               OPEN;
TwoPrimaryPrimitiveContent                                OPEN;
PBH from the 133-state operator                           TYPE ERROR;
trimmed-boundary all-order PBH ranks                      OPEN;
Masullo 940-page material                    EXCLUDED_FALSE_PROOF;
Schanuel                                             NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_z1_precision4_successor_audit.py
python computations/check_a2_z1_precision4_successor_audit.py --recompute
```

The first command checks the bound certificate and report contract.  The
second independently rebuilds one phase per residue and recomputes the
coefficient ranks.  It deliberately does not repeat the three-phase and
finite-preperiod closure audit.

