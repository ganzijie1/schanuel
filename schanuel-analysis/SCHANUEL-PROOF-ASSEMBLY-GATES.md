# Schanuel 端到端证明组装门

日期：2026-11-25

## 1. 目标命题与权威入口

对每个正整数 `ell`，若 `y_1,...,y_ell in C` 在 `Q` 上线性无关，则必须证明

```text
trdeg_Q Q(y_1,...,y_ell, exp(y_1),...,exp(y_ell)) >= ell.
```

当前端到端入口采用 Damien Roy 2001 的算术判据，而不是把任一局部小值估计直接称为 Schanuel。该论文的 Conjecture 2 要求选择正参数

```text
max(1,t0,2t1) < min(s0,2s1),
max(s0,s1+t1) < u < (1+t0+t1)/2,
```

并对每个充分大的 `N` 构造非零 `P_N in Z[X0,X1]`，满足

```text
deg_X0 P_N <= N^t0,
deg_X1 P_N <= N^t1,
H(P_N) <= exp(N),
```

以及在所有

```text
k <= N^s0,   max_j m_j <= N^s1
```

上有

```text
|(D^k P_N)(sum_j m_j y_j, product_j alpha_j^m_j)| <= exp(-N^u),
D=partial_X0+X1 partial_X1.
```

Roy 证明：这一判据对每个 `ell` 成立，当且仅当相应维数的 Schanuel 命题成立。Waldschmidt 的辅助函数定理负责从 `alpha_j=exp(y_j)` 构造所需小值多项式；真正缺失的是证明这些多项式在低超越次数关系模型下不可能具有所要求的小值。

Roy 2013 的 `Ga x Gm` 定理只处理固定一点、总次数和一维导数包，在更强参数区间推出该点代数。它提供 resultant multiplicity、凸体高度和最后下降的工具，但不能替代 2001 判据中的 `ell` 维节点盒与任意关系素理想。

## 2. 端到端门表

| 门 | 必须证明的内容 | 当前资产 | 当前状态 |
|---|---|---|---|
| A. 量词固定 | 对任意 `ell`、任意 `Q`-线性无关 `y_j` 和一组统一可行参数工作；所有“充分大”阈值的依赖明确 | Roy 2001 判据原文与参数区间 | source closed；本项目实例化 partial |
| B. 反设关系模型 | 从 `trdeg<ell` 取得定义于 `Q` 的关系素理想，记录维数、次数、高度、饱和坐标格和 Roy 轨道作用；不得无控切曲线 | arbitrary-dimensional saturated relation lattice；axis orbit-jet support cover | rational support closed；metrized/integral全局化 partial |
| C. 辅助多项式 | Waldschmidt 构造给出非零、整数系数、双次数、高度和全 Roy 盒小值，参数余量严格满足判据 | Roy 2001 Theorem 3 与 Section 5 的代入 | source closed；与本项目记号的逐常数对齐 partial |
| D. T1 可解性 | 目标小值/消失数据确实落在结构化算子像中，且不把有理消元分母送入高度账 | filtered stable-frame rational surjectivity | closed over `Q`；denominator isolated |
| E. T2 阿基米德度量 | 在共同 endpoint basis 上给出全参数 balanced right inverse、cap/defect/bottom closure 非消失及多项式 reciprocal height | corrected spectrum/inverse height；固定商与多项式高度不变截面；`det C=1`；top 对 quotient 对所有 `B>=4` 满射；all-`B` bottom 严格杀纯 quotient section；post-defect 2-plane 已降为16坐标 Grassmann graph；八维核有精确 `2+2+2+2` 常量上三角旗；三个 Sylvester extension 均有唯一全阶形式 Laurent 解且均无 `Q(e)` 有理解；真实 mode-colour 外幂按 quotient degree 分为 `1+16+28=45`，整层并集意义下最小闭包为完整45维；联合 bulk 的 `e^3,e^2` 层为秩一平方零，且实际算子的首个非对角剪切有两个精确分支 `G=I-e^2H3/12,I-e^2H3/24`，均把最大阶从3降到2；两个稠密二层线性同调系统均相容，解空间维数44/43；完整步 determinant 阶0且极限1；底端21坐标经最后真实 regular step 一跳闭包即全45 | open；双有界有理 gauge 受局部 Smith--McMillan 指数 `(2,2)` 阻止继续降阶；`c=-1/12` 的规范秩3幂零候选虽通过最高两层反馈，却由非零秩1的 `X A0 X` 精确排除；完整44参数二次系统、非双真多项式/sectorial frame、45维分区匹配、指数二分及 all-`B` endpoint 横截与 reciprocal-height 界仍开放 |
| F. T3 有限处内容 | 选出的 primitive 证书在所有有限位的内容/指数由次临界因子统一控制 | conservative Hasse--Smith theorem | closed for selected finite window |
| G. T4 任意关系商 | 对每个固定关系素理想，公共 bulk 在积分 determinant line 中取消，只留下有界 endpoint；不出现 Hilbert-rank 乘子 | saturated quotient、axis jets + Koszul packet、integral adjacent presentation；relation-free pure fold=`Phi_q` 与 integral Spencer bridge；evaluation SNF `d_k=2^{k(k-1)/2}prod_(h<=k)(2^h-1)`；颜色差分后 constant primitive target 恰为 `e_(0,0)`；固定有限局部化后，monic `t`-饱和 Rees/Schreyer 复形给所有 graded strands 的显式自由基、每条 reduction path 的 `O_p(T)` 负赋值账，并在纯 relation factor 上给 literal adjacent labels 与 `dH+Hd=D^{O_p(T)}id`；`p=(V-U^2)` 的有限四面总化给出 `Z^8 -> Z^60 -> Z^126 -> Z^81` 的整收缩与单位 Smith 因子；主关系 `(2X-t)` 已把同一完整四面总化、实际标记常数和非平凡余核 `Z/2^T Z` 放进一个原格 endpoint；`p=(A-Y)` 在真实 Roy 导子 `partial_Y+A partial_A` 下已有三列 conormal cone，两个 toy adjacent boxes 各将 18 个公共列逐项消去且评价兼容；二生成元素理想 `p=(V-U^2,W-UV)` 在真实 `partial_U+V partial_V+W partial_W` 下已有长度三 syzygy-coherent cone；进一步把此二生成元 cone、真实 `Phi_q` production labels、diagonal forward collar 与完整 signed four-face complex 总化成 `72->504->1458->2008->1164->144` 的单一整链，评价点 `(3,9,27)` 上端点 Smith 群为 `Z^2 direct-sum (Z/3)^13 direct-sum Z/6`，六个 collar 外公共 cell 的 36 个 role columns 逐项消去，最大列一范数为 72 | partial；S-局部化闭合 SL-1/SL-2；固定二生成元、有限 first-jet production packet 已在同一矩阵上闭合 SL-3c/SL-4/SL-5/非平凡 SL-6 的兼容性测试；但评价后 syzygy 的 `f,g` 系数按定义退化，且仍缺任意自由分辨率的全部高阶 coherence、全 production cutoffs 的 uniform collar、同一对象上的 Roy 小值与 T2 度量；有限原型不能外推到任意素理想 |
| H. 非零证书 | 构造的整数/代数数证书不是零；cap 到 bottom 的配对与关系商中的 primitive target 同一 | T2 finite-state closure + T4 certificate line；primitive pairing 非零到 `B=22`；all-`B` bottom `2x40` annihilator、21-minor cluster 与 signed content `-2/81` 或 `-2/243` 已符号闭合；bottom 严格杀掉自治 quotient section；真实外幂链的整层闭包维数现已精确确定为45；实际底端伴随首步对所有 `B>=9` 有44/45坐标非零，第二步统一打开唯一缺失坐标 | open uniformly；两切片全支撑不是最终 Evans pairing 非零，也不是45维不可约性；仍须控制完整 transported Plucker/content 演化，或证明实际 kernel two-plane 与显式 bottom 八维 kernel 对所有 `B` 横截 |
| I. 乘积公式矛盾 | 有限处整除、阿基米德小值、结构高度和 Roy 评价在同一正规化与同一秩一商上组合，净指数严格为负 | CRC-1..CRC-7；relation-free `9x9` 原型验证 `a=1319`；主关系 `(V)` 原型验证 split exact、评价与 `a=1`；非坐标 WMTT 原型 `p=(V-U^2)` 已把完整有限四面、关系复形、评价与 Roy 列总化到同一 `81x134` 端点矩阵，得到 `a=1584/1584=1`、显式常数源向量和同矩阵 `covol^2=204333790/8537801417`；主关系 `(2X-t)` 的完整四面总化取唯一原格矩阵 `Phi_T=[d_tot|1_K tensor t^T]`，其真实余核与评价均为 `Z/2^T Z`，`T=3` 时 `36x76` 矩阵给出 `Delta_B=1,Delta_A=8,covol^2=22`；同一原始基上的显式总化收缩满足 `||h_0||_1=2^T-1,||h_1||_1=||h_2||_1=1`；新二生成元 actual-labelled endpoint `Phi_actual:Z^1164->Z^144` 的可见 rank-128 unit Schur block 把常数商精确降到 `16x108`，得到 `rank Q=1`、`im(Q->Z*1)=3Z`、`Delta_142/Delta_141=3`、同一常数行的 `Z/3Z` consumer、Smith 群 `Z^2 direct-sum (Z/3)^13 direct-sum Z/6`、最大列一范数 72；其最小常数增广 `[Phi_actual|-E]` 给出标准源欧氏原型 `leverage=32317/420660,covol^2=32317/46740` | open：真实 `Phi_q` 二生成元四面端点已闭合有限 primitive-constant/rank-one/primary consumer 和同矩阵 Euclidean Gram bookkeeping；但旧单列 torsion class 与常数类不同，须用显式六列 lift；标准欧氏原型不是 T2 metric，尚缺实际 based maps `S,T` 与 pullback `S^T G_T2 S`；且该有限 endpoint 尚无任意素理想/高阶 jet 一致性和净负指数；因此不能从有限 Smith/Gram 原型外推 Gate I 或 Schanuel；接口闭合后 I 为形式不等式 |
| J. 任意维结论 | 对每个 `ell` 和每个假设关系素理想排除反设，再由 Roy 等价得到有限元组 Schanuel | A--I | open |

## 3. 禁止的逻辑跳跃

1. T1 满秩不推出 T2 条件数，也不推出 T3 primitive content。
2. 两步矩阵逐项正只控制向量锥；实际 T2 状态位于 `wedge^4` 和 `wedge^2`，必须检查对应外幂轨道。
3. 固定 `B` 的精确非零扫描不推出统一非消失或 polynomial reciprocal height。
4. 固定关系模型的有限处 T4 不推出对所有关系素理想统一的阿基米德界。
5. Roy 2013 的单点定理不推出 Roy 2001 的多节点盒判据。
6. 参数指数全部次临界不等于乘积公式已装配；对象、格、度量和局部绝对值必须逐接口相同。
7. 排除一类自然证明路线是方法论成果，但不是目标命题的证明。

## 4. 当前最短闭合路径

```text
T2 actual 45-dimensional joint mode-colour exterior system
  -> regional Newton analysis (top cap / joint bulk / defect-recovery / bottom cap)
  -> construct and match bounded leading bundles; prove endpoint transversality
  -> uniform top-cap rank + central 4-to-2 defect + bottom dual interior
  -> polynomial balanced inverse and reciprocal height
  -> identify the T4 four-face/constant-row endpoint isometrically with the T2 target
  -> apply the exact Schur/content identity, without a boundary-rank determinant
  -> one normalized finite/infinite determinant-line identity
  -> Roy product-formula contradiction for every fixed relation prime
  -> verify uniformity in ell and relation model
  -> invoke Roy 2001 equivalence.
```

当前不允许把工具链标为“足够导出 Schanuel”：E、H、I、J 仍开放，G 只闭合了固定关系模型的有限处部分。若 T2 的实际外幂轨道再次暴露新的 metric 或 normalization 瓶颈，应返回 RH 的 frame/determinant-line 方法论继续提炼，而不是用数值样本越过该门。

### 4.1 Gate I 的实际四面接口状态

`T4-FFR-APPLICABILITY-AUDIT.md` 已把抽象 FFR-1--FFR-7 与实际 T4
构造逐项对齐。严格的原格积分收缩 `h_infty` 仍未证明，但有限处论证不需要
它：局部化收缩只用于证明没有未列支撑，随后在原始整数基中对四面及其微分做
forward closure，得到相邻两侧共同的 primitive based quotient。因而局部化分母
不进入 Smith 行列式，四面也只在同一个 endpoint matrix 中收费一次。

当前实际状态为：矩形投影、带符号四面支撑、内部常数类、关系 totalization、
单一 Smith 收费、内禀 Schur 恒等式、形式评价下降、projector 评价兼容和
raw-column 次临界高度均已闭合。剩余评价高度与同对象 metric 已合并为同一个
最小引理：构造从 residual T4 endpoint 到 raw Roy/T2 endpoint 的 augmented
based chain equivalence `U_N`，同时识别常数、关系、四面、Smith 因子和格，且

```text
log ||U_N^(+-1)||=o(N^u).
```

完整 toric 1-motive period 猜想不能填补这两个缺口，因为其相关形式与
Schanuel 等价。2026 年仿射直线 compact exponential-period 定理只提供
“数值关系 -> 同次数函数关系 -> 常数关系模 -> 链关系”的方法论模型，不能
处理任意复数 Schanuel 元组。详见
`PERIOD-CONJECTURE-SCHANUEL-APPLICABILITY-AUDIT-2026-11-25.md`。

## 5. 主要本地依据

- `literature/roy-2001-arithmetic-criterion.txt`，Introduction、Theorems 1--3、Section 5；
- `literature/roy-2013-small-value-Ga-Gm.txt`，Theorem 1.1 与 proof outline；
- `RH-TENSOR-SCHANUEL-INTEGRATION-2026-11-25.md`；
- `T2-Q-INITIAL-BLOCK-CHAIN.md`、`T2-MODE-CROSSRATIO-PENCIL.md`、`T2-LITERATURE-POSITIVE-CONE.md`；
- `T3-PRIMITIVE-HASSE-SMITH.md`；
- `T4-HIGHER-DIMENSION-CERTIFICATE-QUOTIENT.md` 及相邻 T4 审计文件；
- `T4-FFR-APPLICABILITY-AUDIT.md`、`CRC-FOUR-FACE-FINITE-WINDOW-INTERFACE.md`；
- `PERIOD-CONJECTURE-SCHANUEL-APPLICABILITY-AUDIT-2026-11-25.md`。

## 6. Gate G/I evaluation status correction (2026-11-25)

```text
Gate G finite-place T4 endpoint:
  BIR-conditional support/Smith cancellation         closed conditionally;
  arbitrary fixed-prime BIR-1--BIR-7 applicability  open;
  formal evaluation on R_T^sat and relation descent closed;
  final-column coefficient-height/Roy bound         open.

Gate I CommonRoyCertificate:
  formal epsilon_z and ker(Phi_T)-descent            closed;
  epsilon_z pi_T=epsilon_z on actual endpoint        closed;
  explicit raw-column B_raw(N)=o(N^u)                closed;
  endpoint chain change H_change(N)=o(N^u)           open;
  same-object T2 Gram identification                 same open U_N.
```

Formal descent follows because `p_Q` lies in the kernel of evaluation, so
evaluation is defined on `S_Q/p_Q` and restricts to the saturated target.
This introduces no new denominator into the definition of the functional.
The raw-column ledger charges multiplier evaluation, Spencer conversion,
Euler Hadamard cost, coefficient height, and relation clearing separately;
all are `o(N^u)`.  The sole remaining term is the condition number of the
undisplayed augmented chain change `U_N` from the residual T4 endpoint to the
raw Roy/T2 endpoint.  The finite exponent `D_p^L_p` controls torsion, not
this archimedean height.  See `T4-EVALUATED-ENDPOINT-DESCENT.md`, Sections
3--6.

## 7. Gate I controlled-isogeny refinement (2026-11-25)

The unknown `U_N` is now reduced to a single augmented extension class.
After stabilizing the raw T2 endpoint by `C_rel` and the retained
Euler/four-face cells, and after the proved core transport, write

```text
D_N=[P_N C_N;0 R_N].
```

The sufficient and correctly finite-labelled comparison is

```text
d_N C_N=P_N X'_N+Y'_N R_N,       d_N | D_fin(N),
lambda_raw Y'_N+d_N lambda_ext=0,
log(1+||X'_N||_1)+log(1+||Y'_N||_1)=o(N^u).
```

The original integral T4 generator `a_N` remains unchanged and is charged
once by `D_fin`; the rational unitriangular shears are used only for the real
minimum-norm comparison.  Since they fix the constant target, the stabilized
split minimum norm is exactly the raw T2 leverage.  Hence no relation-rank
determinant and no repeated denominator are introduced.

For an instantiated BIR/FFR endpoint whose complete nonconstant complex is
rationally acyclic, the already-charged homology exponent supplies an integral labelled contraction
`dh+hd=D_fin id`; composing the extension cocycle with it proves the
controlled-isogeny equation and its augmentation.  The remaining open
supplier is quantitative: emit that complete actual extension block and
construct the labelled contraction in the forward-closed bases with
subcritical height.  A polynomial local coefficient bound for the strictly
lower-filtration recursive lift would, with its `O_p(A)` depth, give
`O_p(A log(A+B+2))=o(N^u)`.

More precisely, a graded labelled contraction
`d_0h_0+h_0d_0=D_p id` and a filtration-lowering perturbation `delta` of
depth `L` give the integral finite series

```text
H_L=sum_(n=0)^(L-1)(-1)^n D_p^(L-1-n)h_0(delta h_0)^n,
dH_L+H_Ld=D_p^L id.
```

Hence it is enough to prove polynomial `1`-norm bounds for the local
`h_0,delta`; no global Smith change or Hilbert-rank determinant is needed.
`T2-T4-LABELLED-CONTRACTION-HEIGHT-AUDIT.md` constructs the monomial Koszul
graded contraction with `||h_0||_1=O_p(1)` and emits the universal local
formulas `R_N=p_E d i_E`, `C_N=p_raw d i_E`.  The follow-up actual-stencil
audit closes the quantitative lift for every fixed resolution carrying
explicit polynomial connection matrices
`theta(d_u)+Gamma_(u-1)d_u=d_u Gamma_u`: the stencil has fixed width and
column `1`-norm `O_p((A+B+2)^2)`, enough for the required subcritical height.
It covers the coordinate prototypes, tangent complete intersections and
supplied-connection resolutions.  At that audit stage the arbitrary-prime
case remained open: primality does not make the ambient Roy derivative
tangent, and strict support, nilpotence and Smith exponent alone do not imply
the required height bound.

The generic-LCI conormal bridge now removes this particular relation-side
obstruction.  After one localization away from any fixed characteristic-zero
relation prime, choose regular-sequence generators and their Koszul
resolution.  The non-tangent term is retained by the exact identity
`theta d_f-d_f theta=i_(theta f)`, and Hasse--Koszul totalization supplies all
higher syzygy faces with the same subcritical relation height.  Thus a
tangent quotient connection or arbitrary recursive preimage is no longer
required.  What remains open is stricter: integral descent and saturation in
the original lattice, literal attachment of this localized relation complex
to every component of the actual production four-face endpoint, and the
resulting `C_N`/metric consumer.  See
`T4-GENERIC-LCI-CONORMAL-HASSE-BRIDGE.md`.

## 8. Gate G/I actual production-window correction (2026-11-25)

`T4-PRODUCTION-CONORMAL-WINDOW-EMBEDDING-AUDIT.md` replaces one previously
open toy-to-production step by an exact finite calculation.  In the actual
coefficient-Toeplitz bases

```text
source (s,m,k),             target (t,j,r),
Phi[(t,j,r),(s,m,k)]
 =2^(mj) binom(r,t-s)m^(t-s)(k)_(r-t+s)j^(k-r+t-s),
```

the adjacent windows `q=1,2`, two modes, three Euler jets, two colours and
two ordinary jets have shapes `16x12` and `16x18`.  All twelve common
production columns are literally equal.  After tensoring with the genuine
three-role conormal cell for `p=(A-Y)`, all 36 common role-labelled columns
remain literally equal in the single `64`-row monomial/production basis.
The checked relation label `(n,h)=(2,2)` is independent of `(s,m,k)`; no
unproved identification of Rees multiplier degree with relation-monomial
degree is used.

This closes the literal-common-column part of Gate G/`SL-4` for one actual
principal production packet, not for arbitrary windows or primes.  It also
finds a necessary correction: the new top multiplier layer is not forward
closed.  Its actual Spencer return matrix has four nonzero entries

```text
-2,-4,-2,-4,
```

in the checked packet.  In general its first-face coefficients obey
`|ks|<=(q+1)(K-1)`.  Taking the diagonal Spencer forward collar restores a
based common bulk; six of the twelve common cells survive in the minimal
packet.  Therefore production `SL-5` must use this collar, and the earlier
toy-box identity alone cannot supply it.

For Gate I this supplies an explicit piece of the augmented extension block
and proves that its returned-face coefficient overhead is polynomial.  It
does not identify the complete four-face object with the T2 metric, prove
Roy smallness for every returned conormal value, construct arbitrary-prime
Schreyer syzygy coherence, or connect the packet to the same nontrivial
cyclic consumer.  Gates G and I remain open at exactly those interfaces.

## 14. Gate E dense second-shear correction (2026-11-25)

For both exact first-shear branches, the complete calibrated ten-dimensional
operator has a compatible dense *linear* order-`e` homological system.  With
`B_c=e^2 A2+e A1+O(1)`, its equations are

```text
[A2,X]=0,   A2+[A1,X]+2 X A2=0.
```

The exact coefficient/augmented ranks are `56/56` for `c=-1/12` and
`57/57` for `c=-1/24`, giving solution dimensions `44` and `43`.  Hence the
previous `4/45` mismatch excludes only the six-parameter same-support
continuation; Gate E must not list it as a general second-layer resonance.

Gate E nevertheless remains open.  No extracted solution has yet been shown
to make `I+eX` an admissible exact difference gauge: its exact shifted
inverse, nilpotence/spectral conditions, quadratic feedback
`-e(e-2)X B_c X`, full order-two cancellation, and next formal layer are
unchecked.  This is linear compatibility, not a complete formal frame,
analytic/sectorial matching, or an all-`B` endpoint estimate.  See
`T2-JOINT-DENSE-SECOND-SHEAR-AUDIT.md`.

## 15. Gate E affine-quadratic second-shear closure (2026-11-26)

The `c=-1/12` 44-dimensional affine homological solution space now contains
an exact usable second shear.  On the three-parameter slice generated by
RREF directions `0,1,7`, all matrices satisfy `X^2=XA2X=XA1X=0`; the
remaining constant feedback vanishes precisely on the plane `t7=-48`.
At its sparsest point,

```text
X[2,0]=563/90, X[2,1]=-896/15, X[4,0]=5, X[4,1]=-48.
```

It has rank two, determinant `det(I+eX)=1`, and exact shifted inverse
`I-(e-2)X`.  Exact shifted Laurent back-substitution gives

```text
(I-(e-2)X) B(e) (I+eX)
 =B+eBX-(e-2)XB-e(e-2)XBX
```

with maximum Laurent order exactly one.  The proof includes the full
rational tail: `XBX` reads only `B[{0,1},{2,4}]`, whose exact orders are
`(-2,-1,-1,-1)`, while the homological and quadratic identities kill every
coefficient of orders four through two.  See
`T2-JOINT-AFFINE-QUADRATIC-SECOND-SHEAR-AUDIT.md`.

This certificate uses the exact algebraic decomposition and the four
rational entries selected by `XBX`; it is not an independent direct CAS
simplification of all 100 final matrix entries.

This closes the exact second-shear subproblem, but not Gate E.  The full
44-parameter solution variety is not classified, and the next formal layer,
sectorial realization, cap matching, and all-`B` metric estimate remain open.

## 16. Gate E order-one and third-shear obstruction (2026-11-26)

After the exact rank-two second shear, sparse Laurent extraction gives an
order-one coefficient `A1'` of rank four with characteristic polynomial
`lambda^9(lambda+12)`.  Constant gauges therefore cannot remove it.  The
next `I+eY` linear homological system is compatible with exact ranks
`96/96` and affine dimension four, but every solution has the fixed row

```text
Y[0,*]=(-1/2,0,...,0).
```

Hence no solution is square-zero, and every right gauge is singular at
`e=2` while its shifted left factor is singular at `e=4`.  This excludes the
complete linear homological third-shear family as a global gauge, but not a
fully nonlinear cancellation outside equations (1).  It gives no sectorial
frame or weighted all-`B` metric theorem.  See
`T2-JOINT-THIRD-SHEAR-OBSTRUCTION-AUDIT.md`.

## 17. Gate E nonlinear square-zero third-shear no-go (2026-11-26)

The complete nonlinear equations for `K(e)=I+eY`, `Y^2=0`, have now been
written through order one, including `Y A1' Y`, `Y A0' Y`, and
`Y A_-1' Y`.  Their order-one equation has a support-independent trace
contradiction: tracing it and its left product by `Y` would force
`tr(A1')=0`, whereas exact extraction gives `tr(A1')=-12`.  Thus no
square-zero nonlinear third shear exists, even outside the previously
excluded four-dimensional linear homological family.

This is not a no-go for nilpotency index at least three, a multicoefficient
polynomial gauge, or a rational/sectorial frame.  It supplies no weighted
all-`B` metric estimate.  See
`T2-JOINT-NONLINEAR-THIRD-SHEAR-TRACE-OBSTRUCTION.md`.

## Gate E polynomial-gauge intertwining theorem (2026-11-26)

Using `B(e)G(e)=G(e-2)H(e)` instead of expanding the inverse gives a
universal single-coefficient result.  For every `G=I+eY` that would lower
the post-second-shear operator to order zero, the necessary system is

```text
A1'Y=0,  A1'A0'Y=-(A1')^2.
```

Its exact ranks are `50/51`, so no such `Y` exists, regardless of
nilpotency index.  Degree two is the first unresolved class: its top system
has rank 60 and nullity 140.  A canonical rank-six projection candidate has
`det G=(e^2+1)^6` and passes the top recursions, but fails the next image
condition with projected residual rank four.  The full degree-two family,
sectorial realization, and weighted all-`B` metric remain open.  See
`T2-POLYNOMIAL-GAUGE-INTERTWINING-THEOREM.md`.

## Gate E quadratic-gauge rank-one frontier (2026-11-26)

After fixing the rank-six `Y2` projection, the first image condition leaves
a 60-dimensional affine `Y1` chart.  Its intrinsic tangent map
`delta Y1 -> A1' delta Y1` has rank one and 59-dimensional kernel.  The
candidate search used a `10+50` coordinate partition, not an invariant
dynamics decomposition.  A rational candidate satisfies
the exact `e^3,e^2,e^1` intertwining equations and is globally real
invertible, with

```text
det G=(e^2+1)^4
      (349e^4-740e^3+2550e^2-2620e+1224)/1224.
```

Its inverse has order one with rank-one leading coefficient.  Extraction of
`A_-2'` shows that the final constant numerator has a nonzero rank-one image
under this coefficient, so the candidate does not actually lower the
operator to order zero.  The remaining chart equation is the explicit
rank-one condition `L R0=0`.

Conditionally on solving it, `||G||=O(e^2)`, `||G^-1||=O(e)` and the
45-dimensional `wedge^2` endpoint condition cost is `O(e^6)`; telescoping
prevents accumulation across a window.  The full family and the actual
weighted/sectorial frame remain open.  See
`T2-QUADRATIC-GAUGE-RANKONE-FRONTIER.md`.

## Gate E full-family rank-one tangent obstruction (2026-11-26)

`T2-QUADRATIC-GAUGE-RANKONE-TANGENT-OBSTRUCTION.md` writes the quadratic
frontier as a finite layered algebraic system rather than a full Groebner
elimination.  The 140-dimensional highest-layer family is refined by the
three exact intertwining equations, a four-coefficient inverse jet
`(L,M,N,P)`, and the final equation `LR0=0`.

At the globally real-invertible candidate, the exact tangent system in the
400 variations `(deltaY1,deltaY2,deltaH0,deltaH1)` has rank 210.  Its
190-dimensional admissible tangent projects to 120 gauge directions and has
a 70-dimensional target-coefficient fibre.  The derivative of `LR0` adds 16
independent conditions; its homogeneous kernel has dimension 174 and gauge
projection dimension 104.

Because the candidate itself has nonzero rank-one `LR0`, the relevant affine
Newton system is `delta(LR0)=-LR0`.  Its coefficient/augmented ranks are
`226/227`, so no admissible first-order correction in this inverse-order-one
chart cancels the obstruction.  This is a strict local branch obstruction,
not a global exclusion of the 140-dimensional family: other components,
inverse-order strata, and finite displacements remain open.  Gate E and the
actual weighted/sectorial Gram remain open.

## Gate E other inverse-order strata (2026-11-26)

`T2-QUADRATIC-GAUGE-OTHER-INVERSE-STRATA.md` separates the 140-dimensional
highest-layer family from the third-layer and final equations.  A
deterministic rational point with `rank(Y2)=6` has determinant degree 14 and
inverse order zero.  Its second exact layer is soluble, but its third-layer
common-image coefficient/augmented ranks are `14/16` (the vectorized
consistency presentation has ranks `140/141`).  Thus inverse order zero is
genuinely present in the top family but has not yet produced a Birkhoff
frame.

On the complete affine line from the known order-one three-layer candidate
to this order-zero point, two necessary `15x15` augmented minors have gcd
`t^6`.  Hence the known endpoint `t=0` is the only three-layer-soluble point
on that line, even over an algebraic closure.  Separately, a five-vector
integer basis of `ker(A) intersect ker(AC)` gives globally real-invertible
inverse-order-two top-family witnesses of every rank `1,...,5`.  Their
second-layer coefficient/augmented image ranks are respectively
`1/2, 2/4, 3/4, 4/6, 5/6`, so each selected point stops before the third
layer.  The `Y2=0` stratum is the already excluded affine case.  These are
exact pointwise and affine-slice results, not no-go theorems for the complete
rank `2,...,5` strata or the full rank-six locus; Gate E remains open.

## 18. Gate G/I multigenerator same-object assembly (2026-11-25)

`T4-ACTUAL-LABELLED-MULTIGENERATOR-FOUR-FACE-ENDPOINT.md` combines the three
objects that were previously checked only pairwise.  For
`I=(V-U^2,W-UV)`, the actual `q=2` coefficient-Toeplitz production map, all
six conormal roles, four syzygy roles, the degree-three coherence cell, and
the complete four-face complex totalize to

```text
Z^72 -> Z^504 -> Z^1458 -> Z^2008 -> Z^1164 -> Z^144.
```

All signed square-zero identities hold over `Z`.  In the adjacent `q=1,2`
pair the diagonal Spencer collar contains twelve cells; the six common cells
outside it give 36 literally identical cancellable role columns.  At the
honest quotient evaluation `(U,V,W)=(3,9,27)`, the final displayed endpoint
has Smith quotient

```text
Z^2 direct-sum (Z/3)^13 direct-sum Z/6.
```

Its first actual production column supplies an explicit order-three class,
and the primitive-constant coordinate gives an explicit consumer to `Z/3`.
The class in that sentence is not itself the primitive constant class; the
consumer is common to both.  The maximum column one-norm of the same endpoint
matrix is 72.

