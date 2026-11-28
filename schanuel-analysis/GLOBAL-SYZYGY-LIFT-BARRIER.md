# Global syzygy lift barrier and the primitive-Plucker replacement

## 1. Low-degree special fibres need not lift

In the quadratic curve model, the fixed maximal Macaulay matrix changes rank
with the actual additive degree of `P`. A certificate direction in a lower-
degree fibre need not extend to a polynomial syzygy of the ambient family.

`computations/kernel_first_order_lift_scan.py` imposes the exact first-order
lifting equations

```text
B_0 x_y + B_y x_0=0                                    (1)
```

for every normal coefficient direction. In the minimal three-node packet,
the degree-zero certificate is first-order obstructed at `A=4,5`; hence no
global polynomial syzygy can restrict to an active certificate there.

Adding columns sometimes removes the obstruction, but the scans show that
nodes and jets are not interchangeable. For `A=3,4,5,6`, the first observed
active pairs are respectively

```text
(L,K)=(2,5),(3,6),(4,7),(5,8).
```

Thus this mechanism requires roughly `L>=A-1`. The retained Roy packet has
`L=N^0.475` and `A=N^1.2`, so it cannot rely on such global lifting.

## 2. Higher coefficient degree does not fix the fibre

For `A=3`, coefficient-quadratic syzygies have 116 active cubic directions
out of 120. The four missing monomials are exactly

```text
a_0^3, a_0^2 a_4, a_0 a_4^2, a_4^3,
```

the cubics on the degree-zero coefficient plane. Coefficient-cubic syzygies
have active dimension 325 out of 330, again missing exactly the five pure
degree-four monomials on that plane. Increasing syzygy degree therefore does
not automatically remove the vertical obstruction.

## 3. Why the quotient can still extend

Failure of global syzygy lifting does not imply failure of the primitive
Plucker quotient. Exact DVR computations show that the maximal-minor ideals
of `M` and `B` vanish to the same order along every tested degree stratum.
Their common base divisor cancels before the quotient is formed.

Therefore the global arithmetic syzygy-resultant principle is a sufficient
but overly strong target for the retained packet. The viable replacement is
the adjacent determinantal integral-closure identity in
`ADJACENT-INTEGRAL-CLOSURE-TARGET.md`.

