# RH Jacquet--Shalika and automorphic rigidity: seven-asset package

Date: 2026-11-26

## 1. Status and evidence boundary

This package records the method, not only the rigidity conclusion.  The 67
Lean files currently present in
`PublishedTheorems/JacquetShalikaRigidity` have been read at source level.
That directory contains 12,503 lines in the existing audit ledger and its
terminal assembly is source-visible.

The boundary is strict:

```text
67-file Rankin--Selberg implementation directory  source-read;
absolute-rigidity criterion outside that directory source-located/read at its main interfaces;
SmoothVectorEstimates ledger                       separately audited;
other directory-external published inputs         not closed by the 67-file count;
compiled transitive edge and axiom slices          unavailable.
```

The earlier smooth-vector ledger records 41 read files, while the current
filesystem contains 42 `.lean` files in that directory.  This package does
not silently upgrade that historical count to current-directory completion;
the extra-file reconciliation remains an evidence task.

## 2. Asset 1: causal proof graph

```text
measure/unipotent/Fourier/Whittaker contracts
  -> strict-rank kernels KLt1, KLt2
  -> equal-rank kernels KEq1, KEq2 + ORT + KY
  -> rspole_of
  -> rsPole_of_inputs
  -> rsPole

LandauL + EulerLog + convergence + unboundedness
  -> common_of_landau_euler : Common0
  -> absolute_rigidity_of_common : AbsRig

RSPole + JacquetShalikaBound + Satake/determinant normalization
  -> rankin_selberg_unitary_of_pole
  -> jacquet_shalika_rigidity_of_bound
  -> rigid
  -> jacquetShalikaRigidity
```

The real downstream connection is not just an export wrapper:

```text
jacquetShalikaRigidity
  -> cycC_of_fin_js
  -> cycC_holds
  -> cyclic/solvable base change
  -> induction and descent consumers.
```

`JacquetShalikaRigidity.lean` also imports smooth-vector, local bound and
absolute-rigidity packages outside the 67-file directory.  Their presence in
the terminal theorem is recorded as a boundary, not counted as part of 67.

## 3. Asset 2: measure, convolution and representation normalization

The same objects must be retained through all three layers:

```text
E                         totally complex number field
m,k                       ranks, with k <= m
pi,pi'                    normalized cuspidal subrepresentations
alpha,beta                Satake systems outside one finite place set S
psi                       one standard nontrivial adelic additive character
mu                        Haar measure on GA(E,k)
mu.withDensity beta       weighted quotient measure
Dt                        determinant height
band(E,k)                 one split-centre fundamental band
Whittaker transforms      recursively normalized using psi and the same measures
```

The local Jacquet--Shalika bound is applied only after the cusp
representations are normalized to unitary form.  Its output is the typed
Satake estimate `|alpha(w,a)| <= sqrt(nq(w))`, and similarly for `beta`.

The quotient identities use normalized double averaging, Tonelli/Fubini,
inverse invariance and the centre-band factor
`(k * [E:Q])^-1`.  Poisson cutoff uses the self-dual rational-vector lattice
for the selected pairing.  Changing the additive character, Haar scalar,
centre band, Satake twist or contragredient convention between these steps
destroys the claimed Euler/Whittaker identity.

## 4. Asset 3: analytic and branch budget

### Strict lower-rank branch (`k < m`)

`kernel_less_first_of` produces a nonzero positive kernel with compact
last-row control and Fourier-column expansion.  The preparation exponent is
`m^3`.  `kernel_less_second_of` supplies its determinant-height growth.
`mean_convergence` then factors the common Whittaker-pairing integral into a
nonvanishing holomorphic factor and the Rankin--Selberg Euler product.

### Equal-rank branch (`k = m`)

`kernel_equality_first_of` constructs one cutoff kernel `U` with its
Whittaker coefficient, local Hecke law, positivity and nonzero identity
value.  `KY` constructs a single closed translation-stable kernel `Y`; when
`pi != pi'`, cuspidal orthogonality places the common test object in `Y`.
`kernel_equality_second_of` applies the same cutoff data `(gamma,s)` and
Poisson decomposition to prove growth.  Thus both representations are tested
against a common kernel/convolution witness rather than separately selected
test functions.

