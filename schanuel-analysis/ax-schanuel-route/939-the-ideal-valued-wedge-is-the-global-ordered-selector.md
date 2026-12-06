# The ideal-valued wedge is the global ordered selector

Status: THEOREM for the finite-module quotient class; BARRIER for treating
its intrinsic quotient norm as the ordinary absolute value of one global
algebraic scalar. Note 942 gives the correction.

Correction: the ideal-valued wedge defines a section of a positive metrized
line, but it does not principalize that line. Its T/2 intrinsic norm cannot
be inserted into the ordinary product formula for a scalar without paying
the missing first-Fitting degree.

Let (M_T) be the two-row Airy return matrix after the fixed Padé/source
frame. Write its row module as (R_Tsubset A^3), and let

    J_T = Fitt_1(coker(M_T)),
    D_T = Fitt_2(coker(M_T)).

The ordered return rows define the canonical exterior packet

    w_T = r_T \wedge r_{T+1}
       \in \wedge^2 A^3.

Its coordinate ideal is (D_T). Therefore the ideal-valued tensor

    w_T \otimes J_T^{-1}
       \in (\wedge^2 A^3) \otimes J_T^{-1}

is a canonical section of the rank-one quotient line

    Q_T = D_T J_T^{-1}.

No generator of (J_T) is chosen. At every DVR, if the Smith exponents are
(a_T\le b_T), then

    v(J_T)=a_T,  v(D_T)=a_T+b_T,
    v(Q_T)=b_T.

Thus the ordered wedge automatically selects the high layer (b_T), while
the first Fitting ideal is divided out as an ideal sheaf. The construction is
invariant under all unimodular row and source changes; the exact DVR model is
checked in `tools/check_ideal_valued_ordered_selector.py`.

At the archimedean places, equip (Q_T) with the intrinsic quotient metric

    q(M_T)=|det(M_T)|/||M_T||_F.

This is equivalent up to a dimension-two constant to the smallest singular
value. Hence the same ideal-valued section has norm

    log ||w_T\otimes J_T^{-1}||
       = (1/2)T log q + O(L log L + log T),

provided the fixed Padé endpoint gauges have the already established
O(L log L) condition bound. The finite order is (2T/3+O(L log L)).

This supplies the selector that was missing in Note 903: the section is not a
scalar principalization but the canonical wedge in the quotient line. The
remaining global step is to identify this ideal-valued wedge with the
cross-Fitting Plücker line under the endpoint cocycle and to apply the
adelic degree/product-formula inequality to this line-valued section.
