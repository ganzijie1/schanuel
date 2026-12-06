# Eisenstein-Iwasawa moments are levels, but not yet a theta chain

## What the multilevel idea has repaired

Note 376 proves an integral injection

\[
\operatorname{Sym}^2V\longrightarrow
\bigwedge\nolimits^2(V\otimes\mathbb Z^2)
\]

which sends the target \(2A^2-AB\) to a primitive exterior class.
Therefore the repeated logarithm direction can be detected by a
determinant once its two occurrences are carried by genuinely distinct
levels.

This resolves the algebraic multiplicity-zero problem. It does not by
itself construct the levels.

## The strongest available weight family

Kings constructs an integral Eisenstein-Iwasawa class

\[
\mathcal{EI}(t)
\]

in an Iwasawa-algebra sheaf. Its \(k\)-th moment is the \(p\)-adic etale
realization of the weight-\(k\) motivic Eisenstein class. The construction
has three features needed by the GRH template:

1. one integral source owns all weights;
2. divided powers and moment maps control integral normalization;
3. torsion specialization and isogeny maps are compatible.

Shah proves integral adelic distribution relations for these
polylogarithmic Eisenstein classes. Hence the finite-place side is not a
mere analogy: there is a genuine integral, weight-varying arithmetic
object.

However, moment maps

\[
\operatorname{mom}^k:\mathcal{EI}\longrightarrow\operatorname{Eis}^k
\]

are parallel projections from one Iwasawa class. They are not maps

\[
M_k\longrightarrow M_{k+1}
\]

between successive carriers. Divisibility of several moments of one class
does not automatically add; after saturation it can still be the same
finite index seen repeatedly. A GRH-style amplifier needs independent
successive quotients or an exact once-paid colength theorem.

## The complex ordered-period side

Brown's relative completion retains ordered iterated Eisenstein integrals
and proves a transference principle from double Eisenstein periods to
cuspidal periods. The symmetry of the transferred component depends on
the Clebsch--Gordan contraction index:

\[
\text{even index: alternating},\qquad
\text{odd index: symmetric}.
\]

At the exact bottom weight on \(X(2)\), the logarithmic differentials have
weight two and coefficient representation \(V_0\). The tensor
\(V_0\otimes V_0\) admits only the contraction index zero. Thus the
one-level cuspidal transfer is alternating and kills the symmetric target,
in agreement with Note 375. Also \(X(2)\) has genus zero, so its
weight-two cusp space is zero.

At higher weights, odd contraction indices can retain a symmetric pair.
This makes a multilevel lift conceptually viable, but only if the two
level labels of Note 376 are realized by actual higher-weight Eisenstein
classes before the Brown transfer. Identifying both labels back with the
same bottom class before taking the exterior determinant restores the
original zero.

## Why the Bernoulli cofactors are not yet stage gains

Note 374 finds the odd integer

\[
N_k=\left|\operatorname{num}
\frac{(2^k-1)B_k}{2k}\right|
\]

as the content of the Eisenstein boundary coordinate in an explicit
level-four theta quotient.

The obvious theta-ring weight transitions do not own this integer.
Multiplication by

\[
X=\theta_3(2\tau)^4
\quad\text{or}\quad
Y=\theta_2(2\tau)^4
\]

is a primitive coordinate inclusion on the polynomial monomial lattices.
All nonzero Smith factors are one. The odd \(N_k\) enters through the
position of the special Eisenstein vector \(G_k\) relative to the cusp
lattice, not through the standard map from weight \(k\) to weight \(k+2\).
The primitive-inclusion calculation is checked in
check-level4-theta-weight-transitions.py.

Therefore the product \(\prod_kN_k\) cannot yet be credited as the
determinant of a multilevel chain. Doing so would count unrelated cokernels
as if they were independent stages.

## Required two-realization theta tower

The exact missing object can now be stated.

For even weights \(k_0<\cdots<k_m\), construct:

\[
M_{k_0}\xrightarrow{K_1}M_{k_1}
\xrightarrow{K_2}\cdots\xrightarrow{K_m}M_{k_m}
\xrightarrow{B}P,
\]

with all of the following properties.

1. The bottom two labelled factors contain the primitive exterior class
   \(\Phi(2A^2-AB)\).
2. The etale realization is induced from the Eisenstein-Iwasawa class and
   its integral distribution relations.
3. The Betti--de Rham realization maps to Brown's ordered double
   Eisenstein period without applying the \(K_2\) exterior projection.
4. Each \(K_j\) contributes \(N_{k_j}\) on a distinct successive quotient
   after colength, denominator, and saturation losses.
5. An exact prefix intertwiner returns every level to the same terminal
   period lattice \(P\).
6. A Gram determinant proves survival of the target exterior class.
7. The archimedean norm and finite index use one normalization, so the
   Bernoulli factorial main terms cancel exactly.

**REDUCTION.** A tower satisfying these seven conditions converts the
GRH simulated-multiplicity mechanism into a determinant containing the
exact logarithm-product seed and the genuine odd Eisenstein cofactors.

**BARRIER.** Existing theorems separately supply the integral \(p\)-adic
weight family, ordered complex Eisenstein periods, and finite Bernoulli
cokernels. No cited theorem identifies them as the same chain of metrized
integral maps.

**LIVE TARGET.** Construct the first nontrivial two-weight square and
compute its Smith and Gram determinants. The minimal test should use
weights \(8\) and \(10\), where the first odd cofactors are \(17\) and
\(31\), and should retain the primitive class from Note 376.
