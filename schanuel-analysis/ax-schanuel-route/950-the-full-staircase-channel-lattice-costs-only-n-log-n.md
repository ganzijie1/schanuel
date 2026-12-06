# The full staircase channel lattice costs only n log n

Status: THEOREM for every staircase size; strengthens and corrects the
provisional frame-cost ledger of Note 949.

Write a polynomial in divided powers as

    P(x)=sum_(k=0)^(n-1) a_k x^k/k!.

The normalized full-staircase row data consist of a_0,a_1,a_2 and

    d_r=-a_(r+3)-2a_(r+2)-a_(r+1)+r a_r,
    0<=r<=n-4.

Solving for the coefficients is the unit-triangular recurrence

    a_(r+3)=-2a_(r+2)-a_(r+1)+r a_r-d_r.           (1.1)

Therefore every standard normalized channel has integral divided-power
coefficients a_k. Its Padé partner is determined by

    Q=e^(-x)P mod x^n,

so its divided-power coefficients are

    b_k=sum_(j=0)^k binom(k,j)(-1)^(k-j) a_j,

which are integral as well. Consequently the single scalar

    (n-1)!

clears every ordinary-power coefficient of every one of the n normalized
P- and Q-channels simultaneously.

The recurrence gives |a_k|<=k! by a direct induction up to an absolute
constant, and then |b_k|<=e k! times that constant. Hence the cleared
coefficient height is

    log((n-1)!)+O(n)=n log n+O(n),                   (1.2)

not n^2/2. Exact computations through n=12 are in
`tools/check_full_staircase_channel_integrality.py`.

The cost above is per channel coefficient packet. An n-column scalar
determinant still uses the divided-power lattice index product_(k<n) k!,
whose logarithm is (1/2)n^2 log n+O(n^2); it must not be replaced by the
cruder ((n-1)!)^n index. Note 951 identifies a paired determinant whose
analytic saving has exactly this leading size.

The small determinant of the change-of-basis matrix M_n in Note 949 is thus
an index between two nonprimitive presentations; it cancels when the actual
normalized Padé polynomials are formed and must not be charged again. Under
the conditional p=7 double-difference hypothesis, the Airy margin remains
(log 7/2)n^2+O(n), leaving room for genuine O(n^2) transition costs. The
remaining task is to construct the primitive theta-to-border chain map and
compute those O(n^2) constants.
