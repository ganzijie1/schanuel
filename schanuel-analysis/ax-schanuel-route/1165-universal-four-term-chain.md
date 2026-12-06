# Universal four-term mixed chain and its first two lifts

## 1. A coefficient generating function

For a `v=0` chart type `(a,r,0)`, the diagonal coefficient sequence is the
coefficient sequence of

```text
G_(a,r)(x) = x^(a+r) (2+x)^r (1+x)^(-a).
```

This follows directly from the negative-binomial expansion in the exact
coefficient routine. For a `v=1` source, the `j`-th Hermite excess has the
same generating function with an additional factor `x^(2j)` and scalar
`S(1+j,1)/(1+j)! = 1/(1+j)!`.

## 2. Universal diagonal kernel seed

For every `s>=2`, at primary slope `lambda=2`, define

```text
x_s = -2(2s,0,0) -2(2s,1,0)
      +(2s-1,1,0) +(2s-1,0,1).
```

After factoring `x^(2s)(1+x)^(-2s)`, its diagonal generating function is

```text
-2 -2*x*(2+x) +(2+x)*(1+x) + x*(1+x) = 0.
```

Therefore `x_s` is an exact mixed diagonal kernel vector for every `s`, not
just a finite-rank numerical pattern.

## 3. First lift

The only nonzero first excess comes from `(2s-1,0,1)`, and equals

```text
(1/2) x^(2s+3) (1+x)^(-(2s-1)).
```

The following five-term `v=0` vector cancels it:

```text
y_(s,1) = -4(2s,0,0) -4(2s,1,0) -2(2s-1,1,0)
          -(5/2)(2s-1,2,0) +2(2s-2,2,0).
```

Indeed, after the same common factor, its polynomial is

```text
-4 -4*x*(2+x) -2*(2+x)*(1+x)
 -(5/2)*x*(2+x)^2*(1+x) +2*(2+x)^2*(1+x)^2
 = -(1/2)*x^3*(1+x).
```

Thus `P_1 y_(s,1) = -E_1 x_s` as a formal generating-function identity.

## 4. Second lift

Since `y_(s,1)` is pure `v=0`, its first excess vanishes. The remaining
second excess of `x_s` is

```text
(1/6) x^(2s+5) (1+x)^(-(2s-1)).
```

For `s>=3`, it is cancelled by the seven-term vector

```text
y_(s,0) = -(16/3)(2s,0,0) -(16/3)(2s,1,0) -8(2s-1,1,0)
          -(49/6)(2s-1,2,0) +3(2s-2,2,0)
          -(4/3)(2s-2,3,0) +(7/6)(2s-3,3,0).
```

The associated polynomial identity is

```text
-16/3 -16/3*x*(2+x) -8*(2+x)*(1+x)
 -(49/6)*x*(2+x)^2*(1+x) +3*(2+x)^2*(1+x)^2
 -(4/3)*x*(2+x)^3*(1+x)^2
 +(7/6)*(2+x)^3*(1+x)^3
 = -(1/6)*x^5*(1+x).
```

This proves the two-step total recursion for this infinite family, subject
only to the finite chart-window condition. The condition holds uniformly for
`s>=3`; `s=2` is a low-page exception because the second-step boundary rows
retain one extra quotient class.

## 5. Exact finite confirmation

The checker

```text
python tools/check-universal-mixed-seed.py
```

verifies the corresponding finite matrices for `s=3,4,5`, with ranks

```text
s=3: (14,14),(14,14)
s=4: (18,18),(18,18)
s=5: (22,22),(22,22).
```

The identities above are stronger than those finite checks for this specific
chain. They do not yet control the remaining mixed kernel classes or the
terminal pointed minor required by the full stable-boundary theorem.

The three polynomial identities are independently checked by Lean in

```text
lean_checks/UniversalMixedSeedCheck.lean
```

and compile successfully with the local Mathlib ring tactic.
