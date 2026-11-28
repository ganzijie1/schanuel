# T4 two-period transcendence measures versus period-cell observability

Date: 2026-11-27

## 0. Verdict

Put

```text
L=log 3,                 tau=2 pi i,
A=N^(6/5+o(1)),          B=N^(3/5+o(1)),
log H(P)<=N^(1+o(1)),    u=27/20.                    (0.1)
```

No verified Baker--Wustholz, Waldschmidt, Philippon, Roy, or Nesterenko
theorem gives a uniform lower bound for arbitrary nonzero

```text
F(L,tau),       F in Z[X,Y],                         (0.2)
```

at any finite degree-height cost.  Such a theorem would first prove that
`L` and `tau` are algebraically independent.  Since `exp(L)=3` and
`exp(tau)=1`, this is exactly the logarithmic `n=2` Schanuel instance for
this pair, not a known consequence of the linear-forms theory.

There are two genuine but insufficient classical results.

1. Baker--Wustholz gives effective lower bounds for **linear forms** in
   logarithms.  It does not treat a polynomial of growing degree.
2. Roy--Waldschmidt excludes every nonzero **homogeneous quadratic**
   relation among Q-linearly independent logarithms of algebraic numbers.
   The result is qualitative and does not exclude arbitrary inhomogeneous
   or higher-degree relations.

There is also an important correction to a too-coarse description of the
period-cell samples.  At a Fourier angle `theta=2 pi a/M`, put

```text
zeta=exp(2 pi i/M),
x_(a,ell)=L+2 pi i(a/M+ell).
```

Then

```text
exp(x_(a,ell))=3 zeta^a,                              (0.3)
P(x_(a,ell),3 zeta^a)=q_(a,M)(x_(a,ell)),
q_(a,M)(X)=P(X,3 zeta^a) in Q(zeta)[X].              (0.4)
```

Thus each *individual* rational-angle sample is a polynomial in one branch
of the logarithm of an algebraic number.  It is not necessary to regard it
as an arbitrary two-period value.  This does not close the gate:

* for `a=ell=0`, the best verified fixed-`log 3` measure already costs
  `N^(18/5+o(1))`;
* for `M>B`, the coefficient field has degree `d=phi(M)=N^(3/5+o(1))`.
  Taking the field norm gives an integer polynomial of degree at most
  `Ad=N^(9/5+o(1))`.  Even under the optimistic assumption that the
  fixed-algebraic-number constant were uniform, the same one-log measure
  would cost `N^(27/5+o(1))`;
* in reality both the algebraic number and the branch vary with `M` and
  `|ell|<=A`.  The fixed-alpha, fixed-branch constant in the cited theorem
  is therefore not uniform.  This can only add a missing dependence; it
  cannot justify a smaller cost.

Neither route is below `N^u`.  Moreover, a pointwise lower bound is not an
upper propagation theorem.  Consequently the classical measures do not
prove `ArithmeticPeriodCellObservability`.

```text
BAKER_WUSTHOLZ_SCOPE:                         LINEAR_FORMS_ONLY
ROY_WALDSCHMIDT_QUADRATIC_SCOPE:              HOMOGENEOUS_QUALITATIVE
ARBITRARY_TWO_PERIOD_NONVANISHING_KNOWN:      FALSE
RATIONAL_ANGLE_SAMPLE_IS_ONE_LOG_VALUE:       TRUE
FIXED_LOG3_MEASURE_COST_EXPONENT:              18/5
CYCLOTOMIC_NORM_DEGREE_EXPONENT:               9/5
OPTIMISTIC_CYCLOTOMIC_NORM_COST_EXPONENT:      27/5
AVAILABLE_NEGATIVE_EXPONENT:                   27/20
ARITHMETIC_PERIOD_CELL_OBSERVABILITY_PROVED:   FALSE
SCHANUEL_PROVED:                               FALSE
```

## 1. The exact logical boundary

The numbers `L` and `tau` are Q-linearly independent.  Indeed `L` is a
nonzero real number and `tau` is nonzero purely imaginary.  They are both
logarithms of algebraic numbers:

```text
exp(L)=3,       exp(tau)=1.                            (1.1)
```

For this pair, Schanuel's conjecture says

```text
trdeg_Q Q(L,tau,3,1) >= 2,
```

which is simply

```text
trdeg_Q Q(L,tau)=2.                                  (1.2)
```

Now suppose a claimed ``two-logarithm measure'' stated that every nonzero
`F in Z[X,Y]` obeys

```text
0<|F(L,tau)| >= exp(-Psi(deg F,log H(F))).            (1.3)
```

The strict positivity in (1.3), before any estimate on `Psi` is used,
already proves (1.2).  Therefore no theorem whose conclusion is only
Baker's linear independence can be substituted into (1.3).  This is the
precise circularity test.

