# Multi-avoidance selects a grid point for the filtered endpoint section

## Status

- **THEOREM:** a single arithmetic progression of (O(L)) congruence-pinned
  candidates can avoid all zeros and poles of the finite list of endpoint
  and high-Fitting functions.
- **CONSEQUENCE:** the filtered (G_{L,T}) section is nonzero at a selected
  bounded-conjugate grid point, and its endpoint transition costs only
  (O(L\log L)), uniformly in (T).
- **OPEN:** write the final adelic product-formula inequality for this
  selected section and transfer its residual contact to the Ax--Schanuel
  contradiction.

## 1. Finite list of bad functions

On the moving algebraic line of Notes 846 and 850, take the finite set

  F_L = {cross-Fitting generators, endpoint numerator, endpoint denominator,
         fixed etale-chart denominators}.

After clearing fixed poles, every member is a nonzero rational function in
the line parameter (s), and the total numerator degree satisfies

  d_L = O_m(L).                                             (1.1)

Nonzeroness of the cross packet is Note 850. Nonzeroness of the endpoint
ratio follows from its unit value at the marked finite fibre (Notes 876 and
886), so no member of `F_L` vanishes identically on the line.

## 2. Simultaneous arithmetic avoidance

Choose a fixed Airy congruence coset and an arithmetic progression

  s_j=s_0+jh,  0 <= j <= d_L,

with (h) in the fixed congruence ideal. Each nonzero numerator has at most
`d_L` roots, and the total number of forbidden indices is at most `d_L` after
including the fixed pole divisor in the degree budget. Hence one index
`j(L,Q)` satisfies

  f(s_j) != 0  for every f in F_L.                       (2.1)

Taking the common denominator (Q'=Q(d_L+1)) keeps all candidates in the
same finite residue disk and changes their height by only (O(\log L)), as
in Note 850. All selected conjugates remain in the fixed compact sets of
Note 773.

## 3. Endpoint cost

By Note 898, the (T)-dependent framed term is zero in the Airy quotient.
The endpoint ratio at the selected candidate is therefore the fixed rational
function of degree (O_m(L)) supplied by Note 886. Height functoriality gives

  h(u_{L,j(L,Q)})=O_m(L\log L),                         (3.1)

with no term proportional to (T). The same bound applies to its inverse at
the selected finite place because (2.1) avoids its divisor and the congruence
coset lies in the unit disk.

## 4. Resulting ledger

At the selected grid point, the filtered (G_{L,T}) section is:

1. algebraically nonzero;
2. finite-high divisible by (2T/3+O_m(L\log L));
3. complex quotient-bounded by (T/2+O_m(L\log L)+o(T)); and
4. connected to the Cartan endpoint by a transition of height
   (O_m(L\log L)).

Thus the remaining inequality is the strict margin

  (T/6\log q-O_m(L\log L)-o(T)>0).

## 5. Scope of the remaining exit

The arithmetic selection and endpoint transition are now reduced to the
finite avoidance lemma. The final proof still needs the explicit adelic
product-formula statement for the selected determinant-line section and the
standard Ax--Schanuel residual-arc implication; neither is being replaced by
the finite computation above.

