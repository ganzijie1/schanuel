# Classical polylogarithms do not supply a rank-two weight chain

## The exact mixed-Tate ranks over \(\mathbb Z[1/6]\)

Put

\[
R=\mathbb Z[1/6].
\]

For the mixed-Tate category over (R), the standard Ext--K-theory
identification is

\[
\operatorname{Ext}^1_{\mathrm{MT}(R)}
 (\mathbb Q(0),\mathbb Q(n))
 \cong K_{2n-1}(R)^{(n)}_{\mathbb Q}.
\]

Weight one is exceptional.  Dirichlet's (S)-unit theorem gives

\[
K_1(R)_{\mathbb Q}=R^\times\otimes\mathbb Q
=\mathbb Q[2]\oplus\mathbb Q[3],
\]

so its rank is two.  Its real regulator is exactly the two-coordinate
source of \(\log 2\) and \(\log 3\).

For (n\geq2), Quillen localization at 2 and 3 shows that

\[
K_{2n-1}(\mathbb Z)_{\mathbb Q}
 \xrightarrow{\sim}K_{2n-1}(R)_{\mathbb Q}.
\]

Indeed, all positive-degree K-groups of the finite residue fields which
occur in the localization sequence are finite; they disappear after
tensoring with \(\mathbb Q\).  Borel's rank theorem for \(\mathbb Q\) then
gives

\[
\dim_{\mathbb Q}\operatorname{Ext}^1
 (\mathbb Q(0),\mathbb Q(n))
=
\begin{cases}
2,&n=1,\\
1,&n\geq3\text{ odd},\\
0,&n\geq2\text{ even}.
\end{cases}
\]

Thus the rank profile begins

\[
2,0,1,0,1,0,\ldots.
\]

This calculation is checked in `check-mixed-tate-rank-profile.py`.

## What the syntomic formulas do provide

Yamashita gives an explicit realization map

\[
r_n:K_{2n-1}(R)_{\mathbb Q}
\longrightarrow H^1_{\mathrm{syn}}(K,K(n)).
\]

In weight one,

\[
r_1(z)=-(1-p^{-1})\log_p z.
\]

For a cyclotomic polylogarithm class of weight \(n\geq2\), his
normalization gives

\[
r_n([\mathrm{Pol}_{n,\zeta}])
=-N^{n-1}(1-p^{-n})\operatorname{Li}_n^a(\zeta).
\]

Huber--Wildeshaus supply the corresponding motivic construction and its
Deligne and ell-adic regulator compatibility.  Hence classical
polylogarithms really do furnish exact cross-realization formulas and
Frobenius factors; this is substantially stronger than a merely formal
analogy with the ERH determinant method.

## Why the direct ERH transfer stops

The theta chain in the recent ERH argument retains enough rank at every
successive stage to form nontrivial integral determinants, compare their
finite and archimedean norms, and cancel the main terms.  A chain made only
from the one-extension spaces above cannot do this over \(R\): every even
weight vanishes rationally, while every odd weight above one has rank only
one.  The two independent Kummer directions exist together only in weight
one.

**BARRIER.**  Classical cyclotomic polylogarithm Ext-one classes over
\(\mathbb Z[1/6]\) cannot supply a consecutive rank-two weight-changing
determinant chain.  Their precise syntomic regulator formulas do not cure
the rank collapse.

This does **not** exclude polylogarithms from the project.  It excludes the
naive design in which independent Ext-one classes at successive weights
play the role of the ERH theta lifts.

## The surviving construction target

The next candidate must preserve the two ordered Kummer directions inside
a larger object.  There are three materially different possibilities:

1. an iterated, non-semisimple extension whose length-two coordinate is a
   genuine ordered word in \([2]\) and \([3]\), rather than a new
   Ext-one class in weight two;
2. a cyclotomic enlargement with character components and an integral
   descent map that retains both directions after projection to
   \(\mathbb Q\);
3. an elliptic/Eisenstein polylogarithm whose rank-two variation and
   Frobenius equation couple the two unit classes before specialization.

The first is algebraically closest to the missing statement, but Note 328
already rules out its homogeneous version: for the complete step-two
Heisenberg branch packet, every full determinant is a pure Tate power times
an integer label determinant, with normalized residual one.  Thus an
ordered word is necessary for retaining the product but is not sufficient
for an arithmetic gain.

The nearest live candidate is consequently an iterated extension coupled
to an operator outside its deck-translation group, such as Frobenius or an
Eisenstein/Hecke correspondence.  It must make the first-order Kummer
boundary nonzero on a *filtered, non-square* arithmetic determinant.  That
is precisely the coideal-stability target of Note 357, now placed in the
only mixed-Tate layer not ruled out either by Borel's ranks or by the exact
Heisenberg determinant calculation.
