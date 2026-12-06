# Note 2091. A zero-value normal-function twist produces the required marked residual

## 1. The exact local mechanism

Let \(B\) be a boundary parameter space with marked point \(h\). Suppose it
carries:

1. a Kummer period pair \((T_0,Z)\) satisfying
   \[
   Z=e^{T_0}
   \]
   on its Kummer leaf;
2. a scalar period/normal-function coordinate \(\nu\) satisfying
   \[
   \nu(h)=0.                                           \tag{1.1}
   \]

Define the twisted additive coordinate

\[
 T=T_0+\nu,                                           \tag{1.2}
\]

and keep the same algebraic toric coordinate \(Z\).

At the marked point,

\[
 e^{T(h)}
 =e^{T_0(h)}e^{\nu(h)}
 =Z(h).                                               \tag{1.3}
\]

Thus the twisted period still passes through the exponential graph at
\(h\).

Its logarithmic residual is

\[
 \boxed{
 d\log Z-dT
 =dT_0-d(T_0+\nu)
 =-d\nu.}                                             \tag{1.4}
\]

Consequently,

\[
 [d\nu_h]\neq0\text{ in }E/L
 \quad\Longrightarrow\quad
 [d\log Z-dT]_h\neq0\text{ in }E/L.                   \tag{1.5}
\]

This is exactly Condition 3 of Note 2085.

## 2. Why this avoids the Kummer classification

Away from the zero locus of \(\nu\),

\[
 e^T=Ze^\nu\neq Z.
\]

Therefore the twisted period does not carry an open family into the
ordinary exponential graph. Note 2083 does not force it to be a rational
Kummer correspondence.

The construction is designed to meet the graph only on the marked zero
locus of the normal function. It is an isolated/boundary incidence, which
is precisely the branch left open by Note 2083.

This also explains why an exact prime-form identity is the wrong target.
If \(Z=e^T\) identically in the whole family, then

\[
 d\log Z-dT=0
\]

identically. The useful object is a first-order twist which vanishes in
value but not in derivative.

## 3. The closing lemma

### Proposition 3.1 (marked twist lemma)

Assume:

1. the rank-one target normal form of Note 2085 has \(q\neq0\);
2. the target excess coefficient
   \(c=(\lambda')^tq\) is therefore nonzero;
3. a scalar admissible normal function \(\nu\) is coupled to the same
   marked boundary incidence and satisfies
   \[
   \nu(h)=0,\qquad [d\nu_h]\neq0\text{ in }E/L;
   \]
4. the twisted period is \(T=T_0+\nu\) as in (1.2).

Then the specialized auxiliary residual obeys

\[
 [\theta_E]=-[d\nu_h]\neq0.
\]

Hence

\[
 \eta\wedge\eta'
 =c\,\eta\wedge\theta_E
 =-c\,\eta\wedge d\nu_h\neq0.                         \tag{3.1}
\]

The source distribution has at least two independent excess conormals.
The Frobenius argument of Note 1368 produces a positive-dimensional
exponential germ through the selected point, contradicting minimal
isolation.

Thus a scalar zero-value/nonzero-derivative twist is sufficient to finish
the local Ax--Schanuel route.

## 4. Baer sum, not a split product

Equation (1.2) should be implemented as the Baer sum of the Kummer
extension with the scalar normal-function extension on the same boundary
base. It must not be implemented by taking an independent product of
period spaces.

The distinction is essential.

* A split product adds both an ambient direction and an excess direction;
  its virtual defect does not improve.
* A Baer sum changes the extension class inside the existing rank-one
  additive coordinate. The toric coordinate \(Z\) is unchanged, while its
  additive lift acquires the derivative \(d\nu\).

This is the defect-neutral coupling required in Notes 2089--2090.

## 5. The remaining FQR input

The proof has now reduced the Hodge boundary problem to the following
pointwise scalar statement.

> **Scalar flagged twist (SFT).** On a multilevel boundary stratum carrying
> an ordered vanishing-cycle flag, construct a scalar admissible normal
> function \(\nu\) such that:
>
> \[
> \nu(h)=0,\qquad [d\nu_h]\neq0\text{ in }E/L,
> \]
>
> and whose Baer sum with the Kummer extension is algebraic in the ambient
> mixed-period moduli problem.

The pointed \(H\)-component \(\kappa_p-\kappa_q\) in Hain's boundary
formula is the leading candidate. A second degeneration level can supply
a monodromy-fixed covector

\[
 \ell\in H^\vee,
\]

and then

\[
 \nu=\ell(\kappa_p-\kappa_q)                           \tag{5.1}
\]

is scalar. Choosing \(p=q\) at the marked boundary gives \(\nu(h)=0\);
separating the points in a direction on which the associated differential
does not vanish gives \(d\nu_h\neq0\).

The next calculation is to make (5.1) precise in the two-level limiting
mixed Hodge structure and to verify that its derivative survives modulo
the old excess line.

