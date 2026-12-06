# Note 1704. The dimension-changing HCIZ border has no quadratic tube cost

## 1. Audit result

This note independently audits the HCIZ bordered-ratio step proposed after
Note 1701.  Let the row spectrum have distinct centres

\[
 z_1<\cdots<z_S,
 \qquad \boldsymbol\ell=(\ell_1,\ldots,\ell_S),
 \qquad N=\sum_n\ell_n,
\]

and let the raw Euler-jet determinant be

\[
 D_{\boldsymbol\ell}(\boldsymbol\beta)
 =\det\bigl(\beta_j^q e^{z_n\beta_j}\bigr)_
 {(n,q),j},\qquad 0\le q<\ell_n.                         \tag{1.1}
\]

Append the next jet at centre \(z_n\) and one new frequency \(e\).  The
exact dimension-changing formula is

\[
 \boxed{
 \frac{|D_{\boldsymbol\ell+\mathbf e_n}
              (\boldsymbol\beta\cup\{e\})|}
      {|D_{\boldsymbol\ell}(\boldsymbol\beta)|}
 =\frac{\ell_n!}{N!}
  \prod_{m\ne n}|z_n-z_m|^{\ell_m}
  \prod_{j=1}^N|e-\beta_j|
  \frac{H_{N+1}}{H_N}.}                                    \tag{1.2}
\]

Here \(H_d\) is the normalized Haar HCIZ integral, evaluated at the
corresponding repeated row spectrum and frequency spectrum.  In particular,
the HCIZ normalization contributes \(1/N!\), while the new *raw* Euler jet
contributes \(\ell_n!\).  Neither factor may be omitted.  For one completely
confluent row block, \(\ell_n=N\), these factorials cancel exactly.

There is a direct Haar-tube lower bound

\[
 \boxed{
 \frac{H_{N+1}}{H_N}
 \ge \delta^N\exp\{z_ne-L_N(\delta)\},
 \qquad
 L_N(\delta)\le
 C\sqrt N\,R_zR_\beta\sqrt\delta,}                         \tag{1.3}
\]

where

\[
 R_z=\max_i|t_i-z_n|,
 \qquad R_\beta=\max_j|\beta_j-e|.                          \tag{1.4}
\]

Thus polynomial spectral ranges permit \(\delta=T^{-A}\) with fixed \(A\),
and the tube costs only \(AN\log T\).  There is no hidden \(N^2\) Haar-volume
loss.  Under the fixed-centre and polynomial frequency-gap assumptions used
in Notes 1699--1702, every other factor in (1.2) also has logarithmic cost
\(O(N\log T)\).

## 2. Exact distinct-row border

For distinct rows \(t_1<\cdots<t_N\), put

\[
 E_N(\mathbf t,\boldsymbol\beta)
 =\det(e^{t_i\beta_j}),\qquad
 G_N=\prod_{p=1}^{N-1}p!.
\]

With normalized Haar probability measure, the HCIZ identity in the convention
of Note 1701 is

\[
 E_N=\frac{\Delta(\mathbf t)\Delta(\boldsymbol\beta)}{G_N}H_N.
                                                                    \tag{2.1}
\]

Append a row \(\tau\) and frequency \(e\), sorting both lists and taking
absolute values.  Since \(G_{N+1}/G_N=N!\), division of the two identities
gives

\[
 \frac{|E_{N+1}(\mathbf t\cup\{\tau\},
                        \boldsymbol\beta\cup\{e\})|}
      {|E_N(\mathbf t,\boldsymbol\beta)|}
 =\frac1{N!}
  \prod_{i=1}^N|\tau-t_i|
  \prod_{j=1}^N|e-\beta_j|
  \frac{H_{N+1}}{H_N}.                                     \tag{2.2}
\]

This locates all dimension-dependent constants before any collision is taken.

## 3. Complete confluence and the new jet factorial

Split the distinct rows into blocks

\[
 t_{n,q}(\varepsilon)=z_n+\varepsilon\xi_{n,q},
 \qquad 0\le q<\ell_n.
\]

Taylor expansion and the row Vandermonde limit give respectively

\[
 \frac{E_N}{
   \varepsilon^{\sum_n\binom{\ell_n}{2}}
   \prod_n\Delta(\boldsymbol\xi_n)}
 \longrightarrow
 \det\left(\frac{\beta_j^q}{q!}e^{z_n\beta_j}\right),     \tag{3.1}
\]

and

\[
 \frac{\Delta(\mathbf t(\varepsilon))}{
   \varepsilon^{\sum_n\binom{\ell_n}{2}}
   \prod_n\Delta(\boldsymbol\xi_n)}
 \longrightarrow
 \prod_{n<m}(z_m-z_n)^{\ell_n\ell_m}.                       \tag{3.2}
\]