This is the first finite object to contain actual production labels,
multigenerator coherence, all four faces, adjacent collar cancellation,
evaluation and nontrivial primary Smith data simultaneously.  It does not
settle arbitrary-prime Schreyer coherence or higher conormal jets.  Moreover,
specialization on `I` necessarily sends the `f,g` coefficients of the two
Koszul-lift columns to zero.  Uniform all-window collars, Roy smallness, and
the actual T2 weighted Gram on this same matrix remain open, so Gates G and I
remain open.

Assembly may use the balanced REMBT exponent schedule; its Newton, Mahler,
and conservative confluent interpolation denominators stay below the
`52/15` height ceiling.  It must still own the small-prime saturation term.

Assembly may use differentiation as an actual chain map
`R(q+1,T+1)->R(q,T)`, including its Delta-saturation compatibility.  It may
not infer a strict terminal transition from the free divided-power edge:
the bounded active half-rank scan found no adjacent pair with both terminal
residuals positive, and RE-2--RE-5 remain unverified on actual homology.

## 19. Gate I primitive-constant extraction on the actual endpoint (2026-11-26)

`T4-ACTUAL-CONSTANT-RANKONE-CERTIFICATE.md` now extracts the required
constant line from the literal `144x1164` endpoint rather than from an
isomorphic auxiliary model.  The endpoint has the block form

```text
[I_9 tensor a1 | d_K tensor I_16].
```

Eight visible unit pivots of `d_K`, repeated over the 16 target labels, give
a rank-128 integral Schur block.  Its residual matrix is the actual
`a1:Z^108->Z^16`.  With `E` the `(t,j,r)=(0,0,0)` row in the constant `K`
block, exact small Smith forms give

```text
rank ker(Phi_actual)=1022,
rank Phi_actual^(-1)(Q E)=1023,
rank Q=1,
Delta_142(Phi_actual)=2*3^14,
Delta_141(Phi_actual without E-row)=2*3^13,
a=3.
```

An explicit source vector supported in first-role columns
`0,6,12,18,24,30`, with coefficients `(1,2,-3,0,-2,2)`, maps to `3E`.
The `E` coordinate modulo 3 kills every endpoint column and sends `E` to
one, so the image on the constant line is exactly `3Z E`.

This also corrects the interpretation of the earlier torsion witness.  Its
consumer is exactly the primitive-constant coordinate consumer, but its
class `v` satisfies `[v]!=[E]`; it is a different order-three class.  The
finite constant certificate uses `(E,z)`, not `(v,first column)`.  Gate I
remains open at the all-window Roy-smallness and same-object T2 weighted
metric interfaces, and at arbitrary-prime/higher-jet uniformity.

## 20. Gate G second conormal jet correction (2026-11-26)

`T4-SECOND-JET-CONORMAL-HASSE-AUDIT.md` removes the next finite
multigenerator gap without changing the gate verdict.  For the same fixed
regular prime `I=(V-U^2,W-UV)`, it prolongs the complete Koszul resolution to
order two:

```text
S^3 --J_2(d2)--> S^6 --J_2(d1)--> S^3,
J_2(d)=[d,0,0; d',d,0; d'',2d',d].
```

All six block identities in `J_2(d1)J_2(d2)=0` hold in the ambient
polynomial ring.  In particular, the genuinely second-order coherence
`d1 d2''+2d1' d2'+d1'' d2=0` is retained.  Evaluation at `(3,9,27)` kills
the static diagonal but leaves rank-two returned maps whose product is still
zero.

Tensoring these exact evaluated maps with the actual adjacent `Phi_q`
production packet gives endpoint shapes `48x72` and `48x108`.  In a common
global basis, 72 endpoint columns and 36 higher-coherence columns agree
literally.  After the actual twelve-cell Spencer forward collar, six common
cells remain, cancelling 36 endpoint and 18 coherence columns.  The maximum
evaluated column one-norm is 216; for relation multiplier `U^m`, the order-two
returned heights are bounded by `6m+3` and `6m+4` for the two generators.

Consequently Gate G now has an exact second-jet compatibility certificate for
one fixed two-generator Koszul prime and one finite actual production packet.
It still lacks arbitrary Schreyer resolutions, uniform higher-jet derivative
height, all-cutoff collar control, Roy smallness and the actual T2 metric.
Gate G therefore remains `partial`, and Gates I/J remain open.

## 21. Gate G all-`q` fixed-cutoff collar theorem (2026-11-26)

`T4-ALL-Q-SECOND-JET-COLLAR-AUDIT.md` replaces the single adjacent pair by an
all-`q` theorem for the fixed two-generator Koszul prime and fixed production
cutoffs.  If there are `M` modes and `E` Euler levels, the forward closure of
the new `s=q+1` layer has

```text
M(E+sum_(k<E) min(k,q+1))
```

cells.  The exact cancellable common bulk has

```text
N_bulk(q)=M((q+1)E-sum_(k<E) min(k,q+1))
```

cells.  Thus the second-jet tensor cancels `6N_bulk(q)` endpoint columns and
`3N_bulk(q)` higher-coherence columns literally.  For `q>=E-2`, the collar
stabilizes at `ME(E+1)/2` cells; the small-`q` `min` correction is necessary.

The actual coefficient-Toeplitz endpoint height is independent of `q` for
fixed `M,E,R,B`, while the exact maximum Spencer return coefficient is
`(q+1)(E-1)`.  In the checked `M=2,E=3,R=B=1` packet the endpoint and
coherence column maxima are respectively 216 and 37.  This closes uniformity
in `q` only.  Joint growth of `M,E,R,B`, arbitrary resolutions/primes, Roy
smallness and the T2 metric remain open, so Gate G stays `partial`.

## 22. CRC-6 fixed-relation smallness transfer (2026-11-26)

`CRC-FIXED-RELATION-ROY-SMALLNESS-TRANSFER.md` proves that fixed relation
coefficients do not consume the Roy exponent.  For any fixed polynomial
resolution entry `f`, Roy direction `delta_m`, derivative order `r<=K` and
node size `||m||<=M`,

```text
|ev(delta_m^r f)| <= C_p(C_p(M+1))^r(r+1)^d.
```

Hence every fixed-resolution Leibniz/conormal/coherence combination of Roy
jets has logarithmic overhead `O_p(K log(M+1)+K)`.  With the selected
parameters `K<=N^(32/25)`, `M<=N^(33/50)`, `u=27/20`, this overhead is
`o(N^u)` because `u-32/25=7/100`.  Thus, once an actual returned column is
identified with such a combination, Waldschmidt's `exp(-N^u)` estimate
survives as `exp(-N^u+o(N^u))`.

This advances CRC-6 but does not close it: the all-window relation endpoint
still has to identify every column literally, and the finite `144x1164`
prototype is specialized at `(3,9,27)` rather than at an arbitrary Schanuel
tuple.  CRC-7's actual T2 metric and Gates G/I/J remain open.

## 23. Gate I intrinsic quotient Gram and minimal metric map (2026-11-26)

`T4-ACTUAL-QUOTIENT-GRAM-INTERFACE.md` computes the standard based Euclidean
quotient metric on the literal `Phi_actual:Z^1164->Z^144`.  The exact block
identity

```text
Phi_actual=[I_9 tensor a1 | d_K tensor I_16],
d_K d_K^T=diag(0,1,1,1,1,1,1,1,1)
```

reduces the constant leverage to the actual `16x108` block without a large
pseudoinverse.  With `E` the primitive constant and `a=3`,

```text
leverage_I(E)=32317/420660,
Gram_I(Q)=covol_I(Q)^2=32317/46740.
```

The minimal constant augmentation is `[Phi_actual|-E]:Z^1165->Z^144`.
Its kernel modulo `ker(Phi_actual) direct-sum 0` is exactly the rank-one
certificate quotient, `(z,3)` is an explicit generator, and its derived
Smith factors are `1^129,3^12,6`.

This is same-matrix Euclidean bookkeeping, not a T2 metric theorem.  The
minimal missing comparison consists of based maps `S,T` satisfying

```text
T[Phi_actual|-E]=[D_T2|-E_T2]diag(S,1)
```

and the actual pullback identity `G_pull=S^T G_T2 S`, with subcritical
bidirectional norm.  The obstruction is strict: weighting only the constant
`A1` source block by 2 leaves the endpoint, Smith data and consumer unchanged
but doubles the leverage exactly.  Hence no integral invariant already
computed can identify the displayed Euclidean Gram with the weighted T2
Gram.  Gate I remains open at this explicit based-map/metric interface.

## 24. Gate G arbitrary-resolution all-order coherence (2026-11-26)

`T4-ARBITRARY-RESOLUTION-HASSE-PROLONGATION-THEOREM.md` removes the need to
construct higher coherence separately for each relation resolution.  For
every polynomial matrix `A`, define

```text
J_k(A)_(r,b)=binom(r,b) delta^(r-b)(A),  0<=b<=r<=k.
```

The binomial convolution and Leibniz rule give the exact functorial identity

```text
J_k(A)J_k(B)=J_k(AB).
```

Thus every fixed finite free resolution prolongs to every Roy jet order and
all adjacent square-zero/coherence identities hold automatically, even when
the relation ideal is not tangent to the Roy derivation.  For a fixed
relation model and node size `M`, its column-height cost is
`O_p(k log(M+1)+k+log(k+1))`; with `k<=N^(32/25)` this is `o(N^(27/20))`.

This closes arbitrary fixed-resolution, all-order coherence algebraically,
but not Gate G.  Integral saturation, BIR/FFR applicability, totalization
with jointly growing production/four-face cutoffs, and the T2 metric remain
open.  The finite `k=2` Koszul endpoint remains the only current same-matrix
Smith/consumer instance.

## 25. CRC-6 joint-growth column-height closure (2026-11-26)

`T4-JOINT-GROWTH-HEIGHT-LEDGER.md` proves for the actual coefficient-Toeplitz
columns

```text
||Phi_col||_1 <=(R+1)(B+1)^E 2^((M-1)B)
                  max(1,M+E-2)^R.
```

Under the fixed Roy scaling, the logarithmic column-height exponent is
`max(s1+t1,s0,t0)=32/25<u=27/20`, with margin `7/100`.  Fixed-relation
Hasse blocks and Spencer return coefficients add only logarithmic terms.
Thus CRC-6 per-column smallness is now subcritical under joint cutoff growth.

The same ledger proves why ambient determinant methods cannot be used.  The
raw Hadamard exponent is `107/25`, and charging every collar cell gives
`157/50`, both above `u`.  Since `t0<s0`, the actual asymptotic family has
`q<E`; it never lies in the fixed-`E` stable-collar range.  Gate I therefore
still requires literal based bulk cancellation and primitive rank-one T2
leverage; no Hilbert-rank multiplier is admissible.

## 26. Finite actual T2--T4 controlled isogeny (2026-11-26)

`T4-ACTUAL-FINITE-CONTROLLED-ISOGENY.md` constructs the first explicit
`S,T` comparison on the actual finite endpoint.  In the constant-`K` split,

```text
M=diag(a1,R),       C=0,
T M=D_T2,fin S,     T=I.
```

Each of the 18 production labels carries the same `6x6` source block with
determinant and inverse denominator `3`, forward/inverse one-norms `10/4`.
The constant-augmented diagram commutes exactly, the induced rank-one
quotient index is `3`, and the finite raw T2 coefficient metric gives

```text
lambda_T2(E)=32317/2337,
Gram_pull(Q_actual)=96951/779.
```

The transverse full-source determinant `3^18` is not a rank-one charge.
This closes the finite raw coefficient-metric comparison, not CRC-7.  The
finite coefficient-evaluation row is supplied separately below; the
all-window weighted/Birkhoff Gram, arbitrary-relation descended evaluation,
endpoint and general coupling `C_N` are still absent.  Gates I/J remain open.

## Gate G all-order Hasse totalization boundary (2026-11-26)

`T4-ALL-ORDER-HASSE-TOTALIZATION-METHODOLOGY.md` proves the formal all-order
layer.  The block construction

```text
J_h(A)_(r,b)=binom(r,b)delta^(r-b)(A)
```

is an integral functor: `J_h(AB)=J_h(A)J_h(B)`.  Hence every syzygy in a
fixed based free resolution prolongs coherently to every jet order.  For
genuine production and relation chain complexes, their Koszul-signed tensor
totalization is square-zero.  A literally common based bulk then splits as
`Cone(id)` with an integral contraction of norm one, so neither Betti count
nor Hilbert rank enters its height.

The actual all-`q` Spencer labels supply only the required support condition:
collar and bulk are separated by the invariant `s-k` and are both forward
closed under the displayed successor.  That successor alone is not the full
four-face differential.  Gate G therefore still requires two exact
suppliers: BIR-Hasse strictness for saturated finite truncations of the fixed
relation resolution, and FFR-Hasse adjacency proving that the complete
signed four-face production differential has the literal based direct-sum
bulk decomposition and the same cyclic/evaluation/metric consumers.  Formal
functoriality does not close either integral statement; Gate G remains
`partial`.

## 27. Finite actual evaluation-row intertwining (2026-11-26)

`T4-ACTUAL-EVALUATION-ROW-INTERTWINING.md` supplies the evaluation field
which was missing from the finite actual comparison.  On production target
labels `(t,j,r)`, fixing `(u0,j0,r0)` gives the coefficient row

```text
lambda[(t,j,r)]=u0^t 1_((j,r)=(j0,r0)).
```

Direct substitution into the exact `Phi_q` formula identifies every column
value.  For the actual packet, `(u0,j0,r0)=(3,0,0)` sends the primitive
constant to `1`, vanishes on the 128-dimensional nonconstant four-face
target, and obeys `lambda_T2 T=lambda_actual` for the explicit `T=I` finite
controlled isogeny.  Its coefficient height is `O(q+A)`.

This closes only the finite evaluation-row interface.  Descent through an
arbitrary relation normal form, compatibility with a nonzero all-window
coupling `C_N`, and the weighted/Birkhoff metric remain open; CRC-6/7 and
Gate I are not closed.

## Gate G BIR--Hasse controlled-contraction boundary (2026-11-26)

`T4-BIR-HASSE-STRICTNESS-AUDIT.md` refines the first missing supplier. The
naive demand that every derivative of one monic Rees/Schreyer basis remain a
monic Groebner basis is false and unnecessary. The exact sufficient datum is
a shift-correct finite-window identity on the original lattice

```text
dH+Hd=D_p^L(id-i pi).
```

Hasse functoriality lifts this identity with the same `D_p^L`; neither jet
order nor Betti rank multiplies the clearing exponent. The theorem also
requires derivative-stable support (or an explicit order-dependent halo), a
saturated normal-form projection, and either lowest-jet evaluation or a full
conormal augmentation.

Three exact counterexamples show these hypotheses are necessary: the
derivation `x^2 d/dx` leaves every fixed degree window; ignoring the shift in
`S(-1)->S` creates a spurious kernel; and componentwise jet evaluation of
`J_1(x)` at zero is not an augmentation. Moreover, annihilating each Hasse
graded piece by `D_p^L` alone permits the sharp total exponent
`D_p^(L(h+1))`, whose current scaling is supercritical. A one-copy chain
contraction or equivalent Bockstein splitting is therefore mandatory.

The principal prime `(x)` passes all checked shifted windows and a model
controlled contraction passes through jet order seven. The subsequent
existence theorem in `T4-BIR-HASSE-CONTRACTION-EXISTENCE.md` now constructs
the uniform contraction for the localized relation factor of every fixed
monic Rees/Schreyer package. Gate G remains `partial` at its identification
with the complete four-face bulk, integral descent and BIR-7 consumer, and
FFR-Hasse adjacency.

## Gate G connection-Hasse existence update (2026-11-26)

The missing localized relation-factor contraction now has a construction.
Monic standard-monomial division and recursive Schreyer division give a
graded deformation retract. On a shifted cumulative window of radius `T`,
one multiplication by `D^(L(T))`, `L(T)=O_p(T)`, clears all division maps.

Because this retract is coefficient-ring linear rather than polynomial-ring
linear, its correct prolongation uses the Roy connections and the Hom
derivation

```text
Delta(A)=nabla_out A-A nabla_in.
```

The connection-Hasse blocks
`J_h(A)_(r,b)=binom(r,b)Delta^(r-b)(A)` are functorial. They lift
`dH+Hd=D^L(id-i pi)` with the same `D^L`. Integral connections add no new
denominator; filtration degree at most zero preserves every shift-correct
window. The resulting bounds are

```text
L(T)=O_p(T),
log ||J_h(H_T)||=O_p(T+h log(T+h+2)).
```

Lowest-jet evaluation remains an augmentation and the normal-form projector
fixes the labelled constant. A positive-degree connection instead requires
an `hc` halo; and a naive homological-perturbation sum needs a separate
path-summability certificate, since filtration lowering alone can accumulate
quadratic denominator exponent.

This closes arbitrary fixed-prime controlled-contraction existence over the
fixed localization, conditional only on the already emitted monic
`t`-saturated Rees/Schreyer input. It does not identify the retract with the
literal complete four-face production bulk or provide primitive integral
descent and the BIR-7 snake consumer. Gate G therefore remains `partial`.

## 28. All-label conormal-content controlled isogeny (2026-11-26)

`T4-CONORMAL-CONTENT-CONTROLLED-ISOGENY.md` promotes the finite repeated
`U_6` block to every labelwise rank-one conormal role packet.  For a nonzero
coefficient row `c_lambda`, its content `g_lambda` is the exact determinant
and inverse denominator of an explicit Bezout completion.  The forward and
inverse one-norms are bounded by

```text
g_lambda(2H_lambda)^(r_lambda-1),
(2H_lambda)^(r_lambda-1).
```

For the full label family, operator norms take the maximum block norm and
the inverse common denominator is `lcm(g_lambda)`.  The product of contents
is only a transverse source determinant.  The induced primitive-constant
quotient index satisfies

```text
a_actual/a_T2 divides lcm(g_lambda),
```

and this quotient index alone enters the finite and Gram ledgers.  With
`T=I`, every supplied target evaluation row intertwines automatically; with
a supplied T2 Gram, the pullback is `S^T G_T2 S` and quotient Grams differ by
the square of that index.

The all-window upgrade requires literal labelwise factorization, nonzero
coefficient rows, separate control of any nonsplit `C_N`, an actual weighted
T2 Gram, and

```text
log lcm(g_lambda)
+max_lambda[log g_lambda
 +(r_lambda-1)log(2H_lambda)]=o(N^u).
```

Zero rows and cross-label mixing are not covered.  Thus this closes the
content/isogeny bookkeeping theorem but not its arbitrary-relation or
weighted-metric applicability; Gate I remains open.

## 29. Gate G FFR--Hasse joint-adjacency obstruction (2026-11-26)

`T4-FFR-HASSE-ADJACENCY-AUDIT.md` shows that the fixed-cutoff all-`q`
collar does not extend by zero padding to joint growth.  In the actual
production formula, the minimal colour-growth witness is

```text
q=0, M=E=1, R=0, B:0->1,
Phi[(0,1,0),(0,0,0)]=1,
```

and the one-mode ordinary-jet witness is

```text
q=0, M=1, E=2, B=0, R:0->1,
Phi[(0,0,1),(0,0,1)]=1.
```

Thus old source columns acquire nonzero components in new target rows when
`B` or `R` grows.  Projection compatibility is not a literal common based
subcomplex.  Moreover the current actual documents give the diagonal
Spencer arrow and four-face support, but not the complete signed incidence
matrices in the joint global bases; support and square-zero do not imply a
coordinate direct-sum splitting.

Gate G now has an exact FFR acceptance condition: emit both adjacent based
complexes with a common coordinate block whose differential is literally
the same and has no cross-block entries, or give a controlled integral basis
change restoring that form.  Then, and only then, its adjacent cone has the
norm-one contraction `H(a,b)=(b,0)`.  The same construction must preserve
the primitive constant, evaluation augmentation, BIR cyclic consumer, and
weighted T2 pullback metric.  No such joint-growing supplier is presently
available, so Gate G remains `partial` and Gate I remains open.

## Gate G joint B/R collar no-go and Schur replacement (2026-11-26)

`T4-JOINT-BR-TARGET-COLLAR-AND-SCHUR.md` computes the smallest bipartite
support collar of the actual production map. For every colour increase, the
new row `(s,B+1,0)` is nonzero on every old source `(s,m,k)`. Hence the
minimal closed collar contains all `(q+1)ME` old source columns and leaves
zero common source bulk. For `M>=2,B>=1`, ordinary-jet growth also reaches
every old source through the `m=1` new-row witnesses and shared old rows.

Therefore no enlargement of the standard coordinate target collar can
produce the desired joint-growing `Cone(id)` block. The replacement
production-map interface is to emit, for

```text
Phi_new=[[A,C],[B,D]],
```

low-height integer matrices `Y,Z` with `B=YA` and `C=AZ`. The corresponding
unimodular shears give

```text
L Phi_new R=diag(A,D-BZ).
```

Rational variants must emit their exact inverse denominators and identify
them with the same BIR cyclic consumer. The shears must also fix or transport
the constant, evaluation and actual T2 metric with subcritical bidirectional
norm.

This is an exact production-map condition, not a four-face complex theorem.
Complex-level cancellation still requires compatible shears in every chain
degree for the complete signed incidence matrices. Gate G remains `partial`;
the former standard-coordinate joint-collar route is now closed as a no-go.

## Gate G actual Schur-equation decision (2026-11-26)

`T4-ACTUAL-PRODUCTION-SCHUR-EQUATION-AUDIT.md` decides the proposed
production-map replacement on literal adjacent blocks.  At the actual
finite endpoint `(q,M,E,R,B)=(2,2,3,1,1)`, the old block is `16x18` of rank
`14`.  For either `B:1->2` or `R:1->2`, stacking the new target face raises
the rank to `18`.  Therefore `B=YA` has no rational solution.  If the source
is synchronously enlarged by one mode or one Euler order, `C=AZ` does have
an integral solution, but the same left-factor obstruction remains.

On the saturated sample `(1,3,3,1,3)`, rational solutions exist but their
exact minimum common denominators are `6` for colour growth and `24` for
ordinary-jet growth.  Their 2-primary parts cannot be identified with the
actual constant-line `Z/3Z` consumer.

There are exact eventual integral recurrences

```text
P_B(T)=product_(m<M)(T-2^m)^E,
P_R(T,U)=product_(m<M)(T-mU)^E,
```

but both require `B>=ME-1` or `R>=ME-1`.  In the selected joint scaling,
`ME~N^(97/50)` exceeds both cutoffs.  Moreover their exact row norms are

```text
product_(m<M)(1+2^m)^E-1,       (M!)^E-1,
```

whose logarithms are respectively of orders `N^(13/5)` and
`N^(97/50) log N`, both above `N^(27/20)`.  Thus the literal Schur route is
now closed for the current production family and height budget.  A
non-coordinate multi-degree contraction remains logically possible, but
requires the missing complete signed differentials.  Gates G and I remain
open.

## Gate E/H fixed-Schubert endpoint reduction (2026-11-26)

`T2-PLUCKER-CANCELLATION-ASYMPTOTIC-FRONTIER.md` replaces the ambient
45-term endpoint pairing by an exact graph-coordinate consumer.  If `t=B-1`,
`K` is the fixed kernel basis and `Z_B` is the final `8x2` graph, then

```text
C(t)G_t^(-1)K=diag(t^(-2),t)F,
closure != 0  <->  det(FZ_B) != 0,
```

for one fixed rank-two rational matrix `F`.  The fixed hyperbolic plane `W`
satisfies `FW=0`, so the terminal exterior functional kills both
`wedge^2 W` and `W wedge (ker Q/W)` and factors through the 15-dimensional
`wedge^2(ker Q/W)`.  In an explicit adapted rational basis it is exactly one
quotient Plucker coordinate `(0,1)`.

Thus the all-`B` endpoint problem is no longer an unspecified 45-coordinate
pairing: it is the nonvanishing and orientation of one fixed-Schubert
coordinate fed by the joint mode-colour coupling into that 15-dimensional
sector.  The old six-channel endpoint amplitude alone cannot close it,
because `F` annihilates that entire sector.  Quotient-chart transversality,
odd/even defect transport, the surviving leakage amplitude and reciprocal
height remain open; Gates E and H remain open.

The adapted fixed-`F` basis also gives an exact coordinate-closure no-go.
For the ordinary colour-frozen kernel transfer, the terminal coordinate
`(0,1)` has minimal backward support equal to all 15 coordinates of
`wedge^2(ker Q/W)`.  The upper-triangular kernel extensions do not enlarge
this backward closure because the terminal covector annihilates `W`.
However, in the complete `2+8` frame the actual colour generator couples the
terminal coordinate directly to both `Q wedge (ker Q/W)` and other quotient
Plucker coordinates; its repeated minimal backward closure is all 45
coordinates.  These are exact generic-support certificates over `Q(e)`, not
finite-sequence fits.

Therefore the fixed-Schubert endpoint does not belong to a closed scalar or
proper fixed coordinate packet.  A successful Gate E/H proof must use a
parameter-dependent noncoordinate bundle, moving Wronskian system, or a
non-simplicial quantitative cone, and still prove defect/recovery matching
and all-`B` transversality.  Gates E and H remain open.

For the ordinary colour-frozen bulk, the required noncoordinate bundle has
now been identified exactly.  In the constant three-block quotient flag the
two rows of `F` lie in the `C_3` and `C_1` dual blocks, so their exterior
product lies in a four-dimensional cross block with transfer

```text
C_1(e) tensor C_3(e).
```

The terminal section has semilinear Ore--Krylov ranks
`1,2,3,4,4,...`; two independent exact modular specializations prove that
four is the minimal `Q(e)`-rational invariant dimension containing that
constant section, allowing arbitrary rational poles.  This reconciles the
15-coordinate closure with a proper noncoordinate subbundle.  The full
colour generator does not preserve the four-bundle, so joint mode-colour
deformation, defect/recovery matching and endpoint sign control remain open;
Gates E and H are not closed.

The colour leakage from this four-bundle is now resolved at the fixed-flag
level.  Its first extension consists of `Q wedge C_1`, `Q wedge C_3` and
`wedge^2 C_1`, with exact ranks `2,2,1` and aggregate rank three.  The
associated-graded terminal block is `5I_4`, so the finite colour orientation
factor is `((j+1)/j)^20>0`.  The minimal fixed-sector extension has six
further layers and closes only at all 45 exterior coordinates.  Every new
layer has generator order at most zero, hence harmonic order `-1` after the
actual `1/j` colour factor in the joint bulk.  This gives a structured
triangular full-space filtration but no proper fixed-sector reduction;
moving graph cancellation, defect/recovery matching and all-`B` endpoint
control remain open.

The central interface has now been inserted into this filtration at exact
representative odd/even parameters.  The odd `B=5` defect and the even `B=6`
defect-plus-recovery define basis-independent exterior maps
`wedge^4 Q^10 -> wedge^2 Q^10` of rational rank 28.  In both cases every one
of the seven output layers has full row rank, and the terminal
`C_1 wedge C_3` sector is activated with rank four.  Thus the central map
does not kill the terminal bundle, but it also does not preserve any proper
initial filtration segment.  Canonical terminal pivot signs are positive in
the odd representative and negative after even recovery, with different
pivot charts; this is not promoted to a parity-uniform sign theorem.
Matching the full defect image, proving an all-parameter parity formula and
controlling its integral height remain open, so Gates E and H are unchanged.

The terminal rank question nevertheless has an exact all-`B` finite
reduction.  If `K_B` is the two-row compatibility space and `A_B,C_B` are
the two `C_1,C_3` target-row blocks, terminal rank four is equivalent to

```text
rank[K_B;A_B]=4,  rank[K_B;C_B]=4,  rank[K_B;A_B;C_B]=6.
```

This follows from the exact formula `ab-c(c+1)/2` for the wedge image modulo
`K_B`.  The parity-stable pivot charts observed exactly for `5<=B<=16` are
finite samples only: direct `Q(j)` construction of even the four target rows
exceeded the low-memory symbolic budget.  Fixed-frame coordinate
denominators, optimized lattice denominators and BIR consumer indices remain
three distinct quantities.  Thus the reduction narrows, but does not close,
Gates E or H.

The subsequent fixed-chart interpolation audit did not promote this to an
all-`B` theorem.  Safe circuit degree bounds for the odd/even `4 x 4` minors
are respectively `(906,378)` and `(1266,482)`, and for the `6 x 6` minors
`(1430,638)` and `(2150,846)`.  One odd `(0,1,6,7)` candidate of degrees
`(10,11)` agrees at 32 exact points and would be negative for every `j>=3`,
but the safe cross-multiplied degree is 917, so those samples do not certify
the identity.  A 73-point six-minor interpolation run exceeded 300 seconds
and was terminated.  This is recorded as a verification-gap certificate,
not a fixed-chart no-go; Gates E and H remain open.

A later low-memory odd-only audit found candidates for all three fixed
charts.  Their degrees are `(10,11)`, `(11,12)` and `(13,14)` and each is
strictly negative for `j>=3` if its identity holds.  Exact fitting on
`3<=j<=45` and holdout on `46<=j<=55` agree.  The exact frame determinant is
`4` and the four terminal inverse-frame rows are constant.  Replaced-column
tropical Cramer bounds reduce the cross-product degree gaps to `304,305,455`,
so deterministic evaluation still needs `305,306,456` points or an Ore
identity plus one initial value.  Neither is present, and the even branch was
not completed.  These remain candidates, not an all-`B` theorem; Gates E and
H remain open.

The odd central branch is now closed at terminal rank level.  For
`B=2j-1`, `j>=3`, sparse fraction-free bordered determinants of sizes
`24,24,26` prove the three fixed-chart formulas for `(0167)`, `(0189)` and
`(016789)`.  Every formula is strictly negative on `j>=3`, so the three
stack ranks are exactly `(4,4,6)` and the odd terminal projection has rank
four for every odd `B>=5`.  Each minor also has an explicit order-one Ore
identity and a nonzero value at `j=3`.  This does not cover even recovery,
full defect-image matching, optimized lattice denominators or BIR indices;
Gates E and H therefore remain open.

The even recovered branch is now closed as well.  For `B=2j`, `j>=3`, a
two-stage bordered block packages the first and recovery `20x20` relations
without forming either inverse.  Fraction-free determinants of sizes
`44,44,46` factor the charts `(0,1,2,6)`, `(0,1,2,8)` and
`(0,1,2,6,7,8)` with signs `(-,+,+)` and numerator/denominator degrees
`(18,21)`, `(17,20)`, `(28,31)`.  Each has asymptotic degree difference
`-3`; after `j=t+3` every factor is strictly positive.  Thus the even
recovered terminal projection has rank four for every even `B>=6`.
Combined with the odd theorem, terminal rank four holds for every `B>=5`.
Full image matching, seven-layer transfer, lattice indices and weighted
endpoint control remain open, so Gates E/H are not closed.

The odd terminal theorem also has a quantitative local metric form.  Its
three fixed minors satisfy the explicit lower bounds
`14336/(81j),17920/(81j),8960/(81j)`.  The exact rational degree ledger gives
stack entries `O(j^17)`, hence supported Cramer inverses `O(j^52),O(j^52),
O(j^86)`.  The actual `A=3` falling change has infinity-condition 32, the
constant kernel flag has condition 78, and the kernel weight plus colour
gauge contribute `8j^3*j^4`; the named local based comparison is therefore
at most `19968j^7`.  This closes polynomial reciprocal height for the odd
central interface, but not the global `WeightedTerminalEstimate`: even
recovery, the stabilized-source positive Gram and its pullback, full endpoint
energy, primitive lattice normalization and the CommonRoy bridge remain
open.  Gates E and H are unchanged.

