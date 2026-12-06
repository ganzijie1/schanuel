# The balanced carriers are nonzero at the target in every weight

## 1. Statement and moment reduction

Let

\[
 W_k=P_kS_k'-S_kP_k',\qquad
 P_k=\widetilde G_k,\qquad
 S_k=(2-\lambda)\widetilde G_{k-2},
\]

and write (W_k=d_kw_k), where (d_k>0) is its coefficient content.

### THEOREM 1.1

For every even (k\ge6),

\[
 \boxed{w_k(-1/2)>0.}                                   \tag{1.1}
\]

Put (q=-t), (0<t<1), and

\[
 M_r(t)=\sum_{d\ge1,\ d\ {m odd}}
        \frac{d^rt^d}{1-t^{2d}}.
\]

Write the integral odd Eisenstein form as

\[
 \widetilde G_j(q)=c_j
 \sum_{n\ge1,\ n\ {m odd}}\sigma_{j-1}(n)q^n,
 \qquad c_j>0,
\]

where (c_j) is a power of two.  The homogeneous identity is

\[
 \widetilde G_4=X(2-\lambda)\widetilde G_2.
\]

The common power of (X) cancels between the two columns, so

\[
 R_k:=\frac{P_k}{S_k}
 =C_k\frac{M_{k-1}M_1}{M_{k-3}M_3},\qquad C_k>0,         \tag{1.2}
\]

with (C_k) independent of (t).  Let (D=t d/dt), and put

\[
 b_r=D\log M_r,\qquad \Delta_r=b_{r+2}-b_r.
\]

Then

\[
 D\log R_k=\Delta_{k-3}-\Delta_1.                       \tag{1.3}
\]

## 2. The target interval and the baseline

The standard theta product is

\[
 \lambda(-t)=-16tA(t),\qquad
 A(t)=\prod_{n\ge1}
 \left(\frac{1+t^{2n}}{1-t^{2n-1}}\right)^8.            \tag{2.1}
\]

Its logarithmic derivative is strictly positive, hence

