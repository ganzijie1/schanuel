# RH 到 Schanuel 的专项方法论迁移台账

日期：2026-11-26

## 0. 范围与判定纪律

本文只提炼 RH 证明资产中的方法论、范式和审计工具，不迁移 RH 结论。专项覆盖：

```text
局部到整体；完备化/饱和；Hasse/喷射；同对象比较；
加权 Gram；证书化审计。
```

每项只给三种迁移判定：

- **已验证**：RH 资产中已有可复核的、领域无关的方法契约或审计工具，可原样用于
  Schanuel 工作流；这不表示它自动提供缺失的 Schanuel 数学定理。
- **需适配**：RH 中机制真实存在，但其供应者、对象、量词或 metric 是 RH 专用的；
  必须在 Schanuel 的实际 endpoint 上重新证明。
- **不可迁移**：不能作为 Schanuel 的直接数学供应者。包括 RH 专用定理，也包括
  provenance 不成立的情况，例如把 Schanuel 侧独立证明的 Hasse--Schmidt 定理反记
  为 RH 成果。

证据强度严格分开：source-level 方法审计、compiled membership、exact axiom set、
semantic row 和 kernel artifact 互不替代。RH 方法论完成契约仍为 `0/18 complete`；
本文的“已验证”只指表内那一项工具，不是 RH 或 Schanuel 完成声明。

结构化台账和检查器：

```text
computations/rh_schanuel_specialized_migration_ledger.json
computations/rh_schanuel_specialized_migration_ledger.py
```

## 1. 总表

| ID | 专项机制 | 判定 | RH 中实际验证到的层级 | Schanuel 的精确动作或边界 |
|---|---|---|---|---|
| LG-1 | 用完整 object key 驱动局部兼容方块 | 已验证 | local/global 两侧必须共享 field、place、normalization、representation；同名 API 不足 | CommonRoy 每条局部 Smith/Rees/评价输入必须携带同一 endpoint key |
| LG-2 | mapping cone / Euler / product-formula 的 typed local-to-global compiler | 需适配 | CountV 的 Selmer 六项 cone 到实际 source consumer 已做同对象 crosswalk；compiled/semantic/axiom 列仍开 | 为关系 prime、四面复形和评价构造实际交换图；不能只汇总局部秩 |
| LG-3 | Hasse norm、LLC、theta/base-change 等 RH 局部到整体供应者 | 不可迁移 | 依赖数域、局部对应、CM/自守对象及专门正规化 | 只能迁移“逐假设登记与兼容方块”方法，不能重命名定理后使用 |
| CS-1 | 完备化对象键与正规化运输 | 已验证 | `field -> height-one prime -> adic completion -> valuation subring -> normalized local object` 被明确分型 | 任何 p-adic/adelic Schanuel 路线必须先固定 coefficient field、place、valuation 和 normalization |
| CS-2 | saturation-first quotient calculus | 需适配 | II2 的 saturated quotient、primitive exterior line、orthogonal quotient 和 Gram/covolume 链在 source 方法层实质存在；全塔 join 开放 | 先构造 actual `R_N^sat`，再放入 primitive constant、Smith 和 weighted metric；不能先算非饱和 Gram |
| CS-3 | RH 的数域完备化、有限 adele 拼接、Hasse norm local-global theorem | 不可迁移 | 结论依赖 Dedekind/number-field/idele/norm hypotheses | Schanuel 若需要类似拼接，必须对指数多项式证书另建全局对象和局部化定理 |
| HJ-1 | Hasse--Schmidt arbitrary-resolution prolongation | 不可迁移 | 这不是 RH 资产；RH 中的 `Hasse norm` 与喷射无关 | 可使用 T4 侧独立证明 `J_h(AB)=J_h(A)J_h(B)`，但不得列为 RH supplier |
| HJ-2 | nodewise Hasse evaluation 与 fiberwise signed totalization | 不可迁移 | 这是本工作区 Schanuel 侧的新定理，不来自 RH 证明链 | 可作为 CRC-1 的形式 relation-factor 工具；actual production fold 仍需 node-unfolded comparison |
| HJ-3 | 稠密测试对象/全幂 traces 恢复整体对象 | 需适配 | III3 的 closed-Frobenius 路线展示“测试数据 + closedness/rigidity -> global object”范式 | 若用于 jets，须证明所选 jet family 是 faithful、closed 且保持 endpoint key；类比本身不够 |
| SO-1 | SameObjectCertificate / 字段级 crosswalk | 已验证 | A3 对 coefficient、field/place、dual、local condition、host、normalization、charge 九列逐项匹配 | T2/T4 bridge 必须以同样字段级 crosswalk 核对 lattice、constant、evaluation、metric 和 consumer |
| SO-2 | equality / isometry / controlled transport 三分法 | 已验证 | RH 资产明确排除“同 rank、同名字、unimodular 即同 metric” | Schanuel bridge 只能给 literal equality、based isomorphism，或带 Smith 与 condition-number 账本的 transport |
| SO-3 | 覆盖全 RH 活动链的统一 object-key graph | 需适配 | 生命周期 L01/L05/L06 仍 partial/open；局部 same-object 成功不能升级为全链 | CommonRoy 必须先闭合自己的端到端 key graph，不能借 RH 尚未闭合的全局 join |
| WG-1 | 同一饱和 determinant line 上有限 index 与无限 Gram 一次收费 | 需适配 | II2 的局部 determinant calculus 实质；chain-indexed common line、全塔 consumer 和 compiled/axiom closure 开放 | 在 actual weighted T2/T4 quotient 上证明 finite divisor 与 Gram leverage 是同一 rank-one line 的两处度量 |
| WG-2 | isometric realization discipline | 已验证 | `Rerealize` 方法要求 local norm-preserving transport；integral unimodular 不自动保持 archimedean metric | 禁止以 Smith 等价或整数换基替代 weighted Gram pullback；必须给 isometry 或显式双向 distortion |
| WG-3 | CM 共轭 place 配对、reference Gram product formula、relative-trace frame energy | 不可迁移 | 这些是 RH theta/period/trace 的专用供应者 | Schanuel 需要指数多项式 endpoint 自己的 product-formula/energy 定理 |
| WG-4 | threshold/corank/layer-cake 控制坏方向份额 | 需适配 | RH 中是成熟平均化范式，但依赖共同 metric、joint energy、uniform terminal loss | T2 只有取得统一 singular-direction energy 和 loss 后才能使用；非零性或无共同核不够 |
| CA-1 | source/compiled/axiom/semantic 四账 artifact join | 已验证 | A6 给出 canonical release key、禁止规则和逐列 OPEN 纪律；10 行中 0 行 fully joined | Schanuel 候选证明也必须逐 gate 保存四账，缺列不得以 checker PASS 补齐 |
| CA-2 | active consumer tracing | 已验证 | theorem/import/name 只有到真实 term-level consumer 才获得信用 | 每个 Roy/T2/T4 改善必须能追到 CommonRoy/Gate I 的活动消费边 |
| CA-3 | provider-typed unique-charge ledger | 需适配 | finite index、Gram、frame、cover、bad rank 的 owner 类型已形成；RH 全局 budget DAG 仍开放 | 为 `D_fin`、factor 3、shear、weighted Gram、Roy halo、terminal loss 各指定唯一 owner |
| CA-4 | checker 与数学证明的证据边界 | 已验证 | RH lifecycle/A6 明确：schema、hash、有限矩阵或 node membership 的 PASS 不证明数学闭合 | Schanuel 检查器只证明其声明的有限事实；completion 必须另由同对象定理和活动 consumer 证明 |

