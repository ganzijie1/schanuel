# Note 1724. A two-residual height theorem closes only the real anchored branch

## 1. Audit question and answer

This note audits the implication chain in Notes 1579, 1603--1616, 1640,
1657, 1663, 1684--1689, and 1700--1723.  It assumes, hypothetically, that
the remaining Hermite--Pluecker two-residual problem is solved with exactly
the uniform additive height required by the delta ledger.

The strict conclusion is then only the following real anchored statement:

> **Conditional anchored conclusion.**  Let
> `b in Qbar_{>0}\{1}` and let `alpha` be a real algebraic irrational.  With
> the real branch `lambda=log b` and `theta=b^alpha`, the completed
> Hermite--Pluecker argument would rule out
> `P(lambda,theta)=0` for every nonzero `P in Qbar[X,Y]`.

Equivalently, it would prove the algebraic independence of `log b` and
`b^alpha` in this real positive anchored setting.  This is the
one-algebraic-coordinate, anchored subcase of the rank-two algebraic-
direction problem (RAI2).  It is not full RAI2, not the general rank-two
minimal-counterexample case, and not Schanuel's conjecture.

Two missing arrows occur before the Hermite packet is even available:

1. a general minimal counterexample is not known to have algebraic
   projective direction;
2. an algebraic direction is not known to possess a nonzero algebraic
   exponential coordinate which can be normalized to `e^lambda=b`.

Neither arrow is supplied by a two-residual theorem.

## 2. The implication ladder

Let `P=(a,e^a)` be a minimal-arity counterexample and let
`V=Zcl_Qbar(P)`.  Lower-arity Schanuel, used inductively, gives the
defect-one geometry and Note 1579 excludes a positive-dimensional analytic
branch of the exponential graph inside `V` through `P`.  Thus `P` is
isolated in that intersection.  Isolation is not an arithmetic
specialization theorem.

The actual ladder is

\[
\begin{array}{c}
\text{minimal counterexample}\
\Downarrow\quad\text{(proved: isolation)}\\
\text{isolated point in its }\overline{\mathbf Q}\text{-locus}\\
\dashrightarrow\quad\text{(missing compression/envelope)}\\
\text{algebraic projective direction }a_i=\alpha_i\lambda\\
\dashrightarrow\quad\text{(missing existence of an algebraic character)}\\
e^\lambda=b\in\overline{\mathbf Q}^{*}\\
\Downarrow\quad\text{(extra real-positive hypotheses)}\\
(b,\alpha,\lambda,\theta)=(b,\alpha,\log b,b^\alpha)\\
\dashrightarrow\quad\text{(two-residual height theorem plus ledger)}\\
\operatorname{trdeg}_{\overline{\mathbf Q}}\overline{\mathbf Q}
(\log b,b^\alpha)=2.
\end{array}                                                   \tag{2.1}
\]

The dashed arrows are open.  In particular, the last arrow cannot be moved
upward across either of the first two dashed arrows.

Note 1604 makes the first obstruction numerical.  The radial exponential
curve has Zariski-closure dimension

\[
 n+1+\rho,\qquad
 \rho=\operatorname{trdeg}_{\overline{\mathbf Q}}
 \overline{\mathbf Q}(a_2/a_1,\ldots,a_n/a_1).              \tag{2.2}
\]

Its dimension is `n+1` exactly when the projective direction is algebraic.
A fixed low-dimensional arithmetic envelope would force this, but the
construction of such an envelope is precisely the missing compression
bridge of Note 1603.  Equation (2.2) cannot be read backwards without that
bridge.

For the second obstruction, Note 1611 proves only that the rank of algebraic
characters is at most one in the rank-two algebraic-direction situation.
It does not prove that this rank is at least one.  Therefore the anchor is
an additional hypothesis, not a normal form for every algebraic direction.

## 3. What the hypothetical two-residual theorem must contain

The phrase "two-residual height theorem" is sufficient only if it includes
all of the following clauses for the actual Hermite packet, rather than for
an arbitrary polynomial pair.

1. It selects normalized augmented Pluecker residuals, or two constant
   combinations of them, whose gcd is exactly the residual determinantal
   divisor after the justified `Theta`-content is removed.
2. It simultaneously controls the normalized cofactor lifts.  Note 1721's
   abstract two-combination lemma alone does not preserve a high--low chart
   or its cofactor height.
3. It gives a genuine polynomial Bezout certificate of additive height
   `O(B+q^2 log q)`, not the generic multiplicative cost `O(qB)`.
4. It controls degree, denominators, primitive/projective content, and the
   exponent of the remaining `Theta` power.  At specialization, the term
   `a |log theta|` must be retained whenever it is a cost.
