# The Hermite dilation preserves the genuine cross-depth shell

**Update after the first extrapolation page.**  The three-interval character
in Section 5 is exact for the audited pages `s<=4`, but it is not an all-page
formula.  At `s=5` the old genuine shell has dimension `20`, not `4s-2=18`,
and acquires two further weights `7,8`.  The dilation-invariance phenomenon
survives.  Note 1111 replaces the three intervals by an explicit multi-rim
cascade and records the two-prime `s=5` audit.  The target theorem in Section
6 below must therefore be read as a disproved conjecture, not as the current
proof target.

There is also a coordinate qualification.  The raw-`t` and Newton-`T`
matrices have matching complete-fibre support, but the source shift changes
from `t^u` to `T^u`; this is not a row-only Stirling transformation at the
finite source wall.  For example at `s=5` the raw and Newton old ranks are
`528` and `542`.  Thus this note proves the reported dilation statements for
the raw shell.  Note 1111 separately constructs the same rim-label cascade
inside the genuine Newton intersection and isolates the still-needed
source-jet transport before the two shells may be identified as modules.

## 1. Purpose

Note 1109 produced the honest Hermite-dilation identity

\[
 D_\lambda P=P\mathcal C^{\mathrm{hon}}_\lambda+R_\lambda
\]

and left a boundary question: does the virtual-\(v\) residue land in the old
row space, perhaps after adjoining the new triangle?  Note 1071 independently
isolated a \(4s-2\)-dimensional genuine cross-depth obstruction.  This note
puts those two statements in the same source coordinates.

The answer is more precise than either an unqualified yes or no:

* the whole intermediate Ferrers band is **not** preserved by honest
  dilation, even after adjoining the current \(q=J\) strip;
* the \(4s-2\)-dimensional genuine obstruction shell **is** preserved in all
  computations for \(s\leq4\);
* its infinitesimal dilation weights have a simple three-interval formula.

Thus the virtual-\(v\) boundary residue is real, but its observed component in
the genuine 1071 obstruction quotient is zero.

## 2. Spaces and the coordinate bridge

Retain the notation

\[
 D=2s+1,\qquad B=s^2+3s+1,\qquad J=B+s,
 \qquad d_0=2s^2+10s+2.
\]

Let \(L_s^0\) be the low-row matrix with \(0\leq q<J\), let \(L_s\) also
include the current rows \((J,d)\), \(2\leq d\leq D\), and let \(E_s\) be the
intermediate Ferrers matrix of 1071.  On the source-row side put

\[
 A_s^0=\operatorname{row}(L_s^0)+\operatorname{row}(E_s),
 \qquad
 A_s^+=\operatorname{row}(L_s)+\operatorname{row}(E_s).
\]

The dual genuine obstruction shell is

\[
 \mathcal O_s
 =\operatorname{row}(E_s)\cap\operatorname{row}(L_s).
\]

The old-current audit of 1071 gives, for \(s\leq4\),

\[
 \mathcal O_s
 =\operatorname{row}(E_s)\cap\operatorname{row}(L_s^0),
 \qquad \dim\mathcal O_s=4s-2.
\]

1071 stores radial coefficients in Newton \(T\)-coordinates, whereas 1109's
dilation formula is most transparent in raw exponential \(t\)-coordinates.
The signed-Stirling change is unitriangular in the radial label, but the source
shift simultaneously changes from \(t^u\) to \(T^u\).  At a finite source
wall this adds a weighted Pascal jet and is not a row-only basis change.
Consequently the checker in this note works in the raw \(t\)-model; its shell
must not be identified with the genuine 1071 Newton shell without an explicit
intertwining source-jet transport.  Note 1111 audits the analogous explicit
cascade directly in both coordinate systems.

## 3. A complement-free residual rank

For an honest source row \(x=H_{q,d}\), 1109 says

\[
 R_\lambda(x)=\lambda^{d-q}x-x\mathcal C_\lambda^{\mathrm{hon}}.
\]

If a row space \(A\) contains \(x\), then in the quotient by \(A\),

\[
 [R_\lambda(x)]=-[x\mathcal C_\lambda^{\mathrm{hon}}].
\]

Hence for any subspace \(X\subseteq A\) the canonical residual rank is

\[
 \rho_A(X;\lambda)
 =\operatorname{rank}\binom{A}{X\mathcal C_\lambda^{\mathrm{hon}}}
  -\operatorname{rank}(A).
\]

This definition does not choose a complement of \(A\).  In particular, the
projection to the genuine dual obstruction is tested by

\[
 \rho_{A_s^0}(\mathcal O_s;\lambda).
\]

For the finite audit take \(\lambda=2\).  Then

\[
 C_{jv}(2)=[z^j](2z+z^2)^v
 =\binom v{j-v}2^{2v-j},\qquad v\leq j\leq2v,
\]

with the block factor \(2^{a-u}\).

## 4. Computed rank ledger

The following table was reproduced modulo both \(1000003\) and \(1000033\).
Here `band defect` is
\(\rho_{A_s^0}(A_s^0;2)\), while `shell defect` is the stronger intrinsic
quantity

\[
 \operatorname{rank}\binom{\mathcal O_s}
 {\mathcal O_s\mathcal C_2^{\mathrm{hon}}}
 -\dim\mathcal O_s.
\]

| \(s\) | source dim. | \(\dim A_s^0\) | \(\dim\mathcal O_s\) | band defect mod \(A_s^0\) | band defect mod \(A_s^+\) | shell defect |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 40 | 34 | 2 | 2 | 2 | 0 |
| 2 | 220 | 159 | 6 | 18 | 18 | 0 |
| 3 | 760 | 462 | 10 | 94 | 94 | 0 |
| 4 | 2030 | 1054 | 14 | 300 | 300 | 0 |

