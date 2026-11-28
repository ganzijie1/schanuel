# RH theta/base-change/induction 七资产包

## 0. 结论边界

本包整理的对象不是“有一个基变换结论”，而是仓内实际使用的构造、分支、逐层运输和失败处理方法。直接证据来自：

- `R2.quadBC2` 的 theta 构造与 lift/self-twist 二分；
- `upQuadI_of(_alt)` 对 self-twist 分支的排除；
- `upSolI_of(_alt)` 与 `awUp` 的扩张次数强归纳；
- `indAutLP_of_upQuad_upSol_indAutCs` 的复合域组装。

这里没有宣称 published inputs 的数学证明体或最终 compiled dependency/axiom closure 已闭合，也没有把这些资产外推为任意 reductive group 上的函子性。

## 1. 资产一：因果链，而非定理清单

### 1.1 二次链

```text
theta data / Weil action / measure data
  -> ThetaLiftTrivialOrbitTermsVanish 分支
     -> vanish
        -> ne + smooth + exp
        -> nonzero theta span
        -> irr
        -> irreducible cuspidal constituent
        -> cap + split + unr
        -> quadratic base-change lift
     -> nonvanish
        -> dih
        -> quadratic self-twist certificate
  -> QuadLiftRealToComplexRankTwo
  -> upQuadI_of(_alt)
     -> exclude self-twist by Frobenius sign + twist compatibility
        + Schur + restricted irreducibility
     -> bcAtt0 transports regularity/attachment/infinity type
  -> UpQuadI
```

因此 `ThetaLiftTrivialOrbitTermsVanish` 的否定不是无结构的失败；它返回一个可被下游分类信息排除的额外对称性。

### 1.2 可解塔与诱导链

```text
CyclicBaseChangeLiftRankTwo
  -> prime-index cyclic step upCycI
  -> upSolI_of(_alt), strong induction on [E:F]
  -> UpSolI

E = k0 sup T.K, M = k0 sup T.L
  -> UpQuadI over k0 -> E
  -> UpSolI over E -> M
  -> polarization + regularity + SplitBad + AllW
  -> IndAutCs over M -> T.L
  -> IndAutLP
```

`awUp` 重复使用同一降度骨架，但运输的是 `AllW`：degree-one 分支显式处理 local field equivalence、norm 和 support；prime step 通过 `winUpDown` 运输 window；剩余塔递归处理。

## 2. 资产二：对象正规化账本

每一塔层必须携带同一个状态，而不能只记录“存在某 cusp form”：

```text
TowerState_i =
  (F_i,
   pi_i,
   rho restricted to G_{F_i},
   attachment witness,
   regular/infinity-type multiset,
   polarization/character data,
   finite bad-place set,
   local Satake or supercuspidal-support data,
   Haar/additive-character/Whittaker normalization,
   nonzero/cuspidal witness)
```

层间接口必须证明：

1. Galois restriction 的复合与塔的 algebra map 是同一对象；
2. Satake 参数按 residue degree/Frobenius power 运输；
3. infinity type 按 embedding pullback 运输，并保留 distinctness；
4. twist、central character、polarization character 的方向和幂次一致；
5. bad places 加入 ramification/provider exceptional places 后仍为有限；
6. local component/support 经 norm 或 local-field equivalence 后与目标表示相同；
7. nonzero 与 cuspidal 证书绑定到实际构造的 theta span/constituent，而不是只绑定到协变公式。

`IndAutLP` 中 `E = k0 sup T.K`、`M = k0 sup T.L` 是对象识别的关键：二次上升、可解上升和诱导必须在这两个明确的复合域上对接。

## 3. 资产三：预算与严格下降量

这里的“预算”主要是结构预算，不伪造尚未抽取的分析常数。

| 预算 | 单层更新 | 验收条件 |
|---|---|---|
| 塔深/终止 | `d_i = [F_target:F_i]`；非平凡步取 prime-index normal subgroup，得到 `d_{i+1} < d_i` | 递归调用必须使用严格较小的 finrank；degree one 单独闭合 |
| 次数 | `[E:F] = [K:F][E:K]`，prime-index 因子显式出现 | 不允许在原次数上递归 |
| 秩 | base change 保持 rank；automorphic induction 按扩张次数扩大 rank | 每次 rank 改变必须与 characteristic polynomial 身份对账 |
| 无穷型 | embeddings 拉回/合并，`IndAutLP` 检查四个 distinct weights | 不能只保留 weight 数量，必须保留 multiset 与 injectivity |
| 坏处 | pullback 旧坏处，再并入 ramified/provider exceptional places | 最终 `SplitBad`/unramified consumer 必须指向同一集合 |
| character/twist | norm pullback、conjugation 与 untwist 逐层登记 | 不允许在塔顶静默消去 character drift |
| window/support | residue cardinality 与 character absolute value 同时取 inertia-degree 幂 | `winUpDown` 两边不等式必须等价，而非只单向估计 |
| 非零性 | theta test vector -> nonzero span -> nonzero constituent | 协变性、光滑性或增长不能替代非零证书 |

可解群分解给出的 prime-index 步数至多是 degree 的素因子重数；仓内真正用于终止的证书是每步严格降度，而不是一个未经使用的松上界。

## 4. 资产四：可复用接口

