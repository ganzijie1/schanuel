# Airy can only break an exactly critical multilevel interpolation ledger

Status: THEOREM for the scale hierarchy; TARGET for the leading-constant
identity of the combined determinant.

For a fixed prime and one Hasse--Kummer residue class, the double-difference
lemma of Note 405 gives a primitive determinant divisor of size

    k_n = c_p n^2 + O(n)

for an n-level packet. To meet the bordered high-slope condition of Note 946,
choose

    T_n = 3 k_n + O(1).

Then b_T-a_T=k_n+O(1), while the Airy high-minus-complex margin is

    T_n log(q)/6 = O(n^2).

An n-row Padé/Hermite interpolation determinant has both factorial smallness
and integral clearing cost on the larger scale

    n^2 log n + O(n^2).

Therefore

    (Airy margin)/(n^2 log n) -> 0.

The hierarchy is checked in
`tools/check_multilevel_theta_airy_scale_hierarchy.py`.

This has a sharp consequence. The multilevel Padé/theta determinant must be
exactly critical at its n^2 log n leading term: analytic smallness and all
source-saturation, Ferrers, evaluation, and denominator costs must cancel at
that order. Only then can the positive O(n^2) Airy term make the inequality
strict. Any uncancelled negative c n^2 log n term defeats the Airy receiver.

The next required calculation is consequently not another local Smith
profile. It is an exact leading-constant formula for one nonfactorizable
multilevel interpolation determinant, before specialization and after
primitive saturation. The acceptance inequality is

    S_Pade(n) - H_integral(n) = O(n^2),

followed by an O(n^2) remainder strictly smaller than the Airy margin.
