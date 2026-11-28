# RH 完整证明方法论覆盖矩阵独立审计

日期：2026-11-26

## 0. 审计问题与证据纪律

本审计复核的是：现有整理是否覆盖完整证明过程产生的核心方法论、新思路、新范式、新框架和新工具，而不是是否罗列了顶层结论或定理名称。

矩阵中的“新意”使用四个互不替代的标签：

- `I`（idea）：改变观察对象或矛盾载体的新思路；
- `P`（paradigm）：可重复的操作顺序或证明范式；
- `F`（framework）：跨模块组合所需的接口和账本框架；
- `T`（tool）：可执行 checker、证书、切片、linter 或精确计算工具。

一个阶段只有结论、只有 Lean theorem、只有 checker，或只有抽象启发，都不算完整方法论覆盖。阶段级验收还要求输入输出、失败模式、迁移边界和真实证据路径。下面所有阶段均保留 `PARTIAL`：这表示已经形成实质方法资产，但承重链仍有明确缺口；不表示各阶段同等接近完成，也不计算主观百分比。

## 1. 证明阶段到方法论资产的覆盖矩阵

<!-- METHOD-COVERAGE-TABLE-BEGIN -->
| 阶段 | 核心机制 | 新意：I/P/F/T | 输入 -> 输出 | 失败模式 | 可迁移性与边界 | 证据文件 | 当前缺口 | 覆盖判定 |
|---|---|---|---|---|---|---|---|---|
| V1 内核、语句与导出 | 分离源码语句、compiled proof term、axiom 闭包、导出 hash 与多内核重放 | I：内核正确与规格忠实分账；P：先锁 artifact 再追依赖；F：source-compiled-semantic-axiom 四账本；T：低内存 hash、proof slice | released artifact -> statement/export provenance | 把无 sorry、可编译或外部重放误写成语义正确；本机 OOM 被误写成数学失败 | 验证框架可迁移；具体 Lean 工件和外部 kernel 结果不可替代数学语义 | `RH-V1-KERNEL-STATEMENT-EXPORT-SEVEN-ASSET-PACKAGE.md`; `RH-LEAN-FULL-AUDIT.md` | 本机完整复现、逐 proof-term edge、全 axiom/semantic join 未闭合 | PARTIAL |
| B 共享基础 | 用 active-use 图代替背景库全读；为共享定义、实例、正规化和版本建立对象键 | I：标准背景也要按活动信用审计；P：consumer 反向追 supplier；F：共享叶版本账本；T：代表性 active-use 扫描 | shared definitions/instances -> 承重分支可用的正规化基础 | 宽 import 冒充活动边；“标准事实”免审；同名类型换义 | active-use 与版本锁定范式可迁移；不迁移 RH 专用角色和局部表示 | `RH-B-SHARED-FOUNDATION-SEVEN-ASSET-PACKAGE.md`; `RH-METHODOLOGY-ASSET-REGISTRY.md` | 全部承重共享叶的对象键、活动 consumer、版本和 axiom census 未完成 | PARTIAL |
| I1 单侧 Landau | 集中核、唯一最近极点、real/nonreal 主部、双尾和严格 base-gap 合成单侧零自由窗口 | I：把矛盾压到单侧窗口和最近极点；P：主部/尾部/增长逐 owner 收费；F：Landau budget contract；T：16-module/44-declaration 切片 | 延拓、增长、极点数据 -> `zeroFreeOn`/窗口供应 | 双侧界冒充单侧；尾项重复收费；源码链冒充 compiled 链 | 单侧集中核和预算分账可迁移；具体 zeta/L-function 延拓与 gamma 输入不可迁移 | `RH-I1-SEVEN-ASSET-PACKAGE.md`; `RH-I1-CONCRETE-POLEDATA-WINDOWHYPU-RECONCILIATION.md` | compiled edge/axiom slice、外部增长叶及到统一 `VWinAt` 的对象/量词/费用桥未闭合 | PARTIAL |
| I2 有限 Fourier | 稀疏 Fourier 支撑、局部分型、颜色/惯性/厚集正规化和精确 cutoff | I：不同 factor-two 按 typed origin 分离；P：先局部分型再整体平衡；F：Fourier balance migration interface；T：factor-owner 与 active consumer 审计 | 局部类型和字符数据 -> `ch_balance`/Count 分支输入 | 数值相同因子被合并；非活动强界计入最终链；import 冒充调用 | 稀疏 selector、正交分型和费用分账可迁移；CM 色集和局部类型表专用 | `RH-I2-SEVEN-ASSET-PACKAGE.md`; `RH-I2-ACTIVE-FOURIER-CONSUMER-AUDIT.md` | 传递 compiled/axiom slice、`ch_top -> ch_core` 与最终 family consumer 对账未闭合 | PARTIAL |
| I3 上同调与局部条件 | framed mapping cone、六项 Euler 账本、Selmer/obstruction common-bulk cancellation 与 square-zero 加厚 | I：只控制相对 defect 而非分别消失；P：先固定同一复形再做 Euler cancellation；F：framed cohomology contract；T：hypothesis-use ledger | 全局/局部复形和 lift -> 相对关系预算 | 维数差冒充构造 lift；Selmer/Ob 分别消失；换复形后继续抵消 | mapping-cone、relative defect 和构造性 square-zero 可迁移；PT/Euler/local duality 数论叶专用 | `RH-I3-SEVEN-ASSET-PACKAGE.md`; `RH-A3-SELMER-COUNTV-SAME-OBJECT-CROSSWALK.md` | 深层 PT/Euler/local-duality suppliers、compiled/semantic/axiom 闭包未完成 | PARTIAL |
| I4 辅助素数 | 同时选择两个辅助素数，在 host 前固定并把两项对数一次吸收 | I：同时见证而非两个独立存在；P：先 character 后 witnesses、再 forall host；F：selector contract；T：外层量词审计 | character/local constraints -> `r1,r2` 与统一 host 界 | 两个存在量词被误用为同时选择；常数移到 character 前；旧 alternate route 重收费用 | simultaneous selector 和量词纪律可迁移；Chebotarev/Bernoulli 等供应者专用 | `RH-I4-SEVEN-ASSET-PACKAGE.md`; `RH-A2-OUTER-QUANTIFIER-PREFIX-AUDIT.md` | 深层选择供应者及到最终 `VWin` consumer 的 compiled/semantic join 未闭合 | PARTIAL |
| Jacquet--Shalika/刚性 | Rankin--Selberg 列展开、低秩/等秩分支、卷积与绝对刚性分账 | I：分析失败转成可分类分支；P：按秩先分支再调用刚性；F：measure/convolution/representation normalization；T：67-file proof-slice | 表示、局部因子、卷积数据 -> 刚性或结构化失败 | 低秩、base-change self-twist 和分析匹配失败混同；只读目录内文件 | 分支化刚性和失败证书范式可迁移；Jacquet--Shalika 与 SmoothVector 输入专用 | `RH-JACQUET-SHALIKA-SEVEN-ASSET-PACKAGE.md` | 目录外 published suppliers、当前 SmoothVector、最小 compiled/axiom slice 未闭合 | PARTIAL |
| theta/base-change/induction | theta constructor、自扭曲二分、可解塔 finrank 严格下降、复合域装配 | I：构造失败返回额外对称性；P：failure-implies-symmetry + well-founded tower；F：`ThetaKernelConstructor`/`PrimeTowerStep`；T：逐层对象账本 | 局部/全局表示与塔数据 -> lift、descent 或 self-twist certificate | cusp/local matching/strict descent 任一缺失；整塔当一次调用 | constructor contract、严格下降与结构化失败可迁移；theta、CM、LLC、automorphic induction 专用 | `RH-THETA-BASECHANGE-INDUCTION-SEVEN-ASSET-PACKAGE.md` | 全塔 `TowerState`、published inputs、character/local-component 和最终 consumer 对账未闭合 | PARTIAL |
| II1 theta 强整除 | period 到 shifted lattice、局部赋值、dual containment、word facts 的强整除编译链 | I：几何生成性转成逐素整除；P：先正规化格再累计 divisor；F：divisibility transport contract；T：对象运输图与 floor/slope ledger | theta/period 几何输入 -> `WordFacts` 强整除预算 | 中途换格；有限处指数重复收费；深层 `adm2` 被接口名遮蔽 | 格运输、局部到整体整除和一次收费可迁移；theta/CM/period supplier 专用 | `RH-II1-SEVEN-ASSET-PACKAGE.md`; `RH-II1-WHOLE-METHODOLOGY-AUDIT.md` | `adm2` 深层供应、S4 compiled closure、跨层共同 lattice/normalization 未闭合 | PARTIAL |
| II2 平均斜率 | 饱和商、trace dual、quotient metric、polygon averaging，把有限 index 与无限 Gram 放在同一 determinant line | I：先饱和后度量；P：finite/infinite paired accounting；F：slope-determinant contract；T：Smith/Gram 双证书 | shifted lattice 与 metric -> 平均 Bost slope bound | 同秩/同 Smith 冒充同对象；有限处与无穷处重复收费；metric 未正定 | 饱和商、primitive exterior 和平均斜率框架高度可迁移；特定 place pairing 专用 | `RH-II2-SEVEN-ASSET-PACKAGE.md`; `RH-II2-SLOPE-DETERMINANT-METHODOLOGY.md` | II1 lattice、II2 quotient metric、II4 frame 的 same-object isometry 和 active consumer 未闭合 | PARTIAL |
| II3 阿基米德高度 | kernel/last-side 到 height numbers、exact-log-mean 修正、cancellation-first 高度预算 | I：先抵消共同高度再估剩余；P：每项损失唯一 charging point；F：21-condition supplier ledger；T：height-to-consumer audit | metric/place/mean 数据 -> `height_bound_at_set`/`WordFacts` | 非活动强界混入；共同阈值量词错位；同一误差多次收费 | cancellation-first 和 exact-mean 校正可迁移；具体 Petersson/field/place 正规化专用 | `RH-II3-SEVEN-ASSET-PACKAGE.md`; `RH-II3-ARCHIMEDEAN-BUDGET-METHODOLOGY.md` | 21 条件逐 supplier/quantifier/object/consumer ledger 与跨层 compiled closure 未闭合 | PARTIAL |
| II4 相对迹/frame | provider-typed frame budget、product-one 测度、loop/off-diagonal/density/energy 分治 | I：能量先于逐点上界；P：定性有限与 `QUANT-RATE` 分账；F：`RelativeFrameCertificate` provider graph；T：rank-charge lint | family/word/measure 数据 -> frame defect 与统一 trace bound | rank 小冒充 loss 小；多个 provider 压成 global majorant；测度和 frame 重收 | provider graph、energy budget、rank-charge lint 可迁移；相对迹/Bessel/local density 专用 | `RH-II4-SEVEN-ASSET-PACKAGE.md`; `RH-II4-DEEP-BUDGET-METHODOLOGY.md` | large-gap Bessel/loop 等定量叶、active-family binding、compiled/axiom closure 未闭合 | PARTIAL |
| III1 Selmer 计数 | 把 I3 relative defect 接到实际 `CountV`，构造 relations 并共享单一 cotangent budget | I：从 cohomology identity 到 family count 的同对象桥；P：framing 后再计数；F：CountV same-object contract；T：source crosswalk | framed local/global data -> relation数和 family count | 只做维数差；framing/gauge 丢失；host 前量词错置 | relative-to-count 框架和 shared budget 可迁移；具体 Selmer/PT 数论输入专用 | `RH-III1-SEVEN-ASSET-PACKAGE.md`; `RH-III1-UNIFORM-SELMER-METHODOLOGY.md` | `NumberU3U_s`、深层 suppliers、compiled/semantic/axiom join 未闭合 | PARTIAL |
| III2 几何余体积塔 | 单 family row/cover/component 统一、covolume assembler、joint descent energy 与 terminal/interior split | I：长塔费用改为共同 determinant/energy；P：once-paid tower；F：`ChainCompositionCertificate`；T：F14 terminal-consumer audit | cover geometry 与 normalized lattice -> covolume/L3 输入 | 单层无乘子外推全塔无损；common kernel 冒充 symmetry；逐层乘 inverse norm | once-paid determinant、joint energy、bad-rank dilution 可迁移；Shimura/Chern/Tamagawa/L3 专用 | `RH-III2-GEOMETRY-COVOLUME-SEVEN-ASSET-PACKAGE.md`; `RH-III2-F14-L3-TERMINAL-CONSUMER-AUDIT.md` | 共同 determinant line、跨层正规化、`m(X)`、joint energy、terminal owner 六字段全缺 | PARTIAL |
| III3 Galois/local 输入 | Frobenius/power-trace、away/above-l、spherical/Iwahori 与 published/internal/consumer 三层忠实性 | I：published field 逐字段信用而非 record 整体信用；P：先对象正规化再局部兼容；F：semantic fidelity interface；T：field-use ledger | published local/global statements -> final row fields | 顶层 record 已实例化冒充深层文献正确；半单化/连续性换义 | 字段级语义审计与局部兼容图可迁移；LLC/WD/Galois 数学输入专用 | `RH-III3-SEVEN-ASSET-PACKAGE.md`; `RH-PUBLISHED-INPUT-SEMANTIC-AUDIT-A7.md` | `LitLoc/LitAut` 深层字段、文献假设和 compiled/axiom closure 未闭合 | PARTIAL |
| determinant--slope 跨层桥 | 把 II1 finite divisor、II2 Gram、II4 frame、III2 descent 放到一条 primitive determinant line | I：跨层损失只在共同线收费一次；P：once-paid composition；F：`OncePaidDeterminantTower`；T：global charge-owner audit | 各层 lattice/metric/energy -> terminal determinant estimate | invariant-only 拼接；分母重收；终端估计对象漂移 | 同对象 determinant-line 和 telescope 框架可迁移；各 RH provider 不可直接迁移 | `RH-DETERMINANT-SLOPE-SEVEN-ASSET-PACKAGE.md`; `ONCE-PAID-DETERMINANT-TOWER-THEOREM.md` | chain-indexed same-object identity、正定 metric、active terminal estimate 和全局 owner 未闭合 | PARTIAL |
| corpus 接口忠实性 | whole-record、typeclass、projection、coercion、adapter 的 normalized type--supplier--consumer 三角 | I：形式可调用与语义承重分离；P：S0--S4 分级；F：semantic interface census；T：五类扫描与低内存索引 | Lean declarations/import graph -> 语义信用 ledger | 短证明、未使用参数、同名声明被单独判错；S4 编译替代语义 | 接口忠实性方法可迁移到任何形式化语料；具体角色与 published inputs 专用 | `RH-CORPUS-INTERFACE-FIDELITY-SEVEN-ASSET-PACKAGE.md`; `RH-INTERFACE-FIDELITY-METHODOLOGY.md` | 全承重声明、whole-record/typeclass 隐式通道和外部输入 census 未闭合 | PARTIAL |
| 端到端装配 | 从 Row/VWin/EveryCharacter 到 RH export 的对象图、量词图、费用图与 failure DAG | I：全证明信用按活动 consumer 汇合；P：失败先类型化再 fallback；F：统一 object-budget-failure DAG；T：A1/A2/A3/A8 审计 | 各分支 suppliers -> 顶层 `RiemannHypothesis` consumer | 局部闭合倒推全链；fallback 自循环；terminal omission；wrapper 重复信用 | assembly contract、failure DAG 和 no-repeat-charge 可迁移；具体 RH 顶层适配器专用 | `RH-END-TO-END-ASSEMBLY-SEVEN-ASSET-PACKAGE.md`; `RH-END-TO-END-FAILURE-DAG-AUDIT-A8.md` | `Row -> VWin` 首个对象/费用桥、完整活动图、全局量词与失败 census 未闭合 | PARTIAL |
<!-- METHOD-COVERAGE-TABLE-END -->

