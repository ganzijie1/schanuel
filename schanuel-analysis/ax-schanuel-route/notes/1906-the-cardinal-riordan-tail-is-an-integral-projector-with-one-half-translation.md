# The cardinal--Riordan tail is an integral projector with one half-translation

## 1. Clearing every coefficient denominator at once

Continue Note 1903 and put

\[
 A(y)=(1-y)(1-y/2),\qquad
 B(z)=A(2z)=(1-z)(1-2z).
\]

For \(0\leq\ell<k\), define

\[
 G_\ell(z)=z^\ell B(z)^D
            [B(z)^{-D}]_{<k-\ell}.                    \tag{1.1}
\]

Then the node-\(-2\) cardinal polynomial in Note 1903 satisfies the
exact rescaling

\[
 \boxed{H_{2,\ell}(-2+2z)=2^\ell G_\ell(z).}           \tag{1.2}
\]

In particular \(G_\ell\in\mathbf Z[z]\).  Moreover,

\[
 G_\ell(z)\equiv z^\ell\pmod {z^k\mathbf Z[z]},        \tag{1.3}
\]

because the truncated inverse in (1.1) agrees with \(B^{-D}\) through
degree \(k-\ell-1\).

Thus all denominators in Note 1903's formula (4.3) are coordinate
dilation denominators.  They are not denominators of the underlying
Riordan operator.

## 2. The exact conjugated projector

Let \(P_k\) be truncation to degrees \(<k\), acting on
\(\mathbf Z[[z]]\), and let \(M_f\) denote multiplication by \(f\).
Define

\[
 {\cal C}_{D,k}=M_{B^D}P_kM_{B^{-D}}.                  \tag{2.1}
\]

Then

\[
 {\cal C}_{D,k}^2={\cal C}_{D,k},\qquad
 G_\ell={\cal C}_{D,k}(z^\ell),\qquad
 P_k{\cal C}_{D,k}P_k=P_k.                            \tag{2.2}
\]

All three identities are exact.  The first follows by inserting
\(M_{B^{-D}}M_{B^D}=1\) and \(P_k^2=P_k\); the second is (1.1); the
third is (1.3).  Hence

\[
 {\cal E}_{D,k}:=(1-P_k){\cal C}_{D,k}P_k              \tag{2.3}
\]

is the only nonidentity block of the cardinal frame.  It is an
integral Toeplitz boundary map.

Modulo two,

\[
 B(z)^D\equiv(1-z)^D,\qquad
 B(z)^{-D}\equiv(1-z)^{-D},                            \tag{2.4}
\]

so the entire leading residue is the boundary of two inverse Pascal
Toeplitz operators.

## 3. Translation formula for every residual coordinate

Let \(T_a f(z)=f(z+a)\).  From (1.2), for \(s=2,3,4\),

\[
\boxed{
[w^j]H_{2,\ell}(-s+w)
=2^{\ell-j}[u^j]\,
 T_{(2-s)/2}{\cal C}_{D,k}(u^\ell).}                  \tag{3.1}
\]

This turns every nonintegral row in Note 1903's matrices
\({\cal X},{\cal Y}\) into a coefficient of one fixed integral
projector.  The three translations are

\[
 T_0,\qquad T_{-1/2},\qquad T_{-1}.                    \tag{3.2}
\]

The endpoint \(s=4\) is therefore an ordinary integral Toeplitz
translation.  Its contribution can be moved through \(P_k\); the
interior part becomes a finite trace of a commutator and has trace
zero.  Only the boundary map (2.3) can survive.

## 4. Why the naive commutator proof is not yet valid

The middle endpoint \(s=3\) is different:

\[
 T_{-1/2}(z^n)=\sum_{j=0}^n\binom nj(-1/2)^{n-j}z^j.  \tag{4.1}
\]

It does not preserve \(\mathbf Z_2[z]\).  Consequently the formal
identity

\[
 \operatorname {tr}[P_k,T_{-1/2}{\cal C}_{D,k}]=0
\]

is true over \(\mathbf Q_2\), but it cannot be reduced modulo two term
by term.  Doing so silently assumes the horizontal-domino integrality
which is to be proved.

After (3.1) is substituted into Note 1903, (4.1) is the **only**
remaining nonintegral operator.  Equivalently, HD has been reduced to:

> In the Jacobi combination
> \(2\operatorname {tr}{\cal Y}+(\operatorname {tr}{\cal X})^2
> -\operatorname {tr}({\cal X}^2)\), the negative powers of two
> contributed by \(T_{-1/2}{\cal E}_{D,k}\) cancel.

The expected next residue is

\[
 Q_{D,k}\equiv k\pmod2\quad(k<D),\qquad
 Q_{D,D}\equiv0\pmod2.                                \tag{4.2}
\]

In projector language the first term is the trace of the identity on
\(P_k\mathbf F_2[z]\); at \(k=D\) the terminal boundary supplies the
second copy.  Establishing that statement requires an integral
normal form for the half-translation in (4.1), not merely cyclicity of
trace.

## 5. Status

Equations (1.2), (2.2), and (3.1) are all-order proved identities.
They show that the integer-translation/Toeplitz commutator part is not
the obstruction.  The sole unproved term is the half-translation of
the integral boundary map (2.3).  Thus the suggested commutator route
does not yet prove HD, but its exact failure is now a single displayed
operator rather than an unspecified parity cancellation.

Run

    python tools/check-note1906-integral-riordan-projector.py

to audit the rescaling, projector identities, translations, and the
failure of half-translation to preserve the integral lattice.