统计：`已验证=8`，`需适配=7`，`不可迁移=5`。

## 2. 局部到整体：可迁移的是编译契约，不是 RH 黑箱

RH 中至少有五类不同的局部到整体拼接器：有限 Fourier 正交、Selmer/Poitou--Tate
mapping cone、Galois/自守下降、trace/product formula、以及格/行列式塔。它们不能合并
成一句泛化的 “local-to-global theorem”。每类都要求不同守恒量：群正规化、exactness、
local-component key、measure/product-one，或共同 saturated determinant line。

最强的可迁移正例是 A3 的 source-level same-object crosswalk：Selmer cone 的 coefficient
ring、places、representation、weight、local condition、host character 和 defect normalization
逐项进入 actual CountV consumer。它证明“局部证书怎样才算真正被整体消费者使用”。它并不
提供 Schanuel 的 relation-prime compiler。

精确证据：

- `RH-A3-SELMER-COUNTV-SAME-OBJECT-CROSSWALK.md`：九字段 crosswalk 与 actual `h5`
  consumer；
- `RH-III3-SEVEN-ASSET-PACKAGE.md`：`LocalObjectKey`、spherical/Iwahori 分支和
  normalization-keyed compatibility；
- `RH-METHODOLOGY-LIFECYCLE-INCREMENTAL-AUDIT.md`：L05_GLOBAL 为首个系统性 OPEN；
- `E:/schanuel/anthropic-rh-grh/lean-source/src/Development/AutomorphicArithmetic/CharacterBoxes/MainConclusion.lean`：
  活动顶层消费形态的 source 锚点。

迁移后的硬条件是：局部 Rees/Smith 数据必须在同一 actual augmented complex、同一
evaluation 和同一 product-formula object 上汇合。逐 prime 的正确原型不能自动整体化。

## 3. 完备化与饱和：两种机制不得混同

完备化解决局部拓扑/赋值对象的定义和近似；饱和解决积分商中的 torsion、primitive line
和有限 index。RH 的共享基础包把前者的对象键写成

```text
number field -> height-one prime -> adic completion
 -> valuation subring/place -> normalized local representation.
```

II2 则把后者写成

```text
saturated submodule -> orthogonal quotient -> primitive exterior line
 -> finite index + Gram covolume -> degree/HN slopes.
```

两条链可以在 adelic证明中相遇，但不能互相替代。尤其，局部化后自由不证明原整数像饱和；
完备处的同构也不自动给全局 primitive generator。

精确证据：

- `RH-B-SHARED-FOUNDATION-SEVEN-ASSET-PACKAGE.md`，Sections 2--3；
- `RH-II2-SLOPE-DETERMINANT-METHODOLOGY.md`，Sections 2--3、6--7；
- `RH-DETERMINANT-SLOPE-SEVEN-ASSET-PACKAGE.md`，Sections 2--7；
- `CRC1-CANONICAL-SATURATION-PRIMITIVE-ADJACENCY-THEOREM.md`：Schanuel 侧 canonical
  saturation 与 actual endpoint identification 的边界。

因此 Schanuel 可直接采用 “saturation first” 的顺序，却不能直接调用 RH 数域/adele
完备化结论来证明 `R_N^sat` 是 actual relation quotient。

## 4. Hasse/喷射：provenance 审计结果

专项检查没有找到可把 Hasse--Schmidt arbitrary-resolution prolongation归属于 RH 证明链
的证据。RH 文档中的 `Hasse norm` 是数域范数的局部到整体定理；它与

```text
J_h(A)_(r,b)=binom(r,b) delta^(r-b)(A)
```

不是同一概念。RH 中的 closed-Frobenius/all-power-trace 路线可迁移的是“由一族 faithful
测试量借 closedness/rigidity 恢复整体对象”的范式，不是喷射 functor 本身。

真正的喷射供应者来自 Schanuel 侧：

