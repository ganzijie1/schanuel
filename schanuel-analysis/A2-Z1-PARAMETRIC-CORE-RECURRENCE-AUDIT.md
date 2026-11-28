# A=2, z=1: parametric core recurrence and period-four cancellation

Date: 2026-11-26

Update: the open potential induction in this audit was subsequently closed
by `A2-Z1-ALL-ORDER-CORE-PERIODIC-CERTIFICATE.md`.  The finite observations
below remain the discovery audit; consult the later report for the proof.

## 0. Outcome

The fixed-flow formula admits an exact period-four cancellation theorem.  If
the source and target core assignments obey the same-residue recurrence

```text
A_(r+4)(E,H) = A_r(E,H) + 4 S_r(E,H) + 18r + d_(r mod 4),
```

then every fixed source/target transition obeys

```text
Gamma_(r+4)(tau,sigma) = Gamma_r(tau,sigma).
```

This implication is proved for symbolic `r`; it is not an extrapolation from
`r=7,...,10`.  Here `S_r` is the sum of the first coordinates of the core
columns.

The core recurrence itself is not yet proved all-order.  On the complete
119-state corner family, direct exact assignments verify it for
`r=11,...,22`, whenever both sides exist, with

```text
d_0=88, d_1=88, d_2=87, d_3=88.
```

At `r=13` exactly five states are structurally singular at order 13 but live
at order 17.  Thus an unconditional recurrence from every order is false;
the final theorem must include a support-age threshold or treat these five
activations as a fixed exceptional boundary band.

## 1. Exact top block

Match the twelve rows `(j,a)`, `0<=j<4`, to the twelve new high columns
`(r+4+t,k)`, `0<=t<4`.  If `r=rho+4n`, replacing `n` by `n+1` increases
every supported edge in row `j` by `4j`.  Every perfect matching uses three
copies of every `j`, so its cost increases by

```text
4 * 3 * (0+1+2+3) = 72 = 18*4.
```

Consequently, for every order in a fixed residue class,

```text
T_r = 18r + kappa_(r mod 4),
kappa_0=94, kappa_1=91, kappa_2=91, kappa_3=90.
```

Only one 12-by-12 base assignment per residue is needed.  The checker also
recomputes several translated instances, but the proof is the row-shift
identity above.

## 2. Interior Hungarian potentials and the finite boundary correction

Let `(u_(j,a),v_(m,k))` be any optimal dual for the order-`r` core.  On the
old-row/old-column block of the order-`r+4` core define

```text
U_(j+4,a) = u_(j,a),
V_(m,k)   = v_(m,k) + 4m.
```

The support is unchanged because the binary support is period four, and

```text
U_(j+4,a)+V_(m,k) <= jm+4m = (j+4)m.
```

The objective of this lifted interior dual is exactly

```text
A_r(E,H) + 4 S_r(E,H).
```

All unassigned dual variables are confined to the twelve top rows and the
twelve new high columns.  Writing them as `p_(s,a)` and `q_(t,k)`, their
extension is the following 24-variable boundary LP:

```text
maximize sum p + sum q

p_(s,a)+q_(t,k) <= s(r+4+t)                         [top/high]
p_(s,a) <= min_old-columns ((s-4)m-v_(m,k))         [top/old]
q_(t,k) <= min_old-rows ((j+4)(r+4+t)-u_(j,a))      [old/high]
```

with constraints only on supported edges.  This is an exact reduction, not
a heuristic.  The dependence on `(E,H)` is now isolated in the two boundary
envelopes.  What remains open is to construct period-four interior potentials
for which those growing minima reduce all-order to a genuinely fixed corner
band and make the boundary optimum exactly `18r+d_rho`.

## 3. Conditional Gamma periodicity

The exact fixed-flow formula is

```text
Gamma_r = A_r(sigma)+6r(r-1)+rM+beta_rho-A_(r+4)(tau).
```

For a fixed transition, support translation gives the all-order identity

```text
S_(r+4)(tau) = S_r(sigma) + 12r + M.
```

The same residue occurs at `r` and `r+4`, so `beta_rho` is unchanged and the
two `d_rho` terms cancel.  Subtracting consecutive Gamma values leaves

```text
4 S_r(sigma)
+ [6(r+4)(r+3)-6r(r-1)]
+ 4M
- 4 S_(r+4)(tau)
- 72

= 4 S_r + (48r+72) + 4M - 4(S_r+12r+M) - 72
= 0.
```

Thus the conditional period-four theorem is exact for symbolic `r`.

## 4. Finite recurrence audit and support activations

For every simultaneously feasible state in the 119-state family, the checker
evaluates

```text
D_r(E,H)=A_(r+4)-A_r-4S_r-18r.
```

For `r=11,...,22`, it obtains only `d_(r mod4)` above.  This is finite
evidence for the missing potential construction, not its proof.

The five activations at `r=13 -> 17` are

```text
E={},      H={(3,0),(4,0),(5,0)};
E={(2,1)}, H={(3,0),(3,1),(4,0),(5,0)};
E={(2,1)}, H={(3,0),(3,2),(4,0),(5,0)};
E={(2,2)}, H={(3,0),(3,1),(4,0),(5,0)};
E={(2,2)}, H={(3,0),(3,2),(4,0),(5,0)}.
```

There is no numerical counterexample among feasible pairs in the audited
range.  The smallest exact obstruction to an unconditional statement is the
first activation at order 13.

## 5. Status and next obligation

```text
top-block affine formula                              PROVED ALL r;
interior dual lift and 24-variable boundary LP        PROVED ALL r;
conditional Gamma period four                         PROVED ALL r;
core recurrence on r=11,...,22                     VERIFIED FINITE;
unconditional recurrence from every order                  FALSE;
support-age-qualified core recurrence                     OPEN;
uniform Gamma>=4                                          OPEN.
```

The next legitimate step is not a larger order scan.  It is an explicit
period-four formula for the interior potentials, followed by a proof that the
two cross-boundary envelopes attain their minima inside a fixed band.  That
would turn the displayed 24-variable LP into the requested all-order
`(E,H)` boundary correction and make Gamma exactly periodic after support
activation.