The even theorem upgrades this local metric statement to both parities.
Its three recovered minors satisfy
`175/(29j^3),125/(29j^3),75/(29j^3)` lower bounds.  Together with the odd
theorem this gives the uniform local bound `75/(29j^3)` for every `B>=5`.
A deliberately coarse two-solve Cramer ledger gives even stack entries
`O(j^263)` and supported inverse `O(j^1318)`.  The falling/flag/weight/gauge
condition is at most `189696j^7`, hence the all-parity local weighted
reciprocal Pluecker height is `O(j^45)`.  This closes the central local metric
interface, not the global determinant-tower provider: the actual stabilized
Gram and pullback, cap-to-bottom energy, full defect-image matching and
CommonRoy bridge remain open.  Gates E and H remain open for those reasons.

## Gate G translated production defect replacement (2026-11-26)

The rational failure of `B=YA` has a fixed small quotient at the actual
endpoint.  In both the colour and ordinary-jet directions,

```text
rank_Q([A;B])-rank_Q(A)=4,
```

and four literal tail rows `E` give an exact augmented decomposition

```text
B=YA+WE.
```

Exhausting all literal four-row quotient bases and computing the row-Hermite
minimum denominator gives `8` in the colour direction and `1` in the
ordinary-jet direction.  Hence a signed four-face mapping cone may retain
these four-dimensional defect cells instead of demanding impossible row
containment.  The colour cell still has a genuine 2-primary obstruction and
cannot be charged to the existing `Z/3Z` consumer.  Cancellation across all
four faces, general-window rank control and subcritical based height are not
proved; Gates G and I remain open.

The rank four is specific to this `q=2` endpoint.  On the complete subfamily
`M=2,E=3,R=B=1`, the exact formulas are

```text
rank A_q=4q+6,  dim ker A_q=2q,
rank defect_B=rank defect_R=2q.
```

Two local source relations and all their `s`-translates generate the kernel;
the literal colour and jet defect families have quotient minors `24^q` and
`(-4)^q`.  Thus the scalable object is a width-two translated defect packet,
not one fixed four-dimensional cell.  The natural local face change
`[[-1/2,1/4],[-2/3,2/3]]` is nonintegral and carries both 2- and 3-primary
denominators.  A complete signed complex must cancel or explicitly charge
these repeated local cells without multiplying a denominator at every
translation.

## Gate G translated defect other-face audit (2026-11-26)

`T4-TRANSLATED-DEFECT-FOUR-FACE-AUDIT.md` tests the missing mode-growth and
Euler-order-growth faces on the same two local relations.  For the literal
synchronized production blocks, a source lift would have to solve
`Cw=0,Dw=-Bz`.  At `q=1` the mode/B coefficient and augmented ranks are
`6/8`, while the Euler/R ranks are `4/6`; explicit integral left
annihilators retain the full determinants 24 and 4.  Thus neither square
admits a rational source-face lift, and the literal four-face differential
cannot satisfy `d^2=0`.

There is nevertheless a stronger integral replacement than inverting one
target face.  Keeping the common abstract relation cell gives
`J0=[H_col;H_jet]` with maximal minors
`24,6,16,12,16,-4` and Smith form `(1,2)`.  Translation produces a
bandwidth-two lower block Toeplitz map `J_q`.  An explicit integral
polynomial Bezout left inverse of degree two proves
`K_q J_q=2I_(2q)`, while reduction modulo two has rank `q`.  The left
inverse has fixed bandwidth and coefficientwise row norm at most `39838`,
and column norm at most `16641`, independent of `q`.  Therefore, for every
`q>=1`,

```text
SNF(J_q)=diag(1^q,2^q).
```

The torsion exponent is exactly two and does not accumulate, although the
torsion rank is `q`.  The abstract cell is still not a literal based
production source face.

A subsequent minimal-enlargement audit repairs the source face without using
that abstract cell as a column.  Inside the first solvable genuine-label
pools, the B face needs exactly 9 of 12 new Euler-order columns and the R face
exactly 13 of 18 new mode columns.  Their ranks/SNF are respectively
`9/(1,1,1,2,2,4,16,32,96)` and
`13/(1,1,1,1,2,2,4,4,4,4,8,8,24)`.  Translating the templates and closing
under Spencer return forces only the boundary label `(0,0,3)`, giving 22
added columns at `q=1` and `15q+8` thereafter.  The exact attachments satisfy
`P'_face S_face=0`, so the literal two-step mapping cone has `d^2=0`, source
bandwidth one, common denominator 96, and q-independent row/column `l1`
bounds.  The original synchronized cutoff remains a rational no-go; the
repair is a larger literal production subcomplex.  Gate G remains partial at
arbitrary relation/cutoff integration, BIR/FFR consumers and the T2 metric,
not at this fixed-packet source-face square.

This is now an all-`q` theorem rather than a finite regression claim.  The
two relative source profiles have sizes `14` and `8` with intersection `7`,
so their translates contain `15q+7` labels for `q>=2`; Spencer return adds
only the left-boundary label `(0,0,3)`.  The literal formula
`W[(r,m,k),(h,a)]=W_local[(r-h,m,k),a]` for `r-h in {0,1}` is lower
block-Toeplitz of bandwidth one.  Since every production coefficient depends
on source/target degrees through `t-s`, the local identity translates without
wraparound and sums to `P'_q S_q=0` for every `q>=1`.  The exact lift
row/column norms are `47/32,33/16` on B and `18,85/2` on R.  For the full
attachment they are `6 (q=1) or 8 (q>=2),449/24` on B and
`33/2 (q=1) or 18 (q>=2),119/2` on R;
clearing by the common denominator `96` gives respectively
`576 or 768,1796` and `1584 or 1728,5712`.

The determinant-line follow-up uses the single integral object
`C_f,q=96S_f,q`.  Its Euclidean Gram is an explicit `2x2` block
tridiagonal Toeplitz matrix, and disjoint per-cell row blocks prove that its
minimum-norm inverse has `Theta(1)` growth.  Exact Smith regressions give
`diag(1^q,48^q)` on B and `diag(24^(2q))` on R (`q<=4`; the R formula has an
all-`q` primitive-block proof, while the B all-`q` Smith reduction is not yet
claimed).  This does not close CommonRoy: the attachment has rank `2q`, no
distinguished constant/evaluation consumer, and the standard literal-label
metric, whereas the T2 terminal object is the rank-four
`V_2^* wedge V_3^*` bundle with weighted coefficient/falling metric.  The
only rank match at `q=2` is accidental; no based intertwiner or Gram pullback
exists in the current data.

The minimal consumer augmentation has also been decided.  The constant must
augment the next differential, `P_hat'_f,q=[P'_f,q|-E_(0,0,0)]`, rather than
the attachment `S_f,q`.  Both B and R admit explicit integral preimages of
this primitive constant, of `l1` norms 171 and 269, supported already in the
`q=1` packet.  Hence for every `q>=1` their constant-image ideal is `Z E`
and the oriented generator is `a=1`; adjoining `-E` leaves all Smith factors
unchanged.  The existing actual T2 endpoint consumer has constant-image ideal
`3Z E_T2`.  A based augmented map fixing the scalar coordinate must preserve
this positive generator, so `1 != 3` is an exact Smith obstruction before
metric comparison.  The valid fallback is to split the primitive T4 constant
pair, compare the reduced nonconstant complex to raw T2, and retain the T2
`a=3` consumer as a separate block pending the extension and Gram-pullback
maps.

The reduced split is now explicit for every `q`.  Integral source changes give
`P'_f,q U_f,q=diag(1,R_f,q)` and
`U_f,q^(-1)S_f,q=(0,S_f,q^red)`, with q-independent
constant-coordinate condition bounds.  For the coefficient-evaluation node
`(u0,colour,jet)=(3,0,0)`, integral source and target shears put both
evaluation rows in the form `[1,0]`; their largest coefficients are
`3^(q+2)` on the target and `3^q` on the source, so their logarithmic height
is `O(q)=o(N^(27/20))` under `q<=N^(6/5)`.  This closes the literal all-q
constant/evaluation reduction, but not arbitrary-relation descent, a
same-actual-endpoint chain map, or the weighted T2 Gram.  Gates G and I remain
open at those interfaces.

## Gate I all-window T4 split-kernel refinement (2026-11-27)

For the actual labelled conormal/four-face endpoint, the constant-row
certificate is now uniform in every production window `q>=0`.  One fixed
six-label vector gives `M_qz_q=3E_q`; writing `c_q=3u_q` gives
`u_q(z_q)=1`, `B_qz_q=0` and the inclusion-natural bounded basis

```text
B_q=[0|B_q'],                 M_q=diag(3,B_q').
```

Equivalently `P_q=I-z_qu_q` is an integral projection onto the common bulk;
`P_q-I` has exactly 40 nonzero entries and maximum coefficient nine,
independently of `q`.  Thus this T4 conormal-totalized family has exact
`a_q=3`, `Dopt_q=1`, common finite determinant-line bulk, and standard
block-orthogonal volume ratio three.  The result is pointwise simultaneous
for every finite lowering/enlargement already defined on `B_q'`.

This does not close Gate I.  The selected-Roy AFREC exterior-chart source has
not been identified with this conormal-totalized source, the separately
declared Roy lowering algebra has not been transported, and the unknown T2
weighted Gram may contain constant/nonconstant cross terms.  The all-window
SKI therefore removes return/localization growth inside this T4 family but
does not supply `UniversalActualSaturatedEndpoint`, the same-object weighted
Gram pullback, or `WeightedTerminalEstimate`.

## A2 precision-four closure boundary (2026-11-27)

The failed 119-state parity transfer has a minimal 133-state extension which
is coefficient-closed over `F_2[q]/(q^5)` for every order.  This proves the
transition clause of coefficient-aware `ExpandedBoundaryClosure(4)`.
It does not prove `BinaryDoubleHasseStrictness`: the four 665-dimensional
binary coefficient lifts have ranks only `22,48,46,35`.  Precision-five
anchors, a genuine 133-state output, and the exact return identity have now
been constructed.  The former 84-state output fails in degree four.  More
decisively, residue two has `T_2x=qx`, anchor output `q^4`, and first returned
output zero modulo `q^5`; fixed precision-five all-order nonvanishing is
therefore false.  Precision at least six or a renormalized valuation
recurrence is next.  An integral/2-adic saturated lift is also still required
for `TwoPrimaryPrimitiveContent`.  Thus this A2 advance does not change the
`Gate I = OPEN` or `Schanuel = NOT PROVED` verdict.

## Gate I filtered-lowering and weighted-object correction (2026-11-27)

The primitive linear-prime endpoint cannot have the formerly requested
tangent-lowering-stable returned complement: its returned collar has a unit
predecessor, producing a nonzero connecting class in `K/K_0` after every
localization.  The valid replacement is a two-step filtered triangular SKI.
Its associated-graded common bulk is exact and its one-time leakage
denominator divides the already subcritical pure constant value.  The open
field is now the typed totalization of this extension with the Spencer and
four-face companions, not a better invariant complement.

On the weighted side, the raw coefficient metric has a uniform all-window
terminal energy in `[9/2,198]`, so its cross terms create no growing raw
height.  It is not the seven-layer metric.  The raw-to-Pluecker map is
quadratic and cannot be a linear Gram pullback on the raw source.  Its
universal integral linearization through `Gamma^2` is now explicit and
denominator-free; what remains is the actual T2 vector-state map, a based
T4-to-divided-square comparison and a positive transverse complement.

## A2 variable-precision correction (2026-11-27)

At precision six the residue-two actual orbit satisfies
`x_(14+4j)=q^j x_14 mod q^6` for every return, and the normalized `q^5`
coefficient of `H_22` is nonzero.  General 133-state cutoff-five closure is
false, although the five external states vanish on this orbit at the retained
precision.  The renormalized lift is not stationary in the next residual
degree.  Therefore no fixed precision can supply the required all-order
nonvanishing under the observed positive valuation drift; the next target is
a variable-precision leading-form recurrence.  `BinaryDoubleHasseStrictness`,
Gate I and Schanuel remain open.

## Gate I simulated-multiplicity refinement (2026-11-27)

Multilevel theta lifting need not exceed the ordinary derivative order at one
point.  Its valid replacement is a filtered determinant theorem: independent
alternating conditions on distinct associated-graded quotients accumulate
valuation under a block-triangular return, and an exact based return preserves
the same positive CommonRoy integer `a_N`.

If `a_N|D_fin(N)` and the cumulative returned inequality at each prime is
`v_p(c_p a_N)>=G_p`, the necessary common-certificate inequality is

```text
sum_p max(G_p-v_p(c_p),0) log p <= log a_N <= log D_fin(N).
```

This is the acceptance test for crediting simulated multiplicity.  Separate
same-prime scalar inequalities may not be summed without a prefix/determinant
identity, and the endpoint Smith, return denominator and terminal Gram are
charged once on the totalized object.  The abstract theorem and a finite
filtered model are verified.  The actual relation-attached theta/Dwork
kernel, all-window independent quotient packets, prefix nonvanishing,
face-to-Weyl return and weighted same-object consumer remain open, so Gate I
is not closed.

The primitive Weyl--Spencer cells cannot be counted as that theta gain.  Their
formal filtered blocks have unit Smith content, and their complete images at
the evaluation-compatible endpoint are zero.  They are coherence data only;
positive simulated multiplicity still requires a separate nonunit operator
with active prefix nonvanishing and the same-`a_N` return.

The actual T4 family now supplies a nontrivial test case: its growing graded
restriction is `3I_r` and has cumulative three-adic determinant valuation
`r`, while retaining `a_q=3`.  The present scalar evaluation collapses this
packet to rank one, so the cumulative determinant cannot reach the CommonRoy
integer through that consumer.  A same-object higher-rank or multi-node
evaluation is required and must pay its determinant and height once.

On A2, the first-Bockstein map is now proved to be an anti-identity for every
`n=4d+2`, `d>=4`, by a closed period-four dual and finite block-state
induction.  This proves the `rho=2` binary leading coefficient for all
returns.  A separate rational all-`n` calculation proves
`ord_q^Q H_n=mu_n` for every `n>=7`, with Bockstein determinant `+/-81`.
The remaining three binary residues are now closed as well: constant-layer
nullities are `0,0,2`, and the residue-three first Bockstein is the
anti-identity.  Exact checks close `n=7,...,15`.  Hence rational/binary
equality holds for every `n>=7`, strictness holds at `n=3,4` and every
`n>=6`, and the singular `n=5` second page closes
`TwoPrimaryPrimitiveContent` for every `n>=3`.

Multiple coefficient-evaluation nodes do restore the T4 packet's exterior
rank, but the interpolation identity charges the same Vandermonde determinant
needed to return.  Dividing removes its extra valuation; retaining it creates
a new resultant certificate rather than the rank-one `a_q`.  At full
geometric-node scale its determinant and row-height exponents already exceed
the Roy smallness exponent.  Gate I therefore needs a genuine once-paid
theta-style exchange/return identity, not raw interpolation.

No existing high-rank consumer fills this role: AFREC has incompatible fixed
labels/rank, T2 carries one determinant line, and conormal coordinates lack
Roy-small arithmetic evaluation.  Gate I now explicitly requires a
`GradedAlternatingRoyConsumer` with its own nonzero integer determinant,
Smith/resultant return, weighted Gram and net product-formula inequality.

The RH model sharpens the required return.  A valid T4 migration must supply
integral prefix identities of the form
`Z_(v,b)K^[b]=3^P_v(b)K^[b]y_v`, charge the explicit price once at the prefix,
keep the terminal Gram high-rank, and factor it without inverting the gain
matrix.  This `T4IntegralPrefixReturnProvider` is now the minimal constructive
Gate I target; no current production correspondence supplies it.

Changing to Newton/binomial coordinates does not supply that provider.  The
unitriangular evaluation basis is an over-lattice whose top-exterior index is
the same Vandermonde determinant; existing divided powers belong to different
labels and cannot pay it.  Unramified unit-separated nodes can eliminate the
local three-adic Vandermonde valuation, but still require a global field,
trace/norm and high-rank weighted consumer on the same endpoint.

The unramified branch is now algebraically explicit.  Degree
`f=ceil(log_3 r)` suffices globally, with 3 inert and unramified, and the
selected T4 matrix has exact valuation `v_3(det(3V))=r`.  Its discriminant,
node and norm-resultant heights are subcritical candidates in the optimistic
selected-packet ledger.  Restriction of scalars nevertheless returns the new
certificate `3^(fr)Norm(Delta)`, not `a_q=3`; all-conjugate Roy smallness and
the same-object weighted T2/`Gamma^2` Gram are also unproved.  Gate I still
requires UUN-4 through UUN-8, not merely local unit separation.

The selected UUN Gram is now explicit and positive, with determinant
`Norm(Delta)^2`, and extends integrally to the full literal T4 source.  Its
same-object analytic attachment fails: `F(U)=U-3` proves that vanishing at
the declared node gives no control at another algebraic node or conjugate.
The finite `Gamma^2` analytic image also has rank one; taking one copy per
grade would require a new actual assembly map.

A better algebraic consumer stays at node three.  The production-Hasse matrix
`C_r[k,s]=binom(s,k)3^(s-k)` is unimodular and turns the literal packet into
a rank-`r` determinant `3^r`.  The full raw production matrix satisfies the
mixed exchange `D_h Phi=sum_i J_(h-i) Phi A_i M_m^(h-i)`.  This closes raw
prefix-exchange algebra without Vandermonde repayment, but not the RH-type
single scalar prefix identity.  The determinant is a new top-exterior
certificate and the rows are production/Rees jets rather than currently
typed Roy jets.  The raw/coefficient-jet `r` columns are now proved;
arbitrary-relation totalized attachment and IPR-7 remain open.

The analytic attachment audit makes the first failure exact.  Production
`U` is not the Waldschmidt disc variable; positive production-Hasse and
ordinary Roy-jet rows have disjoint target support.  For the relation
`V-U^2` at `(3,9)`, the positive Hasse row evaluates its derivative to `-6`
and therefore fails the dual relation-boundary equation.  A split four-face
retraction preserves this defect.  The next analytic object must be a dual
conormal/four-face completion, not an untyped Cauchy estimate.

The `Gamma^2` direct sum can be saturated explicitly: divide each visible
line map by its content and use a Bezout row.  This gives an integral chain
map, primitive constant, `lambda(E_s)=3^s`, a positive transverse Gram and
one fixed controlled-isogeny exponent.  Thus scalar attachment is closed on
the repeated-line packet.  Folding it into actual T2 coordinates still has
rank at most two versus the rank-28 central defect.  The remaining provider
is a same-object 28-direction saturated rotation/return with the full
endpoint and weighted metric.

The dual conormal equation itself has a canonical formal solution.  With
`M_f` the divided-Hasse relation matrix, adjoining `[M_f;I]` gives cocycles
`H_k=(e_k,-e_kM_f)` at every prefix and across the split faces.  But this
graph cannot be a same-object realization: its cokernel is the ambient jet
lattice, and it erases the old relation Smith data (the parabola factor `6`
becomes graph units).  A homology-preserving correction would force
`eM_f=0`.  The active replacement is `FirstInfinitesimalConormalReturn` on
the genuinely thickened endpoint with conormal layer `I/I^2`; mixed exchange
must then prove that the right-action inputs `A_k z_s` are one Roy-small
family and that the extra layer returns with its Smith and weighted costs.

The raw multi-auxiliary supply has now been separated from this endpoint
problem.  One Waldschmidt affine fibre contains
`N^(9/5)-O(N^(17/10+o(1)))` independent integral polynomials, all individually
Roy-small, so the required `r<=N^(33/50+o(1))` columns exist before descent.
Their survival through the genuine coefficient-jet map is now forced by an
explicit operator-Vandermonde block; its inverse wedge cost has exponent
`rho+t1<=63/50<u`.  The full raw Roy node-by-jet sampling is also rationally
injective by the extended-Chebyshev zero theorem.  The active Gate is now
`TotalizedRestrictedRoySurvival` for the later map `q_T4` into the literal
relation/conormal/four-face endpoint, including its integral content,
weighted angle, analytic minor and arithmetic return.

There is nevertheless a strict theta-style route around the dimension
obstruction.  A completed depth-`N^rho` Hasse/conormal endpoint with rank
`min(N^(9/5),N^(6/5+rho))` beats the exceptional codimension
`N^(17/10)` precisely for `rho>1/2`; the current `rho=33/50` clears this
threshold.  For the explicit principal map, operator-Vandermonde minors now
prove `rank Theta_H=min(H,B+1)(A+1)` with the required shifted cutoff.  Thus
the principal `ActualThetaJetEndpointRank` field is closed.  Repeating one
endpoint still does not count, and the result has not been installed in the
literal all-prime four-face totalization.  Normal-Hasse return, Smith content
and the weighted rank-28 return remain separate Gate I fields.

In the principal model the required thickened rank law itself is now exact:
`(f^k)/(f^(k+1))` is a copy of `S/(f)`, and a monic bidegree box has quotient
rank at least `(D0+1)min(D1+1,hd)`.  The current exponent is `9/5`, above the
short-space codimension `17/10`.  But the return `S/(f^h)->S/(f)` kills every
positive conormal layer.  Therefore the new directions may all disappear
when one returns to the original certificate.  Gate I needs
`HigherInfinitesimalConormalReturn`, an all-depth actual endpoint and
Smith/exterior/weighted return; thickened rank growth alone is not credited
as original endpoint survival.

For the parabola principal model, the algebraic return can be improved from
projection to moving transport.  Translation `U->U+t` carries `f=V-U^2` to
`f_t=f-2Ut-t^2` and gives an integral prefix-compatible isomorphism between
the static and moving depth-`h` thickenings, with inverse translation by
`-t`.  It preserves relation Smith data and records the `-6` first conormal
velocity.  The open theorem `MovingInfinitesimalHasseReturn` is the literal
T4/four-face, Roy-small and weighted-exterior realization of this transport.

An alternative synchronized tuple
`(6/5,2/3,41/30,41/60,11/8;rho=2/3)` is fully Roy-admissible and gives a
theta margin `7/60`, but its narrowest cost margin is `1/120` and its depth
must share the exact normal cutoff.  Since the old tuple already has the
explicit principal invariant-jet rank theorem, this alternative is retained
as a backup and is not a canonical parameter migration.

The actual post-frame Pluecker lines for `B=5,...,32` have ambient rank 28,
with layer ranks `(4,9,9,13,5,4,1)`.  This does not supply a fixed-defect
provider: the fixed `K_5/K_6` identity fold is a strict no-go.  The finite
Pascal package `MovingDefectJetReturn` remains conditional on the typed map
`J_s:Z p_(5+s)^prim -> r_s(F_T2(B_*))` in one fixed complex.

The formal adjacent-residual T2 assembly proves abstract rational
independence and positivity, but it fails as an actual moving-chain
replacement.  Different `B` values define different full complexes, the
changing-mode map is not integral on the standard lattices, and the proved
cumulative bound `O(q^2 log q)` has exponent `12/5>u=27/20`.  Therefore
the rank-28 evidence is not yet an RH-style same-object simulated
multiplicity system and does not close Gate I.

The current literal first-conormal `q_T4` endpoint is ruled out: for every
window its totalized `H_0` is
`Z^2 direct-sum (Z/3)^(4q+5) direct-sum Z/6`, so its third exterior power
vanishes.  Evaluating first and then increasing Hasse order still has fixed
free rank.  Gate I requires a depth-growing nonreduced thickening before
evaluation.

The fixed-window nonreduced replacement now has verified capacity:
tensoring with `Q_H=R[U]/(f^H)` gives
`H_0=Q_H^2 direct-sum Q_H/2Q_H`, and one literal `Q_H` row primitively
contains the whole monic Hasse flag.  This does not close Gate I because the
production map has zero projection to that row.  The nonzero flag injection
is an external augmentation, and the row is not adjacent-window natural.
The earliest attachment field is
`MISSING_RAW_TO_TOP_ZERO_ROW_AUGMENTATION`.

Returned-face control is now exact on the restricted moving flag.  In the
moving basis the returned coefficient operator is zero, the primitive
constant and vector Roy readout are preserved, and the co-moving scalar
augmentation commutes.  The static basis cannot replace it: for the
parabola at `(3,9)`, `[f]` returns to `6[1]`, and the split four-face retract
preserves that obstruction.  The literal endpoint must explicitly emit the
moving connection or a new non-product face coupling.

The T2 weighted interface must grow with the flag.  The first rank-two
cross-cutoff correction becomes rank `2H` on `H` layers, so a fixed scalar
rank-two residual is impossible; the restricted `W_H^2` has the right rank
`2H` inside the full rank-`2dH` object `Q_H^2`, but is not an actual T2
chain.  External block-diagonal line Grams do not become the
single actual metric, and no pairing `lambda(xy)` is positive definite on
`Q_H` for `H>=2` because `f^(H-1)` is a nonzero square-zero vector.  The
next accepted record is `DepthGrowingActualExteriorResolution` with an
actual transverse metric, central/bottom nonvanishing and the same
arithmetic return.  Its prospective `O(H log N)` cost is subcritical; the
object-level construction remains open.

The Hasse operator itself cannot silently supply the missing arithmetic
return.  Its exact Smith factors are `3^j j!` repeated `A+1` times, and the
least universal integral extraction of the original constant is `(H-1)!`.
The explicit extraction row has subcritical height at the current
parameters, but it is only a controlled isogeny.  Full rank, primitive
input and nonzero resultant still need not generate the unit ideal; the
example `(V,3V+4)=(V,4)` already forces extraction content four.

Gate I therefore adds the field `ConstantCertificateExtraction`: for the
same moving output tuple, compute
`delta(q)Z=(q_0,...,q_(H-1)) intersect Z` and prove either `delta(q)=1` or
`delta(q)|C_N` for the already fixed CommonRoy integer, with an explicit
Bezout/Sylvester--Smith or norm-adjugate row of logarithmic height
`o(N^u)`.  Rank independence and the affordable factorial multiplier do
not by themselves close this field.

The earliest raw-to-top-row equation is now solved at the finite-model
level.  The naked product fails because `Phi_2D_S` has rank four on
`ker Phi_2`, with Smith type `(1,2,2,2)`.  Adding the minimal five target
coupling rows and one unit source collar gives a primitive boundary
`B:Z^19->Z^21` whose cokernel is exactly the two top rows.  Its integral
left inverse produces `T=BSL`, so the fixed-window `Theta_H` attachment is
strict and horizontal after tensoring with `Q_H`.

This is not an all-window multiplicity provider.  Each old top class becomes
an integral boundary in the next collar and has persistence length one.
Gate I may use one fixed maximal window, but may not sum these classes over
windows.  It still requires `ActualT4MinimalCouplingRealization`: identify
the five target rows and one source collar with genuine relation/conormal
and four-face cells, match their connection to the moving frame, and attach
the same weighted T2 and arithmetic return.

Random analysis may close the constant-certificate field only through the
typed record `RoyShortUnitIdealSieve`.  It must use at least three actual
outputs, establish local admissibility and modular equidistribution of the
same Roy-short lattice, control the large-prime common-root tail uniformly
as all dimensions grow, and emit a Bezout row of height `o(N^u)`.  The
uniform-model estimate `O(p^(1-m))` for `m>=3` explains why the route is
plausible, but it is not evidence that the actual output lattice passes the
local tests.  Until these fields are proved, stochastic selection does not
imply `delta(q_N)=1`.

The local operator calculation is now closed but does not close the sieve.
The full Hasse image is locally admissible at every prime, with universal
witness `(q_0,q_1,...)=(V,1,...)`, and the good-prime bad probabilities are
summable for `H>=3`.  The actual Roy-short span may nevertheless have the
rational common factor `V`: the corresponding bad subspace has codimension
exponent `33/50`, while the current short-space codimension allowance is
`17/10`.  Therefore `RoyShortRationalCommonFactorAvoidance` is the earliest
new Gate I field, before modular equidistribution or a large-prime Ekedahl
tail can be credited.

`ActualT4MinimalCouplingRealization` is now an exact label gate rather than
a rank question.  The all-`q` Smith-coordinate repair uses the sharp
`2q+1` target rows plus one source collar and leaves two free channels.  No
existing declared cell owns it: the split-face block is zero, the global
resolution annihilates the production kernel, the graph-conormal arrow is
one total degree too high, and the closest labelled tail retains
`(Z/2)^(q+1)`.  Gate I requires a new label-local
`Gamma_q:P_1 tensor F_0->E_0` with square-zero continuation and the same
moving, weighted and arithmetic interfaces.

Even a successful unit-ideal sieve does not close
`ConstantCertificateExtraction`.  Generic Bezout completion costs
`A log H`, and the explicit unit-ideal family `(V^A,HV-1,...)` proves this
factor sharp despite monicity and a unit resultant.  With the current
output-height exponent one, the completion exponent is `11/5>27/20`.
Gate I therefore requires `RoySmallUnitIdealWithShortCompletion`: the same
selection theorem must emit a supported based Bezout row of subcritical
height and identify it with the fixed CommonRoy class.

The algebraic part of `ActualT4MinimalCouplingRealization` is now closed on
an explicitly enlarged endpoint.  The label-local `Gamma_q` uses the
minimal `2q+1` unit coordinate rows, one collar leaves exactly two free
channels, and strict adjacent chain maps have bounded width and coefficient.
The standard tensor continuation is square-zero.  Gate I must not identify
this with the old endpoint; it must use the newly declared cone and still
prove on that same object the moving Roy attachment, weighted T2 exterior,
evaluation, and arithmetic return.

The actual origin filtration closes the unit-ideal branch negatively.
Throughout the active range `(D^hP)(0,1)=0`, while modulo two the translated
constant satisfies `q_h(0)=(D^hP)(0,3)=0`.  Therefore every actual output
ideal is contained in `(2,V)` and `delta(q)=1` is impossible.  In particular,
`RoyShortRationalCommonFactorAvoidance`, `RoyShortUnitIdealSieve` and
`RoySmallUnitIdealWithShortCompletion` cannot be Gate I providers for this
family.  Their full-box estimates remain valid comparison results only.

Gate I may instead carry the controlled factor `((H-1)!)^r`, whose exact
finite-place valuations and archimedean size are subcritical at
`2rho=33/25<u`.  This is conditional on
`OncePaidFactorialCommonRoyReturn`: the same literal Gamma-cone endpoint and
CommonRoy class must own the return, every finite valuation must be charged
once, no later map may divide it back out, and the final cyclic consumer must
be nonzero and invisible to the relevant kernel.

This factorial factor does not itself supply simulated multiplicity.  The
raw valuation of a full coefficient block equals its Smith saturation cost,
so the corrected gain is zero block by block and after every exterior
power.  The explicit constant row also has zero gain after its own multiplier
is charged, while the current scalar evaluation has rank one and vanishing
higher exterior return.  Gate I now requires a genuinely new nonunit theta
diagonal after Smith saturation together with a higher-rank same-object
prefix return; factorial extraction alone cannot close `L4`.

The post-Smith inventory makes this requirement finite and falsifiable.  At
`q=1`, the primitive Gamma carrier has two grade quotients and zero carrier
Smith cost.  Gate I may credit a new `Theta_1` only if it is a separate chain
endomorphism and its nonunit relative Smith diagonal survives a primitive
rank-two return.  The old `(1,2,2,2)`, `2^(q+1)`, `3I_r`, moment,
Vandermonde and weighted-role factors are comparison costs, not theta gain.