\[
 \frac d{dt}\lambda(-t)=-16(A+tA')<0,
 \qquad D\lambda<0.                                    \tag{2.2}
\]

Let (t_b) be defined by (\lambda(-t_b)=-1/2).  At (t=1/36),

\[
 |\lambda(-t)|>\frac49\left(\frac{36}{35}\right)^8
 >\frac{172}{315}>\frac12.
\]

At (t=1/64), elementary logarithm bounds give

\[
 \log A(t)
 \le8\left(\frac{t^2}{1-t^2}
 +\frac{t}{(1-t)(1-t^2)}\right)
 =\frac{33272}{257985}<0.129.
\]

Since (e^x<1/(1-x)) for (0<x<1), this implies (A(t)<2) and
(|\lambda(-t)|<1/2).  Therefore

\[
 \frac1{64}<t_b<\frac1{36},
 \qquad \log36<a_b:=-\log t_b<\log64.                   \tag{2.3}
\]

Set

\[
 a_d(t)=\frac{t^d}{1-t^{2d}},\qquad
 H_a(d)=D\log a_d=d\frac{1+t^{2d}}{1-t^{2d}}.
\]

Thus (b_r) is the expectation of (H_a(d)) for weights proportional to
(d^ra_d).  Both (H_a(d)) and (d^2) are strictly increasing, so strict
covariance gives (\Delta_1>0).  Since (t_b<1/36),

\[
 H_a(d)\le\frac{1297}{1295}d,\qquad b_1>H_a(1)>1.        \tag{2.4}
\]

Also

\[
 \frac{M_4}{M_3}
 \le1+\frac1{1-t^2}\sum_{d\ge3}d^4t^{d-1}<1.068435.     \tag{2.5}
\]

The last inequality follows at (t=1/36) from

\[
 \sum_{d\ge1}d^4x^{d-1}
 =\frac{1+11x+11x^2+x^3}{(1-x)^5}
\]

after subtracting the (d=1,2) terms.  Consequently

\[
 0<\Delta_1=b_3-b_1<0.071.                              \tag{2.6}
\]

## 3. A uniform high-weight spectral bound

For even (p\ge6), the Lipschitz expansion of Note 402 gives

\[
 \frac{M_{p-1}(e^{-a})}{(p-1)!}
 =\frac12\sum_{m\ge1,\ m\ {m odd}}\sum_{\ell\in\mathbb Z}
 \left[(am+2\pi i\ell)^{-p}
 -(am+\pi i(2\ell+1))^{-p}\right].                     \tag{3.1}
\]

Define

\[
 A_{m,\ell}^{(p)}=\left(\frac a{am+2\pi i\ell}\right)^p,
 \quad
 B_{m,\ell}^{(p)}=\left(\frac a{am+\pi i(2\ell+1)}\right)^p,
\]

and

\[
 F_p(a)=\frac{2a^pM_{p-1}(e^{-a})}{(p-1)!}=1+E_p(a),     \tag{3.2}
\]

where the (1) is (A_{1,0}^{(p)}).  The series are absolutely and locally
uniformly convergent for (p\ge6).

For (a\in[\log36,\log64]), use (a<4.16) and (3.14<\pi<22/7).  The first
family, with its principal term deleted, satisfies

\[
 \sum'|A^{(4)}|
 \le\frac2{81}+\frac{a^2\pi^2}{384}<0.47<0.5,           \tag{3.3}
\]

and every remaining modulus is less than (0.56).  Indeed, separate
(\ell=0), and for (\ell\ne0) use

\[
 ((am)^2+(2\pi\ell)^2)^2
 \ge16a^2\pi^2m^2\ell^2,
\]

together with
(\sum_{m\ge1,\ m\ {m odd}}m^{-2}=\pi^2/8) and
(\sum_{\ell\ne0}\ell^{-2}=\pi^2/3).

Similarly,

\[
 \sum|B^{(4)}|
 \le\frac{a^2\pi^2}{128}<1.336<1.34,                   \tag{3.4}
\]

and every modulus is less than (0.8).  Here
(\sum_{\ell\in\mathbb Z}(2\ell+1)^{-2}=\pi^2/4).
It follows that

\[
 |E_p|\le H_p:=0.5(0.56)^{p-4}+1.34(0.8)^{p-4}.         \tag{3.5}
\]

At (p=78), (H_p<9.04\cdot10^{-8}), and both terms decrease thereafter.

For (C(a)=(a/(am+ic))^p), direct differentiation gives

\[
 C'(a)=pica^{p-1}(am+ic)^{-p-1},
 \qquad |C'(a)|\le\frac pa|C(a)|.                       \tag{3.6}
\]

Thus, because (p(0.8)^{p-4}) and (p(0.56)^{p-4}) decrease for even
(p\ge78),

\[
 |E_p'|\le\frac paH_p<2.0\cdot10^{-6},
 \qquad |(\log F_p)'|<2.1\cdot10^{-6}.                  \tag{3.7}
\]

Equation (3.2) now yields

\[
 b_{p-1}=\frac pa-(\log F_p)',
\]

and hence

\[
 \Delta_{p-1}
 =\frac2a-(\log F_{p+2})'+(\log F_p)'
 >\frac2{4.16}-4.2\cdot10^{-6}>0.4807.                 \tag{3.8}
\]

Combining (2.6) and (3.8) proves (D\log R_k>0) for every (k\ge80), by
taking (p=k-2\ge78).

Finally,

\[
 W_k=-S_k^2\frac{dR_k}{d\lambda}
 =-S_k^2R_k\frac{D\log R_k}{D\lambda}>0,               \tag{3.9}
\]

because (R_k>0) and (D\lambda<0).

## 4. The finite exact range

For (6\le k\le78), `check-balanced-eisenstein-wronskian.py` constructs
the integral Wronskian exactly, divides by its exact positive content, and
checks that its coefficients alternate in sign.  Its value at
(\lambda=-1/2) is therefore a strictly positive rational number.  This is
an exact symbolic certificate, not floating-point evidence.

The finite certificate and Section 3 cover every even (k\ge6), proving
Theorem 1.1. \(\square\)

## 5. Consequence

Every primitive balanced carrier is a local unit at the logarithm-product
target.  The complex local nonvanishing condition in Note 414 is closed.  The
strict theta lift still requires its Target 4.1: an integral, low-height
realization of the simultaneous (H)-adic/local-order splitting.  The
selected-sheet specialization of Note 408 remains a separate gate.