Consequently

\[
 D_{\boldsymbol\ell}(\boldsymbol\beta)
 =\frac{C(\boldsymbol\ell)\Delta(\boldsymbol\beta)}{G_N}
 H_N,                                                        \tag{3.3}
\]

where

\[
 C(\boldsymbol\ell)=
 \prod_n\prod_{q=0}^{\ell_n-1}q!\;
 \prod_{n<m}(z_m-z_n)^{\ell_n\ell_m}.                       \tag{3.4}
\]

Appending the next raw jet at \(z_n\) gives the exact quotient

\[
 \frac{|C(\boldsymbol\ell+\mathbf e_n)|}
      {|C(\boldsymbol\ell)|}
 =\ell_n!\prod_{m\ne n}|z_n-z_m|^{\ell_m}.                 \tag{3.5}
\]

Equations (3.3)--(3.5), together with \(G_N/G_{N+1}=1/N!\), prove
(1.2).  This also shows why taking the collision informally in (2.2) is
dangerous: the vanishing row product contains precisely the new jet
normalization and the cross-centre powers.

## 4. Haar disintegration gives an \(\boldsymbol{\delta^N}\) tube

Write

\[
 A=\operatorname{diag}(t_1,\ldots,t_N,z_n),\qquad
 B=\operatorname{diag}(\beta_1,\ldots,\beta_N,e).
\]

For Haar \(U\in U(N+1)\), its last column \(v=Ue_{N+1}\) is uniform on
the complex unit sphere.  The exact beta law is

\[
 |v_{N+1}|^2\sim\operatorname{Beta}(1,N),\qquad
 \Pr\{|v_{N+1}|^2\ge1-\delta\}=\delta^N.                   \tag{4.1}
\]

Conditionally on \(v\), Haar measure on the stabilizer fibre is Haar
\(V\in U(N)\).  On the cap in (4.1), choose the standard two-plane rotation
section taking the last basis vector to \(v\), after separating the harmless
last-coordinate phase.  It has rank-two displacement and

\[
 \|R_v-I\|_F\le C\sqrt\delta.                               \tag{4.2}
\]

Centre the spectra at the appended entries:

\[
 A_0=A-z_nI,\qquad B_0=B-eI.
\]

The last diagonal entry of each centred matrix is zero.  For the block unitary
\(W=\operatorname{diag}(V,1)\), the block exponent is exactly

\[
 \operatorname{tr}(A W B W^*)
 =\operatorname{tr}(T V\operatorname{diag}(\boldsymbol\beta)V^*)+z_ne.
                                                                    \tag{4.3}
\]

Using (4.2), the rank-two perturbation, and the Hilbert--Schmidt inequality,

\[
 \left|\operatorname{tr}
 A_0(R_vWB_0W^*R_v^*-WB_0W^*)\right|
 \le C\|A_0\|_F\|B_0\|_{\rm op}\sqrt\delta
 \le C\sqrt N R_zR_\beta\sqrt\delta.                       \tag{4.4}
\]

Integrating first over the stabilizer fibre and then only over the cap proves
(1.3).  The sphere-cap probability already includes the dimension-dependent
normalization: inserting an additional full-group volume ratio would double
count Haar normalization and can manufacture a false \(N^2\) loss.

The same bound is uniform as distinct approximating rows coalesce, since
\(R_z\) stays bounded and the HCIZ integrals are continuous positive functions
of the spectra.  Hence it applies directly to (3.3).

## 5. Ledger and scope

Suppose the centres are fixed and separated, \(N\asymp T\), all frequencies
have polynomial size, and every new gap satisfies
\(|e-\beta_j|\ge T^{-A_0}\).  Then:

1. \(-\log(\ell_n!/N!)\le\log N!=O(N\log N)\);
2. the cross-centre factor costs only \(O(N)\);
3. the frequency product costs at most \(O(N\log T)\);
4. choosing a sufficiently large fixed \(A\) in \(\delta=T^{-A}\) makes
   \(L_N(\delta)=O(1)\), while \(-\log\delta^N=AN\log T\);
5. \(|z_ne|\) is below this scale for the economical frequency packet.

Thus the whole lower bound costs \(O(N\log T)\).  This is a complementary
proof of the bordered HCIZ step, not a proof of the later arithmetic
noncancellation statement.  It also depends on fixed separated centres and
polynomial spectral ranges; if centres themselves collide with \(T\), their
explicit factor in (1.2), rather than Haar volume, must be charged.

`tools/check-dimension-changing-hciz-border.py` verifies the HCIZ constant
orientation, the raw confluent factor, the appended-jet quotient, the exact
complex sphere-cap mass, and finite distinct/confluent determinant ratios.