## 2. 覆盖结论

现有材料已经超出“结论摘要”：十八个阶段均至少登记了核心机制、四类新意中的实质内容、输入输出、失败模式、迁移边界和证据路径。特别是，失败证书、费用所有权、量词顺序、对象正规化和内核/语义分账已经成为横贯多阶段的方法论资产。

但不能据此声称“完整证明的方法论已经全量覆盖”。当前有三类系统性边界：

1. **发现覆盖不等于传递闭包。** 多数阶段已有源码机制图，却缺最小 compiled/axiom slice、published-input 深层证明或最终 active consumer。
2. **分支内覆盖不等于跨分支拼接。** II1--II4--III2 的共同 determinant line、I3--III1 的完整语义 join、Row--VWin 的对象与费用桥仍开放。
3. **结构齐全不等于证据齐全。** 七资产包和 checker 能防止用结论清单冒充方法论，但 checker 本身不证明数学真伪，也不自动给出历史发现路径或外部论文逐页忠实性。

因此准确状态是：`18/18` 阶段具有结构化方法论条目，`0/18` 阶段达到现有六门完成契约的全部闭合。这两个计数含义不同，不能相减或换算成完成百分比。

## 3. 下一轮优先级

下一轮不应继续堆叠定理摘要，而应优先补三个跨阶段证书：

1. `RowToVWinObjectKeyCertificate`：闭合顶层第一处对象、量词和常数运输缺口；
2. `ChainCompositionCertificate`：把 II1/II2/II4/III2 放到同一 determinant line 和 terminal consumer；
3. 全 corpus 的 normalized type--supplier--consumer ledger：把 source、compiled、axiom、semantic 和 published provenance 绑定到同一 artifact key。

任何新增“新思路、新范式、新框架、新工具”都应回填到对应阶段的输入输出和失败边界，而不是单列成与证明过程脱离的灵感清单。

## 4. 机器台账边界

`computations/rh_complete_proof_methodology_coverage_matrix.json` 保存十八行结构化台账；
`computations/rh_complete_proof_methodology_coverage_matrix_audit.py` 检查行号、八个必填维度、
四类新意、证据文件存在、文档/JSON 状态一致，以及 `0/18` 完成契约边界。该 checker 只核
覆盖账本的一致性，不证明 RH，也不证明所有方法论材料已经被发现。