- `T4-ARBITRARY-RESOLUTION-HASSE-PROLONGATION-THEOREM.md`；
- `T4-ALL-ORDER-HASSE-TOTALIZATION-METHODOLOGY.md`；
- `NODEWISE-HASSE-FUNCTORIALITY-THEOREM.md`。

这些定理可以继续使用，但台账把 HJ-1/HJ-2 标为“不可迁移”，含义是**不可从 RH 资产
迁移或据此提高 RH 方法论完成度**，不是说定理为假。actual production 的共享目标 fold
仍不带 node grading，因此 relation Hasse factor 的 block-diagonality 也不能代替完整
production/four-face incidence ledger。

## 5. 同对象与加权 Gram：最接近 Schanuel 主瓶颈的资产

RH II2 最有价值的结构不是某个数值 covolume 界，而是：有限处 index 和无限处 Gram
必须属于同一 saturated determinant line，公共 basis change 只收费一次。`Rerealize`
进一步规定，积分 unimodular 运输不足以保持 archimedean metric；要么是 isometry，要么
显式支付 condition-number distortion。

这直接给 T2/T4 一个不可跳过的判据：

```text
same saturated quotient
+ same primitive rank-one line
+ actual weighted metric
+ finite Smith/index
+ explicit bidirectional transport
```

五项必须属于同一 object key。prototype Euclidean Gram、相同 Smith factors、相同 rank
或抽象有理同构均不够。

精确证据：

- `RH-II2-SLOPE-DETERMINANT-METHODOLOGY.md`：source proof graph、object graph、
  four-charge ledger、applicability boundary；
- `RH-DETERMINANT-SLOPE-SEVEN-ASSET-PACKAGE.md`：`SaturatedDeterminantSlopeTower`
  contract 与 failure certificates；
- `RH-A3-GLOBAL-CHARGE-OWNER-AUDIT.md`：finite index、infinite Gram、frame/cover owner
  和缺失 common chain certificate；
- `T2-T4-WEIGHTED-GRAM-SAME-OBJECT-AUDIT.md`：Schanuel 侧实际 bridge 的未闭合字段。

RH 专用的 CM 共轭 place、theta/period lattice、reference Gram product formula 和
relative-trace energy 不可迁移。可迁移的是 determinant-line 组织法和“坏秩份额而非逐方向
最坏值”的平均化范式；二者都需要 Schanuel 自己的 supplier。

## 6. 证书化审计：可立即复用的工具链

证书审计是本台账中直接可迁移程度最高的部分。

1. **四账分离。** Source FQN/path/hash、compiled node/object、exact axiom set、semantic
   role 分列，使用 canonical artifact key 连接。
2. **活动消费。** Import、同名、record construction、未投影字段均不算 consumer；必须
   找 term-level projection/call edge。
3. **对象键。** 字段级匹配，不以相同维数、rank、名字或公式代替 identity。
4. **唯一收费。** 每个 loss 有 provider、owner、charge site 和 downstream reuse；复用
   exact certificate 不等于二次收费。
5. **失败证书。** 缺 evidence 只得 `OPEN`，不能写成数学反例；有限 no-go 必须记录
   scope、witness、blocked consumer 和 repair contract。

A6 的实际结果尤其重要：10 个节点都有 source、compiled membership 和 semantic row，
但由于 artifact binding、object hash 和 9 个 exact axiom set 缺失，`fully joined=0`。
这证明 checker PASS 的正确含义可以是“所有 OPEN 被忠实保留”，而不是证明闭合。

精确证据：

- `RH-A6-FOUR-LEDGER-ARTIFACT-JOIN-AUDIT.md`；
- `computations/rh_four_ledger_artifact_join_a6.json`；
- `computations/rh_four_ledger_artifact_join_audit.py`；
- `RH-A4-ACTIVE-CONSUMER-SLICE-AUDIT.md`；
- `RH-A3-GLOBAL-CHARGE-OWNER-AUDIT.md`；
- `RH-METHODOLOGY-COMPLETION-CONTRACT.md`。

这些工具可原样用于 Schanuel 的 Gate A--I ledger，但它们只验证证据结构；它们不会构造
缺失的 saturated endpoint、weighted Gram bridge 或 terminal estimate。

## 7. 面向当前 Schanuel 路线的执行顺序

这份专项迁移审计给出的顺序是：

```text
SO-1 object key
 -> CS-2 actual saturation
 -> HJ-1/HJ-2 independent Hasse tools on the relation factor
 -> LG-2 actual production/relation/four-face compiler
 -> WG-1 same determinant line and weighted metric
 -> CA-3 unique-charge terminal ledger
 -> CA-2 active Gate-I consumer.
```

其中 Hasse 工具虽然已经独立成立，却不能越过 actual production fold、saturation 或 metric
三道桥。当前最先需要的新数学供应者仍是 universal actual saturated endpoint 及其
node-unfolded/controlled-fold incidence；加权 Gram 必须随后在同一对象上闭合。本文不声称
CRC-1、Gate I、RH 或 Schanuel 完成。

## 8. generic-LCI/conormal--Hasse 七层迁移案例

该案例把本台账的工具用于一个真实的 Schanuel 侧推进，但不新增迁移分类项，也不改变
`已验证=8、需适配=7、不可迁移=5` 或任何 gate 状态。完整对象审计见
`RH-GENERIC-LCI-CONORMAL-MIGRATION-AUDIT.md`。

