# A single scalar tail polynomial stops at boundary degree three

> **Correction (Note 1012).**  The obstruction below is correct for the
> associated-graded layer choice `H=2b+1`, but that is not the layer of the
> new minimal odd-tail relation once `b>=5`.  The correct layer is
> `H=(3b+5)/2`; at that layer a scalar formula exists for every odd `b`.
> Thus this note records why the *old layer choice* fails, not an obstruction
> to the general odd-tail construction.

Status: corrected scope.  The exact calculation remains useful because it
prevents returning to the wrong associated-graded representative.

## 1. The scalar ansatz

For odd target boundary degree `b`, put

```text
H=2b+1,       r=b+2.                               (1.1)
```

Consider

```text
P(D)^r [s^H] C(sz)T(s,z),                         (1.2)
```

where `C(x)` is a polynomial of degree at most `H`.  On a source component
of boundary degree `beta<b`, angular exponent

```text
e=-beta,-beta+2,...,beta,                         (1.3)
```

and first-frequency power `p`, the coefficient selected from
`C(x)(1+x)^e` has index

```text
k=H-beta-2p                                      (1.4)
```

and polynomial `z`-degree `k+p`.  Every term with

```text
k+p>=r                                            (1.5)
```

must therefore have zero coefficient if (1.2) is to be annihilated by
`P(D)^r` at all roots of `P`.

Writing `C=sum c_ix^i`, these are the rational linear equations

```text
sum_i c_i binom(e,k-i)=0                          (1.6)
```

for all triples `(beta,e,p)` satisfying (1.3)--(1.5).  The target extreme
survives precisely when

```text
sum_i c_i binom(-b,b+1-i) !=0.                    (1.7)
```

## 2. Exact classification in the first cases

Exact rational row reduction gives

```text
b=1: scalar solutions exist; C=1 is a choice,
b=3: the solution is unique up to scale; C=(1+x)^2,
b=5: coefficient matrix has full column rank 12,
b=7: coefficient matrix has full column rank 16,
b=9: coefficient matrix has full column rank 20.  (2.1)
```

Thus the formula of Note 1010 is the last nontrivial solution of the simple
ansatz (1.2), at least through the exact systems tested.  For `b=5,7,9`
there is not even a scalar solution that accidentally kills the target:
the only `C` is zero.

Run

```text
python tools/check-odd-tail-scalar-ansatz.py
```

The checker builds (1.6) directly with generalized binomial coefficients;
no Stirling matrix, modular arithmetic, or numerical tolerance is involved.

## 3. Correct resolution of the obstruction

There are two possible responses to the failure at `H=2b+1`: introduce
operator-valued corrections, or move to the actual minimal layer selected
by the boundary deficit.  Note 1012 proves that the second choice works and
is much simpler.  For `b=2m+1`, it gives

```text
P(D)^(2m+3) [s^(3m+4)](1+sz)^(m+1)T=0.          (3.1)
```

The change from `2b+1=4m+3` to `3m+4` is precisely what removes the full-rank
systems in (2.1).  In particular, `b=5` uses layer `10`, not layer `11`, and
has coefficients `(1,3,3,1)`.  No `P'` correction is needed for the odd-tail
generators themselves.  Operator-valued terms may still enter the source
differentials between generators; this note no longer asserts that they are
needed to construct the generators.