### Absolute-rigidity budget

For finite systems `x,y`, the relation equates every local power sum.  Under
the assumption that no pair is common, `common_of_landau_euler` forms
nonnegative diagonal Dirichlet coefficients, controls mixed Euler terms,
uses the Rankin--Selberg pole and prime non-summability, and obtains a
contradiction.  `exists_common` removes one matching pair; induction on the
sum of the two cardinalities yields a permutation equivalence.

These are three different budgets: kernel growth/integrability, pole versus
orthogonality, and finite matching by Landau/Euler positivity.  They must not
be collapsed into one unspecified "rigidity constant".

## 5. Asset 4: reusable interfaces

The transferable contracts are:

```text
NormalizedAutomorphicPair
  (common field, ranks, unitary normalization, Satake systems, finite bad set)

CommonKernelWitness
  (one measure frame, one additive character, one cutoff,
   positivity/nonzero value, Whittaker law, growth and orthogonality law)

RankinSelbergPoleCertificate
  (local bounds, Euler factorization, nonvanishing regular factor,
   rank branch certificate)

FinitePowerSumRigidity
  (Common0 witness + removal stability -> permutation matching)

BaseChangeAlternative
  (desired lift or explicitly typed self-twist, plus exclusion certificate)
```

The last interface is a consumer pattern, not the proof of Jacquet--Shalika
rigidity itself.  It is included because this is where rigidity is used by
the RH base-change chain.

## 6. Asset 5: failure certificates

1. Haar measures are rescaled without transporting the Whittaker and quotient
   normalizations.
2. Two independently selected kernels are called a common witness.
3. The equal-rank orthogonality branch is used when ranks differ, or the
   strict-rank positive-kernel branch is used at equal rank.
4. `pi,pi'` are not unitary-normalized before the local Satake bound.
5. Euler factorization is asserted without a nonvanishing regular factor.
6. Equality of finitely many power sums is substituted for the all-power
   relation consumed by `Common0`.
7. Failure of common matching is mislabeled a self-twist.  It gives an
   analytic contradiction, not a twist.
8. Failure of quadratic/cyclic base change is not carried as the explicit
   self-twist alternative, or that alternative is discarded without the
   Frobenius-sign/Schur/restricted-irreducibility certificate.
9. The 67-file directory count is used to claim that SmoothVectorEstimates,
   JacquetShalikaBound, absolute rigidity or other published inputs are all
   transitively closed.
10. Source-level theorem wiring is reported as compiled proof-term or axiom
    closure.

The suspicious historical name `crystalline_clause_of_admitted` is not a
failure certificate: its source has an ordinary induction proof.  Name scans
cannot replace proof-body inspection.

## 7. Asset 6: applicability boundary

The following mechanisms transfer broadly: common-witness testing,
strict/equal-rank branch separation, pole-versus-orthogonality, and finite
power-sum matching by iterative removal.

The current implementation remains specialized to adelic `GL_n`, generic
Whittaker models, cuspidal representations, almost-everywhere Satake data,
the Jacquet--Shalika local bound, strong multiplicity one, and the available
Rankin--Selberg Euler product.  Non-generic forms, residual spectrum, groups
without Whittaker uniqueness, or nonstandard measure normalizations require
new supplier proofs.  The base-change self-twist exclusion additionally
depends on the attached Galois representation and restricted irreducibility.

## 8. Asset 7: proof-slice tool and open boundary

`computations/rh_jacquet_shalika_seven_asset_audit.py` checks:

- exactly 67 source files in the Rankin--Selberg directory;
- absence of literal `sorry`/axiom declarations in those files;
- the direct `rsPole_of_inputs -> rspole_of -> rigid` source chain;
- strict-rank and equal-rank kernel anchors;
- the `Common0 -> exists_common -> permutation` chain;
- the real `cycC_of_fin_js` consumer;
- the distinction between analytic mismatch, low-rank branching and
  base-change self-twist alternatives;
- the separate current SmoothVectorEstimates file count.

It is a low-memory source-slice checker.  It neither builds Lean nor infers
compiled dependency/axiom closure.  Directory-external published inputs and
the current 41-versus-42 smooth-vector ledger reconciliation remain open.

