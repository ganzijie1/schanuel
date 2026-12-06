# The paired full-staircase determinant has an exact superfactorial form

Status: THEOREM in every even rank.  The all-rank proof is given in Note 958;
the earlier finite computations are retained as independent checks.

Let n=2s and use the divided-power polynomial basis

    e_j=x^j/j!,  0<=j<n.

Let T be multiplication by exp(-x) modulo x^n. Its divided-power matrix is

    T_(k,j)=(-1)^(k-j) binom(k,j),  k>=j.

Form the n row functionals

    A_r(P)=D^rP(x),
    B_r(P)=(D+1)^r T(P)(x),
    0<=r<s.

The observed exact determinant is

    |det(A_0,B_0,...,A_(s-1),B_(s-1))|
      = x^(2s^2) F_s^4/F_(2s)^2,                  (1.1)

where F_m=product_(j=1)^(m-1) j!.

The formula is basis-independent because the normalized full-staircase
channels of Note 950 form a unimodular basis in divided-power coordinates.
Direct rational verification at x=1 through n=16 is in
`tools/check_paired_pade_determinant_formula.py`; direct polynomial
factorization gives x^8/144 at n=4 and x^18/74649600 at n=6.

Each A_r may be replaced by A_r-exp(x)B_r without changing the determinant,
because B_r is already a row. Thus (1.1) is an algebraic nonzero determinant
whose complex realization contains s simultaneous Padé remainder rows.

Stirling--Barnes asymptotics give

    -log(F_s^4/F_(2s)^2)
      = (1/2)n^2 log n + O(n^2).                   (1.2)

The s remainder rows supply the same leading analytic saving. This is the
critical cancellation required by Note 948. The p=7 Airy term can affect the
remaining O(n^2) constant, provided the theta double-difference divisor is
inserted into this same paired determinant.

Note 958 proves (1.1) by a finite/infinite Cauchy--Binet squeeze.  The finite
truncation gives degree at most s^2 in the exponential parameter, while the
discarded infinite tail gives vanishing order at least s^2.  The unique
extreme term is the square of the two-node confluent Vandermonde minor
det(1/(s+j-i)!), whose absolute value is F_s^2/F_(2s).
