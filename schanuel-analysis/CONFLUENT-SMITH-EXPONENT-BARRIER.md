# Full confluent Smith exponent barrier

## 1. Ordinary mixed-direction matrix

At `(Z,W)=(0,1)`, the ordinary jets of `Z^i W^j` are

```text
D^k(Z^i W^j)|(0,1) = (k)_i j^(k-i),
D=partial_Z+W partial_W.                              (1)
```

Taking `0<=i<=A`, `0<=j<=B`, and the first
`R=(A+1)(B+1)` jets gives the square integral confluent Vandermonde matrix
`V_(A,B)`.

## 2. Exact small Smith factors

`computations/confluent_smith_exponent_scan.py` computes its Smith form.
The largest factors for `B=2` are

```text
A=0,1,2,3,4:  2, 4, 16, 96, 768,
```

and hence exactly `A! 2^(A+1)` in this range. For `B=3` they are

```text
6, 108, 1296, 69984, 5038848.
```

Thus the exponent of the full interpolation cokernel already repeats
spectral collision factors with the additive multiplicity. Passing from a
determinant to the largest invariant factor does not remove this repetition.

## 3. Rigorous asymptotic lower bound

The confluent Vandermonde determinant is, up to sign,

```text
det V_(A,B)
 = product_(j=0)^B product_(i=0)^A i!
   * product_(0<=j<l<=B) (l-j)^((A+1)^2).             (2)
```

If `e_max` is the largest Smith factor, every Smith factor divides `e_max`,
so

```text
log e_max >= (1/R) log|det V_(A,B)|
 >= c A log(A+2)+c A B log(B+2)                       (3)
```

for an absolute positive `c` once `A,B` are nontrivial. The second estimate
follows by retaining, for example, pairs with
`B/4 <= l-j <= 3B/4`, of which there are `Omega(B^2)`.

At the Roy scale `A=N^1.2`, `B=N^0.5`, (3) has power `1.7`, larger than the
available `N^u`, `u=1.3`.

## 4. Consequence

No proof may saturate or invert the complete fixed-node mixed-jet matrix.
The desired one-factorial phenomenon can only occur after taking the
algebraic-curve quotient and then using the adjacent rank-one modification
specific to the constant coordinate. This formally rules out replacing the
failed directional PD lift by full two-variable spectral interpolation.
