# T2 CarryQuotient64: nonlinear carry and valuation-counter audit

Date: 2026-11-27

## 1. Outcome

This note does not prove or refute `GraphCarry64`.  It proves two narrower
facts about the proposed `CarryQuotient64` mechanism.

First, the exceptional denominator valuation in the last 32 regular layers
has an exact all-parameter counter.  For `B=64n+13`, put

```text
g(n)=192n^2+423n+233,
nu(n)=6+v_2(g(n)).                                  (1.1)
```

The unique largest potentially unbounded valuation among the 32 factors
`q_-(e)=3e^2-9e+8` is `nu(n)`, at `e=B+59`.  The counter is unbounded.

Second, on the legal `B=205` block the selected GraphCarry response to the
first omitted graph digit is not affine over `F_2`.  Two carry digits that
are separately invisible change the target when inserted together.  Thus a
linear invariant quotient of the first carry layer, followed by a linear
readout, cannot close the graph dynamics on an arbitrary integral graph
neighbourhood.  A valid quotient must retain nonlinear graph-chart
interaction, in addition to the valuation counter.

These statements narrow the state required for an actual-orbit proof.  They
do not show that the nonlinear state is finite, nor that it propagates along
the cap-generated orbit.

## 2. Exact exceptional valuation counter

In the final 32 regular layers before the odd defect, the even incoming modes
are

```text
e=B+3,B+5,...,B+65.                                 (2.1)
```

Only the eight values divisible by eight can have valuation at least three.
Write them as

```text
e_r=64n+16+8r,  r=0,...,7.
```

Direct polynomial factorization gives

```text
q_-(e_0)= 8(1536n^2+ 696n+  79),
q_-(e_1)=16( 768n^2+ 540n+  95),
q_-(e_2)= 8(1536n^2+1464n+ 349),
q_-(e_3)=32( 384n^2+ 462n+ 139),
q_-(e_4)= 8(1536n^2+2232n+ 811),
q_-(e_5)=16( 768n^2+1308n+ 557),
q_-(e_6)= 8(1536n^2+3000n+1465),
q_-(e_7)=64( 192n^2+ 423n+ 233).                  (2.2)
```

The parenthesized factors in the first seven lines are odd for every integer
`n`.  The other 24 even modes have valuation below three.  Hence the first
seven displayed valuations are exactly

```text
3,4,3,5,3,4,3,
```

and the last one is exactly `nu(n)` from (1.1).  Since `g'(n)=384n+423`
is odd, the root of `g` modulo two lifts uniquely to a root modulo `2^r`
for every `r`.  Therefore `nu(n)` is unbounded even with `n>=2`.

This is a genuine counter, not a fixed residue class.  It is only a counter
for the displayed determinant factor; sufficiency for the normalized graph
map is not claimed.

## 3. A nonlinear first-carry response

Use the legal `B=205`, colors `71,...,102` product from the preceding
carry-loss audit.  Let `H_0` be the actual input graph `H=16G`, reduced
entrywise modulo 128, and let `F(H)` denote the two selected output
combinations modulo 32.

Rows and columns below are zero indexed.  Put

```text
K_1=E_(0,0),  K_2=E_(0,3).
```

Exact rational graph normalization gives

```text
F(H_0+32K_1)=F(H_0),
F(H_0+32K_2)=F(H_0),                                (3.1)
```

but

```text
F(H_0+32(K_1+K_2))-F(H_0)
 =((0,0,0,0,0,16),(0,0,0,0,0,0)) mod 32.          (3.2)
```

Thus the Boolean response has algebraic degree at least two.  In particular,
there is no factorization of this full-neighbourhood response through a
linear quotient of the 24-dimensional first carry layer with a linear
selected readout.

This does not exclude a nonlinear quotient, a quotient defined only on the
actual orbit, or a linear ambient state with a nonlinear projective readout.

## 4. Actual-orbit information at the witness block

Let `H_5` and `H_6` be the actual input graph reduced modulo 32 and 64.
At `B=205`, exact evaluation gives

```text
F(H_5)=((0,0,0,0,0,16),(0,0,0,0,16,0)),
F(H_6)=((0,0,0,0,0, 0),(0,0,0,0,16,0)).           (4.1)
```

Moreover, the single correction

```text
H_5+32E_(4,2)                                      (4.2)
```

already has the good value `F(H_6)`.  This shows that the actual correction
can be much smaller than the full graph lift at this block.  It is a witness,
not a canonical state: Section 3 proves that arbitrary carry digits interact
nonlinearly, and no propagation law for (4.2) is known.

The earlier Smith computation locates the phenomenon in a zero-slope sector
of multiplicity three.  The present calculation shows that taking a linear
graded quotient of that sector is not by itself enough after graph-chart
normalization.

## 5. Revised exact target

The next admissible theorem is now:

```text
NonlinearCarry64:
  construct a state on the cap-generated orbit whose transition may depend
  on nu(n), which retains the quadratic graph-chart carry interactions, and
  prove that its selected readout is the GraphCarry64 target modulo 32.
                                                               (5.1)
```

A proof must establish closure on the actual orbit.  A fixed-modulus ambient
graph state, a linear first-digit quotient, or a Smith gap does not suffice.

## 6. Exact status

```text
FINAL32_EXCEPTIONAL_QMINUS_COUNTER: PROVED
FINAL32_EXCEPTIONAL_COUNTER_UNBOUNDED: PROVED
FIRST_CARRY_SELECTED_RESPONSE_AFFINE: REFUTED
LINEAR_FIRST_CARRY_QUOTIENT_WITH_LINEAR_READOUT: REFUTED
NONLINEAR_CARRY64: NOT_PROVED
CARRY_QUOTIENT64: NOT_PROVED
GRAPHCARRY64: NOT_PROVED
TWOLIFT64: NOT_PROVED
SCHANUEL_PROVED: FALSE
```

Run

```text
python computations/check_t2_carryquotient64_nonlinear_valuation.py
```

The checker proves the polynomial valuation classification and Hensel
unboundedness, reconstructs the legal block and actual boundary graph, and
verifies (3.1)--(3.2) and (4.1)--(4.2) with exact rational arithmetic.
