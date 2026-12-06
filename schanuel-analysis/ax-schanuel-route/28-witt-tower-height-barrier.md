# The p=2 Witt tower is not a sparse lift

## 1. Exact Witt recursion

Let

```text
[X]+[1]=(s_0(X),s_1(X),s_2(X),...)
```

in the 2-typical Witt ring, with `s_0=X+1`. Equality of ghost components
gives, for `n>=1`,

```text
X^(2^n)+1
 = sum_(i=0)^n 2^i s_i(X)^(2^(n-i)).
```

Therefore

```text
s_n(X)=2^(-n) [X^(2^n)+1
  - sum_(i=0)^(n-1) 2^i s_i(X)^(2^(n-i))]
```

is an integral polynomial. It is the canonical fixed-prime candidate for
replacing the height-expensive one-step Frobenius relation in `27`.

The first coordinates are

```text
s_1=-X,
s_2=-X-2X^2-X^3,
s_3=-X-4X^2-9X^3-12X^4-9X^5-4X^6-X^7.
```

The apparent sparsity at the first level disappears immediately.

## 2. Rigorous height lower bound

### THEOREM 2.1 (Witt-coordinate height explosion)

Let `H_n` be the maximum absolute coefficient of `s_n`. Then

```text
H_n >= (2^(2^n)-2)/(2^n(2^n-1)),
```

and consequently

```text
log H_n >= 2^n log 2-2n log 2-O(1).
```

The integral division available in the defining ghost equation is only

```text
n log 2.
```

Thus the coefficient height divided by the finite gain tends to infinity.

### Proof

Put `a_n=|s_n(1)|`. For `i<n`, the exponent `2^(n-i)` is even. The ghost
equation at `X=1` therefore gives

```text
2^n a_n
 = 2^(2^n)-2
   + sum_(i=1)^(n-1) 2^i a_i^(2^(n-i))
 >= 2^(2^n)-2.
```

The degree of `s_n` is at most `2^n-1`, and its constant coefficient is
zero. Hence

```text
a_n=|s_n(1)| <= (2^n-1)H_n.
```

Combining the inequalities proves the result. QED.

## 3. Exact computation

The checker

```text
python ax-schanuel-route/tools/check-witt-tower-height.py
```

constructs the Witt coordinates recursively over the integers through level
eight, verifies every ghost identity and divisibility, and reports degrees,
term counts, heights, and finite-gain ratios.

At level eight it finds

```text
degree=255,
nonzero terms=255,
log H_8 approximately 168.91,
8 log 2 approximately 5.55.
```

## 4. Consequence

### BARRIER WITT-TOWER

Keeping the prime fixed at `p=2` and lifting Frobenius syzygies one Witt
coordinate at a time does not repair `FROB-SYZYGY-1`. The tower has
double-exponential coefficient size in its level, while its integral
division grows only linearly.

Introducing each Witt coordinate as a new circuit variable can hide the
expanded coefficients syntactically, but the arithmetic line-bundle degree
or the ghost-component evaluation recovers the same growth. Such a circuit
presentation is useful only if an independent analytic contraction offsets
the bound in Theorem 2.1.

## 5. Remaining fixed-prime possibility

The surviving possibility is not a termwise Witt lift. It must use a
determinant or exterior power in which the large Witt coefficients cancel
before taking the archimedean norm, or exploit evaluations with enough
radial contraction to dominate a term of size `2^n log 2`.

This leads to the next strict test:

### TARGET WITT-DETERMINANT

Construct a family of exterior-power Witt/Cartier relations whose primitive
determinant has coefficient height `o(2^n)` while retaining total
2-adic valuation comparable to its rank, and prove nonvanishing by a
separate exponential-polynomial zero estimate.
