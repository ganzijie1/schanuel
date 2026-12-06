# Deterministic Cartier automaton for the scaled kappa kernel

## 1. The mod-three series

Recall from notes 126--127

```text
H(U)=h(12U)=tanh(sqrt(3U))/sqrt(3U) in Z_3[[U]],
H(U)=1-U H(U^3) mod 3.                            (1.1)
```

For `k,a>=0`, put

```text
C(k,a)=[U^a]H(U)^k in F_3.                       (1.2)
```

These are exactly the row-scaled one-variable coefficients of note 135:

```text
C(k,a)=12^a [s^a]h(s)^k mod 3.                  (1.3)
```

## 2. Cartier transition table

For a series `f`, let

```text
Lambda_d f=sum_(n>=0)[U^(3n+d)]f times U^n,
d=0,1,2.                                         (2.1)
```

### THEOREM 2.1 -- DETERMINISTIC EXPONENT TRANSITION

Write

```text
k=3q+r,       r in {0,1,2}.                      (2.2)
```

Then

```text
r=0:  Lambda_0 H^k= H^q,
      Lambda_1 H^k=0,
      Lambda_2 H^k=0;

r=1:  Lambda_0 H^k= H^q,
      Lambda_1 H^k=-H^(q+1),
      Lambda_2 H^k=0;

r=2:  Lambda_0 H^k= H^q,
      Lambda_1 H^k= H^(q+1),
      Lambda_2 H^k= H^(q+2).                    (2.3)
```

### Proof

Frobenius gives `H(U)^(3q)=H(U^3)^q`.  From (1.1),

```text
H(U)=1-UH(U^3),
H(U)^2=1+U H(U^3)+U^2 H(U^3)^2                 (2.4)
```

in characteristic three.  Multiply (2.4) by `H(U^3)^q` and collect the
three residue classes of the exponent.

## 3. Coefficient automaton

Write `a=3b+d`.  Applying (2.3) to (1.2) gives one deterministic step:

```text
(r,d)=(0,0): C(k,a)= C(q,b);
(r,d)=(1,0): C(k,a)= C(q,b);
(r,d)=(1,1): C(k,a)=-C(q+1,b);
(r,d)=(2,0): C(k,a)= C(q,b);
(r,d)=(2,1): C(k,a)= C(q+1,b);
(r,d)=(2,2): C(k,a)= C(q+2,b);                  (3.1)
```

and every unlisted pair gives zero.  Iterate from the least significant
ternary digit of `a`.  When `a=0`,

```text
C(k,0)=1.                                        (3.2)
```

### COROLLARY 3.1 -- UNIT-VALUED KAPPA KERNEL

For every `k,a>=0`,

```text
C(k,a) in {0,+1,-1}.                             (3.3)
```

Thus the scaled one-variable kappa kernel is a signed deterministic
base-three automaton, not a general dense coefficient array.

## 4. Two-variable terminal entries

For the double-cover entry of note 135, after the `12^(a+b)` row scaling,
the spectral part is

```text
C(k,a) C(ell,b) in {0,+1,-1}.                   (4.1)
```

Amplitude order `h` only selects the common mod-four cover shift and
multiplies (4.1) by the explicit binomial coefficient `c_h(e,r)`.  Hence the
entire mod-three terminal matrix is the synchronous product of:

1. two deterministic ternary Cartier automata;
2. one four-residue diagonal-shift automaton;
3. the finite rectangle and terminal-staircase boundary conditions.

This gives a finite-state formulation of the global allocation problem.

## 5. Barrier: the first residue field is insufficient

The deterministic automaton describes the first associated-graded layer
exactly, but that layer need not have full generic rank.  Exact computation
for `L=2` gives a persistent 32-dimensional kernel in the polynomial matrix
over `F_3[rho]` built only from (3.1).  Thus no matching using only the first
Cartier digit can prove the terminal determinant.

Higher 3-adic digits cannot be inserted naively as coefficients of
`F_3[[rho]]`: mixed-characteristic carries matter, for example

```text
2*2=1+3=1+rho^2.                                 (5.1)
```

Consequently an equicharacteristic multi-digit calculation is diagnostic
only.  The correct higher obstruction calculation must take place in the
ramified DVR

```text
Z_3[rho]/(rho^2-3).                              (5.2)
```

## 6. Corrected all-degree target

### TARGET RAMIFIED-CARTIER-STAIRCASE

Construct the successive obstruction complex over the actual DVR (5.2).
Its first differential is governed by (3.1), while every later differential
must include the genuine 3-adic digits and their carries.  Identify this
ramified complex with the rectangle Koszul--Veronese resolution and prove
that all free special-fibre modes are lifted.

The desired conclusion is nonzero determinant, not necessarily a 3-adic
unit: already `L=2` has positive ramified determinant valuation.  A bounded
finite-state description of all higher obstruction maps would close the
finite-source saturation step without requiring a closed formula for every
Smith string.