The current Gamma-cone evaluation does not provide that return: it descends
to `3^(q+1)pi_0` and remains scalar rank one.  The two coordinate cocycles
`pi_0,pi_1` are the minimum primitive fixed-window augmentation retaining
the old row, but no theorem makes both Roy-small or maps them to the same
weighted consumer.  Their failure of adjacent-cutoff naturality also forces
one fixed maximal production window.

There is now a concrete analytic rank-two candidate.  For nodes `c_s`, the
origin filtration forces a common bad prime exactly when
`p|gcd_s(c_s-1)`.  The fixed same-orbit pair `{3,6}` has no such common prime
and has subcritical raw height.  Gate I replaces the refuted single-node
unit-ideal route by `TwoNodeDiscreteRoyConsumer(3,6)`: same selected
polynomial and relation descent, joint finite content, a nonzero rank-two
certificate, one actual weighted metric, once-paid return, and exclusion of
all residual common zeros.  Removing the forced origin prime alone is not a
unit-ideal proof and supplies no theta valuation by itself.

The finite part of that two-node record is now exact.  At `q=1`, its matrix
is `3[[1,3],[1,6]]`, with Smith `(3,9)` and determinant 27.  The node
resultant costs one factor three on return, while `3I_2` owns the other two;
there is no uncharged valuation.  Node six still lacks the arbitrary-
relation analytic estimate and CommonRoy product-formula ownership.

The apparent T2 rank-two completion is not same-object.  The primitive
positive pair `[p_5^prim,p_6^prim]` uses distinct `B=5,6` packets, whereas a
fixed actual T2 endpoint emits one line.  Gate I therefore requires two
independent directions and the actual weighted Gram inside one `B_*`, plus
a label-preserving chain map from Gamma top colours to production grades.

The `q=1` theta classification also rules out a hidden label-local repair.
Every allowed width-one filtered chain map acts on both production grades as
the same scalar `a`; unequal diagonals are impossible.  Choosing `a=p` is a
tautological multiplication with matching archimedean cost, and requiring
an ambient unimodular carrier forces `a=+-1`.  Gate I needs a separately
defined arithmetic theta operator and two explicit grade-to-top arrows; it
cannot credit the free scalar parameter as simulated multiplicity.

Those two grade-to-top arrows have now been classified.  No old incidence
produces them; at fixed `q=1` the primitive label-local pair is uniquely the
two signed coordinate arrows.  They are external augmentation data, not a
consequence of relation or returned-face totalization, and adjacent-window
naturality is impossible.  Gate I may use them only after a same-object
analytic and weighted comparison proves what they mean.

No currently attached arithmetic operation supplies the separate theta.
The split Gamma quotient has zero Bockstein; Frobenius/Dwork/PD-Hasse/Cartier
are either untyped, singular or relatively unit.  The Witt identity `FV=p`
has zero corrected gain because Verschiebung owns the same Smith index.

Nygaard-filtered prismatic Frobenius is a legitimate new supplier template:
weights zero and one carry a raw `(1,p)` diagonal.  Divided Frobenius cannot
be the return because it pays the factor back exactly.  Gate I therefore
adds `RoyGammaPrismaticTheta`: a geometric realization of the same selected
Roy/Gamma/two-node/T2 object, with raw Frobenius retained and a different
primitive rank-two return.  General prismatic comparison theorems do not
construct this realization.

The fixed-parameter T2 rank obstruction is now partly repaired.  Inside the
actual `B=5` full defect there is a second primitive Pluecker direction; with
the old line it has unit Smith data and a positive actual local weighted
Gram.  Gate I no longer needs to combine different `B` packets.  It must add
one top source line owning the explicit preimage and one bottom alternating
row independent of `beta_5`, then prove both lines survive the existing
changing-mode chain and return to the same Gamma/two-node endpoint.  The
known source comparison denominator is once-paid and constant in `N`.

The local propagation and return have now been computed exactly.  At `B=5`
there is no post-defect changing-mode step, so both lines survive to the
bottom cap.  The literal `beta_5` restriction has content 72, and no integral
second row can make its rank-two return primitive.  The sharp literal Smith
form is `(1,72)`; saturation on the selected rank-two lattice gives `(1,1)`.
Gate I must therefore own one bottom index 72 exactly once.  It must not
promote the restricted saturation identity to an ambient equality.

The `{3,6}` T4 return has Smith `(1,3)`, leaving relative determinant factor
24, and there is still no map intertwining Gamma top colours, T4 grades and
the two T2 top lines.  The remaining fixed-packet task is a label-preserving
same-object comparison which assigns these indices once, not a further
rank-two search.

The primitive double arrows do not become geometric merely by taking their
mapping cylinder.  The cylinder retracts to Gamma, its copied grades are
contractible and its cone is acyclic.  Hence it leaves rank-two homology,
whereas the diagonal Kummer envelope has rank four and two nontrivial
logarithmic extension classes.  Associated-graded label matching is not a
filtered realization.

Nor may Gate I use the extra rank of `M(3) direct-sum M(6)`: that object has
two independent source generators, while the selected two-node polynomial
has one common source.  At `p=3` the envelope's rank-two monodromy is exactly
the artificial source split and has no Smith factor three.  Its Frobenius
gain is cancelled by Verschiebung, and a mixed rank-two subquotient retains
only one node-period combination.  The next admissible host is the original
rank-three motive `[Z->G_m^2]`, with the common source, both toric directions
and the full extension data retained.

The most direct geometric realizations do not yet supply the prismatic
bridge.  The two Gamma top colours lie in the same natural grade, whereas
`G_m`, `P^1`, Kummer and Nygaard pairs lie in two different degrees or
weights.  A strict comparison has rank at most one unless Gate I explicitly
adds a colour-dependent filtration transported by the new double arrows.

The Kummer ratio host `M(2)` confirms that a genuine `(1,p)` Frobenius exists,
but its return pays the same index and it discards the common node factor
three.  At `p=3` the ratio extraction is nonintegral; at common good primes
the node resultant is a unit.  Gate I cannot identify these two Smith
profiles without a new integral functor retaining both nodes.

That replacement has a positive algebraic core.  In one `S/(f^H)`, the
restricted `f`-adic Roy flag is primitive at every prefix, has conormal
readout content one, and is transported integrally by moving translation.
For nonmonic fixed principal relations the selected exterior clearing cost
has exponent `2rho=33/25<u`.  The literal depth-growing four-face
attachment, returned-face homology projection, actual T2 weighted exterior
and arithmetic determinant remain open.

Separately, the canonical T2 cross-cutoff connection has an exact rank-two
defect at `B=5->7`.  Its minimal correction changes the object, so it
cannot serve as `J_s` until `RankTwoDefectCorrectionRealization` is
constructed inside the actual chain.

The common-source host is now realized at the chain level.  Exactly one
noncontractible degree-zero cell enlarges the primitive `q=1` Gamma homology
from rank two to rank three.  The resulting filtered complex is integrally
quasi-isomorphic to `[Z->G_m^2]`; its two Gamma classes are the toric loops
and its new cell is the common source carrying the single extension column
`(log 3,log 6,1)^T`.  This closes the minimum geometric envelope field but
does not infer the node dictionary from the old Gamma colours or connect the
T4 production grades.

The host's arithmetic is exact and negative for the cyclic theta gate.  Its
F/V Smith forms are `(1,p,p)` and `(1,1,p)`, log monodromy is primitive, and
every exterior-power gain is paid by the corresponding return.  A mixed
rank-two quotient retains only one logarithmic combination.  Gate I cannot
use these weight factors to pay the external T4 resultant or T2 index 72.

Finally, the fixed-carrier post-Smith requirement is scoped to the cyclic
branch.  A faithful RH-style alternative uses a growing sequence of
different integral theta lattices and credits stagewise divisibility through
an exact prefix identity, then keeps a high-rank period target until a
nearly-tight-frame slope comparison.  Such a branch need not first exhibit
a nonunit endomorphism of the `q=1` carrier.  It must instead instantiate the
entire `CommonRoyThetaTowerFrame` contract: growing labelled lattices,
integral kernels, per-stage gain/loss ledgers, prefix intertwiners, a common
period lattice, frame constants, two slope bounds and the final relation
contradiction.  No current object instantiates that contract.

At fixed `q=1`, one more interface is now closed.  The extracted grades
`(E_0,E_1)` map by the external unit arrows to the Kummer toric classes
`(t_3,t_6)` as a primitive strict filtered comparison, with the common-source
line as cokernel and a commuting toric period square.  This map must remain
external: inserting it into the differential kills the classes.  It does
not extend across the adjacent cutoff or to the complete production chain.

The actual T4/T2 matrices also admit an unlabelled integral comparison after
a unimodular top shear, with exact bottom Smith `(1,24)`.  Direct label
matching is nonintegral.  Saturation moves the residual factor three to the
top and replaces literal `beta_5` by a row agreeing only on the selected
rank-two lattice.  Gate I must preserve the labelled owners if it uses this
diagram, and must count `72=3*24` only once.

The obvious RH-style first stage from the Kummer host is unavailable.  The
host is perfectly paired with its Cartier dual but cannot be self-polarized
because their weight ranks differ.  Positive-definite auxiliary theta
kernels forget the Kummer labels; a split orthogonal completion makes the
rational `(3,6)` translation globally invisible and has zero net local
length.  No typed, integral, label-sensitive first theta lift with positive
stagewise gain has been constructed.

The adjacent-window obstruction is now scoped more precisely.  A
renormalized transfer through the explicit Gamma deformation retract exists,
is integral, width one and period-compatible, and forms a strict direct
system.  It projects away the complete production bulk, so its colimit is
only the stable rank-three Kummer realization.  Gate I cannot use this map
as the growing theta carrier without separately restoring the discarded
production/jet data.

Kummer characteristics and level cosets also fail the first-stage ledger.
Functorial rational transport is still invisible to theta; fixed-lattice
cosets are extra level structure.  The finite Kummer group has size `n^2`
and its Fourier or projector gain is canceled by the exact `n^2` return.
No canonical quadratic module retains the common source and both logarithm
paths.  Thus neither stable renormalization nor finite characteristics
instantiate `CommonRoyThetaTowerFrame`.

The fixed-packet label obstruction is also repaired after choosing the new
extension line in saturated coordinates.  The line
`sigma_tilde=sigma_5^q-tau_5^prim` has exact full-defect image
`q_*-p_5^prim`, controlled denominator `197192`, primitive target Smith and
a positive actual weighted Gram.  It preserves the literal `beta_5` return.
The dictionary `E_0->tau_5^prim,E_1->sigma_tilde` turns the index-24
comparison into a label-preserving fixed-`B=5` chain diagram.

This closure is not yet a growing provider: `sigma_tilde` is absent from the
old integral cap and is admitted through a once-paid controlled isogeny.
Gate I now requires a stabilized all-parameter family of such extensions or
an RH-style tower that preserves them and produces positive net gain.

The growing carrier itself is now constructed.  Correct the production
continuation by the top homology section and the explicit integral homotopy
of its boundary defect.  The resulting adjacent maps are primitive
injections in both degrees, exactly preserve the top dictionary, have width
one and per-stage height `log 2`, and extend compatibly to the common-source
Kummer period object.  Their composites have controlled linear logarithmic
height and retain the complete production bulk.

This closes the algebraic direct-system field of `CommonRoyThetaTowerFrame`.
It does not close the arithmetic field: the growing quotient is contractible,
and no typed operator has been shown to produce a positive valuation after
all saturation/return costs.  A high-rank terminal period/frame consumer is
also still absent.

Increasing the number of Kummer nodes does not fill that terminal field.
The common-source host `[Z->G_m^r]` retains all labels, but has weight ranks
`(1,r)`, no self-polarization for `r>1`, and zero corrected F/V gain.  Its
rank-`r` exterior quotient is label-blind.  The balanced diagonal host
changes the source problem, and integral node separation introduces a
factorial Vandermonde cost.  It may be used as a period target, but not yet
as the RH-style high-rank frame consumer.

The T2 extension has meanwhile survived complete samples `B=6,7,8`,
including genuine changing-mode propagation, with primitive targets and
positive weighted Grams.  The successful column pair depends on `B`; the
fixed `B=5` pair fails already at `B=6`.  These samples support, but do not
prove, the required all-parameter stabilization.  The next T2 obligation is
an explicit finite-family or residue-class selection theorem with uniform
height and denominator bounds.

The RH comparison imposes one further quantitative requirement.  Raw
iteration with quadratic cumulative lift cost has balance `x/m+m^2` and
does not reach the square-root threshold; the decisive division/gluing
mechanism makes total cost linear, `x/m+m`.  The new Gamma direct system
already has linear `N log 2` transition height.  Proof assembly must now
attach a positive per-stage arithmetic divisor and keep all exchange and
return costs within that same linear budget.

The canonical dual completion does not supply the missing terminal frame.
Although `O_c direct-sum O_c^vee` is weight-balanced and retains the
common-source object, the dual contributes `r` independent character
sources and both halves are totally isotropic.  The identity
`P^T(tau P^(-T))=tau I` makes every canonical Poincare evaluation
label-blind.  Open tensor legs keep the labels only by keeping the added
sources and their exact F/V return.  Proof assembly therefore needs a new
positive branch metric and quantitative labelled frame theorem; hyperbolic
duality, tensor powers and End rescaling cannot be counted as that theorem.

Nor can the literal adjacent production quotient be counted as the local
arithmetic gain.  It is a fixed unimodular complex
`Z^6 --D_Q--> Z^6`, and the full adjacent extension splits integrally as a
chain complex.  Every Hasse/jet prolongation has unit Smith data; all local
Bocksteins vanish.  Hence the linear-height carrier must be enriched, not
merely iterated: proof assembly now requires a prismatic, Witt or relation
filtration with nonzero filtered classes, positive divisibility after
saturation, and a primitive return on the same labelled object.

The rank-minimal mapping-fiber classification further narrows that object.
If `phi-p^a I` has full rank, its cone has torsion only and cannot map
integrally and nontrivially to the free CommonRoy endpoint; rational linking
pays the full torsion denominator.  A free positive candidate requires a
resonant summand `phi=p^a I_2` on the two node labels.  This is currently a
formal specification, not geometry, and its finite valuation equals its
determinant height.  Assembly therefore needs a genuine same-object
Frobenius/fiber comparison plus a strict adelic metric surplus, not merely
the scalar matrix or a Witt/Nygaard normalization.

A real positive involution by itself also does not close the terminal gate.
The fixed integral choice is perfectly tight but label-blind.  The minimal
branch-conjugated Gram retains the logarithms, yet is generically
nonintegral and has condition at least `Omega(r^2 log^4 r)` on increasing
integer nodes.  Whitening transfers that loss to coordinate height, while
F/V return is unchanged.  Assembly must therefore exhibit actual labelled
certificate maps and prove a near-tight inequality after charging the
branch metric, whitening/frame change, finite indices and return together.

The T2 all-parameter provider must also use the full kernel rather than the
28 coordinate planes.  `B=10` refutes that finite selector alphabet, but the
explicit shear plane `e_3-e_4,e_2` is primitive, denominator-one and
weighted-positive in the same recovered object.  Since coordinate
primitivity returns at `B=24`, proof assembly needs a uniform integer-shear
selection with bounded coefficients and denominator, not a residue rule on
the old 28 pairs and not a permanent-even no-go.

The formal rank-two resonance cannot be sourced from the toric graded piece
alone.  On the actual common-source Kummer object, `Cone(F-p)` retains only
`t_3,t_6`; the source class is absent and the period defect is branch
invariant.  Scaling the source as well makes the operator scalar and returns
to the zero-net F/V ledger.  Assembly needs a genuinely mixed resonant class,
not just the pure toric Frobenius block.

Finite frame averaging is useful only as a preconditioner.  Walsh and cyclic
channels reduce the metric condition by replacing the log tuple with its
radius, thereby losing the labelled directions.  Keeping a distinguished
label channel pays an inverse family factor, while exact tightness mixes
weight types and labelled owners.  Any use in assembly must provide
same-object descent and label recovery with their denominators charged.

Adding semistable monodromy or a Tate twist does not repair the arithmetic
source.  The relation `N phi=p phi N` forces the existing one-step slope gap;
a scalar resonance kills `N`.  Integral totalizations only move torsion
through an index-`p^3` comparison and return one free direction, not the
rank-three labelled endpoint.

Random frame averaging improves the usable terminal estimate: the sharp
linear-label recovery loss is `sqrt(r)` with at least `r` channels, and an
exact Hadamard family attains it with bounded condition.  Assembly may use
this as an analytic preconditioner only after providing same-owner descent,
an integral synthesis paying denominator `r`, and the unchanged F/V return.

For T2, enlarging the selector from 28 coordinate planes to all 364
elementary one-shear planes is still insufficient: `B=14` defeats the whole
sparse alphabet.  A dense plane with the same coefficient height one works
at that exact parameter.  Assembly therefore needs a symbolic
Hermite/Bezout termination theorem controlling support, Plucker height,
source denominator and weighted Gram after propagation; a fixed sparse
alphabet cannot supply the all-parameter return.

The random-frame orbit stack also needs a real descent theorem.  Walsh
Fourier coordinates preserve the `sqrt(r)` recovery over `Q`, but every
character projection or inverse costs denominator `r`, and the integral
image has exponent `r`.  Keeping all channels raises rank by `r`; the current
renamed copies have no semilinear geometric cocycle.  This cost must be
owned explicitly if the analytic preconditioner is used.

Finally, a four-dimensional linear depth-two Kummer extension is not enough.
Although its exponential contains `tau^2N^2/2`, exact cohomology leaves no
mixed free class, and the Heisenberg derivation identity contradicts the
required chain on the commutator.  Assembly would need a genuine
noncommutative fundamental-group realization with independent ordered
iterated periods, an integral divided-power lattice and a primitive return.

The T2 selector itself is now conditionally solved in the full kernel.  A
surviving primitive central bivector can be completed to an integral basis,
and sharing one basis vector gives a decomposable second direction with
Smith `(1,1)` and polynomial effective bounds.  The only unproved T2
precondition is all-parameter central transversality `G_B>0`; proof assembly
should target that lemma rather than search more finite shear alphabets.

Replacing artificial frame orbits by true Galois conjugates removes the
group-order denominator but introduces the inverse different and a branch
cocycle for specified logarithms.  Any Galois-frame assembly must include
trace-Gram Smith costs, discriminant height, branch transport and unchanged
F/V return on the same certificate slice.

There is now one formal source of a genuinely mixed resonant class.  For two
noncommuting monodromies with central commutator, the Heisenberg CE complex
contains the primitive cocycle `kappa=q X*Y*+v X*Z*` in its `p^4` block;
the ordinary two-variable Koszul complex is curved and must not be used.
This repairs the algebraic defect of the earlier linear depth-two chain.
Assembly may count the CE class only after a real unipotent path torsor
realizes `log(3),log(6),I_36`, the integral factor-two comparison is charged,
and a nonzero post-return height is proved.  At present the F/V ledger is
still exactly zero, so this is a supplier candidate rather than a closed
Gate I arrow.

Galois extension does not make that CE class a terminal.  Although flat base
change keeps `kappa` primitive, central multiplication has kernel rank
`d^2-d`; the separability split pays the inverse different, and
antisymmetrization pays exact index two.  Assembly must keep saturated
lower-depth channels together with `kappa`.  A tight central contraction
after rank collapse is not a least-singular-value certificate for the
original logarithm labels.

The geometric supplier field is now narrower and positive.  The path from
tangential zero to `1/3` on `P1-{0,1,infinity}` produces `log(3),log(6)` by
an `SL_2(Z)` alphabet change and has primitive S-unit cobracket.  Assembly
may therefore use an actual Betti--de Rham Heisenberg path torsor, rather
than postulate one.  It may not yet use the formal diagonal Frobenius matrix:
the endpoint Coleman return contributes triangular log/dilog terms whose
integral Smith form is unknown, and the bad primes 2 and 3 are untreated.

The unknown Coleman coefficients need not be evaluated individually to
recover the formal Smith profile.  Torsor functoriality writes Frobenius as
integral left/right translations around the graded dilation; if the two
correction paths are integral, the central mixing is automatically
`p`-divisible and the Smith factors remain `(1,p,p,p^2)`.  Thus assembly now
needs an integral correction-path theorem.  Merely rational crystalline
comparison is insufficient, and the lemma creates no post-return surplus.

The complete `(x,y,kappa)` terminal is now known exactly.  It is saturated
and label-preserving, but its least singular value is one.  The central row
raises determinant volume only; it does not improve the two lower-depth
directions.  Full BCH coordinates add index two and Galois return adds
different index.  Assembly therefore needs additional genuine period rows
coupling to both logarithm labels and a strict normalized spectral bound.

On the T2 side, all current exact data point to a two-adic unit invariant,
but no all-parameter theorem has been obtained.  The next proof obligation
is `TwoAdicCentralUnit` for the distinguished cap-generated orbit.  Finite
odd reduced numerators and failed low-order Ore searches are evidence, not a
replacement for fraction-free valuation propagation.

The good-prime path supplier no longer needs an integral comparison
hypothesis.  The integral Frobenius-invariant path theorem on punctured
`P1`, combined with the triangular Heisenberg lemma, proves the actual
ordered Smith profile `(1,p,p,p^2)` for every `p>=5`.  Assembly may use this
local return.  It must not count it as gain: F/V still cancels exactly and
the complete `(x,y,kappa)` terminal remains at the threshold one.

There is also a general obstruction to repairing that equality by linear
same-owner stacking.  After charging support/replication norms, every covered
block family has normalized least singular value at most one; the explicit
depth-three contraction is already strictly below one.  Assembly must not
count repeated slices, central copies or contracted higher-depth words as a
strict terminal.  It needs a new owner, a non-contractive graded interaction
or a positive arithmetic form with an independently proved normalization.

Proof assembly now has an explicit nonlinear entry gate.  Any replacement
terminal must be a same-object regulator, height, intersection form,
non-contractive graded product or genuinely new owner; it must control both
logarithm directions and prove strict gain after every integral and return
cost.  A nonzero motivic bracket is useful provenance but is not a
transcendence theorem.  The proof phase remains closed until a candidate
passes this gate on the explicit `log(3),log(6)` path.

The T2 input to assembly must now retain a multilevel ambient observation
state.  Exact fraction-free propagation exists, but neither the current
minor packet nor a fixed two-adic level closes.  A proof must establish a
two-adic unit on the distinguished orbit, possibly first on `B=5 mod 8`;
finite depth scans are not sufficient.

The standard weight-two regulator route is also unavailable.  The path
symbol has nonzero boundary, rational `K3^ind(Q)` has rank zero, and its real
Bloch--Wigner value vanishes.  Any regulator-based assembly must begin at
weight three or use a genuinely different height theory, while retaining all
lower-weight coproduct terms.

The selected weight-three owner is now completely classified.  The two
unit-generated degree-three Lie directions are detected by the unimodular
iterated cobrackets at `1/3` and `2/3`; the only additional rational owner is
the primitive rank-one `K5(Q)` cogenerator.  The complete 15-coordinate
ordered word carrier has actual good-prime Smith profile
`(1,p[2],p^2[4],p^3[8])`.

Assembly still may not count this as strict gain.  The double-trilog packet
and its full `S3` orbit are same-owner rows with exact normalized squares
`(3-sqrt(5))/2` and `3/7`, both below one, while the direct cubic Hessian is
indefinite.  The primitive K5 line has zero cobracket; direct sum does not
raise either logarithm direction and scalar tensor stacking normalizes to
one.  A weight-three assembly now requires a genuinely independent positive
height/regulator normalization and a compatible good-prime nonzero local
value, neither of which is currently constructed.

The T2 subsequence obligation has also been sharpened.  On `B=64n+13` the
local saturated constraint basis is proved, and the entire remaining claim
is the pair of modulo-32 `GraphCarry64` congruences for the normalized orbit
graph.  Assembly may use this reduction but not its conclusion.  A raw
fixed-modulus propagation is ruled out by an explicit unbounded two-adic
carry branch, so any completion must retain valuation carry or prove the
projectively normalized recurrence directly.

Assembly also may not substitute another presentation of the real
trilogarithm for the missing positive terminal.  Actual point variation is
rank one; every nonzero combination of the two complete formal cubic-sector
Hessians is indefinite.  Gram squaring is same-owner normalization.  A
formally SPD sign-reversed radial stack has normalized value only
`0.0458967148...`, and its bad-prime tame-symbol return is trivial.

The exact new Gate-I obligation is a rank-two arithmetic polarization
supplier with an independently owned integral form satisfying
`lambda_min(c^T q3 c)>C3^2` after all local and comparison costs.  Standard
Arakelov regulator cones, classical biextension heights and Hodge
correlators do not instantiate that typed lemma.

Assembly must also respect the self-duality parity obstruction.  A
three-weight generalized biextension between `Q(0)` and `Q(3)` would need a
single pure middle piece of weight `-3`, which is impossible in the nonzero
Hodge--Tate category.  The minimum admissible self-dual candidate has weights
`0,-2,-4,-6` and ranks `(1,2,2,1)`.

The known `n=m=1` higher-cycle height is alternating under exchanging its two
inputs, hence is not the missing positive quadratic form.  Proof assembly may
use a four-step higher height only after constructing the object, its integral
lattice, a canonical symmetric positive form, a strict normalized spectral
surplus, all-place return and theta/Roy attachment.  None of those clauses may
be inferred from generalized-biextension continuity alone.

For the current graded object the obstruction is even sharper: every
`Q(3)`-valued weight-compatible self-pairing vanishes on the entire
`Q(1)^2` label plane, because no `Q(2)` dual directions are present.
Assembly must record the direct label rank and least eigenvalue as zero.

A future four-step certificate must construct two genuine `Q(2)` owners;
the single free-Lie bracket in degree two is not enough, and adding constant
summands without label attachment is not enough.  Special positivity results
for non-Tate cycle families may be transferred only with an explicit
same-object comparison, integral all-place model and strict spectral ledger.

Strong Lefschetz duality alone is also insufficient.  The apolar algebra of
`X^3+Y^3` realizes the desired Hilbert vector and gives a positive diagonal
map at `(log(2),log(3))`, but its support-normalized least singular value is
exactly `log(2)/log(3)<1`.  Assembly may use an Artin--Gorenstein algebra as
a structural model only; it may not count its decomposable symmetric-power
directions as independently normalized arithmetic owners.

There is now a concrete typed candidate: the toric Kummer object modeled on
`H^even(P1 x P2)`.  Assembly may count its rank-two label attachment and its
two degree-two directions, but not a strict terminal.  For every primitive
integral ample class its natural Lefschetz/Hodge ledger has metric-volume to
return-index ratio `1/(sqrt(2)B)<1`.  Any successful use must replace that
return by a genuinely different all-place arithmetic height and prove its
normalization on the same integral object.

An auxiliary third S-unit may be used for formal rank bookkeeping only.
The planes `[x,u],[y,u]` and their degree-three brackets are saturated, but
their CE cup classes are exact, their primitive weight-two arithmetic owner
rank is zero and forgetting `u` annihilates them.  Keeping `u` introduces
prime 5 and gives at most the same-owner threshold one.

Generic Grassmannian configurations also do not count as new owners merely
because their response has rank two.  The explicit generic packet has Smith
type `(1,8)` inside the old decomposable degree-three owner; all cubic
Hessian combinations are indefinite, and its Gram minimum is below the
support norm of the same attachment map.  Assembly still needs a separately
normalized height or regulator.

The T2 route cannot use `H mod 32` as a 32-step induction state.  A legal
block gives congruent inputs with different selected GraphCarry outputs, and
its normalized Smith profile has no fourth/fifth slope gap.  Assembly must
construct an invariant carry quotient of the three-dimensional zero-slope
sector before invoking `GraphCarry64`; neither fixed-modulus propagation nor
ordinary Grassmannian contraction is available.

Every rank-two arithmetic polarization must now pass a discriminant gate.
If its owner form has discriminant `D` and its integral label comparison has
index `I`, then the label pullback satisfies
`lambda_min<=I sqrt(D)`.  Assembly must either charge this determinant-line
quantity in the return cost, which prevents strict gain, or prove a genuine
all-place discriminant rebate.  Whitening or real rescaling is not such a
proof.

The canonical adelic toric translation cannot be used as that rebate.  Its
infinity, 2-adic and 3-adic roof contributions cancel by the product formula,
so its label Hessian is zero; the Deligne pairing has the same principal/base
null space.  Nonconstant local toric potentials may yield SPD energy only as
extra chosen metric data.  Assembly must provide a functorial Kummer-to-
potential construction and charge its finite-place profile before using it.

Lorentzian or matroid Hodge--Riemann signatures are not a substitute.  In
the minimal integral model their positive metric has determinant
`D=a^2+ab+b^2`, while Lefschetz return has index `D`; normalized volume is
`1/sqrt(D)`.  Matroid grouping factors are support covolumes.  Assembly may
use these theories to certify a supplied arithmetic owner, but not to create
one or to choose its scale.

Assembly may not assume `log(2)log(3)` is irrational.  Six exponentials does
not prove it: under a rational-product hypothesis, the exponential of that
nonzero rational is already a valid transcendental output.  Only the quotient
`log(2)/log(3)` is known transcendental.  Product irrationality remains a
strictly weaker open checkpoint implied by the desired Schanuel conclusion.

Neron--Tate positivity may not be imported by assigning the labels to
arbitrary elliptic points.  There is no nonzero algebraic map `G_m -> E`,
while the generalized Jacobian that preserves the two ordinary logarithms is
purely toric and has hyperbolic dual pairing.  Single-place Tate tropical
forms have rank one; combining different local hosts violates the one-owner
rule.  A successful semiabelian route needs a new global polarized Kummer
bridge with explicit integral return and theta attachment.

p-adic height nonvanishing is not a positive terminal by itself.  Nekovar's
duality becomes correctly typed only after a genuine
`M ~= M^*(3)` is constructed and twisted by `-1`, together with an
alternating coefficient polarization.  Single-prime Kummer localization has
rank one, p-adic values have no real order, and the bad-prime saturated Lie
lattice is open.  Assembly needs a separate comparison theorem from the
p-adic determinant to the real strict inequality.

The proposed T2 carry quotient must be nonlinear.  Its exact unbounded
counter is `6+v2(192n^2+423n+233)`, and a legal block exhibits a quadratic
interaction between two individually invisible carry digits.  Assembly may
not use a linear first-digit quotient or linear readout.  It needs closure of
a nonlinear valuation-carry state on the actual cap orbit.

Mahler/Ronkin curvature is an admissible nonlinear mechanism only after its
coefficient owner is counted.  Three- and four-term simplex families have
zero coefficient-moduli dimension even when their real Hessians are SPD; the
symmetric weight-three tetrahedron has a divergent Hessian.  Assembly needs
at least a six-term three-variable family with two circuit invariants, two
integral regulator classes, fixed-field jets and a charged theta/Roy return.

The current CDT arithmetic-holonomy template cannot be cited for the target
product.  Direct parameters fail the sharp conformal-radius budget; the
`R4` logarithmic monodromy survives every finite ramification; and high-root
near-diagonal parameters lose their gain under standard rational trace
through uncancelled conjugate punctures.  Any use requires a new
place-asymmetric or charge-cancelling descent theorem.

Assembly may use a saturated minimal six-term circuit comparison: the support
`(0,e1,e2,e3,e1+e2,e1+e3)` with coefficients `(1,1,1,1,2,3)` has circuit
values `(2,3)` and comparison matrix `I_2`.  This is an exact label attachment,
not a positive terminal; no Hessian or motivic height is supplied for that
specific polynomial.

