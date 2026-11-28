# A=2, z=1: internal parity/coefficient transfer on the 119 states

Date: 2026-11-27

## 0. Result

The closed 119-state system has an exact finite transfer over

```text
R = F_2[q]/(q^4).
```

The transfer matrices are genuinely period four and require no further
state enlargement.  However, the hoped-for degree-at-most-three
nonvanishing statement is false.  In residue two the complete normalized
state vector is multiplied by `q` at every four-step lift:

```text
M_2 x_2 = q x_2  (mod q^4).
```

At the anchor `r=14`, `x_2` already has valuation one.  Therefore its
successive images at `r=18,22,26` have valuations at least two, three, and
four.  At `r=26` every one of the 119 normalized core determinants vanishes
through relative degree three.  This is the smallest exact counterexample
to closing the parity argument at excess three.

## 1. Exact polynomial transfer

For a state `sigma`, write

```text
det G_r(sigma) = q^(A_r(sigma)) x_r(sigma).
```

For a transition `sigma -> tau`, normalize its `12 by 12` bottom determinant
by its assignment base and call the resulting series `b_r(tau,sigma)`.
The exact Laplace identity gives, modulo `q^4`,

```text
x_(r+4)(tau)
 = sum_sigma q^Gamma(tau,sigma)
             b_r(tau,sigma) x_r(sigma).
```

The all-order closure theorem excludes every external source below degree
four.  Thus the displayed sum over the 119 states is exact in `R`, rather
than a truncation which silently drops another low-degree state.

The checker constructs the sparse matrix `M_r` of these polynomial
coefficients.  It separately constructs the birth and stable cohort phases.
They agree entry by entry in every residue.  This uses both ingredients of
the earlier all-order theorem:

1. `Gamma_(r+4)=Gamma_r` for fixed internal transitions;
2. after extracting its assignment base, the bottom determinant is unchanged
   by `r -> r+4`, since every row increases by four and the resulting
   `q^(4m)` factors are column factors.

Hence there are four finite matrices `M_0,M_1,M_2,M_3` valid at every
post-anchor order.

## 2. Cancellation inside matrix entries

The raw assignment graph and the actual coefficient transfer are very
different.  The exact counts are

```text
rho    raw Gamma<=3 edges    nonzero entries in F_2[q]/(q^4)
 0             1451                         456
 1              952                         459
 2              466                         248
 3             2411                        1304
```

The missing entries cancel inside their `12 by 12` bottom determinants.
Thus assignment minima alone overcount the transfer by factors between
roughly two and four.  This is precisely the parity/coefficient cancellation
which a cost-only state graph cannot see.

The normalized anchor-vector valuation histograms, with the last coordinate
denoting zero modulo `q^4`, are

```text
rho=0: (32,  6, 22, 13, 46);
rho=1: (62, 15,  7,  4, 31);
rho=2: ( 0,  2, 53, 18, 46);
rho=3: ( 0, 72,  3,  6, 38).
```

Direct determinant-series elimination at the next order agrees exactly with
matrix multiplication in all 119 coordinates.

## 3. Three fixed residues and one obstruction

The four exact vector identities are

```text
M_0 x_0 = x_0;
M_1 x_1 = x_1;
M_2 x_2 = q x_2  (mod q^4);
M_3 x_3 = x_3.
```

Thus residues zero, one, and three have stationary truncated coefficient
vectors.  Residue two has a filtered eigenvector of eigenvalue `q`.  Its
orbit is

```text
r=14: valuations (0,2,53,18,46);
r=18: valuations (0,0, 2,53,64);
r=22: valuations (0,0, 0, 2,117);
r=26: zero in all 119 coordinates modulo q^4.
```

At the anchor the two states of exact relative valuation one are

```text
E={(2,1)}, H={(3,0),(3,2),(4,0),(5,0)};
E={(2,2)}, H={(3,0),(3,1),(4,0),(5,0)}.
```

Their truncated series are respectively `q+q^3` and `q+q^2`.  The matrix
identity shifts the entire vector, not merely these two coordinates.

## 4. Interpretation and next necessary enlargement

This is a filtration-depth obstruction, not a new corner-state obstruction.
The 119 states remain closed through excess three, and no omitted state
causes the failure.  What fails is the expectation that a fixed
degree-three coefficient window always contains a nonzero term.

Therefore the next valid step must enlarge coefficient precision, not the
state census.  At minimum it must compute the residue-two transfer through
relative degree four and include external transitions whose sharp gap is
four.  The present certificate does not infer that the delay continues
linearly beyond `r=26`; modulo `q^4` cannot decide that.  Nor does it imply
that the determinants vanish identically.

The result is nevertheless decisive for the requested internal problem:
the complete finite parity matrix exists, and it gives an exact counterexample
to excess-three nonvanishing.

## 5. Status

```text
119-state polynomial transfer over F_2[q]/(q^4)       CONSTRUCTED;
birth/stable polynomial matrices                 IDENTICAL;
rho=0,1,3 anchor vectors                         FIXED;
rho=2 transfer M_2 x_2 = q x_2 mod q^4           PROVED;
degree<=3 nonvanishing transfer                   REFUTED AT r=26;
minimal counterexample                            ALL 119 COORDINATES ZERO;
state enlargement                                NOT PERFORMED;
required next change                             PRECISION >=4;
PBH                                               NOT CLAIMED;
Schanuel                                         NOT CLAIMED.
```

Run

```powershell
python computations/check_a2_z1_internal_parity_coefficient_transfer.py
```

for the exact low-memory certificate.

