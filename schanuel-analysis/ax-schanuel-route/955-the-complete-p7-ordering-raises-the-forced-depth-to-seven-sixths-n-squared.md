# The complete p=7 ordering raises the forced depth to seven-sixths n squared

Status: THEOREM for the Katz moment divisibility and exact combinatorial
depth; TARGET for primitive realization in the circuit border.

For every a>=1 and x in Z_7^times, the lifting-the-exponent identity gives

    x^(6*7^(a-1))-1 in 7^a Z_7.

Thus the Katz moment sequence admits compatible Newton differences at period

    t_a=7^(a-1)

on every Bockstein page. Arrange the row indices 0,...,n-1 by the standard
7-ordering and apply the same transforms to columns. The forced determinant
depth is

    k_n=2 sum_(a>=1) sum_(r mod 7^(a-1)) binom(L_(r,a),2),  (1.1)

where L_(r,a) counts indices in the residue class r.

Each pair i<j is counted once for a=1 and once more for every power of 7
dividing j-i. Therefore

    k_n=n(n-1)+2 sum_(1<=i<j<n) v_7(j-i)
       =n(n-1)+2 v_7(product_(j=1)^(n-1) j!).        (1.2)

The equality of (1.1) and (1.2) is checked through n=79 in
`tools/check_p7_complete_ordering_depth.py`.

Legendre summation gives

    k_n=(7/6)n^2+O(n log n).                         (1.3)

Using Bockstein pages up to a=ceil(log_7 n) also replaces the seven-point
first-page support by a support of size at least n, so the rank cap in Note
954 is not an all-page obstruction.

For an `n` by `n` Katz block, matching the Airy border uses
`T_n=3k_n+O(1)`, and the high-minus-complex margin becomes

    (k_n/2) log 7
      =(7 log 7/12)n^2+O(n log n).                  (1.4)

Scale warning (Note 960): the paired Pade determinant of Note 951 has total
rank `N=2s`, but its flag quotient has rank only `s`.  A natural quotient
Katz block therefore has depth `k_s`, not `k_N`.  In terms of total rank,
its margin is `(7 log 7/48)N^2+O(N log N)`, four times smaller than (1.4)
with `n=N`.  Formula (1.4) remains correct only when `n` denotes the actual
Katz-block rank.

larger than the first-page margin. What remains is to realize the complete
7-ordering transformations as a primitive integral theta block on the same
paired Padé determinant, with all Bockstein transition matrices retained
rather than separately saturated page by page.