Assembly may also use the certified analytic fact that
`16+X-2^sX^-1+Y-3^tY^-1+Z` has an SPD Hessian in its two circuit coefficient
directions at the four tested integral points.  It must not call this a
spatial Ronkin Hessian, which is zero, or an integral weight-three height.
Boundary extension, motivic ownership, all-place normalization and the active
theta/Roy edge remain required.

Two independent fiber symbols are not the only possible ownership model: a
single admissible higher normal function may have rank-two infinitesimal
variation.  For the coordinate symbol, however, the extension kernel
`H^2(V)(3)` has weight `-4`; ordinary weight-minus-one biextension positivity
is mistyped.  Assembly must require a functorial four-step self-dual
completion with the missing rank-two weight `-2` layer before counting its
curvature.

Assembly may not use rational Kummer characters or intermediate traces to
repair the high-root CDT descent.  On a transitive tagged residue orbit,
rational invariants are constant, rational characters vanish nowhere and a
nontrivial trace has subgroup-orbit support.  Principal-only support is not
Galois invariant.  A surviving CDT route must provide an additional exact
geometric residue-pairing theorem or avoid scalar rational trace entirely.

The T2 state may not be replaced by a uniform linear first-carry template:
an actual-orbit legal face at `B=269` has a nonzero quadratic ANF coefficient,
while earlier blocks do not.  Assembly may record that `H mod 128` gives the
correct selected readout on the tested blocks, including `nu(17)=12`, but may
not extrapolate this finite table.  It needs `ProjectedCarry128`, namely an
all-parameter cancellation of the unbounded valuation factor in the two
selected states and a closed 64-step transition modulo 128.

Assembly may not count direct six-term Mahler measure as an asymptotic height
discount.  The uniform inequality `H/16 <= M <= 6H` implies that Mahler and
coefficient heights differ only by `O(1)` and have identical normalized
slopes on the `2^(Ns),3^(Nt)` rays.  Its local SPD Hessian can count only if a
new four-step arithmetic height is constructed and compared to it with a
return not already owned by coefficient height.

Assembly may use all-order multiplicative coefficient jets at the exact
target without Kummer field growth.  The Euler divided powers
`binom(a partial_a,q),binom(b partial_b,q)` preserve
`Z[a^+-1,b^+-1]` and the target is `(a,b)=(2,3)`.  This closes only the input
jet lattice.  It does not prove that regulator periods, Gauss--Manin
transport or the returned theta lattice have the same integrality.

Assembly may not treat the certified SPD six-term example as a genuine
weight-three period.  Its support is a lattice pyramid and Jensen gives the
exact reduction `m3(P)=m2(Q)` on the whole certified chamber.  The tame
boundary of `{X,Y,Z}` at `Z=0` is `{X,Y}`.  A Mahler replacement must use a
nonpyramidal support, avoid variable elimination and prove all boundary
residues vanish or are retained in a fully charged relative theory.

Formal twist duality alone is not positivity.  Although projective cup
product pairs `H^2(2)` with `H^2(3)` into `Q(3)`, the natural completions are
alternating-zero or symmetric-hyperbolic.  The old Mahler real Hessian also
has zero complex Levi form in its zero-free chamber, so assembly may not
identify it with biextension curvature.

Assembly may instead track the new nonpyramidal interior-tempered six-term
candidate.  It has two strict interior parameters, rationally vanishing tame
boundary, no Jensen reduction and a rigorously SPD circuit Hessian.  Its
integral comparison has the provably minimal index seven, and its target
Gauss--Manin discriminant contains `11,13,1249,16844371`.  Before it counts as
a terminal, assembly must close integral boundary torsion, auxiliary-prime
cancellation, the higher-height comparison and the active theta/Roy return.

The two interior monomials also index the complete rank-two `H^(2,0)` toric
residue bundle, since the simplex has `h*=(1,2,2,2)`.  Assembly may treat this
as a Hodge-owner candidate, but not as a rank-two integral local system.  It
must retain the full primitive `H^2` lattice and prove the saturated
Gauss--Manin and arithmetic-height comparisons.

Assembly may record that the raw unbounded `q_-` factor cancels as a common
projective scalar.  It may not use the two fixed projections or full graph
modulo 128 as a closed state: both are refuted on a legal actual-orbit chart.
The first inverse-direction closure is already full rank four.  Any remaining
T2 proof must establish an identity confined to the cap-generated
`B -> B+64` orbit.

Assembly may not delete the interior candidate's auxiliary discriminant
primes from the full Gauss--Manin owner: each is a transverse ordinary node
and the relation lattice is already saturated.  It may record that the
selected complex constant-term branch has only 2-primary termwise
denominators.  To turn that observation into an integral return it must prove
zero vanishing-cycle pairing for the actual normal function and construct a
log-crystalline/relative comparison at all four odd nodal primes.  Integral
facet extension also retains a possible exponent-two residue.

Assembly may now discharge the local odd-prime tame-boundary subgate for the
single coordinate class `xi={X,Y,Z}`.  All three coordinates are units at
each of the four ordinary nodes, hence the exceptional tame boundary and
motivic Picard--Lefschetz singularity of this class vanish integrally.
Assembly may not promote this rank-one statement to full Gauss--Manin good
reduction, a second independent owner, or an integral semistable regulator
return.  Those three requirements, together with theta/Roy attachment,
remain mandatory.

Assembly may use semistable log-syntomic and Hyodo--Kato theory as the
rational comparison framework, but may not count their abstract existence
as an integral return.  It must exhibit the semistable model, integral
`(phi,N)`-stable lattice, regulator class, all comparison indices, height
normalization and based theta/CommonRoy map at each auxiliary prime.  A
complex period series over `Z[1/2]` supplies none of these integral p-adic
identifications.

Assembly should use `A=8`, not `A=32`, as the current single-fiber analytic
optimum.  Its exact SPD Hessian is much stronger, but the favorable
determinant normalization remains below one after the mandatory index seven,
so the ordinary index-charged Mahler return is still insufficient.  The
finite 112-value `{2,3}`-unit search is not an asymptotic no-go.

The `A=8` discriminant is `3^2*97180927`.  Assembly may not reuse the
`A=32` cancellation at `11,13,1249,16844371` for this new fiber; it must
separately analyze the semistable model and coordinate-symbol residues at
`3` and `97180927` before claiming any optimized all-place return.

Assembly may not obtain the missing second motivic class by changing the
three Laurent monomials or inserting constants `2,3`.  Pure monomial triples
are determinant multiples of `{X,Y,Z}`; the one-constant sector has
injectively detected toric facet residues, and the two-constant sector is
zero rationally.  A second owner must instead be supplied as a literal
nondecomposable cycle with Gersten closure, independence and regulator
pairing proved.  The rank-two `H^(2,0)` count alone is insufficient.

Assembly may discharge the exceptional-tame subgate for `{X,Y,Z}` on the
optimized `A=8` fiber at both `3` and `97180927`: the two nodes are ordinary
and all coordinate entries are local units.  It must retain the
multiplicity-two arithmetic contact at `3`; the original model is not
already transverse semistable.  An explicit resolution and integral
Hyodo--Kato/syntomic comparison at `3` remain mandatory, as do the second
class and exponent-two facet bookkeeping.

Assembly may cite Doran--Kerr for the coordinate-symbol/constant-term
regulator paradigm, but not as a direct theorem for this nonreflexive
two-interior-point simplex and not as a source of two motivic classes.  Any
adaptation must explicitly construct and close the extra Gersten cycle and
prove regulator independence.

Assembly may use the explicit prime-three blow-up: locally the optimized
family is `uv+alpha*w^2+9*epsilon=0`, and blowing up the closed point gives a
strict semistable two-component model.  Its double-contact surface-node
monodromy is trivial (`T0^2=1`, local `N=0`), and the coordinate symbol has
no new residues.  Assembly may not infer from this a global integral return
at `p=r=3`; it must still build the toric log model and compute the
Frobenius/Nygaard/Hyodo--Kato lattice, torsion and period normalization.

Assembly may not label the two GKZ box relations as two motivic classes.  In
the complete signed term-ratio/dilogarithm sector, every closed block is a
`B3` boundary and distinct horizontal blocks share no curve; the quotient
kernel is zero.  A second class must leave this sector, for example through
partial sums and genuine five-term Bloch cancellation, and must then pass
the full Gersten and regulator-independence tests.

Assembly may not normalize the actual cap-orbit top frame by a common scalar
unit, nor assume a rank-at-most-three first graph difference.  Exact adjacent
Smith spreads are `324,534,751` and all three graph differences have rank
four.  The correct selected bits on four finite blocks remain evidence only;
they do not establish `ActualOrbitProjectedCarry128` or `GraphCarry64`.
A surviving proof needs a uniform nonlinear or moving-flag cocycle on the
actual `B -> B+64` orbit.

Assembly may use the `A=8` SPD matrix only as a real-slice analytic bound.
The Mahler function is pluriharmonic in the complex coefficient chamber, so
its Levi form is zero and its full real Hessian is `diag(H,-H)`.  It is not
the curvature of a positive biextension line.  A terminal height must be an
independently constructed all-place form with an explicit comparison to
`H`, not a relabeling of Mahler measure.

Assembly may now remove the exceptional-node block itself from the unknown
3-primary cost: its integral weight chain is saturated and its syntomic
matrix is the unit `[10]`.  It may not remove the global `p=r=3` saturation
cost.  The naive-to-divided-Frobenius source has an explicit possible index
`[3]` and `F_3` quotient.  Assembly must compute the global prismatic
Nygaard matrix and the coordinate-symbol regulator in that saturated source
before deciding whether this factor is paid or avoided.

Assembly may record that the coordinate class has zero mod-three
Bloch--Gabber--Kato differential symbol and no 3-primary Gersten residue on
the special fibre, but may not use that fact alone to kill a Bockstein.
The source-side quotient is closed by a different argument: the integral
weight-one Kummer classes of `X,Y,Z` multiply into `N^{>=3}`, giving zero
coordinate in the displayed naive-PD `F_3` quotient and an integral mod-nine
lift.  This removes only that specific index-three defect; global
primitivity, other Smith factors and period comparison remain required.

Assembly may not use the stabilized mod-16 Schur Plucker flag as a closed
carry state: the actual orbit has distinct mod-32 lifts and a concrete
nondeterministic next-lift pair.  It may retain the finite observation that
`H_B[x_s,x_t] mod 32` and the selected output are stable on the audited
window.  A proof still needs an all-`n` lift/carry recurrence or a direct
selected-congruence theorem.

Assembly may not treat theta/jet multiplicity lifting as a supplier of a
second motivic class.  In the complete finite Boolean partial-sum alphabet,
the weight-three middle term has dimension 2,700, while the right boundary
and `B3` image have ranks 2,195 and 505.  Their sum is the whole middle term,
so every candidate in this sector is a boundary or has nonzero boundary.
Theta lifting is admissible only as a vertical amplifier after rank-two
ownership has been constructed.  If assembly uses two fiber classes, the
second must leave this alphabet, for example through non-Boolean
coefficients, relative blow-up cycles, auxiliary-curve data or a genuinely
new log-syntomic class.

Assembly may instead use the now-proved one-class rank-two infinitesimal
owner.  Doran--Kerr Lemma 4.17 gives
`nabla AJ({X,Y,Z})=A du tensor omega_p+b dv tensor omega_q`; the two residue
forms are a basis of `H^(2,0)`, and at `(8,3)` the matrix is `diag(8,3)`.
This closes rational/complex rank two without a second unrelated fiber
class.  It does not close the arithmetic terminal: assembly still needs a
saturated integral self-dual realization, an independently positive
all-place higher height, payment of index seven and local factors, and
theta/CommonRoy attached to that same object.

For multi-level theta lifting, assembly may use the exact highest symmetric
principal symbol.  The first integral matrix has Smith form `(1,168)`, and
the degree-`h` symmetric layer has Smith factors
`(1,168,...,168^h)` and rank `h+1`.  Its quadratic index exponent fits the
current budget by `3/100`.  Assembly may not replace this tensor owner by
ordinary Gauss--Manin derivatives, nor retain the full prefix of symmetric
levels: ordinary jets have fixed holonomic rank and the full prefix has a
cubic index exceeding the height budget.  It still needs an all-place
motivic/syntomic tensor realization and a top-layer CommonRoy identity.

Assembly may not obtain a second class from the explicit etale relative
blow-up centre `Y=-4`, `Z=-3/4`.  Its two target points are rational and the
blow-up contribution is two copies of `H_M^1(Q,Q(2))`, of rational rank
zero.  Exceptional-only classes have zero pushforward and zero projection
to the original period system.  Any surviving blow-up construction must be
a mixed cycle with a separately proved nonzero pushforward.

Assembly may use the complete rank-34 middle owner.  The resolved surface
has `pg=2,q=0,b2=34` and transcendental rank between four and six; Poincare
duality gives a self-dual `H^2/torsion` lattice.  Pairing the coordinate
extension with its `Z(3)`-dual is correctly typed with graded ranks
`(1,34,34,1)`.  Hodge--Riemann positivity on the rank-two tangent image is
valid, but assembly may not call this fiber Gram matrix an adelic height
without the local metric and product-formula comparison.

Assembly may also use the explicit elliptic factorization.  With
`t=xyz,U=x^7,V=y^7`, the corrected generic-fiber class

```text
eta=3{U,V}+7{t,U/V}
```

has zero tame residue and satisfies `eta cup {t}=147{x,y,z}` after inverting
two.  This supplies the polarized odd-weight `R^1 pi_*Z` owner missing from
the Tate-only biextension attempt.  It does not yet supply the terminal
height: `eta` must be extended through the `I_21`, `IV*` and seven `I_1`
fibers, paired with its dual, and evaluated locally at every bad prime.

Assembly may identify this elliptic owner with the level-three Eisenstein
sector.  After scaling, the universal form is `y^2+xy+zy=x^3`, the modular
parameter is `z=t^7/(1-At-bt^2)^3`, and its two coefficient derivatives
are the independent functions `3t/c` and `3t^2/c`.  The regulator diamond
of `eta` is `27D_E(P)`.  Assembly may not use the ordinary Neron--Tate
height of `P` as the positive terminal: `P` has order three and that height
is zero.  Positivity must be proved for the dual-paired Eisenstein normal
function with its vertical and nonarchimedean terms.

Assembly may not obtain a second owner from the first non-Boolean GKZ box
closure.  Its 30-letter normalized complex is exact.  The signed 84-letter
hull has five formal finite-alphabet survivors, but their residues lie in
totally real Bloch groups of rational rank zero and localization places the
unramified images in `H^2(P1_Q,Q(3))=0`.  Consequently all five die by
relations outside the finite hull.  This no-go does not kill the elliptic
`eta`: the box construction is pulled back from `W=YZ=t^7/U`, not from the
elliptic base `t`.

Assembly may use `H^1(E)(2)` as the exact non-Tate self-dual middle of the
elliptic `K2` regulator.  It has weight `-3`, Hodge types
`(-1,-2),(-2,-1)`, and a perfect alternating `Q(3)`-valued pairing, giving
graded ranks `(1,2,1)`.  This repairs the Hodge-type obstruction without a
formal four-step Hodge--Tate completion.  It does not authorize use of the
classical weight-minus-one biextension curvature theorem or imply a positive
arithmetic height.

Assembly must charge the nonzero `I_21` boundary of the displayed `eta`.
After resolving the three `A6` vertices, all 21 tame symbols are oriented
component coordinates to the seventh power, and the rational winding is
`+/-7`.  A seventh power is not a trivial tame symbol.  The odd level-three
Eisenstein boundary map is injective, so no nonzero odd level-three
combination cancels it while preserving the detected elliptic regulator.
Logarithmic admissibility on the punctured base is allowed, but it is not a
compact motivic extension and does not erase the height jump.

Assembly may discharge the odd-primary vertical-boundary subgate at the
seven `I_1` fibers and the `IV*` fiber.  The `I_1` total spaces are regular;
at infinity the cubic good-reduction base change cancels all parameter
symbols and direct `A2` quotient-chart calculations give unit residues.
This conclusion is only over `Z[1/2]`; the two-primary refinement remains
open.

Assembly may not infer a positive `2x2` height from the two independent
functions `3t/c` and `3t^2/c`.  Pointwise pullback from the one-dimensional
modular parameter has rank at most one.  A positive-density integral is
conditionally SPD but is not identified with a canonical height.  In the
2026 higher-cycle theory the first height for `CH^2(E,2)` pairs on a curve
vanishes, while the second height has no positivity or all-place theorem.
The zero-regulator global higher-height construction also excludes the
nonzero-regulator Eisenstein class.

Assembly may use the Deligne pairing of the pulled-back modular Hodge line
with the fixed `O(1)` on the `t`-line as a natural smooth-locus realization of the
integrated archimedean Gram.  Its regular-locus curvature is strictly
positive in the two coefficient directions.  It may not use the Hodge-line
self-pairing, whose curvature square is zero, nor infer an arithmetic
terminal from local curvature, call this auxiliary pairing a Chow--Mumford
line, or call it the height of `eta`.  The affine Hodge line is the fixed
`O_P1(3)`; the naive parameter extension is `O_P2(1)` and has height
`max(m log 2,n log 3)+O(1)` on `(2^m,3^n)`.  Its boundary base loci leave
the canonical resolved degree open.  Cusp terms, finite metrics, same-owner
comparison and a normalized Common--Roy surplus are still mandatory.

Assembly may not repair the `I_21` boundary using any rational combination
of coordinate symbols and arbitrary base functions.  Horizontal
unramifiedness forces the complete coordinate/base subgroup to
`kappa=s eta+beta` with `beta in K2(Q(t))`.  The zero-cup condition forces
`s=0` by the rank-two Gauss--Manin derivative, and a base class has zero
component-coordinate winding.  A valid repair must therefore be a genuine
higher-level, non-Eisenstein or regulator-kernel class in full `K2(E)`, or
must retain the logarithmic singularity and pay it in a new global height.

Assembly may now use `Sym^h(E_eta)` as a rational same-object owner for the
top theta principal symbol.  Its top filtered derivative is
`h! Sym^h(D)`, and Hasse normalization gives exactly `Sym^h(D)` and the
audited matrix `Sym^h(C)`.  It may not identify the natural `TSym^h`
integral moment lattice with the polynomial `Sym^h` lattice for free: their
comparison index is `product_i binom(h,i)` with logarithm
`h^2/2+O(h log h)`.  This index need not be paid for evaluation against the
perfect integral Hasse dual, but it must be paid if elliptic polarization is
used to identify `TSym^h` with itself.  Nor may it replace the eta power by the known
higher Eisenstein moments; their weights and cohomological degrees differ,
and the moment map is not multiplicative.  A literal Common--Roy attachment
and the full lower-filtration evaluation identity remain mandatory.

Assembly may not seek the `I_21` correction in a universal
`Gamma_1(3)` cuspidal class.  The weight-three cusp space and the parabolic
`Sym^1 H` cohomology both vanish, and restriction to the two cusp boundary
lines is an isomorphism.  A compact descended class therefore has zero
elliptic realization and cannot retain `eta cup {t}`.  Only a class newly
created after the ramified degree-seven base change remains eligible.

Assembly may use the perfect integral pairing
`TSym^h(L) x Sym^h(L*) -> Z`.  In these lattices the Hasse consumer has
index one and matrix `TSym^h(C)^T`.  It may not project immediately to the
distinguished scalar line, whose rank is one and whose higher exterior
powers vanish.

Assembly may not book the `I_21` winding as a rank-two positive height jump.
The strict jump at one boundary divisor is zero and the graph values `7/3`
and `14/3` are different invariants.  Kato's `h_(0,3)` does apply to the
weight-minus-three eta extension; its normalized `I_21` primitive norm is
`21*7^2=1029`.  But `(21,7)` is constant in `(A,b)`, so this local term has
zero coefficient Hessian.  It normalizes the cusp and does not supply the
rank-two interior Gram.

Assembly may use the vector production-Hasse model obtained from
`F(U,V) -> F(1,T)`.  Its matrix at `T=3` is
`binom(i,k)3^(i-k)`, is unimodular, and preserves the full Smith list
`(1,168,...,168^h)`.  The scalar evaluation is a primitive quotient of this
vector endpoint.  This algebraic bridge is not yet the required same-object
edge: assembly must still identify the rows with the same Roy-small
holomorphic function and eta columns after relation totalization, and prove
determinant smallness plus nonzero scalar descent.

Assembly may not send the vector Hasse packet through the current reduced
relation endpoint.  Already for `P=(x)` at its smooth point, the evaluated
Hasse relation matrix has rank `h` and its descended-row space is only the
primitive constant line.  The literal T4 endpoint likewise has free rank
two for every window.  For `h>=2`, assembly must instead construct a
depth-growing nonreduced/Rees fibre with at least `h+1` surviving normal
layers before evaluation; top-symbol compatibility alone does not attach
the lower filtration.
For the principal model `x^nu`, the exact surviving rank is
`min(nu,h+1)`, so assembly must take `nu>=h+1`; a fixed-order thickening is
not admissible.

Assembly may use the exact Roy Wronskian
`det(D^i(Z^jD^aP_N)(z0))=(product j!)(D^aP_N(z0))^(h+1)`.
It proves same-polynomial analytic determinant smallness and nonvanishing
when the selected jet is nonzero.  Assembly may not relabel the orbit
derivatives as integral production Hasse rows, pass them through a
non-tangent relation, or identify their complex scalar with the primitive
integer `a_N` without a new based determinant-line comparison.

Assembly may not use a pure trace-zero class from the degree-seven base map
to cancel the `I_21` winding.  That map has `S_7` monodromy and no nontrivial
deck characters; every trace-zero boundary direction is a difference among
the seven `I_1` fibers, while the `I_21` trace-zero boundary is zero.  The
only formally remaining form was `-eta+beta_par`.  It is also impossible if
the complete componentwise Gersten boundary is canceled: then `beta_par` is
compact unramified rational `K2`, whose Deligne regulator vanishes because
`q=0` and `H^2(Q(2)) intersection F^2=0`; its cup with `{t}` therefore cannot
equal the rank-two nonzero regulator of `eta cup {t}`.  Assembly must retain
the logarithmic eta singularity or change motivic degree/owner.

Assembly may lower the theta depth to the exact normal cutoff while keeping
the Roy five-tuple unchanged: `rho=3/5`, `h=B_N`, `nu=h+1`.  This retains
rank margin `1/10` and improves the top Smith/Wronskian height margin to
`3/20`.  It does not by itself supply the raw-to-Rees augmentation, growing
weighted metric or arithmetic determinant descent.

Assembly may use the fixed-depth corrected Gamma/Rees augmentation
`A_(q,H)(P)=i_q(e_j) tensor Theta_H(P)` with `H=h+1`.  It is primitive of
rank `h+1`, commutes strictly with the corrected adjacent transfer, and its
transport height has exponent `6/5`.  Assembly may not use the uncorrected
production continuation, treat the reverse depth truncations as forward ring
maps, or infer the still-missing arbitrary-relation/four-face comparison,
same Roy-small ownership, weighted T2 metric or scalar determinant descent.

Assembly may not descend the full rank-`r` Wronskian orientation to the
Common--Roy integer by primitive saturation, norm or resultant.  Their
scaling weights under `P -> cP` are respectively `0`, a positive multiple of
`r`, and `r`, while `a_N` has weight one; the old scalar consumer also has
zero `r`th exterior power.  The adjacent quotient
`delta_r/delta_(r-1)=(r-1)!q(z0)` has weight one but loses the multiplicity
gain and is not `a_N`.  Assembly therefore requires a new based relative
determinant-line comparison and cofactor identity on the actual endpoint.

Assembly must not map the corrected Rees carrier to the old reduced
relation/four-face endpoint and claim that all layers survived.  The strict
comparison factors through `Q_H->Q_1` and the reduced free `H_0` rank remains
two.  For a fixed monic principal relation it may instead use the labelled
relative-Rees returned cylinder `z->(-R_Hz,z)`: private unit collars preserve
all `H` layers and commute with corrected Gamma transfer at fixed `H`.
Assembly may not repeat the charged returned minor over every Gamma cell,
which has exponent `9/5`; it must use the unit-collar contraction or only a
bounded number of top channels.

Assembly need not synthesize the primitive scalar generator by Bezout.  Such
generic synthesis has sharp exponent `11/5`.  A nonzero literal chart
determinant is sufficient.  For `r=h+1` Hasse rows, the rank-`r`
Cauchy--Binet selector produces an actual exterior `omega_J` with
`E_J=det(A_J)!=0` and cost controlled by
`binom(n-s,r)/det(C P_ker(B) C^T)`.  The binomial chart cost has exponent
`3/5`; the open field is the same-object Schur-complement Gram.

Assembly may replace the fixed T2 line as the growing positive consumer by
the Hodge metric on `TSym^h(H^1(E)(2))`.  Its determinant is
`I_h(det G)^(h(h+1)/2)`, its Hasse-dual pullback carries the exact Smith
multiplier `168^(h(h+1))`, and its determinant local system is the Tate line
`Z(3h(h+1)/2)`.  The total metric scale has exponent `6/5`.  This does not
authorize an identification with the actual Rees Schur complement or the
Roy Wronskian without a based same-section comparison.

Assembly may use a pointwise adelic determinant argument at `(A,b)=(8,3)`;
global positive curvature on the coefficient surface is not formally needed.
It still must exhibit the same rational line and nonzero rational section at
all places, fix the local norms before using smallness, prove the complex
Wronskian identity and finite integrality, and include the mixed/I21 indices.
The pure Tate target line alone is not a certificate.

Assembly may now use the literal returned-cylinder rows
`B=[-R^T,I]` and `C=[L,LR]`.  They satisfy `CB^T=0` and have exact Schur
Gram `I_H+(LR)(LR)^T>=I_H`; the chart made from the `L`-selected coefficient
columns and all private collars has nonzero integer determinant equal to this
Gram determinant.  This closes the same-object algebraic rank-`H` Schur
field and removes the scalar `a_N` return.  Assembly may not replace `C` by
the naive `[L,0]`, nor transport the Euclidean Gram through a nonorthogonal
collar shear without transporting its metric.

Assembly may not identify the endpoint identity minor with ordinary
derivatives.  On `1,x,...,x^h`, ordinary derivatives give
`diag(0!,1!,...,h!)`; the identity minor belongs to integral Hasse
derivatives.  It must prove `RoyAnalyticHasseLift`: on the same selected raw
columns, the integral Hasse evaluation must equal the analytic divided Roy
derivative rows and inherit their simultaneous smallness.  The present raw
augmentation checker inserts the identity flag and does not prove this
operator identity.

The preceding divided-row requirement is superseded by the exact ordinary
comparison.  Assembly may use
`ev_(V=log 3) coeff_(f^a)Theta_H(P)=D_an^a q_P(0)` on the identical raw
column.  It may not divide the rows by `a!` integrally: the only universal
change is `diag(1/a!)`, already nonintegral for `a=2`.  It must retain the
ordinary rows and charge `product a!` once; this has exponent `6/5`.

Assembly may insert the same-polynomial Wronskian columns directly into the
literal returned-cylinder chart.  With `S=L^T` their determinant is exactly
`det G_Rees * (product j!) * q(V,3)^H`.  The collars therefore preserve
same-column Roy smallness and nonvanishing.  This is an identity over the
residual coefficient base.  Assembly may not call it an integer or a Tate
certificate until it constructs a based all-place comparison with the same
section of `Z(3h(h+1)/2)`.

For a local relation chart, assembly must verify smoothness and the
noncharacteristic condition `Df_1(xi)!=0`.  Only then may it use the
triangular orbit-to-normal change, whose determinant is
`Df_1(xi)^(H(H-1)/2)` and whose fixed-structure cost has exponent `6/5`.
If every conormal generator has zero Roy derivative, full rank `H` is not
available from that orbit.  The geometric coefficient point `(8,3)`, the
production value `T=3` and the contrary-relation point `xi` are distinct
typed points and may not be conflated.

Assembly may not identify production `T`, Roy orbit `t` and relation-normal
`x=f_1`.  The full raw lattice admits strict kernel counterexamples to any
production-Hasse-to-Roy factorization.  It may use a restricted
`ArithmeticOrbitFactorization` only after proving its primitive based map and
inverse on the actual Wronskian columns; analytic Taylor interpolation whose
determinant contains the small value is circular.

Assembly may instead use the orbit-adapted jet lattice `J_H(R)` and the based
identity `X^(h-a)Y^a -> e_a`.  On this lattice `TSym^h(C)^T` has the exact
Smith list `(1,168,...,168^h)` and multiplies the same-column collar
Wronskian by `168^(h(h+1)/2)`.  This closes the lattice and analytic matrix
comparison, not its realization.  Assembly must construct a geometric
`OrbitJetEtaRealization` before transporting the eta Hodge metric, Galois
action, Tate twist or finite lattices.

Assembly may not specialize the residual coefficient variable by declaring
`V=log 3` inside a rational Tate line.  This is a transcendental complex
period point, not a `Q` or number-field specialization; separate values
`log_p(3)` are not completions of one rational scalar, and the standard
3-adic logarithm loses `ord_3(3)=1`.  A valid terminal must pass through a
full Kummer mixed-period owner and prove a rational motivic projection to
the eta Tate line.  The Kummer determinant alone forgets the logarithmic
extension coordinate.

Assembly may now use the finite mixed Kummer owner
`U_A=direct_sum_(j<=A)M(3)^(tensor j)`: rational comparison-matrix selectors
realize `q(log 3)`, their `H`-fold tensor realizes `q(log 3)^H`, and the
collar factor gives the literal complex Roy/Rees determinant.  Ordinary
jets and branch translation are operations on this same object.  A matrix
coefficient of a mixed comparison is not a motivic morphism or a rational
section of a line, so this does not yet authorize an adelic product formula.

Assembly may not obtain the eta Tate section by projecting the present
Kummer owner to a positive pure Tate quotient.  Symmetric powers of a
non-split Kummer extension have no such mixed-Tate Hom; positive Tate
quotients in full tensor powers are alternating determinant directions.
The Roy factor is fully symmetric and all such contractions contain
`v_L wedge v_L=0`.  Passing to `Gr^W` retains one homogeneous coefficient,
not the numerical sum `q(log 3)^H`.  Any repair must change the owner or
construct a genuinely mixed adelic comparison before pure projection.

Assembly may use the explicit semistable Kummer `(phi,N,Fil)` module at
`p=3`, where `log_3(3)=0` is in the filtration and `ord_3(3)=1` is the
nonzero monodromy.  It may not infer that a Kummer or Kummer--eta determinant
retains this extension coordinate.  Nor may it grow both Kummer degree `A`
and eta depth `h` like `N^(3/5)`: the repeated `168` cost then has exponent
`9/5`, above `27/20`.  The formal pair of commuting monodromies still needs
one integral log-syntomic realization at the two-dimensional bad corner.

Assembly may not close the mixed Kummer legs by inserting a coordinate
vector from the opposite realization, by tensoring with the dual, by
Poincare evaluation, by a biextension, or by `tau`-homogenization and then
claim that the logarithm is a pure Tate period.  Natural contractions are
invariant under `L->L+n tau`; their polynomial invariant ring is
`Q[tau,tau^-1]`.  Retaining `q(L)^H` necessarily retains an open,
branch-framed mixed leg.

