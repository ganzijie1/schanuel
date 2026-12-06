# Divided derivatives do not change the primitive kernel

## 1. Scope and conclusion

This note audits the proposed height improvement for Note 1808 at
`alpha=gamma=1`.  Its main conclusion is negative but exact:

> Replacing Taylor coefficients by divided derivatives, ordinary
> derivatives, or Euler derivatives related by the Stirling transform does
> not change the primitive integer kernel at all.

Consequently these row normalizations alone cannot improve the genuine
kernel height from the generic `O(M log M)` scale to `O(M)`.  A column
binomial transform exposes a useful Ferrers zero pattern, but it is an
integral unimodular reparametrization and does not by itself prove a short
kernel theorem.  The finite computations below show no hidden linear-height
law, but they are not an asymptotic lower bound.

## 2. The exact integer derivative matrix

For the column

\[
 f_{i,j,k}(z)=z^k e^{iz}\log(1+z)^j
\]

put

\[
 A_{r,(i,j,k)}=D^r f_{i,j,k}(0).
\]

If `m=r-k>=0`, the coefficient formula of Note 1808 gives

\[
 A_{r,(i,j,k)}=
 {r!\over m!}j!\sum_{n=j}^{m}{m\choose n}s(n,j)i^{m-n},             \tag{2.1}
\]

and the entry is zero for `r<k`.  Thus `A` is integral.  Let `C` be the
Taylor-coefficient matrix.  Row by row,

\[
                         A=\operatorname{diag}(0!,1!,\ldots,(M-1)!)C. \tag{2.2}
\]

The diagonal matrix is invertible over `Q`, hence

\[
 \ker_{\mathbb Q}A=\ker_{\mathbb Q}C,
 \qquad
 \ker_{\mathbb Q}A\cap\mathbb Z^N
 =\ker_{\mathbb Q}C\cap\mathbb Z^N.                              \tag{2.3}
\]

The second equality is the relevant one: the primitive coefficient lattice
is literally identical.  Smaller entries in `C` are therefore not smaller
auxiliary-polynomial coefficients.  Clearing its row denominators returns
the same equations.

## 3. The Stirling transform is an integral row equivalence

Set `x=1+z` and `delta=xD`.  The operator identity

\[
 \delta^m=\sum_{r=0}^m {m\brace r}x^rD^r                         \tag{3.1}
\]

implies at `z=0`

\[
 \delta^m f(0)=\sum_{r=0}^m {m\brace r}D^r f(0).                 \tag{3.2}
\]

The lower-triangular matrix `U=({m\brace r})` has diagonal one and inverse
`(s(m,r))`.  It belongs to `GL_M(Z)`.  The Euler-jet matrix is `UA`, so it
has exactly the same rational kernel, saturated integer kernel, rank, Smith
invariants, and gcd of maximal minors as `A`.  This proves, at all orders,
that a Stirling row transform cannot supply the desired saving.

Dividing the *columns* by `j!`, for example replacing `log(1+z)^j` by its
divided power, is different: it changes the coefficient lattice.  Returning
to the original polynomial coordinates costs the corresponding factorials.
It is not a free row normalization and is not claimed here to be useless,
only to require a separate arithmetic ledger.

## 4. The useful column transform and its limit

For each fixed `(j,k)`, apply

\[
 (e^z-1)^a=\sum_{i=0}^a(-1)^{a-i}{a\choose i}e^{iz}.              \tag{4.1}
\]

This is a unitriangular integral column transform.  Its inverse is

\[
 e^{iz}=\sum_{a=0}^i{i\choose a}(e^z-1)^a.                       \tag{4.2}
\]

The transformed columns are

\[
                    z^k(e^z-1)^a\log(1+z)^j,                     \tag{4.3}
\]

and have valuation at least `k+a+j`.  Hence every lower set of triples has
an explicit Ferrers staircase of zero entries.  The transform identifies
the two saturated kernel lattices integrally.  If `H_old,H_new` are the
sup-norm heights of corresponding vectors, the binomial row sums give

\[
 |\log H_{old}-\log H_{new}|\le I\log2                           \tag{4.4}
\]

up to the harmless convention `H>=1`.  Thus this change can alter constants
and expose pivots, but it does not erase an `M log M` term by itself.

There is an exact relation to the old Ferrers Wronskian theorem of Note
1290, but only on two faces:

