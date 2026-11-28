# Branch-framed Gram versus the actual CommonRoy consumer

Date: 2026-11-27

## 1. Verdict

A branch-framed mixed Hodge Gram estimate is useful but is not by itself a
CommonRoy separation theorem.  It controls the norm of an integral image; the
consumer needs a lower bound for one specified period/evaluation functional on
the distinguished certificate class.

```text
POSITIVE/COERCIVE GRAM IMPLIES EVALUATION SEPARATION       FALSE
UNIT J AND UNIT FUNCTIONAL SUFFICE                         FALSE
FULL ROY LATTICE SCALAR FRAME                              IMPOSSIBLE
CORRECT ACTUAL INPUT                                      C_N^cert (rank one)
NORMALIZED PERIOD/EVALUATION ANGLE LOWER BOUND             OPEN
FINITE/ARCHIMEDEAN SAME-CERTIFICATE PRODUCT FORMULA        OPEN
GATE I / SCHANUEL                                          OPEN
```

The open `BranchFramedCommonRoyGram` interface must therefore be strengthened
and retyped before it can serve as Gate I input.

## 2. Exact linear-algebra counterexample

Take `E=R^2` with its standard positive metric, `J=I`, and the unit source
vector `q=e_1`.  For `0<delta<1`, let

```text
ell_delta=(delta,sqrt(1-delta^2)).
```

Then

```text
J^*J=I,
||q||=1,
||ell_delta||=1,
|ell_delta(Jq)|=delta.
```

The evaluation can approach zero while every Gram eigenvalue and both norms
stay exactly one.  Thus no lower bound for `|ell(Jq)|` follows from a lower
bound for `J^*hJ` and an upper or lower bound for `||ell||`.

In dimension greater than one the obstruction is stronger: every scalar
functional has a nontrivial kernel.  It cannot be a lower frame on the full
Roy coefficient lattice.  This agrees with the independent production-point
no-go for the scalar sampling matrix.

## 3. Type correction

The project now distinguishes three objects formerly denoted by variants of
`Q_N`:

```text
D_A          divided-power diagonal on the full Roy coefficient lattice;
E_(p,N)      relation normal-form map, from Roy coefficients to relation rows;
C_N^cert     rank-one CommonRoy certificate quotient at the endpoint.
```

The full coefficient lattice is not the terminal product-formula object.  A
branch-framed Hodge construction intended for Gate I must attach to the actual
rank-one `C_N^cert` (or to a proved based-isomorphic replacement) and must
descend through the literal endpoint relations.  A Gram on `D_A` is already
positive and still says nothing about the small scalar Roy evaluation.

## 4. Corrected minimum interface

The required target is a `BranchFramedCommonRoySeparation` record with all of
the following fields on one object key:

```text
BF1  the actual endpoint lattice, rank-one quotient C_N^cert, distinguished
     primitive class q_N and positive constant generator a_N;
BF2  a branch-framed toric mixed Hodge object carrying the specified lift t;
BF3  an integral based map J_N:C_N^cert -> E_N,Z which descends from the
     literal endpoint and preserves q_N;
BF4  a declared period/evaluation functional ell_(t,N) with the exact identity
     ell_(t,N)(J_N q_N)=ev_t(q_N);
BF5  finite-place norms and the archimedean metric on this same certificate;
BF6  a quantitative normalized separation bound
       |ell_(t,N)(J_N q_N)|
       >= exp(-C F_N) ||ell_(t,N)||_* ||J_N q_N||,
     or an equivalent nonzero determinant/product-formula inequality;
BF7  branch covariance under t -> t+2*pi*i*k, with monodromy costs paid once;
BF8  compatibility with the L3 selection and L4 multiplicity ledger.
```

`BF6` is not implied by positivity of the mixed Hodge metric, by Ax--Schanuel,
or by o-minimal definability.  It is the arithmetic/period separation content.
If it is proved by a product formula, the finite and infinite norms in `BF5`
must be norms of the same nonzero global certificate, not unrelated algebraic
and Hodge objects.

## 5. Consequence

The branch-framed category remains the correct place to carry a selected
logarithm lift.  Its current positive metric can become the `BF5`
archimedean field.  It does not close `BF6`, and therefore cannot yet replace
`CertifiedCommonRoySeparation` or prove Schanuel.

The next construction should start from the corrected endpoint
`C_N^cert`, not from a deprecated `Q_N^dp` coefficient-frame notation.  It
must emit the exact evaluation identity before any Gram estimate is credited.

## 6. Reproduction

```powershell
python computations/check_branch_framed_gram_consumer_sufficiency.py
```

The checker verifies the unit-Gram/unit-functional counterexample and the
report's type/status anchors.  It does not verify an external Hodge theorem.
