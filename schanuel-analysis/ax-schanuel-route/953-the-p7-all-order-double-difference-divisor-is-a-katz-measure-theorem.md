# The p=7 all-order double-difference divisor is a Katz-measure theorem

Status: THEOREM for the forced divisor and its associated-graded leading
determinant; TARGET for nonvanishing/saturation and the circuit chain map.

Note 487 gives the exact Katz--Mahler expansion on a fixed weight component

    u_j=sum_(h=0)^j binom(j,h) 7^h b_h,              (1.1)

where

    b_h=integral x^k ((x^6-1)/7)^h d mu(x)

is integral. This uses only x^6=1 mod 7 on Z_7^times and includes the
p-depleted constant term through the integral Katz measure.

For the n by n Hankel moment matrix H_n=(u_(i+j)), apply ordinary Newton
differences to rows and then columns. The (i,j) entry becomes

    Delta^(i+j)u_0,

which is divisible by 7^(i+j). Factoring these powers gives

    det H_n = 7^(n(n-1)) det(b_(i+j)) mod 7^(n(n-1)+1).  (1.2)

Thus the depth

    k_n=n(n-1)

used provisionally in Note 949 is unconditional at the measure-lattice
level. The exact symbolic identity through n=5 is checked in
`tools/check_p7_katz_hankel_leading_divisor.py`.

Equation (1.2) also isolates the residual arithmetic condition. Note 954
shows that the first associated-graded Hankel determinant cannot be a unit
for n>7 on one Teichmuller component. The correct all-level object must keep
the complete Bockstein filtration; the forced Newton diagonal remains valid
even when the first graded quotient has additional order.

The global task is now narrower: identify this Katz moment Hankel block with
the unwanted low-slope coordinate of the paired full-staircase determinant
of Note 951 through one primitive, specialization-sensitive chain map.
