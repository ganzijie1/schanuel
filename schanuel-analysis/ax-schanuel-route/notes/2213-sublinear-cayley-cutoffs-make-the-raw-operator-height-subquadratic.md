# Note 2213. Sublinear Cayley cutoffs make the raw operator height subquadratic

## 1. A direct coefficient-norm bound

Recall the cleared odd Cayley polynomial

\[
 C_N(E)=2\sum_{k=0}^{N-1}\frac{L_N}{2k+1}
 (E-1)^{2k+1}(E+1)^{2N-2k-2},                      \tag{1.1}

where (L_N=\operatorname{lcm}(1,3,\ldots,2N-1)).  Since

\[
 \|(E-1)^a(E+1)^b\|_1\le2^{a+b},
\]

one has the completely explicit estimate

\[
 \boxed{\|C_N\|_1\le2N L_N2^{2N-1}.}               \tag{1.2}

The prime number theorem, or the elementary bound (L_N\le(2N)!), gives

\[
 \log\|C_N\|_1=O(N)                                \tag{1.3}

with the prime number theorem and (O(N\log N)) elementarily.  Dividing
by scalar content can only decrease this norm.

For the primitive directional polynomial

\[
 F_{N,Q,p}(X,Y)=Q\widetilde C_N(Y)-p\widetilde C_N(X),
\]

it follows that

\[
 \log\|F_{N,Q,p}\|_1
 \le\log(|Q|+|p|)+O(N).                             \tag{1.4}

The same estimate holds at every embedding, with the fixed algebraic
base heights added to the (O(N)) constant.

## 2. Exterior height of all prescribed shifts

Let (R_m=O(m)) be the number of prescribed Ferrers/Macaulay shifts.
Multiplication by (F) on coefficient (ell^2)-space has operator norm
at most (|F|_1).  Hence its (R_m)-th exterior power costs at most

\[
 \log\|\wedge^{R_m}M_F\|
 \le R_m\log\|F\|_1
 =O\bigl(m(N+\log Q_\tau)\bigr).                    \tag{2.1}

No factor is paid separately for every output monomial: (2.1) is the
operator norm of the complete shifted packet.

After Note 2212, strict smallness comes from the beta exterior line and
does not require (N\asymp m).  We may therefore impose the diagonal
scale hierarchy

\[
 N\longrightarrow\infty,
 \qquad N+\log Q_\tau=o(m).                          \tag{2.2}

Then (2.1) is (o(m^2)), below the uniform beta margin
(0.1401078\ldots m^2).

## 3. Compatibility with confluent borders and simplex erosion

The Cayley powers must span the (r+1) confluent directions, so take

\[
 r\le N,
 \qquad r=o\!\left(\frac{m}{\sqrt{\log m}}\right).  \tag{3.1}

Note 2195 then gives

\[
 h(U_r^{\pm1})=O(r^2(h(\alpha)+\log(r+1)))=o(m^2).  \tag{3.2}

The support degree is (d_F=O(\omega N)).  If (D) denotes the weighted
simplex dimension, choose the interpolation cutoff (H) so that

\[
 \frac{ND}{H}\longrightarrow0.                      \tag{3.3}

Note 2199's retained density then tends to one:

\[
 \left(1-O(N/H)\right)^D=1-o(1).                    \tag{3.4}

Thus complete support, (O(m)) prescribed shifts, and a positive-density
complement are simultaneously available.

One concrete admissible hierarchy is

\[
 \log Q_\tau=o(m^{1/3}),\quad
 r\le N=\lfloor m^{1/3}\rfloor,
 \quad K=\lfloor\kappa m\rfloor,
 \quad H/(ND)\to\infty.                             \tag{3.5}

All declared transition and completion heights are then (o(m^2)).

## 4. What is now left

Notes 2210--2213 prove:

* complete finite-place saturation of the beta module;
* a uniform strict Archimedean margin for its entire redundant Pluecker
  line;
* complete-support availability in the weighted simplex;
* subquadratic raw Cayley, confluent-transition, theta-completion, and
  support-erosion costs under (3.5).

The remaining FKHRP issue is therefore exact rather than asymptotic:
the omitted theta relation-jet covectors must be identified with the
same labelled falling-factorial module on which the Cayley transition
acts.  This is the WPR/CRBC identification isolated in Note 2195.  A
height estimate cannot replace that equality.

## 5. Verification

Run

```text
python tools/check-note2213-sublinear-cayley-height.py
```

The checker constructs the cleared polynomials, verifies (1.2), checks
the exterior-height inequalities, and evaluates the explicit hierarchy.

