# RH 整个证明方法论分类树与覆盖审计

日期：2026-11-26

## 0. 对“整理成果”的口径修正

本审计把“整理黎曼猜想成果”解释为：整理**整个证明过程所产生的方法论、新范式、新思路、
新框架和新工具**，而不是摘录一个顶层结论，也不是按定理或文件数量计数。

正确的审计单位是三维交叉：

```text
证明阶段：共享基础 -> I1--I4 -> II1--II4 -> III1--III3 -> 跨层桥 -> 顶链装配
生命周期：对象 -> 量词 -> 有限化 -> 局部 -> 整体 -> 正规化/度量 -> 预算 -> 消费 -> 验证/失败
证据强度：发现 -> 局部验证 -> 活动 consumer 绑定 -> 端到端同对象闭合
```

现有资产已经明显超过“只有一个结论”：十八个证明阶段都有结构化方法论条目，也有失败目录、
形式化工具、迁移账本和生命周期审计。但这不等于已经全量整理完成。现有完成契约仍是
`18/18` 阶段有结构化条目、`0/18` 阶段满足全部完成门；两者不可换算成百分比。

## 1. 完整分类树

<!-- TAXONOMY-TABLE-BEGIN -->
| 类别 | 子树 | 它审计的不是 | 主要现有证据 | 状态 |
|---|---|---|---|---|
| C1 问题分解 | R0--R4 顶链；18 纵向阶段；11 生命周期职责；对象/量词/预算/证据四轴 | 顶层 theorem 名称或章节目录 | `RH-END-TO-END-METHODOLOGY-SECOND-PASS.md`; `RH-COMPLETE-PROOF-METHODOLOGY-COVERAGE-MATRIX-AUDIT.md`; `RH-METHODOLOGY-LIFECYCLE-INCREMENTAL-AUDIT.md` | partial |
| C2 核心范式 | consumer 反向追踪；同对象后估计；先消去后界；finite surrogate 带 return map；once-paid owner；失败产出结构或 typed fallback | 一组互不连接的技巧清单 | `RH-TRANSFERABLE-METHODOLOGY-TOOLBOX.md`; `RH-FAILURE-REPAIR-METHODOLOGY-CATALOG.md`; `RH-PROOF-METHODOLOGY-PARADIGMS-TOOLS.md` | partial |
| C3 引理与接口依赖 | declaration--supplier--consumer 三角；局部到整体交换图；exact complex/mapping cone；determinant tower；terminal binding | import 可达、同名、相同 rank 或相似公式 | `RH-A4-ACTIVE-CONSUMER-SLICE-AUDIT.md`; `RH-A6-FOUR-LEDGER-ARTIFACT-JOIN-AUDIT.md`; `RH-III2-F14-L3-TERMINAL-CONSUMER-AUDIT.md` | open |
| C4 失败与修复 | 13 类失败；最小反例回归；失败作用域/owner；无环 fallback DAG | 把 OPEN 写成反例，或把审计计划写成 supplier | `RH-FAILURE-REPAIR-METHODOLOGY-CATALOG.md`; `RH-END-TO-END-FAILURE-DAG-AUDIT-A8.md` | partial |
| C5 形式化与工具 | source/compiled/axiom/semantic/artifact/kernel 分层；对象/量词/费用 linter；Smith/Gram/稀疏矩阵精确检查；低内存切片与 hash | 用 checker PASS 替代数学证明 | `RH-V1-KERNEL-STATEMENT-EXPORT-SEVEN-ASSET-PACKAGE.md`; `RH-CORPUS-INTERFACE-FIDELITY-SEVEN-ASSET-PACKAGE.md`; A2/A3 审计 | partial |
| C6 度量与有限处 | 饱和/Smith/primitive exterior；quotient Gram/covolume/slope；有限与无穷配对；共同 determinant line；终端 metric estimate | 分别计算有限指数和 Gram 后直接拼接 | II1、II2、determinant--slope 七资产包；`ONCE-PAID-DETERMINANT-TOWER-THEOREM.md` | open |
| C7 可迁移性 | 抽象模板；RH 专用不可迁移 supplier；Schanuel 专门迁移账本；成熟度门与失败回流 | 看到形式相似便宣布迁移成功 | `RH-TO-TRANSCENDENCE-MECHANISM-CATALOG.md`; `RH-TO-SCHANUEL-SPECIALIZED-METHODOLOGY-MIGRATION-LEDGER.md`; maturity audit | partial |
<!-- TAXONOMY-TABLE-END -->

这七类必须同时存在。比如，一条新 determinant 恒等式若没有实际 consumer、同对象 metric、费用
owner、失败边界和迁移条件，只是局部结果，不是完整方法论资产。

