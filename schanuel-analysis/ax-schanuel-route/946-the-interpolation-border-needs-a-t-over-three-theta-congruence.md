# The interpolation border needs a T/3 theta congruence

Status: THEOREM for the local Smith model; exact TARGET for a multilevel
theta/Hermite construction.

Put the Airy return in local Smith coordinates and take a generic returned
row

    r_T = (c_1 p^(a_T), c_2 p^(b_T)),

with c_1,c_2 units. Let the Padé/Hasse border be h_T=(h_1,h_2), with h_1 a
unit. The actual scalar interpolation determinant is

    Delta_T = det[h_T; r_T]
            = h_1 c_2 p^(b_T) - h_2 c_1 p^(a_T).

It has the desired high valuation b_T only if

    v_p(h_2) >= b_T-a_T = T/3+O(1).                 (1.1)

Otherwise its valuation is a_T+v_p(h_2), so the low layer reappears. The
exact threshold is checked in
`tools/check_bordered_high_slope_congruence.py`.

This gives a concrete formulation of the missing multilevel theta lift. It
must construct a border whose unwanted low-slope coordinate vanishes to
depth T/3 while:

1. the wanted coordinate remains primitive;
2. the same border is the Padé-small Plucker/Hermite row at every complex
   embedding;
3. the global coefficient/denominator height of the deep congruence is
   strictly less than the T/6 Airy margin; and
4. the construction is compatible across horizontal jet truncations.

A freely chosen algebraic h_2 divisible by p^(T/3) cannot work: the product
formula charges at least T/3 log p in its conjugate height. Therefore the
divisibility must arise internally from a primitive theta/Frobenius complex
and survive elimination on the same determinant line. This is precisely
where multilevel theta lifting and the interpolation determinant must be
combined; either ingredient as an external block is degree-neutral.