### 4.1 `ThetaKernelConstructor` contract

一个可迁移的 theta constructor 至少返回六类证书：

```text
ThetaKernelConstructor(input) =
  { action_covariance,
    smooth,
    moderate_growth,
    nonzero,
    cuspidal,
    local_component }
```

- `action_covariance`：核重排与 Weil action 确实给出群作用/自守协变；
- `smooth`：finite/compact/Lie generators 的稳定性和导数闭合；
- `moderate_growth`：reduction/Iwasawa 区域、theta/Fock bound 与测度正规化共同给出增长；
- `nonzero`：独立 test vector/Fourier coefficient 证书；
- `cuspidal`：所有相关 constant terms 消失；
- `local_component`：split/inert/unramified 处的 Satake/Hecke 数据与目标 base change 相符。

只有前一项并不构成 automorphic representation constructor。

### 4.2 `PrimeTowerStep` contract

```text
PrimeTowerStep(State_F, F -> K of prime degree)
  -> State_K
  + attachment transport
  + infinity transport
  + character/local-support transport
  + updated bad-set certificate
```

### 4.3 `FailureImpliesSymmetry` contract

```text
construction alternative fails
  -> explicit symmetry witness (IsoTwist / conjugate isomorphism)
  -> independent rigidity or irreducibility theorem excludes witness
  -> desired construction branch
```

这个接口可迁移到 Schanuel 研究的，是“失败生成结构证书”的逻辑形式，而不是 theta/base-change 的专用表示论内容。

## 5. 资产五：失败证书

| 失败位置 | 必须返回的证书 | 不能接受的替代 |
|---|---|---|
| theta trivial orbit 不消失 | `dih` 产生 quadratic self-twist | “theta 方法失败” |
| self-twist 排除失败 | 缺少 Frobenius sign/twist compatibility/Schur/restricted irreducibility 中的具体一项 | 直接选择 lift 分支 |
| theta span 为零 | test vector 或 Fourier coefficient 的非零链断裂 | 用 smooth/covariant 推断 nonzero |
| cusp 性失败 | 一个明确未消失的 constant term/orbit | 把 moderate growth 当 cusp 性 |
| local matching 失败 | 指定 place 的 Satake/support/norm mismatch | 只核对一个 Hecke 特征值 |
| tower 递归失败 | `finrank` 未严格下降或中间域不满足 normal/prime-index | 把整座 solvable tower 当一次调用 |
| character 漂移 | twist/norm/conjugation 身份无法交换 | 在最终对象中省略 character |
| final assembly 失败 | E/M 复合域、regularity、polarization、SplitBad、AllW、induction 中的命名缺口 | 只报告最终 `IndAutLP` 不存在 |

## 6. 资产六：专用边界

已形成的方法论边界：

- rank-two real-to-complex quadratic base change 的 lift/self-twist alternative；
- cyclic prime step和 finite solvable Galois tower；
- 当前 `GL_n` cusp/Satake/support/strong-multiplicity-one 语言；
- 特定 Weil/Fock/theta kernel、Haar/Iwasawa、Whittaker 和 local Hecke 计算；
- `IndAutLP` 所需的 CM/复合域、regular polarized 与 rank-four induction 设置。

未获授权的外推：任意非 Galois tower、任意 reductive group、无 cuspidality/genericity 的谱、无局部 Langlands 对接的“局部分量”、以及从协变核自动得到非零 cuspidal representation。

## 7. 资产七：形式化与计算工具

本包的低内存审计器 `computations/rh_theta_basechange_induction_seven_asset_audit.py`：

1. 只读取五个命名 Lean 文件，不递归装载全源码树；
2. 核对 `quadBC2` 二分及 `ne/smooth/exp/irr/cap/split/unr/dih` 两支；
3. 核对 `upQuadI_of(_alt)` 的 self-twist exclusion；
4. 核对 `upSolI_of(_alt)`、`awUp` 的 finrank 强归纳、prime-index 与严格降度；
5. 核对 `IndAutLP` 的 `E/M` 复合域和 `UpQuad/UpSol/AllW/IndAutCs` consumers；
6. 核对本包六项 constructor contract、七资产标题、registry/gap 状态；
7. 阻止文档误称 published inputs 或 compiled closure 已闭合。

## 8. 当前状态

| 资产 | 状态 | 剩余缺口 |
|---|---|---|
| 因果链 | partial | 直接链已闭合；published supplier 与 compiled minimal slice 开放 |
| 对象正规化 | partial | E/M 与主要对象已对账；全塔 character/local component 单表尚未逐声明闭合 |
| 预算流 | partial | finrank、rank、weights、bad-set、window 预算已提炼；深层分析常数开放 |
| 接口 | closed（方法论接口） | 不等于底层数学 provider 已证明 |
| 失败证书 | closed（直接层） | 更低 published rigidity inputs 仍开放 |
| 专用边界 | closed | 不外推为一般函子性 |
| 工具 | partial | 低内存 source-anchor checker 已有；compiled edge/axiom closure 尚无 |

这组资产足以作为后续超越数论研究中的设计模板，但不足以据此宣称 Schanuel 已有证明工具链：可迁移的是 constructor contract、strict-decrease tower ledger 和 failure-implies-symmetry；theta、SMO、local Langlands 与 CM induction 本身仍是专用输入。