| 方法论层 | 本次登记 | RH 资产给出的约束 | 当前退出证书 |
|---|---|---|---|
| 输入语义 | 先固定关系素理想 `p`，再一次选择 `f_1,...,f_c,s`；随后量化 `theta,N,P_N` | 保留外层量词前缀，禁止按窗口重选关系呈示 | `s` 与 `f` 可不依赖 `N`，但 endpoint 仍未从同一 `P_N` 发射 |
| 对象 | 局部供应者键是 `(p;f,s;K(f),exterior basis;theta,h)`，消费者键是完整 `K_N` | `SO-1/SO-2` 要求逐字段 equality、based transport 或显式代价 | Koszul LCI、monic Rees/Schreyer 和 actual `Phi_N` 三个对象尚无 based comparison |
| 局部机制 | `theta d_f-d_f theta=i_(theta f)` 将非切向项保留为 conormal face；外代数反对易给全阶 Hasse coherence | Hasse--Schmidt 是 Schanuel 侧供应者，不能冒充 RH 结论 | arbitrary fixed `p` 的 localized relation-side algebra 成功；只在此局部层记账 |
| 局部—整体拼接 | 需要从 `Q[x]_s` 上的 Koszul 对象下降到原积分关系格，再字面接入 production/four-face totalization | `LG-2` 要求 typed compiler，不允许由局部 quasi-isomorphism推断全局对象相等 | `BasedLCIDescentAttachment` 尚缺，故 `UniversalActualSaturatedEndpoint` 不变为闭合 |
| 定量账本 | displayed Hasse--Koszul 矩阵高度次临界；Rees/Schreyer contraction 高度另有供应者 | `CA-3` 要求 provider-typed unique owner；固定 localizer 不等于固定 charge | `s^{-kappa}` 的 `h` 阶延拓可需 `s^{-(kappa+h)}`；清分母支撑 `O(h deg s)`，当前 `32/25>6/5`，故虽有 `O(h log h)<N^u`，严格 `T`-窗口仍失败 |
| active consumer | 预期先供给 endpoint 的 relation component，再进入 `CommonRoyCertificate.CRC-1` | `CA-2` 只承认实际 term/based-map 消费边 | 当前只有 audit refinement；没有插入 `Phi_N` 的映射，因此 active edge 缺失 |
| 失败回灌 | 路线 A 会忘记 `s`-primary torsion，且逆 `s` 幂不自动限制到 forward-closed Roy 窗口 | failure certificate 必须返回下一最小 supplier，而非把局部成功撤销 | 路线 B 先全局饱和再取 monic Groebner/Schreyer 模型，已消除 `s^h`；下一退出证书改为 production-labelled attachment |

这里的 `s`-分母窗口失败不是“generic LCI 失败”。有限生成事实上给出固定
`k=k(p)` 使 `s^k p subset (f)`，所以**基础理想层**的一次收费下降有具体候选；失败点是尚未把这个
理想级 isogeny 提升为原 based 复形上的有限支撑链比较。若该比较使用 `s` 的逆，求导会
重新产生随 `h` 增长的幂；固定基础饱和指数不等于固定 prolonged denominator。尤其，`s(z)!=0` 只说明评价点
没有被局部化删除，不能推出原饱和格中的 primitive constant。

### 8.1 路线 B：失败回灌后的全局饱和分辨

`T4-GLOBAL-SATURATED-RESOLUTION-DESCENT-AUDIT.md` 实现了路线 A 失败证书所预测的
saturate-first 分支。固定

```text
A=Z[x],  R=Z[1/D],  P=p intersect A,  P_R=(J_R:s^K),
```

并在 `P_R` 本身上一次选择齐次 monic Groebner/Schreyer 分辨。其七层登记是：

| 方法论层 | 路线 B 新事实 | 仍未闭合的接口 |
|---|---|---|
| 输入语义 | `D,K,P_R`、term order 和 monic package 均在 `N` 前固定 | 必须与同一个 selected `P_N` 的 production packet 汇合 |
| 对象 | 供应者是 global monic package 的 chosen cleared `Z` lattices | 它们不是 original production-labelled bases；对象漂移仍在 |
| 局部机制 | polynomial resolution matrices 的 Hasse 延拓不含 `s^{-1}`，故 `NO_S_POWER_HALO` | 只得到抽象 relation factor，不是完整 four-face differential |
| 局部—整体拼接 | `P_R` 已由固定 saturation 得到，不再逐窗口 prolong localized comparison | 缺 `Production-labelled global-resolution attachment` |
| 定量账本 | 一个 `D^L(T)`，`L(T)=O_p(T)`，同时清除全部 jet orders | 这是 `D^O(T)` finite-place isogeny，不是 integral splitting；不能把 determinant 按 rank 收费 |
| active consumer | constant standard monomial 与 order-zero augmentation 已在 chosen lattice 上存在 | 尚无进入 actual `Phi_N`、`C_N` 或 CRC-1 的 based edge |
| 失败回灌 | 路线 A 的 `O(h deg s)` 支撑失败被真正移除 | 失败位置前移到 actual production labels、returned faces、full evaluation 和 augmented null-homotopy |

这里的成功与对象边界必须同时保存。路线 B 给出的 integral identity 是

```text
d H_T+H_T d=D^L id-widehat(P)_T,     L(T)=O_p(T),
```

位于人为选定并清分母的 relation-side `Z` lattices 上。它证明 no-`s^h` 和一次
`D^O(T)` isogeny，但不证明这些格等于 actual production lattice，也不证明在 `Z` 上
primitive split。所以下一个最小定理已经从泛称的“integral descent”收紧为：在已经收费的
`D^O(T)` 后，给出 forward-closed、保 constant/evaluation/conormal returned-face、次临界高度的
production-labelled based comparison，并在原 bases 中发射 `P_N,C_N,R_N`。

### 8.2 functorial attachment 成功与 rational nonsplitting 回灌

`T4-GLOBAL-RESOLUTION-PRODUCTION-ATTACHMENT.md` 已进一步关闭路线 B 的一个真实接口。
对固定 global polynomial resolution `F`，它在有序 based schema 中构造