Assembly may use Kato heights for canonical extension/monodromy classes,
one-motive height pairings for rational paired sections, and Bost slope
inequalities for rational linear maps.  It may not apply any of them as a
lower bound for a chosen off-diagonal period-matrix entry.  That step needs
a new rational rank-one subquotient carrying the literal Roy coefficient
and a proved framed mixed-period Liouville inequality below the active
`N^(27/20)` scale.  Defining the metric from the observed small coefficient
would be circular.

Assembly may not replace the open mixed Kummer coefficient by claiming that
a rational combination of the available one-direction Roy jets extracts a
nonzero coefficient of the full bidegree box.  The exact confluent
Vandermonde rank shows that a specified coefficient needs depth
`(A+1)(B+1)-1`, and even the first universal rational aggregate needs
`A(B+1)`.  Their depth and height exponents are `9/5`, beyond both `T_0` and
`27/20`.  This route becomes admissible only after an independently proved
bounded-spectral-support theorem or a genuinely second small jet direction.

Assembly may use complete ordinary derivatives or branch differences to
extract a polynomial leading coefficient, but only after proving that all
required rows inherit Roy smallness.  Shifted logarithm branches do not do
so.  With the actual `D` jets and `B+1` modes, the sharp Hermite elimination
order is at least `d(B+1)`, of exponent `9/5`; a resultant does not lower
this requirement.

Assembly may use the effective Nesterenko--Waldschmidt measure for
`P(log 3)`, but its current cost exponent is `18/5`, and after the Wronskian
it is `21/5` versus a negative scale `39/20`.  Multiplicity repetition does
not change the `9/4` deficit.  It may not cite qualitative transcendence or
a fixed-degree/fixed-number-field measure as the missing quantitative bound.

Assembly may pursue the explicit two-direction closure.  With
`N=partial_Z`, `E=W partial_W`, `D=N+E`, the Lagrange spectral projector
`R_(j0)(E)` followed by `(D-j0)^i0` returns a nonzero integer coefficient
with depth and height exponent `6/5`.  To use it, assembly must first prove
simultaneous smallness of `D^kE^bP` through every `b<=B` on the same Roy
lattice.  The current convex-body repetition reaches only exponent `1/10`,
not the required `3/5`; analogy with RH multilevel theta is not a supplier.

Assembly may use the 2026 arithmetic-`D` counting theorem on the genuine
five-coordinate logarithmic trajectory, for which the two-log relation at
`z=2` passes the `k<sqrt(n)-1` gate.  It may not infer that the distinguished
point leaves the exceptional cover: the relation produces only that one
intersection.  The Roy grid belongs to a different `C^2` trajectory, leaves
fixed compact sets, and has node exponent `33/25` below the hypothetical
disc-count exponent `12/5`.  A new functional relation-transport theorem is
required before counting can return information to the target point.

Assembly may not treat the two Roy grid directions as two tangent
derivations: every grid shift is `exp(sD)`.  Recovering `E` from all curve
samples is full rank-`(A+1)(B+1)` interpolation with exponent `9/5`.
Transverse root-of-unity fibers have a cheap Fourier inverse, but they need
`B+1` genuinely independent complex outputs and no current equivariance
makes them jointly Roy-small.  Production Hasse, ambient PD and local
divisibility do not change this owner/smallness requirement.

Assembly may not impose bounded `W` support blockwise and then add the
exterior gains while charging only a maximum cost.  A constant-width block
has dimension exponent `6/5`, below the `17/10` Waldschmidt loss; blocks
retaining the original gain require width exponent above `1/2` and leave
less than `1/10` block exponent.  All determinant-line logarithmic costs add
with the gains.  Any sparse repair needs a new shared-cost or incoherence
theorem.

Assembly may use the integral Pascal basis `binom(E,b)`, but it is only a
unimodular change of the full-rank Euler packet.  Known Mahler--Pade,
multiderivation, zero-estimate and Katz-theta results do not supply a common
archimedean vector norm for its `B+1` components.  The remaining admissible
target is a same-object rank-`B+1` `EulerThetaVectorSupplier`, or a proved
certificate-specific quotient on which the existing curve observations
have a subcritical right inverse.

Assembly may not count one rank-`B+1` Euclidean norm inequality as one
scalar smallness condition.  Its complex ball volume contains
`epsilon^(2(B+1))`; Fourier/Parseval and RMS normalization preserve this
rank.  Current vector Minkowski balance reaches only exponent `11/10`, not
`27/20`, and at the target exponent requires effective Euler-rank exponent
below `1/10`.  A shared-cost claim must prove an actual rank collapse or an
independent arithmetic norm identity.

Assembly may use OpenAI tensor Euclidean geometry to price shared discrete
labels, including the `W(S)log_2(B+1)` organizational cost.  It may not use
that price as an archimedean norm: spectral prices are invariant under every
nonzero local scalar multiplication and hence cannot detect
`exp(-N^u)` smallness.  The shared diagonal label is also not the full list
of independent Euler functionals.

Assembly may use the unit-Smith top-coefficient inverse on a genuinely
reduced fixed-degree curve quotient at cost exponent `6/5`.  It may not
apply that inverse to the current relative-Rees object: the base relation
does not remove the auxiliary `W` modes, and the endpoint retains
`B+1` normal layers of total rank `Theta_G(A(B+1))`.  Any replacement must
be a predeclared rational certificate-specific quotient that kills the
explicit Hermite and Euler tangent-jet kernels while preserving the same
nonzero Roy certificate and a subcritical integral inverse.

Assembly may use the exact complex-time identity obtained from the integer
Euler spectrum: `A+1` samples at
`i(theta+2 pi l)` recover `exp(i theta E)` with algebraic cost exponent
`6/5`.  It may not assume those distant samples are Roy-small.  They lie at
height `Theta(A)`, and current Turan--Nazarov continuation sees confluent
order `(A+1)(B+1)` and loss exponent `9/5`.  This route needs a new
same-polynomial long-imaginary-orbit estimate with loss `o(N^u)`.

Assembly may use the relation-curve tangent field and its two lifts, but it
must respect their incompatibility.  The exponential lift gives
`lambda D` and inherits Roy smallness; the lift descending through fixed
`2,3` gives `lambda partial_Z` without such smallness; their difference is
`lambda E`.  Gauss--Manin and curve `D`-modules have only the single tangent
principal symbol and do not supply simultaneous control of both lifts.

Assembly may not replace the full Euler packet by fewer random Gaussian or
Fourier observations without first proving a predeclared low-complexity
arithmetic class.  The unrestricted sphere has Gaussian-width-squared
`Theta(B)` and every proper Fourier row subset has an exact invisible
kernel.  Ordinary mode sparsity is incompatible with the active budget:
Roy selection needs `kappa>1/2`, while Euler recovery needs `kappa<1/10`.

Assembly may not claim that retuning the Roy five-tuple places the periodic
samples inside the small disk or makes full confluent continuation
subcritical.  The direct and continuation chambers have exact positive
slack certificates `r+h+w+a+q=0` and `r+h+w+c=0`, respectively.  Every
admissible tuple has `s1<t0` and `u<t0+t1`.

Assembly may use the optimal minimal-sample periodic formula, but its radius
`pi A+O(1)` is forced.  More generally, `m` complex time nodes with `K`
consecutive derivative levels and radius `rho` must satisfy
`A(B+1)<=3mK+4B rho`.  Thus moving the samples into the current disk restores
product-rank exponent `9/5`; a `q`-Hermite or theta/Gaussian rewrite does
not by itself remove its conditioning or arithmetic cost.

Assembly may exploit the degree-`A` polynomial dependence on the period-cell
index.  It may not infer the unobserved `A+1-O(r)` cells from coefficient
height or a homogeneous analytic continuation theorem.  More strongly, it
may not assume all-phase `ArithmeticPeriodCellObservability`: the highest
nonzero Z-row of the actual Waldschmidt polynomial, Fourier Parseval and an
exact finite-difference row force some phase to escape above `k!pi^k` after
an exponentially small prefix.  Any surviving consumer must use a
signed/exterior combination, a phase-specific auxiliary object, or a local
Euler readout that does not require scalar smallness of the full packet.

Assembly may use the common Kummer period-cell owner and the unimodular
Pascal change from cells to finite differences.  It may not infer a
subcritical inverse for a short prefix: the unique monodromy-equivariant
rank-one quotient is the leading coefficient and requires all `A+1` cells.
The full determinant is pure Tate, and the standard full exterior cost has
exponent `12/5>27/20`; moreover one selected polynomial supplies only one
cell vector, not a full family of jointly small columns.

Assembly may not use integrality and coefficient height alone to propagate
prefix smallness.  There are allowed integer polynomials whose first `r`
branch values have negative exponent `77/50`, yet a later branch value is
at least `k! pi^k` for some `k>=r`.  A successful restriction must prove
that the actual Roy grid and derivative constraints exclude these escaping
near-kernels on the same selected coefficient lattice.

Assembly may use Baker--Wustholz only for linear forms.  It may not invoke
an arbitrary polynomial lower bound in `log 3` and `2 pi i`, since that
would already prove the relevant algebraic independence.  Recasting a
rational-angle cell as one logarithm is legitimate, but the fixed central
measure costs exponent `18/5` and the optimistic growing cyclotomic-norm
reduction costs `27/5`, both above `27/20`, before nonuniform constants are
charged.

Assembly may package all cyclotomic conjugates as a vector or adelic bundle,
but it may not treat this as a degree-free estimate at one chosen branch.
Restriction of scalars has rank exponent `9/5`; one complex place has
normalized Arakelov weight `2/d`; and the coherent one-log coordinates use
different logarithm arguments, so they are not a field trace.  Isolating
siblings costs exponent `8/5` centrally and `9/5` on distant cells, above
`27/20`.

Assembly may select different auxiliary polynomials for different phases and
add branch inequalities to the affine-box construction.  It may not close
that construction with the ordinary cyclotomic norm: if `delta` is the
height exponent and `c` the effective readout-degree exponent, dimension
forces readout survival only for `delta+c>u`, while a subcritical norm
requires `delta+c<u`.  Exterior packets multiply both ledgers by the same
rank and do not remove the contradiction.  A valid repair needs a proved
primitive rational/unit minor or an independent finite-place gain on the
same selected objects.

Assembly may combine phase and cell indices through DFT, Hankel, Toeplitz,
Prony or large-sieve formulas, but it may not count the resulting table as
rank `A+B`.  On the full exponential-polynomial box its recurrence rank is
`(A+1)(B+1)`; the current cell prefix requires phase-count exponent at least
`57/50`, and the confluent inverse loses exponent `9/5>27/20`.  A valid
`ArithmeticRestrictedPhaseCellFrame` must prove a better bound specifically
on the actual integer Roy short lattice and preserve the same nonzero
consumer.

Assembly may use exact origin multiplicity to extend scalar Taylor smallness
from radius exponent `33/50` to every exponent below `3/4`.  It may not call
this recovery of all period cells: `3/4<6/5`, and in the full capacity range
the only universally forced condition on `P(Z,1)` is `P(0,1)=0`.

Assembly may use the exact specialization-index formula
`|c-1|^T Delta_(A,B-1,T)/Delta_(A,B,T)` and the singular `c=1` factorial
formula.  It may not treat either full-rank lattice index as common scalar
content; the factors can be distributed among different Smith directions.

Assembly may now use the stronger fixed-level theorem at `c=3`: the
truncated-log conormal gives
`D_max>=2^(T-A floor(log_2(T-1)))=2^(T-o(T))` in the active range
`T<=B(A+1)`.  In the stable range `B>=T`, all non-top factors together cost
only `2^(O(A log T))`.  It may not infer from this that the selected short
vector has nonzero conormal read, nor call the generic `O(T)` balanced-row
height subcritical.  Those are the two remaining clauses of
`StableTopConormalCompression`.

At moving levels `c=3^n`, assembly may use the sharper principal-scale order
`log m_n=Tn log3-o(Tn)`; the gcd/denominator loss is only
`O(An log T)=o(Tn)`.  It may not invoke Minkowski as an `o(Tn)` height
compression, since its exponent is `A/(A+1)->1`.  Any exceptional short
same-order character is forced by exact Hankel rigidity to be a rational
geometric row.  `GrowingAdelicLogApproximation` is now proved in the
obstructive direction by consecutive diagonal Pade pairs and one aggregate
cross-integer:

```text
log H(P/Q)>=(1/2-o(1))Tn log3.
```

Thus assembly may use this bound to rule out `o(Tn)` same-character
compression.  It may not convert that negative result into short-body
survival or a nonzero Roy conormal read; those are different interfaces.

Assembly must distinguish the nonzero target integer read `tau(P)`, the
primitive source read `g(P)`, and a finite reduction `g(P) mod M`; the last
is strictly stronger.  It may not infer any of them from high rank of the
Roy-short span.  The actual family `P=(W-3)Q` preserves Roy smallness at
subcritical extra cost, has rank exponent `9/5` up to the known `17/10`
loss, and lies identically in `R_3=0`.  Thus a valid proof needs
`StableTopConormalShortBodySurvival`; any named finite residue additionally
needs `PrimitiveSourceResidueSurvival`.

Assembly may not impose `tau(P)=1` without checking the content of `tau` on
the saturated origin lattice: an exact audited window has `tau=4g`, so the
literal slice is empty.  Replacing it by the primitive slice `g(P)=1` creates
an inhomogeneous covering problem; homogeneous box differences return to
`g=0`.  Nor can the current largest-cell entropy delete `(W-3)`, since the
ideal-exclusion exponents are `11/5<27/10`.  The required new theorem is
`AffineConormalRoySelection(N)`, including quantitative polar separation
`1<=||y||_1 epsilon+H||r||_1` for `g=A_an^t y+r`.

Assembly may explore geometric levels `c=3^n`; logarithmic `n` formally
raises `T log|c-1|` to the principal scale at a real Roy node.  Before any
such gain is counted, it must prove `SimultaneousPeriodicSmithTransversality`:
one fixed selected polynomial is nonzero in every credited highest cyclic
quotient, the level-dependent covectors land in one common unsaturated
determinant line, and the analytic comparison reads that line with total
loss `o(N^u)`.  The exact `(A,B,T)=(2,2,5)` return `2Z^2` shows why a large
maximal Smith factor alone is insufficient.  More strongly, one valid
polynomial has content only `2` at both `c=3` and `c=9`, while those complete
image lattices have maximal Smith factors `8` and `8192`.  Its content is in
fact exactly `2` for every odd `c`, so merely taking more `3^n` levels cannot
establish the required transversality.

Assembly may use the explicit identity
`L_(c,T-1)(R_cP)=(c-1)^T S_P(c)` with `deg S_P<=B-1`.  It may not identify
this last-jet row with the highest Smith character: an exact example has
contents `4` and `1536`, respectively, and the Eulerian row height has the
same `T log c` scale as the raw divisor.

Assembly may choose actual highest Smith data at several levels, but it must
first normalize them as integral source rows `g_c` and declare any finite
reductions `g_c mod m_c`; the target cokernel characters pull back trivially.
Each `g_c` is one scalar row.  `L` such rows leave common-kernel rank at least
`(A+1)(B+1)-T-L`; even `B+1` levels leave the full `N^(9/5+o(1))` power.
Any survival claim must concern the actual short lattice, not merely nonzero
returns or independent quotient rows.

Assembly may not regard `R_3(K),R_9(K),R_81(K)` as a nested theta tower.
Their exact HNF transitions contain denominators `67/2` and `-115/8`.
Accumulation through a common target requires newly declared comparison maps,
a high-rank terminal lattice, and a signed finite/archimedean slope ledger.

Assembly may distinguish mere escape from a finite Smith kernel from hitting
a prescribed coset, but it may not infer even mere escape from homogeneous
short vectors or ordinary successive minima.  A full-rank index-two lattice
example has last minimum at most one while its unit ball misses the nonzero
coset, with relative escape minimum `d/2`.

For exact-linear proxies, dimension forces escape only when the quotient-row
rank exceeds the uncontrolled short-space codimension.  The selected `B+1`
packet fails by exponent `11/10`; even every real Roy grid level fails by
`26/25`.  A valid `TopSmithShortBodyEscape` proof must provide actual
quotient-image rank, discrepancy/counting, relative escape control, or a
proved structured incoherence estimate.

Assembly may place all `L_c=R_c(K)` in the common rational coefficient
space, but the natural inclusion index has the loss sign
`deg L_c=deg P_0-log[P_0:L_c]`.  Smith normalization consumes the full index
through determinant `[P_0:L_c]^(-1)`; counting both is double counting.

Assembly may use a direct-sum level target only with the diagonal image of
the same source `K`.  Its finite owner is
`Sat(Phi_C(K))/Phi_C(K)`, not the product of all coordinate indices.  Full
geometric-level interpolation also pays Vandermonde height
`Theta((A+1)B^3)`.

Assembly may not assume the canonical Smith-normalized maps form a tight or
nearly-tight frame: the exact three-level Gram example admits no nonzero
scalar tight-frame weights and has equal-weight condition number above
`2500`.  A `CommonRoyThetaTowerFrame` must introduce and account for a new
metric/correspondence and prove one global slope inequality on the same
labelled diagonal image.

Assembly may use the exact quotient-Poisson identity and its compact-bump or
Gaussian-tail sufficient criteria.  It may not infer their Fourier-tail
bounds from total index, volume, or ordinary minima.  The missing datum is
anisotropic separation of every relevant shifted dual coset.  Moreover, even
granting perfect uniformity and independent multiplication of the complete
indices from all `N^s1` real-grid levels gives joint log exponent only
`u+2s1=267/100`, below the analytic-cell exponent `2u=270/100` by `3/100`.
Thus quotient-aware largest-cell pigeonholing still cannot force escape.
This optimistic ledger already grants separately chosen source moduli as
large as the complete target indices; those indices are not automatically
source-quotient orders.

Assembly may not identify `ell_c/D_c in Hom(P_0/L_c,Q/Z)` with a source
escape character.  Its pullback through `R_c` is the integral row `g_c` and
is zero in `Q/Z`.  Source escape requires a separately owned `g_c mod m_c`.
Independence of these rows is insufficient: Gaussian and autocorrelation
Poisson kernels have nonnegative shifted-coset masses, and the literal
seven-row packet admits an aligned body with rank-15 exact kernel and no
escape.  Any cancellation claim must meet
`SignedActualBodySmithFourierCancellation` on the actual body.

Assembly may invoke ordinary primal-dual transference only with its actual
type: a short vector of `Gamma*` need not be a nontrivial quotient character.
Even a short element of `Gamma*\Lambda*` is not by itself an escape witness,
because a Waldschmidt polar analytic vertex costs `exp(N^u)`.  Any dual route
must prove `QuotientConormalSubcriticality` on the same class: analytic-row
ownership `o(N^u)` plus nonzero pairing with the actual Roy-short vector.

Assembly may use the finite positive weighted certificate
`(1,1/100000,1/292)`, whose exact condition number is below `40`, to motivate
a structured metric theorem.  It may not choose the target metric post hoc,
nor claim that generic operator scaling preserves the integral labels or is
subcritical.  A valid `LabelCompatiblePeriodScaling` must predeclare the
labelled metric and charge its condition, denominators, determinant,
dual norms and owner transitions by `o(N^u)` uniformly.

Assembly may also use the predeclared degree weights
`lambda_(3^n)=3^(-2n(B-1))` and their exact three-window Loewner
certificates.  Their projective height has exponent `63/50<27/20`, but this
does not authorize literal integral block scaling: its optimal determinant
cost is `(A+1)(B-1)log 3 floor(L^2/4)` and already has exponent `9/5` for two
levels.  A valid use must prove `ProjectivePowerWeightedFrame` or a genuine
`OncePaidPowerWeightDeterminantLine` cancellation on the same owner.

For the projective analytic route, assembly may reduce the growing lower
frame bound to `TwoLevelHNFProjectorCoercivity` at `c=3,9`, because all later
summands are positive semidefinite.  `UniformPowerWeightedUpper` is now
proved: lower-column-HNF path expansion gives `||H_c^(-1)||_2<=2^A`, hence
the weighted summand is at most `4^A(B+1)c^2I`, with uniform logarithmic cost
`O(A+L+log B)=o(N^u)`.  Summation costs only `log L`.  Any all-`B`
formulation must still use `beta_B=max(1,B-1)`, since the uncorrected `B=1`
family has an exact unnormalized `1+c^2` direction.

The remaining lower clause is equivalently the explicit
`TwoNodeConfluentChristoffelRatio`: for the stacked normalized `c=3,9` map
`mathcal A`, prove
`Delta_q(mathcal A)/Delta_(q-1)(mathcal A)>=exp(-o(N^u))`.  The ratio equals
`1/trace(G_2^(-1))` and differs from `lambda_min(G_2)` by at most a factor
`q`.  It also equals a full confluent Gram determinant divided by the sum of
the `q` codimension-one row-deletion Gram determinants.  A nonzero
determinant, separate top Smith directions, or the proved upper estimate
does not establish this adjacent-exterior comparison.  The three exact
growing-shape certificates remain finite evidence only.

Assembly may replace `(3,9)` by coprime-base fixed levels such as `(3,4)`,
but coprimality alone is not a lower-frame theorem.  In particular every
`2^T x+3^T y=1` satisfies
`|x|>=(3/2)^T-2^(-T)`, so direct Bezout extension of a selected deleted-row
minor pays `Theta(T)`, at the forbidden principal scale.  A coprime-level
argument must cancel the top factors fraction-free or compare the complete
cofactor square sums; gcd one and nonzero individual minors are insufficient.

Assembly may change coordinates only after transporting the body, lattices,
Smith kernel, polar and dual classes together.  Under this owned transport,
the escape radius, quotient-dual distance and exact Poisson mass are
invariant.  Hence frame conditioning and quotient escape are not independent
gains.  A combined `LabelCompatibleQuotientConormalFrame` must establish
both clauses on the same owner; an `exp(o(N^u))` metric comparison cannot
turn a critical `N^u-o(N^u)` conormal cost into an `o(N^u)` one.

Assembly may use the origin Taylor packet through every imaginary radius
exponent below `3/4`, but it may not count those cells as distinct geometric
Smith levels.  All `z=2 pi i n` have `exp(z)=1` and factor through the one
owner `R_1(K)`; only real nodes `z=n log 3` produce `R_(3^n)(K)`.  Thus `s1`
cannot be replaced by `3/4` in the joint finite-index exponent without a new
owned `ImaginaryRealReturnCorrelation` theorem.

## Hermite-residue and derivative-conormal assembly rules

Assembly may replace an arbitrary rational origin-kernel basis by the
canonical residue rows from `X^s/product_j(X-j)^(A+1)`.  It may also use
the exact anti-triangular pairing and the fraction-free projector/HNF
Riccati recurrences.  It may not clear the residue denominators as if they
were a unimodular integral basis.

The two-level lower ratio remains open.  In particular, positivity of the
rank-one Christoffel update gives only a one-sided scalar inequality, and
the actual HNF transitions differ at levels `3` and `9`.  The exact finite
counterexample `(A,B,T)=(1,2,3)` forbids claiming universal literal
top-factor divisibility.  Any accepted proof must establish the active
asymptotic residual-valuation bound, not finite-shape termwise cancellation.

Assembly may use the theorem that `K` complete returns have rank at least
`(A+1)K-T` on the origin kernel.  It may not infer top-conormal survival
from complete-return survival: the scalar stack has rank at most `K`, and
its common kernel can contain vectors with nonzero complete return.

For the same Roy polynomial, the derivative reads
`a_(c,T) R_c D^h` may be credited individually with their proved modulus
`|c-1|^(T-h)/gcd(|c-1|^(T-h),L_T^A)`.  Over selected prime levels
`c=p+1`, `N^3<p<2N^3`, determinant descent and grid nonvanishing prove the
square stack is invertible.  Hence every nonzero Roy-short vector has a
nonzero derivative-conormal read.  This does not prove the same claim at
fixed `c=3`.

The selected-level rank theorem may not be credited as a product-formula
gain.  The exact common clearing is `(T-1)!`, not the older `L_T^A`, but the
primitive row still has height at least `(T-1)log p-O(log T)`.  A balanced
residue representative is not enough: changing it by modulus multiples can
replace the Roy-small analytic combination by uncontrolled return
coordinates.

Assembly may extract `product p^(T-h)` from any already selected nonzero
row-labelled minor.  It may not assign those primes to the Smith content of
the full rectangular packet; the exact Smith list `[1,2,4]` provides a
counterexample.  Closing one scalar requires
`PrimeDerivativeConormalAnalyticBridge`; closing a labelled exterior minor
requires `LabelCompatibleQuotientMinorBound` for the same Roy columns.

Assembly may use `det(J_(3,T)J_(9,T)^(-1))=1/4` and the HNF path bounds for
one relative transition.  It may not infer the final mixed-level
Christoffel estimate by multiplying those bounds over `T`, since that pays
`O(qT)`.  The common factor `gamma_T` must first satisfy
`OriginContentIncrementSubcritical`, and a final-product or telescoping
argument must then control the two unequal congruence chains together.

Assembly may discard every `p>B` contribution to the origin-content
increment as `o(T)`, using the proved factorial-ratio valuation theorem.  It
may not discard `p<=B`; `OriginContentIncrementSubcritical` is open exactly
on that small-prime sum.

Assembly may use

```text
Q_(h+1)=(1+X)((T-h)Q_h+XQ_h')-X^hC_h.
```

It may not claim that cross-`h` differences eliminate the boundary at full
rank.  Complete cancellation leaves rank at most `A`; a rank-`r` minor must
retain and control at least `r-A` boundary directions on the same Roy-short
columns.

An RH-style theta argument is admissible only after constructing
`PrimeDerivativeAdelicPairingBridge` and proving
`AdelicPairingToPrimeDerivative`.  Finite gain, all infinite-place norms,
nonvanishing, index loss, denominator loss and rank loss must belong to one
global family/covolume and one strict budget.

Assembly may form the canonical same-object lattice `Gamma=M Beta` and use
Cauchy--Binet, but it may not count this as a net adelic gain.  The finite
factor and the Euclidean Pluecker coordinate have identical homogeneity;
after normalization only a nonzero integer minor remains.  Unimodular basis
changes do not alter this, and non-unimodular concentration must pay its full
covolume index.  A valid `PrimeDerivativeAdelicPairingBridge` must therefore
add a nonhomogeneous/anisotropic Roy analytic norm that controls at least
`r-A` boundary directions.

Assembly may use the scalar diagonal Pade bridge for the first two moment
coordinates.  It may not lift it by symmetric power: the projective height
becomes `H(x)^A` and the determinant exponent is `A(A+1)/2`.  A Pade-based
completion must instead prove `NonfunctorialHermitePadeBoundaryFrame` on at
least `r-A` boundary directions.

Assembly must place any proposed anisotropic norm on the canonical quotient
`Y_I^bd=Q^r/im(L_I)`, where the selected packet is entirely boundary-owned
and the dimension is at least `r-A`.  Existing T2 Gram statements cannot be
imported until `BoundaryRoyT2Realization` supplies a based intertwining map
from this quotient to the actual assembled T2 source.  A dimension-45 local
fibre is not a growing-rank substitute.

Assembly may not define the desired target metric by conjugating a source
metric through `Beta_I^(-1)`: its determinant loses exactly
`det(Beta_I)^2`, so the covolume budget cancels the apparent isometry.  The
anisotropic metric must come independently from a Roy analytic kernel or
period estimate.

Assembly may use the proved finite-difference endpoint block and the
`p`-adic Taylor top-boundary filtration for `p<=B`.  It must treat
`SmallPrimeHalfRankStability`, pointwise high-multiplicity zero increment,
and the high-multiplicity factorial-quotient divisibility as false.  The
explicit counterexample has `(A,B,T,p)=(11,8,47,3)` and `gamma_47=3`.
Any small-prime completion must instead bound the weighted positive
variation `delta_p(T+1)-delta_p(T)` in aggregate by `o(T)`.

Assembly may use the intrinsic boundary section
`theta_I=Z_I Beta_I=Z_I R_I`, its rank at least `r-A`, its fixed quotient
metric, and the exact tropical-Pluecker formula for the local lattice
index.  These now provide a single typed owner for finite divisibility,
infinite norm and nonvanishing.  Assembly may not infer analytic smallness
from that construction: it must prove `BoundaryRoyAnalyticEstimate` for
the actual Roy-short columns in the predeclared quotient metric.

Changing the quotient weight is not an analytic estimate and pays exactly
through the Gram determinant.  Likewise, an Eisenstein--Pisot node may not
discard its unique large embedding as a rational line, and small conjugates
do not make the `h=0` normalized boundary vanish without an additional
overtruncated Hermite--Pade construction.

Assembly may use the exact balanced Smith spectrum of an Eisenstein--Pisot
restriction-of-scalars layer, including its accumulated block-diagonal
rank-`r` valuation.  It may not count Taylor contraction at only the small
conjugates as a rational adelic gain.  The full Galois orbit restores the
large conjugate and has no surplus after the common Smith normalization.
Any such route must additionally prove `LargePlacePisotCanceller` on the
same exterior section and charge the power-order/maximal-order index.

Assembly may use the canonical basis-invariant quotient exterior variable
`Q_I(S)` and the proved conditional same-minor selection lemma.  It may not
infer its required first moment from volume sampling, Lorentzianity,
restricted invertibility, or finite tropical scores.  These data survive a
scaling that makes every actual boundary exterior arbitrarily large.  A
valid random route must prove `AdaptiveBoundaryJointMomentProvider` for the
actual Roy boundary map.

Assembly may use ordinary multiple-orthogonal Pade remainders only after an
explicit same-section comparison.  The Rivoal Cauchy remainder is not the
actual coordinate `p^h E_h(p)`, and applying the same quotient matrix does
not remove its logarithmic coefficient.  Perfectness at one multi-index
provides one denominator line, not `d>=r-A` exterior directions.  Therefore
it does not currently supply `BoundaryRoyAnalyticEstimate` or preserve the
exact finite tropical-Pluecker factors.

Assembly may replace ordinary endpoint jets by Hasse jets at a total
weighted loss at most `log(A!)=o(T)`.  It may remove the known
factorial-quotient baseline and all primes `p>B`; it may also use shallow
residue-tree stability through depth `floor(log_p B)`.  The remaining
small-prime obligation is exactly

```text
sum_(p<=B) eta_p log p=o(T).
```

It may not use an initial-derivative-segment load formula: that formula is
false for Hasse jets.  Nor may it replace the full problem by a naive
integral zero-polynomial model modulo `p^e`: that model misses corrections
which live in the saturation of the Hasse row lattice.  The exact owner is
the rank-one quotient
`Lambda_E(T+1)/(Lambda_E(T)+Z_p v_T(E))`, and the endpoint gain is its lost
layer count.  A proof still needs the saturated-layer exchange bound by the
factorial baseline plus `ceil(log_p T)`, or an aggregate substitute.

Assembly may use the exact operator identity

```text
D=log(1+Delta)=sum_(k=1)^T (-1)^(k-1)Delta^k/k
```

and charge its optimal one-derivative clearing by `lcm(1,...,T)`, whose
`p`-depth is `floor(log_p T)`.  It may not apply the full-integer-set theorem
directly to the finite endpoint window: forward differences leave that
window.  The required compatibility is `FiniteWindowSaturatedLogBridge` on
the actual primitive rank-one saturated quotients after the factorial
baseline.

