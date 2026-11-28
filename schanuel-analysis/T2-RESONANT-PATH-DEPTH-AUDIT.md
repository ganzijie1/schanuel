# T2 resonant-path depth audit

Date: 2026-11-26

## 1. Outcome

The existing constant flag does not block two successive colour passages.
Inside the three near-unipotent kernel blocks there is an exact shortest path

```text
C1 second line -> C3 second line -> C2 second line,
full coordinate indices 7 -> 9 -> 5.                 (1)
```

The two colour-generator coefficients are `-1` and `3`, so the path product
is `-3`, not zero.  Consequently depth one cannot be deduced merely from the
support graph of the `2+2+2+2` flag.

There is an equally important correction.  After adding the mode residues,
the joint-ray residue restricted to these three lines has three distinct
eigenvalues for every positive `z=e/j`.  The apparent double harmonic term
from an unresummed Dyson expansion is therefore not a forced Jordan
`H_n^2` term: locally it can be absorbed into three different power laws.

Thus the audit neither proves depth one nor proves that an irreducible
leading `H_n^2` term occurs in the actual product.  It identifies the exact
two-passage support and shows why support alone is insufficient.

Current status:
`TWO-PASSAGE SUPPORT EXISTS; LEADING H^2 NOT ESTABLISHED`.

## 2. Exact near-block colour residue

Use the established moving quotient/kernel frame.  Full coordinates
`5,7,9` are the second basis lines of blocks `C2,C1,C3`.  The exact restriction
of the colour generator is

```text
G = [-1 -9  3
      0  3  0
      0 -1  2].                                      (2)
```

In the convention `target row, source column`, equation (2) contains

```text
7 -> 9 with coefficient -1,
9 -> 5 with coefficient  3.                          (3)
```

Their product is `-3`.  A stripped recurrence

```text
y_(k+1)=(I+epsilon G/k)y_k
```

contains from this one ordered path the second-order term

```text
-3 sum_(1<=a<b<=n) 1/(ab)
=-3/2 (H_n^2-H_n^(2)).                               (4)
```

Equation (4) is an exact combinatorial coefficient.  It is a local model of
the path, not a claim that the full T2 product equals the stripped recurrence.

## 3. Mode correction and nonresonance

The leading mode matrices of the three near blocks are

```text
[1 0;  1 1],   [1 0; -1 1],   [1 0; 1 1].          (5)
```

Their second coordinate lines are invariant eigenvalue-one lines.  The
corresponding `1/e` diagonal coefficients are exactly

```text
(0,3,2).                                             (6)
```

On a joint bulk ray `j=e/z`, colour change contributes `zG/e`.  Therefore
the complete restricted residue is

```text
R(z)=diag(0,3,2)+zG
    =[-z   -9z      3z
       0  3+3z      0
       0   -z     2+2z].                             (7)
```

Its characteristic polynomial factors exactly as

```text
(lambda+z)(lambda-3-3z)(lambda-2-2z).                (8)
```

The eigenvalue gaps are

```text
3+4z,       2+3z,       -1-z.                       (9)
```

None vanishes for `z>0`.  Hence this three-line residue is diagonalizable on
every positive joint ray.  The colour residue (2) itself likewise has three
distinct eigenvalues `-1,3,2`.

This explains the logical distinction:

```text
nonzero length-two Dyson path: yes;
unavoidable Jordan logarithm of depth two: no, not in this subsystem.
```

The `H_n^2` coefficient in (4) is present before resummation, but the full
series of repeated passages resums to powers `n^lambda` when the residue is
diagonalized.

## 4. Why this does not prove the depth-one normal form

The preceding calculation covers only three invariant leading lines in the
near-unipotent kernel sector.  The complete actual joint step has:

```text
the two-dimensional quotient;
the hyperbolic block;
first-coordinate Jordan partners of the three near blocks;
bidirectional colour leakage between quotient and kernel;
and top/defect/bottom matching regions.
```

More seriously, in the current ten-dimensional joint frame the exact bulk
operator has the previously certified positive-order self-loop

```text
ord_e T_(3,3)=1, leading coefficient 12 z^2.         (10)
```

Thus that frame is not yet in regular-singular form.  Until a non-diagonal
leading transformation absorbs (10), it is not mathematically meaningful to
classify every remaining edge as a `1/n` resonance.  The transformed residue
graph may create or remove apparent logarithmic paths.

Therefore (7)--(9) are a genuine local nonresonance theorem, but not a global
absence-of-nested-harmonics theorem.

## 5. Minimum next theorem

The required algebraic core is now:

```text
JointRegularSingularReduction:
  construct an invertible non-diagonal P(e,z), uniformly controlled for
  positive z in each bulk subregion, such that

  P(e-2,z')^(-1) T_(j,e) P(e,z)
    = T_0(z) [I+R(z)/e+O(e^-2)],                     (11)

  with four-difference-stable accumulated remainder.
```

After (11), one must decompose equal eigenvalue sectors of the induced
residue on the actual endpoint-relevant exterior bundle.  The maximal Jordan
chain length, not the raw support path length, determines the true harmonic
depth.  To obtain the depth-one Casoratian model it is enough to prove that
all endpoint-visible residue Jordan blocks have size at most two and that no
leading coefficient contains a squared logarithm after the power factors are
removed.

The accumulated part must then control the slowly varying `z` along the
actual chain.  Pointwise diagonalizability of (7) is insufficient by itself,
because eigenvector connections between different `z` values can contribute
new `1/e` terms.

## 6. Exact counterexample boundary

The following proposed shortcut is false:

```text
"The star-shaped colour-frozen kernel flag has no two-step path,
 therefore leading H_n^2 is impossible."
```

Equations (1)--(3) are an explicit exact counterexample to its premise.  Any
depth-one proof must use residue diagonalization or zero-curvature
cancellation, not flag support alone.

Conversely, the shortcut

```text
"A nonzero two-step support path forces leading H_n^2"
```

is also false: equations (7)--(9) show the path lies in a pointwise
nonresonant residue and is resummable.

## 7. Evidence boundary

Proved exactly from the actual local matrices:

```text
the colour residue (2);
the nonzero path and coefficient product -3;
the mode residues (6);
the joint residue, factorization, and positive-ray nonresonance (7)--(9).
```

Not proved:

```text
a regular-singular reduction of the complete joint operator;
uniform control as z varies through the actual chain;
absence or presence of leading H_n^2 in actual F_B;
the accumulated remainder needed by DepthOneJointNormalForm;
any all-B Casoratian or central-rank statement.
```

The local accumulated-remainder theorem remains open.

## 8. Reproduction

Run

```text
python computations/check_t2_resonant_path_depth_audit.py
```
