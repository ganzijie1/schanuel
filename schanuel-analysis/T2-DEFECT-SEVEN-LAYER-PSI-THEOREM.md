# T2 all-B seven-layer Psi theorem

Date: 2026-11-26

## 1. Verdict

For every `B>=5`, the complete rank-28 central defect image projects with
full rank to every layer of the seven-layer filtration:

```text
(4,9,9,13,5,4,1).                                    (1.1)
```

Equivalently, the fixed provider from
`T2-DEFECT-SEVEN-LAYER-PLUCKER-REDUCTION.md` satisfies

```text
Psi_B=p_01(B)p_23(B)p_24(B)p_47(B) != 0              (1.2)
```

for both parities.  The proof is a characteristic-zero symbolic solve and
factorization, followed by coefficient positivity after `j=t+3`.  No finite
sample nonvanishing is used.

## 2. Two-row reverse-solve extraction

Let `A(c,m)` be the selected `20x10` mode block.  For three consecutive
modes `l,m,r`, write

```text
[A(c,m) A(c,r)] [Y';Z] = -A(c,l).                    (2.1)
```

The selected-mode determinant theorem makes the `20x20` coefficient matrix
invertible for every admissible parameter.

The full transfer is unnecessary.  In the odd branch,
`K_BT_B^(-1)` is exactly rows 8 and 9 of `Y'`; in the even branch,
`P_2V_B^(-1)` is exactly rows 8 and 9 of `Z`.  This follows by reversing the
same three-term relation, not by numerical fitting.  Multiplying these two
rows by the inverse target gauge and target frame gives a based annihilator
`H_B` of `W_B`.

The checker solves the transpose of (2.1) against only two coordinate
vectors by fraction-free `DomainMatrix.solve_den`.  Thus it never forms an
exterior defect matrix or a generic full inverse.

## 3. Common factors

Put

```text
F =18j^4-108j^3+234j^2-216j+71,
A =4j^2-2j+1,       C =8j^2-4j+1,
D =6j^2-3j+1,       E =24j^2-12j+1,
G =12j^3-12j^2+6j-1,
H =4j^2-3j+1.                                        (3.1)
```

The two degree-ten factors are

```text
P_o=138240j^10-1551744j^9+7754688j^8-22781376j^7
    +43713240j^6-57390480j^5+52165938j^4-32163588j^3
    +12634926j^2-2756724j+236213,

P_e=387072j^10-4174848j^9+19797120j^8-54431424j^7
    +96581184j^6-116766072j^5+98983902j^4-59123772j^3
    +24052146j^2-5985672j+678875.                    (3.2)
```

## 4. Odd factorization

For `B=2j-1`, `j>=3`, the extracted annihilator has

```text
p01_o = -j^73(2j-1)^6(4j-1)^4 A^2D^2C^2E P_o
         /(4897760256 F),

p23_o =  j^73(2j-1)^6(4j-1)^4 A^2(6j^2-6j+1)D^2C^2E
         /544195584,

p24_o = -j^76(2j-1)^6(4j-1)^3 A D^2C^2E G
         /544195584,

p47_o =  j^76(2j-1)^4(4j-1)^3 H A D^2C E G
         /90699264.                                  (4.1)
```

Every displayed factor is nonzero on `j>=3`.

## 5. Even factorization

For `B=2j`, `j>=3`, one obtains

```text
p01_e = -j^6(j+1)^67(2j-1)^6(4j-1)^4 A^2D^2C^2E P_e
         /(78364164096 F),

p23_e =  j^6(j+1)^67(2j-1)^6(4j-1)^4 A^2D^2C^2E
         (24j^2-36j+13)/34828517376,

p24_e = -j^6(j+1)^67(2j-1)^9(4j-1)^3 A D^2C^2E G
         /8707129344,

p47_e =  j^5(j+1)^67(2j-1)^8(4j-1)^3 H A D^2C E G
         /1451188224.                                (5.1)
```

Again every factor is nonzero on `j>=3`.

## 6. Positivity proof

The only factors not immediately positive from their displayed quadratic or
cubic form are `F,P_o,P_e`.  With `j=t+3`, their coefficient lists in
ascending powers of `t` are

```text
F:   (71,216,234,108,18),

P_o: (59365061,332824044,834370206,1231537428,1185140586,
      777021408,351592728,108463680,21844800,2595456,138240),

P_e: (184134407,1030990944,2578564698,3791881404,3629283798,
      2361643848,1057934976,322161984,63840384,7437312,387072). (6.1)
```

All coefficients are strictly positive.  The remaining nontrivial-looking
factors admit

```text
6j^2-6j+1 > 0,
24j^2-36j+13 > 0,
G|_(j=t+3)=12t^3+96t^2+258t+233 > 0.                (6.2)
```

on `j>=3`; all other factors in (4.1)-(5.1) are visibly positive there.
Thus all eight Pluecker coordinates are nonzero, proving (1.2).

## 7. Consequence and boundary

Combining (1.2) with the fixed layer minors

```text
1, (p23/p01)^4, p23/p01, (p23/p01)^2,
p24*p47/p01^2, 1, 1                                (7.1)
```

proves (1.1) for every `B>=5`.  Fixed-degree rational formulas also give
polynomial chart inverse and primitive-lattice height, hence logarithmic
local cost `O(log(B+1))`.

This closes all-`B` seven-layer local incidence.  It does not prove the
changing-mode global energy estimate, identify the stabilized `G_T2,N`, or
construct the actual T4 endpoint map.  CommonRoy Gate I and Schanuel's
conjecture remain open.

## 8. Checker

Run

```text
python computations/t2_defect_seven_layer_psi_theorem.py
```

The checker reconstructs both parity annihilators from the explicit
`selected_mode_block` formulas using two-row fraction-free reverse solves,
verifies all eight factorizations, and checks the shifted positive
coefficients.  It uses no finite sample loop and forms no `45x210` matrix.