## 2. 现有文件映射

### 2.1 总索引与纵向证明阶段

| 作用 | 主索引 | 覆盖范围 |
|---|---|---|
| 六门完成契约 | `RH-METHODOLOGY-COMPLETION-CONTRACT.md` | 18 阶段的 M7/DP/X4/AC/OQC/FE；当前 `0/18 complete` |
| 阶段覆盖矩阵 | `RH-COMPLETE-PROOF-METHODOLOGY-COVERAGE-MATRIX-AUDIT.md` | 每阶段的机制、I/P/F/T、输入输出、失败、迁移和缺口 |
| 资产注册表 | `RH-METHODOLOGY-ASSET-REGISTRY.md` | 各编号分支的结论、机制、工具和接口状态 |
| 全证明缺口矩阵 | `RH-WHOLE-PROOF-METHODOLOGY-GAP-MATRIX.md` | 横向对象、量词、局部整体、度量、形式化和迁移缺口 |
| 生命周期审计 | `RH-METHODOLOGY-LIFECYCLE-INCREMENTAL-AUDIT.md` | 对象从设计到活动顶层消费的 11 个责任层 |

十八个纵向包覆盖：V1 内核/导出、共享基础、I1 Landau、I2 有限 Fourier、I3 上同调、
I4 辅助素数、Jacquet--Shalika、theta/base-change/induction、II1 强整除、II2 平均斜率、
II3 阿基米德高度、II4 相对迹/frame、III1 Selmer 计数、III2 几何余体积塔、III3 Galois/local、
determinant--slope、corpus 接口忠实性和端到端装配。各阶段的七资产包是本分类树的纵向证据，
不是分类树本身的替代品。

### 2.2 横向方法资产

| 横向资产 | 文件 | 当前用途 |
|---|---|---|
| 新思路/范式/框架/工具 | `RH-TRANSFERABLE-METHODOLOGY-TOOLBOX.md` | 把阶段内机制抽象成可复用模板并记录适用条件 |
| 失败的知识增量 | `RH-FAILURE-REPAIR-METHODOLOGY-CATALOG.md` | 保留错误抽象、最小反例、修复接口和机器证书 |
| 活动依赖 | `RH-A4-ACTIVE-CONSUMER-SLICE-AUDIT.md` | 排除 import-only、constructor-only 和 alternate route |
| 证据身份 | `RH-A6-FOUR-LEDGER-ARTIFACT-JOIN-AUDIT.md` | 防止跨版本拼接 source/compiled/semantic/axiom 证据 |
| 量词与费用 | `RH-A2-OUTER-QUANTIFIER-PREFIX-AUDIT.md`; `RH-A3-GLOBAL-CHARGE-OWNER-AUDIT.md` | 检查常数依赖和一次收费 owner |
| 可迁移机制 | `RH-TO-TRANSCENDENCE-MECHANISM-CATALOG.md` | 区分抽象模板、适配需求和不可迁移输入 |
| Schanuel 专门账本 | `RH-TO-SCHANUEL-SPECIALIZED-METHODOLOGY-MIGRATION-LEDGER.md` | 逐机制登记 VERIFIED/ADAPT_REQUIRED/NOT_TRANSFERABLE |
| 进入攻坚门 | `RH-TO-SCHANUEL-TOOLCHAIN-MATURITY-AUDIT.md` | 当前结论仍为 `NOT_READY` |

## 3. 证据化结论

现有整理确实覆盖了“方法论”的主要类型，而不是只有一个结论。已经可识别的实质资产包括：

1. 把证明信用从 theorem 名称改成活动 consumer 路径；
2. 把对象身份、量词依赖、费用 owner 和证据层分开审计；
3. cancellation-first、saturation-first、same-object-before-metric、once-paid determinant 等操作顺序；
4. mapping cone、framed obstruction、provider-typed budget、failure DAG 等组合框架；
5. 精确 Smith/Gram/稀疏矩阵 checker、artifact join、低内存切片等工具；
6. 用最小反例把“不可用的推理规则”沉淀成可回归的知识；
7. 对迁移到超越数论时保存什么、丢失什么、必须重证什么的专门账本。

但“覆盖了主要类型”仍不是“整个证明的方法论已经整理完”。当前缺的是这些资产在**所有承重分支**
上的传递闭包、同对象闭包和真实顶层消费，而不是再增加一批孤立结论摘要。

## 4. 明确缺口与优先级

