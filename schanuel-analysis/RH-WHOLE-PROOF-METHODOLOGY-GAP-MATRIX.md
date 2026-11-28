# RH/GRH 全证明方法论八维缺口矩阵

日期：2026-11-26

## 0. 口径

本文审计的是整个证明过程沉淀出的方法论，而不是最终定理清单。它把现有整理沿八个互不替代的维度重新验收：解析机制、代数/几何结构、局部到整体、定量高度、形式化/Lean 组织、失败模式、可迁移性和迁移边界。

`closed` 只表示该层该维度已有明确机制、证据和退出证书；`partial` 表示已有承重主链但仍缺传递叶、正规化、常数流或全局拼接；`open` 表示尚不能给出可复核的端到端资产。矩阵不声称 RH/GRH 已经由本工作区独立证明，也不声称 Schanuel 猜想已经证明。

八维代码如下：

| 代码 | 方法论维度 | 最低验收内容 |
|---|---|---|
| AM | 分析机制 | 核、延拓、谱分解、误差吸收或极点机制的输入输出与量词 |
| AS | 代数/几何结构 | 变形、上同调、表示、几何对象、格或行列式线的承重结构 |
| LG | 局部到整体 | 局部分型、兼容图、下降、全局拼接和对象同一性 |
| QH | 定量高度 | 常数、阈值、秩、赋值、范数、高度和重复收费检查 |
| FL | 形式化/Lean 组织 | proof-term 依赖、接口、实现、语义忠实性和计算证书 |
| FM | 失败模式 | 已排除替代路线、反例、资源失败与数学失败的分账 |
| TR | 可迁移性 | 可复用的输入输出契约、抽象范式或可运行工具 |
| TB | 迁移边界 | 专用输入、量词限制、同对象要求和禁止外推项 |

## 1. 八维覆盖矩阵

<!-- GAP-MATRIX-BEGIN -->
| layer_id | 证明层 | AM | AS | LG | QH | FL | FM | TR | TB |
|---|---|---|---|---|---|---|---|---|---|
| A_ANALYTIC | Landau、极点、延拓与异常零 | partial | partial | partial | partial | partial | partial | closed | partial |
| F_FINITE_HARMONIC | 有限 Fourier 平衡与局部分型 | closed | partial | partial | partial | partial | closed | closed | closed |
| C_COHOMOLOGY | 变形、Selmer、Poitou--Tate 与计数 | partial | partial | partial | partial | partial | partial | closed | partial |
| G_GALOIS | Galois row、局部兼容与下降 | partial | partial | partial | partial | partial | partial | partial | partial |
| U_AUTOMORPHIC | theta、基变换、诱导与谱选择 | partial | partial | partial | closed | closed | closed | partial | partial |
| R_TRACE | Rankin--Selberg、Whittaker 与相对迹 | partial | partial | partial | partial | partial | closed | partial | partial |
| Y_GEOMETRY | theta period、算术几何与强整除 | partial | partial | partial | partial | partial | partial | partial | partial |
| D_DETERMINANT | 格、斜率、余体积与行列式线 | partial | partial | partial | partial | partial | closed | closed | partial |
| L_LEAN | 形式化组织、语义审计与计算证书 | partial | partial | open | partial | partial | closed | closed | closed |
| E_END_TO_END | 从 `VWin` 到顶层 RH/GRH consumer 的全链 | partial | partial | open | open | partial | partial | open | partial |
<!-- GAP-MATRIX-END -->

这里没有把“某层存在 Lean 定理”写成八维全闭合。尤其 `E_END_TO_END` 的 `LG/QH/TR` 仍开放：当前文档已经重建大量局部机制，却尚未把所有角色、上同调、谱、几何、格和度量表示统一为一个逐对象、逐常数、逐 consumer 的最终正规化图。

## 2. 每层证据、缺口与退出证书