```text
A(q,h)=Tot(P(q) tensor J_h(F)),
Aug_q:A(q,h) -> P(q) tensor S/I.
```

这里 `P(q)` 是 genuine coefficient--Toeplitz production complex；因此 square-zero、相邻
common bulk、fibrewise Spencer return 以及保 labelled constant/order-zero evaluation 的 typed
augmentation 都是 functorial success，不再只是 chosen relation lattice 内部的存在性。
但 `A(q,h)` 仍不同于含最终 extension coupling `C_N` 的 actual endpoint；尤其 scalar
constant row 一般满足 `kappa Phi_q != 0`，不能把 typed relation augmentation 改名为
CommonRoy 的 scalar consumer。

`T4-EVALUATION-COMPATIBLE-AUGMENTED-NULLHOMOTOPY-AUDIT.md` 给出下一层失败证书。
即使在全局积分正则素理想 `P=(x)`、`theta=d/dx`、`z=0`、Hasse cutoff `1` 上，仍有

```text
R=[0 0;1 0],  P=[1;0],  C=[0 0;0 1],
C != P X+Y R even over Q.
```

所以该阶段的七层登记更新为：

| 方法论层 | 新获得的信用 | 不得跨越的边界 |
|---|---|---|
| 输入语义 | 固定 `F,P(q),q,h` 后 attachment 由 tensor/Hasse functor 唯一生成 | actual `C_N` 仍须由完整 endpoint 发射，不能从抽象 totalization 猜测 |
| 对象 | `A(q,h)` 有 genuine production labels 与 global Schreyer roles 的完整 based key | 它不是 `[P_N C_N;0 R_N]`；typed `Aug_q` 也不是 scalar `kappa` consumer |
| 局部机制 | `D^2=0`、common-bulk identity、Spencer fibre return、typed augmentation 成功 | square-zero 只使 extension 成为 closed cocycle，不使其成为 boundary |
| 局部—整体拼接 | relation resolution 已 functorially 接入 production complex | complete signed endpoint、actual evaluation row 和非零 coupling 仍未拼接 |
| 定量账本 | attachment 不新增 basis-change denominator，继承 `D^O(T)` 和已有高度 | rational class 非零时任何高度界都不能制造 nullhomotopy |
| active consumer | `Aug_q` 是到 `P(q) tensor S/I` 的真实 chain-map consumer | 尚无 `C_N`、CommonRoy scalar evaluation 或 weighted Gram 的 active edge |
| 失败回灌 | cutoff-one 反例证明 nonsplitting 已在 `Q` 上发生，与 localization torsion 无关 | 新 repair rule：先分离 surviving homology，证明 coupling 在其上为零，再只收缩 acyclic pairs |

这产生一个必须加入后续证明设计的新范式：

```text
construct a closed extension cocycle
 != prove a nullhomotopy;

split over Q into surviving homology + contractible pairs
 -> emit the induced coupling on surviving homology
 -> prove that induced map is zero
 -> contract only the acyclic pairs
 -> then clear the one finite denominator and prove evaluation/height bounds.
```

因此 `D^2=0`、regular sequence、Koszul exactness before augmentation、non-tangency、forward
closure 和 typed augmentation 即使同时成立，也不能替代 homology-level vanishing。反例只否定
自动推论，不否定尚未发射的 actual Roy coupling 可能具有额外消失结构。

本案例形成如下失败回灌环：

```text
localized conormal/Hasse success
 -> object-key drift detected
 -> s-primary/window/augmentation costs exposed
 -> Route B global saturated monic resolution (no s^h, D^O(T) isogeny)
 -> chosen-cleared-lattice versus actual-production-basis drift
 -> functorial global-resolution/production attachment + typed augmentation
 -> closed extension cocycle versus rational nullhomotopy audit
 -> separate surviving homology, prove induced coupling zero,
    contract only acyclic pairs
 -> actual Phi_N consumer required before any gate update.
```

后续比较锥审计又补充了一条不可跳过的失败回灌顺序：

```text
rationally typed chain map
 != rational quasi-isomorphism;

check free cone homology first
 -> compute integral torsion exponent and order separately
 -> identify the exact consumer image
 -> prove the consumer kernel invisible in the determinant line
 -> only then record an once-paid finite charge.
```

`T4-ISOGENY-CONE-TORSION-AUDIT.md` 在 `q=1,2` 的完整整数 Smith 计算中发现，
清分母 `3` 或 `6` 的 B/R 锥仍有自由 `H_1,H_2`，有限扭曲指数为 `24`，而非前向
分母 `3`。评价只给出到 `Z/3` 的满射，并遗留增长的核和不可见的 2-primary `H_1`。
因此当前比较锥不能作为“有限修正一次收费”的供应者；该有限窗口结论不外推到全 `q`，
也不改变 CRC-1、Gate I 或 Schanuel 的开放状态。

因此它是七层方法论的一个正例：局部成功被保留，对象变化和定量损失没有被隐藏，失败
证书直接生成下一最小定理；checker 的通过只验证这套登记忠实，不证明该定理。

### 8.3 从全锥反例到同调匹配商、Ext 运输和分型费用

后续 `T4-CANONICAL-HOMOLOGY-MATCHED-CORE.md` 没有继续强迫整个 literal/actual
复形成为准同构，而是按消费者真正读取的零次边界格构造规范商：

```text
0 -> K -> L -> P(phi) -> 0,
A_core=(3phi),
F1=I, F0=3I.
```

这给出一个可迁移的新范式：当 whole-object comparison 被自由同调反例否定时，先固定
active consumer，再寻找保持该消费者所需不变量的 homology-matched quotient；必须同时
公开被丢弃的正次数同调，不能把 relative success 改名为 whole-complex equivalence。