* if `J=0`, (4.3) is exactly `z^k(e^z-1)^a`, Note 1290 with
  `(t,ell,u)=(z,k,a)`;
* if `I=0`, put `t=log(1+z)`.  Then
  `z^k log(1+z)^j=(e^t-1)^k t^j`, again Note 1290, and the change of jet
  variable is unitriangular because `t=z+O(z^2)`.

For `I,J>0`, the same substitution produces

\[
 (e^t-1)^k\bigl(e^{e^t-1}-1\bigr)^a t^j,                         \tag{4.5}
\]

which is not the two-index confluent-Vandermonde family of Note 1290.  The
three-index Ferrers zero shape therefore does **not** import its nonzero
determinant or its sign.  A new mixed Wronskian theorem would be needed.

## 5. Exact codimension-one data

For `I=J=1`, `N=4D`, and `M=N-1`, the kernel is one-dimensional, so its
primitive sup-norm height is canonical and exactly computable by HNF (or by
maximal cofactors divided by their gcd):

| `D` | `M` | exact primitive `H` | `log(H)/M` |
|---:|---:|---:|---:|
| 1 | 3 | 1 | 0 |
| 2 | 7 | 282 | 0.806 |
| 3 | 11 | 57,951,510 | 1.625 |
| 4 | 15 | 208,007,475,499,692,576 | 2.658 |
| 5 | 19 | 11,546,000,553,693,610,617,697,002,384,080,640 | 4.128 |

These are exact finite facts.  They do not prove an asymptotic law, and the
near-square regime has the large Siegel factor `M/(N-M)`, so it must not be
confused with the positive-kernel-proportion regime of Note 1808.

## 6. Positive-proportion and collision experiments

For a kernel of dimension greater than one define

\[
 \lambda_\infty(L)=\min_{0\ne v\in L}\|v\|_\infty,
 \qquad L=\ker_{\mathbb Q}A\cap\mathbb Z^N.                       \tag{6.1}
\]

The checker obtains an exact saturated HNF basis and applies integer LLL.
Every reported vector is verified exactly to lie in `L`, but except where
explicitly stated its height is only an **upper bound** for (6.1).

For the box family `I=J=1`, `N=4D`, `M=2D`, the LLL candidate heights are

| `D` | `M` | candidate `H` | `log(H)/M` | `log(H)/(M log M)` |
|---:|---:|---:|---:|---:|
| 3 | 6 | 2 | 0.116 | 0.064 |
| 4 | 8 | 6 | 0.224 | 0.108 |
| 6 | 12 | 57 | 0.337 | 0.136 |
| 8 | 16 | 710 | 0.410 | 0.148 |
| 10 | 20 | 11,650 | 0.468 | 0.156 |

To test dimension/collision growth, two further families use `M=floor(N/2)`:

* cubic boxes `0<=i,j,k<=L`: at `L=2,3`, `(N,H_LLL)=(27,32)` and
  `(64,9,202,015)`;
* full simplices `i+j+k<=L`: at `L=2,3,4,5`,
  `(N,H_LLL)=(10,2),(20,7),(35,446),(56,3,080,160)`.

For simplex `L=2`, exhaustive search of `{-1,0,1}^{10}` proves the exact
value `\lambda_\infty=2`.  The Smith gcds of maximal minors for simplex
`L=2,3,4` are respectively `1,4,57344`; for the box `L=2` it is `64`.
Thus there is real determinant content, but no uniform content cancellation
visible in these samples.

The ratios in the tables look more like an `M log M` scale than a stabilized
linear constant.  Logically, however, LLL candidates are upper bounds: this
observation cannot rule out undiscovered `O(M)` vectors.  It only says that
the proposed standard basis changes have not constructed them.

## 7. What remains open

An actual linear-height theorem would need new information about the
saturated mixed kernel, for example an explicit low-height Popov/Hermite
basis, a mixed three-index determinant with enough primitive content, or a
collision identity that constructs a short vector rather than merely
rescaling rows.  Divided derivatives and Stirling equivalence are now
removed from that list: as row operations they leave the target lattice
unchanged exactly.

Run the audit with

```text
python tools/check-note1811-saturated-basis.py
```

It verifies (2.1), the unimodular Stirling and binomial transforms, the
Ferrers valuation zeros, the codimension-one heights, HNF saturation, Smith
contents, and the stated tiny exact shortest-vector certificate.
