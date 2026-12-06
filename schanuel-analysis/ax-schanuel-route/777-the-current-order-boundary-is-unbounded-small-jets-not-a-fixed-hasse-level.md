# 777. The current order boundary is unbounded small jets, not a fixed Hasse level

Notes 770--776 substantially sharpen the geometry but separate two meanings
of "order" that must not be confused.

## 1. The coefficient-splitting order is one

The moving cofactor coordinate `t=C_i/C_j` needs only the complete Hasse
flag of orders zero and one:

```text
F=tu+v,
D_tF=u.                                                   (1.1)
```

The resulting matrix `[t 1;1 0]` is unimodular.  Thus **first order is
already enough** to recover two independent arithmetic channel coefficient
vectors.  Going to second, fifth, or tenth Hasse order does not improve this
saturation statement.

## 2. The selected small-value order must be unbounded

The final product-formula transfer is a different problem.  For a
scale-dependent algebraic Hermite section `G_D`, Note 774 requires a packet
of small selected jets through order `T_D-1`.  If

```text
s_D = rank cost of the primitive channel packet,
H_D = total algebraic height/degree slope,
```

then the necessary strict inequality is

```text
T_D > s_D+H_D                                           (2.1)
```

with a uniform asymptotic margin.  Since the determinant scale and its
height grow, a single fixed order cannot establish Schanuel.  The required
statement is

```text
T_D -> infinity                                         (2.2)
```

together with (2.1).

This is also the order needed to obtain a compatible fixed-ideal/formal-arc
exit in Notes 501 and 503.  Separate finite-order determinants, even if they
exist at every order, do not suffice unless they belong to one coherent
filtered construction.

## 3. What Notes 770--776 close

The following items are now theorem-level.

1. The radial envelope is exactly the arithmetic direction cone times the
   torus (Note 770).
2. Direction fibres either carry relative cofactor motion or a relative
   character sector; the maximal endpoint is correctly recognized as a
   finite-cover case, not an automatic gain (Note 771).
3. Two centres give full rational rank with exact distance/index charge
   (Notes 772--774), but are height-critical.
4. One centre plus the first cofactor Hasse jet gives a primitive two-channel
   coefficient split with determinant a unit (Note 775).
5. Merely conjugating two separated arithmetic blocks through that splitter
   is an integral gauge and yields no same-line slope (Note 776).

## 4. Exact remaining theorem

The proof now needs one coherent filtered integral complex on the
cofactor-adapted circuit chart with:

1. the Hasse-split two-channel lattice of Note 775;
2. a nonsplit exponential normal-function column whose selected complex
   coefficient is the quadratic residual `mu=C dot(log y-x)` of Notes 440
   and 560;
3. a first nonzero divided Bockstein/Toda class retaining positive Kummer or
   theta Fitting slope after primitive saturation;
4. algebraic Hermite sections whose first `T_D` selected jets are all small;
5. the strict asymptotic inequality (2.1); and
6. compatibility in `D`, producing the fixed coherent residual ideal or
   formal arc required by Note 503.

Items 1 and the complex quadratic germ in item 2 are known.  The integral
adelic realization and items 3--6 remain open.  Therefore the route has not
proved Schanuel, but its missing statement is no longer "some sufficiently
high determinant order": it is a precise unbounded-order, same-line
integral normal-function theorem.

## Status

- `ANSWER TO THE ORDER QUESTION`: Hasse order one closes coefficient
  splitting; final interpolation order must tend to infinity and satisfy
  `T_D>s_D+H_D`.
- `OPEN`: construct the coherent nonsplit integral complex realizing that
  inequality.