规范分裂中的非零耦合 `C_lower:P1 -> K0` 又暴露了 Ext 的方向。稳定化、mapping cylinder
和 contractible pair 不会把 `Ext^1(P,K)` 自动反向为 `Ext^1(K,P)`。正确的新最小问题是：

```text
find beta in Ext^1(A_core,K) with F^* beta=alpha.
```

`T4-CONSUMER-EXTENSION-EXT-LIFT.md` 利用本例的特殊事实 `F1=I` 给出显式整提升
`d_E=[[3phi,0],[C,R_K]]`。这关闭局部 Ext 运输接口，但不供应 universal actual endpoint。
由此提炼的工具规则是：先做 variance audit，再决定 pushout、pullback 或 Ext lift；不要把
“沿商对象的映射”误称为普通 pushout。

最后，`T4-CANONICAL-MATCHED-CORE-BUDGET-AUDIT.md` 把同一个 3-primary 修正分成四种
下游接口：annihilator/exponent 为 `3`，总阶/Fitting/determinant 为 `3^m`，实际循环
consumer 的像为 `Z/3`，其 determinant residual kernel 为 `(Z/3)^(m-1)`。B/R 合并后
完整成本为 `3^(8q+17)`，但

```text
log |T_core| <= (8N^(6/5)+17)log(3)=o(N^(27/20))
```

且指数余量精确为 `3/20`。因此新的费用范式是：数值次临界、同对象 owner、循环像重叠、
residual determinant invisibility 是四个独立状态；前者成功不能替代后三者。当前
`FINITE-OWNER` 和 residual-kernel trivialization 仍开放。

这段失败回灌链可复用为：

```text
whole comparison fails by free homology
 -> form the active-consumer homology-matched quotient
 -> expose the canonical extension class and audit its variance
 -> solve the correct Ext lift when an explicit representative allows it
 -> separate exponent, total order, cyclic image and determinant kernel
 -> charge only after same-object ownership and kernel invisibility.
```

### 8.4 相对消去、消费者先分裂与积分格交

新一轮审计把“相对对象”进一步拆成三个不可互换的层次。首先，
`T4-BR-DISTINGUISHED-TRIANGLE-AUDIT.md` 在 matched core 上构造 B/R 相对三角，
使共同 3-primary 因子处于相反行列式奇偶，形式相对成本只剩一个 halo 因子 `3`。
这并不消去普通直和端点中的大核，也不自动保留实际评价消费者。

其次，`T4-EVALUATED-RELATIVE-CONSUMER-SPLITTING-AUDIT.md` 给出更精确的顺序：

```text
先以 primitive evaluation + constant coordinate
分裂 Cone(3)_consumer
 -> 只在 ker(evaluation) 内形成 B/R 相对商
 -> 保留 consumer + halo，候选成本为 9
 -> 再要求 actual four-face incidence 发射该相对对象。
```

这形成新的消费者优先范式：相对消去之前先分裂不可丢弃的 active consumer；否则
行列式比值正确也可能删除最终算术不等式真正读取的坐标。当前 literal R 相对 B 仍有
五个额外 `K0` 方向，其两项复形同调变化为 `(delta H0,delta H1)=(3,-2)`，不能作为
contractible pairs 静默消去。higher-face incidence 因而是实际结构条件，不是记账细节。

`T4-LITERAL-FIVE-DIRECTION-HIGHER-FACE-NOGO.md` 随后把该条件进一步压缩：五方向的
全窗口 literal 顶端余核是 `Z^3 direct-sum Z/2`；乘积型四面总化形变收缩回原复形，
不会消去它。窗口 telescope 的 `I-T` 单位关联能规范杀掉三条 transition-zero 自由类，
但两条 jet-two 类按恒等迁移，留下一个 transition-persistent mod-two class。因此新的
最小供应者不是“更多乘积面”，而是一个奇系数、非乘积、保持评价与 owner 的 typed
corner incidence。这是失败证书生成更小正向定理的直接实例。

第三，`T4-LITERAL-BR-INTEGRAL-ROW-LATTICE-INTERSECTION.md` 表明公共对象不必来自逐行
相等或有理角色识别。有限窗口的精确 HNF/Smith 计算给出

```text
L_B intersect L_R = L_common,
[Sat(L_common):L_common]=2.
```

这提供 literal Mayer--Vietoris assembly 的新入口：先以积分行格交定义公共对象，再分别
研究 based presentation、饱和成本、评价和高阶面关联。因子 `2` 与 actual-role 比较的
分母 `3` 属于不同 object key，不能合并或互相抵消。

同时，`T4-R-MOD2-EXTENSION-OBSTRUCTION-AUDIT.md` 把一个常见诊断错误固定成规则：
单个 augmented RHS 的 rank jump 至多为一，不能计数 Ext 类的独立分量；应直接计算
`H1(P;F2) -> H0(K;F2)`。在 `q<=4` 的审计中该秩为 `q`，并随窗口增加新分量。
因此 window naturality 只说明障碍族相容，绝不等于存在 natural nullhomotopy。

由此新增的失败回灌链是：

```text
formal relative determinant cancellation
 -> split and retain the active evaluation consumer
 -> quotient only inside the evaluation kernel
 -> test the literal homology gap for contractibility
 -> if rowwise commonality fails, compute the integral row-lattice intersection
 -> assign every saturation/denominator factor to its own object key
 -> require higher-face incidence before promoting to the actual endpoint.
```

这一失败证书随后又分出三个层级。完整 repaired R 像格中，顶端 `Z/2` 类的同一代表
在已审计的 `q=1,...,6` 窗口实际具有精确阶 `8`；所以投影因子 `2` 不能另行收费。
形式最小奇 corner `partial c_d=e_(d,1,2)` 虽满足评价、窗口自然性与平方为零，但模二
轨道不变量证明它不来自现有 production、relation、四面乘积或窗口 incidence 的积分闭包。