5. Its leading constants in

   \[
   \left({C_0C\over\delta}+C' S\delta\right)T\log T+O_S(T)
                                                               \tag{3.1}
   \]

   are independent of `S`, `delta`, and `T` in the order used by the proof.
   One first chooses `delta`, then a fixed sufficiently large `S`, and only
   then lets `T` tend to infinity.  An unspecified `O_S(T log T)` term does
   not close this comparison.
6. It applies to the relation-specific selected auxiliary vector used by
   zero removal.  A lower bound for each raw terminal edge does not prevent
   cancellation in a signed residual combination.

These clauses contain the decisive remaining transcendence estimate.  They
cannot be replaced by generic Euclid: the pair
`F=Theta^d`, `G=1-H Theta` forces certificate height at least
`(d-1)log H` (Note 1721).

Under the real positive anchor, the other ingredients used by the final
ledger are the analytic zero-removal upper bound, lowest-chart and terminal-
edge HCIZ estimates, active-set Casoratian nonvanishing, exterior-incidence
multiplicity away from zero, and the exact normalized residual ideal.  The
HCIZ statements require their real ordered-node hypotheses; they do not
silently extend the proof to arbitrary complex logarithm branches.

## 4. Proof dependency table

The word "proved" below always means proved in the cited notes under the
displayed hypotheses.  It does not mean that the hypotheses have been
obtained from a general Schanuel counterexample.

| ID | Statement | Status in this route | Needed for anchored conclusion | Needed to reach a general counterexample | Source |
|---|---|---|---:|---:|---|
| G1 | Minimal arity plus lower-arity Schanuel gives defect-one setup | conditional induction step | no | yes | 1579, 1603 |
| G2 | The minimal point is analytically isolated in its own Qbar-locus | proved from G1 | no | yes | 1579 |
| G3 | Fixed/controlled Qbar arithmetic envelope along accumulating rational scalars | **missing** | no | yes | 1603 |
| G4 | The minimal counterexample has algebraic projective direction | **missing; would follow from a suitable G3** | no | yes | 1604 |
| G5 | Rank-two algebraic-direction failure reduces to RAI2 | proved as a conditional reduction | no | yes | 1608--1616 |
| G6 | An algebraic exponential character exists | **missing; rank at most one is not existence** | no | yes | 1611 |
| A1 | `b in Qbar_{>0}\{1}`, real algebraic irrational `alpha`, real `lambda=log b` | extra anchor hypothesis | yes | not supplied | 1616, 1640 |
| A2 | Assume a relation `P(lambda,b^alpha)=0` and build the Hermite arithmetic framework | conditional contradiction setup | yes | only after A1 | 1657, 1659, 1663 |
| A3 | Analytic zero-removal upper bound at depth `L<delta T` | proved in the stated packet | yes | no direct general form | 1663, 1684 |
| A4 | Lowest real chart and every raw terminal Ferrers edge cost `exp(-O_S(T log T))` | proved under real ordered-node hypotheses | yes | no complex version supplied | 1700--1704 |
| A5 | Active-set/exterior incidence removes every nonzero prime; residual gcd is a `Theta` power | proved under packet inequalities; zero handled separately | yes | packet-specific | 1705--1709, 1714--1719 |
| A6 | Normalized cofactor residuals generate exactly `Delta_(N+1)/Delta_N` | proved | yes | packet-specific | 1720 |
| A7 | Select/compress charts while retaining additive lift height | **missing** | yes | no | 1720--1723 |
| A8 | Hermite-specific two-residual Bezout certificate of additive height | **missing hypothetical theorem** | yes | no | 1689, 1721, 1723 |
| A9 | Constants, `Theta` exponent, denominators, and order `delta -> S -> T` satisfy (3.1) | must be an explicit theorem clause | yes | no | 1684--1689, 1700 |
| C1 | Algebraic independence of `log b` and `b^alpha` | follows conditionally from A1--A9 | conclusion | special case only | this audit |
| C2 | Full RAI2 with no algebraic exponential coordinate | **does not follow** | no | still open | 1616 |
| C3 | Every general minimal counterexample is excluded | **does not follow** | no | G3, G4, G6 still open | 1603--1616 |
| C4 | Schanuel's conjecture | **does not follow** | no | no completed reduction | entire chain |

For `n>=3`, even full rank-two RAI2 would leave general toric varieties and
higher-dimensional character configurations.  No pairwise or anchored
reduction of those cases is proved in these notes.

## 5. Circular or invalid shortcuts

The audit rejects the following substitutions.

* **Isolation implies algebraic direction.**  Isolation is local analytic
  information.  The missing arithmetic envelope cannot be inferred from it.
* **Ax equality implies algebraic direction.**  The equality relevant to
  (2.2) is obtained only after the unproved fixed-envelope compression.
* **At most one algebraic character means one algebraic character.**  This
  reverses the content of Note 1611.
* **Normalize one exponential coordinate to an algebraic anchor.**  This is
  valid only after existence of a nonzero algebraic character, which is G6.
* **Anchored independence is RAI2.**  It covers only the locus on which one
  exponential coordinate is algebraic.
* **RAI2 proves Schanuel.**  No reduction of arbitrary arity and toric
  dimension to RAI2 has been established.
* **Every raw residual is large, hence the selected sum is large.**  Signed
  cancellation is exactly the residual-selection problem.
* **Divide the symbolic gcd and evaluate.**  Only primitive/projective
  determinantal content known symbolically to divide the family may be
  removed.  Dividing an arbitrary factor introduces a new lower-bound
  problem at `theta` and is circular.
* **A local DVR inverse is a short global certificate.**  Note 1720 gives a
  degree-`D-1` obstruction even when the local residue tower is trivial.
* **Two residuals imply a short Bezout identity.**  The example in Section 3
  disproves this generically.
* **Finite small boxes establish the asymptotic law.**  Note 1723 is finite
  evidence only and has no uniform constants.
* **An `O_S(T log T)` cost is harmless.**  Its leading constant can grow
  faster than the zero-removal coefficient; the required uniformity must be
  displayed before choosing `S`.
* **The remaining theorem is merely computational algebra.**  If its proof
  assumes a lower bound for arbitrary polynomial values at `b^alpha`, or
  assumes the desired algebraic independence, it has imported the target
  conclusion and is circular.

## 6. Exact scope of the companion checker

`tools/check-ax-schanuel-main-chain-ledger.py` is a finite logical and
numerical audit.  It checks the dependency graph, confirms that turning on
the hypothetical two-residual node reaches the anchored conclusion but not
full RAI2 or a general minimal counterexample, and tests one explicit
delta--`S` leading-coefficient comparison.  It also exhibits why an
uncontrolled `S`-dependent leading constant defeats that comparison.

The checker proves no uniform height theorem, no transcendence statement,
and no case of Schanuel's conjecture.
