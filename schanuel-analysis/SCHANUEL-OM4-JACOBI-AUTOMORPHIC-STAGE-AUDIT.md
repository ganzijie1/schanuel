# OM-4 repaired branch: Jacobi and automorphic theta stage audit

## 0. Status and scope

This note tests one precise question.  Starting from the polarized envelope
\(P_{t,q}\) of the exponential one-motive, can one construct a genuinely typed
automorphic theta-lift stage which preserves the first-column labels
\(a_i=e^{t_i}\) and produces the finite-place jet gain required by OM-4?

The answer has two parts.

* **YES (ambient stage).**  After forgetting the unit bicharacter, the positive
  definite rational quadratic datum \(B\) gives a standard global theta lift
  from an orthogonal group to \(\operatorname{Mp}_2\).  Its Jacobi extension is
  a genuine automorphic theta function, and the numbers \(t_i\) can be inserted
  as an archimedean Jacobi evaluation.
* **NO (repaired OM-4 stage from the present data).**  This stage factors
  through \((B,c)\mapsto B\), where \(c(e_i,e_1)=a_i\).  Hence all finite local
  Weil data are independent of the first-column labels.  It therefore fails
  TMA-3 (label preservation) and TMA-5 (positive finite-divisor jet gain).

This is a no-go theorem for the specified, label-blind construction class.  It
is not a proof that every conceivable future automorphic realization must fail,
and it is not a proof of Schanuel's conjecture.

All status labels below are one of `CONSTRUCTED`, `CONDITIONAL`, or `OPEN`.

## 1. Input and the datum that must not be lost

Let

\[
  M_t=[\mathbf Z\longrightarrow \mathbf G_m^s],\qquad
  1\longmapsto(a_1,\ldots,a_s),\qquad a_i=e^{t_i}.
\]

The repaired polarized envelope described in the preceding audit has lattices
\(X=Y=\mathbf Z^s\), a positive definite integral symmetric form \(B\), and a
symmetric unit bicharacter \(c\), with pairing

\[
  \langle x,y\rangle=q^{B(x,y)}c(x,y),
  \qquad c(e_i,e_1)=a_i.
\]

Thus the original exponential point is not encoded by \(B\).  It is encoded by
the distinguished first column of \(c\).  Any claimed OM-4 stage must therefore
carry at least the marked datum

\[
  (B,c,e_1),\qquad (c(e_1,e_1),\ldots,c(e_s,e_1))=(a_1,\ldots,a_s).
\]

The forgetful map

\[
  \mathrm{For}:(B,c,e_1)\longmapsto B
\]

is the decisive information-loss map in this audit.

## 2. Four different meanings of theta

| object | input | output | role here |
|---|---|---|---|
| Riemann/Mumford theta | polarized (semi-)abelian degeneration plus line bundle | section of an ample line bundle | geometric section; not itself an automorphic lift |
| Jacobi theta | Schwartz vector and Schrödinger-Weil representation of a Jacobi group | automorphic function with elliptic variable | can retain \(t_i\) under archimedean evaluation |
| global automorphic theta lift | automorphic form on one member of a reductive dual pair | automorphic form on the other member | a genuinely typed lift stage |
| Fourier-Jacobi coefficient | pre-existing automorphic form on a larger group, a unipotent character, and a theta kernel | period/coefficient on a smaller group | extraction operation, not supplied by \(P_{t,q}\) alone |

The shared word "theta" does not provide a map between these four objects.
Every transition must specify source, target, global field, representation,
kernel, convergence, and nonvanishing.

## 3. A maximal one-stage construction

### 3.1 Rational quadratic space

Choose an even positive definite integral representative for \(B\) (or replace
\(B\) by \(2B\) for this ambient construction), and put

\[
  V_B=(\mathbf Q^s,Q_B),\qquad Q_B(x)=\tfrac12 B(x,x).
\]

Fix a nontrivial additive character
\(\psi:\mathbf A_\mathbf Q/\mathbf Q\to\mathbf C^\times\).  The reductive dual
pair

\[
  O(V_B)\times\operatorname{Mp}_2
\]

acts through the global Weil representation \(\omega_{\psi,B}\) on
\(\mathcal S(V_B(\mathbf A))\).  This statement uses only \(B\), not \(c\).