由此形成新的“饱和优先、链模型后置”范式：

```text
先在完整像格中识别有限阶类及其唯一 owner
 -> 取 canonical saturation，并验证 evaluation-kernel 与窗口函子性
 -> 证明 canonical saturated H0 与实际 relation-prime 坐标同对象
 -> 只有消费者确实需要 based chain model 时，才寻找有 provenance 的 corner。
```

`T4-PERSISTENT-JET-SATURATION-ABSORPTION-AUDIT.md` 已关闭前两步：该 8 阶类评价为零，
canonical saturation 自动吸收它；固定 14 项边界与模 8 对偶字符进一步把结论提升到
所有 `q>=1`。实际坐标识别仍开放。`T4-MOD2-CORNER-EXTERNAL-MECHANISM-AUDIT.md` 还给出条件工具
`Cone(3 id_K)`：它在评价核上自然杀死所有有限 2-primary 同调，但本质是派生模 3
换端点，不是无害稳定化。只有在最终 CommonRoy 消费者通过该新端点因子化、且新
3-primary 成本有唯一 owner 时才能使用；当前不把它计作 CRC-1 进展。

### 8.5 固定维有理框架的原始格化与外部定理边界

`T2-LOCAL-PRIMITIVE-LATTICE-NORMALIZATION.md` 把 RH 行列式/饱和优先范式应用到
T2 奇偶终端框架。对固定维有理函数矩阵，先统一清分母得到整数矩阵，再以最大 minors
的 gcd 计算像格在其饱和中的指数；Hadamard 界和固定次数立即给出多项式高度。因此局部
primitive lattice、BIR saturation 与 based comparison 的总日志成本为 `O(log(j+1))`。
这排除了局部整数归一化的指数爆炸，但不构造穿过七层过滤的全局格或到 T4 的 based map。

`SCHANUEL-EXTERNAL-THEOREM-SUPPLIER-AUDIT.md` 同时固定了外部工具的合法迁移边界：
Ax/Ax--Schanuel 迁移 jet-rank preservation；周期理论迁移 formal-relation normal form；
张量欧式几何迁移 shared-label once-paid-owner test。与 Schanuel 等价的 toric period
algebraic-independence 猜想和仍未证明的 full exponential-period 猜想不得作为输入；六指数
的存在性结论也不能指定当前 consumer。故外部理论目前只强化内部对象设计和审计，不替代
`WeightedTerminalActualQuotientBridge`。

`T2-SEVEN-LAYER-INTEGRAL-LATTICE-BUNDLE-AUDIT.md` 把局部原始格进一步延伸为共享 mode
颜色射线上的 45 维七层积分格束，七层秩为 `(4,9,9,13,5,4,1)`。在 transported bases
中颜色转移严格为恒等，正 Gram 满足精确 pullback，局部条件增长为 `O(j^14)`。这里必须
把“函子性移动格束”与“同一个固定格”区分开：后者在 `j=3` 时因
`det(wedge^2 C)=(4/3)^117` 非整数而不可能存在。

这又提炼出一个矩阵压缩范式：不要直接攻击 `45x210` 全参数秩，而先证明

```text
rank [T_B;K_B]=10,
```

即 `T_B` 在 `ker K_B` 上单射；它随即推出完整 defect rank 为 `28`。
`T2-DEFECT-ALL-B-RANK28-ATTACHMENT.md` 已用一个奇分支图表和固定 45 图表偶分支覆盖
闭合该命题，并给出 `O(log(B+1))` 的原始格日志成本。当前**七层分别投影**的完整关联
仍只证明到 `B=5,6`；其后还需 changing-mode attachment 和 cap-to-bottom energy，故
weighted Gram 活动门没有关闭。

`T4-CANONICAL-SATURATED-H0-ACTUAL-COORDINATE-IDENTIFICATION-AUDIT.md` 则把“实际坐标
识别”压缩成精确充要条件。实际增广 `rho:C0->L_T` 一旦满足 `rho d=0`，会唯一诱导
`C0/Bsat->L_T`；它是同对象同构当且仅当

```text
ker_Z(rho)=Bsat,    rho(C0)=L_T.
```

有理正合只自动关闭第一项，第二项是独立 Smith/primitive-image 条件。素关系 `(2X-Y)`
给出保持常数与评价却具有 `diag(1,2,...,2^T)` 坐标指数的反例。因此 `Bsat/B` 与
`L_T/rho(C0)` 必须登记为两个不同 owner，不能因共享素数而合并。

窗口 owner 还必须记录真实箭头，而不是只记每窗 Smith 数值：终端 `Z/8` 进入下一窗后
降为 `Z/2`，核阶为 `4`，同时新终端产生新的 `Z/8`。现有 `j0` 又留下 3 阶 descent
障碍，不能冒充 `H0` 上的 primitive section。另一方面，整系数首一 Gröbner、窗口严格
Schreyer 与 split four-face 子类已经闭合 `bar(rho)` 的全单位 Smith；完整 conormal 端点
的最早缺块则是 `rho_0 d_1=delta_G rho_1` 中的 `G1,delta_G,rho1`。
该缺块现已由最小 primitive 目标 `Z --3--> Z` 闭合：
`rho1=(lambda d1)/3`，并有 `rho1 d2=0`。它只关闭 scalar evaluated chain map；
目标同调是 `Z/3`，不能代替无挠 actual-coordinate `rho_T`。

T2 七层投影也已从大矩阵压缩为二维湮灭子的四个 Plücker 坐标：

```text
Psi_B=p01*p23*p24*p47 != 0.
```