Assembly may identify iid random boundary exteriors, Christoffel kernels,
Cauchy--Binet and the top exterior operator ideal with the exact determinant
`det(G_I)det(theta_I C theta_I^T)`.  It may not count these presentations as
separate smallness gains.  A valid selection theorem must lower-bound the
joint mass of finite-good minors with nonzero boundary exterior and upper-bound
the moment on that same distribution.  Separate marginals, arbitrary zero
mass, or an observation seminorm without restricted coercivity do not close
the gate.  The remaining record is `BoundaryChristoffelJointKernelProvider`.

Assembly may use the canonical higher conormal readout

```text
rho_h([g])=delta^h(g)/h! mod p
```

for any Roy axis transverse to the relation prime.  At least one such axis
exists, and after one fixed localization it returns the line generated by
`f^h` to the reduced endpoint by multiplication with the unit
`(delta f)^h`.  Assembly may not promote this to return of the whole
conormal grade.  On the generic-LCI associated graded, the symmetric-algebra
readout is integral and `h!` is exact numerator divisibility.  Assembly may
not transfer that cancellation automatically to the ambient Roy/Hasse row
lattice.  It must prove `IntegralTransverseHasseOwnerBridge`: a based
factorization on the actual finite window, ownership of the cumulative
transverse scalar `u^(H(H-1)/2)`, and preservation of the same labelled
Roy-small boundary minor.

Assembly may strengthen the single-axis rank by the generic normal-rank
bound `r>=ell-d`.  Its degree-`h` symmetric Hasse quotient has rank
`binom(h+r-1,r-1)`.  It may not use this localized rank as an integral
production rank until `IntegralMultiaxisConormalOwnerBridge` owns the chosen
Jacobian minor, its powers, and the same finite and infinite labelled object.

Assembly may not attach the full symmetric conormal rank to the present
scalar Roy packet.  The exact identity
`delta^alpha q_(m,k)=m^alpha q_(m,k+|alpha|)` makes all total-order-`h`
multiindices at a fixed node scalar multiples of one value; mixed derivatives
vanish at axis nodes.  Full multiaxis use requires a separately proved
`MultiaxisRoySymmetricProvider`, not formal tensor notation or a direct sum
of pure-axis jets.

Assembly may replace the adjacent small-prime endpoint gain by the exact
length of the cyclic truncation kernel

```text
K_T=ker(C_+(T+1)/C_-(T+1) -> C_+(T)/C_-(T)).
```

It may bound this length by the exponent of the full endpoint quotient, but
may not claim that `lcm(1,...,T)` kills that quotient: the exact instance
`(A,B,T,p)=(16,7,51,2)` requires exponent `6`, whereas
`floor(log_2 51)=5`.  The actual exchange target survives this example.
The full-quotient ceiling-log bound is false too: at
`(A,B,T,p)=(25,6,78,2)` an endpoint column has exact index `2^8`, exceeding
`2^ceil(log_2 78)=2^7`.  The adjacent gain is only `2`, equal to the
factorial baseline.  Closure therefore requires a direct cyclic-kernel
theorem or a factorial-baseline subquotient with logarithmic residual kernel.

Assembly may not import the desired cyclic-kernel bound from existing
integer-valued-polynomial results.  Bhargava--Johnson use the stronger mixed
divided-difference owner, finite-set derivative Hermite theorems do not bound
the truncated Smith quotient, and Farhi's LCM theorem is global without an
endpoint boundary.  A new based comparison to the actual cyclic truncation
kernel is required.

Assembly may identify ordinary Roy jet coordinates with the principal
associated-graded flag only after choosing a split principal chart; there the
map is the identity on the same columns and prefixes, followed by the
transverse diagonal `u^h`.  It may not replace this graded extraction by
ambient ordinary derivative rows.  The example `p=(x)`,
`delta=partial_x+partial_z`, `P=z` already changes the degree-one readout from
`1` to `2`.  The two factorial determinants have different owners.

Assembly may use the exact last-coordinate residual ideals
`J_E(T)=p^alpha_E(T)Z_p` and the identity
`K_T=J_+(T)/J_-(T)`.  It may not bound this kernel by `v_p(A!)`: at exact half
rank `(A,B,T,p)=(3,15,30,5)`, its length is `1` although `v_5(3!)=0`.
Consequently the stronger `A!` endpoint-annihilator shortcut is not a valid
remaining route.  Closure still permits, but must prove, the original
factorial baseline plus a saturated-layer logarithmic estimate for the
residual-ideal ratio.

Assembly may replace the consecutive-node Hasse matrix by its exact
finite-difference/log-Toeplitz normal form
`diag(n!)[z^n](z^m log(1+z)^i/i!)`.  The row and column basis changes are
integral unimodular, and the common `v_p(T!)` marginal cancels between the two
endpoint systems.  It may also set the endpoint gain to zero in the proved
range `B+q>T+1`.  Outside that range it may not assume the remaining
log-Toeplitz determinantal divisors, the `(q-1)!` endpoint annihilator, or the
saturated-layer logarithmic bound.

At the critical first tail `T=B+q-1`, assembly may use the exact formula
`alpha_(B+1)=min(alpha_B,v_p(T!/q!))`.  This reduces the gain to
`max(0,alpha_B-v_p(T!/q!))`, but it does not supply the still-required bound
on `alpha_B` itself.

For a localized rank-`r` generic-LCI chart, assembly may use the exact
relation-side return `Sym^h J` and the prefix Jacobian owner
`Delta^binom(H+r-1,r+1)` on the same labelled window.  The rank-one owner
`u^(H(H-1)/2)` is its specialization, not an additional factor.  Assembly
may not attach this block to the current scalar Roy packet when `r>1`:
fixed-node total-order rank is at most one, and algebraic totalization does
not create analytic coordinates.  A new linear multivariate/tensorized Roy
provider is required.

At the critical layer, assembly may replace the unknown old-depth inequality
by the equivalent missing-corner statement
`Delta^(B-1)f^[q](0) in Z_p`, or primally `z^(B+q-1)/q! in M_B`.
It may now treat this as proved for every `B,q>=2` and every prime: applying
the determinant-one `B=2` identity to `Delta^(B-2)f` gives an integer Bezout
certificate in the original Hasse columns.  The 684-instance DVR scan is
only an independent consistency check.  This permission does not extend to
the noncritical multirow saturated-layer exchange bound.

Assembly may use the finite `r=2,H=3` linear provider on one polynomial
coefficient lattice: its six ordinary multijets have full analytic rank,
selected minor `4`, and same-labelled conormal owner `4 Delta^4`.  It may not
promote the one-node `Q^(-1/3)` pigeonhole estimate to the required Roy halo.
Simultaneous multi-node smallness, relation descent, nonvanishing and the
weighted boundary exterior must be proved on this same lattice.

Assembly may now use the rank-two Taylor-polydisc halo on the full linear
coefficient lattice.  The current exponent tuple has strict volume and
Cauchy margins `11/20` and `7/100`, respectively, and yields many independent
columns uniformly small on the whole `K`-scale bidisc.  It may not identify
the adaptive controlled coefficient wedge with the adaptive small analytic
minor, nor replace either by the prescribed six low multijet labels: the
based determinant-line intertwiner and fixed-frame survival remain open.

For the noncritical finite-place exchange, assembly may use the exact
antidifference boundary quotient in at most `q-1` coordinates and the
once-paid recurrence
`g_B(T)=g_(B-1)(T-1)+epsilon_(B+1)(T)-epsilon_B(T)`.
It may therefore cancel the repeated `v_p(T)` factors before any iteration.
It may not assert one-lcm killing without the half-rank hypothesis, nor infer
it merely from complete Pascal windows: explicit examples outside half rank
refute both stronger statements.  The remaining permitted target is the
half-rank terminal boundary Smith theorem.

Assembly may not use a complex interpolation inverse to identify a halo-small
analytic exterior with a nonzero integer coefficient exterior: its log-norm
is at least `U-o(U)`, and the six-dimensional determinant cost is
`6U-o(U)`.  Adaptive analytic rows do not change this lower bound.

Nor may assembly infer fixed B3 survival from the near-full dimension of a
Taylor-short fibre.  The same coefficient lattice contains an
asymptotically full triple-node ideal annihilated by all six B3 rows.  At the
current tuple, quotient-aware homogeneous counting has entropy margin
`-1/20`; prescribed transverse classes require an inhomogeneous covering
theorem.

Assembly may use the finite `r=2,H=3` split-chain template with full owner
`4a Delta^4` and adjacent owner `a`.  To scale it, it must prove the exact
normalized evaluation-compatible augmentation
`ev_S=epsilon_T o M`, `epsilon_T(E)=1`, on the actual Roy and relation
complexes.  An arbitrary forward metric or a generic small analytic matrix
does not provide that commuting square.

Assembly may eliminate complete high-log Pascal tail windows integrally and
may use the theta cascade with endpoint diagonal `(B!)^q`.  It may not charge
each factor independently by one layer per `p`-power scale: repeated factors
already violate that count at `(n,B,q,p)=(4,3,2,2)`.  The logarithmic bound
must be proved for the residual truncated boundary state after complete
unimodular windows are removed.

Assembly may use the reoptimized candidate tuple
`(1,7/15,16/15,8/15,1,17/15)`: it satisfies every declared active
Roy, sampling, half-rank, relation-owner and quotient-entropy inequality with
common slack at least `1/15`.  This permission removes only the old entropy
deficit; prescribed-class covering remains a separate gate.

Assembly may use ordinary evaluation as the normalized relation-quotient
row, but may not substitute a positive raw Roy jet for it.  In the exact
`r=2,H=3` non-tangent model, the only descended raw six-jet row is the
lowest-jet row.  A positive-order supplier must include explicit dual
conormal corrections and charge the denominator-three controlled isogeny.

For the finite-place half-rank gate, assembly may use
`C_B(T)^dual=Z_p^(q-1)/R_B(T)` with `R_B=U_q intersect zM_(B-1)`, the nested
node transition, and the cyclic vertical quotient.  It may not replace the
moving cyclic functional by the exponent of the whole boundary state; the
one-lcm whole-state claim is false even in half rank.  The 6363-instance
floor-log scan is evidence only.

Assembly may use the adaptive nonzero integer six-minor supplied by positive
quotient entropy at the reoptimized tuple.  It may not identify this minor
with fixed B3: an exact positive-entropy countermodel separates the two.
The actual translated B3 restricted-invertibility theorem remains required.

Assembly may use the algebraic graph-conormal dual cocycle `(h,-hJ)` and its
fixed-window norm bound.  It may not assume that a formal `Cone(id)` is
already part of the actual based endpoint.  Acyclic stabilization, torsion
ownership and Roy-row comparison must be supplied explicitly.

Assembly may not adjoin the graph-conormal correction as a harmless
`Cone(id)` stabilization.  The graph-only object changes homology, while the
complete contractible pair forces its dual correction to zero.  A scaled
`Cone(3I)` incurs rankwise torsion and is supercritical.  Any replacement
must exhibit a non-split labelled returned-conormal incidence and its based
determinant comparison explicitly.

Assembly may not transfer an arbitrary adaptive quotient minor to a fixed B3
minor by selecting another Roy node.  The six-space
`H,X_1H,...,X_1^5H` has an integral adaptive owner but B3 rank at most three
at every translated node.  Any positive selection theorem must act on the
whole collision fibre, not on a previously selected adaptive six-space.

Assembly may not derive a full-rank low-B3 node from full higher-jet sampling
injectivity or row counts.  The sharp dimension threshold is
`codim(W)<K^2`, which the current tuple misses by exponent `20/15`.

Assembly may use the finite non-split returned-conormal extension
`D=[[J,X],[C,0]]` with `C=-hJ/d` and `X=dE+Ja`: it is integrally equivalent
to `diag(J,1)`, fixes the owner and adds no torsion.  Scaling requires a
short structured Bezout column `a` and an actual labelled realization with
subcritical forward and inverse heights; these remain open.

The short Bezout part is now available uniformly: a primitive defect row of
maximum entry `M` has a Bezout column of `l1` norm at most `2M`, with no row
rank factor and no new denominator.  Assembly may therefore treat the
non-split extension height as subcritical.  It must still supply the actual
labelled rank-one pair and the Roy weighted-metric comparison.

Assembly may not obtain the six prescribed B3 residues by omitting their low
Taylor coordinates and pigeonholing only the high tail.  Exact multicolor
models keep the seven residue classes in disjoint high cells despite full
low/high rank and large homogeneous fibres.  A genuine inhomogeneous
covering-radius theorem for the actual Taylor kernel is required.

The new non-split pair is not an existing actual label and is not a
stabilization relative to the fixed ambient inclusion.  Assembly may use it
only in an enlarged absolute based-chain category with the metric transported
by the explicit unimodular comparison.  It must prove that the actual T2
weighted consumer, raw Roy survival, and all two-sided bounds remain valid
under that transport; otherwise the construction is not a same-object proof.

Assembly may use the explicit dual formula for the augmented Taylor covering
lattice.  It may not claim a covering-radius bound from volume, standard
Liouville/Baker estimates, Fourier, or large-sieve arguments without proving
the required dual nonresonance at scale `exp(-N^(1+o(1)))` up to frequencies
`exp(N^(17/15+o(1)))`.  Covering also does not replace the chain-level owner.

Assembly may decompose the half-rank moving vertical cyclic quotient into
the exact binary layers `1_(s<=epsilon_B(T))`, and may use the explicit finite
carry formula
`tau_s=min(s,g_prev)+min(s,epsilon_new)-min(s,g)-min(s,epsilon_old)`.
It may not count local positive mixed events as one per scale: multiplicity
two and a `+1,-1,+1` repetition both occur inside half rank.  Closing the
logarithmic exchange still requires a Bockstein realization and a uniform
bound on the uncancelled carry mass.

Assembly may transport a positive Gram through the Roy-adapted rank-one shear
and use its exact reciprocal generalized spectrum.  This preserves the Roy
functional, determinant owner and the single factor-three isogeny.  It may
not assert literal fixed-label metric invariance, which is impossible for a
nontrivial unipotent shear.  An unconditional use still requires the global
stabilized T2 Gram and a subcritical condition-number or exact pullback
contract on the actual assembly map.

Assembly may use ordinary `p`-ordering to identify the Legendre factorial
layers, and may use determinant-line anomaly formulas as a cost ledger.  It
may not infer the confluent Hasse Smith carry from ordinary value interpolation
or a determinant formula, nor infer subcritical metric distortion from
acyclicity or a canonical determinant-line isomorphism.  The targeted primary
literature audit found no theorem providing either implication.

Assembly may use the exact Pascal-tail deletion--contraction sequence and the
degreewise cyclic residual lengths `eta_t=max(0,g_B(t)-beta_t)`.  It may not
assume one incomplete block: two residual Bocksteins occur already at
`(q,B,p)=(9,7,2)`.  Their order costs add but their annihilator exponent is
`max eta_t`; closure requires an actual Newton strictness identification and a
general `eta_t<=ceil(log_p T)` bound.  The finite one-lcm scan is evidence only.

Assembly may use the DROC cocycle and rank-one scalar terminal estimate.  On
that branch the global exterior Gram and full filtered carry are not logical
inputs; only `log D+log C=o(V)` is.  It may use elementary-expansion
invariance only after checking that replacing `Ja` by `Ja+dE` preserves the
actual saturated column lattice/Smith owner.  Cocycle closure, normalization,
and a Bezout section do not imply this: a rank-one example creates `Z/2`.
The accepted certificate is an integral normalized old augmentation
`lambda J=0`, `lambda(E)=1`, equivalently the primitive-owner determinantal
divisor identity `Delta_(r+1)([J E])=Delta_r(J)`.
It must also compile the new labels and prove the literal same-object
evaluation square on the actual production object.

Assembly may not request a Roy-short point in the fixed owner coset after
DROC.  The DROC row separates that entire real affine coset from the shrinking
Roy body by the fixed distance `3/10`.  Homogeneous collision entropy,
inhomogeneous transference, primitive division, and unimodular completion do
not remove this polar obstruction.

Assembly may not construct the owner adaptively from a selected short vector
by definition.  The three identities `M_z z=aE`, `epsilon(E)=1`, and
`ev=epsilon M_z` already imply `a=ev(z)`.  The nonzero owner is therefore
equivalent to fixed-row nonvanishing.  The admissible next supplier must define
the actual labelled row independently and prove that some Roy-short primitive
vector escapes its kernel with all row/denominator costs subcritical.

Assembly may use the primitive adaptive extraction rows
`y_(j,i)J=3^j j!(H-1-j)! e_(j,i)^T` on the square
operator--Vandermonde packet.  They produce a nonzero integer from every
nonzero packet vector and have an exact rank-one invisible kernel with
subcritical row height.  Assembly may not infer that this integer is
Roy-small until a predeclared same-object Cauchy/evaluation map controls the
entire based packet `JP`; choosing the coordinate first and then declaring its
row small is circular.  It must also register this adaptive scalar as the
actual product-formula consumer rather than silently replacing owner three.

Assembly may use `dim E(S)>=rank(E)-codim(S)` for a predeclared evaluation
packet.  At the current R2 exponents, a packet of actual rank `37/15` would
escape the short-space exceptional codimension `36/15`.  A single prescribed
DROC row does not meet this threshold.  Using the positive margin requires
the triple-ideal packet, Roy-short source, uniform halo rows, and adaptive
factorial consumer to be literally the same labelled object.

Assembly may use the integral operator `lcm(1,...,T) log(1+Delta)`.  It may
not infer the one-lcm residual bound from denominator clearing alone, because
the powers `Delta^k` land in different shortened Hasse windows.  The missing
finite-window log-staircase descent must factor all recovery maps through the
same terminal saturated cyclic residual.

Assembly may not identify the adaptive factorial coefficient packet with the
Roy orbit-jet halo.  The former specializes transverse coefficients at
`Y=3`; the latter controls `P(z,e^z)` and its orbit derivatives.  A
post-selection recovery of a nonzero integer from exponentially small halo
coordinates has row norm at least `exp(U-o(U))` and consumes the full gain.
Only a relation-dependent actual chain identity declared before selection can
bridge these packets without the critical interpolation loss.

Assembly may use the simultaneous graph cocycle `(H,-HJ)` for a predeclared
packet.  It may not claim that this changes coefficient restrictions into Roy
orbit restrictions, nor normalize more scalar coordinates than the rank of
the actual owner block.  With the current rank-one owner, the only fixed
same-endpoint scalar completion is DROC; a growing adaptive packet needs a new
high-rank owner and complete finite/metric accounting.

Assembly may not construct the log-staircase common projection by translating
shortened windows or multiplying by a universal vanishing factor.  The former
cannot restore lost nodes and the latter exceeds the degree cutoff for every
`q>1`.  Any one-lcm proof must act directly on the saturated escape quotients
and identify their maps with the terminal last-coordinate cyclic residual.

Assembly may use the rank-`37/15` triple-ideal coefficient quotient to select
a nonzero integral remainder coordinate.  It may not call this an analytic
Roy evaluation packet: those quotient rows have no halo.  Full grid multijets
have the halo but no integer owner, fixed B3 has insufficient rank, and finite
SKI has owner three without the halo comparison.  Closing the packet route
requires one actual arithmetic intertwiner carrying rank greater than
`36/15` with all three properties simultaneously.

Assembly may not assume normalized maps from every shortened escape module to
one terminal cyclic residual.  Exact Smith/Hom congruence systems fail in
small half-rank examples, sometimes already for `k=1`.  Moreover the locally
retained terms `k<B` can all vanish modulo `p` while the only effective
cleared-log term has `k>=B`.  Any one-lcm argument must include a global
zero-window/antidifference state for those high differences.

Assembly may use B3 descent through a principal triple ideal and its exact
owner `4 Delta^4`.  It may not extend that descent to high halo orders: order
three already detects `f^3`.  Replicating the low packet over the grid gives
rank exponent only `16/15`, not enough to escape codimension `36/15`.
Tangential coefficient multiplicity explains the arithmetic quotient rank
but supplies no halo.  A viable high-rank packet now requires an independent
arithmetic tangential frame, not generic LCI descent.

Assembly may use the primitive lowest-jet split on the relation-Hasse
subblock.  It may not impose `lambda M_q=0`, `lambda(E_q)=1` on the complete
actual endpoint, since `M_qz_q=3E_q` makes that inconsistent.  DROC must be
formulated relatively: stabilize the relation block and prove a unimodular
extension across all production/SKI columns while retaining owner three.

Assembly may use the successful assemble-first antidifference model at
`(9,7,23,2)`: its global boundary quotient is `(Z/2)^(q-1)` and a character
both recovers the terminal class and kills the cleared logarithm.  It may not
promote this sample to a general one-lcm theorem until the global quotient and
moving character are constructed uniformly.

Assembly may use fixed relative Noether trace at `O_p(1)` cost, but it remains
function-field valued and does not rationally scalarize the halo.  Growing
conjugate amplification under ordinary per-conjugate accounting exceeds the
current Roy gain and lacks halo control at the other embeddings.  Any escape
requires a genuinely shared arithmetic owner or anchored specialization
theorem, not ordinary trace/norm.

Assembly may pursue a rank-`37/15` shared-owner determinant frame: its formal
Roy gain `54/15` exceeds coefficient-height cost `52/15`.  It may not obtain
that frame by post-hoc interpolation between the existing arithmetic and
analytic determinant lines, which costs the full gain.  The primitive
arithmetic coordinate and Roy metric must be defined on one relation-conditioned
line before the small columns are selected.

Assembly may use explicit global antidifference moving characters in all 15
tested positive-residual families, including the exponent-three extremal
case.  It may not bound the whole global quotient by `q-1` generators; that
claim is false.  The general theorem must assert existence of the terminal
cyclic character directly.

Assembly may use the relative DROC criterion `qM in a Hom(S,Z)` and its
explicit source shear.  The actual windows `q=0,...,4` pass for `a=3`.
It may not identify the six total-target rows in this calculation with the
six Roy-halo orbit rows: their label grammars differ, and `(X_1-3)^3` is a
cubic kernel witness.  A replacement target row or a growing separating
packet must satisfy the divisibility criterion anew.

Assembly may use the common relation-field jet determinant line at `r=2,H=3`:
its coordinate is `4 Delta^4` and its analytic section is the B3 wedge with
the same tangent character.  It may not treat this function-field line as an
integer product-formula line or assign the Roy norm freely.  A valid descent
must anchor the specified complex embedding to the arithmetic model without
paying the full metric anomaly.

Assembly may use the basis-free global bridge criterion: with `G=A/N` and
`H=(D+N)/N`, it is enough that `H` be cyclic of exponent `exp(G)` and that the
terminal functional kill `D intersect N`.  These properties hold in all 15
audited positive-residual families.  It may not promote the finite table to a
half-rank theorem; `HalfRankMaximalCyclicImage` remains open.

Assembly may use the determinant-four comparison between low coefficients
and `B3` jets only on the degree-below-three quotient.  It may not extend it
to the growing object, where `(X_1-3)^3` kills every `B3` jet but the candidate
coefficient row reads 27.

Assembly may use `AnchoredGreenDefectLemma`: the common primitive determinant
section yields the desired contradiction if its model height has exponent at
most `52/15` and its Green/divisor defect at the specified Roy embedding is
`o(N^(54/15))`.  It may not infer this pointwise defect from ordinary
Arakelov/Deligne degree, Wronskian nonvanishing, Chow/resultant primitivity, or
model-lattice primitivity.  A valid proof must establish the relation-specific
`ActualRoyJetDivisorSeparation` bound (equivalently, an adelic atom losing
strictly less than `2/15`).

Assembly may not regard the raw global quotient `A/N` as a
`Z_p[Delta]`-module: `N` fails Delta-stability already in the scanned family
`(11,9,45,3)`.  It may pass to the canonical finite Delta-stable closure
`Nbar=sum_j Delta^jN`; all 16 audited families retain the maximal terminal
cyclic image after this repair.  Operator-module cyclicity by itself is
insufficient, so the general proof must establish the distinguished-image
and terminal-kernel clauses of `DeltaSaturatedHalfRankMaximalCyclicImage`.

Assembly may replace the first six coefficient rows by the currently typed
genuine folded `B3` rows and use `h_*=h-e_(0,2)`: through `q=4` this gives
integral unimodular, prefix-compatible relative-DROC shears.  It may not use
the original `h`, whose transported owner and determinant equal `-55`, nor
call the repaired packet a full-rank rank-two Roy provider.  The two orbit
directions are scalar multiples of one operator, so the six rows have rank
only three; full-rank bivariate and arbitrary-window statements remain open.

Assembly may use classical Iwasawa algebra only after constructing a genuine
infinite inverse system and its control maps.  It may not infer an additive
maximal cyclic terminal image from cyclicity over `Lambda`, `mu/lambda`, a
characteristic ideal, or `Fitt_0`; explicit countermodels disprove each such
inference.  It must retain the pseudo-null marked line and control the full
higher-Fitting/Smith filtration.

Assembly may use `Z_p[[T_1,T_2]]/(T_1,T_2)^3` as the exact six-dimensional
finite `B3` model with ordinary owner four.  It may not attach this formal
two-variable algebra to the existing one-direction actual source.  The
current factorization has rank at most three, while translation-log recovery
to full bandwidth is supercritical.

Assembly may not derive a complex Roy lower bound from any Iwasawa invariant
defined without the selected complex embedding and branch.  The family
`delta=1-T`, `sigma_tau(T)=tau` keeps every tower invariant fixed while its
complex value tends to zero.  A valid cross-place step must prove
`FramedIwasawaGreenReciprocity` for the same primitive section and actual Roy
embedding.

Assembly may use the `MarkedBiPlaceIwasawaSmithTower` specification as a
single sufficient package, but none of its three new existence theorems may
be assumed: `MarkedSmithControl`, `ActualBivariateRoyControl`, and
`BiPlaceExplicitReciprocity` remain open.

Assembly may use the proved marked maximum-Smith criterion at any finite PID
or DVR specialization: `Ann(x)=Fitt_0(N):Fitt_1(N)`, equivalently the marked
quotient shifts the full higher-Fitting staircase by one.  It may not replace
this by `Fitt_0` alone, nor identify the generic marked line with its
specialized image without killing the explicit Tor control error.  The
remaining `MarkedSmithControl` task is uniform MBIST-M1--M5 verification
along a genuine tower, not the finite-level algebraic implication.

Assembly may use the fixed-degree maps `Gbar_(q+1)->Gbar_q` and their exact
kernel/cokernel formulas for finite comparisons.  It may not call them an
Iwasawa control tower: the map at `(7,7,23,2)` has cokernel `(Z/2)^8` and
loses the terminal character, while every fixed-degree system eventually
stabilizes.  Moving the half-rank cutoff does not repair this, since the
natural coefficient truncation already fails to preserve the underlying
Hasse-integral lattice at `q=3->4, B=4`.

Assembly may not obtain a fixed-q node control tower from endpoint deletion,
translated deletion, Pascal transfer, or any `Z_p[Delta]` combination: after
Delta-saturated repair all these maps are zero on `W/Nbar`.  The half-rank
layer `(8,7,27,2)` still has terminal image `Z/2`, so the zero map is not a
control surjection.  Any viable node tower must introduce and justify an
additional prequotient correspondence rather than rename these natural maps.

Assembly may use finite reductions `Gbar/p^nGbar`, but they eventually
stabilize and create no Iwasawa module.  It may use `A/p^nNbar` as a genuine
completed-lattice tower, but not assume that its full first-difference image
remains cyclic: an exact rank-two model disproves this.  Any scaling-based
repair must first construct a canonical rank-one `L subset D` and verify by
the marked higher-Fitting/Tor criterion that `L` remains the maximal Smith
line at every level.

Assembly may take the levelwise image of a strict compatible marking as the
canonical pro-Smith envelope, and may use its Mittag--Leffler inverse limit.
It may not infer the marking or a canonical projection from Smith/Fitting or
determinant-line data: fixing-mark shears and `SL_2` symmetry give exact
counterexamples.  The actual analytic/arithmetic object must establish
AN-M1--AN-M4 before this envelope carries proof content.

Assembly may test any integral prequotient transfer by the terminal row
congruence `wR_(B+1)^t=0 mod p^eta`.  It may not claim that a dense or
relation-dependent matrix evades node-tower failure: in the first residual
family the next relation matrix is full rank modulo two, so every such row
is zero.  A bypass must explicitly pay for a p-denominator or retain an
enlarged edge/boundary object before saturation.

Assembly may retain two adjacent endpoint boundaries.  In the first
residual family, the terminal character lifts uniquely from `W_7/W_8` to
`W_7/W_9` with its cleared-log equation unchanged.  It may not call this an
edge-to-edge transfer: the genuinely new edge has trivial 2-primary homology
and kills the class.  Any tower claim must use and justify a fixed-anchor
long-memory filtration rather than silently moving the anchor.

Assembly may permit a rational terminal transfer: one fixed p-denominator
has exponent zero and does not by itself consume the `2/15` margin.  It must
charge the primitive denominator of the final same-object consumer; the
remaining margin is `54/15-max(52/15,d)`.  Denominators may be summed only
when an actual sequential composition and absence of cancellation are
proved.

Assembly may use the relative mapping cone to recover exactly the next raw
vertex class and the `Nbar/N` saturation kernel.  It may not treat successive
cones as a marked inverse system, because their natural transition is the
zero chain map, nor extract a marked element from determinant data alone.
Any replacement must verify EDGE-C1--C5.

Assembly may use fixed-anchor memory to preserve the first terminal class:
in the audited family `W_7/W_k=(Z/2)^8` and the same terminal row works for
all `k>=8`.  It may not count this as unbounded tower growth.  More generally
fixed `(q,T)` Hasse and difference lattices stabilize by `k=T+1`, so fresh
classes require varying `T` or `q`, moving the anchor with a genuinely new
correspondence, or retaining additional derived edge data.

Assembly may use the `RationalEdgeMemoryBiPlaceTower` (`REMBT`) package as a
single conditional closure interface.  It must verify all RE-1--RE-8 on the
same growing edge object; in particular the rational correspondence and
strict mark cannot be supplied post hoc by a formal envelope.  The package
closes the exponent ledger conditionally but its main existence clauses
remain open.

The finite pair `(9,22,6,2)->(8,27,7,2)` may be used as an exact local model:
its HNF rank-one correspondence verifies finite `RE-1`--`RE-4` and has common
primitive denominator `192` for `RE-5`.  Assembly must not promote this to a
tower without proving compatibility on an unbounded parameter sequence,
uniform Tor/Fitting specialization, and a once-owned bound for composed
denominators.  It also supplies no `RE-6`--`RE-8` analytic attachment.

For a rank-one correspondence `A=a b^t`, assembly may replace a full matrix
integrality check by the exact relation-content criterion
`den(X_t^(-1)a)|content(b^tX_s)`, with the numerator of `X_t^(-1)a` made
primitive.  This criterion proves only the chain lift.  Strict marks,
specialized Tor, maximal Fitting position, and the final consumer denominator
must still be verified independently.

Assembly may use differentiation on the exact adjacent pair
`(14,7,46,2)->(15,7,47,2)`: it is an isomorphism on the actual `Z/16` edge
groups, has terminal unit multiplier `1` modulo `2`, and preserves Tor and
cyclic Fitting data.  Assembly may not infer strict transport merely from
positive residuals; the gap-four pair `(7,9,29,2)->(11,9,33,2)` has positive
residuals at both ends but derivative map zero.  Every proposed edge must be
checked on the actual saturated group and marked character.

Bhargava--Chabert removed-ordering formulas may be used only as bounds for
the finite-node Hasse exponent.  The removed divided-difference lattice is
generally strictly contained in the Hasse-jet lattice, so its regular basis
formula is not an exact formula for the current endpoint gain.  Exact
assembly must use the confluent Hasse determinantal divisor and must include
the lowering scalar.  In particular, the positive pair
`(20,6,57,2)->(21,6,58,2)` is excluded because multiplier `58` makes the
terminal derivative map zero.