### 3.2 Typed lift

For \(\phi\in\mathcal S(V_B(\mathbf A))\), define the theta kernel

\[
  \Theta_{B,\phi}(g,h)
   =\sum_{x\in V_B(\mathbf Q)}
      (\omega_{\psi,B}(g,h)\phi)(x).
\]

For an automorphic form \(f\) on \(O(V_B)(\mathbf A)\), define

\[
  \mathcal L_{B,\phi}(f)(g)
   =\int_{O(V_B)(\mathbf Q)\backslash O(V_B)(\mathbf A)}
      \Theta_{B,\phi}(g,h)f(h)\,dh.
\]

This has an explicit type:

\[
 \mathcal L_{B,\phi}:\mathcal A(O(V_B))
 \longrightarrow \mathcal A_{\mathrm{gen}}(\operatorname{Mp}_2).
\]

Because \(V_B\) is positive definite, the orthogonal quotient is compact and
the integral is in the elementary convergent range.  With a standard Gaussian
at infinity and suitable lattice Schwartz functions at finite places, the lift
of the constant function is the familiar nonzero positive-definite theta
series.  This gives one actual automorphic theta-lift stage.

**Status: `CONSTRUCTED` (after the auxiliary choice of rational \(B,\psi,\phi\)).**

### 3.3 Jacobi extension and archimedean insertion of the labels

Let \(H(V_B)\) be the Heisenberg group and

\[
  J_B=\operatorname{Mp}_2\ltimes H(V_B)
\]

the corresponding Jacobi group.  The Schrödinger-Weil representation gives

\[
  \Theta^J_{B,\phi}(g,\xi)
   =\sum_{x\in V_B(\mathbf Q)}
      (\omega_{\psi,B}(g,\xi)\phi)(x),
\]

an automorphic Jacobi theta function with the usual metaplectic multiplier.
Fix \(\tau\in\mathfrak H\) and write

\[
  z_i=\frac{t_i}{2\pi i}=\lambda_i\tau+\mu_i,
  \qquad \lambda_i,\mu_i\in\mathbf R.
\]

The archimedean Heisenberg translate \(\xi_\infty=(\lambda,\mu)\), with trivial
finite component, evaluates the Jacobi theta function at \(z=(z_i)\), and

\[
  e^{2\pi i z_i}=e^{t_i}=a_i.
\]

Consequently there is a well-typed analytic composite

\[
  \mathcal A(O(V_B))
  \xrightarrow{\ \mathcal L^J_{B,\phi}\ }
  \mathcal A(J_B)
  \xrightarrow{\ \operatorname{Ev}_{t,\tau}\ }
  \{“values/functions after archimedean evaluation”\}.
\]

This is the strongest honest one-stage construction available from the current
data.  The quotation marks in the last target emphasize that evaluation is not
an automorphic representation or a finite arithmetic model.

**Status: `CONSTRUCTED` as an analytic evaluation, not as label-preserving OM-4.**

## 4. Finite-place blindness lemma

### Lemma

Fix \(B\), \(\psi\), and the finite Schwartz vector
\(\phi_f=\otimes_p\phi_p\).  Let \(c\) vary through unit bicharacters with the
same \(B\).  Every finite local object functorially constructed from

\[
  (V_B\otimes\mathbf Q_p,\omega_{\psi_p,B},\phi_p)_{p<\infty}
\]

is constant as a function of \(c\), and hence constant as a function of the
first-column labels \(a_i=c(e_i,e_1)\).

### Proof