七层固定 minors 随即为 `1,(p23/p01)^4,p23/p01,(p23/p01)^2,
p24*p47/p01^2,1,1`。`T2-DEFECT-SEVEN-LAYER-PSI-THEOREM.md` 已用奇偶两支的精确
因式分解和 `j=t+3` 后的正系数证明关闭全参数非消失；有限符号样本没有进入证明。
因此全七层、所有 `B>=5` 的投影秩现为 `(4,9,9,13,5,4,1)`，T2 首个瓶颈推进到
changing-mode global energy。

外部供应审计同时限定了可迁移范围。Integral monic Gröbner--Schreyer theory 支持上述
严格首一子类，但局部化、Artin--Rees 与 Spencer 正合性都不推出一般积分原始像；
LGV/Postnikov 的非负网络或固定 positroid-cell 假设在最终 T2 对象上尚未建立。普通
Plücker 关系也不能强制指定的 `p01,p23,p24,p47` 同时非零。因此这些工具被登记为
条件供应器和诊断框架，而不是对当前两个开放端点的证明。

同对象 weighted 接口另揭示了一个不可省略的目标变换：actual 端 evaluation boundary
content 为 `3`，raw T2 端为 `1`，所以最小比较是 `Cone(3)->Cone(1)`，
`(F1,F0)=(3,1)`，且 `eta_raw S_raw=3 eta_actual`。它不替代无挠 `rho`。下一内部缺块是
weighted assembly `A_N` 与核方向正定补项；下一外部缺块是 `S_N,T_N,J_N,F_N` 的同一
交换图及 Gram pullback。

最小相邻窗现已把这条模板实例化到 typed prototype：
`G_F=A^T G_W A+K`，`ker A` 正好是不可见稳定化方向，且 cap-to-bottom 连乘被改写为
加性的 metric-defect telescope。RH A15 的一般形式是
`G=sum A_s^T H_s A_s+C^T C`，其正定充要条件为 `ker A intersect ker C=0`；这同时给出
joint energy 与一次收费的 determinant owner。当前仍未把真实 stabilized source、中央
28 维缺陷和上下 cap 全部识别进该分解。

外部图也已在固定窗内同时闭合 `S,T,J,F`、无挠 `rho`、degree 0/1 evaluation 与 Gram。
但最小相邻窗精确给出 `rho_1 I_0=0`；由于 `rho_0` 有整数截面，任何交换的 `J_01` 都被迫
为零。因此朴素 forward inclusion 不可能给出 injective、finite-index 或 primitive 的坐标
过渡。全局方案必须改用稳定 normal-form 格、forward halo、反向限制或 mapping telescope。

## 9. 状态

```text
专项迁移台账                        CLOSED;
RH 方法论全量完成                  OPEN (0/18 complete);
Schanuel actual saturated endpoint OPEN;
same-object weighted Gram bridge   OPEN;
CRC-1 / Gate I / Schanuel          OPEN;
completion claim                   false.
```

## 10. New methodology assets: stable tails and actual-orbit metrics

Two reusable proof patterns have now been isolated.

First, a stable coordinate claim must satisfy the six-field
`StableReesCokernelTail` contract: one fixed Rees presentation,
`t`-torsion-freeness, monic strict Groebner--Schreyer data, an eventual
standard-monomial tail, an integral unimodular splitting, and an explicit
height bound.  The monic principal instance `p=(Y-X^2)` satisfies the whole
contract.  For the actual endpoint, diagonal recentering plus fixed left
collar elimination closes the local transition mechanism, including the
no-tail identity and zero residual extension class.  The fixed actual bulk
Rees object and its `t`-colon are also closed, but its cokernel is the torsion
tail `(Z/3)[t]^4`, so the primitive free-tail fields fail.  What remains is
the moving top boundary, chain-valued augmentation, and either a subcritical
proof for `(4q+6)log 3` or a same-basis Archimedean cancellation, together
with the Roy metric comparison.

Second, when a proof consumes one transported determinant line, ambient
one-step positivity is stronger than necessary and can be false.  The
correct T2 object is the actual exterior chain, and the natural varying
metric restricted to its image line gives an exact logarithmic potential.
This is the RH A15 once-paid determinant principle in a genuinely typed T2
form.  It reduces the metric question to central line nonvanishing, terminal
angle/closure nonvanishing, reciprocal height, and a separately constructed
transverse complement on the raw source.  The central gate is now exactly
`rank(K_B U_B)=2`; the bottom gate is fixed-Schubert transversality
`det(F Z_B)!=0`.  Conditional reciprocal height is automatic at scale
`exp(-O(B log(B+1)))`, but neither orbit-transversality theorem is closed.

## 11. New methodology asset: multilevel theta multiplicity amplification

`SCHANUEL-MULTILEVEL-THETA-MULTIPLICITY-AMPLIFIER.md` extracts the shortened
RH proof's exact amplification pattern.  For `m` successive theta lifts the
verified parameter relation is `x <= m^2 <= 4x`, while the terminal comparison
has the form `m * totalRemainder <= error`; this yields a square-root saving.
The effective multiplicity is accumulated jet/divisibility gain returned by
an iterated seesaw identity to one lattice comparison.  It is not growth of
automorphic representation multiplicity.

The Schanuel migration is recorded as the eight-field TMA contract: actual
seed, chain, literal label preservation, levelwise nonvanishing, arithmetic
gain, all norm/index/height costs, a nonzero return identity, and an active
Common--Roy consumer.  This is placed strictly after CRC-1 and actual-orbit
nonvanishing.  No existing supplier constructs a theta chain attached to an
arbitrary hypothetical exponential relation, so CRC-1, both T2
transversality gates, Gate I and Schanuel remain OPEN.