The primary state-of-the-art source states the obstruction explicitly:
Waldschmidt notes that it was not known even that there exist two
algebraically independent logarithms of algebraic numbers.  His
Conjecture 1 is exactly that Q-linearly independent logarithms of algebraic
numbers are algebraically independent.

Primary source: M. Waldschmidt, *Dependence of logarithms on commutative
algebraic groups*, Rocky Mountain J. Math. 26 (1996), 1199--1225,
abstract and Section 1:
<https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/ProjectEuclid/RockyJMathBoulder.pdf>.

For a later authoritative formulation, see M. Waldschmidt,
*The Four Exponentials Problem and the Schanuel Conjecture*, Sections 7--8:
<https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/FourExponentialsSchanuel.pdf>.

## 2. What Baker--Wustholz actually supplies

Baker--Wustholz treats a nonzero linear form

```text
Lambda=b_1 log(alpha_1)+...+b_n log(alpha_n),         (2.1)
```

with algebraic numbers `alpha_i` and integer (or, in appropriate versions,
algebraic) coefficients.  Its effective lower bound is logarithmic in the
coefficient height.  Taking `alpha_1=3` and `alpha_2=1`, with the selected
nonzero branches `L` and `tau`, gives excellent control of

```text
b_1 L+b_2 tau.                                       (2.2)
```

It says nothing about a monomial `L^i tau^j` with `i+j>=2`, because such a
monomial is not a logarithm of an algebraic number and (2.1) is not closed
under multiplication of its logarithms.

Primary source: A. Baker and G. Wustholz, *Logarithmic forms and group
varieties*, J. reine angew. Math. 442 (1993), 19--62,
DOI `10.1515/crll.1993.442.19`:
<https://eudml.org/doc/153550>.

An authoritative theorem statement and discussion of scope is in
M. Waldschmidt, *Linear Independence Measures for Logarithms of Algebraic
Numbers*, Lecture 5, Theorem 5.1:
<https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/LN1819-2003.pdf>.

Thus Baker--Wustholz covers the degree-one shadow of (0.2), not the
`A=N^(6/5)` degree range required by the period-cell polynomial.

## 3. The exact quadratic result and its limit

Roy and Waldschmidt prove the following.  If
`lambda_1,...,lambda_n` are Q-linearly independent logarithms of algebraic
numbers, if the field they generate has transcendence degree one, and if
`Q` is a nonzero homogeneous quadratic form over Q, then

```text
Q(lambda_1,...,lambda_n) != 0.                       (3.1)
```

For `lambda_1=L, lambda_2=tau`, (3.1) is unconditional.  If a homogeneous
quadratic relation existed, then `Q(L,tau)` would have transcendence degree
at most one; Hermite--Lindemann gives degree at least one, so the theorem
would apply and contradict that relation.

This result is strictly narrower than the required measure:

* it is a zero/nonzero theorem, not a degree-height lower bound;
* `Q` is homogeneous of degree exactly two;
* it does not treat `L tau-c`, `L^2+tau`, or arbitrary growing-degree
  polynomials;
* its proof under the transcendence-degree-one alternative cannot be
  iterated to arbitrary degree without proving the logarithmic algebraic-
  independence conjecture.

Primary sources:

* D. Roy and M. Waldschmidt, *Quadratic Relations between Logarithms of
  Algebraic Numbers*, Proc. Japan Acad. Ser. A 71 (1995), 151--153,
  Theorem 2:
  <https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/ProjectEuclid/ProcJapanAcad71-1995.pdf>.
* D. Roy and M. Waldschmidt, *Approximation diophantienne et independance
  algebrique de logarithmes*, Ann. Sci. ENS 30 (1997), 753--796, abstract
  and the applications in Sections 1 and 7:
  <https://www.numdam.org/article/ASENS_1997_4_30_6_753_0.pdf>.

In particular, this result cannot be cited as an algebraic-independence
measure for the pair `(L,tau)`.

## 4. Why Philippon and Nesterenko criteria are not missing measures

Philippon's algebraic-independence criteria start from a sequence of
polynomials or ideals satisfying specified degree, height, local dimension,
and small-value inequalities.  They conclude a lower bound on
transcendence degree, or rule out such a sequence near a fixed prime ideal.
They do not assert a lower bound for every arbitrary `F(L,tau)`.

At the current Roy scales, the already audited fixed-curve specialization
of Philippon's criterion has the leading cost `height times degree`.  With
the standard parameters this is power `12/5`, already above `27/20`; more
importantly, applying the criterion with the zero ideal in order to prove
that `(L,tau)` has transcendence degree two would require the full family
of hypotheses whose construction is the present open gate.

Primary source: P. Philippon, *Criteres pour l'independance algebrique*,
Publ. Math. IHES 64 (1986), 5--52, especially Theorem 2.11:
<https://www.numdam.org/item/PMIHES_1986__64__5_0/>.

