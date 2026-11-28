# RH 十八包全证明方法论覆盖独立审计

日期：2026-11-26

## 0. 审计口径

本文件审计的是完整证明过程沉淀出的机制、范式、工具和迁移接口，不审计“是否已经列出 RH
结论”。权威包清单取自 `RH-METHODOLOGY-COMPLETION-CONTRACT.md`；交叉核对材料为
`RH-TRANSFERABLE-METHODOLOGY-TOOLBOX.md`、
`RH-TO-SCHANUEL-SPECIALIZED-METHODOLOGY-MIGRATION-LEDGER.md`、
`RH-METHODOLOGY-ASSET-REGISTRY.md`、
`RH-COMPLETE-PROOF-METHODOLOGY-COVERAGE-MATRIX-AUDIT.md` 以及各包的 seven-asset 文档。

每包必须分别回答六项：

1. 核心机制，而非顶层 theorem 名；
2. 可重复的证明范式与操作顺序；
3. Lean、compiled slice、checker、证书或计算工具；
4. 到 Schanuel 的具体输入/输出接口，而非“可能有启发”；
5. 失败证书和适用边界；
6. 尚未全量研究的承重部分。

状态含义：`COVERED` 只表示该列已有实质方法资产；`PARTIAL` 表示已有资产但承重闭包未完成；
`🔴 OPEN` 表示现有条目至多给出结论式/类比式描述，尚无可调用的方法论实例。任何一列的
`COVERED` 都不等于包完成；本审计不改变完成契约中的 **`0/18 complete`**。

## 1. 十八包六维覆盖矩阵

