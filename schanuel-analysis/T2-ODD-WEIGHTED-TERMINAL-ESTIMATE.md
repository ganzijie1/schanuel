# T2 odd local WeightedTerminalEstimate

> Extended to both parities in
> `T2-ALL-PARITY-LOCAL-WEIGHTED-TERMINAL.md`.  The sharper odd exponents in
> this note remain useful and are not replaced by the coarse even ledger.

Date: 2026-11-26

## 1. Scope and verdict

The proved odd fixed-chart formula supplies a polynomial quantitative
terminal estimate at the central defect.  Put `B=2j-1`, `j>=3`, and let
`m_A,m_C,m_AC` be the three minors from
`T2-DEFECT-ODD-ORE-THEOREM.md`.  Then

```text
|m_A(j)|  >= 14336/(81j),
|m_C(j)|  >= 17920/(81j),
|m_AC(j)| >=  8960/(81j).                            (1.1)
```

Thus the fixed odd charts have reciprocal coordinate Pluecker height
`O(j)`.  Together with the exact rational degree ledger for their stack
entries, this gives polynomial Cramer right inverses.

This is an **odd local central-interface estimate**.  It is not yet the
all-parameter `WeightedTerminalEstimate(N)` required by the determinant
tower: the even recovered branch, the complete stabilized source, and the
identity with its actual positive Gram are still missing.

## 2. Explicit minor lower bounds

For `j>=3`, the factors in the exact formulas satisfy

```text
8j^2-4j+1       >= 4j^2,
84j^2-84j+17    >= 56j^2,
S(j)             >= 16j^6,
4j-1             >= 3j,
6j^2-3j+1        >= 5j^2,

j-1              <= j,
4j-3             <= 4j,
6j^2-9j+4        <= 6j^2,
8j^2-12j+5       <= 8j^2,
H(j)             <= 18j^4.                           (2.1)
```

Substitution in the three closed formulas gives exactly (1.1).  All
denominator factors are positive on this range, so no absolute-value or
pole exception is hidden in the estimate.

## 3. Stack entries and Cramer inverses

The replaced-column tropical Cramer ledger gives, on the selected columns,

```text
compatibility-row numerator degrees <= 74, common denominator degree 59;
terminal-row numerator degrees      <= 77, common denominator degree 60.
                                                               (3.1)
```

Consequently every entry in the three odd stacks is

```text
O(j^17).                                                   (3.2)
```

This is an exact rational-degree statement, not a numerical fit.  If
`H_odd(j)` is their maximum entry modulus, then for some effective absolute
constant `C_odd`,

```text
H_odd(j) <= C_odd j^17.                                  (3.3)
```

For an `r x r` pivot block `P`, Leibniz cofactors give

```text
||P^(-1)||_infinity
 <= r (r-1)! H_odd(j)^(r-1) / |det P|.                  (3.4)
```

Using (1.1), the two four-row stack inverses are `O(j^52)` and the six-row
joint stack inverse is

```text
||P_AC^(-1)||_infinity = O(j^86).                       (3.5)
```

For a completely numerical, deliberately crude version, every raw selected
block entry is at most `32768 j^9`, and

```text
det L_j >= (125/6561) j^52.
```

Set

```text
C_X = (6561/125) 20^10 32768^20,
C_stack = 907200 C_X.                                  (3.6)
```

Direct Hadamard--Cramer propagation gives

```text
H_odd(j) <= C_stack j^135,                              (3.7)
```

and hence the explicit supported right-inverse bounds

```text
||P_A^(-1)||_inf  <= (1944/14336) C_stack^3 j^406,
||P_C^(-1)||_inf  <= (1944/17920) C_stack^3 j^406,
||P_AC^(-1)||_inf <= (58320/8960) C_stack^5 j^676.      (3.8)
```

The useful exponents are (3.5); (3.8) exists to make the word
"polynomial" completely numerical without hiding a coefficient-height
constant.

## 4. Weighted coefficient/falling coordinates

The local coordinate changes can be audited independently:

1. At jet order `A=3`, the `4 x 4` falling-evaluation matrix has
   `||F||_infinity=16`, `||F^(-1)||_infinity=2`, hence condition at most 32.
2. The constant eight-dimensional kernel flag has
   `||T||_infinity=13`, `||T^(-1)||_infinity=6`, hence condition 78.
3. The kernel weight vector is `(2,0,2,3,3,3,2,3)`, so at mode `e=2j` its
   diagonal condition is `(2j)^3=8j^3`.
4. The colour gauge exponents range from `-1` to `3`, so its condition is
   `j^4`.

Therefore the based kernel-terminal coordinate comparison has the explicit
bound

```text
kappa_infinity <= 32 * 78 * 8j^3 * j^4
                = 19968 j^7.                          (4.1)
```

On the top exterior degree of the six-row stack this changes reciprocal
Pluecker height by at most its sixth power.  Combining with (1.1) yields the
local weighted-coordinate bound

```text
reciprocal Pluecker height = O(j^(1+6*7)) = O(j^43).  (4.2)
```

Similarly, applying one based coordinate transition to (3.5) gives a local
weighted supported right inverse of order at most `O(j^93)`.

Equation (4.1) is a condition-number comparison of the named local based
changes.  It does not assert that their product is the pullback of the
global positive Gram `G_T2,N` on the actual stabilized source.

## 5. Closed and open metric fields

Closed for the odd central interface:

```text
terminal image membership:                  yes;
fixed-chart terminal rank:                  four for every odd B>=5;
coordinate reciprocal minor height:         O(j), explicitly (1.1);
coordinate supported right inverse:         O(j^86);
local falling/flag/weight/gauge condition:   <=19968 j^7;
local weighted reciprocal Pluecker height:   O(j^43).                 (5.1)
```

Still open:

```text
even defect plus recovery estimate;
one all-B chart cover including both parities;
actual stabilized-source Gram G_T2,N and exact pullback identity;
full cap-to-bottom energy rather than the central local inverse;
primitive integral lattice normalization and minimum denominator;
BIR/CommonRoy consumer identification;
MetrizedAugmentedEndpointBridge.                                (5.2)
```

Thus the odd central contribution has polynomial reciprocal height and is
subcritical in any power-scale Roy budget.  The full determinant-tower
`WeightedTerminalEstimate` remains open for object-key, parity, and global
energy reasons, not because of odd central transversality.

## 6. Checker

Run

```text
python computations/t2_odd_weighted_terminal_estimate.py
```

It verifies the factor inequalities, constants, Cramer exponents and the
falling/flag condition ledger.  It does not rerun the bordered determinants.
