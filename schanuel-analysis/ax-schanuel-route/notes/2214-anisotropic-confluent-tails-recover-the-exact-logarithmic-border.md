# Note 2214. Anisotropic confluent tails recover the exact logarithmic border

## 1. Confluent Cayley-tail asymptotics

For (|x|<1), put

\[
 T_N(x)=2\sum_{n\ge N}\frac{x^{2n+1}}{2n+1}.
\]

On a Jordan block (X=xI+U), the (U^h)-coefficient is
(T_N^{(h)}(x)/h!).  Uniformly on compact subsets of (0<|x|<1),

\[
 \boxed{
 \frac{T_N^{(h)}(x)}{h!}\sim
 \begin{cases}
 \displaystyle\frac{x^{2N+1}}{N(1-x^2)},&h=0,\\[6pt]
 \displaystyle\frac{2^h}{h!(1-x^2)}
 N^{h-1}x^{2N+1-h},&h\ge1.
 \end{cases}}                                      \tag{1.1}

Indeed, after (h) differentiations the first summand has the displayed
power of (N), and the ratio of successive summands tends to (x^2).

## 2. Independent cutoffs for the confluent borders

The (r+1) confluent border coordinates need not use the same truncation
order.  Choose

\[
 N_a=\lfloor\lambda_aN\rfloor,
 \qquad0\le a\le r,                                 \tag{2.1}

with positive rational slopes (lambda_a).  For any fixed finite set
of tail monomials, the slopes may be chosen so that the exponential
weights

\[
 w(\alpha)=2\sum_a\alpha_a\lambda_a
 \log\frac1{|x_a|}                                  \tag{2.2}

are all distinct.  This excludes only finitely many rational
hyperplanes.

Let (P) be a nonzero polynomial in the confluent tail coordinates.
Order its monomials by (2.2).  The unique least-weight monomial dominates
all others exponentially.  Its polynomial power of (N), supplied by
(1.1), has a nonzero leading coefficient.  Therefore

\[
 \boxed{
 P\left(\frac{T_{N_a}^{(h_a)}(x_a)}{h_a!}\right)
 \ne0\quad\text{for all sufficiently large }N.}    \tag{2.3}

This remains true for complex (x_a): phases cannot cancel a term that
is unique in modulus.

## 3. Infinite algebraic truncations imply the exact border identity

On a finite polynomial--exponential block, the unit shift satisfies

\[
 E=e^D,
 \qquad D=\log E.                                   \tag{3.1}

The logarithm is exact on the finite Jordan block.  Its Cayley expansion
is

\[
 D=2\sum_{n\ge0}\frac{X^{2n+1}}{2n+1}.             \tag{3.2}

Replace each of the (r+1) confluent components in a bordered determinant
or Pluecker coordinate by an independently truncated algebraic sum.  By
multilinearity, the result is a fixed polynomial in the tail coordinates
of Section 2.  If it vanishes for infinitely many (N), (2.3) forces
that polynomial to be identically zero.  In particular its constant term
vanishes; that constant term is exactly the same determinant or Pluecker
coordinate with every truncated border replaced by the exact operator
(D=\log E).

Thus:

> **Infinite-zero CRBC principle.** Exact zeros for infinitely many
> anisotropic algebraic Cayley truncations recover every required
> Pluecker identity for the exact logarithmic/derivative border.  No
> finite algebraic WPR transform is required.

This is compatible with Note 2140: no single finite packet equals the
derivative.  Equality is inferred only after an infinite family of exact
algebraic zeros has been obtained from the product formula.

## 4. Interface with the beta determinant

Notes 2212--2213 give a uniform strict bound for every relevant redundant
minor and make all transition heights subquadratic.  A necessary caution
is that Section 3 applies to one fixed polynomial in the tails.  If the
Hankel order grows with the cutoff, the global determinant itself changes
and cannot be inserted directly into (2.3).  Note 2215 first converts the
vanishing global Pluecker packet into the fixed local equations
(B_Nc=0), for a fixed Ferrers thickness and the fixed least-relation
vector (c).  Section 3 is then applied to those local equations.

The remaining geometric check is therefore precise:

1. choose a fixed nonzero cofactor chart in which the rank of the
   theta--beta matrix is constant;
2. verify that the recovered exact-border Pluecker identities keep the
   distinguished least-relation kernel line fixed;
3. apply Note 2180's homogeneous connection identity to propagate that
   line to an exceptional germ.

Tail rigidity alone does not supply this rank statement.  Note 2215
supplies it by vanishing all bordered Pluecker coordinates, avoiding a
moving choice of cofactor.

## 5. Verification

Run

```text
python tools/check-note2214-confluent-tail-rigidity.py
```

The checker verifies (1.1) numerically at increasing cutoffs, constructs
generic rational slopes for representative finite supports, and confirms
unique exponential dominance for complex tails.