| 包 | 核心机制 | 证明范式 | Lean / 计算工具 | Schanuel 接口 | 失败边界 | 尚未全量研究部分 | 包判定 |
|---|---|---|---|---|---|---|---|
| A01 共享基础 | `PARTIAL`：以 active-use 图为共享定义、实例、正规化和版本建立对象键，而不是把宽 import 当依赖 | `PARTIAL`：从活动 consumer 反向追 supplier；共享费用只准一个 owner | `PARTIAL`：7 文件低内存 source checker、代表性 foundation-use/normalization/import/charge 证书 | `PARTIAL`：可复用 exact-object-key、active-use、unique-charge 纪律；RH 的 field/DVR/Haar/character 叶不能直接搬运 | `COVERED`：宽 import、同名异义、标量丢失、层级混称、重复收费均已有失败型 | 全承重共享叶 census、版本锁、compiled/axiom 闭包和完整常数流未做完 | `PARTIAL` |
| A02 I1 单侧 Landau | `COVERED`：集中核、唯一最近极点、real/nonreal 主部、双尾和严格 base-gap 合成单侧零自由窗口 | `PARTIAL`：主部、尾项、增长和窗口逐 owner 收费；先隔离奇点再使用核集中 | `PARTIAL`：16 模块/44 声明 source slice、11/12 文件 checker；compiled edge、axiom 和 minimal-import slice 未闭合 | `PARTIAL`：可迁移“稀疏好窗口 + 集中核 + 唯一坏点”的矛盾载体；zeta/L-function 延拓、gamma 与正权 Dirichlet 输入专用 | `COVERED`：等距多极点、复主部相消、孤立好点、非正权、双侧冒充单侧和 `formB` 冒充 `VWin` 已分型 | 外部增长叶、到统一 `VWinAt` 的同对象/同量词/同费用切片及完整 compiled closure | `PARTIAL` |
| A03 I2 有限 Fourier | `COVERED`：稀疏 Fourier 支撑、partner involution、局部分型、颜色/惯性/厚集正规化和精确 cutoff | `PARTIAL`：先按局部类型分支，再以有限支撑和配对做全局平衡；数值相同的 factor-two 按来源分账 | `PARTIAL`：20 个 direct compiled candidate membership、factor-owner 和 active-consumer 审计；无传递 edge/axiom slice | `PARTIAL`：可迁移稀疏 selector、mode-colour 支撑和配对消去；CM 色集、ramified 表和最终 analytic consumer 专用 | `COVERED`：支撑泄漏、partner 非双射、截断越界、因子混并、`ch_top` 与 `ch_core` 误接、import 假边已有证书 | `ch_top -> ch_core` compiled composition、883 声明去冗余、最终 family call site 和 Schanuel 全参数 support theorem | `PARTIAL` |
| A04 I3 上同调/局部条件 | `COVERED`：framed mapping cone、六项 Euler 账本、Selmer/obstruction common-bulk cancellation 与 square-zero lift | `PARTIAL`：固定同一复形后只控制 relative defect，不要求 Selmer 与 obstruction 分别消失 | `PARTIAL`：六 supplier source interface、hypothesis-use ledger、defect table；compiled/semantic/axiom closure 未闭合 | `PARTIAL`：`TypedLocalToGlobalCompiler`、relative-defect 和 typed obstruction 可迁移；PT/Euler/local duality 与特定 rank-three 表专用 | `COVERED`：维数差冒充构造 lift、换复形后相消、裸 `H2`、frame/指数漂移和 PT 非满射均已分型 | 深层 PT/Euler/local-duality supplier、generic 基础叶及 source-to-compiled 全声明闭包 | `PARTIAL` |
| A05 I4 辅助素数 | `COVERED`：在 host 之前同时选择 `r1,r2`，共享阈值并把两项对数一次吸收 | `PARTIAL`：quantifier-first，固定 `forall chi, exists C r1 r2, forall host`；merge-before-optimize | `PARTIAL`：外层量词审计、活动路线/旧路线分离；compiled edge 与 axiom slice 未取得 | `PARTIAL`：同时见证和 pre-host selector 可迁移；Chebotarev/Bernoulli、`Kstar/PChar/Kato` 供应者不可迁移 | `COVERED`：两个独立存在冒充同时选择、host 后选择、漏判别式因子、旧 alternate route 重收费已有证书 | 深层选择供应者、到最终 `VWin` consumer 的 compiled/semantic join 和目标问题的新 host-admission 证书 | `PARTIAL` |
| A06 II1 theta 强整除 | `COVERED`：period 经 shifted lattice、逐素赋值、dual containment 编译成 `WordFacts` 强整除 | `PARTIAL`：先正规化格，再从 valuation 累积 divisor，有限处只收费一次 | `PARTIAL`：6 文件 checker、S1--S3 consumer audit、floor/slope ledger；S4/deep compiled closure 开放 | `PARTIAL`：格运输、局部到整体整除和 finite-charge-once 可迁移；theta/CM/period、`adm2` 专用 | `COVERED`：中途换格、dead/constructor-only 定理、zero pairing、finite support 漏失、S3/S4 误称已有证书 | `adm2` 深层供应、跨层共同 lattice/normalization、S4 compiled/all-declaration 和 outer-tower no-repeat-charge | `PARTIAL` |
| A07 II2 平均斜率 | `COVERED`：饱和商、trace dual、正交 quotient metric、polygon/HN averaging，把 finite index 与 infinite Gram 放在同一 determinant line | `PARTIAL`：saturation-first；finite/infinite paired accounting；坏方向按 corank/layer-cake 摊销 | `PARTIAL`：9 文件 checker、69 文件 HN source closure、Smith/Gram 双证书 | `🔴 OPEN`：已有 `II2SameObjectBridge` 模板，但 II1 shifted lattice、II2 quotient metric、II4 frame 尚无同对象等距实例；不能称为 Schanuel 可调用 slope bridge | `COVERED`：同秩/同 Smith 冒充同对象、未饱和商、trace/Euclidean dual 混同、metric 非正定和逐 HN 重收费均已分型 | same-object isometry、active terminal consumer、shared-foundation compiled/axiom closure 与 Schanuel augmented endpoint metric | `PARTIAL` |
| A08 II3 阿基米德高度 | `COVERED`：kernel/last-side 合并到 height numbers，以 exact-log-mean 修正和 cancellation-first 只估剩余误差 | `PARTIAL`：共同阈值先合并；每项损失唯一 charging point；单一标量做 mean-preserving majorant | `PARTIAL`：9 文件低内存 checker、height-to-consumer audit；21 条件深层 ledger 未齐 | `PARTIAL`：exact-mean、cancellation-first、common-threshold 可迁移；Petersson/field/place 和 theta pairing 专用 | `COVERED`：未消费强界、逐 place 独立 rescale、先绝对值再消去、伪同名 frame 和重复 terminal 收费已有证书 | 21 条件的 supplier/quantifier/object/consumer 全账、跨 II1/II2/II4 同对象桥和 compiled closure | `PARTIAL` |
| A09 II4 相对迹/frame | `COVERED`：provider-typed frame budget，分开 product-one 测度、main、loop、off-diagonal、density 与 summed-square energy | `PARTIAL`：energy-before-pointwise；`QUAL-FINITE` 与 `QUANT-RATE` 分账；one-majorant/many-projections | `PARTIAL`：provider/evidence 双类型、rank-charge lint、低内存 source audit；定量 compiled slice 未闭合 | `PARTIAL`：`ProviderTypedBudgetGraph`、energy budget 和 rank-share 可迁移；Bessel/Siegel--Weil/local density 专用 | `COVERED`：rank 小冒充 loss 小、多个 provider 压成 global majorant、测度/frame 双收和 constructor-only provider 已分型 | large-gap Bessel/loop、energy decay、active-family/tower 量词绑定、`QUANT-RATE` 深层叶与 compiled/axiom closure | `PARTIAL` |
| A10 III1 Selmer 计数 | `COVERED`：把 I3 relative defect 接到实际 `CountV`，构造 relations 并共享一次 cotangent budget | `PARTIAL`：framing 后计数；从 functional 到 square-zero witness；bulk 先相消，fixed defect 后收费 | `PARTIAL`：source crosswalk、低内存审计、`FramedDefectCertificate`/`OneCotangentBudget`；无 compiled closure | `PARTIAL`：relative-to-count、constructive relation 和 family-uniform exponent 可迁移；Gaussian CM/rank-three local lift 专用 | `COVERED`：只做维数差、framing/gauge 丢失、双 cotangent、host 后选 exponent 和局部 lift 混并已有证书 | `NumberU3U_s` 下 automorphy/norm/aux-prime、PT/Euler 深层供应和 compiled/semantic/axiom join | `PARTIAL` |
| A11 III2 几何余体积塔 | `PARTIAL`：单 row/cover/component 的 covolume assembler、joint descent energy 与 terminal/interior split 已有；跨 cover 合成未闭合 | `PARTIAL`：once-paid tower、坏秩稀释、严格 grade 进展；不能从单层无乘子外推全塔 | `PARTIAL`：12 文件供应链 checker、F14 actual-consumer checker、八条件 assembler；无全塔证书 | `🔴 OPEN`：`ChainCompositionCertificate` 仍待实例化，共同饱和 determinant line、`m(X)/L3` 和 terminal owner 未闭合，故尚无 Schanuel 可调用的 tower amplification | `COVERED`：共同核、停滞、normalization mismatch、单层外推全塔、人工乘塔长和 joint injectivity 混称均已分型 | cross-cover object identity、六字段 composition certificate、总 energy、`m(X)=O(sqrt X)` 代入、deep/compiled closure | `PARTIAL` |
| A12 III3 Galois/局部输入 | `COVERED`：published/internal/consumer 三层分离，以 Frobenius/power-trace、away/above-`l` 和 spherical/Iwahori 分支保持局部兼容 | `PARTIAL`：published field 逐字段验义，再经 normalized local object key 运输到 consumer | `PARTIAL`：35 文件 source 边界、published-input semantic audit、field-use ledger；无 field-by-field compiled/axiom closure | `PARTIAL`：语义忠实接口、局部对象键和分支隔离可迁移；LLC/WD/Galois/p-adic Hodge 输入专用 | `COVERED`：raw `sigma` 与 normalized `rc(algNorm sigma)` 混同、place 漂移、mono 后升级、三层证据混称已有证书 | `LitLoc/LitAut` 每字段语义与传递依赖、published 常数/量词、compiled/axiom closure | `PARTIAL` |
| A13 Jacquet--Shalika/刚性 | `PARTIAL`：Rankin--Selberg 逐列展开、strict/equal-rank 分支、卷积与绝对刚性分账；目录外供应者未闭合 | `PARTIAL`：先按秩分支，分析失败输出结构化 failure/self-twist，而非统一“刚性”黑箱 | `PARTIAL`：67 文件 source slice、proof-slice checker；SmoothVector 41/42 和 compiled/axiom 未闭合 | `PARTIAL`：common-witness、failure classification、finite power-sum matching 可迁移；adelic `GL_n`、Whittaker、JS bound 专用 | `COVERED`：低秩、等秩、base-change self-twist、measure/kernel/normalization 与目录外外推失败已分型 | published supplier proof bodies、Landau--Euler 常数传递、SmoothVector 对账和最小 compiled/axiom slice | `PARTIAL` |
| A14 theta/base-change/induction | `PARTIAL`：theta constructor、自扭曲二分、可解塔 finrank 严格下降和复合域装配已有主链 | `PARTIAL`：failure-implies-symmetry + well-founded tower；每层返回 lift、descent 或 typed symmetry witness | `PARTIAL`：5 文件低内存 checker、`ThetaKernelConstructor`/`PrimeTowerStep` 接口；无全塔 compiled closure | `PARTIAL`：constructor contract、严格下降、typed failure 可迁移；theta/CM/LLC/automorphic induction 专用 | `COVERED`：zero、cusp、local matching、tower、character、nonzero 与 final assembly failure 已分型 | 全塔 `TowerState` 逐声明账、published inputs、character/local-component、深层分析常数和最终 consumer | `PARTIAL` |
| A15 determinant--slope 跨层桥 | `COVERED`：把 II1 finite divisor、II2 Gram、II4 energy、III2 descent 收到同一 primitive determinant line 并 telescoping | `PARTIAL`：once-paid composition；先固定 chain-indexed based line，再做 finite/infinite/energy 合账 | `PARTIAL`：`OncePaidDeterminantTower` 抽象定理、Smith/exterior 双证书、parameter/rank-charge lint；实例未闭合 | `🔴 OPEN`：Schanuel 侧只有条件化 `MetrizedAugmentedEndpointBridge`；actual 非零 coupling、同一积分商/度量、terminal estimate 均未给出 | `COVERED`：异基 finite/Gram、metric drift、逐层 inverse norm 相乘、隐藏塔长、人工 direct sum 和 terminal 对象漂移已有证书 | chain-indexed same-object identity、cross-cover common line、active terminal estimate、actual metrized bridge 和 compiled dependency/axiom closure | `PARTIAL` |
| A16 corpus 接口忠实性 | `PARTIAL`：normalized type--supplier--consumer 三角，区分 whole-record、typeclass、projection、coercion、adapter | `PARTIAL`：consumer 反向追踪薄 adapter；声明存在、import 可达和活动 proof edge 三者分层 | `PARTIAL`：五类代表扫描、语义三角、FQN/对象键和 artifact join；全承重 census 未完成 | `PARTIAL`：方法可直接用于 Schanuel Gate A--I 的 source/executable/axiom/semantic 四列；它不提供数学 supplier | `COVERED`：短 theorem、未使用字段、同名声明、薄 adapter 截断和 source/compiled/published 混称已有失败类 | 全 whole-record/typeclass/coercion/adapter 三角、外部 published provenance、compiled descendant 和 axiom census | `PARTIAL` |
| A17 端到端装配 | `PARTIAL`：把 Row/VWin/EveryCharacter 到顶层 consumer 组织成对象图、量词图、费用图和 failure DAG | `PARTIAL`：merge-before-optimize、同对象 branch reconciliation、失败回路不得自循环 | `PARTIAL`：A1/A2/A3/A8 审计、seven-asset assembly、failure DAG checker；完整活动图未闭合 | `🔴 OPEN`：尚无以同一 `P_N,D_N,E_N` 或同一 RH 对象键贯穿所有 Gate/branch 的可调用 reconciliation certificate；现有是骨架而非终端接口 | `PARTIAL`：已有局部 fallback、wrapper 重复使用、terminal omission、branch adapter 漂移类型；但全图 failure census 未闭合 | `Row -> VWin` 首个同对象/费用桥、全表示角色活动链、全局量词/费用 owner、无循环 fallback 和 terminal consumer | `PARTIAL` |
| A18 V1 kernel/导出 | `COVERED`：分离 source statement、compiled proof term、axiom closure、artifact hash、多内核重放与资源失败 | `PARTIAL`：先锁定 artifact/version，再审 proof edge；kernel correctness 与 semantic fidelity 分账 | `PARTIAL`：外部构建与多 checker、hash/resource certificate、低内存 slice；本机完整构建和 edge table 缺失 | `PARTIAL`：evidence separation、resource-aware verification 和 artifact identity 可迁移；V1 proof term 本身不能替代 Schanuel 数学语义 | `COVERED`：no-sorry、可编译、单 checker、跨版本拼接、OOM 和 kernel=语义正确等误判均有失败证书 | 本机完整复现、约 128.6MB edge table、逐 proof-term edge、全 axiom/semantic join 和逐机制语义账本 | `PARTIAL` |

