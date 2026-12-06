# Spectral leakage of the raw terminal kernel

## 1. Frequency multiplication after finite differences

Let the frequency nodes be `0,...,2L`.  The forward-difference column of
order `c` is

```text
Delta^c f(0)=sum_(k=0)^c (-1)^(c-k) binom(c,k) f(k). (1.1)
```

Write `C` for this column change and `D=diag(0,...,2L)`.  Frequency
multiplication in the difference basis is

```text
S=C^(-1) D C.                                   (1.2)
```

### THEOREM 1.1 -- NEWTON SPECTRAL OPERATOR

In the order basis `e_0,...,e_(2L)`,

```text
S e_c=c e_c+c e_(c-1),       e_(-1)=0.         (1.3)
```

Equivalently, `S_(c,c)=c` and `S_(c-1,c)=c`, with every other entry zero.

### Proof

Newton interpolation uses the falling factorials `x_(c)`.  The identity

```text
x x_(c)=x_(c+1)+c x_(c)                        (1.4)
```

is dual to (1.3), or one may substitute the binomial entries of `C`
directly in (1.2).  QED.

For the two frequency coordinates the source operators are

```text
S_1=S tensor I,       S_2=I tensor S,           (1.5)
```

repeated over the amplitude indices.

## 2. The raw preterminal kernel is not a spectral band

Let `A_<Q` be the exact preterminal selected-row matrix and

```text
K_Q=ker A_<Q.                                   (2.1)
```

If `K_Q` were already the scalar Hahn/Jacobi spectral band required in
note 156, it would in particular be preserved by the appropriate natural
frequency operator.  This necessary condition fails maximally in the
computed cases.

The exact finite-field script

```text
tools/analyze-terminal-spectral-invariance.py
```

computes the leakage maps

```text
K_Q --S_*--> source --A_<Q--> preterminal target. (2.2)
```

Modulo `1000003` it gives

```text
L   Q    dim K_Q   leakage ranks for S_1,S_2,S_1+S_2,S_1-S_2
1   5       9                     9,9,9,9
2  14      17                    17,17,17,17
3  27      23                    23,23,23,23.   (2.3)
```

A nonzero minor modulo a prime is an exact characteristic-zero
nonvanishing certificate.  Hence none of these operators preserves the
raw kernel in the displayed degrees.

## 3. Consequence for the filtered comparison

The failure is consistent with the four-state A3 model.  Frequency
multiplication moves a representative out of the selected preterminal
cycle space; auxiliary boundary states must first absorb that motion.
Only after quotienting boundaries can a scalar Jacobi string remain.

Therefore the following shortcut is invalid:

```text
raw terminal kernel K_Q
  -> restrict S_1 or S_2
  -> scalar Jacobi endpoint minor.              (3.1)
```

The correct comparison must construct a chain operator `S_tilde` on the
A3/Koszul resolution such that

```text
d S_tilde=S_tilde d,                            (3.2)
```

and then identify its action on the surviving terminal homology with the
irreducible scalar Jacobi matrix.  Changes of representatives are allowed
to differ by explicit boundaries.

### TARGET A3-JACOBI CHAIN OPERATOR

Using (1.3), lift frequency multiplication to the four-state complex and
prove:

1. its commutator with the filtered differential is null-homotopic;
2. boundary localization removes the three auxiliary states;
3. the induced operator on each parity homology string has positive
   off-diagonal Hahn coefficients;
4. the first character after deletion by `d_Q` is the endpoint cyclic
   vector.

The endpoint Vandermonde theorem of note 156 then proves the pointed
terminal determinant.  The computation (2.3) shows why the homotopy in
item 1 is essential rather than cosmetic.

Note 167 constructs the strict Euler part of this chain lift and proves
that the entire remaining commutator is the explicit pair of coordinate
boundary maps `P w^(P-1)` and `Q v^(Q-1)`.  Thus only their unit comparison
with the already computed edge complexes remains.

## 4. Boundary

The finite-field ranks in (2.3) disprove raw invariance in those degrees;
they do not prove the all-degree chain comparison.  The new exact formula
(1.3) supplies the operator which must be lifted, so the remaining problem
is now a finite four-state commutator/homotopy identity rather than an
unspecified spectral identification.
