# The orbit-character zero is generically simple, so parameter jets do not multiply it

After Note 2334, the remaining elementary multiplicity idea is Hermite
osculation in the Legendre parameter.  It also fails generically.

Let `m=(p-1)/2`, `H=H_p`, and extend the three-sheet combination along the
orbit of a variable `lambda`:
\[
 F_p(\lambda)=H(\lambda)-H(1-\lambda)
 +2H\!\left({\lambda\over\lambda-1}\right).          \tag{1}
\]
Clear the last denominator by `(1-lambda)^m`.  For
`p=7,11 mod 24`, `m` is odd, and the exact Legendre covariance gives
\[
 \boxed{
 (1-\lambda)^mF_p(\lambda)
 =2H(\lambda)\big((1-\lambda)^m+1\big)\pmod p.}      \tag{2}
\]

At `lambda=1/3`, Euler's criterion gives
\[
 (2/3)^m=-1\pmod p,                                  \tag{3}
\]
which is the target cancellation of Note 2323.  But
\[
 {d\over d\lambda}\big((1-\lambda)^m+1\big)
 =-m(1-\lambda)^{m-1}\ne0\pmod p.                   \tag{4}
\]
Therefore the zero in (3) is simple whenever `H_p(1/3)` is nonzero, that
is, whenever the curve `E_3` is ordinary at `p`.

An exact audit of all 172 selected primes below 5000 finds
\[
 H_p(1/3)\ne0,                                       \tag{5}
\]
so every audited target zero is simple.  This finite observation is not a
theorem excluding supersingular exceptions at larger primes; such exceptions
would only provide sporadic additional multiplicity unless they had positive
density.

Thus ordinary derivatives in the orbit parameter cannot create the repeated
same-prime blocks demanded by Note 2334.  Any viable multiplicity must come
from a different direction of the extended complex--most naturally the two
flattening/deck variables--rather than repeated derivatives of the Hasse
parameter itself.

Checker: `tools/check-note2335-orbit-zero-is-simple.py`.

