# T2 NonlinearCarry64: actual-orbit carry and ANF audit

Date: 2026-11-27

## 1. Outcome

This note does not prove or refute `GraphCarry64`.  It replaces the earlier
arbitrary-neighbourhood experiment by exact calculations anchored at the
cap-generated orbit for

```text
B=64n+13,  n=2,3,4,5,6,7,8,9,17.
```

At every listed block, reducing the actual boundary graph `H=16G` modulo
128 before applying the last 32 regular layers gives the required selected
GraphCarry residue.  The last case has the exceptional valuation
`nu(17)=12`, so the unbounded raw denominator counter and the selected
readout precision are visibly different mechanisms in this finite test.

This is not an all-parameter fixed-precision theorem.  No propagation law
for the actual boundary graph modulo 128 has been proved.

The first-carry response is genuinely nonlinear even when anchored at an
actual orbit point and restricted to carry coordinates occurring at that
point.  At `B=269`, a legal two-coordinate face has a nonzero quadratic ANF
coefficient in a selected target bit.  Hence a uniform linear first-carry
template is refuted.  The quadratic pattern is not constant across blocks.

## 2. Actual boundary digits

Let `j=(B+1)/2`.  Start with the exact cap-generated top state, propagate to
the boundary just before color `j-32`, normalize its first four rows, and put

```text
H=16G,
h_5=H mod 32,  h_6=H mod 64,  h_7=H mod 128.
```

The first and second carry layers are the Boolean matrices

```text
c_1=(h_6-h_5)/32 mod 2,
c_2=(h_7-h_6)/64 mod 2.                              (2.1)
```

Coordinates below flatten a `6 x 4` matrix in row-major order.  Exact
supports for the first five full ANF blocks are

```text
 n   B    supp(c_1)
 2  141   5,14,15,16,20,22
 3  205   1,2,5,8,10,13,15,18,20,22,23
 4  269   0,2,5,8,10,13,15,18,20,21,22,23
 5  333   1,2,5,8,10,15,18,20,21,22,23
 6  397   0,2,5,8,10,15,18,20,21,22,23.             (2.2)
```

The patterns already rule out a constant carry support.  Additional
actual-only checks at `n=7,8,9,17` are retained by the checker interface.

## 3. Selected-readout precision on the tested orbit

Write the twelve selected bits as the six coordinates of `Phi(H)x_s`
followed by the six coordinates of `Phi(H)x_t`, taking the coefficient of
16 modulo 32.  The good vector is

```text
g=(0,0,0,0,0,0 ; 0,0,0,0,1,0).                    (3.1)
```

The exact truncation behavior is

```text
 n    nu(n)   h_5 good   h_6 good   h_7 good
 2      6       yes         no         yes
 3      7        no        yes         yes
 4      6        no         no         yes
 5      8        no        yes         yes
 6      6        no        yes         yes
 7      7        no        yes         yes
 8      6        no         no         yes
 9      9        no        yes         yes
17     12        no        yes         yes.          (3.2)
```

Thus precision is not monotone under truncation at `n=2`, and modulo 64 is
not uniformly sufficient even in the displayed range.  Modulo 128 is
sufficient for all listed cases, including the Hensel stress case `n=17`.
The table is finite evidence only.

## 4. Legal-face ANF at an actual orbit point

For a coordinate `a` in `supp(c_1)`, consider

```text
h_5+32E_a.
```

Some such counterfactual points leave the integral 2-adic graph chart.  An
ANF coefficient is therefore recorded only on a face for which the base,
both singleton vertices, and the pair vertex all have integral selected
outputs.  This integrality restriction is essential: the raw active
coordinates do not form a Boolean cube in every block.

For a legal face `(a,b)`, let `f` be the twelve coefficient-of-16 readout
bits.  The quadratic coefficient is the exact Boolean Mobius difference

```text
q_(a,b)=f(0)+f(E_a)+f(E_b)+f(E_a+E_b).               (4.1)
```

At `B=141` and `B=205`, every computed legal coefficient (4.1) is zero.  At
`B=269`, the legal face `(0,5)` gives

```text
q_(0,5)=(0,0,0,1,0,1 ; 0,0,0,0,0,1).              (4.2)
```

The last component in (4.2) is a selected target bit.  Consequently the
first-carry response on actual-orbit-anchored legal faces is not uniformly
affine.  This strengthens the arbitrary-neighbourhood nonlinear witness,
but it is not an ANF on the cap orbit itself: for each `n` the orbit supplies
only one actual carry vector.

## 5. Counter separation and the remaining theorem

The exceptional raw factor still has the proved counter

```text
nu(n)=6+v_2(192n^2+423n+233),                       (5.1)
```

which is unbounded.  The `n=17` computation shows only that valuation 12
does not force more than seven boundary bits for the two selected readouts
in that instance.  It does not prove cancellation for every Hensel lift.

The finite data suggest a sharper next theorem than carrying the whole raw
zero-slope sector:

```text
ProjectedCarry128:
  construct two actual-orbit projected states for x_s and x_t;
  prove that all factors with valuation nu(n) cancel from their normalized
  64-step transition;
  prove closure modulo 128 and the good readout modulo 32.              (5.2)
```

Alternatively, one counterexample on a deeper Hensel branch would refute
the fixed-128 version and determine how `nu(n)` must enter the projected
state.  Neither direction is completed here.

## 6. Exact status

```text
ACTUAL_ORBIT_ANCHORED_QUADRATIC_ANF: COMPUTED_FOR_LISTED_LEGAL_FACES
ACTUAL_ORBIT_ANCHORED_NONLINEAR_FACE: PROVED
ACTUAL_H7_SELECTED_READOUT_GOOD_FOR_LISTED_BLOCKS: PROVED
HENSEL_N17_NU12_STRESS_CASE: PASSED
FINITE_ACTUAL_ORBIT_TEMPLATE: PROVED_FOR_LISTED_BLOCKS_ONLY
PROJECTED_CARRY128: NOT_PROVED
NONLINEAR_CARRY64: NOT_PROVED
GRAPHCARRY64: NOT_PROVED
TWOLIFT64: NOT_PROVED
SCHANUEL_PROVED: FALSE
```

Run

```text
python computations/check_t2_nonlinear_carry64_actual_orbit.py
```

for the full ANF audit at `B=141,205,269`.  Further blocks may be supplied
with `--blocks`; use `--actual-only` for the low-memory selected-readout
stress test without counterfactual face enumeration.