Nesterenko's algebraic-independence measures likewise apply after one has
constructed auxiliary functions with the required differential and
arithmetic estimates for a specified tuple.  His celebrated results for
other constants do not give a generic measure for two logarithms of
algebraic numbers.  A general discussion of what an algebraic-independence
measure assumes and proves is:

Yu. V. Nesterenko, *Measures of algebraic independence of numbers and
functions*, Asterisque 147--148 (1987), 141--149:
<https://www.numdam.org/article/AST_1987__147-148__141_0.pdf>.

Using either criterion here without supplying its small-polynomial family
and zero estimate would merely rename the missing proof.

## 5. The rational-angle one-log reduction

Let `M>B`, `0<=a<M`, and `zeta=exp(2 pi i/M)`.  For every integer `ell`,

```text
x=L+2 pi i(a/M+ell)
```

is a branch of `log(3 zeta^a)`.  Hence (0.4) is exact.  This observation
separates two issues that should not be conflated:

```text
arbitrary F(L,tau):        genuine open two-period nonvanishing;
one rational-angle sample: one logarithm with growing algebraic data.
```

Assume `q_(a,M)` is not the zero polynomial and put `K=Q(zeta)`,
`d=[K:Q]=phi(M)`.  Its coefficient norm

```text
Q_(a,M)(X)=Norm_(K/Q)(q_(a,M)(X))                   (5.1)
```

is a nonzero polynomial in `Z[X]`, and

```text
deg Q_(a,M)<=A d.                                    (5.2)
```

The elementary product/convolution estimate gives

```text
log H(Q_(a,M))
 <= O(d[N+B+log(A+1)+log(B+1)]).                    (5.3)
```

Choose, for example, a prime `M` between `B+1` and `2(B+1)`.  Then

```text
d=M-1=N^(3/5+o(1)),
deg Q=N^(9/5+o(1)),
log H(Q)<=N^(8/5+o(1)).                              (5.4)
```

The Nesterenko--Waldschmidt one-log measure has the shape

```text
-log|Q(log alpha)|
 <= C_alpha D^2[log H(Q)+D log D]/(1+log D).         (5.5)
```

For (5.4), `D log D` has power `9/5` and dominates (5.3).  Even pretending
that `C_alpha=N^o(1)` uniformly in the varying `alpha=3 zeta^a` and its
branch, (5.5) costs

```text
3(9/5)=27/5.                                         (5.6)
```

Bounding the other norm factors in order to recover a lower bound for the
selected factor costs at most `N^(9/5+o(1))`, which is lower order than
(5.6) and does not change the verdict.

The pretense about `C_alpha` is deliberately favorable, not a theorem.
The cited fixed-alpha theorem says that its effective constant depends on
the algebraic number and the chosen logarithm branch.  Here `M` grows and
`|ell|` grows as far as `A`; therefore (5.6) is an optimistic benchmark,
not a claimed uniform estimate.

At the fixed central sample `a=ell=0`, no such qualification is needed:
`alpha=3`, the branch is `L`, and the verified cost is

```text
3(6/5)=18/5.                                         (5.7)
```

Primary source for (5.5): Yu. Nesterenko and M. Waldschmidt,
*On the approximation of the values of exponential function and logarithm
by algebraic numbers*, Theorems 5--6:
<https://arxiv.org/abs/math/0002047>.

Both (5.6) and (5.7) exceed `u=27/20` by wide margins:

```text
18/5-27/20=9/4,
27/5-27/20=81/20.                                    (5.8)
```

## 6. Consequence for ArithmeticPeriodCellObservability

`ArithmeticPeriodCellObservability` asks for an **upper** estimate

```text
|P_N(L+i(theta+2 pi ell),3 exp(i theta))|
 <= exp(-N^u+o(N^u))                                 (6.1)
```

at `A+1` distant cells, derived from the small central Roy disk for the
same selected polynomial.

A transcendence measure supplies a lower estimate for a nonzero value.  It
could participate in a lattice-separation contradiction, but it cannot by
itself propagate the upper estimate (6.1).  In the only fixed datum where
the theorem is directly uniform, its lower-bound charge is `N^(18/5)`, not
`o(N^(27/20))`.  At the growing Fourier angles the norm benchmark is still
worse and uniformity is absent.

Therefore the literature checked here yields neither of the two statements
needed to close the route:

```text
(i)  a nonzero arithmetic cell quotient with lower-bound charge <N^u;
(ii) an upper propagation theorem preserving -N^u through A cells.
```

The rational-angle reduction is nevertheless useful: a future proof does
not necessarily require a full arbitrary-polynomial measure in `(L,tau)`.
It could instead exploit the coherent family of conjugate one-log values in
(0.4), but it must avoid paying the norm degree `phi(M)` and must control
the growing branches uniformly.  No inspected classical theorem does this.

## 7. Reproduction

Run

```text
python computations/check_t4_two_period_transcendence_measure_observability.py
```

The checker verifies the Schanuel specialization, the rational-angle
one-log identity, the norm degree/height power ledger, and both failed
budget comparisons.