## 2. 结论式摘要与红色缺口

本次逐包核对没有发现哪个包完全只剩一个 RH 顶层结论：十八包都至少有某种实质机制资产。
但是下列四个现有条目若被写成“已可迁移工具”，就会从方法论摘要滑回结论式承诺，必须
保持红色开放：

| 红色接口 | 为什么仍是 `OPEN` | 退出证书 |
|---|---|---|
| A07 `II2SameObjectBridge` | 只有 slope/Smith/Gram 抽象模板；没有 II1 lattice、II2 quotient 和 II4 frame 的 based isometry | 同一饱和格、同一 based determinant line、同一正定 metric、活动 consumer 四项同时闭合 |
| A11 `ChainCompositionCertificate` | 单 cover 方法有效，不推出跨 cover 一次收费；`m(X)`、L3 与 terminal owner 未合成 | 六字段 chain certificate、joint energy、strict progress、terminal bound 与实际 L3 consumer |
| A15 `MetrizedAugmentedEndpointBridge` | 已排除 `C_N=0` 人工直和，但正向非零 coupling 和 weighted metric control 尚未构造 | actual bases 上非零 `C_N`、finite exponent、Gram distortion、evaluation 和 terminal estimate 同对象闭合 |
| A17 `EndToEndWindowContradictionAssembly` | 现有 gate/DAG 是组合框架，不是所有分支已经共享对象、量词和费用的实例 | 单一 normalized object key、全活动 supplier graph、一次预算、无循环 failure DAG 和 terminal contradiction consumer |