<!-- PRIORITY-TABLE-BEGIN -->
| 优先级 | 缺口 | 可验收交付物 | 为什么先做 |
|---|---|---|---|
| P0 | 全活动依赖闭包 | 覆盖所有承重分支的 supplier--adapter--consumer 图，并逐边 join source/compiled/axiom/semantic/artifact/terminal evidence | 没有它就无法判断一个方法是否真实参与最终证明 |
| P0 | local-to-global 同对象装配 | Count/Sum/PointHV/VWin 全链对象键、交换图、量词前缀、finite return map 和运输费用 | 生命周期首个系统性阻塞是 L05_GLOBAL，后续 metric/预算不能越过它补造 |
| P1 | 度量与有限处一次收费 | 共同饱和格、based determinant line、正定 metric、有限/无穷 owner 和活动 terminal estimate 的链证书 | 这是 II1/II2/II4/III2 和向超越数论迁移的共同承重接口 |
| P1 | 全失败修复 DAG | 18 阶段的失败 scope、复现见证、owner、blocked consumer、repair contract 和无反向循环证明 | 防止旧错误换名重现，也防止把计划写成 fallback |
| P2 | 迁移退出证书 | 每项转移写明假设、保持不变量、失效类比、真实 consumer 和成熟度判定 | 只有这样才能决定何时工具链足以进入 Schanuel 攻坚 |
<!-- PRIORITY-TABLE-END -->

执行顺序上，P0 应先于继续扩充灵感清单。P0 固定真实对象和活动路线后，P1 才能判断 determinant、
Gram、有限处和费用是否在同一对象上；最后 P2 才能把方法可靠地迁移到 Schanuel。

## 5. 状态边界

- `methodology_more_than_single_conclusion = true`；
- `structured_stages = 18`；
- `completion_contract_complete_stages = 0`；
- `whole_methodology_finished = false`；
- `RH_completion_claim = NONE`；
- `Schanuel_completion_claim = NONE`。

结构化账本位于 `computations/rh_whole_proof_methodology_taxonomy.json`。检查器
`computations/rh_whole_proof_methodology_taxonomy_audit.py` 只检查七类、32 个节点、文件映射、
优先级和状态边界的一致性；它不证明 RH，也不证明方法论材料已经穷尽。

## 6. P0 增量执行记录

`RH-R0-I1-ACTIVE-DEPENDENCY-INCREMENTAL-AUDIT.md` 已把最前端 Landau 切片整理为
11 个活动节点、9 条 proof-body 调用边、同一对象键、精确量词和三本费用账。其本地
source/semantic/object 切片闭合，但 compiled/axiom/artifact join 及
`ZeroFreeOn -> VWinAt/VWin` 终端桥仍开放。

`RH-P0-COUNT-SUM-POINTHV-VWIN-LOCAL-GLOBAL-AUDIT.md` 已核对 Count、Sum、PointHV、
JointWin 到 VWin 的 7 条活动命题边。它们全部在命题层闭合，但证书层闭合边为 0，
显式 reverse return 为 0。首个缺口 G1 是 Count 常数只以匿名存在量出现，没有携带
对象键、供应者 provenance、费用 owner 和局部投影的 `CountCert/SumCert`。

这两个增量分别推进 P0 的前端活动依赖和 local-to-global 装配，但没有关闭整个 P0，
也没有把任何十八包升级为 `complete`。

`RH-P0-LOCAL-GLOBAL-SAME-OBJECT-METHOD-CHAIN.md` 进一步把第二条 P0 路线展开为
M1--M7 完整方法链：固定对象键、Count witness 化、Sum 的有限过滤分割、PointHV 局部
吸收、JointWin/VWin 同对象装配、反向投影与费用归属、六身份 artifact join。它同时登记
量词统一、组合律、失败模式、修复合同、形式接口和六个超越数论迁移工具。当前只有
`Sum -> PointHV` 的 finite filter 分割、统一 `D`、card bound 和一次 `point_arith` 吸收达到
`CLOSED_SOURCE_SEMANTIC`；witness record implementation 与 compiled/axiom/artifact join
仍为 `OPEN`。因此 `P0_LOCAL_GLOBAL_SAME_OBJECT=PARTIAL`，本次
`RH_stage_completion_increment=0`。

`RH-P0-COUNT-SUM-ACTUAL-WITNESS-CERTIFICATE.md` 随后把 M2 从纯接口草图推进为真实
RH 类型源证书：保存 8 个 Count 输入、两条真实 Sum 输出及其精确定理应用，并提供
assemble/project 与 dependent-existential witness 投影。固定 Lean 4.33.1 工具链因
网络 SSL reset 尚未安装，源文件未编译；`sumIn/sumOut` 内部常数公式也仍需重构为
witness-first constructor。因此这只把 M2 标为
`PARTIAL_SOURCE_CERTIFICATE_NOT_COMPILED`，P0 和十八包完成数都不变化。