The local quadratic space, local Weil representation, and chosen local
Schwartz vector are all defined after applying \(\mathrm{For}:(B,c,e_1)\mapsto
B\).  None has an input slot for \(c\).  Two envelopes \((B,c,e_1)\) and
\((B,c',e_1)\) therefore give identical finite local inputs.  Functoriality
forces identical outputs.  This includes local conductors, fixed-vector
spaces, Hecke actions, and any jet or valuation defined solely from these
finite local objects.  \(\square\)

### Consequence

The map \(\mathcal L_{B,\phi}\) satisfies the ambient type requirement but not
the repaired stage requirements:

* **TMA-3 fails:** the marked first column is absent from the automorphic source,
  kernel, and finite local target.
* **TMA-5 fails:** no strictly positive finite-divisor gain depending on the
  \(a_i\) can follow from data that are constant when the \(a_i\) vary.

The archimedean evaluation \(\operatorname{Ev}_{t,\tau}\) does not repair this
failure.  It is applied after the global theta kernel has been built, and its
finite component is trivial.

## 5. Why an adelic Heisenberg translate is not presently available

One might try to put the \(a_i\) into finite Heisenberg components.  Standard
global theta correspondence, however, is formulated over a global field and
uses its locally compact adele ring, a global additive character, and Poisson
summation.  In the Schanuel setting the natural coefficient field

\[
  K_t=\mathbf Q(a_1,\ldots,a_s)

\]

is a finitely generated field whose transcendence degree is part of the
problem.  It is not generally a number field.  Codimension-one valuations on
an arithmetic model of \(K_t\) do not by themselves supply the number-field
adelic Weil representation used above.

Assuming in advance that all \(a_i\) belong to a fixed number field changes the
problem and cannot prove the general conjecture.  Even in that special case,
putting \(a_i\) into a finite Heisenberg translate would at most change level or
conductor.  A separate local integral theorem would still be needed to prove
that the Common-Roy determinant acquires a positive, stagewise jet increment.

**Status: `OPEN` for a new \(c\)-sensitive arithmetic realization.**

## 6. Fourier-Jacobi coefficients do not fill the gap

A schematic Fourier-Jacobi coefficient has the form

\[
 \operatorname{FJ}_{\beta,\phi}(F)(g)
 =\int_{N(F)\backslash N(\mathbf A_F)}
   F(ng)\,\overline{\psi_\beta(n)}\,
   \Theta_\phi(n,g)\,dn.
\]

Its input includes:

1. a global field \(F\);
2. a pre-existing automorphic form \(F\) on a larger reductive group;
3. a rational Fourier index or character \(\beta\);
4. a Weil representation and Schwartz vector;
5. convergence and nonvanishing hypotheses.

The polarized envelope supplies a geometric theta section and the data
\((B,c,e_1)\).  It does not supply the larger automorphic representation or a
rational Fourier index encoding the arbitrary units \(a_i\).  A
Fourier-Jacobi coefficient is an extraction/period from existing automorphic
data, not a machine that automatically creates those data from a Riemann theta
section.

Known nonvanishing statements for Fourier-Jacobi models do not alter the input
type: they begin with an automorphic representation and suitable local/global
hypotheses.  Nor do they assert the finite-divisor jet inequality required by
TMA-5.

**Status: `OPEN`; no typed input from \(P_{t,q}\) to the required coefficient.**

## 7. Classical Fourier-Jacobi expansion is only analytic retention

Expanding a degenerating Riemann theta function in the degeneration parameter
can retain the elliptic variables \(z_i\), and hence the \(a_i\), in its
coefficients.  This is useful geometric information.  It does not imply:

* that the coefficients are automorphic forms in a fixed global automorphic
  representation;
* that every stage is nonzero after specialization;
* that a finite valuation increases by a prescribed positive amount;
* that the gain survives the normalization and cost terms of TMA-6;
* that a seesaw identity returns the gain to the Common-Roy determinant.

Leading powers of the degeneration parameter may also absorb vanishing.  Thus
analytic label retention is strictly weaker than arithmetic jet amplification.

## 8. Exact one-stage verdict

The following diagram records both the construction and the obstruction:

\[
\begin{array}{ccc}
(P_{t,q};B,c,e_1) & \xrightarrow{\mathrm{For}} & B\\
\downarrow\,? && \downarrow\,\mathrm{Weil}\\
\text{finite, label-sensitive automorphic datum}
& \dashrightarrow &
\mathcal L^J_{B,\phi}(1)\in\mathcal A(J_B)\\
&&\downarrow\operatorname{Ev}_{t,\tau}\\
&&\text{archimedean value retaining }a_i.
\end{array}
\]

The right-hand column is constructed.  The left vertical arrow is the first
missing arrow.  Because the right-hand column factors through \(B\), it cannot
serve as that arrow.

Therefore:

* **Ambient genuine theta-lift stage:** `CONSTRUCTED`.
* **Archimedean Jacobi insertion of \(t_i\):** `CONSTRUCTED`.
* **Preservation of the first-column labels in finite automorphic data:** `OPEN`.
* **Positive finite-divisor jet gain:** `OPEN`.
* **Repaired OM-4 stage satisfying TMA-3 and TMA-5:** **not constructed**.

The strict no-go statement is:

> Any proposed OM-4 stage whose finite automorphic datum factors through
> \((B,c,e_1)\mapsto B\) is blind to the first-column labels and cannot, without
> an additional \(c\)-sensitive input, prove a positive label-dependent
> finite-divisor jet gain.

This leaves open constructions that introduce genuinely new, explicitly
\(c\)-sensitive arithmetic data.  Such a construction must explain its global
field, finite local realizations, product formula, and connection to the target
determinant without assuming the desired transcendence statement.

## 9. What a successful repair must add

A future repair must provide all of the following.

1. A functorial map from the marked bicharacter \((c,e_1)\) to finite local
   Schwartz data or to an automorphic representation.
2. A global field or an explicitly proved replacement for adelic Poisson
   summation and the product formula.
3. A stage map with named source and target representations.
4. A nonvanishing theorem for the particular vector produced by the envelope.
5. A local integral or Fourier-coefficient theorem giving a positive jet gain.
6. A cost estimate showing that the gain survives level, conductor, dimension,
   and height losses.
7. A seesaw or comparison map returning the amplified quantity to the active
   Common-Roy consumer.

Until items 1 and 5 exist, adding more theta stages only repeats a label-blind
operation and does not accumulate the required multiplicity.

## 10. Primary references and their exact use

1. Kajiwara, Kato, Nakayama, **Logarithmic abelian varieties**:
   [journal PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/CAD4D6F80461589782C345C548CA2695/S002776300000951Xa.pdf/logarithmic-abelian-varieties.pdf).
   Used for log one-motives, duality, polarization, and the positive-definite
   pairing underlying the envelope.  It does not construct an automorphic
   theta lift.
2. Alexeev and Nakamura, **On Mumford's construction of degenerating abelian
   varieties**: [arXiv](https://arxiv.org/abs/alg-geom/9608014).
   Used only for geometric degeneration and theta divisors.
3. Yang, **Theta Series Associated with the Weil-Schrodinger
   Representation**: [arXiv](https://arxiv.org/abs/0709.0071).
   Used for the Jacobi group, Schrödinger-Weil representation, and construction
   of Jacobi theta series.
4. Kudla, **Notes on the local theta correspondence**:
   [author PDF](https://www.math.toronto.edu/~skudla/castle.pdf).
   Used for Heisenberg, metaplectic, Weil representation, and reductive dual
   pair typing.
5. Gan, Qiu, and Takeda, **The regularized Siegel-Weil formula (the second term
   identity) and the Rallis inner product formula**:
   [arXiv](https://arxiv.org/abs/1207.4709).
   Used as the benchmark showing that global nonvanishing/norm identities need
   precise automorphic hypotheses; no such identity is inferred here.
6. Gan and Ichino, **The Gross-Prasad conjecture and local theta
   correspondence**: [arXiv](https://arxiv.org/abs/1409.6824).
   Used to distinguish Fourier-Jacobi models from a geometric Riemann theta
   section.
7. Wilms, **Degeneration of Riemann theta functions and of the
   Zhang-Kawazumi invariant**: [arXiv](https://arxiv.org/abs/2101.04024).
   Used only for archimedean degeneration behavior, not for finite-place gain.

## 11. Audit conclusion

The Jacobi/Heisenberg-Weil route does remove one earlier ambiguity: there is a
real, globally typed automorphic theta-lift stage associated with the rational
positive-definite form \(B\).  It also makes precise how the logarithms can be
seen in an archimedean Jacobi variable.

It simultaneously exposes the decisive obstruction.  The global lift sees
\(B\), while the exponential one-motive labels live in \(c(e_i,e_1)\).  The
finite local theta data are therefore unchanged when those labels vary.  This
is enough to rule out the whole label-blind branch as a source of TMA-3 and
TMA-5.  The next research target is not another formal theta iteration; it is a
non-circular, \(c\)-sensitive finite arithmetic realization with a proved local
jet theorem.
