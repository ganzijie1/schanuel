# H12 direct target-span compiler

Date: 2026-11-28

## 0. Verdict

Let `Lambda_N` be the actual origin-filtered coefficient lattice, let `K_N`
be the balanced convex Roy body with all coefficient and halo inequalities,
and let `g_N in Lambda_N/16Lambda_N` be one of the uniformly proved marked
classes represented by `Z^rP_dagger`.

Suppose that, for some `s=s_N`, one H12 window supplies literal vectors

```text
x_1,...,x_s in (1/(8s))K_N intersect Lambda_N
```

under the same relative-edge and halo owner, and that `g_N` belongs to their
`Z/16` span.  Choose centered coefficients `a_i in {-8,...,7}` representing
that span relation and put `P_N=sum_i a_i x_i`.  Then

```text
P_N mod 16Lambda_N = g_N,
P_N in K_N.
```

The second statement is immediate from balanced convexity:

```text
sum_i |a_i|/(8s) <= 1.
```

Thus direct target incidence compiles to the required Roy polynomial with no
theta moment, trace word, Fourier projector, or block-code amplification.
Those tools are diagnostics or possible ways to prove incidence; once the
same packet already spans the target, paying for them again is unnecessary.

At the active rank `d=N^(9/5+o(1))`, taking `s=d^(O(1))` charges

```text
d log(8s)=N^(9/5+o(1)) log N,
```

which is below the `N^(14/5+o(1))` coefficient-volume logarithm.  The final
centered combination has only logarithmic norm loss `log(8s)`, below the
analytic scale `N^(27/20-o(1))`.  These inequalities show compatibility of
the compiler; they do not prove that the shrunken body contains the packet.

```text
DIRECT_TARGET_SPAN_COMPILER:                         PROVED
REQUIRED_UNIFORM_SHRINK:                             1/(8s)
BLOCK_CODE_REQUIRED_AFTER_DIRECT_INCIDENCE:          FALSE
HIGH_MOMENT_TRACE_REQUIRED_AFTER_DIRECT_INCIDENCE:   FALSE
SHRINK_VOLUME_POWER:                                 9/5_PLUS_LOG
COEFFICIENT_VOLUME_POWER:                            14/5
FINAL_SELECTION_LOG_LOSS:                           log(8s)
ACTUAL_H12_SHRUNK_TARGET_SPAN_SUPPLIER:              OPEN
SCHANUEL_PROVED:                                     FALSE
```

## 1. Minimal H12 theorem

The remaining affine-selection input can be stated without auxiliary
moments.  There must be constants `N_0,C` such that for every `Z>=N_0` some
`N in [Z,Z^(3/2)]` has:

1. a depth-compatible marked template `g_N=[Z^rP_dagger]`;
2. `s_N<=N^C` literal same-owner vectors in `(8s_N)^(-1)K_N`;
3. `g_N` in their modulo-16 span;
4. the selected centered combination feeding the same relative orbit edge.

Clause 1 is now proved uniformly.  Clauses 2--4, jointly, are the single
remaining H12 target-span supplier.  Rational rank in the unshrunk body,
large volume, or an abstract random code does not imply clause 3.

If a weaker packet comes with unequal shrink factors `epsilon_i`, the exact
replacement for `(8s)^(-1)` is a centered target relation satisfying

```text
sum_i |a_i| epsilon_i <= 1.
```

This is precisely the target lift score criterion, specialized to an
explicit witness.

## 2. Relation to the block-code tool

If incidence is known but a later argument independently needs a uniform
character gap, the binary block-code amplifier remains valid.  It should not
be inserted into the affine-selection path itself: doing so replaces the
direct shrink `1/(8s)` by the conservative `1/(8ts)` and may invite an
unnecessary moment order `k=O(log|A_N|)=O(d)`.

If incidence is not known, coding cannot help.  A character of the quotient
by the small packet span annihilates every mixed block and remains nontrivial
on `g_N`.

## 3. Reproduction

Run

```powershell
python computations/check_t4_h12_direct_target_span_compiler.py
```

The checker exhausts small centered modulo-16 span relations, verifies the
balanced `l1` bound exactly, checks the exponent inequalities, and enforces
the report status contract.