<!-- GAP-CONTRACT-BEGIN -->
| layer_id | 已有方法论证据 | 仍缺什么 | 退出未完成队列所需证书 |
|---|---|---|---|
| A_ANALYTIC | I1 的 16-module/44-declaration 内核集中、单侧窗口、唯一最近极点、real/nonreal 主部、双尾与严格 base-gap source 机制，以及 concrete `formB -> zeroFreeOn` consumer 已闭合 | I1 compiled edge/axiom/minimal-import closure，延拓/增长外部叶，以及该零自由供应者到独立 `VWinAt ψ 401` 构造的全传递 reconciliation 未完成 | 给出 `formB -> zeroFree_of_rpow_window -> lemmaL -> landau_window` theorem-specific compiled slice，并与 `VWin` 构造统一量词、对象键和每项误差唯一收费 |
| F_FINITE_HARMONIC | `ASK-MAIN=De`、稀疏 Fourier 支撑、局部类型表和多种 factor-two 分账已建立 | 20 个直接承重节点仍不是最小传递闭包，后续 family estimate 的 compiled 非循环路线未闭合 | 恢复 edge/axiom slice，并将每个异常轨道、正规化因子和下游 consumer 一一匹配 |
| C_COHOMOLOGY | framed mapping cone、六项账本、Selmer/obstruction bulk cancellation、构造性 square-zero 加厚及进入 `CountV` 的 single cotangent budget 已提炼 | 深层 PT、Euler、局部对偶供应者、`NumberU3U_s`、全部 shift/符号和 compiled/axiom 闭包尚未逐常量闭合 | 同一复形上的局部条件、对偶、Euler 数、关系上界、实际 lift 与 family consumer 的可运行证书 |
| G_GALOIS | 稠密 Frobenius/power-trace、away/above-`l`、spherical/Iwahori、`algNorm`/WD 对象键、三字段最终实例化及 source/compiled/axiom 分层已提炼 | 更深 `LitLoc/LitAut` published inputs 的 field-by-field 数学忠实性、半单化/连续性传递及 compiled/axiom 闭包仍开放 | 每个局部模型到同一全局 row 的交换图、假设使用表、consumer 对象键及逐字段 published-input 证书 |
| U_AUTOMORPHIC | `quadBC2` 的 constructor/self-twist 二分、六字段 theta contract、`upSolI/awUp` 的 finrank 严格下降塔、`E/M -> IndAutLP` 组装、有限 Hecke 生成元和共同卷积见证已形成 | published/compiled closure、全塔逐声明 character/local-component 对账及深层分析常数仍未闭合 | 以 `TowerState` 串起每层 constructor、descent obstruction、bad-set/window/support 更新和最终谱 consumer，并取得最小 compiled edge/axiom slice |
| R_TRACE | 逐列展开、last-row cutoff、Poisson/weighted-L2、provider-typed frame budget、product-one 测度正规化、rank-charge lint 与 `QUAL-FINITE` 换序链已提炼 | loop/Bessel/energy 的 `QUANT-RATE` 定量叶、active-family/tower 参数绑定及 compiled/axiom 闭包仍未端到端闭合 | 主项、loop、off-diagonal、密度、frame defect 与能量各自 provider 的统一常数/阈值/active-consumer 证书 |
| Y_GEOMETRY | II1 已闭合 `adm2 -> Pt/Nu -> finite divisor shift -> dualLat -> WordFacts/linkDIVt` 的 S3 强整除编译器、精确 `shiftMu/Q/28` 预算与失败证书；III2 的单-family covolume assembler 账本亦已形成 | `adm2` 深层 theta/CM/几何 suppliers、S4 compiled closure、全塔共同 determinant line、outer-tower normalization、cross-cover metric/degree、`m(X)`/`L3` joint amortization 仍开放 | 取得 `ChainCompositionCertificate`：同一 period/shifted lattice/based determinant line、层间归一化交换、显式塔长、once-paid divisor/metric/joint-energy 与 actual `L3` consumer 绑定 |
| D_DETERMINANT | 横向饱和 determinant 资产与 theta-free `OncePaidDeterminantTower` 已形成；literal unit pair 有 O(1) constant-coordinate split 与 Schur Gram；已发射 evaluation row 在共享 16 标签上和 actual 完全相同，evaluation-compatible split 的 log-height 为 `O(q)` | literal repair 的 38 个新增源标签不在 actual 108 列中，共同 raw 列还需 factor 3；q=2 reduced B/R 余核自由秩 3/7 且含多重 8-torsion，而 actual 余核仅自由秩 2、2-primary 为 Z/2，故 `C=0` direct-summand 实现被精确排除；weighted T2 Gram 仍开放 | 在 actual 108+1056 bases 中发射强制非零 `C_N`，用 evaluation-compatible controlled equation 消去额外 free/2-primary classes 并只付既有 factor 3；随后以同一个 `WeightedTerminalActualQuotientBridge` 实例化 `WeightedTerminalEstimate` 和 `MetrizedAugmentedEndpointBridge`，再装入 `OncePaidDeterminantTower` |
| L_LEAN | released corpus 的五 statement、三公理闭包、export hash、reference + multi-kernel replay 已外部闭合；compiled constant graph、kernel/semantic 双账本、S0--S4 三角、代表扫描与低内存 hash 工具已形成 | 本机完整构建复现、缺失 edge table、全语料 semantic interface census、承重 whole-record/typeclass/adapter、外部 published input 与共享基础版本忠实性未完成 | 每个顶层导出的最小 proof-term slice、axiom/export ledger、normalized type--supplier--consumer semantic ledger、同 artifact key 的资源配置与本机或明确外部复现证书 |
| E_END_TO_END | 已有宏观三主干图、编号分支登记、七资产矩阵和跨文档状态检查 | 尚无覆盖所有承重分支的单一对象图、预算图和失败图；不能按文件数或定理数折算进度 | 对所有编号分支完成 supplier--consumer、对象正规化、常数流、失败边界和迁移接口的最终 reconciliation |
<!-- GAP-CONTRACT-END -->