On a cyclic primary edge, assembly must use the exact combined criterion:
if `s=v_p(T+1)+alpha_t^- - alpha_s^-` and the actual source/target Smith
lengths are `h_s,h_t`, then strict marking plus nonzero mod-`p` Tor transport
is equivalent to `s=0` and `h_s=h_t`.  A unit map between unequal cyclic
lengths is insufficient because its degree-one presentation map vanishes
modulo `p`.

Assembly may use the confluent scale-translation spectral decomposition of
`S_U:P(Z,W)->P(Z+U,2W)`.  Its Hermite projectors and block logarithms are
exact on the selected Roy coefficient module.  Assembly may count theta
multiplicity only if it emits the actual order-`A` generalized-eigen jets
consumed by these projectors and proves preservation of Roy smallness.  A
formal multiplicity or an unrelated theta space does not instantiate RE-6.

Assembly may not attach the finite `Z/16` derivative mark to any existing
post-quotient CommonRoy, CRC/WMTT, or coordinate-prime endpoint: their
2-primary exponents are at most four.  Nor may it map the finite mark to a
free active quotient.  The Roy attachment must be constructed on labelled
prequotient source and saturated target complexes, with explicit commuting
`alpha` and `beta` maps, before passing to the marked finite quotient.

Assembly may instead use a Marked Orbit Homotopy Pullback over the actual
confluent orbit-jet complex.  It must prove that the Hasse mark and selected
Roy class have the same nonzero orbit image.  The determinant owner is then
the canonical tensor product with the inverse orbit line.  Choosing zero
comparison maps, a zero orbit complex, or an object-dependent post-hoc basis
change degenerates to an artificial direct sum and is forbidden.

Assembly must distinguish intrinsic coefficient projection from orbit-sample
reconstruction.  The former has denominator one; the latter may use the
`O(A B^2)` Hermite--CRT bound only together with coefficient-height and
analytic norm estimates.  `B+1` scale nodes are insufficient without
`A+1` explicit independent jet observations at every node.  Classical theta
multiplicity-one terminology is not such a supplier.

Assembly may use the finite natural derivative edge only as an isolated
model.  The declared `q=11..16` scan contains no length-two complete chain,
and a unit top multiplier or unit character does not replace equal actual
Smith lengths and nonzero Tor transport.

For MOHP, assembly must distinguish the polynomial coordinate `U` in the Roy
target from a fixed integer orbit step `u`.  The natural fixed-step
specialization of `P_*` has zero cokernel for every integer `u`, and the
emitted packet lacks the required `k=2` confluent labels.  Neither an
abstract `Z/4->Z/2` map nor manually appended columns are admissible.

Assembly may repair the coordinate/step mismatch by working over `Z[U,V]`
with relative lowering `U partial_Z`.  At unit-`U` DVR charts this is
integrally equivalent to ordinary Hasse lowering.  It may not use the naive
formal evaluation cokernel, which is zero; it must construct the relative
orbit-edge or mapping-cone complex for node adjunction and prove the common
mark nonzero there.

Assembly may use the finite relative node-adjunction target for `P_*` at
`U=1`: its homology is `Z/2 direct-sum Z/108`, its 2-primary part is
`Z/2 direct-sum Z/4`, and `9[Z]` is an exact labelled order-two mark.  The
production map, intrinsic cyclic Hasse map, and a presentation-adapted based
map from the old HNF order-two complex are exact; the last sends `e_11`
strictly to `9[Z]`.  It is not a natural coefficient map, since the direct
low-degree truncation of the HNF monomial representative is zero.

Assembly may treat the fixed `k=2` rows as already owned for the asymptotic
Roy-selected `P_N`, but not for the prescribed toy `P_*`.  A valid analytic
attachment must construct the relative node edge for that same `P_N` and
explicitly compare its integral finite fiber with the analytic `U=log 2`
fiber.

Assembly may use the full mixed Roy observation rectangle only on a proved
nonresonant chart.  The flow-compatible choice `U=log 2` has full rank
`(A+1)(B+1)`; a general step requires `D_(A,B)(U)!=0`.  Nonzero `U` alone is
insufficient, as the exact `(A,B,U)=(1,2,3/4)` rank-five example shows.
The forward row-height exponent is `6/5`, but these rows are not already
labelled spectral-block jets.  A Wronskian table from `r` jets has linear
rank `r`, not `r^2`; spectral separation still needs a once-owned exterior
cost or another explicit stable inverse estimate.

Assembly may use the exact global exterior discriminant polynomial and its
nonzero constant term to prove `U=log 2` nonresonant at every finite level.
If, and only if, the actual endpoint consumes the full top exterior line, its
formal height exponent `3` may be charged once inside the `52/15` allowance.
Assembly may not use this to recover labelled blocks or a lower exterior
power.  The current double-confluent HCIZ lower bound has inverse exponent
`18/5`, so a quantitative inverse remains inadmissible unless an exact
same-object `F_n` factorial-ideal cancellation or a different observation
geometry is proved.

Assembly may use both isolated natural unit edges on the fixed diagonal:
`14->15` acts isomorphically on `Z/16`, and `18->19` on `Z/8`, with strict
character, Tor, and cyclic Fitting transport.  It may not concatenate them:
their neighboring vertices are inactive and no length-two success chain was
found in `6<=q<=25`.  Lucas automaticity of the residual Pascal matrix modulo
two is not a 2-adic Smith automaton; a uniform tower requires bounded
valuation state and compatibility with the actual Delta/log relation lattice.

Assembly may not seek the missing `2/15` by a sharper saddle estimate of the
same positive HCIZ/Schur sum.  The normalized integral is bounded above by
the maximal spectral trace, with power at most `153/50`, while the factorial
inverse cost retains power `18/5`.  This is a strict route-level no-go.
Only an arithmetic same-object owner cancellation, a node window comparable
to the jet multiplicity, or a different observation object can bypass it.

Assembly may not subtract the finite Hasse determinant ideal from the HCIZ
factorial deficit a second time.  The factors `F_s^(2r^2)` and `F_r^(2s)`
are exactly the collision numerator already present in the archimedean
formula; the missing `F_n` lives on a global rank-`n` exponential-kernel
line.  The naive shuffle quotient is not always integral and cannot be used
as a lattice index.  A future cancellation must construct an actual rank-`n`
arithmetic complex and a based map to the same GESD line, or an equally
explicit primewise signed-divisor owner.

Assembly may use the rank-`n` ordinary-to-divided-power complex `C_F(n)` as
the exact owner of `F_n` on the lambda-zero Schur cell.  Its based evaluation
square proves that this inverse determinant section is used exactly once.
Assembly may not promote that associated-graded map to the full GESD: the
primitive polynomial `D_(1,1)(U)=1-2U^2` is not divisible by `F_4=12`.
Nor may it assign `p`-adic valuations to the real number `log 2` or replace
it by a separate `p`-adic logarithm and call the result one adelic section.
A valid promotion must construct an integral filtered map or a perfect
tail-defect complex and pay every nonzero Schur layer once.

Assembly may use multilevel theta operators to increase local confluent jet
rank, but not to claim new semisimple nodes when those operators commute with
the Roy orbit step.  If the levels are realized as genuinely separated
nodes inside the existing orbit window, assembly must pay the compressed
Vandermonde loss `(27/100+o(1))N^(18/5)log N`; this is the whole remaining
HCIZ deficit.  On the finite relative quotient, it is enough to prove that
the theta-small lattice hits the labelled classes `9Z` and `ZW`, but that
`Z/2 direct-sum Z/4` quotient cannot own or preserve an order-16 mark.

Assembly may use the truncated Schur--Rees defect complex through a finite
weight `K`, charging `q_lambda` cell by cell and then applying only proved
evaluation or same-weight cancellation.  It may not replace the complete
tail by a finite perfect complex: already the one-row cells for
`(A,B)=(1,1)` have cumulative 2-adic length `Theta(K^2)`.  Any cutoff at or
above `N^(27/40+epsilon)` is supercritical for the current allowance.  A
passage to the full exponential kernel therefore needs separately proved
analytic tail decay, a scalar grouped consumer, or a nuclear completion;
formal convergence over `Q[[T]]` is not an integral height bound.

Assembly may import from the Rubinstein RH guide only statements whose Lean
declarations or classical proofs have been independently checked.  The
265-page v2 guide itself leaves `(M)` and all thirteen hypotheses as quoted,
derived-from-quoted, or assumed inputs.  Its height-two logarithm is a valid
divisibility model only after a same-object formal-group realization is
constructed.  Its family mean-slope paradigm is admissible only when
integrality, metric, pairing and rank refer to the same labelled maps.
Finally, existence at one scale may not replace a uniform window-supply
theorem analogous to `(H12)`.

Assembly may use the explicit family `Z^rP_dagger`, `r>=0`, as a proved
uniform source of origin-filtered relative order-two templates.  Its old,
new and full Smith forms are respectively `(1,1,1)`, `(1,1,2)` and
`(1,1,1,1,1,2)`, and its fixed half-column character is the `Z^0W`
coefficient modulo two.  Assembly may not use the old `P_* mod 16` cylinder,
which is disjoint from the origin filter, or infer that the actual Roy-small
lattice meets the new cylinder.  Rank transport from `U=1` to `U=log 2` is
qualitative only and carries no integral Smith mark.

Assembly may not claim a uniform targeted-character gap from the current
scale-translation/lowering/`Z`-multiple family.  On positive `W` degree,
scale translation vanishes modulo two after one positive step and modulo 16
after four; the `WZ^2` character of `P_dagger` then gives annihilator density
tending to one.  A replacement family must prove positive targeted dual
block distance using literal same-owner theta-small images and a genuine
`W`-block mixer.

Assembly may use the shrunk-packet target lift score.  If actual columns
`R_i in epsilon_i K` have a mod-16 target representation with weighted Lee
cost at most one, their centered integral combination remains in `K` and
hits the target.  Abstract random codes, Construction A, or subcritical
volume shrinkage do not establish that the Roy body contains the required
mod-two independent packet; that supply must be proved on every final
window.

Assembly may use binary block coding only after proving that the marked
seed lies in the mod-16 span of an actual same-owner shrunken Roy packet.
Then a code of relative distance `delta` gives targeted dual block distance
at least `delta t` for exponent-16 characters.  If the initial incidence is
absent, a quotient character annihilates every possible mixed block, so no
coding construction repairs it.  Multiplication preserves the exact origin
filter, but dense `W` multipliers must separately pay the high-jet halo cost
`H log(1+B)` and may not be declared same-owner for free.

Assembly should use the direct target-span compiler when the actual shrunken
packet already spans the marked class.  With `s` inputs in `(8s)^(-1)K`, a
centered mod-16 relation lies in `K` and closes affine selection.  It must not
then add a block-code layer or a `2k`-word trace proof as though either were
still required.  The unresolved H12 input is the window-uniform existence of
that same-owner shrunken spanning packet.

Assembly may use `2C mu<=1`, `C sum lambda_i<=1`, or
`lambda_d<=2/(Cd)` as sufficient transference inputs for mod-two coverage or
span of `K/C`.  It may not derive them from volume alone: a single thin
direction gives arbitrarily large-volume counterexamples.  Nor may it treat
full mod-two span as a literal mod-16 target hit; the latter still requires
the target lift score or affine radius bound on the same body.

Assembly may use the primitive block `Z^rK_3` as a fixed-rank integral
parameterization containing `Q_r` as its first basis vector, with coefficient
height at most 21.  It may not infer Roy smallness from this coefficient
bound: non-origin derivatives of multiplication by `Z^r` carry the halo
factor `R^r(1+r/R)^H`.  Nor may a full level-compatible HNF be declared
small, since its two new directions have a primorial index and exponential
height lower bound.

Assembly may use `Z^rK_3` only as a local algebraic model.  At production
depth `T_N=N^(27/20-o(1))` it requires `Z` degree exceeding the active bound
`A_N=N^(6/5+o(1))`.  Any nonzero active template must obey the confluent
capacity bound `ord_0<=(A+1)(b+1)-1`, so its `W` degree must grow with
exponent at least `3/20`.  A bounded-`W` template may not be inserted into
the final Roy coefficient box.

Assembly may use the exact finite theta-family criterion
`sum_(u,w)|V_u+V_w|^(-1)<t^2/2` to conclude generation of
`Z/2 direct-sum Z/4`, with selection cost at most `log(2s)`.  It must prove
that bound for the actual same-owner maps.  Total rank, average rank, or
surjectivity after forgetting the mod-16 filtered cylinder is insufficient;
the order-16 class cannot be moved off the Hasse side.

Assembly may use the Honda height-two coordinate only as a rational
denominator filtration.  It may not identify the Roy multiplicative factor,
which has height one, with a height-two formal group over an integral
lattice.  The `p=2` reduction obstruction and the degree-`p^2` denominator
exclude such a coordinate.  Ordinary-derivative factorial gain and the
global `C_F(n)` endpoint may not both be counted, and the real `log 2` may
not be replaced by a `p`-adic logarithm in one adelic section.

Assembly may use the targeted character criterion on the actual filtered
coefficient quotient: `TLS_(N,k)<1` implies that the selected seed lies in
the sum of the literal theta-small images.  It may not replace the strict
inequality by equality, total rank, real trace estimates, or downstream
`Q_2` surjectivity.  Any proof through a `2k`-word expansion must charge the
operator, label summation and mod-16 projection costs, and must establish a
uniform positive margin throughout the required H12-type scale windows.

Assembly may formulate filtered congruence selection through the exact
affine minimum `rho_G(K_N)`.  Homogeneous volume, full rank, or bounds on
the first successive minima do not imply a target-coset hit.  It may use a
same-packet representation only when the centered coefficients and shrunk
body radii satisfy `sum |t_i|epsilon_i<=1`; otherwise it must explicitly
charge the dilation.  The index entropy `d_N log16` may be charged as volume,
but it may not be converted into the supercritical pointwise multiplier
`16^d`.  Single-scale incidence does not replace uniform window supply.

The assembly must not use the literal `Z^rK_3` block as a Roy-small owner:
its filter/degree interval is empty at the active schedule, and its values
at the actual nodes have the wrong exponential sign.  It may use this block
only as a marked residue target.

For the actual observation body, a positive incidence step must provide
either a certified affine-radius witness or an actual-row Poisson
certificate, including the omitted-row factor `L_B` and a rigorous dual
tail.  Total volume and generic restricted invertibility are not substitutes.

A mod-16 Hurwitz-null mask is admissible for preserving the marked Smith
class, but exact origin filtering additionally requires the Bockstein class
`[J_Tg/16]` to vanish in `coker(J_T)`.  Since fixed multiplicative masks are
asymptotically too weak, the production gate is a congruence-constrained
Hermite--Pade kernel construction, followed by the nonorigin Roy halo bound.

Any use of theta simulated multiplicity must identify one literal map whose
divisibility, height, pairing, rank and slope estimates are all compatible.
The assembly may add valuation gains across levels only after proving that
single-level bridge and charging every denominator and norm loss.  It may
not interpret the accumulated valuation as geometric zero multiplicity.

Assembly may parameterize a Bockstein-compatible marked cylinder by
`V(t_g+16 Z^d)` and use `kappa_16=min_z||UV(t_g+16z)||_infinity` as the
exact single-level incidence invariant.  It may claim a hit in `K/C` only
after proving `kappa_16<=1/C`.  Origin-jet rows vanish on `ker J_T` and may
not be reused as a well-conditioned restricted Roy row block.

Assembly may use the residue-adapted conditions
`p_1(0)=p_1'(0)=0 mod 2`, `p_1(1)=1 mod 2` to preserve the labelled
order-two class.  For an exact-order member of coefficient height
`log H<=N`, the full nonorigin halo follows from the proved `9/100` Taylor
margin.  It may not infer existence of such a marked short member from the
homogeneous Siegel vector; the required statement is the affine bound
`log mu_mark(A,B,T)<=N`.

Assembly may use the integral forward-difference normal form
`(h)_i k!S(h-i,k)` and the resulting jet-by-jet Bockstein recurrence as an
exact lift test.  Since the obstruction is 16-torsion, four binary layers
suffice computationally.  The large 2-adic endpoint determinant valuation
does not by itself imply that the specified Hurwitz class vanishes uniformly
in the active rectangular prefix.

Assembly may use the marked last-minimum synthesis lemma: after local
Bockstein solvability, `lambda_d(K,F)<=1/(Cd)` supplies every mod-2 class in
`K/C`, and `lambda_d<=1/(8Cd)` is sufficient for every mod-16 class.  It may
seek this hypothesis through Arakelov all-quotient slope bounds.  It may not
replace the last minimum by average slope, determinant degree, a single
homogeneous Siegel vector, or an unconstructed Langlands realization.

Assembly may not invoke a generic inhomogeneous Siegel lemma to retain the
homogeneous `9/10` exponent.  The available maximal-minor bound has exponent
`27/10`, and a chain-matrix example proves that arbitrarily many short free
kernel vectors need not shorten a prescribed parity coset.  Any successful
argument must use a literal structural right inverse, polar dual lower bound,
or last-minimum estimate for the exponential-jet matrix.

Assembly may deduct the proved Stirling-layer content
`v_2(Delta_T)>=sum_r(T-M_r)_+`, including its active lower bound
`T^2/(8(B+1))+O(T)`.  It may not turn this mean Smith gain into a last-minimum
bound: the Bombieri--Vaaler bad-codimension exponent remains `17/10`, and the
rank-one `B=1` Pade subfamily supplies an exact counterexample to such an
inference.

Assembly may use Mahler perfectness for rational normality and rational
circuit generation.  It may not infer an integral marked vector: direct
single-profile height has exponent `27/10`, and the circuit lattice's
2-primary saturation is open.  A valid supplier must be a 2-saturated
profile packet carrying shared exterior height and an odd marked Pluecker
certificate.

Assembly may use Bost's filtered slope inequality on the jet filtration to
recover the average `9/10` exponent.  It may not infer the last minimum from
that average.  Applying Bost to `F^vee` requires either a low-height dual
splitting, which is the missing right-inverse bound, or literal observations
detecting every Harder--Narasimhan quotient with same-map height and
divisibility estimates.

Assembly may package the 2-adic tower by solid derived completion.  It may
not infer a marked lift from `lim^1=0`, infer a quantitative slope from
finite-dimensional closed image, or identify Fargues--Fontaine slopes with
Roy/Arakelov slopes without an explicit comparison theorem.

Assembly may organize maximal-minor valuations as a valuated or arithmetic
matroid and may use Lorentzian/Hodge inequalities after a hereditary bound is
proved.  It may not derive terminal quotient slopes from those axioms or from
average Smith content: modular column reweighting preserves all the listed
structures while making one primitive kernel relation arbitrarily large.
The admissible new input is a Roy-gauge-fixed bound for the forced-basis
margin `tau` uniformly over every restriction and contraction used by the
Harder--Narasimhan filtration.

Assembly may use an odd maximal coordinate minor of primitive profile
circuits as an exact odd-saturation certificate.  It may not seek that minor
among raw profile cofactors: the active jet matrix has mod-two rank four, so
all raw `T`-minors are even once `T>4`.  Nor may scalar adjacent-profile
diamonds replace full primitive support data; internal deletions can contain
the only odd entries.  A profile-packet supplier must prove
`PrimitiveSupportExchange`, producing distinct primitive odd pivots and a
shared `9/10` height basis, if it insists on adjacent profile circuits.

Assembly may instead choose a globally minimum-`v_2` full column basis and
use its primitive fundamental circuits.  Their distinguished nonbasis
coordinates are automatically odd and give a complete mod-two staircase,
so parity-packet existence no longer needs profile support exchange.  It may
not infer Roy shortness: the fundamental Pluecker ratios and the packet's
odd global index remain uncontrolled at the real and odd finite places.
It may reselect such a minimum basis on each representable HN quotient to
obtain pointwise 2-saturated frames.  It may not regard these independently
selected frames as one low-height flag without explicit transition maps and
their Roy-metric costs.

Assembly may not assume a subcritical Roy-gauge `tau` for all restrictions
or contractions of the actual jet matrix.  Literal clustered-node
confluent circuits have `tau=Omega(N^(27/20))`.  A Bost argument must instead
construct and verify one marker-compatible `AdaptedHNFlag`, or another
consumer that provably avoids these bad quotient directions.

Assembly may use the real exponential Chebyshev zero bound as an exact
Stepanov endpoint.  It may not count theta valuations as geometric zeros:
ordinary Hermite jet constraints are independent up to the full coefficient
dimension, so dimension construction and zero counting give no surplus.
Any Stepanov gain must be a proved strict compression of same-map arithmetic
divisibility constraints, with the Roy height and marker charged together.

Assembly may close a rationally spanning profile lattice under global
Bockstein division `L -> L+(L intersect 2Z^D)/2`; the stable lattice is its
exact 2-saturation.  It may not replace this by adjacent profile exchanges:
an explicit actual jet kernel has rational profile rank four but mod-two
profile rank three, unchanged by every single adjacent half-exchange.  For
Bost use, closure depth and height must be controlled on the chosen adapted
HN quotients; whole-kernel saturation alone is insufficient.

Assembly may use the complete tail-jet map as a rational all-direction and
all-exterior detector.  It may not use its current standard-basis height,
which is `N^(9/5+o(1))`, or claim that factorial row rescaling lowers adelic
height.  Nor may perfectness or total positivity be promoted to
near-semistability.  A valid replacement is a literal surjective sum of
local/profile kernel packets with sublinear transition height, controlled
integral cokernel, local minimum slopes, 2-saturation and the actual Roy
quotient metrics.

Assembly may use the minimum-basis packet identity
`L/16L=K/16K` and the explicit norm comparison
`||a||_infinity<=||Q(a)||_infinity<=dM||a||_infinity`.  This preserves an
already-lifted marker and gives a short adapted coordinate flag only after
bounding `log(dM)` and the odd index.  It may not infer those bounds from
2-adic minimality: clustered-node rank-one restrictions are critically
large.  Nor may it use equal consecutive loads: an exact central/endpoint
cofactor ratio forces `log M=Theta(T)`.  Any replacement must use a
nonuniform adelic-equilibrium profile and prove all real, finite and
primitive-content bounds in the same gauge.

Assembly may use the arcsine endpoint calculation to set the theta smoothing
depth: a single equilibrium layer has endpoint-load power `21/20`, and
`H=N^(eta+o(1))` layers lower it to `21/20-eta`, so `eta>1/20` is required.
It may also use largest-remainder rounding to obtain integer layer loads with
maximum `O(T/(H sqrt(B))+1)`.  It may not claim this averaging shortens one
certificate: each rounded layer has order only `T/H`, not `T`.  An integral
same-map prefix composition must first add the layer valuations while charging
the smoothed height only once and preserving the marker on every adapted HN
quotient.

Assembly may use the proved local-window generation theorem: for every
`(W-1)(A+1)>=T`, the consecutive width-`W` kernel packets sum onto the full
kernel over `Q`; their integral cokernel is the concatenated-basis Smith
torsion, and its stationary transition order is a determinantal-content
ratio.  It may not use the minimal window as the short Archimedean packet,
whose average-height power is `3/2`.  The admissible scale is mesoscopic,
`W=N^(beta+o(1))` with `1/2<beta<3/5`; at `beta=11/20` the average power is
`19/20`.  Bost's surjective slope inequality then transfers its minimum slope
to the full kernel at cost `(1/2)log W+O(1)`.  Completion still requires
near-semistability of such a stationary window,
uniform overlap Smith exponent, and a compatible mod-16 marked lift.

Assembly may multiply low-order theta certificates to add their exponential
orders exactly, but it must charge the sum of their bidegrees and logarithmic
coefficient heights; this gives no compression.  It may not use linear
superposition as an additive-order operation, nor use `x->x^H` or `W->W^H`
as a characteristic-zero Frobenius discount.  A successful theta prefix must
exhibit a further normalized endomorphism or correspondence whose valuation
gain is superlinear relative to its adelic degree/height cost.
The standard algebraic-group endomorphisms do not qualify: an endomorphism of
`G_a x G_m` preserving the formal exponential graph is `(Z,W)->(nZ,W^n)`,
and its nonzero characteristic-zero tangent preserves local order.

Assembly may use the exact prefix identity obtained from powers of
`L=partial_Z+W partial_W`, but stacking it is exactly the original `J_T` and
has no rank compression; its last integral transition has height power
`27/20`.  Nor may an honest product of degree-partitioned arcsine layers be
claimed subcritical: endpoint load requires `eta>1/10` while product height
requires `eta<1/10`.  A theta gain must instead act on already order-`T`
packets across distinct finite-place quotients.

Assembly may Fourier-transform a stationary spectral window: jet rows become
exact coupled moments and Parseval preserves the coefficient Euclidean norm.
It may also use the exact residue/Serre-dual polynomial model of that kernel.
It may not infer near-semistability from a bulk Toeplitz heuristic or a
black-box Turan--Nazarov inequality: the former ignores the exact boundary
residue imbalance, while the latter charges the superlinear ambient mode
count.  An automorphic supplier must first give an exact adelic realization
with HN, Smith and mod-16 compatibility.
Assembly may use the exact dual formulation: a primitive family of integral
coordinate classes defines a saturated quotient whose covolume is the
reciprocal of its exterior projection volume under
`Pi_F=I-J^t(JJ^t)^(-1)J`.  It may not replace the required lower bound for all
primitive exterior classes by ordinary real singular values of `J` or
`Pi_F`; the arithmetic class modulo the saturated row lattice is essential.
The row-space projector may be computed from the exact growing-order discrete
Sobolev Christoffel kernel.  Assembly may not substitute scalar Hahn,
fixed-order Sobolev, or bulk-only asymptotics without uniform mixed-derivative
control through both endpoints and primitive exterior minors.

Assembly may identify the highest residue weights with coefficients of a
primitive coordinate-diagonal projection in a symmetric-power tensor
representation.  It may not call this diagonal summand an `sl_2` submodule
or replace the Roy metric by the invariant `SU(2)` metric: genuine weight
projection convolves the coefficients, and lower poles introduce growing
harmonic corrections.  A valid use still requires all principal-part layers,
the actual integral metric, and primitive exterior-volume control.

Assembly may recover a mod-16 marker after iterated 2-saturation of a
stationary transfer lattice; the required number of layers is exactly its
largest 2-primary invariant exponent.  It may not assume this depth is
sublinear from stationarity: the one-node transfer has depth
`T-1-s_2(T-1)`.  The active mesoscopic use requires a redundancy-sensitive
truncated-log denominator bound proving `delta_2 log D=o(N)`.

Assembly may use primitive augmented determinantal content and the Gram Schur
complement to obtain `||wedge Pi_F y_i||>=1/covol(L)`.  It may not promote
this to HN near-semistability: the required rank-`q` scale is
`covol(L)^(-q/d) exp(-q o(N))`.  Any completion must explicitly supply the
missing rank-proportional Sobolev exterior gain.  In particular exact rank-one
semistability is false in a certified finite example; this neither proves nor
disproves the still-needed `o(N)` mesoscopic defect.

Assembly may use the exact bivariate Sobolev Gram symbol
`(sum_(i<m)(uv)^i)(sum_(j<W)e^(j(u+v)))`, including its two explicit boundary
numerators and its rank-at-most-four double-displacement identity.  It may not
replace inversion of the active `T x T` coefficient section by inversion of
either factor separately, nor infer arithmetic exterior bounds from low
displacement rank, entrywise estimates or bulk real asymptotics.

Assembly may use the exact all-principal-part Toeplitz boundary symbols, their
fraction-free adjacent-node relation, and the resulting block Christoffel
projector in the literal Roy metric.  It may not replace these growing blocks
by a fixed-size scalar Riemann--Hilbert problem: the minimal exact layerwise
linear state dimension is at least `m`, and the rational unipotent boundary
matrices are not uniformly integral.  Any RH or automorphic supplier must
retain this growing state and the integral residue lattice while proving the
primitive exterior-volume inequality.

Assembly may use the universal primitive Schur-complement bound to discharge
all exterior ranks `q>N^(17/10+epsilon)`.  It may not cite this as an all-rank
semistability theorem: low and medium ranks remain open.  It also may not
iterate the adjacent residue recurrence without Smith saturation, because the
step is not primitive-preserving, or treat rank-four displacement as rank four
after taking exterior powers.

At the finite place assembly may not infer logarithmic Bockstein depth from
`qM>=T`; a fixed-odd-`M` square family has linear depth.  The empirically sharp
active candidate `q>=3 ceil(T/M)` is not yet a theorem.  Until a Delta-adic
threefold-redundancy proof is supplied, it cannot be used to claim canonical
mod-16 transport in the mesoscopic window.

Assembly may use operator/quiver capacity as an equivalent semistability
language, but not its generic integer lower bound for the unresolved ranks.
The ambient dimension and entry bit size make that bound lose
`N^(27/10+o(1))`, so it reproduces only the already-closed
`q>N^(17/10+epsilon)` range.  A valid capacity supplier must exploit the
filtered jet blocks and prove structured arithmetic cost `o(qN)` in the same
Smith-saturated Roy lattice.

Assembly may use adelic slopes as an exact reformulation of the primitive
exterior target.  It may not infer the bottom `Q_N` quotient slopes from
sectional capacity, arithmetic Hilbert--Samuel, an Okounkov weak limit or
equidistribution: these control averages or weak distributions and allow a
small exceptional HN tail.  The following full-dual lemma supersedes the
earlier need for uniform quotient theta decay; capacity discrepancy and an
effective truncated HN large-deviation statement remain secondary routes.

Assembly may replace the all-quotient exterior requirement by one full-dual
theta estimate.  For every metric quotient `Q` of `L`, the isometric inclusion
`Q^dual subset L^dual` and Poisson summation give
`covol(Q)<=s^rank(Q) theta(sL^dual)`.  It may therefore use
`log theta(sL^dual)=o(N)` at mean scale to cover every rank at once.  It may
also use a rank-one `o(N)` first-minimum bound, since Minkowski's first theorem
then supplies all exterior ranks with only `(1/2)log d+O(1)` additional loss.

Assembly may identify the full-dual theta estimate exactly with the upper
local CLT for a product discrete Gaussian under the literal jet map.  It must
include the image-lattice factor `g=gcd(maximal minors)`; omitting it gives the
wrong Gaussian cell mass.  Central-arc Hessian control from `JJ^t` is not a
proof: a structured Fourier minor-arc estimate on the Smith image torus is
still open.  Real DPP/Fekete capacity may locate one good coordinate section,
but an explicit primitive shear family proves that it cannot supply the
every-class conclusion by itself.

Assembly may use the exact wrapped-energy inverse theorem only below
`lambda_1(L^dual)^2`.  It may not present this as an independent proof of the
rank-one bound: the threshold is sharp, and shortest dual vectors create the
secondary Fourier centers.  Smith normal form removes duplicate exact periods
but does not bound the floors of the `L^dual/L` secondary sheets.

Assembly may use falling-factorial, Hasse or residue coordinates only after
charging their literal lattice indices.  Global clearing respectively costs
`lcm(1,...,T-1)`, `(m-1)!`, or a primitive binomial boundary vector of height
at least `(2^(W-1)/W)^m`; each is supercritical at the active scales.  A valid
rank-one proof must exhibit a same-lattice integral cancellation or a short
rationally spanning kernel basis, rather than move these costs into an
unrecorded period lattice.
