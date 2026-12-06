# The full Padé staircase has a positive p=7 constant window

Status: THEOREM for the Padé frame determinant; the all-order p=7 forced
divisor is proved in Note 953; TARGET for the associated-graded nonvanishing
and the nonfactorizable theta/Airy chain map.

Correction (Notes 958, 960, 964): for total paired rank `N=2s`, the exact
ordinary-lattice contraction is `(N^2/2)log(2/|x|)`, while the natural
rank-`s` Katz quotient contributes `(7log(7)/48)N^2`.  The provisional
rank-`N` Katz insertion below overestimates this contribution by a factor of
four.

Let n=m+3 and take the tight staircase parameters

    L=n-1,  m=n-3,  N=2L-m-2=n-1.

The adjacent Padé nodes are u=n-1,n-2,...,0. The row polynomials in the
boundary/Airy frame have degrees 0,...,n-1 and leading coefficients

    c_0=1,  |c_d|=1/(N)_d  for 1<=d<n.

Therefore the generalized Vandermonde determinant has exact magnitude

    |det M_n|
      = product_(j=1)^(n-2) (j!)^2 / ((n-1)!)^(n-2).   (1.1)

Using the Barnes-G/Stirling expansion,

    -log |det M_n| = (1/2)n^2 + O(n log n).            (1.2)

In particular, the n^2 log n terms from the consecutive Vandermonde and the
falling-factorial rows cancel exactly. The formula is checked symbolically in
`tools/check_full_staircase_pade_frame_constant.py`.

For p=7 the Hasse weight period in the six-step normalization is one. Note
953 proves in the Katz measure lattice that the row-and-column differences
give

    k_n = 2 binom(n,2) = n(n-1)

of primitive congruence depth in the ideal t=1 model. Match the Airy border
by taking

    T_n = 3 k_n.

Its high-minus-complex margin is

    (T_n/6) log 7
      = (log 7/2)n^2 + O(n).

If one charges the abstract frame inversion before saturating the actual
Padé polynomial lattice, the provisional leading remainder is

    ((log 7)-1)/2 * n^2 + O(n log n),                 (1.3)

which is strictly positive.

Note 950 proves that this n^2/2 frame index cancels in the normalized channel
lattice: the genuine common denominator cost is only n log n+O(n). Thus the
window is larger than the provisional estimate (1.3).

This is the first scale choice in the present route where the exact known
Padé normalization cost is smaller than the available p=7 Airy margin.
It does not yet prove the desired determinant estimate: one must construct a
single primitive chain map in which the double-difference divisor k_n acts
on the unwanted Airy coordinate of this same full staircase frame. All
other transition, Ferrers, specialization, and outer-norm costs must then be
shown to fit inside the positive constant in (1.3).