F14 refinement (fixed direct L3 route): the actual row-record consumer has
`covol := hL3 ... i` and independent `miStar := hM ... i`. It performs no L3
sum, but supplies none of the six `ChainCompositionCertificate` fields either.
Thus the geometry row remains open by terminal omission; no-row-multiplier is
not a lossless full-tower theorem. See
`RH-III2-F14-L3-TERMINAL-CONSUMER-AUDIT.md`.

### 2.1 编号分支到横向层的交叉锚点

横向层不能抹去编号分支的实际接口。`II2` 平均 Bost 斜率横跨
`D_DETERMINANT` 与 `R_TRACE`：其 finite relative index、infinite Gram loss、
field shift 和 frame defect 已分别分账，但从 II1 lattice、II2 quotient metric 到
II4 frame 的 `same-object` 证书仍开放；因此 `slope_bounds : BoundsMu` 不能仅凭
名称或公式相似被记为活动 `LinkMu` 的供应者。

`II3` 阿基米德高度链横跨 `Y_GEOMETRY`、`R_TRACE` 与
`E_END_TO_END`：活动源码链为
`KerSide + LastSide -> HtNums -> height_bound_at_set -> WordFacts`。共同阈值、
`exact-log-mean` 修正和 cancellation-first 账本已有 source 证据；仍缺 21 条件的
逐供应者/量词/对象/consumer ledger、II1/II2/II4 的 `same-object` 桥，以及传递
`compiled`/axiom closure。当前 F13 审计只把 II3/II4 绑定到同一 `FamP eps`
family consumer，并未证明该链进入 A4 顶层活动脊柱。

## 3. 方法论产物而非结论清单

现有材料可以提炼为四类复用产物，但每一类都保留验收边界：

1. **机制**：单侧集中核、稀疏 Fourier selector、framed mapping cone、失败迫对称、能量先于逐点上界、几何生成整除、平均斜率与 determinant-line 统一收费。
2. **范式**：先局部分型再整体平均；先构造对象再验证非零和兼容；先饱和商再比较 Gram；证明失败先生成结构证书；内核正确与数学规格分账。
3. **工具**：hypothesis-use ledger、provider-typed budget graph、rank-charge lint、compiled constant slice、Smith/exterior 双证书、低内存分批审计与有限精确计算检查器。
4. **迁移纪律**：迁移的是有输入输出和失败条件的接口，不是定理名称。凡依赖 CM、theta、特殊值、局部 Langlands、共同原格或特定权重表的步骤，必须把这些条件保留在新问题的接口中。

因此，“已经识别方法”与“方法已经成熟到可迁移”是两个不同状态；“可迁移”与“足以完成 Schanuel”又是两个不同状态。本矩阵只负责前两者的证据和缺口，不提供任何猜想完成宣称。

## 4. 维护规则

每次更新某个 `partial/open` 单元格，必须同时更新对应层的证据、缺口和退出证书；不得只改状态词。`computations/rh_whole_methodology_gap_audit.py` 只检查八维结构、状态词和退出契约是否齐全；`computations/rh_methodology_depth_audit.py` 另行报告纵向七资产矩阵中只有状态词而没有实质机制说明的格子。二者都不检查数学真伪，也不计算完成百分比。
