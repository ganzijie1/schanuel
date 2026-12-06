# Balanced characters give an algebraic leaf Wronskian, but not a small one

## 1. The square fixed-lattice construction

Start with one copy of `G_a times G_m`, with coordinates `(x,y)` and leaf
derivation

\[
                             D=\partial_x+y\partial_y.     \tag{1.1}
\]

For integers `A>=0`, `B>=1`, take the fixed `Z`-lattice

\[
 E_{A,B}=\left\langle x^a y^b:
       0\leq a\leq A,\ -B\leq b\leq B\right\rangle,      \tag{1.2}
\]

of dimension `N_0=(A+1)(2B+1)`.  At an arbitrary complex point
`p=(z,u)`, form the square leaf-jet matrix

\[
 W_{A,B}(p)=
 \left(D^k(x^ay^b)(p)\right)_
 {0\leq k<N_0,\ (b,a)}.                                 \tag{1.3}
\]

Every entry may be transcendental.  Indeed, along the leaf through `p`,

\[
 x^ay^b=(z+t)^a u^b e^{bt}.                              \tag{1.4}
\]

Nevertheless the determinant is the nonzero integer

\[
 \boxed{
 \det W_{A,B}(p)=
 \left(\prod_{b=-B}^{B}\prod_{a=0}^{A}a!\right)
 \left(\prod_{-B\leq b<c\leq B}(c-b)^{(A+1)^2}\right).} \tag{1.5}
\]

To prove (1.5), replace `(z+t)^a` within each fixed weight `b` by the
basis `t^a`.  This is a triangular column change of determinant one.
Factoring `u^b` from each column gives the total character

\[
 u^{(A+1)\sum_{b=-B}^{B}b}=1.                            \tag{1.6}
\]

The remaining matrix is the standard confluent Vandermonde matrix for the
distinct integer weights `-B,...,B`, giving (1.5).  This is a genuine
algebraic exterior-power interpolation determinant: the entries at `p` are
not algebraic, but their determinant is.

## 2. Several exponential coordinates

For `G=(G_a times G_m)^n`, take the tensor product of (1.2) in all
coordinates and choose the rectangular box of derivatives

\[
                   0\leq\alpha_i<N_0.                   \tag{2.1}
\]

The matrix is the Kronecker product of the one-dimensional matrices.  It
has size `N_0^n`, every selected row has total derivative order at most
`n(N_0-1)`, and

\[
 \det W^{(n)}=
   (\det W_{A,B})^{nN_0^{n-1}}\in\mathbb Z\setminus\{0\}.            \tag{2.2}
\]

If `A` and `B` are proportional to a section-degree parameter `D`, then

\[
 \dim E_{A,B}^{\otimes n}=\Theta(D^{2n}),
 \qquad T=n(N_0-1)+1=\Theta(D^2).                       \tag{2.3}
\]

Thus this fixed integral section space gives a square nonzero minor at the
natural leaf-jet scale.  Laurent characters are regular on `G_m`; on a
compactification their positive and negative exponents amount to a bounded
pole order.

## 3. Why differentiation works and integer translation does not

The functional equation becomes algebraic after infinitesimal translation:

\[
                    D(y^b)=b y^b,                        \tag{3.1}
\]

and the eigenvalue `b` is an integer.  Nonzero integer translation instead
uses `y^b -> e^{bm}y^b`.  Already for the balanced pair `y^{-1},y`, values
at shifts `0,1` have determinant

\[
                            e-e^{-1},                    \tag{3.2}
\]

which is transcendental: if it were algebraic, `e` would satisfy a
quadratic polynomial over the algebraic numbers.

More generally, there is no nonzero algebraic translation lying both on
the additive and multiplicative parts of the exponential leaf.  If `tau`
is nonzero algebraic, Hermite--Lindemann makes `e^tau` transcendental; if
`e^tau` is algebraic, a nonzero logarithm `tau` is transcendental.  The
zero translation supplies no new evaluation point.

Evaluating at unrelated algebraic points of `G` certainly gives an
algebraic determinant, but those points are not translates of `p` along
the same exponential leaf.  Such a determinant contains no automatic
information about the jets at `p`.  An algebraic-approximation argument
could compare the two, but it would require new quantitative error and
height estimates.

## 4. What the algebraic determinant does prove

Equation (1.5) proves exact normality: the selected leaf jets separate the
fixed lattice space, and no cancellation can make this square minor zero.
It is a concrete realization of the exterior-power object requested at the
end of Note 1388.  Since it is a nonzero integer, the product formula may
legitimately be applied to it.

The formula holds at every ambient point and does not use the minimal locus
`V`.  Accordingly it proves ambient interpolation normality, not a
defect-dependent rank gain.  Any Ax--Schanuel advantage must enter through
the choice of a nonsquare submatrix, additional vanishing conditions, or a
comparison with the equations of `V`.

It does **not** yet produce the small nonzero values required by Philippon
or Nesterenko.  The integer in (1.5) is generally very large.  Explicitly,
with `m=A+1`,

\[
 \log|\det W_{A,B}|=
 (2B+1)\sum_{a=0}^{A}\log(a!)
 +m^2\sum_{d=1}^{2B}(2B+1-d)\log d.                    \tag{4.1}
\]

For `A,B=Theta(D)` this is `O(D^4 log D)` in one coordinate; the tensor
determinant raises it by `nN_0^(n-1)`.  Dividing columns by their values or
changing to an interpolation-normalized basis can turn the displayed
determinant into one, but those column scalars are transcendental or the
basis change has arithmetic denominators.  That merely moves the cost out
of the determinant and is not an integral-lattice normalization.

Moreover, a square invertible jet matrix has no exact kernel.  To construct
an auxiliary section one must delete rows, enlarge columns, or apply a
small-vector argument.  Formula (1.5) can then serve as a nonvanishing
anchor for minors, but it supplies no smallness beyond the Dirichlet ledger
of Note 1388.

## 5. Strict boundary

The balanced-character Wronskian is the first explicit fixed-lattice leaf
determinant in this route whose entries at `p` may be transcendental while
the full exterior value is provably algebraic and nonzero.  The mechanism
is the algebraic infinitesimal character equation (3.1) plus cancellation
of the total character.

This solves the **algebraicity and normality** part of Gate A for this
translation-stable Laurent section space.  It does not solve the smallness,
two-sided estimate, local zero-dimensionality, or defect-factor parts of
the arithmetic independence criterion.

Run

```text
python tools/check-balanced-leaf-wronskian.py
```

The checker constructs the transcendental-entry symbolic Wronskian,
verifies the integer confluent-Vandermonde formula, audits its tensor-power
extension, and checks the minimal integer-shift failure.