Additional separation checks give

\[
 \operatorname{row}(L_s^0)\mathcal C_2^{\mathrm{hon}}
 \subseteq\operatorname{row}(L_s^0),
\]

and the current rows create no defect modulo \(A_s^+\).  All nonzero band
defect comes from \(E_s\).  Adjoining only the current \(q=J\) strip does not
reduce it: the two defect columns in the table are identical.

Therefore the strong statement

\[
 R_2(A_s^0)\subseteq A_s^+
\]

is false for every tested \(s\).  This prevents us from calling the whole
old-plus-current space dilation stable.  But the result relevant to the
genuine obstruction is stronger in the other direction:

\[
 \boxed{\mathcal O_s\mathcal C_2^{\mathrm{hon}}
 \subseteq\mathcal O_s\quad(s\leq4).}
\]

Thus the observed boundary escape lies entirely outside the genuine dual
obstruction shell.

## 5. Infinitesimal generator and the closed weight pattern

Let

\[
 G=\left.\frac{d}{d\log\lambda}
 \mathcal C_\lambda^{\mathrm{hon}}\right|_{\lambda=1}.
\]

On a fixed \((u,a,r)\)-block its entries are

\[
 G_{vv}=a+v-u,
\]

and, for \(j>v>0\),

\[
 G_{jv}=\frac{v(-1)^{j-v+1}}{(j-v)(j-v+1)},
 \qquad G_{j0}=0.
\]

Both primes give

\[
 \boxed{\mathcal O_sG\subseteq\mathcal O_s\quad(s\leq4).}
\]

The weights of \(G|_{\mathcal O_s}\), with multiplicity, are:

| \(s\) | weight multiplicities |
|---:|:---|
| 1 | \(2,3\) |
| 2 | \(2,3,3,4,4,5\) |
| 3 | \(2,3,4,4,5,5,5,6,6,7\) |
| 4 | \(2,3,4,5,5,6,6,6,7,7,7,8,8,9\) |

For \(s\geq2\), these data have the closed form

\[
 \boxed{
 \mathcal O_s\ \sim\ 
 \bigoplus_{k=2}^{2s+1}\mathbf Q(k)
 \oplus\bigoplus_{k=s+1}^{2s}\mathbf Q(k)
 \oplus\bigoplus_{k=s+2}^{2s-1}\mathbf Q(k),
 }
\]

where \(\mathbf Q(k)\) denotes a one-dimensional dilation-weight \(k\)
space and the last interval is empty for \(s=2\).  The three interval lengths
are

\[
 2s,\qquad s,\qquad s-2,
\]

whose sum is exactly \(4s-2\).  For \(s=1\), the shell is
\(\mathbf Q(2)\oplus\mathbf Q(3)\).

This is the first structural explanation in this route for the persistent
number \(4s-2\): it is not merely an accidental rank deficit, but appears as
the dimension of three nested dilation-weight intervals.

## 6. The all-\(s\) theorem now worth proving

The honest matrices form the truncated substitution representation

\[
 f(z)\longmapsto f((1+z)^\lambda-1)
\]

together with the character \(\lambda^{a-u}\).  Thus
\(\mathcal C_\lambda\mathcal C_\mu=\mathcal C_{\lambda\mu}\) on every honest
truncated block.  Over characteristic zero, a subspace stable under the
semisimple generator \(G\) is stable under the full multiplicative action.

The numerical evidence therefore points to the following precise target.

**Dilation-shell theorem (target).** For every \(s\), the dual genuine
cross-depth shell \(\mathcal O_s\) is a rational \(\mathbf G_m\)-submodule of
the honest source module.  For \(s\geq2\), its character is

\[
 \chi_{\mathcal O_s}(x)
 =\sum_{k=2}^{2s+1}x^k
  +\sum_{k=s+1}^{2s}x^k
  +\sum_{k=s+2}^{2s-1}x^k.
\]

A proof should construct three explicit families of common rows with exactly
those weight intervals.  Because \(\mathcal O_s\) is an intersection, it is
enough to show each family simultaneously belongs to the low and intermediate
row spaces, then prove independence by their distinct leading Laurent terms.

## 7. What this does and does not close

This audit closes the finite-dimensional compatibility question at the genuine
obstruction level for \(s\leq4\): the Hermite dilation residue has zero
projection there, and the shell itself carries an unexpectedly rigid dilation
representation.

It does **not** prove that the entire virtual-\(v\) residue lies in
old-plus-triangle.  In fact, if the triangle is represented only by 1071's
current \(q=J\) strip, the nonzero defects \(2,18,94,300\) disprove that
stronger containment in the tested range.  Those escaping directions must be
handled by a larger triangular correction or shown to be irrelevant after the
kernel/image passage.  Nor do two modular audits constitute an all-\(s\)
characteristic-zero proof of the displayed shell theorem.

The next non-computational step is therefore sharply localized: construct the
three weight families in \(\mathcal O_s\) and prove their low/intermediate
double realization.  That would upgrade the zero genuine residual from a
finite audit to an exact all-\(s\) lemma.

## 8. Reproduction

Run

```text
python tools/check-dilation-against-cross-depth-obstruction.py 1 2 3 4
```

The script audits both primes by default and reports the full band defects,
the intrinsic shell defect, the infinitesimal shell defect, and the generator
weight multiplicities.
