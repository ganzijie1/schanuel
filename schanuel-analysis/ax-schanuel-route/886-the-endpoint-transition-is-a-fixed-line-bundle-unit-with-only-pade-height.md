# The endpoint transition is a fixed line-bundle unit with only Padé height

## Status

- THEOREM: on the etale open where det(S_L) is a unit, the cokernel of the
  Padé lift matrix is an invertible line and beta_L is a canonical algebraic
  trivialization.
- THEOREM: the local marked Airy return of Notes 876--877 is a second
  trivialization of the same line; its ratio with beta_L is a finite-place
  unit on the selected good disk.
- METRIC REDUCTION: the divisor/height of this transition is O(L log L)+O(1)
  and independent of the Frobenius depth T.
- OPEN: prove the corresponding transition remains bounded on every
  archimedean lift used by the adelic grid.

## 1. The algebraic cokernel line

On U_L={det(S_L) != 0}, the map Sigma_L has a saturated rank-three image in
A^4. Its cokernel

  L_L = coker(Sigma_L)

is invertible. The row beta_L annihilates Sigma_L and, because its last
coordinate is det(S_L), gives a nowhere-zero section of the dual line
L_L^vee. Thus beta_L trivializes L_L^vee on U_L.

The entries of beta_L are polynomial expressions in the three Padé channels.
For fixed defect depth m, their degree is O(L) and their coefficient height
is O_m(L log L).

## 2. The finite Airy trivialization

On the pinned good 7-adic disk, the bounded horizontal frame of Note 877
identifies the marked Airy return quotient with the constant Cartan endpoint
line. Let r_(L,v) be the resulting dual section of L_L^vee. At the base,
Notes 841 and 876 give

  beta_L = unit times r_(L,v),

and the unit is nonzero modulo the uniformizer. By analytic continuation on
the shrunken disk,

  u_(L,v)=beta_L/r_(L,v) belongs to O_v^times.             (2.1)

Thus the endpoint transition does not alter the local Fitting valuations.

## 3. Global divisor and height

On overlaps of etale charts, beta_L and r_(L,v) are sections of the same
line, so their ratio is a rational unit. Its divisor is supported only on
the fixed complement of U_L and on zeros/poles of the Padé frame.

The fixed complement contributes O(1). The Padé frame contributes degree
O(L) and height O_m(L log L). The Airy gauge is independent of L,T and has
bounded height on the chosen residue disk. Therefore

  h(u_(L,v)) = O_m(L log L)+O(1),                           (2.2)

with no term proportional to T.

This is the precise sense in which the endpoint transition is harmless for
the separated Frobenius scale: it can be charged to the Padé height budget,
not to the Airy quotient margin.

## 4. Grid compatibility

At each bounded-conjugate algebraic centre of Note 773, the same line-bundle
transition is evaluated on the finite etale chart. The numerator and
denominator are regular functions of degree O(L), so finite-map height
functoriality gives the same O_m(L log L) bound. The only potential failure
would be a centre on the fixed complement or on a zero of det(S_L); those
are removed by the declared etale grid and cost only the fixed divisor
already charged in Notes 773 and 841.

Consequently the endpoint unit can be used in the ideal-valued pushout of
Note 884 without changing the leading T-dependent metric ledger.

## 5. Remaining metric statement

The endpoint transition is not the global Arakelov estimate itself. One
still must show that the quotient metric on E_(L,T) is transported by this
line transition without principalizing D_T/J_T. Note 879 gives the receiver
metric; (2.2) shows that the boundary-line transition adds only the Padé
height.