此外，A18 的 proof term/export 只证明工件身份与内核验收，不能补 A01--A17 的机制、语义和
活动消费缺口；任何“V1 已闭合，所以整个方法论已闭合”的表述都应视为不合格的结论替代。

## 3. 全局审计结论

1. **机制资产不是零。** I1 的单侧窗口、I3 的 framed relative defect、II2 的
   saturation-first、II3 的 cancellation/exact-mean、II4 的 provider-typed energy、III2
   的 once-paid tower、V1 的证据分层都已经超出结论摘要。
2. **发现路径仍普遍不足。** 完成契约中十八包的 `DP`、`X4` 均仍为 `partial`；现有文档
   更擅长重构最终有效路线和反例，尚未全量保存旧路线被排除的历史顺序与候选空间。
3. **工具存在不等于数学闭合。** checker 多数验证文件结构、声明存在、精确矩阵或有限证书；
   它们不自动验证深层 published supplier、compiled proof edge、semantic adapter 或活动终端消费。
4. **Schanuel 最成熟的是审计范式，不是承重桥。** same-object、quantifier-first、
   saturation-first、unique-charge 和 evidence separation 可立即执行；actual metrized bridge、
   full-tower composition、weighted terminal estimate 与 Gate-I consumer 仍开放。
5. **总状态保持 `0/18 complete`。** 所有包仍至少缺 DP/X4/AC/OQC/FE 中的一门；A07、A11、
   A15、A17 还存在明确的红色同对象或端到端接口缺口。不得以文件数、checker 数、字段填充率
   或局部 `COVERED` 折算完成百分比。

## 4. 下一轮按方法论价值排序

1. 先闭 A07/A15 的 same-object metrized determinant bridge，因为它是有限处、Gram、energy
   和 terminal estimate 能否在 Schanuel 同一对象上合账的共同瓶颈。
2. 再闭 A11 的跨 cover `ChainCompositionCertificate`，重点不是补一个余体积结论，而是证明
   chain-indexed line、joint energy、坏秩份额和 terminal owner 的一次收费。
3. 以 A17 做整图压力测试：任何新 supplier 必须沿唯一活动路径到 terminal consumer；走不到的
   强定理从预算删除。
4. 并行补 A09、A13、A14 的深层 published/quantitative supplier 与 compiled/axiom slice；这些
   是判断现有范式是否真正承重，而非只在 source narrative 中成立的关键证据。
5. A01/A16/A18 继续低内存增量 census，只补对象键、活动边、版本和语义身份；它们用于阻止
   误报，不替代前三项数学接口。

## 5. 轻量一致性检查

`computations/rh_18_package_methodology_coverage_independent_audit.py` 只检查十八个唯一包、
八列矩阵结构、四个承重开放接口和 `0/18 complete` 边界。它不证明 RH，也不把文档覆盖
升级为数学或方法论完成。
